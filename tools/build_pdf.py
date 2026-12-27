#!/usr/bin/env python3
"""Print every built lesson page to <lesson>/lesson.pdf. Run after `mkdocs build`.

  python tools/build_pdf.py                       # site/
  python tools/build_pdf.py --site private/site
  python tools/build_pdf.py --only grade-12       # paths containing this text
Lessons whose HTML has not changed since the last run are taken from .cache/pdf.
"""
import argparse, asyncio, hashlib, re, shutil, sys, threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pikepdf
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent
FOOT = ('<div style="font-size:7px;width:100%;padding:0 1.5cm;display:flex;justify-content:space-between;color:#555">'
        '<span>CEMC, University of Waterloo, CC BY-NC 4.0 (adapted)</span>'
        '<span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')


class Server(ThreadingHTTPServer):
    def handle_error(self, request, client_address):
        if not isinstance(sys.exc_info()[1], ConnectionError):      # the browser cancelled a request
            super().handle_error(request, client_address)


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def key(html, css):
    body = re.search(r"<article.*?</article>", html, re.S)
    return hashlib.sha256(((body[0] if body else html) + css).encode()).hexdigest()[:24]


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", default="site")
    ap.add_argument("--only", default="")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    site, cache = (ROOT / a.site).resolve(), ROOT / ".cache/pdf"
    cache.mkdir(parents=True, exist_ok=True)
    css = (site / "assets/css/site.css").read_text() + Path(__file__).read_text()
    pages = [p for p in sorted(site.rglob("index.html")) if a.only in p.as_posix() and "lesson.pdf" in p.read_text()]
    srv = Server(("127.0.0.1", 0), partial(Quiet, directory=str(site)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base, todo, failed, made = f"http://127.0.0.1:{srv.server_port}/", asyncio.Queue(), [], 0
    for p in pages:
        c = cache / (key(p.read_text(), css) + ".pdf")
        if c.exists():
            shutil.copyfile(c, p.with_name("lesson.pdf"))
        else:
            todo.put_nowait((p, c))
    print(f"{len(pages)} lessons, {todo.qsize()} to print", flush=True)

    async with async_playwright() as pw:
        browser = await pw.chromium.launch()

        async def worker():
            nonlocal made
            ctx = await browser.new_context(color_scheme="light")
            # Applets are hidden on paper, so nothing outside the site is needed.
            await ctx.route(lambda u: not u.startswith(base), lambda r: r.abort())
            tab = await ctx.new_page()
            while not todo.empty():
                p, c = todo.get_nowait()
                try:
                    await tab.goto(base + p.parent.relative_to(site).as_posix() + "/", wait_until="load")
                    await tab.wait_for_selector("html[data-ready]", state="attached", timeout=15000)
                    broken = await tab.evaluate("""async () => {
                        document.querySelectorAll('details').forEach(d => d.open = true);
                        document.querySelectorAll('img').forEach(i => i.loading = 'eager');
                        await document.fonts.ready;
                        await Promise.all([...document.images].map(i => i.complete || new Promise(r => i.onload = i.onerror = r)));
                        return [...document.images].filter(i => i.src.startsWith(location.origin) && !i.naturalWidth && !i.naturalHeight).map(i => i.src);
                    }""")
                    if broken:
                        raise RuntimeError(f"images did not load: {broken[:3]}")
                    await tab.pdf(path=str(c), format="Letter", print_background=True, display_header_footer=True,
                                  header_template="<span></span>", footer_template=FOOT, outline=True, tagged=True,
                                  margin={"top": "1.5cm", "bottom": "1.6cm", "left": "1.5cm", "right": "1.5cm"})
                    with pikepdf.open(c, allow_overwriting_input=True) as doc:      # lossless, about 15% smaller
                        doc.save(c, object_stream_mode=pikepdf.ObjectStreamMode.generate, recompress_flate=True)
                    shutil.copyfile(c, p.with_name("lesson.pdf"))
                    made += 1
                except Exception as e:
                    failed.append(f"{p.parent.relative_to(site)}: {e}")
        await asyncio.gather(*(worker() for _ in range(a.jobs)))
        await browser.close()
    print(f"printed {made}, failed {len(failed)}", *failed, sep="\n")
    size = sum(f.stat().st_size for f in site.rglob("*") if f.is_file()) / 1e6
    print(f"site size: {size:.0f} MB (GitHub Pages allows 1000)")
    return bool(failed) or size > 1000


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
