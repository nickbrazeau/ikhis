// Plain, local search. Include both the author's wording and the dictionary labels.
const fold = value => String(value).normalize("NFKD").toLowerCase()
  .replace(/\p{M}/gu,"").replace(/β/g," beta ").replace(/α/g," alpha ").replace(/γ/g," gamma ")
  .replace(/λ/g," lambda ").replace(/ε/g," epsilon ").replace(/ω/g," omega ").replace(/κ/g," kappa ")
  .replace(/[^\p{Letter}\p{Number}]+/gu," ").trim()
  .replace(/\b(il|cd|tnf|ifn|igg|hiv|cov|hla|pd|ctla|brca)\s+([0-9]+|alpha|gamma|beta)\b/g,"$1$2")
  .replace(/\b(il\d+)\s+(alpha|beta|gamma)\b/g,"$1$2");
const address = r => [r.url,r.id,r.author,r.journal,r.year,r.doi,r.pmc,r.title,
  ...r.registrations,r.study_setting,...r.population_groups].join(" ");
const termWords = t => [t.label,...t.aliases,...(t.id==="fn.limit-damage"?["fn.limit-injury"]:[]),
  ...t.mappings.filter(m=>["Concept","Encoding gene","Human protein","Ingredient","Subunit gene","Protein subunit"].includes(m.relation))
  .flatMap(m=>[m.label,m.identifier])];
const termIndex = keys => keys.flatMap(k=>termWords(T.get(k))).join(" ");
const includesWord = (text,word) => (word.length<4 || /^(il|cd|igg)\d/.test(word)) && /^[a-z0-9]+$/.test(word)
  ? (" "+text+" ").includes(" "+word+" ") : text.includes(word);
const searchText = new Map();
const addSearch = (record,fields) => searchText.set(record,fold(fields.join(" ")));
for (const o of observations) {
  const pilotLink=pilotByObs.get(o.id);
  addSearch(o,[o.id,profileByObs.get(o.id)?.name,pilotLink?.id,pilotLink?.pmid,o.study,o.setting,o.design,o.role,o.outcome,o.population,o.compartment,
    o.contrast,o.estimate,o.window,o.qualification,o.denominator,o.uncertainty,o.locator,o.corroboration,termIndex(o.terms),...Object.values(o.context),address(S.get(o.source)),
    ...relatedTo(o).map(q=>q.name)]);
}
for (const q of entries) addSearch(q,[q.name,q.question,q.id,q.family,F.get(q.family).name,
  termIndex(q.terms),q.host,q.clinical,q.reading,q.boundary,q.source_limit,q.focus.reading,q.focus.change,q.focus.relation,...Object.values(workedQuestion.get(q.id)||{})]);
for (const t of terms) addSearch(t,[...termWords(t),t.id,t.type,t.definition,t.wording,t.apart,
  ...t.mappings.flatMap(m=>[m.identifier,m.label])]);
for (const s of studies) addSearch(s,[address(s),s.notice,s.catalog_note,...(s.checks||[]).map(c=>c.label),...observationsBySource.get(s.id).map(o=>o.study)]);
for (const h of inventory) addSearch(h,[h.id,h.measure,h.scope,h.study,h.reference?.reason,h.reference?.role,h.identifiers.join(" "),...h.current,termIndex(h.terms)]);
for (const r of registrations) addSearch(r,[r.id,r.name,r.register,r.sites,r.eligibility]);
for (const t of eventTopics) addSearch(t,[t.id,t.name,t.group,t.reading,termIndex(t.terms),...Object.keys(t.uses)]);
for (const p of profiles) addSearch(p,[p.name,p.group,p.who,p.comparison,p.limit,termIndex(p.terms)]);
for (const g of disorders) addSearch(g,[g.id,"IUIS 2026 IEI inborn errors phenocopies",g.table,g.name,g.reading,
  termIndex(g.topics.map(t=>t.term)),...g.topics.flatMap(t=>[t.relation,t.note])]);
