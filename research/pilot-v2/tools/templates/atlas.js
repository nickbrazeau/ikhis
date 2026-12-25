"use strict";
const by = id => document.getElementById(id);
const db = JSON.parse(by("data").textContent);
const entries = db.entries, inv = db.inventory, comparisons = db.comparisons;
const labels = db.labels;
const defs = db.terms;
const extraLabels = {H1:"Donors and droplets",H2:"Cell source",H3:"Cell counts over time",
  C1:"Invasive fungal disease",C2:"Malaria episodes",C3:"TB infection and disease"};
const termsByRecord = {}, recordsByTerm = {}, phrases = {};
const split = s => (s || "").split(/\s+/).filter(Boolean);
const esc = s => String(s ?? "").replaceAll("&","&amp;").replaceAll("<","&lt;")
    .replaceAll(">","&gt;").replaceAll('"',"&quot;").replaceAll("'","&#39;");
const flatten = text => String(text).toLowerCase().normalize("NFKD")
    .replace(/[\u0300-\u036f]/g,"").replaceAll("β"," beta ").replaceAll("α"," alpha ")
    .replaceAll("γ"," gamma ").replace(/\binterleukin\s*/g,"il ").replace(/\bil(?=\d)/g,"il ")
    .replace(/\bpmid(?=\d)/g,"pmid ").replace(/[^a-z0-9α-ω]+/g," ").trim();
const text = (tag,content,cls="") => "<"+tag+' class="'+cls+'">'+esc(content)+"</"+tag+">";
const opt = (k,v) => '<option value="'+esc(k)+'">'+esc(v)+'</option>';
const ref = (url,label) => '<a target="_blank" rel="noopener noreferrer" href="'+esc(url)+'">'+esc(label)+'</a>';
const jump = (view,key,label) => '<button class="link" data-jump="'+view+'" data-key="'+esc(key)+'">'+esc(label)+'</button>';
const facts = pairs => "<dl>"+pairs.filter(pair=>pair[1]).map(([k,v])=>text("dt",k)+text("dd",v)).join("")+"</dl>";
const code = s => text("span",s,"code");
const tag = (s,style="") => text("span",s,"tag "+style);
const para = s => text("p",s);
const note = s => text("div",s,"note");
const row = s => '<div class="row">'+s+'</div>';
const fold = (title,content,cls="item") => '<details class="'+cls+'"><summary>'+title+'</summary><div class="body">'+content+'</div></details>';
for (const [key,item] of Object.entries(inv)) {
  termsByRecord[key] = split(item.term_ids);
  for (const term of termsByRecord[key]) (recordsByTerm[term] ??= []).push(key);
}
for (const m of db.mappings) (phrases[m.term_id] ??= []).push(m.raised_term+" ("+m.source+")");
function termWords(key) {
  return [defs[key].label, key, ...(phrases[key]||[])].join(" ");
}
const obsWords = key => [key,inv[key].measure,inv[key].identifiers,inv[key].study,inv[key].scope,
   ...termsByRecord[key].map(termWords),...Object.values(db.evidence[key]||{})].join(" ");
