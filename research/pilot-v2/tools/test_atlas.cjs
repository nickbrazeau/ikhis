/* Optional DOM regression tests. Run with Node 20+ and jsdom 26 on NODE_PATH. */
const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const path = require("node:path");
const { JSDOM, VirtualConsole } = require("jsdom");
const errors = [];
const logger = new VirtualConsole();
logger.on("jsdomError", error=>errors.push(error.message));
const dom = new JSDOM(readFileSync(path.join(__dirname,"../results/atlas.html"), "utf8"),
  {runScripts:"dangerously", url:"file:///ikhis-test/atlas.html",virtualConsole:logger});
const window = dom.window;
const query = sel => window.document.querySelector(sel);
const all = sel => [...window.document.querySelectorAll(sel)];
const ids = () => all("article>.row>.code").map(el=>el.textContent);
const search = term => {
  query("#query").value=term;
  query("#query").dispatchEvent(new window.Event("input"));
  return ids();
};
const change = (sel,val) => {
  query(sel).value=val;
  query(sel).dispatchEvent(new window.Event("change"));
};
async function click(sel) {
  const el = query(sel);
  assert(el, "Expected "+sel);
  el.click();
  await new Promise(resolve=>window.setTimeout(resolve,15));
}
(async()=>{
  assert.equal(ids().length,18);
  assert.equal(all("article .tile").length,30);
  const checkLinks = () => {
    for (const el of all("article .tile")) {
      assert.equal(el.querySelector("button[data-jump=inventory]")?.dataset.key,
                   el.querySelector(".code").textContent);
    }
  };
  checkLinks();
  assert.match(query('[data-record="comparisons/P03c"]').textContent,/PMC10716365/);
  assert.match(query('[data-record="comparisons/P04c"]').parentElement.textContent,/Risk set uncertain/);
  assert.match(query('[data-record="comparisons/P05c"]').parentElement.textContent,/Same-day order uncertain/);
  for(const [s,expected] of Object.entries({
    "IgA":["P05c"], "zoster":["P04a","P04b","P04c"], "P06a":["P06a"], "P05-P7":["P05b"],
    "interleukin 1 beta":["P06a","P06b"], "IL-1β":["P06a","P06b"],"il1β":["P06a","P06b"],
    "C. difficile":["P02a","P02b"],"TEWL":["P03a","P03b","P03c"],"PMID12097537":["P04c"],
    "no such study in this index":[]
  }))assert.deepEqual(search(s),expected,s);
  search("");
  change("#kind","linked");
  assert.deepEqual(ids(),["P01b","P02c","P04b","P04c","P05c"]);
  change("#entry","P04");
  assert.deepEqual(ids(),["P04b","P04c"]);
  await click("#clear");
  await click("article details summary");
  await click("[data-order=clinical]");
  checkLinks();
  assert(query("article details").open);
  assert.equal(query("article .pair").firstChild.className, "event");
  assert.equal(query("article .tile .code").textContent, "P01-P1");
  await click("[data-key='P04-H7']");
  assert.match(query("#count").textContent,/^1 of 160/);
  assert(query("#results details").open);
  await click("[data-key='hm.t-cell-proliferation-index']");
  assert.match(query("#count").textContent,/^1 of 292/);
  await click("[data-key='P04-H7']");
  await click("[data-key='P04.7']");
  assert.match(query("#count").textContent,/^1 of 42/);
  await click("[data-key='P04c']");
  assert.deepEqual(ids(),["P04c"]);
  await click("[data-view=terms]");
  change("#kind","provisional");
  assert.equal(all("#results details").length,10);
  change("#kind","");
  while(!query("#more").hidden)await click("#more");
  assert.equal(all("#results details").length,292);
  await click("[data-view=inventory]");
  change("#kind","PATHOGEN");
  assert.match(query("#count").textContent,/^79 of 160/);
  change("#kind","");
  while(!query("#more").hidden)await click("#more");
  assert.equal(all("#results details").length,160);
  assert(all("#results a").every(a=>a.href.startsWith("https://")));
  assert(!query("#results").textContent.includes("undefined"));
  assert.deepEqual(errors,[]);
  console.log("Passed offline search, filtering, pagination, references and round-trip navigation.");
})().catch(error=>{console.error(error);process.exitCode=1;}).finally(()=>window.close());