for (const r of interventions) {
  const fields = [r.id,r.group,r.note,r.host_role,r.clinical_role,termIndex([r.id]),
    r.reference_row?"IDSA "+r.reference_row:"",
    ...[r.host,r.clinical].filter(Boolean).flatMap(k=>[O.get(k).study,O.get(k).contrast,O.get(k).population])];
  addSearch(r,fields);
  const t=T.get(r.id);
  addSearch(t,[searchText.get(t),r.group,r.note]);
}
for (const c of clinical) addSearch(c,[c.name,c.start,c.reading]);
for (const f of families) {
  const ch=C.get(f.id);
  addSearch(f,[f.id,f.name,f.capability,ch.title,ch.lead,ch.open,...ch.sections.flatMap(s=>[s.heading,s.text,s.anatomy?.place,s.anatomy?.limit])]);
}
const hasPrior = new Set(observations.map(o=>o.prior).filter(Boolean));
const hasEvidence = new Set(observations.flatMap(o=>o.terms));
const familyOptions = families.map(f=>[f.id,f.name]);
const options = items => items.map(s=>[s,s]);
const forArm = path => ["host","pathogen","context"].includes(path);
const missing = ["none","Unspecified in this extraction"];
const populationGroups = ["Prenatal tissue","Pregnancy or postpartum","Infants and toddlers",
  "Children and adolescents","Adults","Older adults"];
const groupFilter = ["age","Participant groups",[...options(populationGroups),missing]];
const reportFamilies = new Map(studies.map(s=>[s.id,new Set(
  observationsBySource.get(s.id).flatMap(resultFamilies))]));
const areaFilter = ["location","Reported study location",[...options(setFor(studies,"study_setting").filter(Boolean)),missing]];
const sourceFilters = [groupFilter,areaFilter,
  ["registered","Registration link",[["yes","With a trial link"],["no","Without a trial link"]]]];
const allRecords = [...families,...entries,...clinical,...eventTopics,...profiles,...disorders,...observations,...terms,...studies,...registrations];

