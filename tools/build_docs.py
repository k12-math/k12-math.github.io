#!/usr/bin/env python3
"""Convert content/**/*.json into Markdown for MkDocs.

  python tools/build_docs.py                 # docs/          publishable: no third-party stock art
  python tools/build_docs.py --images all    # private/docs/  every image, for your own use only

Only the generated grade folders are replaced; other files in docs/ are yours.
"""
import argparse, hashlib, json, re, shutil, sys, time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote, urljoin

import requests
from bs4 import BeautifulSoup, Comment, NavigableString, Tag
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import image_rights
from scrape import CACHE, CONTENT, ROOT, hive_bundle, slugify

GRADES = {
    "grade-4": "Grade 4", "grade-5": "Grade 5", "grade-6": "Grade 6",
    "grade-7-8": "Grades 7–8", "grade-9-11": "Grades 9–11", "grade-12": "Grade 12",
    "teacher-resources": "Teacher Resources (Grades 4–6)",
}
DECOR = re.compile(r"/z_|super-brain|accent-|question-icon|icon-", re.I)
BLOCK = {"p", "div", "ul", "ol", "table", "h1", "h2", "h3", "h4", "h5", "h6", "blockquote", "figure", "details",
         "section", "article", "hr", "iframe", "video", "pre", "nav", "center", "button", "figcaption"}
IMG_DIR = CACHE / "images"
stats, missing = Counter(), []


# ---------------------------------------------------------------- math
def strip_macro(s, name, nargs, make=lambda args: "{" + args[-1] + "}"):
    r"""\class{x}{body} -> body (MathJax-only macros that KaTeX does not know)."""
    while True:
        m = re.search(r"\\%s\s*\{" % name, s)
        if not m:
            return s
        i, args = m.end() - 1, []
        for _ in range(nargs):
            while i < len(s) and s[i].isspace():
                i += 1
            if i >= len(s) or s[i] != "{":
                break
            depth, j = 0, i
            while j < len(s):
                if s[j] == "\\":
                    j += 2
                    continue
                depth += (s[j] == "{") - (s[j] == "}")
                j += 1
                if depth == 0:
                    break
            args.append(s[i + 1:j - 1])
            i = j
        s = s[:m.start()] + (make(args) if len(args) == nargs else "") + s[i:]


def split_text_math(m):
    """\text{a $x$ b} -> \text{a }x\text{ b}, because $ delimits formulas in Markdown."""
    parts = re.split(r"(?<!\\)\$", m[1])
    if len(parts) % 2 == 0:
        return m[0]
    return "".join(p if i % 2 else (r"\text{%s}" % p if p else "") for i, p in enumerate(parts))


def clean_math(s, display=True):
    s = s.replace("\u00a0", " ").replace("\u200b", "")
    s = re.sub(r"\\(?:require|label)\s*\{[^}]*\}", "", s)
    for name in ("class", "cssId", "style"):
        s = strip_macro(s, name, 2)
    s = re.sub(r"\\(begin|end)\s*\{(\w+\*?)\s*\}", r"\\\1{\2}", s)
    s = re.sub(r"\\mbox\b", r"\\text", s)
    s = re.sub(r"\\strut\b", "", s)
    s = re.sub(r"\\enclose\s*\{longdiv\}\s*\{", r"\\overline{\\big)\\,", s)
    s = strip_macro(s, "cancelto", 2, lambda a: r"\overset{%s}{\cancel{%s}}" % (a[0], a[1]))
    s = re.sub(r"\\color\{\\\w+\}", "", s)
    s = re.sub(r"(?<!\\)%", r"\\%", s)
    s = re.sub(r"\\text\{\^\}", "^", s)
    s = re.sub(r"(?<!\\)\\(\d)", r"\1", s)
    s = re.sub(r"\\text\s*\{([^{}]*\$[^{}]*)\}", split_text_math, s)
    s = re.sub(r"\\text(?:rm|bf|it|tt)?\s*\{[^{}]*\}", lambda m: re.sub(r"(?<!\\)([#_&])", r"\\\1", m[0]), s)
    s = re.sub(r"(?<!\\)\$", r"\\$", s)
    s = re.sub(r"\{eqnarray\*?\}", "{align*}", s)
    s = re.sub(r"\{multline\*?\}", "{gather*}", s)
    if not display:
        s = re.sub(r"\\(begin|end)\{align\*?\}", r"\\\1{aligned}", s)
        s = re.sub(r"\\(begin|end)\{gather\*?\}", r"\\\1{gathered}", s)
        s = re.sub(r"\\(begin|end)\{equation\*?\}", "", s)
    s = s.replace("<", r"\lt ").replace(">", r"\gt ")
    s = re.sub(r"\s+", " ", s).strip()
    return re.sub(r"(?<!\\)((?:\\\\)*)\\$", r"\1", s).strip()      # a final "\\ " loses its space when stripped


