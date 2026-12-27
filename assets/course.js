/* Open-Source Linear Algebra — the script shared by every page.

   1  typeset the mathematics        (KaTeX, from the TeX held in each .tex element)
   2  draw each figure as it scrolls into view
   3  copy buttons on code blocks
   4  one switch that opens or closes every Python lab on the page
   5  "show every solution" in the exercise sections
   6  optional live graphs           (Desmos; off until a key is set in assets/config.js)
   7  3-D lab figures that can be turned (Plotly, fetched only when asked for)

   Nothing here is needed to read a page: without JavaScript the figures are simply
   static and the formulas appear as their TeX source. */
(function () {
  "use strict";
  var doc = document, root = doc.documentElement;

  /* ---------- 1  mathematics ---------- */
  function typeset(scope) {
    if (!window.katex) return false;
    scope.querySelectorAll(".tex:not(.ok)").forEach(function (el) {
      var tex = el.textContent, display = el.classList.contains("display");
      try {
        window.katex.render(tex, el, { displayMode: display, throwOnError: false, strict: "ignore" });
      } catch (e) {
        el.classList.add("bad");
      }
      el.classList.add("ok");
    });
    return true;
  }
  /* if KaTeX did not load, show the TeX source rather than nothing */
  if (!typeset(doc)) root.classList.remove("js");

  /* a displayed formula a little wider than the column is set a little smaller;
     one much wider scrolls sideways (the stylesheet sees to that) */
  function fit(scope) {
    scope.querySelectorAll(".eq").forEach(function (eq) {
      var k = eq.querySelector(".katex-display > .katex");
      if (!k) return;
      k.style.fontSize = "";
      var inner = k.querySelector(".katex-html");
      var need = inner ? inner.scrollWidth : 0, have = eq.clientWidth;
      if (have && need > have) k.style.fontSize = (1.03 * Math.max(0.76, (have - 2) / need)).toFixed(3) + "em";
    });
    /* an inline formula that cannot break and is wider than its line scrolls by itself,
       so that it never widens the whole page */
    scope.querySelectorAll("span.tex.ok").forEach(function (el) {
      el.classList.remove("wide");
      var block = el.closest("p, li, td, th, h2, h3, h4, figcaption, summary, div");
      if (block && block.clientWidth && el.getBoundingClientRect().width > block.clientWidth + 1) el.classList.add("wide");
    });
  }
  fit(doc);
  if (doc.fonts && doc.fonts.ready) doc.fonts.ready.then(function () { fit(doc); });
  var refit;
  window.addEventListener("resize", function () { clearTimeout(refit); refit = setTimeout(function () { fit(doc); }, 200); });
  doc.addEventListener("toggle", function (e) { if (e.target && e.target.open) fit(e.target); }, true);

  /* ---------- 2  figures draw themselves ---------- */
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var boards = Array.prototype.slice.call(doc.querySelectorAll(".board.plot"));
  if (!reduce && "IntersectionObserver" in window) {
    boards.forEach(function (board) {
      board.querySelectorAll("svg.cfig .dr").forEach(function (path) {
        var len = 0;
        if (!path.classList.contains("dash") && !path.classList.contains("dot")) {
          try { len = path.getTotalLength(); } catch (e) { len = 0; }
        }
        if (len) path.style.setProperty("--len", Math.ceil(len) + 1);
        else path.classList.remove("dr");
      });
      board.classList.add("anim");
    });
    var seen = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add("draw"); seen.unobserve(entry.target); }
      });
    }, { threshold: 0.3 });
    boards.forEach(function (board) { seen.observe(board); });
  }

  /* ---------- 3  copy buttons ---------- */
  doc.querySelectorAll(".copy").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var code = btn.closest(".code").querySelector("code").innerText;
      if (!navigator.clipboard) { btn.textContent = "—"; return; }
      navigator.clipboard.writeText(code).then(function () {
        var old = btn.textContent; btn.textContent = "Copied";
        setTimeout(function () { btn.textContent = old; }, 1400);
      }).catch(function () { btn.textContent = "—"; });
    });
  });

  /* ---------- 4  the Python-lab switch ---------- */
  (function () {
    var labs = Array.prototype.slice.call(doc.querySelectorAll("details.pylab"));
    var btn = doc.querySelector(".pytoggle");
    if (!btn) return;
    if (!labs.length) { btn.hidden = true; return; }
    var KEY = "linear-algebra-python-labs", open = false;
    try { open = window.localStorage.getItem(KEY) === "open"; } catch (e) {}
    function apply() {
      labs.forEach(function (d) { d.open = open; });
      btn.setAttribute("aria-pressed", open ? "true" : "false");
      btn.textContent = open ? "Python lab: open" : "Python lab: closed";
    }
    apply();
    btn.addEventListener("click", function () {
      open = !open;
      try { window.localStorage.setItem(KEY, open ? "open" : "closed"); } catch (e) {}
      apply();
    });
  })();

  /* ---------- 5  show or hide every solution in a section ---------- */
  doc.querySelectorAll(".solbar button").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var scope = btn.closest("section") || doc;
      var all = Array.prototype.slice.call(scope.querySelectorAll(".prob > details"));
      var open = btn.getAttribute("aria-pressed") !== "true";
      all.forEach(function (d) { d.open = open; });
      btn.setAttribute("aria-pressed", open ? "true" : "false");
      btn.textContent = open ? "Hide every solution" : "Show every solution";
    });
  });

  /* ---------- 6  optional live graphs ---------- */
  (function () {
    var cfg = window.COURSE_SITE || {}, graphs = window.COURSE_GRAPHS || {};
    var key = String(cfg.desmosApiKey || "").trim();
    try {                                   /* ?desmos=KEY tries a key without editing any file */
      var q = new URLSearchParams(window.location.search).get("desmos");
      if (q) key = q.trim();
    } catch (e) {}
    if (!key) return;
    var version = String(cfg.desmosApiVersion || "v1.11");
    var waiting = null, state = "";         /* "", "loading", "ready", "failed" */

    function loadDesmos(done) {
      if (state === "ready" || window.Desmos) { state = "ready"; done(true); return; }
      if (state === "failed") { done(false); return; }
      if (state === "loading") { waiting.push(done); return; }
      state = "loading"; waiting = [done];
      var s = doc.createElement("script");
      s.src = "https://www.desmos.com/api/" + encodeURIComponent(version) + "/calculator.js?apiKey=" + encodeURIComponent(key);
      s.async = true;
      s.onload = function () { state = window.Desmos ? "ready" : "failed"; waiting.forEach(function (f) { f(state === "ready"); }); };
      s.onerror = function () { state = "failed"; waiting.forEach(function (f) { f(false); }); };
      doc.head.appendChild(s);
    }

    var live = [];                          /* the live graphs on this page, for the self-test below */
    doc.querySelectorAll("figure[data-live]").forEach(function (fig) {
      var spec = graphs[fig.getAttribute("data-live")];
      var board = fig.querySelector(".board");
      if (!spec || !board) return;
      var bar = doc.createElement("div"); bar.className = "livebar";
      var btn = doc.createElement("button");
      btn.type = "button"; btn.className = "livebtn"; btn.textContent = "Explore this graph live";
      btn.setAttribute("aria-pressed", "false");
      bar.appendChild(btn); fig.appendChild(bar);
      var still = null, calc = null;
      live.push({ name: fig.getAttribute("data-live"), spec: spec, btn: btn, calc: function () { return calc; } });

      btn.addEventListener("click", function () {
        if (calc) {                         /* back to the drawn figure */
          calc.destroy(); calc = null;
          board.classList.remove("live"); board.textContent = "";
          board.appendChild(still);
          btn.textContent = "Explore this graph live"; btn.setAttribute("aria-pressed", "false");
          return;
        }
        btn.disabled = true; btn.textContent = "Loading…";
        loadDesmos(function (ok) {
          btn.disabled = false;
          if (!ok) { btn.textContent = "Live graph unavailable"; return; }
          still = board.firstElementChild; board.removeChild(still);
          board.classList.add("live");
          calc = window.Desmos.GraphingCalculator(board, {
            expressionsCollapsed: !spec.open, settingsMenu: false, zoomButtons: true,
            keypad: false, border: false, lockViewport: false
          });
          if (spec.polar) calc.updateSettings({ polarMode: true });
          if (spec.bounds) {
            var b = spec.bounds.slice(), px = null;
            try { px = calc.graphpaperBounds.pixelCoordinates; } catch (e) {}
            if (spec.square && px && px.width && px.height) {   /* keep circles round, showing at least the window asked for */
              var cx = (b[0] + b[1]) / 2, cy = (b[2] + b[3]) / 2;
              var h = (b[1] - b[0]) * px.height / px.width;
              if (h >= b[3] - b[2]) { b[2] = cy - h / 2; b[3] = cy + h / 2; }
              else { var w = (b[3] - b[2]) * px.width / px.height; b[0] = cx - w / 2; b[1] = cx + w / 2; }
            }
            calc.setMathBounds({ left: b[0], right: b[1], bottom: b[2], top: b[3] });
          }
          (spec.expr || []).forEach(function (e, i) {
            var o = { id: "e" + i }, k;
            for (k in e) if (Object.prototype.hasOwnProperty.call(e, k)) o[k] = e[k];
            calc.setExpression(o);
          });
          btn.textContent = "Back to the figure"; btn.setAttribute("aria-pressed", "true");
        });
      });
    });

    /* Self-test: add &livecheck=1 to the address (figures.html has every graph) and each live
       graph on the page is opened in turn; any expression Desmos rejects is listed at the top. */
    if (/[?&]livecheck=/.test(window.location.search) && live.length) {
      var report = doc.getElementById("livecheck");
      if (!report) { report = doc.createElement("div"); report.id = "livecheck"; doc.body.insertBefore(report, doc.body.firstChild); }
      report.hidden = false;
      report.textContent = "Checking " + live.length + " live graphs…";
      var lines = [], at = 0;
      (function next() {
        if (at >= live.length) { report.textContent = "Live graphs checked: " + live.length + "\n" + lines.join("\n"); return; }
        var item = live[at++], tries = 0;
        item.btn.click();
        (function wait() {
          var calc = item.calc();
          if (!calc) {
            if (++tries > 60) { lines.push(item.name + ": did not load"); next(); return; }
            setTimeout(wait, 250); return;
          }
          setTimeout(function () {
            var analysis = calc.expressionAnalysis || {}, bad = [], n = 0, id, k;
            for (id in analysis) {
              n++;
              if (analysis[id] && analysis[id].isError) {
                k = parseInt(id.slice(1), 10);
                bad.push((item.spec.expr[k] ? item.spec.expr[k].latex : id) + "  [" + (analysis[id].errorMessage || "error") + "]");
              }
            }
            lines.push(item.name + ": " + (bad.length ? "ERROR  " + bad.join("   ") : "ok, " + n + " expressions"));
            item.btn.click();               /* back to the drawn figure */
            next();
          }, 1500);
        })();
      })();
    }
  })();

  /* ---------- 7  3-D lab figures ---------- */
  (function () {
    var cfg = window.COURSE_SITE || {}, url = String(cfg.plotlyUrl || "").trim();
    if (!url) return;
    var loading = {};
    function load(src, done) {              /* fetch a script once; later callers wait for the same fetch */
      var job = loading[src];
      if (job) { if (job.state) done(job.state === "ok"); else job.waiting.push(done); return; }
      job = loading[src] = { state: "", waiting: [done] };
      var s = doc.createElement("script");
      s.src = src; s.async = true;
      s.onload = function () { job.state = "ok"; job.waiting.forEach(function (f) { f(true); }); };
      s.onerror = function () { job.state = "failed"; job.waiting.forEach(function (f) { f(false); }); };
      doc.head.appendChild(s);
    }
    doc.querySelectorAll("figure.fig3d[data-fig3d]").forEach(function (fig) {
      var name = fig.getAttribute("data-fig3d"), img = fig.querySelector("img"), cap = fig.querySelector(".plotcap");
      if (!name || !img || !cap) return;
      var btn = doc.createElement("button");
      btn.type = "button"; btn.className = "livebtn"; btn.textContent = "Turn it in 3-D";
      cap.textContent = "A still of the 3-D figure. ";
      cap.appendChild(btn);
      btn.addEventListener("click", function () {
        btn.disabled = true; btn.textContent = "Loading…";
        load(url, function (gotLibrary) {
          load("assets/labs/" + name + ".js", function (gotFigure) {
            var data = (window.COURSE_3D || {})[name];
            if (!gotLibrary || !gotFigure || !window.Plotly || !data) {
              btn.disabled = false; btn.textContent = "3-D view unavailable";
              return;
            }
            var holder = doc.createElement("div");
            holder.className = "plot plot3d";
            img.parentNode.replaceChild(holder, img);
            var layout = {}, k;
            for (k in data.layout) if (Object.prototype.hasOwnProperty.call(data.layout, k)) layout[k] = data.layout[k];
            delete layout.width; delete layout.height;
            layout.autosize = true;
            layout.margin = { l: 0, r: 0, t: 44, b: 0 };
            window.Plotly.newPlot(holder, data.data, layout, { responsive: true, displaylogo: false });
            cap.textContent = "Drag to turn the figure; scroll to zoom.";
          });
        });
      });
    });
  })();
})();
