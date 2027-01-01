// This script is inserted only in a local diagnostic copy, never in the atlas.
async function checkNetwork(){
  const net=data.network, by=(s)=>main.querySelector(s);
  const all=(s)=>[...main.querySelectorAll(s)], edgeId=e=>e.source+"~"+e.target;
  const sizeChecks=new Set(), links=new Set(), errors=[];
  const check=(value,why)=>{ if(!value)throw new Error(why); };
  const same=(values,expected,label)=>check(values.length===expected.length &&
    values.every(v=>expected.includes(v)) && unique(values).length===values.length,"wrong "+label);
  const keys=new Set();
  function checkSize(k){
    for(const s of ["#map-shell",".map-top",".map-tools","#map-reading",".map-panel-bar",".map-zoom","#map-files","#cells-screen",".cell-scroll"]){
      const a=by(s);
      if(a && a.clientWidth && a.scrollWidth>a.clientWidth+2 && !sizeChecks.has(s)){
        sizeChecks.add(s);errors.push(k+" has "+s+" overflow "+a.scrollWidth+"/"+a.clientWidth);
      }
    }
  }
  function jump(k){
    route(k?"#network/"+k:"");
    keys.add(k);
    check(immuneMap.valid(k) && by("#map-shell") && by(".map-stage"),"page missing "+k);
    const v=by(".map-drawing").getAttribute("viewBox").split(" ").map(Number);
    check(v.length===4 && v.every(Number.isFinite) && v[2]>0 && v[3]>0,"bad camera "+k);
    check(!/(undefined|NaN|\[object Object\])/.test(by("#map-panel").textContent),"bad panel "+k);
    for(const a of all("#map-panel a[href^='#']")) links.add(a.hash);
    checkSize(k);
  }
  function search(s,path){
    const el=by("#map-find");
    el.focus();el.value=s;el.dispatchEvent(new Event("input"));
    const hits=all("#map-options a").map(a=>a.hash);
    check(hits.includes("#network/"+path),"search for "+s+" missing "+path+" got "+hits.slice(0,3));
    el.blur();
  }
  function contains(sel,expected,label){
    const actual=all(sel).map(el=>el.dataset.target);
    for(const v of expected)check(actual.includes(v),label+" missing "+v);
  }
  const graph=()=>by(".map-local");
  const local=()=>getComputedStyle(graph()).display!=="none";
  const toggle=()=>by("[data-map=alternate]").click();
  jump("");
  check(document.body.classList.contains("map-open"),"network not first page");
  check(all(".m-node").length===net.nodes.length && all(".m-edge").length===net.links.length &&
    all(".m-caption").length===net.links.length,"wrong node or edge count");
  for(const shape of [".overview",".portrait"]){
    check(all(shape+" .m-area").length===net.regions.length,"wrong regions");
    check(all(shape+" .m-arc").length===net.overview.length,"wrong overview");
  }
  for(const e of net.overview) search(e.label,edgeId(e));
  for(const k of ["fn.limit-injury","Injury limitation"])search(k,"fn.limit-damage");
  route("#network/fn.limit-injury");
  check(by("#map-copy").textContent.includes("earlier “Injury limitation” entry"),"retired function");
  for(const old of ["fn.limit-activation","fn.limit-damage"]){
    route("#network/fn.limit-injury~"+old);
    check(by("#map-copy").textContent.includes("one source of injury"),"retired link to "+old);
  }
  for(const [s,k] of [["Neutrophils","cell.neutrophil"],["T cells","cell.t"],["B cells","cell.b"],
    ["IgA","mol.iga"],["γδ T cell","cell.gd"],["PMID 16421365","s/16421365"],
    ["C3a and C5a","fn.activate-complement~fn.trigger-inflammation"],["IFN-β","mol.ifnb"],
    ["RANTES","mol.ccl5"],["IL-17E","mol.il25"],["CSF2","mol.csf2"],["IFNL3","mol.ifnl3"],
    ["Cytokine Dictionary","cytokines"],["Cell guide","cells"]])search(s,k);
  jump("cells");
  const directory=data.cell_index;
  const cellKeys=Object.keys(directory).filter(k=>k.startsWith("cell."));
  check(all(".cell-row").length===cellKeys.length && all(".cell-links a").length===227,"incomplete cell directory");
  for(const key of cellKeys){
    const row=by('.cell-row[data-key="'+key+'"]');
    check(row.querySelector(".cell-name").textContent.includes(T.get(key).label),"wrong name "+key);
    same([...row.querySelectorAll(".cell-links a")].map(a=>new URLSearchParams(a.hash.split("?")[1]).get("pick")),
      directory[key].pairs.map(p=>p.split("~").find(t=>t!==key)),"guide links "+key);
  }
  // Visit both endpoints. A cell and a function may feature different results
  // for the same pair, but following a link must preserve the starting example.
  const evidenceByPair=new Map();
  for(const x of net.experiments)for(const b of x.links){
    if(b.fit==="Related readout")continue;
    if(!evidenceByPair.has(edgeId(b)))evidenceByPair.set(edgeId(b),new Set());
    for(const id of b.observations)evidenceByPair.get(edgeId(b)).add(id);
  }
  function checkProfile(key,pair,via,expected){
    const path="cells?pick="+key+(via?"&via="+via:"");
    jump(path);
    const id=by(".cell-result a.map-line")?.hash.split("/").pop(), result=O.get(id);
    const details=by(".cell-sample")?.textContent, copy=by("#map-copy");
    check(by(".cell-row[aria-current]")?.dataset.key===key && by(".cell-on-map")?.hash==="#network/"+pair,
      "guide lost its selected concept or direction "+path);
    check(evidenceByPair.get(pair)?.has(id) && (!expected||id===expected) && result?.arm==="HOST" &&
      details?.includes(result.denominator) && details.includes(result.window) &&
      by('.cell-paper[href="#network/s/'+result.source+'"]'),"guide lost the measurement or source "+path);
    check(copy.scrollWidth<=copy.clientWidth+2,"guide profile overflow "+path);
  }
  let followed=0;
  for(const [key,row] of Object.entries(directory)){
    checkProfile(key,row.pair,"",row.observation);
    for(const pair of row.pairs){
      const other=pair.split("~").find(k=>k!==key);
      checkProfile(other,pair,key,row.pair===pair?row.observation:"");
      followed++;
    }
    if(followed%13<3)await new Promise(resolve=>setTimeout(resolve,0));
  }
  check(followed===454,"wrong number of reciprocal cell and function links");
  jump("cells?filter=RNA+screen+only");
  same(all(".cell-row").map(r=>r.dataset.key),["cell.nkt","cell.mono16"],"screen only");
  jump("cells?q=MAIT");
  check(by('.cell-row[data-key="cell.mait"]'),"cell alias search failed");
  jump("cells?view=functions&filter=No+measured+cell+link");
  check(all(".cell-row").length===13&&by('.cell-row[data-key="fn.regain"]')&&!by(".cell-links a"),"ungrounded cell assignment");
  jump("cells?pick=cell.microglia");
  check(by('#map-copy a[href="#network/o/myelin-amount"]')&&
    by('#map-copy a[href="#network/cell.microglia~fn.engulf"]'),"missing microglia measurement");
  jump("cells?pick=fn.engulf&via=cell.microglia");
  check(by('#map-copy a[href="#network/o/myelin-amount"]')&&
    by('#map-copy a[href="#network/experiment/'+directory["cell.microglia"].experiment+'"]'),"reverse link changed assay");
  // These two profiles highlight different observations on the same link.
  jump("cells?pick=cell.pre-b&via=fn.b-development");
  check(by('.cell-result a[href="#network/o/late-precursor-count"]'),"reverse route lost the precursor comparison");
  const lateB=O.get("late-precursor-count"), sample=by(".cell-sample").textContent;
  check(sample.includes(lateB.window)&&sample.includes(lateB.denominator),"missing timing or denominator");
  const followCell=selector=>jump(by(selector).hash.slice("#network/".length));
  followCell('#map-copy a[href*="pick=fn.b-development&via=cell.pre-b&result=late-precursor-count"]');
  check(by('.cell-result a[href="#network/o/late-precursor-count"]'),"round trip lost the precursor comparison");
  jump("cells?pick=cell.tuft");
  followCell(".cell-alternate");
  check(by('.cell-result a[href="#network/o/tuft-single"]'),"missing null comparison on tuft cell link");
  followCell('#map-copy a[href*="pick=fn.epithelial-fates&via=cell.tuft&result=tuft-single"]');
  check(by('.cell-result a[href="#network/o/tuft-single"]'),"lost alternate on a reverse link");
  jump("cells?pick=cell.tuft&via=fn.epithelial-fates&result=mono-specks");
  check(by('.cell-result a[href="#network/o/tuft-combined"]')&&!by('.cell-result a[href="#network/o/mono-specks"]'),
    "a result from another link was displayed");
  jump("cells?pick=fn.receive-signal&via=cell.mono16");
  check(by(".cell-caution").textContent.includes("RNA screen only"),"RNA limitation was lost on reverse link");
  jump("cells?pick=cell.nkt");
  check(by(".cell-caution").textContent.includes("RNA screen only"),"unspecified NKT mechanism");
  jump("cells?pick=fn.regain");
  check(by(".cell-caution").textContent.includes("No measured cell link"),"whole person attribution");
  jump("cells?q=%3Cscript%3Ezzy");
  check(!by(".cell-row")&&!by("#cells-screen script"),"unsafe cell search");
  const cellEvidence=data.cell_evidence.links;
  jump("cells?view=links");
  same(all(".cell-pair").map(a=>a.dataset.key),Object.keys(cellEvidence),"cell link inventory");
  for(const row of all(".cell-pair")){
    const pair=row.dataset.key, r=cellEvidence[pair], params=new URLSearchParams(row.hash.split("?")[1]);
    check(params.get("pick")===r.cell && params.get("via")===r.function &&
      params.get("result")===r.example && evidenceByPair.get(pair).has(r.example),"wrong link result "+pair);
  }
  for(const [filter,n] of [["No control",6],["New controls",54],["One report",136],
    ["Multiple controlled reports",36],["Shared study ID",5],["Controlled",221],["Input varied",29],
    ["Response measured",192],["v0.10 gaps",25],["New since v0.10",19],["Independent agreement",1],
    ["Separate collections",2],["Inconclusive trials",2],["Shared study",2],["Overlap unknown",4],
    ["Different tests",33],["Related outcome",1]]){
    jump("cells?view=links&filter="+encodeURIComponent(filter));
    check(all(".cell-pair").length===n,"cell evidence filter "+filter);
    if(Object.hasOwn(data.cell_evidence.assessments,filter)||filter==="Related outcome"){
      check(all(".cell-verdict").every(v=>v.textContent===filter),"mismatched review label "+filter);
      followCell(".cell-pair");
      check(by(".cell-compare").textContent.includes(filter),"review priority "+filter);
    }
  }
  const gapLinks=Object.entries(cellEvidence).filter(([,r])=>r.gap);
  jump("cells?view=links&filter=v0.10+gaps");
  same(all(".cell-pair").map(a=>a.dataset.key),gapLinks.map(([k])=>k),"v0.10 gaps");
  const gapRoutes=all(".cell-pair").map(a=>[a.dataset.key,a.hash.slice("#network/".length)]);
  for(const [k,path] of gapRoutes){
    jump(path);
    const {gap,role}=cellEvidence[k];
    check(by(".cell-gap")?.textContent.includes(gap.note)&&by(".cell-gap").dataset.open===String(!role)&&
      by('.cell-gap a[href="#network/o/'+gap.example+'"]')&&by('.cell-gap a[href="#network/o/'+gap.focus+'"]'),
      "missing gap evidence "+k);
    if(role)check(by(".cell-result a.map-line").hash==="#network/o/"+gap.focus,"wrong new control "+k);
    if(gap.fit==="Related readout")check(!by('.cell-result a[href="#network/o/'+gap.focus+'"]'),"near miss promoted "+k);
  }
  jump("cells?view=links&filter=No+control");
  check(by('.cell-pair[data-key="cell.tc17~fn.store-granules"]')&&
    !by('.cell-pair[data-key="cell.tc171~fn.store-granules"]'),"control borrowed from another CD8 population");
  followCell('.cell-pair[data-key="cell.tc22~fn.release-mediators"]');
  check(by(".cell-depth").textContent.includes("no controlled comparison")&&
    by(".cell-gap").textContent.includes("Related readout"),"adjacent CD8 readout promoted");
  jump("cells?view=links&filter=New+since+v0.10");
  followCell('.cell-pair[data-key="fn.expand~cell.plasmablast"]');
  check(by(".cell-on-map").hash==="#network/fn.expand~cell.plasmablast" &&
    by('.cell-result a[href="#network/o/plasmablast-yield"]') &&
    !by('.cell-result a[href="#network/o/blood-b-il21-plasmablast"]'),"plasmablast related result promoted");
  jump("cells?view=links&filter=Shared+study+ID");
  followCell('.cell-pair[data-key="cell.llpc~fn.persist"]');
  check(by(".cell-depth").textContent.includes("2 controlled reports · 1 study ID") &&
    by(".cell-sources").textContent.includes("GOMEZ-THYMUS") &&
    all(".cell-sources a").length===3,"lost shared study");
  jump("cells?view=links&filter=New+controls&group=F13");
  check(all(".cell-pair").length===13&&by(".cell-status b").textContent==="13 of 28"&&
    by("#cell-filters [name=filter] option:checked").textContent==="New since v0.9.0 (13)",
    "wrong function family or filtered denominator");
  followCell('.cell-pair[data-key="cell.th9~fn.release-mediators"]');
  check(by('.cell-result a[href="#network/o/th9-extra-il4"]') &&
    all(".cell-compare").length===10&&
    all(".cell-compare").some(a=>a.hash==="#compare/th9-extra-il4,th9-second-il4?link=cell.th9~fn.release-mediators"),
    "missing exact cross-report link");
  followCell('.cell-alternate[href*="th9-il-23-release"]');
  check(by(".cell-row[aria-current]")?.dataset.key==="cell.th9~fn.release-mediators" &&
    by(".cell-result").textContent.includes("no significant increase"),"lost alternate with null result");
  followCell('#map-panel a[href*="pick=fn.release-mediators&via=cell.th9"]');
  check(by("#cell-filters").elements.filter.value==="New controls" &&
    by("#cell-filters").elements.group.value==="F13" && by('.cell-result a[href="#network/o/th9-il-23-release"]'),
    "switching endpoints lost result or filters");
  jump("cells?view=links&q=20421880");
  check(by('.cell-pair[data-key="cell.th9~fn.release-mediators"]'),"cell source search");
  jump("cell.th9~fn.release-mediators");
  followCell(".cell-summary");
  check(by(".cell-compare")&&by('.cell-row[aria-current][data-key="cell.th9~fn.release-mediators"]'),
    "no route to study comparison from map link");
  jump("cell.mait");
  check(by('#map-panel a[href="#network/cells?pick=cell.mait"]'),"missing cell guide shortcut");
  jump("cytokines");
  check(all(".cy-grid tbody .cy-dot").length===1080 && all(".cy-grid tbody .hit").length===349,
    "cytokine matrix has missing or misclassified pairs");
  const gridRows=()=>all(".cy-grid tr[data-cy-key]").map(r=>r.dataset.cyKey);
  jump("cytokines?call=no");
  check(gridRows().length===37 && gridRows().includes("mol.il22"),"omitted below-threshold results");
  jump("cytokines?cell=cell.mono14&call=yes");
  check(gridRows().includes("mol.il23")&&!gridRows().includes("mol.il35"),"recipient filter");
  jump("cytokines?cell=cell.mono14&call=all");
  check(gridRows().length===11 && by("#cy-filters select[name=call]").value==="all",
    "highlighting a cell hid the all-population filter");
  jump("cytokines?signal=mol.cd40l&who=cell.nkt");
  check(by(".cy-focus").textContent.includes("Met criterion") && by(".cy-note").textContent.includes("NKT"),
    "CD40L disagreement lost");
  jump("cytokines?q=CSF2RB");
  check(gridRows().length===3&&gridRows().includes("mol.csf2"),"receptor group search");
  jump("cytokines?signal=mol.il22");
  check(by('#map-panel a[href="#network/experiment/colon-signal-flux"]'),"missing tissue comparison");
  jump("cytokines?view=rna&target=mol.cxcl8&row=2652");
  check(by(".cy-focus").textContent.includes("+5.133")&&by("#map-panel").textContent.includes("Table 8, row 2652"),
    "incorrect RNA measurement");
  jump("cytokines?view=rna&call=neither");
  check(by(".cy-line b").textContent==="1,821 rows" && by(".cy-pages a"),"RNA pagination or neither count");
  jump("cytokines?view=index&signal=mol.il38");
  check(all(".cy-list tbody tr").length===196 && all("#map-panel .ex-ref .ex-line").length===2,
    "reference index or IL-38 comparisons");
  jump("cytokines?view=index&call=listed");
  check(all(".cy-index tbody tr").length===49,"reference-only names must exclude the extra atlas names");
  jump("cytokines?view=index&call=gap&signal=mol.ifna13");
  check(all(".cy-index tbody tr").length===2 && by(".cy-note").textContent.includes("resolves") &&
    !by("#map-panel .ex-ref"),"unresolved genes acquired unsupported comparisons");
  jump("cytokines?view=index&signal=mol.ccl4l1");
  check(by("#map-panel a[href='#network/experiment/ccl4l-groups']"),"donor comparison missing for CCL4L1");
  jump("cytokines?view=index&call=other&signal=mol.il39");
  check(all(".cy-index tbody tr").length===10 && by('#map-panel a[href="#network/experiment/candidate-pair"]') &&
    !by('#map-panel a[href="#network/s/41446101"]'),"outside ligand credited to the screen");
  jump("cytokines?view=index&q=PF4V1&signal=mol.cxcl4v1");
  check(by('#map-panel a[href="#network/experiment/platelet-pair"]'),"variant lacks linked comparison");
  jump("cytokines?view=index&q=RANTES");
  check(all(".cy-list tbody tr").length===1 && by('[data-cy-key="mol.ccl5"]'),"chemokine alias");
  jump("cytokines?view=index&q=%3Cscript%3Ezzx");
  check(!by("#cy-screen script")&&by(".cy-empty"),"unsafe search term");
  jump("mol.il23");
  check(by('#map-panel a[href^="#network/cytokines?signal=mol.il23"]'),"profile unreachable from molecule");
  jump("full");
  const peek=by(".m-edge");
  peek.dispatchEvent(new PointerEvent("pointerover",{bubbles:true,pointerType:"mouse"}));
  check(all(".m-node.marked").length===2 && all(".m-caption.marked").length===1,"hover did not trace both endpoints");
  by(".map-stage").dispatchEvent(new PointerEvent("pointerleave"));
  check(!by(".marked"),"stale hover highlight");
  const vb=()=>by(".map-drawing").getAttribute("viewBox");
  const whole=vb(), stage=by(".map-stage");
  by("[data-map=in]").click();
  await new Promise(requestAnimationFrame);
  check(vb()!==whole,"zoom control");
  const after=vb();
  stage.dispatchEvent(new KeyboardEvent("keydown",{bubbles:true,key:"ArrowRight"}));
  await new Promise(requestAnimationFrame);
  check(vb()!==after,"keyboard pan");
  by("[data-map=fit]").click();
  check(vb()===whole,"fit to sheet");
  jump("guide");
  check(by("a[href='#network/experiments?review=other']"),"missing route from map guide to open questions");
  jump("paths");
  const bindings=net.experiments.flatMap(x=>x.links.map(b=>({x,b})));
  const stepNames=b=>net.paths.flatMap(p=>p.points.flatMap((k,i)=>k===b.target && i>0 &&
    p.points[i-1]===b.source?[p.id+"/"+i]:[]));
  const control=matches=>["Input varied","Response measured"].find(role=>
    matches.some(({x,b})=>x.group==="Controlled" && b.fit===role))||"";
  const gaps=net.links.filter(e=>stepNames(e).length && !control(bindings.filter(({b})=>edgeId(e)===edgeId(b))));
  for(const e of gaps)check(by("details a[href='#network/"+edgeId(e)+"']"),"missing step without control "+edgeId(e));
  if(!gaps.length)check(by("a[href='#network/experiments?review=steps']"),"missing previously open steps");
  for(const r of net.regions) {
    jump(r.id);
    const home=new Set(net.nodes.filter(n=>n.family===r.id).map(n=>n.id));
    check(all(".m-node.lit").length===home.size,"family highlight "+r.id);
    const expected=net.links.filter(e=>home.has(e.source)||home.has(e.target)).map(edgeId);
    const visible=new Set(all(".m-edge.lit").map(e=>e.dataset.link));
    check(visible.size===expected.length&&expected.every(k=>visible.has(k)),"family connections "+r.id);
    jump("region/"+r.id);
    check(by("#map-panel a[href='#network/q/"+r.example+"']"),"no example "+r.id);
    const fromHere=net.links.filter(e=>home.has(e.source)&&["action","restraint"].includes(e.kind));
    const evidenceFor=e=>control(bindings.filter(({b})=>edgeId(e)===edgeId(b)));
    const inputs=fromHere.filter(e=>evidenceFor(e)==="Input varied").length;
    const responses=fromHere.filter(e=>evidenceFor(e)==="Response measured").length;
    const summary=by(".ex-family-evidence").textContent;
    check(summary.includes("Of "+fromHere.length+" action")&&summary.includes("input on "+inputs+" and")&&
          summary.includes("response on "+responses+" more"),"family arrow counts "+r.id);
    const open=fromHere.filter(e=>!evidenceFor(e));
    check(all(".ex-family-evidence a").length===open.length&&open.every(e=>
      by(".ex-family-evidence a[href='#network/"+edgeId(e)+"'] small")?.textContent===
        data.experimental_review.links[edgeId(e)].open_question),"family limits "+r.id);
    const family=F.get(r.id);
    check(all(".map-function-group").length===family.branches.length,"branch count "+r.id);
    for(const k of family.branches.flatMap(b=>b.functions))
      check(by(".map-function-group a[href='#network/"+k+"']"),"missing function "+k);
    const p=net.paths.find(item=>item.id===r.id);
    const key="path/"+r.id;
    jump(key);
    check(by("#map-reading").textContent.includes(p.reading),"path reading "+r.id);
    contains(".map-local [data-target]",p.points,"path "+r.id);
    const row=net.path_examples.find(a=>a.id===p.id), example=by(".ex-example");
    const keyPair=row.first+","+row.second+"?link="+edgeId(row)+"&step="+stepNames(row).find(k=>k.startsWith(p.id+"/"));
    check(example.hash==="#compare/"+keyPair && example.textContent.includes(row.question),"path example "+r.id);
    check(all(".map-local .step-status").length===p.points.length-1,"missing step controls "+p.id);
    for(let i=1;i<p.points.length;i++){
      const k=p.points[i-1]+"~"+p.points[i], matches=bindings.filter(({b})=>edgeId(b)===k);
      const label=control(matches)?"With control":!matches.length?"No comparison":
        matches.every(({b})=>b.fit==="Related readout")?"Related only":"Other design";
      check(by(".map-local [data-target='"+k+"'] .step-status")?.textContent.trim()===label,
        "wrong control on "+p.id+" step "+i);
    }
    check(by("#map-copy a[href='#network/q/"+r.example+"']"),"path question "+r.id);
    toggle();
    check(!local() && all(".m-edge.lit").length===p.points.length-1,"path on map "+r.id);
    for(let i=1;i<p.points.length;i++){
      jump(key+"/"+i);
      const e=net.links.find(l=>l.source===p.points[i-1]&&l.target===p.points[i]);
      check(by("#map-copy").textContent.includes(e.explanation),"bad step "+key+"/"+i);
    }
    check(!immuneMap.valid(key+"/"+p.points.length),"accepted a missing step");
  }
  const marked=bindings=>{
    const expected=unique(bindings.filter(b=>b.fit!=="Related readout").map(edgeId));
    same(all(".m-edge.lit").map(a=>a.dataset.link),expected,"highlighted evidence");
    same(all(".m-caption g[data-fit]").filter(a=>a.style.display!=="none").map(a=>a.parentNode.dataset.link),
      expected,"visible evidence markers");
    for(const a of all(".m-caption.lit")){
      const matches=bindings.filter(b=>edgeId(b)===a.dataset.link);
      const fit=matches.some(b=>b.fit==="Input varied")?"Input varied":"Response measured";
      check(a.querySelector("g").dataset.fit===fit,"role from another study on "+a.dataset.link);
    }
  };
  const tests=net.experiments;
  const verifyList=(params,selected,keep=()=>true)=>{
    jump("experiments"+params);
    const urls=all(".ex-line").map(a=>a.hash);
    same(urls,selected.map(x=>"#network/experiment/"+x.id+params),"experiment list for "+params);
    marked(selected.flatMap(x=>x.links.filter(b=>keep(b,x))));
  };
  const nullResult=r=>["No clear difference","No response detected","Inconclusive"].includes(r.direction);
  verifyList("",tests);
  check(all(".ex-list").length===net.regions.length,"missing family in experiment index");
  search("bcma-compartments","experiment/bcma-compartments");
  verifyList("?group=Controlled",tests.filter(x=>x.group==="Controlled"));
  verifyList("?group=Model+reference",tests.filter(x=>x.group==="Model reference"));
  verifyList("?system=People",tests.filter(x=>x.system==="People"));
  for(const role of ["Input varied","Response measured","Related readout"]){
    verifyList("?fit="+role.replace(" ","+"),tests.filter(x=>x.links.some(b=>b.fit===role)),b=>b.fit===role);
  }
  verifyList("?unclear=1",tests.filter(x=>x.results.some(nullResult)),
    (b,x)=>x.results.some(r=>nullResult(r)&&b.observations.includes(r.observation)));
  const reviewed={...data.experimental_review.links,...data.experimental_review.introduced};
  for(const [filter,expected] of [["arrows",279],["added",22],["inputs",127],["responses",149],["other",3],
                                  ["unmapped",67],["related",42],["steps",7],["limited",2]]){
    const role=filter==="inputs"?"Input varied":filter==="responses"?"Response measured":"";
    const current=(b,x)=>{
      const best=control(bindings.filter(item=>edgeId(item.b)===edgeId(b)));
      return best?x.group==="Controlled"&&b.fit===best:b.fit!=="Related readout";
    };
    const keys=new Set(net.links.filter(e=>{
      const key=edgeId(e), r=reviewed[key];
      if(filter==="steps")return stepNames(e).length&&!r.was.startsWith("controlled");
      if(e.kind!=="action"&&e.kind!=="restraint")return false;
      if(filter==="added")return !!r.edition;
      if(role)return control(bindings.filter(({b})=>edgeId(b)===key))===role;
      if(filter==="other")return !control(bindings.filter(({b})=>edgeId(b)===key));
      if(filter==="limited"){
        const ids=bindings.filter(({b,x})=>edgeId(b)===key&&current(b,x)).flatMap(({b})=>b.observations);
        return ids.length&&ids.every(k=>/^Abstract|excerpt/.test(O.get(k).access));
      }
      return filter==="arrows"||r.was===(filter==="related"?"related only":filter);
    }).map(edgeId));
    const matches=(b,x)=>keys.has(edgeId(b))&&b.fit!=="Related readout"&&
      (filter!=="limited"||current(b,x))&&
      (!role||b.fit===role)&&(!(role||filter==="steps")||x.group==="Controlled");
    verifyList("?review="+filter,tests.filter(x=>x.links.some(b=>matches(b,x))),matches);
    check(keys.size===expected&&all(".m-edge.lit").length===expected,"review group "+filter);
    if(["other","limited","steps"].includes(filter)){
      same(all(".ex-review-list a").map(a=>a.hash),[...keys].map(k=>"#network/"+k),"arrow list "+filter);
      check(local(),"missing diagram of review links "+filter);
      const shown=[];
      for(let i=0;i<keys.size;i++){
        shown.push(...unique(all(".map-local [data-target*='~']").map(a=>a.dataset.target)));
        const next=by("#map-pager [data-map=next]");
        if(by("#map-pager").hidden||next.disabled)break;
        next.click();
      }
      same(shown,[...keys],"visible review links "+filter);
      toggle();
      check(!local()&&by("[data-map=alternate]").textContent==="Links","review on full map "+filter);
      toggle();
      check(local(),"return to review links "+filter);
    }
    if(filter==="other")for(const k of keys)
      check(by(".ex-review-list a[href='#network/"+k+"'] small")?.textContent===reviewed[k].open_question,
            "open question in comparison list "+k);
  }
  verifyList("?group=Controlled&review=other",[]);
  verifyList("?fit=Response+measured&review=inputs",[]);
  verifyList("?fit=Input+varied&review=responses",[]);
  verifyList("?fit=Related+readout&review=arrows",[]);
  verifyList("?group=Model+reference&fit=Input+varied",[]);
  check(by(".ex-empty"),"missing no-results message");
  for(const f of net.regions) verifyList("?family="+f.id,tests.filter(x=>x.family===f.id));
  const field=by("#experiment-filters [name=group]");
  field.focus();
  verifyList("?family=F09&group=Controlled",tests.filter(x=>x.family==="F09"&&x.group==="Controlled"));
  check(document.activeElement===by("#experiment-filters [name=group]"),"lost keyboard focus on filter");
  jump("experiment/bcma-compartments?family=F09&group=Controlled");
  check(by(".ex-back").hash==="#network/experiments?family=F09&group=Controlled","lost experiment filters");
  check(!immuneMap.valid("experiment/unknown"),"accepted missing experiment");
  for(const x of tests){
    jump("experiment/"+x.id);
    const text=by("#map-copy").textContent;
    check(local() && [x.change,x.reference,x.design].every(v=>text.includes(v)),"incomplete comparison "+x.id);
    const records=x.results.map(r=>O.get(r.observation));
    contains(".map-local [data-target]",[...records.map(o=>"o/"+o.id),"s/"+records[0].source],x.id);
    const cards=all(".ex-outcome");
    check(cards.length===records.length,"wrong number of outcomes "+x.id);
    records.forEach((o,i)=>{
      check([o.estimate,o.uncertainty,o.locator,o.denominator,o.qualification,x.results[i].direction]
        .every(v=>cards[i].textContent.includes(v)),"missing observation detail "+o.id);
    });
    for(const b of x.links){
      check(text.includes(b.scope)&&by(".ex-boundary a[href='#network/"+edgeId(b)+"']"),"missing map scope "+x.id);
    }
    marked(x.links);
    if(x.links.some(b=>b.fit!=="Related readout")){
      toggle();
      check(!local(),"missing map "+x.id);
      marked(x.links);
    } else check(by("[data-map=alternate]").hidden,"offered a measured link for context only "+x.id);
  }
  for(const e of net.links){
    const id=edgeId(e);
    jump(id);
    check(Boolean(by(".ex-review a[href='#network/experiments?review=limited']"))===Boolean(reviewed[id]?.limited),
          "source access flag "+id);
    if(reviewed[id]?.now==="other design")
      check(by(".ex-review a[href='#network/experiments?review=other']")&&
            by(".ex-review").textContent.includes(reviewed[id].open_question),"missing comparison limit "+id);
    else if(reviewed[id]&&reviewed[id].was!==reviewed[id].now)
      check(by(".ex-review a[href='#network/experiment/"+reviewed[id].example+"']"),"missing example "+id);
    const matches=tests.flatMap(x=>x.links.filter(b=>edgeId(b)===id).map(b=>({x,b})));
    check(all(".ex-match").length===matches.length,"wrong comparison count "+id);
    const exact=matches.flatMap(({b})=>b.observations), compare=by(".ex-compare");
    check(Boolean(compare)===(exact.length>=2),"wrong comparison availability "+id);
    if(compare){
      const [parts,query]=compare.hash.slice(9).split("?");
      const k=new URLSearchParams(query).get("link");
      check(k===id,"wrong comparison link "+id);
      const pair=hostEvidence.linkedPair(k,parts.split(","));
      same(pair.rows.map(v=>v.o.id),exact,"result options "+id);
    }
    for(const {x,b} of matches){
      const card=by(".ex-open[href='#network/experiment/"+x.id+"']")?.closest(".ex-match");
      check(card && card.dataset.role===b.fit && card.textContent.includes(b.scope),"wrong scope "+id+" "+x.id);
      same([...card.querySelectorAll(".ex-measure")].map(a=>a.hash),b.observations.map(k=>"#network/o/"+k),
        "outcome subset for "+x.id+" on "+id);
    }
    check(by("#map-copy").textContent.includes(e.explanation),"missing explanation "+id);
    check(all(".m-node.lit").length===2 && all(".m-edge.lit").length===1,"wrong endpoints "+id);
    if(!local())toggle();
    contains(".map-local [data-target]",[e.source,e.target],id);
    const urls=all("#map-copy a").map(a=>a.getAttribute("href"));
    for(const ref of e.reading) {
      if(ref.startsWith("@")){
        const q=Q.get(ref.slice(1));
        check(urls.includes("#network/q/"+q.id),"missing example "+id+" "+ref);
        for(const o of members(q).filter(o=>o.terms.includes(e.source) || o.terms.includes(e.target))){
          check(urls.includes("#network/o/"+o.id),"missing tagged result "+id+" "+o.id);
        }
      } else check(urls.includes(net.reading.find(r=>r.id===ref).url),"missing reading "+ref);
    }
  }
  for(const n of net.nodes){
    jump(n.id);
    check(by("#map-copy").textContent.includes(T.get(n.id).definition),"missing definition "+n.id);
    const gap=T.get(n.id).gap;
    const note=T.get(n.id).measurement;
    if(note){
      check(by(".function-gap")?.textContent.includes(note.reason),"missing study limit "+n.id);
      check(by(".function-gap a[href='#network/experiment/"+note.experiment+"']"),"missing experiment "+n.id);
      check(by(".function-gap a[href='#network/q/"+note.question+"']"),"missing question "+n.id);
    }
    if(gap){
      check(by("#map-copy").textContent.includes(gap.reason),"missing gap "+n.id);
      check(by(".function-gap a[href='#network/q/"+gap.question+"']"),"missing comparison for gap "+n.id);
    }
    if(!local())toggle();
    const neighborIds=net.links.filter(e=>e.source===n.id||e.target===n.id).map(edgeId);
    contains(".map-local [data-target]",neighborIds,"neighbors "+n.id);
  }
  for(const q of entries){
    jump("q/"+q.id);
    check(by("#map-copy").textContent.includes(q.focus.reading),"missing reading "+q.id);
    const pair=[q.focus.host,q.focus.clinical];
    check(local(),"expected paired graph for "+q.id);
    contains(".map-local [data-target]",pair.flatMap(id=>["o/"+id,"s/"+O.get(id).source]),q.id);
    const count=unique(pair.map(id=>O.get(id).source)).length;
    check(all(".map-local [data-target^='s/']").length===count,"merged unrelated sources "+q.id);
    check(by("#map-copy a[href='#compare/"+pair.join(",")+"']"),"no full comparison "+q.id);
  }
  for(const o of [O.get("lupus-admission"),O.get("P01-H6"),O.get("P03-H1"),O.get("P05-P7"),
    ...observations.filter(o=>o.terms.length>=11 || S.get(o.source).pending_correction)]){
    jump("o/"+o.id);
    check(all(".m-node.lit").length===net.nodes.filter(t=>o.terms.includes(t.id)).length,
      "inherited unrelated functions "+o.id);
    check(by("#map-copy").textContent.includes(o.estimate),"missing result "+o.id);
    if(o.corroboration)check(by("#map-copy").textContent.includes(o.corroboration),"missing check "+o.id);
    jump("s/"+o.source);
  }
  jump("pt.influenza-vaccine");
  const page=()=>all(".map-local [data-target^='o/']").map(v=>v.dataset.target);
  const shown=[...page()];
  for(let i=0;i<100 && !by("[data-map=next]").disabled;i++){
    by("[data-map=next]").click();shown.push(...page());
  }
  check(shown.length===observations.filter(o=>o.terms.includes("pt.influenza-vaccine")).length &&
    unique(shown).length===shown.length,"duplicate or missing paged items");
  jump("da.cqtl");
  check(!all(".m-node.lit").length && by("#map-copy").textContent.includes("no study result"),"unused term");
  for(const hash of links){
    const [prefix,key]=hash.slice(1).split("?")[0].split("/");
    if(prefix==="network")check(immuneMap.valid(hash.slice(9)),"dead map link "+hash);
    else if(prefix==="compare")check(key.split(",").every(k=>O.has(k)),"bad comparison "+hash);
    else if(key)check(({q:Q,o:O,term:T,source:S,family:F,followup:Followup})[prefix]?.has(key),"dead reader link "+hash);
  }
  jump("full");
  const saved=new Map();
  const create=URL.createObjectURL, click=HTMLAnchorElement.prototype.click;
  let blob;
  try{
    URL.createObjectURL=b=>{blob=b;return "blob:test";};
    HTMLAnchorElement.prototype.click=function(){saved.set(this.download,blob);};
    for(const key of ["poster","table","contrasts","matrix","rna","signals"])by("[data-map="+key+"]").click();
  }finally{URL.createObjectURL=create;HTMLAnchorElement.prototype.click=click;}
  const poster=new DOMParser().parseFromString(await saved.get("ikhis-network.svg").text(),"image/svg+xml");
  check(!poster.querySelector("parsererror") && poster.querySelectorAll(".m-node").length===net.nodes.length &&
    poster.querySelectorAll(".m-edge").length===net.links.length,"bad standalone SVG");
  const csv=await saved.get("ikhis-relationships.csv").text();
  for(const [key,n] of [["matrix",1080],["rna",3162],["signals",196]]){
    const table=await saved.get("ikhis-cytokines-"+key+".csv").text();
    check(table.trim().split("\r\n").length===n+1 && table.includes(data.cytokines.doi) &&
      !table.includes("undefined"),"cytokine CSV "+key);
    if(key==="signals"){
      const outside=table.split("\r\n").find(line=>line.includes("mol.il39"));
      check(outside.includes("33259477") && !outside.includes(data.cytokines.doi),
        "independent comparison provenance in molecule export");
    }
  }
  check(csv.split("\r\n").length===net.links.length+1 && csv.includes("cftr") && !csv.includes("undefined"),"bad relationship CSV");
  function rowsOf(text){
    const [first,...lines]=text.trim().split("\r\n"), names=first.split(",");
    check(unique(names).length===names.length,"duplicate CSV field name");
    return lines.map(line=>{
      const cells=[...line.matchAll(/"((?:""|[^"])*)"(?:,|$)/g)].map(m=>m[1].replaceAll('""','"'));
      check(cells.length===names.length,"wrong number of CSV cells");
      return Object.fromEntries(names.map((k,i)=>[k,cells[i]]));
    });
  }
  const relations=rowsOf(csv);
  for(const row of relations){
    const here=bindings.filter(({b})=>b.source===row.source_id&&b.target===row.target_id);
    const history=reviewed[row.source_id+"~"+row.target_id];
    check(row.baseline_edition===(history?.was?data.experimental_review.edition:"")&&
      row.introduced_in===(history?.edition||"")&&
      row.baseline_evidence===(history?.was||"")&&row.current_evidence===(history?.now||"")&&
      row.measured_access===(history?.access.join(" | ")||"")&&row.current_access===(history?.current_access.join(" | ")||"")&&
      row.example_experiment===(history?.example||"")&&row.open_question===(history?.open_question||""),
      "wrong review columns "+row.source_id);
    check(row.controlled_role===control(here),"wrong controlled role "+row.source_id);
    const cell=cellEvidence[row.source_id+"~"+row.target_id], first=cell?.comparisons[0], gap=cell?.gap;
    check(row.cell_baseline===(cell?.prior?data.cell_evidence.edition:"") &&
      row.cell_previous_role===(cell?.prior?(cell.prior.role||"No control"):"") &&
      row.cell_example===(cell?.example||"") && row.cell_note===(first?.note||"") &&
      row.cell_assessment===(first?.assessment||"") && row.cell_reviews===(first?JSON.stringify(cell.comparisons):"") &&
      row.cell_compare===(first?[first.first,first.second].join(" "):""),
      "missing cell baseline or comparison "+row.source_id);
    check(row.cell_review_edition===(gap?data.cell_evidence.review.edition:"") &&
      row.cell_review_reports===(gap?.reports.join(" ")||"") && row.cell_review_previous_result===(gap?.example||"") &&
      row.cell_review_focus===(gap?.focus||"") && row.cell_review_fit===(gap?.fit||"") &&
      row.cell_review_note===(gap?.note||""),"missing gap export "+row.source_id);
    check(row.cell_related_reviews===(cell?.related.length?JSON.stringify(cell.related):""),
      "wrong related outcome in cell export "+row.source_id);
    for(const [name,ids] of [["cell_reports",cell?.reports],["cell_studies",cell?.studies],
      ["cell_controlled_reports",cell?.controlled],["cell_controlled_studies",cell?.controlled_studies]]){
      check(row[name]===(ids||[]).join(" "),"wrong cell CSV "+name+" "+row.source_id);
    }
    check(row.path_steps===stepNames({source:row.source_id,target:row.target_id}).join(" "),"wrong path metadata");
    for(const fit of ["Input varied","Response measured","Related readout"]){
      const field=fit.toLowerCase().replace(" ","_");
      same(row[field].split(" ").filter(Boolean),here.filter(t=>t.b.fit===fit).map(t=>t.x.id),"relationship CSV "+fit);
    }
  }
  const associations=rowsOf(await saved.get("ikhis-experiment-links.csv").text());
  const expected=bindings.flatMap(({x,b})=>b.observations.map(id=>({x,b,id})));
  check(associations.length===expected.length,"wrong number of experiment exports");
  associations.forEach((row,i)=>{
    const {x,b,id}=expected[i], o=O.get(id);
    const examples=net.path_examples.filter(r=>edgeId(r)===edgeId(b) && [r.first,r.second].includes(id));
    check(row.path_steps===stepNames(b).join(" ") && row.path_examples===examples.map(r=>r.id).join(" "),
      "wrong path example "+id);
    check(row.experiment_id===x.id && row.result_id===id && row.fit===b.fit && row.scope===b.scope &&
      row.condition===x.change && row.reference===x.reference && row.source_id===o.source &&
      row.result_contrast===o.contrast && row.report_url===(S.get(o.source).reading||"") &&
      row.source_concept===b.source && row.target_concept===b.target && row.locator===o.locator &&
      row.direction===x.results.find(r=>r.observation===id).direction,"wrong experiment export "+i);
  });
  route("#functions");check(!document.body.classList.contains("map-open"),"reader did not remount");
  jump("");
  check(!errors.length,errors.join(" / "));
  return keys.size+" network views, "+links.size+" links, "+followed+" cell guide routes, "+tests.length+" experiments and "+associations.length+" exported matches, search and keyboard";
}

(async()=>{
  const status=document.getElementById("test-report");
  try {
    const result=await checkNetwork();
    status.textContent="Network checks passed at "+innerWidth+" px. "+result+".";
    console.log(status.textContent);
  } catch(error){
    status.textContent="Network check failed. "+error.message;
    console.error(error.message,error.stack);
  }
})();
