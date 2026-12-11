/* Whole-pattern US<->UK converter: exact conversions, no double-shift. */
global.window = {};
global.document = { querySelector: () => null, querySelectorAll: () => [], getElementById: () => null };
require("../assets/js/app.js");
const c = window.CrochetConvert.convertPattern;
let fails = 0;
function eq(name, got, want) {
  const ok = got === want;
  console.log((ok ? "PASS " : "FAIL ") + name + (ok ? "" : ` — got "${got}" want "${want}"`));
  if (!ok) fails++;
}
eq("us-uk basics", c("sc, dc, tr, dtr", "us-uk").text, "dc, tr, dtr, trtr");
eq("uk-us basics", c("dc, tr, dtr, trtr", "uk-us").text, "sc, dc, tr, dtr");
eq("counts preserved", c("3dc, 2ch, ch 3", "us-uk").text, "3tr, 2ch, ch 3");
eq("decreases+posts", c("sc2tog, dc2tog, FPdc, BPdc", "us-uk").text, "dc2tog, tr2tog, FPtr, BPtr");
eq("decreases+posts uk", c("dc2tog, tr2tog, FPtr, BPtr", "uk-us").text, "sc2tog, dc2tog, FPdc, BPdc");
eq("full names", c("half double crochet, single crochet, treble crochet", "us-uk").text,
   "half treble crochet, double crochet, double treble crochet");
eq("full names uk", c("half treble crochet, double crochet, double treble crochet", "uk-us").text,
   "half double crochet, single crochet, treble crochet");
eq("everyday words", c("skip 2, check gauge, yo, sl st", "us-uk").text, "miss 2, check tension, yoh, ss");
eq("everyday words uk", c("miss 2, check tension, yoh, ss", "uk-us").text, "skip 2, check gauge, yo, sl st");
eq("no partial words", c("school, description", "us-uk").text, "school, description");
eq("round trip", c(c("Row 1: ch 3, dc in next 4, sc, skip 2, 3dc in next", "us-uk").text, "uk-us").text,
   "Row 1: ch 3, dc in next 4, sc, skip 2, 3dc in next");
console.log(fails ? `\n${fails} FAILURES` : "\nALL CONVERTER JS CHECKS PASSED");
process.exit(fails ? 1 : 0);
