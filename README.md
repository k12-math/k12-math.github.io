# K-12 Math

Source for a static mathematics site covering Grades 4–12, built with MkDocs Material and KaTeX.

| Path | What it holds |
| --- | --- |
| `content/` | Downloaded lessons as JSON, one file per lesson, with LaTeX kept |
| `docs/` | Markdown site source; folders become the tree on the left |
| `tools/scrape.py` | CEMC courseware → JSON |
| `tools/build_docs.py` | JSON → Markdown and images |
| `tools/build_pdf.py` | Built HTML → one PDF per lesson, except in the `no_pdf` folders listed in `mkdocs.yml` |
| `tools/check_math.js` | Checks that KaTeX can render every formula |
| `tools/check_content.py` | Checks that no lesson text was lost |
| `tools/image_rights.py` | Decides which images may be published |
| `tools/cemc_figures.txt` | Grade 4–6 figures approved for the public site |

## Build

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/playwright install chromium
.venv/bin/python tools/build_docs.py     # only after changing content/ or tools/
.venv/bin/mkdocs build --strict
.venv/bin/python tools/build_pdf.py
.venv/bin/python -m http.server -d site 8000
```

`build_docs.py` replaces `docs/grade-*`, `docs/teacher-resources` and `docs/assets/cemc`, so edit the JSON or the script rather than those files. Everything else in `docs/` is hand-written.

`build_docs.py --images all` writes a copy with every image to `private/`, which Git ignores. It includes third-party stock art, so do not publish it. Build it with `mkdocs build -f mkdocs.private.yml`.

## Graphs

````markdown
```geogebra
f(x) = x^2
```

```desmos
https://www.desmos.com/calculator/<id of a saved graph>
```
````

## Licence

Lessons are adapted from [CEMC Courseware](https://cemc.uwaterloo.ca/resources/courseware), University of Waterloo, under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit the source, and do not use them commercially.
