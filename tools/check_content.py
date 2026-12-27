#!/usr/bin/env python3
"""Compare the words in each downloaded lesson with the Markdown made from it."""
import json, re, sys
from collections import Counter, defaultdict
from pathlib import Path

from bs4 import BeautifulSoup

sys.path.insert(0, str(Path(__file__).parent))
from build_docs import CONTENT, MATH, ROOT

words = lambda t: Counter(re.findall(r"[a-z]{4,}", t.lower()))
made = defaultdict(Counter)
for f in (ROOT / "docs").rglob("*.md"):
    t = f.read_text()
    m = re.search(r'^source: "(.+)"$', t, re.M)
    if m:
        made[m[1]] += words(t)
low = []
for f in sorted(CONTENT.glob("*/*.json")):
    j = json.loads(f.read_text())
    src = Counter()
    for s in j["sections"]:
        d = BeautifulSoup(MATH.sub(" ", s["html"]), "lxml")
        for x in d.select("nav, script, style, button, .cel-tabs-loading, .sr-only, mjx-container"):
            x.decompose()
        src += words(d.get_text(" "))
    total = sum(src.values())
    kept = sum((src & made[j["source"]]).values()) / total if total else 0
    if kept < 0.97:
        low.append((kept, total, f.relative_to(CONTENT).as_posix(), (src - made[j["source"]]).most_common(6)))
low.sort()
print(f"{len(low)} lessons keep less than 97% of their words")
for x in low[:25]:
    print(f"{x[0]:.0%} of {x[1]} words", *x[2:])
sys.exit(bool(low))
