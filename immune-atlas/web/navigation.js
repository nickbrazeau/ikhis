function route(fragment=location.hash) {
  const [requested,...bits] = fragment.slice(1).split("?");
  // Keep links saved from the earlier diagram. Both old edges now open
  // the distinction between restraint in F11 and tissue protection in F12.
  const address=new Map([
    ["term/fn.limit-injury","term/fn.limit-damage"],
    ["network/fn.limit-injury","network/fn.limit-damage"],
    ["network/fn.limit-injury~fn.limit-activation","network/fn.limit-activation~fn.limit-damage"],
    ["network/fn.limit-injury~fn.limit-damage","network/fn.limit-activation~fn.limit-damage"]
  ]).get(requested)||requested;
  const [path,key=""] = (address||"network").split("/");
  const params = new URLSearchParams(bits.join("?"));
  if (path==="network") {
    immuneMap.show(address.split("/").slice(1).join("/"),params);
    return;
  }
  immuneMap.close();
  const q = path==="q" && Q.get(key);
  const obs = path==="o" && O.get(key);
  const active = q ? "functions" : obs ? obs.arm.toLowerCase() :
    ({family:"functions",synthesis:"functions",tissues:"functions",term:"dictionary",interventions:"dictionary",vocabulary:"dictionary",source:"sources",registry:"sources",
      registries:"sources",questions:"functions",archive:"coverage",followup:"coverage",pilot:"coverage",inventory:"coverage",context:"coverage",
      case:"pathogen",clinical:"pathogen",events:"pathogen",settings:"pathogen",disorders:"pathogen"})[path]||path;
  document.querySelector("#nav").innerHTML = join(routes,([id,name])=>
    `<a href="#${id}" ${active===id?'aria-current="page"':""}>${esc(name)}</a>`);
  lookup.elements.q.value = path==="search"?params.get("q")||"":"";
  if (q) main.innerHTML = reader(q);
  else if (path==="functions") main.innerHTML=home();
  else if (path==="family" && F.has(key)) main.innerHTML=familyPage(F.get(key));
  else if (path==="synthesis" && (!key || Synthesis.has(key))) main.innerHTML=synthesisPage(Synthesis.get(key));
  else if (path==="tissues" && (!key || F.has(key))) main.innerHTML=tissuePage(key);
  else if (path==="disorders" && Disorders.has(key)) main.innerHTML=disorderPage(Disorders.get(key));
  else if (path==="events" && Topics.has(key)) main.innerHTML=eventPage(Topics.get(key));
  else if (path==="settings" && Profiles.has(key)) main.innerHTML=settingPage(Profiles.get(key));
  else if (path==="clinical") main.innerHTML=clinicalPage();
  else if (path==="case" && Cases.has(key)) main.innerHTML=casePage(Cases.get(key));
  else if (path==="coverage") main.innerHTML=coverage();
  else if (path==="term" && T.has(key)) main.innerHTML=termPage(T.get(key));
  else if (path==="vocabulary") main.innerHTML=vocabularyPage();
  else if (path==="followup" && (!key || Followup.has(key))) main.innerHTML=followupPage(Followup.get(key));
  else if (path==="pilot" && (!key || Pilot.has(key))) main.innerHTML=pilotPage(Pilot.get(key));
  else if (path==="archive" && H.has(key)) main.innerHTML=archivePage(H.get(key));
  else if (path==="compare" && key.split(",").length===2 && unique(key.split(",")).length===2 && key.split(",").every(k=>O.has(k))) {
    const ids=key.split(","), link=hostEvidence.linkedPair(params.get("link"),ids,params.get("step")||"");
    // Exploring a map link must not replace a pair already in the reader's tray.
    if(!link)selected.splice(0,selected.length,...ids);
    const side=link && document.activeElement?.dataset.side;
    const swapped=link && document.activeElement?.hasAttribute("data-swap");
    main.innerHTML=comparison(ids,link);
    if(side || swapped){
      syncSelection();
      document.title=link.title+" · IKHIS";
      main.querySelector(swapped?"[data-swap]":`[data-side="${side}"]`).focus({preventScroll:true});
      return;
    }
  } else if (obs) {
    main.innerHTML = `<div class="page narrow">
      <a class="return" href="#${obs.arm.toLowerCase()}">${icon("left")} ${armName[obs.arm]} index</a>
      ${sectionHead(obs.role+" · "+obs.id,obs.outcome)}${immuneMap.backlink("o/"+obs.id)}${observation(obs,true)}</div>`;
  } else if (path==="source" && S.has(key)) main.innerHTML=sourcePage(S.get(key));
  else if (path==="registry" && R.has(key)) main.innerHTML=regPage(R.get(key));
  else if (["interventions","disorders","events","settings","questions","host","pathogen","dictionary","sources","registries","context","inventory","search"].includes(path)) {
    renderListing(path,params);
  } else {
    main.innerHTML = '<div class="page"><h1>Record unavailable</h1><a href="#functions">Return to the atlas</a></div>';
  }
  syncSelection();
  document.title = (main.querySelector("h1")?.textContent || edition.title)+" · IKHIS";
  main.focus({preventScroll:true});
  window.scrollTo(0,0);
}

