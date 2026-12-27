// Render every formula in the built site with KaTeX: node tools/check_math.js [site]
const fs = require("fs"), path = require("path");
const root = path.join(__dirname, ".."), site = path.join(root, process.argv[2] || "site");
const katex = require(path.join(root, "docs/assets/katex/katex.min.js"));
const un = s => s.replace(/&#(\d+);/g, (m, c) => String.fromCharCode(c)).replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&nbsp;/g, " ").replace(/&amp;/g, "&");
const un0 = s => s.replace(/&#(\d+);/g, (m, c) => String.fromCharCode(c));
let n = 0, bad = new Map(), stray = [];
(function walk(d) {
  for (const f of fs.readdirSync(d, { withFileTypes: true })) {
    const p = path.join(d, f.name);
    if (f.isDirectory()) walk(p);
    else if (f.name === "index.html") {
      const h = un0((fs.readFileSync(p, "utf8").match(/<article[\s\S]*?<\/article>/) || [""])[0]);
      const rest = h.replace(/\\\(([\s\S]+?)\\\)|\\\[([\s\S]+?)\\\]/g, (m, a, b) => {
        n++;
        try { katex.renderToString(un(a || b), { displayMode: !a, strict: "ignore" }); }
        catch (e) { const k = e.message.split(" at position")[0].slice(0, 90); if (!bad.has(k)) bad.set(k, []); bad.get(k).push([path.relative(site, p), un(a || b).slice(0, 220)]); }
        return "";
      }).replace(/<[^>]+>/g, " ");
      const m = rest.match(/.{0,40}\\(?:dfrac|frac|begin|sqrt|times|text)\b.{0,60}/);
      if (m) stray.push([path.relative(site, p), m[0]]);
    }
  }
})(site);
let total = 0; for (const v of bad.values()) total += v.length;
console.log(`${n} formulas, ${total} errors, ${stray.length} pages with stray LaTeX`);
for (const [k, v] of [...bad].sort((a, b) => b[1].length - a[1].length)) console.log(v.length, k, "\n   ", v[0].join("  "));
stray.slice(0, 8).forEach(x => console.log("stray", x.join("  ")));
process.exit(total + stray.length ? 1 : 0);
