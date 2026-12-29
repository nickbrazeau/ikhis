// This script is inserted only in a local diagnostic copy, never in the atlas.
async function checkNetwork(){
  const net=data.network, by=(s)=>main.querySelector(s);
  const all=(s)=>[...main.querySelectorAll(s)], edgeId=e=>e.source+"~"+e.target;
  const sizeChecks=new Set(), links=new Set(), errors=[];
  const check=(value,why)=>{ if(!value)throw new Error(why); };
  const keys=new Set();
  function checkSize(k){
    for(const s of ["#map-shell",".map-top",".map-tools","#map-reading",".map-panel-bar",".map-zoom","#map-files"]){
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
    ["C3a and C5a","fn.activate-complement~fn.trigger-inflammation"],["IFN-β","mol.ifnb"]])search(s,k);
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
  jump("paths");
  const bindings=net.experiments.flatMap(x=>x.links.map(b=>({x,b})));
  const stepNames=b=>net.paths.flatMap(p=>p.points.flatMap((k,i)=>k===b.target && i>0 &&
    p.points[i-1]===b.source?[p.id+"/"+i]:[]));
  const control=matches=>["Input varied","Response measured"].find(role=>
    matches.some(({x,b})=>x.group==="Controlled" && b.fit===role))||"";
  const gaps=net.links.filter(e=>stepNames(e).length && !control(bindings.filter(({b})=>edgeId(e)===edgeId(b))));
  for(const e of gaps)check(by("details a[href='#network/"+edgeId(e)+"']"),"missing step without control "+edgeId(e));
  for(const r of net.regions) {
    jump(r.id);
    const home=new Set(net.nodes.filter(n=>n.family===r.id).map(n=>n.id));
    check(all(".m-node.lit").length===home.size,"family highlight "+r.id);
    const expected=net.links.filter(e=>home.has(e.source)||home.has(e.target)).map(edgeId);
    const visible=new Set(all(".m-edge.lit").map(e=>e.dataset.link));
    check(visible.size===expected.length&&expected.every(k=>visible.has(k)),"family connections "+r.id);
    jump("region/"+r.id);
    check(by("#map-panel a[href='#network/q/"+r.example+"']"),"no example "+r.id);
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
  const same=(values,expected,label)=>check(values.length===expected.length &&
    values.every(v=>expected.includes(v)) && unique(values).length===values.length,"wrong "+label);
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
    for(const key of ["poster","table","contrasts"])by("[data-map="+key+"]").click();
  }finally{URL.createObjectURL=create;HTMLAnchorElement.prototype.click=click;}
  const poster=new DOMParser().parseFromString(await saved.get("ikhis-network.svg").text(),"image/svg+xml");
  check(!poster.querySelector("parsererror") && poster.querySelectorAll(".m-node").length===net.nodes.length &&
    poster.querySelectorAll(".m-edge").length===net.links.length,"bad standalone SVG");
  const csv=await saved.get("ikhis-relationships.csv").text();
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
    check(row.controlled_role===control(here),"wrong controlled role "+row.source_id);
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
      row.source_concept===b.source && row.target_concept===b.target && row.locator===o.locator &&
      row.direction===x.results.find(r=>r.observation===id).direction,"wrong experiment export "+i);
  });
  route("#functions");check(!document.body.classList.contains("map-open"),"reader did not remount");
  jump("");
  check(!errors.length,errors.join(" / "));
  return keys.size+" network views, "+links.size+" links, "+tests.length+" experiments and "+associations.length+" exported matches, search and keyboard";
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