function browse(path) {
  const arm = path.toUpperCase();
  const shared = {
    interventions:["Study comparisons","Treatments and probes",
      "Find a drug, procedure or vaccine. "+interventions.filter(r=>r.host && r.clinical).length+" of "+interventions.length+
      " entries have observations in both arms. Open a term to see which exposure changed in each example.",
      interventions,[["group","All intervention groups",options(unique(interventions.map(r=>r.group)))],
        ["clinicalRole","Role in clinical study",[...options(setFor(interventions,"clinical_role").filter(Boolean)),["none","No clinical result"]]],
        ["scope","All entries",[["both","Both arms"],["host","HOST only"],["clinical","PATHOGEN only"],["idsa","IDSA name match"]]],
        ["hostRole","Role in HOST study",[...options(setFor(interventions,"host_role").filter(Boolean)),["none","No HOST result"]]]]],
    disorders:["IUIS · 2026","Immune disorders",
      "Start with a diagnosis. These "+disorderByTerm.size+" topics span 11 tables, including acquired phenocopies. Each topic links to one host measurement and one clinical observation. The studies cover selected conditions and cannot establish a diagnosis.",
      disorders,[]],
    events: ["Arm 02 · PATHOGEN","Infections and outcomes",
      "Choose a clinical topic to see its role in each study. Open an observation for its denominator, source and links to the host measurements.",
      eventTopics,[["group","All clinical topics",options(unique(eventTopics.map(t=>t.group)))],
        ["family","All families",familyOptions]]],
    settings: ["Arm 02 · PATHOGEN","Clinical settings",
      "Start with a condition, treatment or stage of illness. Check who entered the studies and which comparisons the participants support. Each clinical observation appears once here. People and study populations can overlap.",
      profiles,[["group","All clinical groups",options(unique(profiles.map(p=>p.group)))],
        ["family","All families",familyOptions]]],
    questions: ["Function index","All questions","Choose a family or filter by the full question and its two highlighted results separately.",
      entries,[["family","All families",familyOptions],["link","Full question",options(setFor(entries,"link"))],
        ["pairRelation","Selected pair",options(unique(entries.map(q=>q.focus.relation)).sort())],
        ["pairAccess","Sources of the pair",[["abstract","At least one abstract only"],
          ["both","Both abstracts only"],["beyond","Both checked beyond abstracts"],["pending","Unresolved correction"]]],
        ["support","Whole question",[
          ["includes","Includes an abstract-only result"],["none","Every result checked beyond abstracts"],
          ["any","Any arm based on abstracts alone"],["both","Both arms based on abstracts alone"],
          ["HOST","HOST based on abstracts alone"],["PATHOGEN","Clinical arm based on abstracts alone"]]],
        ["clinicalScope","Clinical evidence",[["trial","Trial adverse events only"],
          ["safety","Any safety reports only"],["course","Follow-up of diagnosed cases only"]]]]],
    dictionary: ["Definitions and distinctions","Dictionary","Find an atlas definition, related observations and selected source wording. A definition can precede a study.",
      terms,[["type","All term types",options(setFor(terms,"type"))],
        ["current","Evidence links",[["yes","With an observation"],["no","Without a direct observation"]]],
        ["vocabulary","External references",data.vocabularies.map(v=>[v.id,v.name])]]],
    sources: ["Publications and registry results","Sources","Find a primary report or follow its observations back into the atlas. One study can have several reports.",
      [...studies].sort((a,b)=>sourceLabel(a).localeCompare(sourceLabel(b),"en")),
      [["family","All families",familyOptions],["access","All reading levels",options(setFor(studies,"access"))],
       ["notice","Source notes",[["yes","With a note"],["pending","Correction scope unresolved"],["no","Without a note"]]],...sourceFilters,
       ["mesh","PubMed age headings",options(unique(studies.flatMap(s=>s.age_headings)).sort())]]],
    registries: ["Study metadata","Trial registrations","Search by register, study number, title or listed sites. A registration contributes evidence only if a specific observation cites a registry result.",
      registrations,[["register","All registers",options(setFor(registrations,"register"))],
        ["sites","All site summaries",options(setFor(registrations,"sites").filter(Boolean))]]],
    inventory: ["Earlier work","Prior inventory","Follow earlier records to current observations or see why a definition, guideline or product label remains a reference. These records do not add to evidence totals.",
      inventory,[["use","All prior uses",options(setFor(inventory,"use"))],
        ["mapped","All records",[["yes","Linked to current observations"],["no","Reference material only"]]]]],
    search: ["Whole atlas","Search","Search chapters, questions, clinical topics, disorders, clinical settings and examples, observations, terms, sources and trial registrations.",
      allRecords,[]]
  };
  if (shared[path]) return shared[path];
  const rows = observations.filter(o=>o.arm===arm);
  const titles = {
    HOST:["Arm 01 · HOST","Host measurements","Look up an intervention, challenge, cell type or readout. Each record identifies what changed, where it was measured and when."],
    PATHOGEN:["Arm 02 · PATHOGEN","Clinical observations","Start with an infection, symptom, immune disorder or treatment. Distinguish detection from illness, complications and recovery."],
    CONTEXT:["Supporting evidence","Context","These records describe additional tissue measurements, symptoms, timing or study design outside the two principal arms."]
  };
  const indexed = new Set(rows.flatMap(o=>o.terms));
  const topicOptions = types => terms.filter(t=>types.includes(t.type) && indexed.has(t.id)).map(t=>[t.id,t.label]);
  const topic = arm==="PATHOGEN"
      ? ["event","Events and organisms",topicOptions(["clinical event","organism or syndrome"])]
      : ["site","Cells and tissues",topicOptions(["cell or cell state","tissue or compartment"])];
  const axes = arm==="PATHOGEN" ? ["endpoint","ascertainment","frame","comparison","etiology","site"] :
    arm==="HOST" ? ["experiment","readout","site"] : ["readout","site"];
  const context = axes.map(k=>[k+"Filter",data.context_fields[k].name,options(unique(rows.map(o=>o.context[k])).sort())]);
  return [...titles[arm],rows,[["family","All families",familyOptions],topic,
    ["state","Conditions and interventions",topicOptions(["immune state","perturbation"])],
    ...(arm==="PATHOGEN"?[
      ["topic","Infections and outcomes",[...eventTopics].sort((a,b)=>a.name.localeCompare(b.name,"en")).map(t=>[t.id,t.name])],
      ["topicRole","Role of the topic",options(unique(eventTopics.flatMap(t=>Object.keys(t.uses))))],
      ["profile","Clinical settings",[...profiles].sort((a,b)=>a.name.localeCompare(b.name,"en")).map(p=>[p.id,p.name])]]:[]),
    ["setting","All populations",options(setFor(rows,"setting"))],...context,...sourceFilters,
    ["role","All outcomes",options(setFor(rows,"role"))],["access","Reading level",options(setFor(rows,"access"))],
    ["recheck","Review of v"+data.verification.edition,Object.entries(data.verification.labels)]]];
}