MATH = re.compile(r"\\\((.*?)\\\)|\\\[(.*?)\\\]|\$\$(.+?)\$\$|(\\begin\{(align\*?|equation\*?|gather\*?|aligned)\}.+?\\end\{\5\})", re.S)


def protect(html, store):
    """Swap formulas for placeholders before HTML is parsed or escaped."""
    soup = BeautifulSoup(html, "lxml")
    for c in soup.find_all(string=lambda t: isinstance(t, Comment)):
        c.extract()
    for x in soup.select("mjx-container"):     # already-rendered MathJax; its MathML is not useful here
        tex = x.get("data-tex")
        x.replace_with(rf"\({tex}\)" if tex else x.get_text())
    raw = soup.body.decode_contents() if soup.body else ""

    def sub(m):
        body = next(g for g in m.groups()[:4] if g is not None)
        body = BeautifulSoup(re.sub(r"<br\s*/?>|</?(?:span|em|strong|p|div)\b[^>]*>", " ", body), "lxml").get_text()
        display = m.group(1) is None or r"\tag" in body
        body = clean_math(body, display)
        if not body:
            return ""
        store.append((display, body))
        return f"\ue000{len(store) - 1}\ue001"
    return BeautifulSoup(MATH.sub(sub, raw), "lxml").body


# ---------------------------------------------------------------- markdown
def esc(s):
    s = re.sub(r"([\\`*_\[\]$])", r"\\\1", s)
    return s.replace("<", "&lt;").replace(">", "&gt;")


def esc_start(line):
    line = re.sub(r"^(\w{1,6})([.)])(\s)", r"\1\\\2\3", line)
    return re.sub(r"^([#+\-=:~|])", r"\\\1", line)


def indent(s, n=4):
    return "\n".join(" " * n + x if x.strip() else "" for x in s.split("\n"))


