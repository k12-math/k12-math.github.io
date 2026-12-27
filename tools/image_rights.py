"""Decide which images may be copied into the public site.

CEMC's licence covers its own work, not the stock art inside it. An image is left out when
  * its file name, or the credit line that follows it, names a stock library;
  * a subject in a stock credit on the page ("Basketball - name/iStock") matches its name or description;
  * it is a photograph with no free-licence credit after it;
  * it is in the Grade 4-6 course.
Figures listed in cemc_figures.txt were checked by eye and are always kept.
An image left out once is left out everywhere. When unsure, leave it out.
"""
import json, re, warnings
from pathlib import Path
from urllib.parse import urljoin

from bs4 import BeautifulSoup
from PIL import Image

STOCK = re.compile(r"iStock|Getty|Thinkstock|Shutterstock|DigitalVision|\bE\+|Hemera|Photodisc|Stockbyte|Google Maps", re.I)
FREE = re.compile(r"Pixabay|Unsplash|Pexels|Wikimedia|Creative Commons|\bCC[ -](BY|0)|Public Domain|NASA", re.I)
CREDIT = re.compile(r"^\W*(sources?|image|photo|credit|adapted)\b.{0,3}:|" + STOCK.pattern + "|" + FREE.pattern, re.I | re.S)
FIGURES = {x.strip() for x in (Path(__file__).parent / "cemc_figures.txt").read_text().splitlines() if x[:1] != "#"}
COMMON = {"image", "photo", "source", "sources", "graph", "line", "circle", "table", "number", "point", "square", "triangle", "house"}


def image_url(base, img):
    return urljoin(base, img.get("src") or img.get("data-src") or "").replace(" ", "%20")


def photo(path):
    if not path:
        return False
    ext = path.suffix.lower()
    if ext in (".jpg", ".jpeg"):
        return True
    if ext == ".svg":
        return bool(re.search(rb"data:image/(jpe?g|png)", path.read_bytes()))
    if ext == ".png":
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                im = Image.open(path).convert("RGB")
        except OSError:
            return False
        im.thumbnail((200, 200), Image.Resampling.NEAREST)
        b = im.tobytes()
        return len({(b[i] >> 4, b[i + 1] >> 4, b[i + 2] >> 4) for i in range(0, len(b), 3)}) > 350
    return False


def excluded(content, fetch):
    out, kept_photos = set(), {}
    for f in sorted(content.glob("*/*.json")):
        j = json.loads(f.read_text())
        hive = "hive.uwaterloo.ca" in j["source"]
        for s in j["sections"]:
            body = BeautifulSoup(s["html"], "lxml")
            run, stock_words, images = [], set(), []
            for el in body.find_all(["img", "p", "h1", "h2", "h3", "h4", "h5", "figcaption", "li", "td", "div"]):
                if el.name == "img":
                    u = image_url(j["source"], el)
                    images.append((u, el))
                    run.append((u, el))
                    if hive or STOCK.search(u):
                        out.add(u)
                    continue
                if el.name[0] == "h":
                    run = []
                    continue
                if hive or el.find(["p", "div", "li", "td"]):
                    continue
                t = re.sub(r"\s+", " ", el.get_text(" ", strip=True))
                if not t or not CREDIT.search(t[:400]) or len(t) > 900:
                    if len(t) > 160 and run:      # real prose separates an image from a later credit
                        run = run[-1:]
                    continue
                own = [(image_url(j["source"], i), i) for i in el.find_all("img")]
                near = own or run
                if STOCK.search(t):
                    several = len(re.findall(STOCK, t)) > 1 or t.lower().startswith("sources")
                    out.update(u for u, _ in (near if several else near[-1:]))
                    for subject in re.findall(r"([A-Za-z][A-Za-z' ]{2,40}?)\s*[-–]\s*[^;,-]+?/\s*(?:iStock|E\+|DigitalVision|Getty|Thinkstock)", t):
                        stock_words.update(w for w in re.findall(r"[a-z]{4,}", subject.lower()) if w not in COMMON)
                elif FREE.search(t):
                    for u, _ in near:
                        kept_photos[u] = True
                run = []
            for u, el in images:
                name = (u.rsplit("/", 1)[-1] + " " + el.get("alt", "")).lower()
                if any(w.rstrip("s") in name for w in stock_words) and u not in kept_photos:
                    out.add(u)
                if not hive and u not in kept_photos and u not in out:
                    kept_photos.setdefault(u, None)
    for u, free in kept_photos.items():
        if not free and photo(fetch(u)):
            out.add(u)
    return {u for u in out if u not in FIGURES and not ("hive.uwaterloo.ca" in u and u.rsplit("/", 1)[-1] in FIGURES)}