function matches(row,field,val,params) {
  if (["site","event","state"].includes(field)) return row.terms.includes(val);
  if (field.endsWith("Filter")) return row.context[field.slice(0,-6)]===val;
  if (field==="recheck") return data.verification.records[row.id]===val;
  if (field==="pairRelation") return row.focus.relation===val;
  if (field==="pairAccess") return ({abstract:row.focus.abstract_arms.length>0,both:row.focus.abstract_arms.length===2,
    beyond:!row.focus.abstract_arms.length,pending:row.focus.corrections.length>0})[val];
  if (field==="clinicalScope") return val==="safety"?["trial","safety"].includes(row.clinical_limit):row.clinical_limit===val;
  if (field==="support") {
    if (val==="includes" || val==="none")
      return members(row).some(o=>o.access==="Abstract")===(val==="includes");
    return val==="any"?row.abstract_arms.length>0:
      val==="both"?row.abstract_arms.length===2:row.abstract_arms.includes(val);
  }
  if (field==="scope") return ({both:!!(row.host && row.clinical),host:!row.clinical,clinical:!row.host,idsa:!!row.reference_row})[val];
  if (field==="clinicalRole") return (row.clinical_role || "none")===val;
  if (field==="hostRole") return (row.host_role || "none")===val;
  if (field==="topic") return topicReasons.get(row.id).some(r=>r.t.id===val);
  if (field==="topicRole") return topicReasons.get(row.id).some(r=>r.use===val &&
    (!params.has("topic") || r.t.id===params.get("topic")));
  if (field==="family" && Topics.get(row.id)===row) return topicRows(row).some(k=>relatedTo(O.get(k)).some(q=>q.family===val));
  if (field==="profile") return profileByObs.get(row.id)?.id===val;
  if (field==="family" && Profiles.get(row.id)===row) return row.observations.some(k=>relatedTo(O.get(k)).some(q=>q.family===val));
  if (field==="family" && row.arm) return resultFamilies(row).includes(val);
  if (field==="family" && S.get(row.id)===row) return reportFamilies.get(row.id).has(val);
  if (field==="mapped") return hasPrior.has(row.id)===(val==="yes");
  if (field==="current") return hasEvidence.has(row.id)===(val==="yes");
  if (field==="notice") return val==="pending" ? !!row.pending_correction : hasNotice(row)===(val==="yes");
  if (field==="vocabulary") return row.mappings.some(m=>m.identifier.startsWith(val+":"));
  const s=row.source ? S.get(row.source) : row;
  if (field==="age") return val==="none" ? !s.population_groups.length : s.population_groups.includes(val);
  if (field==="location") return (s.study_setting||"none")===val;
  if (field==="registered") return Boolean(s.registrations.length)===(val==="yes");
  if (field==="mesh") return s.age_headings.includes(val);
  return row[field]===val;
}