class Converter:
    def __init__(self, source, excluded, asset_dir, md_dir):
        self.src, self.excluded, self.assets, self.md_dir, self.store = source, excluded, asset_dir, md_dir, []

    # images
    def img(self, el):
        src = el.get("src") or el.get("data-src") or ""
        if not src:
            return ""
        url = urljoin(self.src, src).replace(" ", "%20")
        if DECOR.search(url) and not el.get("alt", "").strip():
            stats["decorative icons dropped"] += 1
            return ""
        alt = re.sub(r"\s+", " ", re.sub("\ue000(\\d+)\ue001", lambda m: self.store[int(m[1])][1], el.get("alt", ""))).strip()
        label = re.sub(r"[\[\]\\`*_$<>|\"]", "", alt)
        if url in self.excluded:
            stats["images linked instead of copied"] += 1
            return f"[:material-image-outline: Figure{': ' + label if label else ''} (view at CEMC)]({url}){{ .figure-link }}"
        f = fetch(url)
        if not f:
            missing.append(url)
            return f"[Figure: {label or 'image'}]({url})"
        dest = self.assets / f.name
        if not dest.exists():
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(slim(f), dest)
        stats["images included"] += 1
        rel = Path(*([".."] * len(self.md_dir.relative_to(self.assets.parents[2]).parts))) / dest.relative_to(self.assets.parents[2])
        return f"![{label}]({rel.as_posix()})"

    # inline
    def inline(self, node, table=False):
        out = []
        for c in ([node] if isinstance(node, NavigableString) else node.children):
            if isinstance(c, NavigableString):
                out.append(self.math(esc(re.sub(r"[ \t\r\n\u00a0]+", " ", str(c))), table))
                continue
            if c.name in ("script", "style", "button", "svg"):
                continue
            if c.name == "br":
                out.append("<br>" if table else "\\\n")
            elif c.name == "img":
                out.append(self.img(c))
            elif c.name in ("strong", "b", "em", "i"):
                t = self.inline(c, table)
                mark = "**" if c.name in ("strong", "b") else "*"
                core = t.strip().strip("\\").strip()
                if not core or "\n" in core or core.startswith("*") or core.endswith("*"):
                    out.append(t)
                else:
                    out.append((" " if t[:1].isspace() else "") + mark + core + mark + (" " if t[-1:].isspace() else ""))
            elif c.name in ("sup", "sub", "u"):
                t = self.inline(c, table).strip()
                out.append(f"<{c.name}>{t}</{c.name}>" if t else "")
            elif c.name == "a" and c.get("href") and not c["href"].startswith(("#", "javascript")):
                t = self.inline(c, table).strip()
                if t and "](" in t:
                    out.append(t)
                elif t:
                    out.append(f"[{t}]({quote(urljoin(self.src, c['href'].strip()), safe=':/?&=#%+,;@~!')})")
            elif "sr-only" in (c.get("class") or []):
                continue
            else:
                out.append(self.inline(c, table))
        return "".join(out)

    def math(self, s, table=False, html=False):
        def join(m):
            ids = [int(i) for i in re.findall(r"\d+", m[0])]
            if any(self.store[i][0] for i in ids):
                return m[0]
            self.store.append((False, " ".join(self.store[i][1] for i in ids)))
            return f"\ue000{len(self.store) - 1}\ue001"
        s = re.sub(r"\\\$(?=\ue000)", "&#36;", s)             # a dollar sign right before a formula
        s = re.sub("(?:\ue000\\d+\ue001){2,}", join, s)

        def sub(m):
            display, body = self.store[int(m[1])]
            stats["formulas"] += 1
            if html:
                t = rf"\[{body}\]" if display else rf"\({body}\)"
                # Entities keep Markdown from reading \\, _ and * inside nested HTML.
                for ch in "&\\_*`[]$":
                    t = t.replace(ch, f"&#{ord(ch)};" if ch != "&" else "&amp;")
                return t
            if table:
                body = body.replace(r"\|", r"\Vert ").replace("|", r"\vert ")
                return f"${body}$"
            return f"\n\n$$\n{body}\n$$\n\n" if display else f"${body}$"
        return re.sub("\ue000(\\d+)\ue001", sub, s)

    def para(self, s):
        s = re.sub(r"[ \t]+\n", "\n", re.sub(r"[ \t]{2,}", " ", s))
        parts = []
        for p in re.split(r"\n\s*\n", s):
            p = p.strip().strip("\\").strip() if not p.strip().startswith("$$") else p.strip()
            p = re.sub(r"\n[ \t]+", "\n", p)
            if p:
                parts.append(p if p.startswith("$$") else esc_start(p))
        return parts

    # blocks
    def blocks(self, node, depth=0):
        out, run = [], []

        def flush():
            if run:
                t = "".join(run)
                run.clear()
                out.extend(self.para(t))
        for c in list(node.children):
            if isinstance(c, NavigableString):
                run.append(self.inline(c))
                continue
            if c.name in ("script", "style", "nav", "button", "svg", "input", "link"):
                continue
            has_block = c.name in BLOCK or c.find(list(BLOCK)) is not None
            if not has_block:
                run.append(self.one_inline(c))
                continue
            flush()
            out.extend(self.block(c, depth))
        flush()
        return out

    def one_inline(self, c):
        holder = BeautifulSoup("", "lxml").new_tag("x")
        nxt = c.next_sibling
        parent = c.parent
        holder.append(c)               # moves the tag; put it back to keep the tree intact
        t = self.inline(holder)
        nxt.insert_before(c) if nxt is not None else parent.append(c)
        return t

    def block(self, c, depth):
        cls = set(c.get("class") or [])
        n = c.name
        if "cel-tabs-loading" in cls or "cel_copyright" in cls or c.get("aria-hidden") == "true":
            return []
        if re.fullmatch(r"h[1-6]", n):
            t = re.sub(r"\s+", " ", self.inline(c)).replace("\\ ", " ").strip().strip("*").strip()
            return [("H", int(n[1]), t)] if t else []
        if n == "p":
            if c.find(["ul", "ol", "table", "iframe", "video"]):
                return self.kids(c, depth)
            ps = self.para(self.inline(c))
            if cls & {"citation", "copyright", "credit-line"} and ps:
                return [f"<small>{' '.join(ps)}</small>"] if "\n" not in "".join(ps) else ps
            return ps
        if n in ("ul", "ol"):
            return self.list(c, depth)
        if n == "table":
            return [self.table(c)]
        if n == "hr":
            return []
        if n == "iframe":
            return self.iframe(c)
        if n == "video":
            return [f"[:material-play-circle-outline: Watch the video at CEMC]({self.src}){{ .md-button }}"]
        if n == "details":
            sm = c.find("summary")
            title = re.sub(r"\s+", " ", sm.get_text(" ", strip=True)) if sm else "Details"
            title = re.sub("\ue000(\\d+)\ue001", lambda m: f"${self.store[int(m[1])][1]}$", title).replace('"', "'")
            if sm:
                sm.extract()
            if re.search("credits? *&? *copyright", title, re.I):
                return []
            kind = "success" if re.search("answer|solution", title, re.I) else "note"
            return self.box(f'??? {kind} "{title or "Details"}"', self.blocks(c, depth))
        if n == "blockquote":
            b = self.flat(self.blocks(c, depth))
            return ["\n".join("> " + x for x in b.split("\n"))] if b else []
        if "LG" in cls or "LS" in cls:
            inner = self.blocks(c, depth)
            title = "Lesson goals" if "LG" in cls else "Lesson summary"
            inner = [b for b in inner if not re.fullmatch(r"\**lesson (goals?|summary)\**:?", (b[2] if isinstance(b, tuple) else b).strip(), re.I)]
            return self.box(f'!!! abstract "{title}"', inner)
        if any(x.startswith(("mSlide-block-type", "Box")) for x in cls) or cls & {"accent-box-blue-light", "accent-box-orange-light", "custom-div-four"}:
            inner = self.blocks(c, depth)
            return self.box('!!! info ""', inner)
        return self.kids(c, depth)

    def kids(self, c, depth):
        return self.blocks(c, depth)

    def box(self, head, inner):
        body = self.flat(inner, bold_headings=True)
        return [head + "\n\n" + indent(body)] if body.strip() else []

    def flat(self, blocks, bold_headings=True):
        return "\n\n".join(f"**{b[2]}**" if isinstance(b, tuple) else b for b in blocks if b)

    def iframe(self, c):
        src = urljoin(self.src, c.get("src") or c.get("data-src") or "")
        m = re.search(r"geogebra\.org/(?:material/iframe/id|m)/(\w+)", src)
        if m:
            stats["geogebra embeds"] += 1
            h = re.search(r"/height/(\d+)", src)
            w = re.search(r"/width/(\d+)", src)
            ratio = f"{w[1]} / {h[1]}" if w and h else "4 / 3"
            return [f'<div class="applet" style="aspect-ratio: {ratio}"><iframe src="{src}" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>',
                    f"[Open this activity in GeoGebra](https://www.geogebra.org/m/{m[1]})"]
        return [f"[Open the interactive activity]({src})"] if src.startswith("http") else []

    def list(self, c, depth):
        items = [x for x in c.children if isinstance(x, Tag)]
        if c.name == "ol":
            style = " ".join([c.get("type") or "", c.get("style") or "", " ".join(c.get("class") or [])]).lower()
            if "roman" in style or c.get("type") in ("i", "I"):
                kind = "i"
            elif "alpha" in style or c.get("type") in ("a", "A"):
                kind = "a"
            elif "decimal" in style or c.get("type") == "1":
                kind = "1"
            else:
                level = len([p for p in c.parents if p.name == "ol"])
                kind = "1ai"[min(level, 2)]
            try:
                n = int(c.get("start") or 1)
            except ValueError:
                n = 1
        res = []
        for li in items:
            if li.name != "li":
                body = self.flat(self.blocks(li, depth + 1) if li.name not in ("ul", "ol") else self.list(li, depth + 1))
                if body and res:
                    res[-1] += "\n\n" + indent(body)
                continue
            if c.name == "ol" and (li.get("value") or "").isdigit():
                n = int(li["value"])
            body = self.flat(self.blocks(li, depth + 1)) or "&nbsp;"
            mark = "-" if c.name == "ul" else marker(kind, n)
            if c.name == "ol":
                n += 1
            if body.startswith(("$$", "!!!", "???", "- ", "|", "<div", "<table")) or re.match(r"\w{1,5}\. ", body):
                body = "&nbsp;\n\n" + body
            ls = indent(body).lstrip()
            res.append(f"{mark} ".ljust(4) + ls)
        if not res:
            return []
        loose = any("\n\n" in r for r in res)
        # A comment keeps this list from merging with a neighbouring one.
        return ["<!-- -->", ("\n\n" if loose else "\n").join(res)]

    def table(self, t):
        rows = [r for r in t.find_all("tr") if r.find_parent("table") is t]
        cells = [[x for x in r.find_all(["td", "th"], recursive=False)] for r in rows]
        cells = [r for r in cells if r]
        if not cells:
            return ""
        width = max(len(r) for r in cells)
        simple = all(len(r) == width for r in cells) and not any(
            x.get("rowspan", "1") not in ("1", "") or x.get("colspan", "1") not in ("1", "") or x.find(["ul", "ol", "table", "iframe", "details"])
            for r in cells for x in r) and not any(self.store[int(i)][0] or "array" in self.store[int(i)][1]
                                                    for i in re.findall("\ue000(\\d+)\ue001", str(t)))
        cap = t.find("caption")
        head = [f"**{self.inline(cap).strip()}**"] if cap and cap.get_text(strip=True) else []
        if simple:
            def cell(x):
                ps = [self.inline(p, True).strip() for p in x.find_all("p")] if x.find("p") else [self.inline(x, True).strip()]
                return re.sub(r"(<br>)+$", "", "<br>".join(p for p in ps if p)).replace("|", "\\|").replace("\n", " ") or " "
            md = [[cell(x) for x in r] for r in cells]
            has_head = all(x.name == "th" for x in cells[0]) or bool(t.find("thead"))
            if not has_head:
                md.insert(0, [" "] * width)
            lines = ["| " + " | ".join(r) + " |" for r in md]
            lines.insert(1, "|" + " --- |" * width)
            return "\n\n".join(head + ["\n".join(lines)])
        stats["complex tables kept as HTML"] += 1
        return "\n\n".join(head + [self.html_table(t)])

    def html_table(self, t):
        def ser(x):
            if isinstance(x, NavigableString):
                return self.math(re.sub(r"\s+", " ", str(x)).replace("&", "&amp;").replace("<", "&lt;"), html=True)
            if x.name in ("script", "style", "caption"):
                return ""
            if x.name == "img":
                md = self.img(x)
                m = re.match(r"!\[(.*?)\]\((.*?)\)$", md)
                if m:      # raw HTML paths are not rewritten by MkDocs, and pages are served one folder deeper
                    return f'<img alt="{m[1]}" src="../{m[2]}">'
                m = re.match(r"\[(?::[\w-]+: )?(.*?)\]\((.*?)\)", md)
                return f'<a class="figure-link" href="{m[2]}">{m[1]}</a>' if m else ""
            inner = "".join(ser(k) for k in x.children)
            keep = "".join(f' {k}="{x[k]}"' for k in ("rowspan", "colspan") if x.get(k))
            if x.name == "br":
                return "<br>"
            if x.name in ("table", "thead", "tbody", "tr", "td", "th", "ul", "ol", "li", "p", "strong", "em", "sup", "sub"):
                return f"<{x.name}{keep}>{inner}</{x.name}>"
            return inner
        return re.sub(r"\n+", " ", ser(t))

    # sections
    def section(self, html, base, title):
        body = protect(html, self.store)
        return self.finish(body, base, title)

    def finish(self, body, base, title):
        bl = self.blocks(body)
        norm = lambda s: re.sub(r"\W+", "", s.lower())
        skip = {norm(title), "exercises", "answers", "solutions", "answersandsolutions", "alternativeformat", "partialsolutions",
                norm(title) + "alternativeformat", "alternativeformat" + norm(title)}
        bl = [b for b in bl if not (isinstance(b, tuple) and (norm(b[2]) in skip or b[2].lower().startswith("alternative format")))]
        levels = sorted({b[1] for b in bl if isinstance(b, tuple)})
        out, i = [], 0
        while i < len(bl):
            b = bl[i]
            if isinstance(b, tuple):
                # Hide the answers to "check your understanding" questions until they are clicked.
                if re.fullmatch(r"answers?|feedback|solutions?", b[2].strip(), re.I) and i + 1 < len(bl):
                    j, inner = i + 1, []
                    while j < len(bl) and not (isinstance(bl[j], tuple) and bl[j][1] <= b[1]
                                               and not (b[2].lower().startswith("answer") and bl[j][2].lower() == "feedback")):
                        inner.append(bl[j])
                        j += 1
                    if inner:
                        out += self.box(f'??? success "{b[2].strip()}"', inner)
                        i = j
                        continue
                out.append("#" * min(6, base + levels.index(b[1])) + " " + b[2])
            else:
                out.append(b)
            i += 1
        while out and out[0] == "<!-- -->":
            out.pop(0)
        return "\n\n".join(x for x in out if x)


