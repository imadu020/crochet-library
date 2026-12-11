/* Crochet Library — client-side tools: dictionary/pattern finder + filters,
   the US<->UK term converter, and the abbreviations glossary filter.
   Everything runs locally; nothing typed is sent anywhere. */
(function () {
  "use strict";

  /* ---------- finder + difficulty/category filters (index pages) ---------- */
  var finder = document.querySelector("[data-finder]");
  var status = document.querySelector("[data-finder-status]");
  var diffSel = document.querySelector("[data-filter-diff]");
  var catSel = document.querySelector("[data-filter-cat]");
  if (finder || diffSel || catSel) {
    var cards = Array.prototype.slice.call(document.querySelectorAll(".item-card"));
    function apply() {
      var q = finder ? finder.value.trim().toLowerCase() : "";
      var d = diffSel ? diffSel.value : "";
      var c = catSel ? catSel.value : "";
      var shown = 0;
      cards.forEach(function (card) {
        var ok = true;
        if (q && card.getAttribute("data-search").indexOf(q) === -1) ok = false;
        if (d && card.getAttribute("data-diff") !== d) ok = false;
        if (c && card.getAttribute("data-cat") !== c) ok = false;
        card.style.display = ok ? "" : "none";
        if (ok) shown++;
      });
      /* hide category sections left empty on the stitches index */
      document.querySelectorAll("section").forEach(function (sec) {
        var secCards = sec.querySelectorAll(".item-card");
        if (!secCards.length) return;
        var any = Array.prototype.some.call(secCards, function (x) { return x.style.display !== "none"; });
        if (sec.querySelector("[data-finder], [data-filter-diff]")) return; /* hero section */
        sec.style.display = any ? "" : "none";
      });
      if (status) {
        status.textContent = (q || d || c)
          ? shown + (shown === 1 ? " result" : " results") + " — clear the filters to see everything."
          : "";
      }
    }
    if (finder) finder.addEventListener("input", apply);
    if (diffSel) diffSel.addEventListener("change", apply);
    if (catSel) catSel.addEventListener("change", apply);
  }

  /* ---------- US <-> UK term converter ---------- */
  var dataEl = document.getElementById("terms-data");
  if (dataEl) {
    var terms = JSON.parse(dataEl.textContent);
    var dirSel = document.querySelector("[data-conv-dir]");
    var termSel = document.querySelector("[data-conv-term]");
    var out = document.querySelector("[data-conv-out]");
    function fillTerms() {
      var dir = dirSel.value;
      termSel.innerHTML = "";
      terms.forEach(function (t, i) {
        var o = document.createElement("option");
        o.value = i;
        o.textContent = dir === "us" ? t.us + " (" + t.ua + ")" : t.uk + " (" + t.ka + ")";
        termSel.appendChild(o);
      });
      convert();
    }
    function convert() {
      var t = terms[parseInt(termSel.value, 10)];
      if (!t) return;
      var dir = dirSel.value;
      var from = dir === "us" ? t.us + " (" + t.ua + ")" : t.uk + " (" + t.ka + ")";
      var to = dir === "us" ? t.uk + " (" + t.ka + ")" : t.us + " (" + t.ua + ")";
      var link = t.slug ? ' · <a href="/stitches/' + t.slug + '/">step-by-step guide</a>' : "";
      out.innerHTML = "<strong>" + from + "</strong> = <strong>" + to + "</strong>" + link;
    }
    dirSel.addEventListener("change", fillTerms);
    termSel.addEventListener("change", convert);
    fillTerms();
  }

  /* ---------- abbreviations glossary filter ---------- */
  var gInput = document.querySelector("[data-glossary-filter]");
  var gTable = document.querySelector("[data-glossary]");
  if (gInput && gTable) {
    var rows = Array.prototype.slice.call(gTable.querySelectorAll("tbody tr"));
    gInput.addEventListener("input", function () {
      var q = gInput.value.trim().toLowerCase();
      rows.forEach(function (r) {
        r.style.display = !q || r.textContent.toLowerCase().indexOf(q) !== -1 ? "" : "none";
      });
    });
  }
})();

/* ---------- whole-pattern US <-> UK converter ----------
   Single-pass replacement: each term is converted exactly once, so a US
   "sc, dc, tr" becomes UK "dc, tr, dtr" — never shifted twice. */
