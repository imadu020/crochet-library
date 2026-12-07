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