function prepare(view) {
  return Object.entries(db[view]).map(([key,r])=>{
    let ids, group, kind, words = Object.values(r).join(" ");
    switch (view) {
      case "comparisons":
        ids = split(r.evidence); group=[key.slice(0,3)]; kind=r.design;
        words += " "+ids.map(obsWords).join(" ")+" "+labels[kind]+" "+
          db.additional[key].map(source=>source.label).join(" ");
        break;
      case "terms":
        ids=recordsByTerm[key]||[]; group=[...new Set(ids.map(id=>inv[id].entry))];
        kind = key.startsWith("v2.") ? "provisional" : r.type;
        words += " "+key+" "+termWords(key)+" "+ids.join(" ");
        break;
      case "parents":
        group=[key.slice(0,3)]; kind=r.prior;
        words+=" "+r.parts.map(p=>Object.values(p).join(" ")).join(" ");
        break;
      case "inventory":
        group=[r.entry]; kind=r.arm; words+=" "+obsWords(key); break;
    }
    return {key,group,kind,words:flatten(words+" "+group.map(k=>entries[k]?.function||extraLabels[k]).join(" "))};
  });
}
const sets = Object.fromEntries(["comparisons","inventory","parents","terms"].map(k=>[k,prepare(k)]));
let view="comparisons", order="host", page=40, exact="", current=[];
function tile(key,link=true) {
  const m=db.evidence[key];
  return '<div class="tile">'+row(code(key)+tag(m.access)+ref(m.source,"Open source ↗"))+
    para(m.outcome)+text("p",m.estimate,"tnum")+para(m.uncertainty)+
    facts([["Contrast",m.contrast],["Denominator",m.denominator],["Window",m.window],["Limits",m.qualification],
      ["Source",m.study],["Location",m.locator],["Local check",m.check]])+
    (link?jump("inventory",key,"Observation and dictionary terms"):"")+'</div>';
}
function pair(r) {
  const block=(cls,label,value)=>'<div class="'+cls+'">'+text("div",label,"eyebrow")+text("strong",value)+'</div>';
  const a=block("metric","Measurement",r.measurement), b=block("event","Outcome",r.event);
  return '<div class="pair">'+(order==="host"?a+b:b+a)+'</div>';
}
function compare(key) {
  const r=comparisons[key], ids=split(r.evidence), ex=db.experiments[key];
  const sequence=key==="P05c"?"Measurement at cohort entry, same-day event order unknown":
    r.order==="na"?"":r.order==="before"?"Measurement before event":r.order==="after"?"Measurement after event":"Ordering unclear";
  const tags = code(key)+tag(labels[r.design],r.design)+tag(r.comparison)+
    (key==="P04c"?tag("Risk set uncertain"):key==="P05c"?tag("Same-day order uncertain"):"");
  const limits = facts([["Population",r.population],["Timing",sequence],
    ["Risk set",r.risk==="na"?"":key==="P04c"?"Complete assumed, uncertain whether later cases could enter earlier risk sets":r.risk],
    ["Analysis",r.analysis==="none"?"":r.analysis],["Individual",r.individual_result],["Alternative",r.alternative],
    ["Review",r.reconciliation],["Experiment",ex?.judgment],
    ["Reader A / B",r.reader_a.split("/")[0]+" / "+r.reader_b.split("/")[0]]]);
  if (order==="clinical") ids.reverse();
  const linkIds=[...new Set(ids.flatMap(id=>split(inv[id].proposals)))];
  const more=db.additional[key].map(source=>ref(source.url,source.label+" ↗")).join(" · ");
  return "<article>"+row(tags)+pair(r)+text("p",r.result,"statement")+
    fold("Evidence and limits · "+ids.join(" · "),limits+ids.map(id=>tile(id)).join("")+
      (more?para("Additional source records")+more:"")+
      (linkIds.length ? para("Related proposals")+linkIds.map(p=>jump("parents",p,p)).join(""):""),"details")+"</article>";
}
function observation(key) {
  const r=inv[key];
  const details = facts([["Study family",r.study],["References",r.identifiers],["Role",r.role],["Imposed",r.imposed],["Unit",r.unit],
    ["Scope",r.scope],["Use",r.use],["Original access",r.original_access],["Location",r.locator],
    ["Source update",r.amendment],["Remaining limit",r.amendment_limit]]);
  return fold(code(key)+esc(r.measure)+tag(r.arm)+tag(r.imposed),
    details+row(ref(r.source,"Study record ↗")+(r.amendment_url?ref(r.amendment_url,"Source update ↗"):""))+
    (db.evidence[key]?tile(key,false):"")+
    (r.fixed_comparisons||r.proposals?para("Related records"):"")+split(r.fixed_comparisons).map(q=>jump("comparisons",q,q)).join("")+
      split(r.proposals).map(q=>jump("parents",q,q)).join("")+
    text("p","Dictionary · "+r.dictionary,"sub")+
    termsByRecord[key].map(k=>jump("terms",k,defs[k].label)).join(""));
}
function meaning(key) {
  const r=defs[key], refs=recordsByTerm[key]||[];
  return fold(esc(r.label)+tag(r.type||"provisional")+tag(refs.length+" uses"),
    para(r.definition)+facts([["Keep apart",r.keep_apart_from],["Identifier",key],
    ["Source wording",(phrases[key]||[]).join(" · ")]])+
    (refs.length ? refs.map(id=>jump("inventory",id,id)).join(""):para("Dictionary reference with no tagged observation.")));
}
function proposal(key) {
  const r=db.parents[key];
  return fold(code(key)+esc(order==="host"?r.measurement:r.event)+tag(r.designs.split(" ").join(" + ")),
    pair(r)+facts([["Earlier finding",r.prior],["First reader",r.lead_designs],["Second reader",r.reviewer_designs],
        ["Resolution",r.resolution],["Flag",r.flagged],["Response",r.response],["Pending",r.residual]])+
    r.parts.map(p=>'<div class="tile">'+tag(labels[p.design])+para(p.measurement+" → "+p.event)+para(p.reason)+
        split(p.records).map(k=>jump("inventory",k,k)).join("")+'</div>').join("")+
    (r.primary?jump("comparisons",r.primary,"Open "+r.primary):""));
}