(function () {
  "use strict";
  var US_TO_UK = [
    ["half double crochet", "half treble crochet"],
    ["double treble crochet", "treble treble crochet"],
    ["single crochet", "double crochet"],
    ["double crochet", "treble crochet"],
    ["treble crochet", "double treble crochet"],
    ["yarn over hook", "yarn over hook"],
    ["yarn over", "yarn over hook"],
    ["slip stitch", "slip stitch"],
    ["sc2tog", "dc2tog"], ["dc2tog", "tr2tog"], ["hdc2tog", "htr2tog"],
    ["fpdc", "FPtr"], ["bpdc", "BPtr"], ["fphdc", "FPhtr"], ["bphdc", "BPhtr"],
    ["sl st", "ss"], ["hdc", "htr"], ["dtr", "trtr"],
    ["sc", "dc"], ["dc", "tr"], ["tr", "dtr"],
    ["skip", "miss"], ["gauge", "tension"], ["yo", "yoh"]
  ];
  var UK_TO_US = [
    ["half treble crochet", "half double crochet"],
    ["treble treble crochet", "double treble crochet"],
    ["double treble crochet", "treble crochet"],
    ["double crochet", "single crochet"],
    ["treble crochet", "double crochet"],
    ["yarn over hook", "yarn over"],
    ["slip stitch", "slip stitch"],
    ["dc2tog", "sc2tog"], ["tr2tog", "dc2tog"], ["htr2tog", "hdc2tog"],
    ["fptr", "FPdc"], ["bptr", "BPdc"], ["fphtr", "FPhdc"], ["bphtr", "BPhdc"],
    ["htr", "hdc"], ["trtr", "dtr"], ["dtr", "tr"],
    ["dc", "sc"], ["tr", "dc"], ["ss", "sl st"],
    ["miss", "skip"], ["tension", "gauge"], ["yoh", "yo"]
  ];
  function escRe(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }
  function convertPattern(text, dir) {
    var pairs = dir === "uk-us" ? UK_TO_US : US_TO_UK;
    var map = {};
    pairs.forEach(function (p) { map[p[0]] = p[1]; });
    /* longest first so "double treble crochet" wins over "treble crochet";
       optional leading count (3dc) and plural s are preserved */
    var alt = pairs.map(function (p) { return escRe(p[0]); }).join("|");
    var re = new RegExp("(?<![A-Za-z])(\\d+\\s*)?(" + alt + ")(s)?(?![A-Za-z])", "gi");
    var changes = 0;
    var out = String(text).replace(re, function (m, count, term, plural) {
      var key = term.toLowerCase();
      var rep = map[key];
      if (!rep || rep.toLowerCase() === key) return m;
      changes++;
      if (/^[A-Z]/.test(term) && /^[a-z]/.test(rep)) rep = rep.charAt(0).toUpperCase() + rep.slice(1);
      return (count || "") + rep + (plural || "");
    });
    return { text: out, changes: changes };
  }
  if (typeof window !== "undefined") window.CrochetConvert = { convertPattern: convertPattern };

  var inEl = document.querySelector("[data-pattern-in]");
  if (inEl) {
    var outEl = document.querySelector("[data-pattern-out]");
    var dirEl = document.querySelector("[data-pattern-dir]");
    var statusEl = document.querySelector("[data-pattern-status]");
    function run() {
      var r = convertPattern(inEl.value, dirEl.value);
      outEl.value = inEl.value.trim() ? r.text : "";
      statusEl.textContent = !inEl.value.trim() ? "" :
        r.changes + (r.changes === 1 ? " term" : " terms") + " converted. Check the result against your stitch counts before you start.";
    }
    inEl.addEventListener("input", run);
    dirEl.addEventListener("change", run);
    var copyBtn = document.querySelector("[data-pattern-copy]");
    if (copyBtn) copyBtn.addEventListener("click", function () {
      if (!outEl.value) return;
      outEl.select();
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(outEl.value).then(function () {
          statusEl.textContent = "Copied — paste it anywhere.";
        });
      } else { document.execCommand("copy"); statusEl.textContent = "Copied — paste it anywhere."; }
    });
  }

  /* print buttons (stitch + pattern pages) */
  document.querySelectorAll("[data-print]").forEach(function (b) {
    b.addEventListener("click", function () { window.print(); });
  });
})();