def marker(kind, n):
    if kind == "1":
        return f"{n}."
    if kind == "a":
        return (chr(96 + n) if n <= 26 else "a" + chr(96 + n - 26)) + "."
    s = ""
    for v, r in ((10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")):
        while n >= v:
            s, n = s + r, n - v
    return s + "."


# ---------------------------------------------------------------- image cache
def cache_path(url):
    stem = re.sub(r"[^\w.-]+", "-", re.sub(r"%[0-9A-F]{2}", "-", url.split("?")[0].rsplit("/", 1)[-1]))
    return IMG_DIR / f"{hashlib.md5(url.encode()).hexdigest()[:8]}-{stem}"


def fetch(url):
    p = cache_path(url)
    return p if p.exists() and p.stat().st_size else None


def slim(p):
    """PNG: at most 1400 px wide, and a palette when that loses no colours. Other formats are untouched."""
    if p.suffix.lower() != ".png":
        return p
    out = CACHE / "slim" / p.name
    if not out.exists():
        out.parent.mkdir(exist_ok=True)
        try:
            im = Image.open(p)
            im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "PA") or "transparency" in im.info else "RGB")
            if im.width > 1400:
                im = im.resize((1400, round(im.height * 1400 / im.width)), Image.Resampling.LANCZOS)
            if im.mode == "RGB" and im.getcolors(256):
                im = im.convert("P", palette=Image.Palette.ADAPTIVE, colors=256)
            im.save(out, "PNG", optimize=True)
        except OSError:
            return p
        if out.stat().st_size >= p.stat().st_size:
            shutil.copyfile(p, out)
    return out


