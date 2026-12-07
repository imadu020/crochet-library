#!/usr/bin/env node
/* Pattern Builder JS checks — exercises the storage core in
   assets/js/builder.js (window.CrochetProjects) against a localStorage
   stub: save / resume / delete, progress %, and counter persistence
   across a simulated page reload (a fresh VM context sharing the same
   backing store).
   Run: node tests/test_builder_js.js  (exit 0 = all pass) */
"use strict";
const fs = require("fs");
const path = require("path");
const vm = require("vm");

const SRC = fs.readFileSync(path.join(__dirname, "..", "assets", "js", "builder.js"), "utf8");

let fails = 0;
function check(label, cond, detail) {
  console.log((cond ? "PASS " : "FAIL ") + label + (!cond && detail ? " — " + detail : ""));
  if (!cond) fails++;
}

function makeBacking() {
  const data = {};
  return {
    getItem: (k) => (k in data ? data[k] : null),
    setItem: (k, v) => { data[k] = String(v); },
    removeItem: (k) => { delete data[k]; },
    _data: data,
  };
}
function loadBuilder(backing) {
  const sandbox = { console };
  sandbox.window = sandbox;
  sandbox.localStorage = backing;
  vm.createContext(sandbox);
  vm.runInContext(SRC, sandbox);
  return sandbox.CrochetProjects;
}

const backing = makeBacking();
const CP = loadBuilder(backing);
check("API exposed", !!CP && typeof CP.saveProject === "function");

/* --- save + list --- */
check("starts empty", CP.listProjects().length === 0);
const p1 = CP.saveProject({ name: "Sunday blanket", stitch: "waffle-stitch", rows: 12, target: 94, updatedAt: 1000 });
const p2 = CP.saveProject({ name: "Dishcloth", stitch: "moss-stitch", rows: 34, target: 34, updatedAt: 2000 });
check("two projects saved", CP.listProjects().length === 2);
check("list sorted newest first", CP.listProjects()[0].id === p2.id);
check("fields round-trip", p1.name === "Sunday blanket" && p1.stitch === "waffle-stitch" && p1.rows === 12 && p1.target === 94);

/* --- progress % --- */
check("progress 12/94 = 13%", CP.progress(p1) === 13, "got " + CP.progress(p1));
check("progress complete = 100%", CP.progress(p2) === 100);
check("progress capped at 100%", CP.progress({ rows: 50, target: 34 }) === 100);
check("progress with no target is null", CP.progress({ rows: 5, target: 0 }) === null);

/* --- resume = read back by id; counter increments persist via save --- */
const resumed = CP.getProject(p1.id);
check("resume finds project", !!resumed && resumed.rows === 12);
const bumped = CP.saveProject({ id: resumed.id, name: resumed.name, stitch: resumed.stitch, rows: resumed.rows + 1, target: resumed.target, updatedAt: 3000 });
check("increment updates in place (no duplicate)", CP.listProjects().length === 2 && bumped.rows === 13);

/* --- active counter draft: persistence across reload --- */
CP.saveActive({ projectId: p1.id, name: "Sunday blanket", stitch: "waffle-stitch", rows: 41, target: 94 });
const CP2 = loadBuilder(backing); /* fresh context, same backing = page reload */
const active = CP2.loadActive();
check("counter survives reload", !!active && active.rows === 41 && active.stitch === "waffle-stitch" && active.projectId === p1.id,
  JSON.stringify(active));
check("projects survive reload", CP2.listProjects().length === 2);

/* --- sanitising --- */
const messy = CP2.saveProject({ name: "  ", stitch: "moss-stitch", rows: -3, target: "abc", updatedAt: 4000 });
check("blank name falls back", messy.name === "Untitled project");
check("negative rows clamped to 0", messy.rows === 0);
check("non-numeric target clamped to 0", messy.target === 0);
CP2.deleteProject(messy.id);

/* --- delete --- */
CP2.deleteProject(p2.id);
check("delete removes one", CP2.listProjects().length === 1 && !CP2.getProject(p2.id));
CP2.deleteProject("no-such-id");
check("delete of missing id is a no-op", CP2.listProjects().length === 1);

/* --- corrupt storage degrades gracefully --- */
backing.setItem(CP.PROJECTS_KEY, "{not json");
check("corrupt projects JSON -> empty list", CP2.listProjects().length === 0);
backing.setItem(CP.ACTIVE_KEY, "42");
check("corrupt active JSON -> null", CP2.loadActive() === null);

console.log();
console.log(fails ? "FAILURES: " + fails : "ALL BUILDER JS CHECKS PASSED");
process.exit(fails ? 1 : 0);