function listingLinks(path) {
  const links = {
    questions:["functions","Browse by family"],pathogen:["settings","Browse clinical settings"],
    events:["pathogen","All clinical observations"],interventions:["dictionary","All dictionary terms"],settings:["clinical","Clinical examples"],disorders:["settings","Clinical settings"],
    host:["questions","Read the questions"],dictionary:["vocabulary","About terminology links"],
    sources:["registries","Trial registrations"],registries:["sources","All cited reports"],
    context:["coverage","Coverage and limits"],inventory:["coverage","Coverage and limits"]
  };
  return links[path]?`<a class="return" href="#${links[path][0]}">${icon("left")} ${links[path][1]}</a>`:"";
}

function renderListing(path,params) {
  const [kicker,title,description,rows,filters] = browse(path);
  const text = params.get("q") || "";
  const label = path==="search" ? "Search all records" : "Filter this list";
  const primary = filters.slice(0,3), extra=filters.slice(3);
  function field([key,name,items]) {
    const active=params.get(key);
    const info=key.endsWith("Filter")?data.context_fields[key.slice(0,-6)].meaning:"";
    return `<label><span>${esc(name)}</span><select name="${key}" aria-label="${esc(name)}" title="${esc(info||name)}">
      ${choice("",name,"")}${join(items,([id,value])=>choice(id,value,active))}</select></label>`;
  }
  const caption = path==="interventions"?"HOST study role":path==="sources" ? "Participants, locations, registrations and indexing" : "More filters";
  const toolbar = `<div class="tools">
    <div class="searchbar"><input id="filter" type="search" name="q" autocomplete="off" maxlength="150" value="${esc(text)}" aria-label="${label}" placeholder="${label}…">
      <button class="clear" data-reset>Clear</button></div>
    ${primary.length?`<div class="select-grid">${join(primary,field)}</div>`:""}
    ${extra.length?`<details class="advanced" ${extra.some(([k])=>params.get(k))?"open":""}>
      <summary>${icon("plus")} ${caption} <span class="fine" data-active></span></summary>
      <div class="select-grid">${join(extra,field)}</div>
      <p class="fine">${path==="interventions"?"Each role describes one highlighted result. Other studies of the same exposure can differ.":"Participant groups refer to the report or registry baseline. Eligibility and PubMed headings are separate. Blank metadata means the detail was unavailable or was not extracted."}</p></details>`:""}
    </div>`;
  main.innerHTML = `<div class="page listing">
    ${listingLinks(path)}${sectionHead(kicker,title,description)}${toolbar}
    ${["pathogen","settings"].includes(path)?topicOverview():""}
    ${path==="pathogen"?guidance():""}
    ${path==="interventions"?interventionScope():""}
    ${["pathogen","host","settings","dictionary"].includes(path)?rowLink("interventions","Treatments and probes","Compare interventions, background exposures and vaccine tests."):""}
    ${path==="settings"?rowLink("disorders","Immune disorders · IUIS 2026","Read selected evidence for inborn conditions and acquired phenocopies."):""}
    ${path==="disorders"?`<p class="notice">A named condition can have different study definitions. A clinical group can include several diagnoses. An overlapping population fits the classification only in part. In the ${disorderReference()}, chromosomal anomalies occupy table 10 and phenocopies table 11.</p>`:""}
    <div id="result-list"></div></div>`;
  const tools = main.querySelector(".tools");
  const results = main.querySelector("#result-list");
  const controls = [...tools.querySelectorAll("input,select")];
  const drawn = {
    interventions: items=>join(items,interventionLink),
    events: items=>join(items,topicLink),settings: items=>join(items,profileLink),disorders: items=>join(items,disorderLink),
    dictionary: items=>join(items,termRow), questions: items=>join(items,questionLink),
    sources: items=>join(items,studyRow), inventory: items=>join(items,historyRow), registries:items=>join(items,regRow)
  };
  const showGroup = (matches,draw,limit,group) => {
    const visible=matches.slice(0,limit);
    return draw(visible)+(visible.length<matches.length?
      `<button class="more" data-more="${group}">Show ${Math.min(40,matches.length-visible.length)} more · ${matches.length-visible.length} remaining ${icon("down")}</button>`:"");
  };
  const limits = new Map();
  let activeRows=[];
  function paint(update=true) {
    const settings = new URLSearchParams(controls.filter(c=>c.value).map(c=>[c.name,c.value]));
    const query = fold(settings.get("q") || "").split(" ").filter(Boolean);
    const found = rows.filter(row => query.every(word=>includesWord(searchText.get(row),word)) &&
      filters.every(([field])=>!settings.get(field)||matches(row,field,settings.get(field),settings)));
    activeRows=found;
    const nExtra=extra.filter(([k])=>settings.has(k)).length;
    const counter=tools.querySelector("[data-active]");
    if (counter) counter.textContent=nExtra?`${nExtra} active`:"";
    for (const control of controls) control.classList.toggle("set",Boolean(control.value));
    if (update) {
      if (path==="search") lookup.elements.q.value=controls[0].value;
      const url = "#"+path+(settings.toString() ? "?"+settings : "");
      try {window.history.replaceState(null,"",url);} catch { /* Some local viewers restrict history. */ }
    }
    let body = "";
    const idle = path==="search" && !query.length;
    if (idle) {
      body = `<h2>Try a search</h2><div class="tokens">${join(["CVID","shingles","neutrophil","kidney transplant","plasmablast","IL-1β","malaria","GO:0006909"],name=>
        `<a class="chip" href="#search?q=${encodeURIComponent(name)}">${esc(name)}</a>`)}</div>`;
    } else if (!found.length) {
      body = empty("No matches in this collection.","#"+path);
    } else if (path==="search") {
      const groups = [["Chapters",F,items=>join(items,familyLink)],["Questions",Q,drawn.questions],
        ["Clinical examples",Cases,items=>join(items,caseLink)],["Clinical topics",Topics,drawn.events],["Clinical settings",Profiles,drawn.settings],["Immune disorders",Disorders,drawn.disorders],["Terms",T,drawn.dictionary],
        ["Observations",O,evidence],["Sources",S,drawn.sources],["Registrations",R,drawn.registries]];
      body = join(groups,([name,idx,fn])=>{
        const matched = found.filter(o=>idx.get(o.id)===o);
        return matched.length ? `<section data-group="${name}"><h2>${name} · ${matched.length}</h2>${showGroup(matched,fn,limits.get(name)||6,name)}</section>`:"";
      });
    } else {
      const t=Topics.get(settings.get("topic"));
      if (t) body=topicLink(t);
      body += showGroup(found,drawn[path]||(items=>evidence(items,t)),limits.get(path)||40,path);
    }
    const resultLabel = idle ? "Enter a term to search" : found.length+" of "+rows.length+" records";
    const actions=found.length && forArm(path)?`<div class="result-actions">
      <button data-export-list>${icon("download")} CSV · ${found.length}</button><button data-expand>Expand visible</button></div>`:"";
    const open = update ? [] : [...results.querySelectorAll(".evidence details[open]")].map(d=>d.id);
    results.innerHTML = `<div class="section-bar"><span role="status" class="fine">${resultLabel}</span>${actions}</div>${body}`;
    for (const id of open) {
      const panel=document.getElementById(id);
      if (panel) panel.open=true;
    }
    syncSelection();
  }
  tools.addEventListener("input",()=>{limits.clear();paint();});
  tools.querySelector("[data-reset]").onclick=()=>{
    controls.forEach(c=>{c.value="";});limits.clear();paint();controls[0].focus();
  };
  results.addEventListener("click",e=>{
    if (e.target.closest("[data-export-list]")) download("csv",activeRows,path);
    const btn=e.target.closest("[data-more]");
    if (!btn) return;
    const group=btn.dataset.more;
    const old=limits.get(group)||(path==="search"?6:40);
    limits.set(group,old+40);
    paint(false);
    const container=results.querySelector(`[data-group="${group}"]`)||results;
    const first=container.querySelectorAll(".row-link,.term-row,.study-row,.evidence summary")[old];
    first?.focus({preventScroll:true});
  });
  paint(false);
}