def prefetch(workers=4):
    urls = set()
    for f in CONTENT.glob("*/*.json"):
        j = json.loads(f.read_text())
        for s in j["sections"]:
            for src in re.findall(r'<img[^>]*?\ssrc="([^"]+)"', s["html"]):
                u = urljoin(j["source"], src.replace("&amp;", "&")).replace(" ", "%20")
                if not DECOR.search(u) and not fetch(u):
                    urls.add(u)
    if not urls:
        return
    print(f"downloading {len(urls)} images", flush=True)
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    ses, bundle = requests.Session(), hive_bundle()

    def get(u):
        # The CDN carries the same files as /web/<class>/Public_Html/ and is built for this load.
        cdn = re.sub(r"^https://courseware\.cemc\.uwaterloo\.ca/web/(\w+)/Public_Html/",
                     r"https://content-cdn.mobius.cloud/cemc_prod_8941053c/\1/", u)
        why = ""
        for n, link in enumerate((cdn, cdn, u, u)):
            try:
                r = ses.get(link, timeout=60, verify=bundle)
                if r.ok and not r.headers.get("content-type", "").startswith("text/html"):
                    cache_path(u).write_bytes(r.content)
                    return
                why = f"{r.status_code} {r.headers.get('content-type')}"
                if r.status_code == 404 and link == u:
                    break
            except requests.RequestException as e:
                why = type(e).__name__
            time.sleep(n)
        print(f"  no image ({why}): {u}", flush=True)
    with ThreadPoolExecutor(workers) as ex:
        list(ex.map(get, sorted(urls)))


