/* Crochet Library — Pattern Builder: row counter + saved projects.
   Projects and the in-progress counter live ONLY in this browser's
   localStorage (saved on this device only — no account, nothing is sent
   to a server). The storage core is exposed as window.CrochetProjects so
   tests/test_builder_js.js can exercise save / resume / delete and
   counter persistence without a browser. */
(function (global) {
  "use strict";

  var PROJECTS_KEY = "crochet-library-projects-v1";
  var ACTIVE_KEY = "crochet-library-active-v1";

  /* The backing store defaults to the real localStorage; tests swap in a
     stub via CrochetProjects._useStore(). */
  var backing = null;
  function store() {
    if (backing) return backing;
    try { return global.localStorage || null; } catch (e) { return null; }
  }
  function read(key, fallback) {
    var s = store();
    if (!s) return fallback;
    try {
      var raw = s.getItem(key);
      if (!raw) return fallback;
      var v = JSON.parse(raw);
      return v == null ? fallback : v;
    } catch (e) { return fallback; }
  }
  function write(key, value) {
    var s = store();
    if (!s) return false;
    try { s.setItem(key, JSON.stringify(value)); return true; } catch (e) { return false; }
  }

  function cleanRows(n) {
    n = parseInt(n, 10);
    return isNaN(n) || n < 0 ? 0 : n;
  }
  function cleanTarget(n) {
    n = parseInt(n, 10);
    return isNaN(n) || n < 0 ? 0 : n;
  }
  function progress(project) {
    var target = cleanTarget(project && project.target);
    if (!target) return null;
    var pct = Math.round((cleanRows(project.rows) / target) * 100);
    return pct > 100 ? 100 : pct;
  }

  /* ---------------- pattern generator + gauge calculator (pure core) ---
     generatePattern assembles a written pattern ONLY from a stitch's own
     published text: the foundation line is the stitch's first published
     step, verbatim, and every row line is one of the stitch's published
     row-repeat reminder lines, verbatim (themselves a verbatim subset of
     its steps — see stitch_reminder in build.py). Nothing is invented. */
  var BAND_ROWS = 2; /* alternating bands are 2 rows each */
  var MAX_PATTERN_ROWS = 500;

  function cleanPattern(p) {
    if (!p || typeof p !== "object" || !Array.isArray(p.lines) || !p.lines.length) return null;
    var lines = [];
    for (var i = 0; i < p.lines.length && i < MAX_PATTERN_ROWS; i++) {
      var ln = p.lines[i];
      if (!ln || typeof ln.text !== "string" || !ln.text) return null;
      lines.push({ row: i + 1, stitch: (ln.stitch || "").toString(), text: ln.text });
    }
    if (!p.foundation || typeof p.foundation.text !== "string" || !p.foundation.text) return null;
    return {
      name: (p.name || "").toString(),
      stitch: (p.stitch || "").toString(),
      stitch2: (p.stitch2 || "").toString(),
      rows: lines.length,
      bandRows: BAND_ROWS,
      foundation: { stitch: (p.foundation.stitch || "").toString(), text: p.foundation.text },
      lines: lines
    };
  }

  function generatePattern(a, b, rows) {
    rows = parseInt(rows, 10);
    if (isNaN(rows) || rows < 1) return null;
    if (rows > MAX_PATTERN_ROWS) rows = MAX_PATTERN_ROWS;
    if (!a || !a.steps || !a.steps.length || !a.reminder || !a.reminder.length) return null;
    var useB = !!(b && b.slug && b.slug !== a.slug && b.reminder && b.reminder.length);
    var counts = {};
    counts[a.slug] = 0;
    if (useB) counts[b.slug] = 0;
    var lines = [];
    for (var i = 1; i <= rows; i++) {
      var band = Math.floor((i - 1) / BAND_ROWS);
      var st = (useB && band % 2 === 1) ? b : a;
      var idx = counts[st.slug] % st.reminder.length;
      counts[st.slug] += 1;
      lines.push({ row: i, stitch: st.slug, text: st.reminder[idx] });
    }
    return cleanPattern({
      name: a.us + (useB ? " + " + b.us + " bands" : "") + " — " + rows + " rows",
      stitch: a.slug,
      stitch2: useB ? b.slug : "",
      rows: rows,
      bandRows: BAND_ROWS,
      foundation: { stitch: a.slug, text: a.steps[0] },
      lines: lines
    });
  }

  /* Gauge & yardage: pure arithmetic on the visitor's own swatch numbers.
     Yarn estimate assumes each stitch uses about 3x its own width in yarn
     (stated on the page as an estimate, never a promise). */
  function gaugeCalc(inp) {
    function pos(x) { x = parseFloat(x); return (isNaN(x) || x <= 0) ? null : x; }
    var ss = pos(inp && inp.swatchSt), sr = pos(inp && inp.swatchRows),
        w = pos(inp && inp.widthCm), l = pos(inp && inp.lengthCm), ball = pos(inp && inp.ballM);
    if (!ss || !sr || !w || !l || !ball) return null;
    var stsPerRow = Math.round((ss / 10) * w);
    var totalRows = Math.round((sr / 10) * l);
    var totalSts = stsPerRow * totalRows;
    var metresExact = totalSts * (0.3 / ss); /* 3 x stitch width: 3 x (10/ss cm) = 0.3/ss m */
    return {
      stsPerRow: stsPerRow,
      totalRows: totalRows,
      totalSts: totalSts,
      metres: Math.round(metresExact),
      balls: Math.ceil(metresExact / ball)
    };
  }

  function listProjects() {
    var list = read(PROJECTS_KEY, []);
    if (!Array.isArray(list)) return [];
    return list.slice().sort(function (a, b) { return (b.updatedAt || 0) - (a.updatedAt || 0); });
  }
  function getProject(id) {
    var found = null;
    listProjects().forEach(function (p) { if (p.id === id) found = p; });
    return found;
  }
  function saveProject(p) {
    var project = {
      id: p.id || ("p" + Date.now().toString(36) + Math.floor(Math.random() * 1e6).toString(36)),
      name: (p.name || "").toString().trim() || "Untitled project",
      stitch: (p.stitch || "").toString(),
      rows: cleanRows(p.rows),
      target: cleanTarget(p.target),
      pattern: cleanPattern(p.pattern),
      updatedAt: typeof p.updatedAt === "number" ? p.updatedAt : Date.now()
    };
    var list = listProjects().filter(function (x) { return x.id !== project.id; });
    list.push(project);
    write(PROJECTS_KEY, list);
    return project;
  }
  function deleteProject(id) {
    var list = listProjects().filter(function (x) { return x.id !== id; });
    write(PROJECTS_KEY, list);
    return list;
  }
  function saveActive(state) {
    if (!state) { var s = store(); if (s) { try { s.removeItem(ACTIVE_KEY); } catch (e) {} } return; }
    write(ACTIVE_KEY, {
      projectId: state.projectId || null,
      name: (state.name || "").toString(),
      stitch: (state.stitch || "").toString(),
      rows: cleanRows(state.rows),
      target: cleanTarget(state.target),
      pattern: cleanPattern(state.pattern)
    });
  }
  function loadActive() {
    var a = read(ACTIVE_KEY, null);
    if (!a || typeof a !== "object") return null;
    return {
      projectId: a.projectId || null,
      name: (a.name || "").toString(),
      stitch: (a.stitch || "").toString(),
      rows: cleanRows(a.rows),
      target: cleanTarget(a.target),
      pattern: cleanPattern(a.pattern)
    };
  }

  global.CrochetProjects = {
    PROJECTS_KEY: PROJECTS_KEY,
    ACTIVE_KEY: ACTIVE_KEY,
    listProjects: listProjects,
    getProject: getProject,
    saveProject: saveProject,
    deleteProject: deleteProject,
    saveActive: saveActive,
    loadActive: loadActive,
    progress: progress,
    generatePattern: generatePattern,
    gaugeCalc: gaugeCalc,
    cleanPattern: cleanPattern,
    BAND_ROWS: BAND_ROWS,
    _useStore: function (s) { backing = s; }
  };

  /* ---------------- browser wiring (skipped when there is no DOM) ------- */
  var doc = global.document;
  if (!doc || !doc.querySelector) return;

  function onReady(fn) {
    if (doc.readyState === "loading") doc.addEventListener("DOMContentLoaded", fn);
    else fn();
  }

  /* Homepage / teaser pickers: choose a stitch, jump into the builder. */
  onReady(function () {
    Array.prototype.forEach.call(doc.querySelectorAll("[data-builder-picker]"), function (box) {
      var sel = box.querySelector("[data-builder-stitch]");
      var btn = box.querySelector("[data-builder-start]");
      if (!sel || !btn) return;
      btn.addEventListener("click", function () {
        global.location.href = "/pattern-builder/?stitch=" + encodeURIComponent(sel.value);
      });
    });
  });

  /* The full builder tool (Pattern Builder page). */
  onReady(function () {
    var root = doc.querySelector("[data-builder]");
    if (!root) return;
    var dataEl = doc.getElementById("stitch-data");
    var stitches = [];
    try { stitches = JSON.parse(dataEl.textContent); } catch (e) { stitches = []; }
    var bySlug = {};
    stitches.forEach(function (s) { bySlug[s.slug] = s; });

    var nameIn = root.querySelector("[data-pb-name]");
    var stitchSel = root.querySelector("[data-pb-stitch]");
    var targetIn = root.querySelector("[data-pb-target]");
    var countEl = root.querySelector("[data-pb-count]");
    var reminderEl = root.querySelector("[data-pb-reminder]");
    var barEl = root.querySelector("[data-pb-bar]");
    var progText = root.querySelector("[data-pb-progress-text]");
    var currentEl = root.querySelector("[data-pb-current]");
    var statusEl = root.querySelector("[data-pb-status]");
    var listEl = doc.querySelector("[data-pb-list]");
    var emptyEl = doc.querySelector("[data-pb-empty]");

    var state = { projectId: null, name: "", stitch: stitchSel.value, rows: 0, target: 0, pattern: null };

    function currentStitch() { return bySlug[state.stitch] || stitches[0]; }

    function renderReminder() {
      var st = currentStitch();
      if (!st) { reminderEl.innerHTML = ""; return; }
      var items = (st.reminder || []).map(function (r) { return "<li>" + r + "</li>"; }).join("");
      reminderEl.innerHTML =
        "<strong>Pattern reminder — " + st.us + " (US) · " + st.uk + " (UK)</strong>" +
        (items ? "<ul class='notes'>" + items + "</ul>" : "") +
        "<p class='small'>Good for: " + st.good_for + " · <a href='" + st.url + "'>Full step-by-step stitch guide →</a></p>";
    }
    function renderCurrent() {
      if (!currentEl) return;
      var pat = state.pattern;
      if (!pat || !pat.lines || !pat.lines.length) {
        currentEl.hidden = true;
        currentEl.textContent = "";
        return;
      }
      currentEl.hidden = false;
      if (state.rows >= pat.lines.length) {
        currentEl.textContent = "Pattern complete — all " + pat.lines.length + " rows of “" + (pat.name || "your pattern") + "” worked. Nice work!";
        return;
      }
      var line = pat.lines[state.rows];
      var st = bySlug[line.stitch];
      currentEl.textContent = "Current row " + line.row + " of " + pat.lines.length +
        (st ? " — " + st.us : "") + ": " + line.text;
    }
    function renderCounter() {
      countEl.textContent = state.rows;
      var pct = progress(state);
      barEl.style.width = (pct == null ? 0 : pct) + "%";
      progText.textContent = pct == null
        ? (state.target ? "" : "No target set — add target rows above to see your progress %.")
        : state.rows + " of " + state.target + " rows — " + pct + "% done" + (pct >= 100 ? ". Finished — nice work!" : ".");
      renderCurrent();
    }
    function persist() {
      saveActive(state);
      if (state.projectId) {
        saveProject({ id: state.projectId, name: state.name, stitch: state.stitch, rows: state.rows, target: state.target, pattern: state.pattern });
        renderList();
      }
    }
    function applyState(next) {
      state = {
        projectId: next.projectId || null,
        name: next.name || "",
        stitch: next.stitch || stitchSel.value,
        rows: cleanRows(next.rows),
        target: cleanTarget(next.target),
        pattern: cleanPattern(next.pattern)
      };
      nameIn.value = state.name || "";
      if (bySlug[state.stitch]) stitchSel.value = state.stitch;
      targetIn.value = state.target ? state.target : "";
      renderReminder();
      renderCounter();
    }
    function fmtDate(ts) {
      try { return new Date(ts).toLocaleString(); } catch (e) { return ""; }
    }
    function renderList() {
      var projects = listProjects();
      if (emptyEl) emptyEl.style.display = projects.length ? "none" : "";
      listEl.innerHTML = "";
      projects.forEach(function (p) {
        var st = bySlug[p.stitch];
        var pct = progress(p);
        var card = doc.createElement("div");
        card.className = "card pb-project";
        var title = doc.createElement("span");
        title.className = "card-title";
        title.textContent = p.name;
        var meta = doc.createElement("span");
        meta.className = "card-ex";
        meta.textContent = (st ? st.us : p.stitch) + " · " + p.rows + " rows done" +
          (p.target ? " of " + p.target + " (" + pct + "%)" : "") +
          (p.pattern ? " · generated pattern saved — resume to see each row's instruction" : "") +
          " · last updated " + fmtDate(p.updatedAt);
        var actions = doc.createElement("span");
        actions.className = "pb-actions";
        var resume = doc.createElement("button");
        resume.type = "button"; resume.className = "btn"; resume.textContent = "Resume counting";
        resume.addEventListener("click", function () {
          applyState({ projectId: p.id, name: p.name, stitch: p.stitch, rows: p.rows, target: p.target, pattern: p.pattern });
          saveActive(state);
          statusEl.textContent = "Resumed “" + p.name + "” at row " + p.rows + ".";
          root.scrollIntoView({ behavior: "smooth", block: "start" });
        });
        var del = doc.createElement("button");
        del.type = "button"; del.className = "btn ghost"; del.textContent = "Delete";
        del.addEventListener("click", function () {
          if (!global.confirm("Delete project “" + p.name + "”? This cannot be undone.")) return;
          deleteProject(p.id);
          if (state.projectId === p.id) { state.projectId = null; saveActive(state); }
          renderList();
          statusEl.textContent = "Deleted “" + p.name + "”.";
        });
        actions.appendChild(resume);
        actions.appendChild(del);
        card.appendChild(title);
        card.appendChild(meta);
        card.appendChild(actions);
        listEl.appendChild(card);
      });
    }

    root.querySelector("[data-pb-plus]").addEventListener("click", function () {
      state.rows += 1; renderCounter(); persist();
    });
    root.querySelector("[data-pb-minus]").addEventListener("click", function () {
      if (state.rows > 0) state.rows -= 1; renderCounter(); persist();
    });
    root.querySelector("[data-pb-reset]").addEventListener("click", function () {
      if (!global.confirm("Reset the counter to 0 rows?")) return;
      state.rows = 0; renderCounter(); persist();
    });
    stitchSel.addEventListener("change", function () {
      state.stitch = stitchSel.value;
      state.pattern = null; /* a hand-picked stitch no longer matches a generated pattern */
      renderReminder(); renderCounter(); persist();
    });
    nameIn.addEventListener("input", function () { state.name = nameIn.value; persist(); });
    targetIn.addEventListener("input", function () {
      state.target = cleanTarget(targetIn.value); renderCounter(); persist();
    });
    root.querySelector("[data-pb-save]").addEventListener("click", function () {
      state.name = nameIn.value;
      var saved = saveProject({ id: state.projectId || undefined, name: state.name, stitch: state.stitch, rows: state.rows, target: state.target, pattern: state.pattern });
      state.projectId = saved.id;
      state.name = saved.name;
      nameIn.value = saved.name;
      saveActive(state);
      renderList();
      statusEl.textContent = "Saved “" + saved.name + "” on this device — find it under My Projects below.";
    });

    /* Restore: ?stitch=<slug> (from a stitch page or the homepage picker)
       starts a fresh counter on that stitch; otherwise resume the counter
       exactly where the visitor left it (persisted in localStorage). */
    var params = null;
    try { params = new URLSearchParams(global.location.search); } catch (e) { params = null; }
    var wanted = params ? params.get("stitch") : null;
    var active = loadActive();
    if (wanted && bySlug[wanted]) {
      applyState({ projectId: null, name: active ? active.name : "", stitch: wanted, rows: 0, target: active ? active.target : 0 });
      saveActive(state);
    } else if (active && bySlug[active.stitch]) {
      applyState(active);
    } else {
      applyState(state);
    }
    renderList();

    /* ---------------- pattern generator ---------------- */
    var genRoot = doc.querySelector("[data-generator]");
    if (genRoot) {
      var pgA = genRoot.querySelector("[data-pg-stitch]");
      var pgB = genRoot.querySelector("[data-pg-stitch2]");
      var pgRows = genRoot.querySelector("[data-pg-rows]");
      var pgOut = genRoot.querySelector("[data-pg-out]");
      var pgStatus = genRoot.querySelector("[data-pg-status]");

      function el(tag, cls, text) {
        var n = doc.createElement(tag);
        if (cls) n.className = cls;
        if (text != null) n.textContent = text;
        return n;
      }
      function stepsBlock(st) {
        var frag = doc.createDocumentFragment();
        frag.appendChild(el("h4", null, "Before you start — " + st.us + " (US) · " + st.uk + " (UK), step by step"));
        var ol = el("ol", "pg-steps");
        (st.steps || []).forEach(function (s) { ol.appendChild(el("li", null, s)); });
        frag.appendChild(ol);
        return frag;
      }
      function renderPattern(pat) {
        pgOut.innerHTML = "";
        var card = el("div", "pattern-card");
        card.appendChild(el("h3", "pg-title", pat.name));
        var a = bySlug[pat.stitch], b = pat.stitch2 ? bySlug[pat.stitch2] : null;
        card.appendChild(el("p", "small",
          "Assembled by the Pattern Generator from the published stitch guides in this library — every instruction below is quoted verbatim from " +
          (a ? a.us : pat.stitch) + (b ? " and " + b.us : "") + "."));
        if (a) card.appendChild(stepsBlock(a));
        if (b) card.appendChild(stepsBlock(b));
        card.appendChild(el("h4", null, "The pattern"));
        var found = el("p", "pg-line");
        var fl = el("strong", null, "Foundation row: ");
        found.appendChild(fl);
        found.appendChild(doc.createTextNode(pat.foundation.text));
        card.appendChild(found);
        var ol = el("ol", "pg-lines");
        pat.lines.forEach(function (ln) {
          var st = bySlug[ln.stitch];
          ol.appendChild(el("li", null, "Row " + ln.row + (st ? " (" + st.us + ")" : "") + ": " + ln.text));
        });
        card.appendChild(ol);
        var actions = el("p", "pb-actions");
        var countBtn = el("button", "btn", "Count this pattern");
        countBtn.type = "button";
        countBtn.addEventListener("click", function () {
          applyState({ projectId: null, name: pat.name, stitch: pat.stitch, rows: 0, target: pat.rows, pattern: pat });
          saveActive(state);
          statusEl.textContent = "Pattern loaded into the row counter — the current row's instruction shows under the counter as you count.";
          root.scrollIntoView({ behavior: "smooth", block: "start" });
        });
        var saveBtn = el("button", "btn ghost", "Save as project");
        saveBtn.type = "button";
        saveBtn.addEventListener("click", function () {
          var saved = saveProject({ name: pat.name, stitch: pat.stitch, rows: 0, target: pat.rows, pattern: pat });
          renderList();
          pgStatus.textContent = "Saved “" + saved.name + "” under My Projects — resume it any time to count it row by row.";
        });
        var printBtn = el("button", "btn ghost", "Print pattern card");
        printBtn.type = "button";
        printBtn.addEventListener("click", function () { global.print(); });
        actions.appendChild(countBtn);
        actions.appendChild(saveBtn);
        actions.appendChild(printBtn);
        card.appendChild(actions);
        pgOut.appendChild(card);
      }
      genRoot.querySelector("[data-pg-make]").addEventListener("click", function () {
        var a = bySlug[pgA.value];
        var b = pgB.value ? bySlug[pgB.value] : null;
        var pat = generatePattern(a, b, pgRows.value);
        if (!pat) {
          pgStatus.textContent = "Please pick a stitch and a row count of at least 1.";
          return;
        }
        renderPattern(pat);
        pgStatus.textContent = "Your pattern is ready below — count it, save it, or print the card.";
      });
    }

    /* ---------------- gauge & yardage calculator ---------------- */
    var gcRoot = doc.querySelector("[data-gauge]");
    if (gcRoot) {
      var gcOut = gcRoot.querySelector("[data-gc-out]");
      gcRoot.querySelector("[data-gc-calc]").addEventListener("click", function () {
        var r = gaugeCalc({
          swatchSt: gcRoot.querySelector("[data-gc-sts]").value,
          swatchRows: gcRoot.querySelector("[data-gc-rows]").value,
          widthCm: gcRoot.querySelector("[data-gc-width]").value,
          lengthCm: gcRoot.querySelector("[data-gc-length]").value,
          ballM: gcRoot.querySelector("[data-gc-ball]").value
        });
        if (!r) {
          gcOut.textContent = "Fill in all five numbers (each above zero) and press Calculate.";
          return;
        }
        gcOut.innerHTML = "";
        function line(label, val) {
          var p = doc.createElement("span");
          p.textContent = label + " ";
          var s = doc.createElement("strong");
          s.textContent = val;
          p.appendChild(s);
          p.appendChild(doc.createElement("br"));
          gcOut.appendChild(p);
        }
        line("Stitches per row:", r.stsPerRow);
        line("Total rows:", r.totalRows);
        line("Total stitches:", r.totalSts.toLocaleString());
        line("Estimated yarn:", "about " + r.metres.toLocaleString() + " m");
        line("Balls to buy:", r.balls);
      });
    }
  });
})(typeof window !== "undefined" ? window : this);