function csvValue(value) {
  // Prevent spreadsheet programs from treating a label or result as a formula.
  const text=String(value??"");
  const safe=/^\s*[=+@-]/.test(text) ? "'"+text : text;
  return '"'+safe.replaceAll('"','""')+'"';
}

function csvRows(rows) {
  const fields = ["id","arm","study","source","design","role","setting","population","compartment",
    ...Object.keys(data.context_fields),"contrast","outcome","denominator","window","estimate","uncertainty",
    "qualification","locator","corroboration","recheck","terms","questions","families","experiment_id","access","url","prior","title","author","year",
    "journal","doi","pmc","reading","notice","notice_url","pending_correction","checks","catalog_note","population_groups","population_basis",
    "study_setting","age_headings","registrations","includes","profile","profile_name","profile_group","clinical_topics","topic_roles","edition","date"];
  const body = rows.map(o=>{
    const s = S.get(o.source);
    const qs = relatedTo(o);
    const p = profileByObs.get(o.id);
    const row = {...s,...o,...o.context,recheck:data.verification.labels[data.verification.records[o.id]],
      profile:p?.id,profile_name:p?.name,profile_group:p?.group,
      clinical_topics:(topicReasons.get(o.id)||[]).map(r=>r.t.id).join(" "),
      topic_roles:(topicReasons.get(o.id)||[]).map(r=>r.t.id+"="+r.use).join("|"),
      terms:o.terms.join(" "),questions:qs.map(q=>q.id).join(" "),
      families:resultFamilies(o).join(" "),experiment_id:experimentByResult.get(o.id)?.id,population_groups:s.population_groups.join("|"),
      age_headings:s.age_headings.join("|"),registrations:s.registrations.join(" "),
      checks:applicableChecks(s,o.id).map(c=>checkLabel(c)+" · "+c.url).join("|"),
      includes:(o.includes||s.includes||[]).join("|"),edition:edition.version,date:edition.date};
    return fields.map(k=>csvValue(row[k])).join(",");
  });
  return "\uFEFF"+[fields.join(","),...body].join("\r\n");
}
function download(format,rows=observations,subset="") {
  const csv=format==="csv";
  const body=csv?csvRows(rows):JSON.stringify(data,null,2);
  const link=document.createElement("a");
  link.href=URL.createObjectURL(new Blob([body],{type:csv?"text/csv;charset=utf-8":"application/json"}));
  link.download="ikhis-"+edition.version+(subset?"-"+subset:"")+"."+format;
  link.click();
  setTimeout(()=>URL.revokeObjectURL(link.href),1000);
}

document.addEventListener("click",event=>{
  const button=event.target.closest("button");
  if (!button) return;
  if (button.dataset.jump) {
    const panel=document.getElementById(button.dataset.jump);
    panel.open=true;
    panel.querySelector("summary").focus({preventScroll:true});
    panel.scrollIntoView({block:"start"});
  } else if (button.dataset.scroll) {
    const node=document.getElementById(button.dataset.scroll);
    node.focus({preventScroll:true});
    node.scrollIntoView({block:"start"});
  } else if (button.hasAttribute("data-expand")) {
    const targets=[...main.querySelectorAll(".evidence details")];
    const open=targets.some(d=>!d.open);
    targets.forEach(d=>{d.open=open;});
    button.textContent=(open?"Collapse ":"Expand ")+(main.querySelector(".more")?"visible":"all");
  } else if (button.dataset.pick) {
    const k=button.dataset.pick;
    if (selected.includes(k)) selected.splice(selected.indexOf(k),1);
    else if (selected.length===2) selected[1]=k;
    else selected.push(k);
    syncSelection();
  } else if (button.hasAttribute("data-clear-pair")) {
    selected.splice(0);
    if (main.querySelector(".comparison")) location.hash="questions";
    syncSelection();
  } else if (button.dataset.download) download(button.dataset.download);
});
document.addEventListener("change",e=>{
  if (e.target.matches("[data-switch]")) location.hash="q/"+e.target.value;
  if (e.target.matches("[data-side]")) {
    const form=e.target.closest(".ex-pickers");
    const ids=Array.from(form.querySelectorAll("select"),field=>field.value);
    const current=new URLSearchParams(location.hash.split("?")[1]);
    const link=hostEvidence.linkedPair(form.dataset.link,ids,current.get("step")||"");
    if(link)location.hash=link.url(ids);
  }
});
lookup.onsubmit = ev=>{
  ev.preventDefault();
  const target = "#search?q="+encodeURIComponent(lookup.elements.q.value.trim());
  if (location.hash===target) route(); else location.hash=target;
};
document.querySelector(".skip").onclick = e=>{e.preventDefault();main.focus();};
document.querySelector("#foot").innerHTML = `<b>IKHIS &nbsp; · &nbsp; v${esc(edition.version)}</b>
  <span>Selected human evidence. Independent clinical review pending.</span>
  <a href="#coverage">Sources, limits &amp; downloads ${icon("arrow")}</a>`;
document.addEventListener("keydown",e=>{
  if (e.key==="/" && !e.metaKey && !e.ctrlKey && !e.altKey && !e.target.matches("input,textarea,select")) {
    e.preventDefault();
    if (document.body.classList.contains("map-open")) return;
    lookup.elements.q.focus();
    lookup.elements.q.select();
  }
});
window.addEventListener("hashchange",()=>route());
route();