# ---------------------------------------------------------------- pages
def page(title, source, course, body, extra=""):
    q = lambda s: json.dumps(s, ensure_ascii=False)
    return (f"---\ntitle: {q(title)}\nsource: {q(source)}\ncourse: {q(course)}\n{extra}---\n\n"
            f"# {esc(title)}\n\n{body.strip()}\n")


def clean_unit(u):
    u = re.sub(r"^Unit \d+:\s*", "", u)
    return re.sub(r"\s*\((N|G|A|D)\)$", "", u).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-fetch", action="store_true", help="use only images already downloaded")
    ap.add_argument("--fetch-only", action="store_true", help="download images, then stop")
    ap.add_argument("--images", choices=["safe", "all"], default="safe")
    a = ap.parse_args()
    docs = ROOT / ("docs" if a.images == "safe" else "private/docs")
    if not a.no_fetch:
        prefetch()
    if a.fetch_only:
        return
    if a.images == "all" and (ROOT / "docs").exists():      # hand-written pages, styles and scripts
        for f in (ROOT / "docs").rglob("*"):
            rel = f.relative_to(ROOT / "docs")
            if f.is_file() and rel.parts[0] not in GRADES and rel.parts[:2] != ("assets", "cemc"):
                (docs / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(f, docs / rel)
    for g in GRADES:
        shutil.rmtree(docs / g, ignore_errors=True)
    shutil.rmtree(docs / "assets/cemc", ignore_errors=True)

    skip = image_rights.excluded(CONTENT, fetch) if a.images == "safe" else set()
    courses = json.loads((ROOT / "tools/courses.json").read_text())
    tree = defaultdict(lambda: defaultdict(list))      # (grade, course slug) -> unit -> pages
    titles = {c["slug"]: c["title"] for c in courses}

    def write(grade, course, un, unit, ln, title, source, body, intro=""):
        udir = docs / grade / course / f"{un:02d}-{slugify(unit)}"
        udir.mkdir(parents=True, exist_ok=True)
        name = f"{ln:02d}-{slugify(re.sub(r'^Lesson [0-9]+: *', '', title))}.md"
        (udir / name).write_text(page(title, source, titles.get(course, course), body), encoding="utf-8")
        tree[grade, course][(un, unit, intro, udir)].append((ln, title, name))
        stats["pages"] += 1

    for c in courses:
        assets = docs / "assets/cemc" / c["slug"]
        for f in sorted((CONTENT / c["slug"]).glob("*.json")):
            j = json.loads(f.read_text())
            unit = clean_unit(j["unit"])
            if c["platform"] == "hive":
                store = []
                body = protect(j["sections"][0]["html"], store)
                targets = [("teacher-resources", body)]
                if "Teacher" not in unit:
                    tabs = {}
                    for h in body.find_all("h2"):
                        m = re.fullmatch(r"Grade ([456])|Teachers?", h.get_text(strip=True))
                        panel = h.find_parent(class_="cel-tab-panel")
                        if m and panel:
                            tabs.setdefault(f"grade-{m[1]}" if m[1] else "teacher-resources", panel)
                    targets = list(tabs.items())
                    if not targets:
                        print("no grade tabs found:", f.name)
                for grade, el in targets:
                    udir = docs / grade / c["slug"] / f"{j['unit_no']:02d}-{slugify(unit)}"
                    k = Converter(j["source"], skip, assets, udir)
                    k.store = store
                    md = k.finish(el, 2, j["title"])
                    md = re.sub(r"^## (Grade [456]|Teachers?)\n+", "", md)
                    if md.strip():
                        write(grade, c["slug"], j["unit_no"], unit, j["lesson_no"], j["title"], j["source"], md)
                continue
            udir = docs / c["grade"] / c["slug"] / f"{j['unit_no']:02d}-{slugify(unit)}"
            k = Converter(j["source"], skip, assets, udir)
            parts = []
            single = len(j["sections"]) == 1
            for s in j["sections"]:
                md = k.section(s["html"], 2 if single or s["name"] == "Lesson" else 3, j["title"])
                if not md:
                    continue
                if re.match("answer|solution", s["name"], re.I):
                    md = re.sub(r"^#{2,6} (.+)$", r"**\1**", md, flags=re.M)
                    parts.append(f'??? success "{s["name"]}"\n\n{indent(md)}')
                elif single or s["name"] == "Lesson":
                    parts.append(md)
                else:
                    parts.append(f"## {s['name']}\n\n{md}")
            write(c["grade"], c["slug"], j["unit_no"], unit, j["lesson_no"], j["title"], j["source"],
                  "\n\n".join(parts), j.get("unit_intro") or "")

    # folder titles, order and overview pages
    for (grade, course), units in tree.items():
        cdir = docs / grade / course
        lines = []
        for (un, unit, intro, udir), pages in sorted(units.items(), key=lambda x: x[0][0]):
            (udir / ".nav.yml").write_text(f"title: {json.dumps(unit, ensure_ascii=False)}\n", encoding="utf-8")
            lines += [f"## {esc(unit)}", re.sub(r"\\[()]", "$", intro).strip()] if intro else [f"## {esc(unit)}"]
            lines.append("\n".join(f"- [{esc(t)}]({udir.name}/{n})" for _, t, n in sorted(pages)))
        title = "Mathematics" if course == "grade-4-5-6-mathematics" else titles[course]
        (cdir / ".nav.yml").write_text(f"title: {json.dumps(title)}\n", encoding="utf-8")
        (cdir / "index.md").write_text(f"---\ntitle: {json.dumps(title)}\n---\n\n# {title}\n\n" + "\n\n".join(lines) + "\n", encoding="utf-8")
    for g, name in GRADES.items():
        if not (docs / g).exists():
            continue
        cs = [c["slug"] for c in courses if (g, c["slug"]) in tree]
        nav = [f"title: {json.dumps(name, ensure_ascii=False)}", "nav:", "  - index.md"] + [f"  - {s}" for s in cs]
        (docs / g / ".nav.yml").write_text("\n".join(nav) + "\n", encoding="utf-8")
        body = []
        for s in cs:
            n = sum(len(p) for p in tree[g, s].values())
            t = "Mathematics" if s == "grade-4-5-6-mathematics" else titles[s]
            body.append(f"- [**{t}**]({s}/index.md): {len(tree[g, s])} unit{'s' * (len(tree[g, s]) != 1)}, {n} lessons")
        (docs / g / "index.md").write_text(f"---\ntitle: {json.dumps(name, ensure_ascii=False)}\n---\n\n# {name}\n\n" + "\n".join(body) + "\n", encoding="utf-8")

    print(f"wrote {docs.relative_to(ROOT)}:", dict(stats))
    if missing:
        print(f"{len(set(missing))} images could not be downloaded and are linked:", *sorted(set(missing))[:20], sep="\n  ")


if __name__ == "__main__":
    main()
