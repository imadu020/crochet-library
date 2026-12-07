#!/usr/bin/env node
/* Pattern Generator + Gauge Calculator JS checks (Beyond Winners Wave A).
   Exercises the pure core in assets/js/builder.js (window.CrochetProjects)
   against the REAL stitch data embedded in the built builder page:
   1. Generated patterns for 3 different stitches contain ONLY verbatim
      step text from that stitch's own published steps.
   2. Alternating-band patterns alternate in bands of 2 rows, and each
      row's text is verbatim from the stitch that row belongs to.
   3. Calculator maths on hand-computed cases, incl. rounding balls up.
   4. A saved generated pattern restores with its row position intact.
   Run: node tests/test_generator_js.js  (exit 0 = all pass; run build.py first) */
"use strict";
const fs = require("fs");
const path = require("path");
const vm = require("vm");

const ROOT = path.join(__dirname, "..");
const SRC = fs.readFileSync(path.join(ROOT, "assets", "js", "builder.js"), "utf8");
const page = fs.readFileSync(path.join(ROOT, "pattern-builder", "index.html"), "utf8");
const m = page.match(/<script type="application\/json" id="stitch-data">(.*?)<\/script>/s);
const STITCHES = JSON.parse(m[1]);
const BY = {};
STITCHES.forEach((s) => { BY[s.slug] = s; });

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
check("generator API exposed", !!CP && typeof CP.generatePattern === "function" && typeof CP.gaugeCalc === "function");

/* --- 1. verbatim-only generated patterns for 3 different stitches --- */
for (const slug of ["moss-stitch", "waffle-stitch", "single-crochet"]) {
  const st = BY[slug];
  const pat = CP.generatePattern(st, null, 12);
  check(`pattern generated for ${slug}`, !!pat && pat.lines.length === 12 && pat.rows === 12);
  check(`foundation is first published step ${slug}`, pat.foundation.text === st.steps[0]);
  check(`every line verbatim ${slug}`,
    pat.lines.every((ln) => ln.stitch === slug && st.steps.includes(ln.text)),
    JSON.stringify(pat.lines.filter((ln) => !st.steps.includes(ln.text))));
  check(`no second stitch ${slug}`, pat.stitch2 === "");
}
check("zero rows rejected", CP.generatePattern(BY["moss-stitch"], null, 0) === null);
check("rows capped at 500", CP.generatePattern(BY["moss-stitch"], null, 9999).lines.length === 500);

/* --- 2. alternating bands of 2 rows --- */
const A = BY["moss-stitch"], B = BY["suzette-stitch"];
const alt = CP.generatePattern(A, B, 9);
check("alternating pattern generated", !!alt && alt.lines.length === 9 && alt.stitch2 === B.slug);
check("bands alternate A A B B A A B B A",
  JSON.stringify(alt.lines.map((ln) => ln.stitch)) ===
  JSON.stringify([A.slug, A.slug, B.slug, B.slug, A.slug, A.slug, B.slug, B.slug, A.slug]),
  JSON.stringify(alt.lines.map((ln) => ln.stitch)));
check("alternating lines verbatim from their own stitch",
  alt.lines.every((ln) => BY[ln.stitch].steps.includes(ln.text)));
check("same stitch twice is not alternating",
  CP.generatePattern(A, A, 6).stitch2 === "");

/* --- 3. calculator maths, hand-computed ---
   Case 1: swatch 20 st / 24 rows per 10 cm, 50 x 60 cm, 200 m balls.
   sts/row = 20/10*50 = 100; rows = 24/10*60 = 144; total = 14,400 st.
   Stitch width = 0.5 cm; yarn/stitch = 3 x 0.005 m = 0.015 m -> 216 m.
   Balls = ceil(216/200) = 2. */
const c1 = CP.gaugeCalc({ swatchSt: 20, swatchRows: 24, widthCm: 50, lengthCm: 60, ballM: 200 });
check("calc case 1 stitches per row", c1.stsPerRow === 100, JSON.stringify(c1));
check("calc case 1 total rows", c1.totalRows === 144);
check("calc case 1 total stitches", c1.totalSts === 14400);
check("calc case 1 metres", c1.metres === 216);
check("calc case 1 balls rounded up", c1.balls === 2);
/* Case 2: swatch 20/20, 25 x 25 cm, 30 m balls.
   sts/row = 50; rows = 50; total = 2,500; metres = 2500 x 0.015 = 37.5 -> 38 shown;
   balls = ceil(37.5/30) = 2 (rounds UP, never down). */
const c2 = CP.gaugeCalc({ swatchSt: 20, swatchRows: 20, widthCm: 25, lengthCm: 25, ballM: 30 });
check("calc case 2 totals", c2.stsPerRow === 50 && c2.totalRows === 50 && c2.totalSts === 2500, JSON.stringify(c2));
check("calc case 2 metres rounded", c2.metres === 38);
check("calc case 2 balls round up not down", c2.balls === 2);
/* Case 3: exact-fit balls must not round up: 10/10 swatch, 10 x 10 cm, ball 3 m.
   total = 100 st; metres = 100 x 0.03 = 3 exactly; balls = 1. */
const c3 = CP.gaugeCalc({ swatchSt: 10, swatchRows: 10, widthCm: 10, lengthCm: 10, ballM: 3 });
check("calc case 3 exact balls", c3.metres === 3 && c3.balls === 1, JSON.stringify(c3));
check("calc rejects zero/missing input",
  CP.gaugeCalc({ swatchSt: 0, swatchRows: 10, widthCm: 10, lengthCm: 10, ballM: 10 }) === null &&
  CP.gaugeCalc({ swatchSt: 10, swatchRows: 10, widthCm: 10, lengthCm: 10 }) === null);

/* --- 4. saved generated pattern restores with its row position --- */
const pat = CP.generatePattern(BY["waffle-stitch"], BY["moss-stitch"], 30);
const saved = CP.saveProject({ name: pat.name, stitch: pat.stitch, rows: 5, target: pat.rows, pattern: pat, updatedAt: 5000 });
CP.saveActive({ projectId: saved.id, name: saved.name, stitch: saved.stitch, rows: 5, target: saved.target, pattern: pat });
const CP2 = loadBuilder(backing); /* fresh context, same backing = page reload */
const restored = CP2.getProject(saved.id);
check("saved pattern restores", !!restored && !!restored.pattern && restored.pattern.lines.length === 30);
check("restored pattern lines identical",
  JSON.stringify(restored.pattern.lines) === JSON.stringify(pat.lines) &&
  restored.pattern.foundation.text === pat.foundation.text &&
  restored.pattern.stitch2 === pat.stitch2);
check("restored row position is 5", restored.rows === 5 && restored.target === 30);
const active = CP2.loadActive();
check("active counter restores pattern + row",
  !!active && active.rows === 5 && !!active.pattern &&
  active.pattern.lines[5].row === 6 && active.pattern.lines[5].text === pat.lines[5].text,
  JSON.stringify(active && { rows: active.rows, hasPattern: !!active.pattern }));
check("corrupt pattern is dropped, project kept",
  (() => { const p = CP2.saveProject({ name: "x", stitch: "moss-stitch", rows: 1, target: 0, pattern: { lines: "nope" }, updatedAt: 6000 }); return p.pattern === null; })());

console.log();
console.log(fails ? "FAILURES: " + fails : "ALL GENERATOR JS CHECKS PASSED");
process.exit(fails ? 1 : 0);