const views = {
  comparisons:["All designs","Design labels describe the two results. A shared trial or a statistical association cannot establish how treatment worked.",compare],
  inventory:["All perspectives","An observation may describe a study population, a response, an outcome or contextual information. The original archive and new readings remain separate.",observation],
  terms:["All meanings","282 archived terms and 10 provisional labels for the sixth question. A use means the record discusses the term, even when the endpoint explicitly excludes it.",meaning],
  parents:["All earlier findings","Earlier labels are historical. Open any proposal to inspect the judgments for each study and outcome. Split rows are not independent studies.",proposal]
};
function setView(next,match="") {
  view=next; exact=match; page=40;
  const v=views[view], list=sets[view];
  by("query").value=match;
  by("entry").innerHTML=opt("","All questions")+[...new Set(list.flatMap(t=>t.group))].sort()
    .map(k=>opt(k,k+" · "+(entries[k]?.function||extraLabels[k]))).join("");
  by("kind").innerHTML=opt("",v[0])+[...new Set(list.map(t=>t.kind))].sort()
    .map(k=>opt(k,view==="comparisons"?labels[k]:k)).join("");
  by("help").textContent=v[1];
  for (const el of document.querySelectorAll("[data-view]")) el.setAttribute("aria-pressed",el.dataset.view===view);
  by("order").hidden=!(view==="parents"||view==="comparisons");
  render();
}
function render() {
  const words=split(flatten(by("query").value)), g=by("entry").value, filter=by("kind").value;
  current=sets[view].filter(r=>(exact?r.key===exact:words.every(w=>w.length<=3?(" "+r.words+" ").includes(" "+w+" "):r.words.includes(w)))
    &&(!g||r.group.includes(g))&&(!filter||r.kind===filter));
  if(view==="terms")current.sort((a,b)=>defs[a.key].label.localeCompare(defs[b.key].label,"en"));
  const open = new Set([...document.querySelectorAll("#results details[open]")].map(el=>el.dataset.record));
  let html="", prior="";
  for (const item of current.slice(0,page)) {
    const g=item.group[0];
    if(view==="comparisons" && prior!==g) {
      const e=entries[g];
      html+='<div class="group">'+text("div",g+" · "+e.function,"kicker")+text("h2",e.question)+
        (filter||words.length?"":para(e.answer))+"</div>";
      prior=g;
    }
    html+=views[view][2](item.key).replace("<details ",'<details data-record="'+esc(view+"/"+item.key)+'" ');
  }
  by("results").innerHTML=html||note("No matching records. Try a shorter phrase or reset the filters.");
  for(const detail of by("results").querySelectorAll("details")){
    if(exact||open.has(detail.dataset.record)) detail.open=true;
  }
  by("count").textContent=current.length+" of "+sets[view].length+" "+(view==="parents"?"proposals":view==="inventory"?"observations":view);
  by("more").hidden=current.length<=page;
  by("more").textContent="Show "+Math.max(0,Math.min(40,current.length-page))+" more";
  for (const el of document.querySelectorAll("[data-order]"))el.setAttribute("aria-pressed",el.dataset.order===order);
}
function navigate(view, key="") {
  const value=view+(key?"/"+encodeURIComponent(key):"");
  if(location.hash.slice(1)!==value)location.hash=value; else loadHash();
}
function loadHash() {
  const [kind,key] = location.hash.slice(1).split("/");
  let id="";
  try{id=decodeURIComponent(key||"");}catch{}
  const v=Object.hasOwn(views,kind)?kind:"comparisons";
  setView(v,Object.hasOwn(db[v],id)?id:"");
  if(location.hash && document.querySelector("nav").scrollIntoView)
    document.querySelector("nav").scrollIntoView({block:"start"});
}
for(const el of [by("query"),by("entry"),by("kind")]){
  el.addEventListener(el===by("query")?"input":"change",()=>{exact="";page=40;render()});
}
document.addEventListener("click",e=>{
  const b=e.target.closest("button");
  if(!b)return;
  if(b.dataset.view) navigate(b.dataset.view);
  if(b.dataset.jump) navigate(b.dataset.jump,b.dataset.key);
  if(b.dataset.order) {order=b.dataset.order; render()}
  if(b.id==="clear") {navigate(view);by("query").focus()}
  if(b.id==="more") {page+=40;render()}
});
window.addEventListener("hashchange",loadHash);
loadHash();
