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
  for(const r of net.regions) {
    jump(r.id);
    jump("region/"+r.id);
    check(by("#map-panel a[href='#network/q/"+r.example+"']"),"no example "+r.id);
    const p=net.paths.find(item=>item.id===r.id);
    const key="path/"+r.id;
    jump(key);
    check(by("#map-reading").textContent.includes(p.reading),"path reading "+r.id);
    contains(".map-local [data-target]",p.points,"path "+r.id);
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
  for(const e of net.links){
    const id=edgeId(e);
    jump(id);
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
    const [prefix,key]=hash.slice(1).split("/");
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
    for(const key of ["poster","table"])by("[data-map="+key+"]").click();
  }finally{URL.createObjectURL=create;HTMLAnchorElement.prototype.click=click;}
  const poster=new DOMParser().parseFromString(await saved.get("ikhis-network.svg").text(),"image/svg+xml");
  check(!poster.querySelector("parsererror") && poster.querySelectorAll(".m-node").length===net.nodes.length &&
    poster.querySelectorAll(".m-edge").length===net.links.length,"bad standalone SVG");
  const csv=await saved.get("ikhis-relationships.csv").text();
  check(csv.split("\r\n").length===net.links.length+1 && csv.includes("cftr") && !csv.includes("undefined"),"bad relationship CSV");
  route("#functions");check(!document.body.classList.contains("map-open"),"reader did not remount");
  jump("");
  check(!errors.length,errors.join(" / "));
  return keys.size+" network views, "+links.size+" links, search, keyboard and exports";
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
