"use strict";

const data = JSON.parse(document.getElementById("data").textContent);
const {edition, families, entries, terms, observations, studies, history: inventory, plots} = data;
const byId = rows => new Map(rows.map(row => [row.id, row]));
const F = byId(families), Q = byId(entries), T = byId(terms), O = byId(observations);
const S = byId(studies), H = byId(inventory);
const {chapters,clinical,registrations,pilot,followup}=data;
const eventTopics=data.topics, Topics=byId(eventTopics);
const topicRows=t=>Object.values(t.uses).flat();
const topicTerm=new Map(eventTopics.flatMap(t=>t.terms.map(k=>[k,t])));
const topicReasons=grouped(eventTopics.flatMap(t=>Object.entries(t.uses).flatMap(
  ([use,ids])=>ids.map(id=>({id,t,use})))),r=>[r.id]);
const profiles=data.settings, Profiles=byId(profiles);
const disorders=data.disorders, Disorders=byId(disorders);
const interventions=data.interventions, Interventions=byId(interventions);
const disorderByTerm=new Map(disorders.flatMap(g=>g.topics.map(r=>[r.term,g])));
const profilesByTerm=grouped(profiles,p=>p.terms);
const profileByObs=new Map(profiles.flatMap(p=>p.observations.map(id=>[id,p])));
const Followup=byId(followup);
const synthesis=data.synthesis, Synthesis=byId(synthesis);
const workedQuestion=new Map(synthesis.map(r=>[r.entry,r]));
const sourceLimit=r=>r.source_limit?`<aside class="notice source-limit">${esc(r.source_limit)}</aside>`:"";
const followupByQuestion=grouped(followup,r=>r.questions);
const followupByObs=grouped(followup,r=>[r.measurement,r.clinical]);
const Pilot=byId(pilot), pilotByObs=new Map(pilot.map(r=>[r.observation,r]));
const C=byId(chapters), Cases=byId(clinical), R=byId(registrations);
function grouped(list, keys) {
  const out=new Map();
  for (const item of list) {
    for (const key of keys(item)) {
      if (!out.has(key)) out.set(key,[]);
      out.get(key).push(item);
    }
  }
  return out;
}
const entriesByObs = grouped(entries,q=>q.observations);
const observationsBySource = grouped(observations,o=>[o.source]);
const sourcesByReg = grouped(studies,s=>s.registrations);
const caseByQuestion = grouped(clinical,c=>[c.entry]);
const main = document.querySelector("main");
const lookup = document.querySelector("#lookup");
const unique = a => [...new Set(a)];
const setFor = (rows, field) => unique(rows.map(r => r[field])).sort();
const relatedTo = o => entriesByObs.get(o.id)||[];
const experimentByResult=new Map(data.network.experiments.flatMap(x=>x.results.map(r=>[r.observation,x])));
const resultFamilies=o=>unique([...relatedTo(o).map(q=>q.family),experimentByResult.get(o.id)?.family].filter(Boolean));
const inFamily=f=>observations.filter(o=>resultFamilies(o).includes(f));
const members = q => q.observations.map(id => O.get(id));
const total = (n, name) => `${n} ${name}${n === 1 ? "" : "s"}`;
const esc = s => String(s ?? "").replace(/[&<>"']/g, c =>
  ({"&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;"})[c]);
const join = (rows, fn) => rows.map(fn).join("");
const routes = [["network","Network"],["network/experiments","Experiments"],["functions","Questions"],["host","HOST measurements"],["pathogen","PATHOGEN events"],
  ["dictionary","Dictionary"],["sources","Sources"],["coverage","Coverage"]];
const armName = {HOST:"HOST", PATHOGEN:"PATHOGEN", CONTEXT:"Context"};
const paths = {
  arrow:"M4 12h16m-6-6 6 6-6 6", left:"m15 6-6 6 6 6", right:"m9 6 6 6-6 6",
  external:"M11 5H5v14h14v-6M13 3h8v8m0-8L10 14",
  down:"M12 4v15m-6-6 6 6 6-6", download:"M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5",
  plus:"M12 5v14M5 12h14", join:"M9 9a6 6 0 1 0 0 6m6-6a6 6 0 1 1 0 6M7 12h10",
  HOST:"M9 3h6M10 3v6L4 19q-1 2 2 2h12q3 0 2-2L14 9V3M8 14h8",
  PATHOGEN:"M2 12h5l3-8 4 16 3-8h5", CONTEXT:"M5 5h14v14H5zM9 9h6M9 13h4",
  book:"M12 6C8 4 5 4 2 5v14q5-2 10 1 5-3 10-1V5q-5-1-10 1v14"
};
const icon = name => `<svg aria-hidden="true" viewBox="0 0 24 24"><path d="${paths[name]}"/></svg>`;
const ext = (url, name) => `<a class="external" target="_blank" rel="noopener noreferrer" href="${esc(url)}">${esc(name)} ${icon("external")}</a>`;
const role = arm => `<span class="role ${arm}">${icon(arm)}${armName[arm]}</span>`;
const sourceLabel = s => s.access==="Registry results" ? s.author : `${s.author} · ${s.year}`;
const termChip = key => `<a class="chip" href="#term/${key}">${esc(T.get(key).label)}</a>`;
const chips = keys => `<div class="tokens">${join(keys, termChip)}</div>`;
const sectionHead = (kicker, title, description="") => `<div class="heading">
  <div class="eyebrow">${esc(kicker)}</div><h1>${esc(title)}</h1>${description && `<p>${esc(description)}</p>`}</div>`;
const rowLink = (path, name, meta="") => `<a class="row-link" href="#${path}">
  <span>${esc(name)}${meta && `<small>${esc(meta)}</small>`}</span>${icon("arrow")}</a>`;
const questionLink = q => rowLink("q/"+q.id, q.name, F.get(q.family).name+" · "+q.link);
const choice = (key, name, chosen) => `<option value="${esc(key)}"${chosen === key ? " selected" : ""}>${esc(name)}</option>`;
const guidance = () => `<aside class="guide"><b>Clinical guidance</b> For an agent covered by IDSA, consult the
  ${ext(edition.guidance,"IDSA infection risk dashboard")}. This collection summarizes studies and does not give treatment advice.</aside>`;
const empty = (message,href) => `<div class="empty">${esc(message)} <a href="${href}">Clear filters</a></div>`;

function plot(o) {
  const p = plots[o.id];
  if (!p) return "";
  const vals = p.values.map(x => Number(x.replaceAll(",", "")));
  const max = p.label.includes("%") ? 100 : Math.max(...vals);
  return `<figure class="mini"><figcaption>${esc(p.label)}</figcaption>
    ${join(p.groups, (g,i) => `<div class="bar">
      <span>${esc(g)}</span><i aria-hidden="true"><i style="width:${100*vals[i]/max}%"></i></i><b>${esc(p.values[i])}</b>
    </div>`)}
    <small>${esc(o.uncertainty)}</small>
    <a href="#o/${o.id}" aria-label="See source for ${esc(p.label)}">${esc(sourceLabel(S.get(o.source)))} ${icon("right")}</a></figure>`;
}

function side(q, arm) {
  const host = arm === "HOST";
  const rows = members(q).filter(o => o.arm === arm);
  const first = rows[0], chart = rows.find(o=>plots[o.id]);
  return `<section class="arm ${arm}${!first ? " absent" : ""}">
    <div class="between">${role(arm)}<span class="fine">${host ? "Measurement" : "Clinical"}</span></div>
    <p>${esc(host ? q.host : q.clinical)}</p>
    ${chart ? plot(chart) : ""}
    ${first ? `<button class="anchor" data-jump="ev-${first.id}">${total(rows.length,"observation")} ${icon("down")}</button>`
              : '<span class="fine">Open question in this edition</span>'}
  </section>`;
}

function questionContext(q,map=false) {
  const prefix=map?"network/q/":"q/";
  const shared=q.paired_with ? `The same two featured results also appear in
    <a href="#${prefix}${q.paired_with}">${esc(Q.get(q.paired_with).name)}</a>.
    The surrounding studies and interpretation differ.` : "";
  return shared||q.scope_note ? `<aside class="notice">${esc(q.scope_note||"")}${shared}</aside>` : "";
}
function retirementNote(t) {
  return t.id==="fn.limit-damage" ? `<aside class="notice">The earlier “Injury limitation” entry combined two questions.
    Compare <a href="#network/fn.limit-activation">restraint of activation</a> with
    <a href="#network/fn.limit-activation~fn.limit-damage">preservation of tissue function</a>.</aside>` : "";
}
function functionReading(t,onMap=false) {
  const note=t.measurement||t.gap;
  if(!note)return "";
  const question=Q.get(note.question), x=hostEvidence.X.get(note.experiment);
  return `<aside class="notice function-gap"><b>${x?"What the study measured":"Open measurement"}</b>
    ${x?`<a href="#network/experiment/${x.id}">${esc(x.title)}</a>`:""}
    ${esc(note.reason)} <a href="#${onMap?"network/q":"q"}/${question.id}">${esc(question.name)}</a></aside>`;
}
function reader(q) {
  const family = F.get(q.family);
  const within = entries.filter(r => r.family === q.family);
  const pos = entries.indexOf(q);
  const prev = entries.at(pos-1), next = entries[(pos+1)%entries.length];
  const counts = chapterRows;
  return `<div class="reader">
    ${familyNavigation(family,q)}
    <article>
      <select aria-label="Choose question" class="mobile-families" data-switch>
        ${join(families, f => `<optgroup label="${f.id} · ${esc(f.name)}">${join(counts(f), r =>
          choice(r.id, f.id.slice(1)+" · "+r.name, q.id))}</optgroup>`)}
      </select>
      <div class="between lead"><a class="eyebrow" href="#family/${family.id}">${family.id} &nbsp; / &nbsp; ${esc(family.name)} ${icon("right")}</a>
        <div class="stepper">
          <a aria-label="Previous question" title="${esc(prev.name)}" href="#q/${prev.id}">${icon("left")}</a>
          <span>${pos+1} / ${entries.length}</span>
          <a aria-label="Next question" title="${esc(next.name)}" href="#q/${next.id}">${icon("right")}</a>
        </div>
      </div>
      <h1>${esc(q.name)}</h1><p class="question">${esc(q.question)}</p>
      ${questionContext(q)}
      ${immuneMap.backlink("q/"+q.id)}
      ${hostEvidence.links(hostEvidence.forQuestion(q),"Related HOST comparisons")}
      <div class="pair">${side(q,"HOST")}${side(q,"PATHOGEN")}</div>
      <section class="reading">
        <div class="read-head">${icon("join")}<h2>Reading the two arms</h2><span class="tag">${esc(q.link)}</span></div>
        <p>${esc(q.reading)}</p><p class="limit"><b>Limits</b> ${esc(q.boundary)}</p>
        ${sourceLimit(q)}${linkage(q)}
      </section>
      ${selectedReading(q)}
      ${workedQuestion.has(q.id)?workedLink(workedQuestion.get(q.id)):""}
      ${followupByQuestion.has(q.id)?`<div class="section-bar"><h2>Who was followed?</h2><a href="#followup">All comparisons ${icon("arrow")}</a></div>
        ${join(followupByQuestion.get(q.id),r=>rowLink("followup/"+r.id,r.name,r.timing))}`:""}
      <div class="section-bar"><h2>Evidence</h2><button data-expand>Expand all</button></div>
      ${evidence(members(q))}
      ${join(data.review.filter(r=>r.entry===q.id),withheld)}
      <section class="after"><h2>Dictionary</h2>${chips(q.terms)}</section>
      <div class="pair after others">
        <section><h2>${esc(family.name)}</h2><p>${esc(family.capability)}.</p>
        <p>Keep distinct — ${esc(family.distinction)}.</p>
        ${join(within.filter(r => r!==q && !q.related.includes(r.id)),questionLink)}
        <a class="anchor" href="#questions">Browse all questions ${icon("arrow")}</a></section>
        <section><h2>Related questions</h2>${join(q.related.map(k=>Q.get(k)),questionLink)}</section>
      </div>
      ${members(q).some(o => o.setting==="Immunomodulatory therapy") ? guidance() : ""}
    </article>
  </div>`;
}

function applicableChecks(s, observation) {
  return (s.checks||[]).filter(c=>!observation || !c.results?.length || c.results.includes(observation));
}

function checkLabel(c) {
  if(!c.results) return c.label;
  return c.label+" · "+(c.results.join(", ")||"Study context only");
}

function sourceNote(s, access=s.access, observation) {
  const ref = /^\d+$/.test(s.id) ? "PMID "+s.id : s.id;
  const links = [ext(s.url,ref)];
  if (s.doi) links.push(ext("https://doi.org/"+s.doi,"DOI"));
  if (s.pmc) links.push(ext("https://pmc.ncbi.nlm.nih.gov/articles/"+s.pmc+"/","PMC"));
  if (s.reading && !s.reading.includes("pmc.ncbi.nlm.nih.gov")) links.push(ext(s.reading,"Reviewed copy"));
  for (const check of applicableChecks(s,observation)) links.push(ext(check.url,checkLabel(check)));
  return `<div class="reference"><span class="fine">${esc(s.journal)} · ${esc(access)}</span>
    <h3><a href="#source/${s.id}">${esc(s.title)}</a></h3>
    <div class="refs">${links.join("")}</div>
    ${s.notice ? `<p class="notice">${s.pending_correction ? "<strong>Correction scope unresolved</strong> · " : ""}${s.notice_url ? ext(s.notice_url,"Source notice") : "Source note"} · ${esc(s.notice)}</p>`:""}
    ${s.catalog_note ? `<p class="notice">${esc(s.catalog_note)}</p>`:""}</div>`;
}

function observation(o, standalone=false) {
  const src = S.get(o.source);
  const profile = profileByObs.get(o.id);
  const priorPilot = pilotByObs.get(o.id);
  const fields = [
    ["Population",o.population],["Setting",o.setting],["Design",o.design],["Compartment",o.compartment],
    ["Comparison",o.contrast],["Denominator",o.denominator],["Time window",o.window],
    ["Uncertainty",o.uncertainty],["Limits",o.qualification],["Location",o.locator]
  ];
  if(o.corroboration) fields.push(["Subsequent check",o.corroboration]);
  const grade=data.verification.records[o.id];
  return `<div class="observation ${o.arm}">
    <div class="finding"><b>${esc(o.estimate)}</b>${standalone ? plot(o) : ""}</div>
    <dl>${join(fields, ([label,value])=>`<dt>${label}</dt><dd>${esc(value)}</dd>`)}</dl>
    ${standalone?hostEvidence.links(hostEvidence.forRecords([o]),"Experimental comparison"):""}
    ${studyInfo(o)}
    ${sourceNote(src,o.access,o.id)}
    <div class="identifiers"><a href="#o/${o.id}">Record · ${o.id}</a>
    ${grade ? `<a href="#coverage">Review of v${data.verification.edition} · ${esc(data.verification.labels[grade])}</a>` : ""}
    ${o.prior ? `<a href="#archive/${o.prior}">Prior record · ${o.prior}</a>` : ""}
    ${priorPilot ? `<a href="#pilot/${priorPilot.id}">Pilot comparison · ${priorPilot.id}</a>` : ""}
    ${profile ? `<a href="#settings/${profile.id}">Clinical setting · ${esc(profile.name)}</a>` : ""}
    ${join(topicReasons.get(o.id)||[],({t,use})=>`<a href="#events/${t.id}">${esc(t.name)} · ${esc(use)}</a>`)}
    ${join(followupByObs.get(o.id)||[],r=>`<a href="#followup/${r.id}">Follow-up · ${esc(r.name)}</a>`)}
    <span>Study · ${esc(o.study)}</span>${pick(o)}</div>
    ${chips(o.terms)}
    <div class="backlinks"><span>Read in</span> ${experimentByResult.has(o.id)?`<a href="#network/experiment/${experimentByResult.get(o.id).id}">${esc(experimentByResult.get(o.id).title)} ${icon("arrow")}</a>`:""}${join(relatedTo(o), q =>
      `<a href="#q/${q.id}">${esc(q.name)} ${icon("arrow")}</a>`)}</div>
  </div>`;
}

function evidence(rows,topic=null) {
  return `<div class="evidence">${join(rows, o => {
    const s = S.get(o.source);
    const match=topic?topic.terms.filter(k=>o.terms.includes(k)).map(k=>T.get(k).label).join(" · "):"";
    return `<details id="ev-${o.id}"><summary>
        ${role(o.arm)}
        <span class="summary-title">${esc(o.outcome)}<small>${esc(o.population)}</small>${match?`<small>${esc(match)} · ${esc(o.context.ascertainment)}</small>`:""}</span>
        <span class="cite">${esc(sourceLabel(s))}<small>${esc(o.access)}</small></span>
        ${icon("plus")}</summary>${observation(o)}</details>`;
  })}</div>`;
}

function studyRow(s) {
  return `<a class="study-row" href="#source/${s.id}"><span>${esc(sourceLabel(s))}<small>${esc(s.journal)}</small></span>
    <strong>${esc(s.title)}<small>${esc(s.access)} · ${s.id}${hasNotice(s) ? " · Source note" : ""}</small></strong>${icon("arrow")}</a>`;
}

function interventionGuide(item) {
  if (!item) return "";
  const a=O.get(item.host), b=O.get(item.clinical);
  const profile=profileByObs.get(item.clinical);
  const example=(o,label,key)=>o ?
    rowLink("o/"+o.id,label+" · "+item[key+"_role"],o.outcome+" · "+o.contrast) :
    `<p class="fine">${label} · No directly indexed observation in this edition.</p>`;
  return `<section class="reading condition intervention">
    <div class="eyebrow">${esc(item.group)}</div>
    <h2>What was compared?</h2><p>${esc(item.note)}</p>
    ${example(a,"HOST","host")}${example(b,"PATHOGEN","clinical")}
    ${a && b ? `<p class="fine">${a.study===b.study?"Same study identifier. Check timing and the groups included in each analysis.":"Different study identifiers. Check differences in population and treatment."}</p>` : ""}
    <div class="tokens">
    ${a && b?`<a class="chip" href="#compare/${a.id},${b.id}">Compare records</a>`:""}
    ${profile?`<a class="chip" href="#settings/${profile.id}">Clinical population</a>`:""}
    ${a?`<a class="chip" href="#host?state=${item.id}">All HOST results</a>`:""}
    ${b?`<a class="chip" href="#pathogen?state=${item.id}">All PATHOGEN results</a>`:""}
    <a class="chip" href="#interventions">All interventions</a></div>
    ${item.reference_row?`<p class="fine">Ingredient listed in ${ext(edition.agents.url,"IDSA Table 2 · row "+item.reference_row+" (XLSX)")}.
      The name match carries no risk classification. Consult ${ext(edition.guidance,"current guidance")} for clinical assessments.</p>`:""}
  </section>`;
}

const interventionLink = r => rowLink("term/"+r.id,T.get(r.id).label,
  r.group+" · "+(r.host?"HOST · "+r.host_role:"No HOST entry")+" · "+
  (r.clinical?"PATHOGEN · "+r.clinical_role:"No PATHOGEN entry"));

function interventionScope() {
  const n=unique(interventions.map(r=>r.reference_row).filter(Boolean)).length;
  return `<details class="advanced">
    <summary>${icon("plus")} Study roles and coverage · ${n} of ${edition.agents.count} IDSA names</summary>
    <p>Role labels describe the highlighted results. One study can contribute to several terms.
      An empty arm means there is no directly indexed result here.</p>
    <dl class="term-info">${join(Object.entries(edition.agents.roles),([label,note])=>
      `<dt>${esc(label)}</dt><dd>${esc(note)}</dd>`)}</dl>
    <p>${ext(edition.agents.url,"IDSA 2026, Part 1 · Table 2 (XLSX)")} supplies a list of ${edition.agents.count}
      agent names. This edition matches ${n} by name across routes and leaves ${edition.agents.count-n} unmatched.
      A single ingredient cannot stand for a combination product. Many interventions lie outside this list.</p>
    <p>The list supplies names only. Consult ${ext(edition.guidance,"IDSA guidance")} for individual assessments.</p>
  </details>`;
}

function termPage(t) {
  const obs = observations.filter(o=>o.terms.includes(t.id));
  const qs = entries.filter(q=>q.terms.includes(t.id) || obs.some(o=>q.observations.includes(o.id)));
  const earlier = inventory.filter(h=>h.terms.includes(t.id));
  const children = terms.filter(x=>x.parent===t.id);
  const family = F.get(t.parent);
  const tissues = tissuePanels.filter(p=>p.anatomy.terms.includes(t.id));
  return `<div class="page narrow">
    <a class="return" href="#dictionary">${icon("left")} Dictionary</a>
    ${sectionHead(t.type,t.label,t.definition)}
    ${retirementNote(t)}${functionReading(t)}
    ${t.previous?`<details><summary>Earlier dictionary entry</summary>
      ${t.previous.parent?`<p>Previously indexed in ${esc(t.previous.parent)}.</p>`:""}
      ${t.previous.definition?`<p>${esc(t.previous.definition)}</p>`:""}</details>`:""}
    ${immuneMap.backlink(t.id)}
    ${cytokineView.entry(t.id)}
    ${t.apart ? `<p class="notice"><b>Keep distinct</b> ${esc(t.apart)}</p>`:""}
    <dl class="term-info">
      ${t.aliases.length?`<dt>Also indexed as</dt><dd>${esc(t.aliases.join(" · "))}</dd>`:""}
      ${t.source_headings?.length?`<dt>Earlier review headings</dt><dd>${esc(t.source_headings.join(" · "))}<small> These historical prompts may group distinct terms.</small></dd>`:""}
      ${t.wording?`<dt>Source wording</dt><dd>${esc(t.wording)}</dd>`:""}
      ${t.parent?`<dt>Broader concept</dt><dd>${family ? `<a href="#family/${family.id}">${esc(family.name)}</a>`:termChip(t.parent)}</dd>`:""}
      ${children.length?`<dt>Narrower terms</dt><dd>${chips(children.map(c=>c.id))}</dd>`:""}
      <dt>Record</dt><dd>${t.id} · ${esc(t.origin)}</dd>
    </dl>
    ${interventionGuide(Interventions.get(t.id))}
    ${mappingList(t)}
    ${disorderByTerm.has(t.id)?`<h2>Immune disorders · IUIS 2026</h2>${disorderLink(disorderByTerm.get(t.id))}`:""}
    ${topicTerm.has(t.id)?`<h2>Infections and outcomes</h2>${topicLink(topicTerm.get(t.id))}`:""}
    ${profilesByTerm.has(t.id)?`<h2>Clinical settings</h2>${join(profilesByTerm.get(t.id),profileLink)}`:""}
    ${tissues.length ? `<h2>Tissue guide</h2>${join(tissues,tissueLink)}`:""}
    ${qs.length ? `<h2>Questions</h2>${join(qs,questionLink)}`:""}
    ${obs.length ? `<h2>${total(obs.length,"observation")}</h2>${evidence(obs)}` :
      "<p>This definition has no directly indexed observation in this edition.</p>"}
    ${earlier.length?`<h2>Earlier inventory</h2><p>Historical links are separate from this edition’s evidence count.</p>${join(earlier,historyRow)}`:""}
  </div>`;
}

function termRow(t) {
  return `<a href="#term/${t.id}" class="term-row">
    <strong>${esc(t.label)}<small>${esc(t.type)}</small></strong>
    <span>${esc(t.definition)}</span>${icon("right")}</a>`;
}

const historyRow = h => rowLink("archive/"+h.id,h.id+" · "+h.measure,h.study+" · "+(h.reference?.role||h.use));
const profileLink = p => rowLink("settings/"+p.id,p.name,p.group+" · "+total(p.observations.length,"observation"));

const disorderLink = g => rowLink("disorders/"+g.id, g.table+" · "+g.name,
  g.topics.map(t=>T.get(t.term).label).join(" · "));
const disorderReference = () => ext(edition.references.find(r=>r.id==="iuis-2026").url,
  "2026 IUIS classification");

function disorderPage(group) {
  return `<div class="page narrow">
    <a class="return" href="#disorders">${icon("left")} All 11 groups</a>
    ${sectionHead("IUIS 2026 · Table "+group.table,group.name,group.reading)}
    <p class="fine">Each pair offers two starting points. The studies and participants may differ.
      The dictionary links to all directly indexed records. Consult the ${disorderReference()} for the full table.</p>
    ${join(group.topics,r=>{
      const a=O.get(r.host), b=O.get(r.clinical), label=T.get(r.term).label;
      const profile=profileByObs.get(r.clinical);
      return `<section class="reading condition">
        <div class="eyebrow">${esc(r.relation)}</div>
        <h2><a href="#term/${r.term}">${esc(label)}</a></h2>
        <p>${esc(r.note)}</p>
        ${rowLink("o/"+a.id,"HOST · "+a.outcome,studyTitle(a.source))}
        ${rowLink("o/"+b.id,"PATHOGEN · "+b.outcome,studyTitle(b.source))}
        <p class="fine">${a.study===b.study?"Same study family. Check the analysis groups and timing.":"Different study identifiers. Check population overlap."}</p>
        <div class="tokens"><a class="chip" href="#compare/${a.id},${b.id}">Compare records</a>
          <a class="chip" href="#settings/${profile.id}">Study population</a>
          <a class="chip" href="#term/${r.term}">All records for this term</a></div>
      </section>`;
    })}
    ${rowLink("settings","All clinical settings","Compare who entered each study and what investigators counted.")}
  </div>`;
}

const topicLink = t => rowLink("events/"+t.id,t.name,t.group+" · "+total(topicRows(t).length,"observation"));
const topicOverview = () => rowLink("events","Infections and outcomes · "+eventTopics.length+" topics",
  "Choose a diagnosis or a clinical outcome. See what role it played in each study.");

function eventPage(t) {
  const rows=topicRows(t).map(k=>O.get(k));
  const reports=unique(rows.map(o=>o.source)).length;
  return `<div class="page narrow">
    <a class="return" href="#events">${icon("left")} Infections and outcomes</a>
    ${sectionHead(t.group,t.name,t.reading)}
    ${chips(t.terms)}
    <div class="section-bar"><h2>${total(rows.length,"observation")} · ${total(reports,"source")}</h2>
      <a href="#pathogen?topic=${t.id}">Filter or export ${icon("arrow")}</a></div>
    <p class="fine">The headings describe the role of this topic. A result can belong to several topics.
      Studies can share participants. A combined estimate cannot be assigned to one component.</p>
    ${join(Object.entries(t.uses),([use,ids])=>`<section>
      <div class="section-bar"><h2>${esc(use)} · ${ids.length}</h2>
        <a href="#pathogen?topic=${t.id}&amp;topicRole=${encodeURIComponent(use)}">View group ${icon("arrow")}</a></div>
      ${evidence(ids.map(k=>O.get(k)),t)}</section>`)}
    <h2>Related clinical topics</h2>${join(t.related.map(k=>Topics.get(k)),topicLink)}
  </div>`;
}

function settingPage(item) {
  const rows=item.observations.map(id=>O.get(id));
  const qs=unique(rows.flatMap(relatedTo));
  const traces=unique(rows.flatMap(o=>followupByObs.get(o.id)||[]));
  return `<div class="page narrow">
    <a class="return" href="#settings">${icon("left")} All clinical settings</a>
    ${sectionHead(item.group,item.name,item.who)}
    <section class="reading"><h2>What can be compared?</h2>
      <p>${esc(item.comparison)}</p><p class="limit"><b>Limits</b> ${esc(item.limit)}</p></section>
    ${chips(item.terms)}
    ${join(unique(item.terms.map(t=>disorderByTerm.get(t)).filter(Boolean)),disorderLink)}
    ${traces.length?`<h2>Measurement and follow-up</h2>
      ${join(traces,t=>rowLink("followup/"+t.id,t.name,t.timing))}`:""}
    <h2>Read both arms</h2>${join(qs,questionLink)}
    <div class="section-bar"><h2>${total(rows.length,"clinical observation")}</h2>
      <a href="#pathogen?profile=${item.id}">Filter or export ${icon("arrow")}</a></div>
    <p class="fine">Each observation appears in one profile. An article can contribute several observations. Open a result for its population, denominator and source.</p>
    ${evidence(rows)}
  </div>`;
}

function followupPage(item) {
  if (!item) {
    const groups=grouped(followup,r=>[r.timing]);
    return `<div class="page narrow">
      <a class="return" href="#coverage">${icon("left")} Coverage and limits</a>
      ${sectionHead("Study design","From measurement to follow-up","Which result came first? Who was still under observation? Did the researchers relate a person’s earlier measurement to that person’s later outcome?")}
      <div class="notice">${esc(edition.timing_summary)} One study can contribute several comparisons. The date an illness was detected may follow its onset.</div>
      ${join(Object.entries(edition.timing),([name,text])=>{
        const rows=groups.get(name)||[];
        return `<h2>${esc(name)} · ${rows.length}</h2><p>${esc(text)}</p>
          ${join(rows,r=>rowLink("followup/"+r.id,r.name,
            unique(r.questions.map(k=>F.get(Q.get(k).family).name)).join(" · ")+" · "+O.get(r.clinical).study))}`;
      })}
    </div>`;
  }
  const a=O.get(item.measurement), b=O.get(item.clinical);
  const row=(o,heading)=>`<section class="trace-step ${o.arm}">
    <div class="eyebrow">${esc(heading)} · ${esc(o.arm)}</div>
    <h2>${esc(o.outcome)}</h2><p>${esc(o.window)}</p>
    ${rowLink("o/"+o.id, o.id===item.association?"Reported association":"Observation and source",
      sourceLabel(S.get(o.source))+" · "+o.access)}
    </section>`;
  return `<div class="page narrow">
    <a class="return" href="#followup">${icon("left")} Measurement and follow-up</a>
    ${sectionHead(item.timing,item.name,item.sequence)}
    <div class="pair trace-pair">${row(a,"Measurement")}${row(b,"Clinical outcome")}</div>
    <p class="fine">${esc(a.study)} · <a href="#compare/${a.id},${b.id}">Compare the two records ${icon("arrow")}</a></p>
    <section class="reading"><h2>What the comparison shows</h2>
      <p>${esc(item.finding)}</p><p class="limit"><b>Limits</b> ${esc(item.limit)}</p></section>
    <div class="notice"><b>${esc(item.timing)}</b> ${esc(edition.timing[item.timing])}</div>
    <h2>Read in context</h2>${join(item.questions.map(k=>Q.get(k)),questionLink)}
  </div>`;
}

function pilotPage(item) {
  if (!item) return `<div class="page narrow">
    <a class="return" href="#coverage">${icon("left")} Coverage and limits</a>
    ${sectionHead("Earlier work","Six pilot questions","Each comparison leads to a current observation. The pilot used its own F codes, independent of the current atlas family numbers.")}
    <div class="notice">Fit describes the earlier question. Linkage describes how a measurement was connected to an event. A shared trial can have separate, unpaired results. Individual data still need clear timing and an appropriate group at risk.</div>
    ${join(unique(pilot.map(r=>r.topic)), topic=>{
      const rows=pilot.filter(r=>r.topic===topic);
      return `<h2>${esc(topic)}</h2><p>${esc(rows[0].target)}</p>
        ${join(rows, r=>rowLink("pilot/"+r.id, r.id+" · "+O.get(r.observation).outcome,
          "Fit · "+r.fits+" · "+r.linkage+" · PMID "+r.pmid))}`;
    })}
  </div>`;
  const o=O.get(item.observation);
  return `<div class="page narrow">
    <a class="return" href="#pilot">${icon("left")} Six pilot questions</a>
    ${sectionHead("Pilot comparison · "+item.id,item.topic,item.target)}
    <h2>Earlier decision</h2>
    <dl>${join([["Measurement",item.measurement],["Event",item.event],["Fit to question",item.fits],["Linkage",item.linkage],
      ["Earlier access",item.access]],([label,v])=>`<dt>${label}</dt><dd>${esc(v)}</dd>`)}</dl>
    <p>${esc(item.reason)}</p>${ext("https://pubmed.ncbi.nlm.nih.gov/"+item.pmid+"/","Earlier source · PMID "+item.pmid)}
    <h2>Current reading</h2><p>${esc(item.note)}</p>
    ${rowLink("o/"+o.id,o.outcome,sourceLabel(S.get(o.source))+" · "+o.access)}
    ${join(relatedTo(o),questionLink)}
  </div>`;
}

function archivePage(h) {
  const current = getObs(h.current);
  return `<div class="page narrow"><a class="return" href="#inventory">${icon("left")} Earlier inventory</a>
    ${sectionHead("Prior record · "+h.id, h.measure, h.study)}
    <div class="notice">${h.reference
       ? "<strong>"+esc(h.reference.role)+"</strong> · "+esc(h.reference.reason)
       : "See the linked observations for the current reading. One earlier record can cover several results."}</div>
    ${h.reference ? questionLink(Q.get(h.reference.entry)) : ""}
    <dl>${join([["Earlier use",h.use],["Earlier arm",h.arm],["Unit",h.unit],["Scope",h.scope],["Location",h.locator],
          ["Amendment",h.amendment],["Qualification",h.limit]].filter(row=>row[1]),
          ([label,v])=>`<dt>${label}</dt><dd>${esc(v)}</dd>`)}</dl>
    ${ext(h.url,"Prior source")}<h2>Indexed terms</h2>${chips(h.terms)}
    ${current.length?`<h2>Current observations</h2>${evidence(current)}`:""}
  </div>`;
}

function populationTable() {
  const columns = [["Reports"],...populationGroups.map(label=>[label,"age",label]),
    ["Group missing","age","none"],["Location missing","location","none"]];
  const row = f=>{
    const family = f ? f.id : "";
    const reports = f ? studies.filter(s=>reportFamilies.get(s.id).has(family)) : studies;
    const name = f ? f.name : "All distinct reports";
    return `<tr><th scope="row">${esc(name)}</th>${join(columns,([label,key,val])=>{
      const n = key ? reports.filter(s=>matches(s,key,val)).length : reports.length;
      const params = new URLSearchParams();
      if(family) params.set("family",family);
      if(key) params.set(key,val);
      const path = "#sources"+(params.size?"?"+params:"");
      return `<td>${n?`<a href="${esc(path)}" aria-label="${esc(name+" · "+label+" · "+n)}">${n}</a>`:"0"}</td>`;
    })}</tr>`;
  };
  return `<div class="table-wrap population" tabindex="0" role="region" aria-label="Participant groups by family">
    <table><thead><tr><th scope="col">Family</th>${join(columns,([name])=>`<th scope="col">${esc(name)}</th>`)}</tr></thead>
    <tbody>${join([...families,null],row)}</tbody></table></div>`;
}

function evidenceReview() {
  const v=data.verification;
  const keys=Object.keys(v.labels), arms=["HOST","PATHOGEN","CONTEXT"];
  const records=Object.entries(v.records);
  const later=observations.filter(o=>!v.records[o.id] && o.access==="Abstract");
  const limited=v.pairs.filter(r=>r.remaining.length);
  const total=v.pairs.flatMap(r=>r.original).length, remaining=limited.flatMap(r=>r.remaining).length;
  const tableHead=(labels)=>`<thead><tr>${join(labels,s=>`<th scope="col">${esc(s)}</th>`)}</tr></thead>`;
  const detail=(name,content)=>`<details class="review-panel">
    <summary><span class="summary-title">${esc(name)}</span>${icon("plus")}</summary>${content}</details>`;
  const counts=keys.map(key=>arms.map(arm=>records.filter(([k,s])=>s===key && O.get(k).arm===arm).length));
  const totals=arms.map((_,j)=>counts.reduce((n,r)=>n+r[j],0));
  return `<h2>What changed since v${v.edition}?</h2>
    <p>We revisited the same ${records.length} observations that previously relied on abstracts alone.
    We checked ${v.counts.article} observations in articles or author manuscripts. Another ${v.counts.additional}
    have additional supporting material. Abstracts alone support the other ${v.counts.abstract}.</p>
    ${later.length?`<p>Abstract-only results outside this baseline · ${later.map(o=>`<a href="#o/${o.id}">${esc(o.outcome)}</a>`).join(" · ")}</p>`:""}
    <p>Additional material includes excerpts, tables, registry results, theses, meeting reports, reviews and plain language summaries.
    A summary of the same study can check internal consistency. It supplies no independent replication.
    Some exact estimates or intervals in this group appear only in the abstract.
    A group size alone cannot confirm an effect. These counts describe access to evidence.
    Open a count to inspect the individual results.</p>
    <div class="table-wrap"><table>
      ${tableHead(["Source access","HOST","Clinical","Context","Total"])}
      <tbody>${join(keys,(key,i)=>`<tr><th scope="row">${esc(v.labels[key])}</th>
        ${join(counts[i],(n,j)=>`<td>${n?`<a href="#${arms[j].toLowerCase()}?recheck=${key}">${n}</a>`:"0"}</td>`)}
        <td>${v.counts[key]}</td></tr>`)}
        <tr><th scope="row">All distinct</th>${join(totals,n=>`<td>${n}</td>`)}<td>${records.length}</td></tr>
      </tbody></table></div>
    ${detail("Original evidence by family",`<p>The original observations are grouped by the current families. Each family counts an observation once. Some observations inform several families.</p>
      <div class="table-wrap"><table>
      ${tableHead(["Family","Article or manuscript","Additional material","Abstract only","Baseline"])}
      <tbody>${join([...v.families,{...v.counts,total:records.length}],r=>`<tr>
        <th scope="row">${r.id?`<a href="#family/${r.id}">${esc(F.get(r.id).name)}</a>`:"All distinct"}</th>
        ${join(keys,key=>`<td>${r[key]}</td>`)}<td>${r.total}</td></tr>`)}</tbody></table></div>`)}
    ${detail(`Original pairs with an abstract-only result (${limited.length} of ${v.pairs.length})`,`
      <p>The same highlighted pairs originally had ${total} abstract-only results. Abstracts remain the sole source for ${remaining} of those estimates.</p>
      ${join(v.pairs,r=>`<div class="review-note"><a href="#q/${r.id}"><b>${esc(Q.get(r.id).name)}</b></a>
        <small>${r.original.map(k=>`<a href="#o/${k}">${O.get(k).arm} · ${esc(v.labels[v.records[k]])}</a>`).join(" · ")}</small>
        <p>${esc(r.note)}</p></div>`)}`)}
    ${detail("Correction checks and withheld reports",join([...v.notices,...v.later_notices],r=>{
      const src=S.get(r.source), held=data.review.find(a=>a.source===r.source);
      const target=src?`#source/${r.source}`:held.notice_url;
      return `<div class="review-note"><b>${esc(r.status)}</b> · <a href="${esc(target)}"${src?"":' target="_blank" rel="noopener noreferrer"'}>PMID ${r.source}</a>
        <p>${esc(src?src.notice:held.reason)}</p></div>`;
    }))}`;
}

function coverage() {
  const includesAbstract = entries.filter(q=>members(q).some(o=>o.access==="Abstract")).length;
  const wholeArm = entries.filter(q=>q.abstract_arms.length).length;
  const counts = setFor(studies,"access").map(a=>[a, studies.filter(s=>s.access===a).length]);
  const mapped = new Set(observations.map(o=>o.prior).filter(Boolean));
  const qs = f => entries.filter(q=>q.family===f.id);
  const count = (rows,a) => rows.filter(o=>o.arm===a).length;
  const linked = new Set(observations.flatMap(o=>o.terms));
  return `<div class="page narrow">
    ${sectionHead("Edition "+edition.version+" · "+edition.date,"Coverage and limits",
      `This edition covers ${families.length} function families through selected human studies. The number of eligible studies in the wider literature is unknown. Independent clinical review is pending.`)}
    <div class="metrics">${join([[entries,"Questions"],[observations,"Observations"],[studies,"Sources"],[terms,"Terms"]],
      ([v,label])=>`<div><b>${v.length}</b>${label}</div>`)}</div>
    <h2>Where each arm contributes</h2>
    <p>Counts include observations from questions and experiments. Each family counts a result once, even when it appears in both. Families can share a result. Each colored bar shows the composition of that row.</p>
    <div class="table-wrap"><table>
      <thead><tr><th scope="col">Family</th><th scope="col">Questions</th><th scope="col">HOST</th><th scope="col">Clinical</th><th scope="col">Context</th><th scope="col">Mix</th></tr></thead>
      <tbody>${join([...families,null], f=>{
        const q = f ? qs(f) : entries;
        const rows = f ? inFamily(f.id) : observations;
        const a = ["HOST","PATHOGEN","CONTEXT"].map(key=>count(rows,key));
        return `<tr><th scope="row">${f?`<a href="#family/${f.id}">${esc(f.name)}</a>`:"All unique"}</th>
          <td>${q.length}</td>${join(a,n=>`<td>${n}</td>`)}
          <td><div class="mix" aria-hidden="true">${join(a,n=>`<i style="flex:${n}"></i>`)}</div></td></tr>`;
      })}</tbody></table></div>
    <div class="legend">${join(["HOST","PATHOGEN","CONTEXT"],role)}</div>
    ${hostEvidence.coverageTable()}
    ${cellView.coverage()}
    <h2>What was observed clinically?</h2>
    <p><a href="#questions?clinicalScope=safety">${entries.filter(q=>["trial","safety"].includes(q.clinical_limit)).length} questions</a>
      draw their clinical evidence entirely from safety reports. Of those, <a href="#questions?clinicalScope=trial">${entries.filter(q=>q.clinical_limit==="trial").length} use trial adverse events alone</a>.
      Reporting and time under observation vary.</p>
    <p><a href="#questions?clinicalScope=course">${entries.filter(q=>q.clinical_limit==="course").length} questions</a>
      follow people who already have a diagnosis. They describe what happened after illness began.</p>
    <h2>Two results in detail</h2>
    <p>Each question highlights a HOST result and a clinical result.
      ${new Set(entries.map(q=>q.focus.host+","+q.focus.clinical)).size} different pairs appear across ${entries.length} questions.
      The relationship beside the pair applies only to those results. A shared study does not establish that the same people contributed to both, and different labels cannot prove independence.</p>
    <p>At least one result relies on an abstract alone in
      <a href="#questions?pairAccess=abstract">${entries.filter(q=>q.focus.abstract_arms.length).length} of the ${entries.length} selected pairs</a>.
      <a href="#questions?pairAccess=pending">${entries.filter(q=>q.focus.corrections.length).length} pairs</a>
      include a report with an unresolved correction.</p>
    <h2>How much depends on abstracts?</h2>
    <p><a href="#questions?support=includes">${includesAbstract} questions</a> include at least one result read only in an abstract.
      In the <a href="#questions?support=none">other ${entries.length-includesAbstract} questions</a>,
      every observation has support beyond the abstract.</p>
    <p>${wholeArm ? `In <a href="#questions?support=any">${wholeArm} questions</a>,
      at least one arm relies entirely on abstracts.` :
      "Every question includes evidence beyond the abstract in each arm. A highlighted result can still rely on an abstract alone."}
      Check the individual observation to see whether we used a figure, table, result excerpt, article or registry record.</p>
    ${evidenceReview()}
    <h2>Who contributed to each family?</h2>
    <p>Select a count to see the reports. A report counts once per family and may include several groups.
      A subgroup analysis may include fewer people. Missing means this edition has no description for that field.
      Registry age limits and PubMed age headings are excluded.</p>
    ${populationTable()}
    <h2>What links the observations?</h2>
    <p>A shared drug, disease or paper does not by itself establish a mechanism. The labels describe the main comparison in a question. Additional studies can have other designs.</p>
    ${rowLink("interventions","Treatments and probes · "+interventions.length+" interventions","Check which exposure changed and which participants shared it.")}
    ${topicOverview()}
    ${rowLink("settings","Clinical settings · "+profiles.length+" profiles","Start with a diagnosis or a treatment and check who was included.")}
    ${rowLink("disorders","Immune disorders · "+disorderByTerm.size+" topics","Explore the 11 tables of the 2026 IUIS classification through selected studies.")}
    ${rowLink("followup","From measurement to follow-up · "+followup.length+" comparisons","Check which results came first and which participants contributed to the comparison.")}
    ${join(Object.entries(edition.links).filter(([kind])=>entries.some(q=>q.link===kind)),([kind,note])=>rowLink("questions?link="+encodeURIComponent(kind),
      kind+" · "+entries.filter(q=>q.link===kind).length,note))}
    <h2>Source access</h2>
    <p>Each source is a publication or a registry record. One trial can have several sources. Abstract-only readings may omit denominators, case definitions and timing.</p>
    ${join(counts,([a,n])=>rowLink("sources?access="+encodeURIComponent(a),a+" · "+n))}
    <h2>Study populations and registrations</h2>
    <p>${studies.filter(s=>s.population_groups.length).length} reports have participant groups recorded from study descriptions or registry baselines.
      ${studies.filter(s=>s.study_setting).length} have a recorded study location. Age indexing and eligibility are separate from these counts.</p>
    ${rowLink("registries",total(registrations.length,"trial registration"),"Linked to "+total(studies.filter(s=>s.registrations.length).length,"report"))}
    ${rowLink("sources?notice=yes","Reports with source notes")}
    ${rowLink("sources?notice=pending","Reports with unresolved corrections · "+studies.filter(s=>s.pending_correction).length,
      "The source note explains what could be verified and which uncertainty remains.")}
    ${rowLink("vocabulary","Dictionary credits and external identifiers")}
    <h2>What is missing?</h2>
    <p>These examples are not a systematic sample of human immunity. Blood and selected clinical settings are prominent. Direct tissue measurements, childhood and later life, geography, exposure opportunity and individual follow-up remain uneven.</p>
    <p>${linked.size} of ${terms.length} terms have a direct observation in this edition. Older records include definition exercises, source corrections and measurements outside these questions. Their presence does not add clinical evidence.</p>
    ${rowLink("inventory?mapped=no","Definitions, guidance and product labels · "+(inventory.length-mapped.size))}
    ${rowLink("inventory","All earlier inventory records · "+inventory.length)}
    ${rowLink("pilot","Six pilot questions · "+pilot.length+" comparisons","Trace the original decisions and any subsequent readings.")}
    ${rowLink("context","Supporting context · "+count(observations,"CONTEXT"))}
    ${rowLink("questions?link=Related+observations","Where the evidence leaves a gap","Compare settings and outcomes that cannot support a joint estimate.")}
    <h2>Withheld reports</h2>
    ${join(data.review,withheld)}
    ${guidance()}${referenceGuide()}
    <h2>Take the data with you</h2>
    <p>Download the full catalog with identifiers, terms, prior links, source locations and interpretations. The CSV contains one row per observation. You can also export a filtered list from either arm.</p>
    <div class="downloads"><button data-download="json">${icon("download")} Catalog JSON</button><button data-download="csv">${icon("download")} Observations CSV</button></div>
  </div>`;
}
