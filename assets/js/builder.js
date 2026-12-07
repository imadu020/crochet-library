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
      target: cleanTarget(state.target)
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
      target: cleanTarget(a.target)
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
    var statusEl = root.querySelector("[data-pb-status]");
    var listEl = doc.querySelector("[data-pb-list]");
    var emptyEl = doc.querySelector("[data-pb-empty]");

    var state = { projectId: null, name: "", stitch: stitchSel.value, rows: 0, target: 0 };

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
    function renderCounter() {
      countEl.textContent = state.rows;
      var pct = progress(state);
      barEl.style.width = (pct == null ? 0 : pct) + "%";
      progText.textContent = pct == null
        ? (state.target ? "" : "No target set — add target rows above to see your progress %.")
        : state.rows + " of " + state.target + " rows — " + pct + "% done" + (pct >= 100 ? ". Finished — nice work!" : ".");
    }
    function persist() {
      saveActive(state);
      if (state.projectId) {
        saveProject({ id: state.projectId, name: state.name, stitch: state.stitch, rows: state.rows, target: state.target });
        renderList();
      }
    }
    function applyState(next) {
      state = next;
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
          " · last updated " + fmtDate(p.updatedAt);
        var actions = doc.createElement("span");
        actions.className = "pb-actions";
        var resume = doc.createElement("button");
        resume.type = "button"; resume.className = "btn"; resume.textContent = "Resume counting";
        resume.addEventListener("click", function () {
          applyState({ projectId: p.id, name: p.name, stitch: p.stitch, rows: p.rows, target: p.target });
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
      state.stitch = stitchSel.value; renderReminder(); persist();
    });
    nameIn.addEventListener("input", function () { state.name = nameIn.value; persist(); });
    targetIn.addEventListener("input", function () {
      state.target = cleanTarget(targetIn.value); renderCounter(); persist();
    });
    root.querySelector("[data-pb-save]").addEventListener("click", function () {
      state.name = nameIn.value;
      var saved = saveProject({ id: state.projectId || undefined, name: state.name, stitch: state.stitch, rows: state.rows, target: state.target });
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
  });
})(typeof window !== "undefined" ? window : this);
