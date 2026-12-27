// Equations (KaTeX), GeoGebra and Desmos blocks.
(function () {
  function math() {
    renderMathInElement(document.querySelector(".md-container") || document.body, {
      delimiters: [
        { left: "\\[", right: "\\]", display: true },
        { left: "\\(", right: "\\)", display: false }
      ],
      throwOnError: false
    });
  }

  // ```geogebra — one GeoGebra command per line
  function geogebra() {
    var nodes = document.querySelectorAll("div.geogebra");
    if (!nodes.length) return;
    var s = document.createElement("script");
    s.src = "https://www.geogebra.org/apps/deployggb.js";
    s.onload = function () {
      nodes.forEach(function (el, i) {
        var lines = el.textContent.trim().split("\n");
        el.textContent = "";
        var box = document.createElement("div");
        box.id = "ggb-" + i;
        el.appendChild(box);
        new GGBApplet({
          appName: "graphing", id: "ggbApplet" + i, width: el.clientWidth, height: 420,
          showToolBar: false, showAlgebraInput: true, showMenuBar: false, showResetIcon: true,
          showKeyboardOnFocus: false, preventFocus: true,
          appletOnLoad: function (api) { lines.forEach(function (l) { if (l.trim()) api.evalCommand(l.trim()); }); }
        }, true).inject(box.id);
      });
    };
    document.head.appendChild(s);
  }

  // ```desmos — the link of a saved Desmos graph
  function desmos() {
    document.querySelectorAll("div.desmos").forEach(function (el) {
      var m = el.textContent.match(/desmos\.com\/(calculator|geometry|3d)\/(\w+)/);
      if (!m) return;
      var f = document.createElement("iframe");
      f.src = "https://www.desmos.com/" + m[1] + "/" + m[2] + "?embed";
      f.title = "Desmos graph";
      f.loading = "lazy";
      el.textContent = "";
      el.appendChild(f);
    });
  }

  math(); geogebra(); desmos();
  document.documentElement.dataset.ready = "1";   // the PDF script waits for this
})();
