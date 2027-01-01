// Keep comparisons in memory. Records in the shared URL use public observation IDs only.
const selected = [];
const queue = document.getElementById("compare-queue");
const studyGroup = o => unique([o.study,...(o.includes || S.get(o.source).includes || [])]);
const pairUrl = keys => "#compare/"+keys.join(",");
const pick = o => `<button class="pick" data-pick="${o.id}" aria-pressed="false"></button>`;
function syncSelection() {
  main.querySelectorAll("[data-pick]").forEach(b=>{
    const active=selected.includes(b.dataset.pick);
    b.setAttribute("aria-pressed",String(active));
    b.textContent=active ? "Remove from comparison" : selected.length===2 ? "Replace second record" : "Add to comparison";
  });
  queue.hidden=!selected.length || Boolean(main.querySelector(".comparison"));
  queue.innerHTML=queue.hidden?"":`<div class="wrap">
    <div class="picked">${join(selected,k=>`<a href="#o/${k}">${esc(O.get(k).outcome)}</a>`)}</div>
    ${selected.length===2?`<a class="call" href="${pairUrl(selected)}">Compare records ${icon("arrow")}</a>`:
        `<span class="fine">Choose one more record</span>`}
    <button data-clear-pair>Clear</button></div>`;
  document.body.classList.toggle("has-queue",!queue.hidden);
}

// An entry can draw on several studies. Only the selected records determine this label.
function selectedReading(q, comparing=false) {
  const r=q.focus, ids=[r.host,r.clinical];
  const timing=r.trace ? `<a class="tag" href="#followup/${r.trace}">${esc(r.relation)} ${icon("right")}</a>` :
    `<span class="tag">${esc(r.relation)}</span>`;
  return `<section class="selected-reading">
    <div class="read-head">
      <h2>${comparing?`<a href="#q/${q.id}">${esc(q.name)} ${icon("arrow")}</a>`:"Two results in detail"}</h2>${timing}
    </div>
    ${comparing?"":`<div class="pair">${join(getObs(ids),o=>`<a class="chosen ${o.arm}" href="#o/${o.id}">
        <b>${o.arm} · ${esc(studyTitle(o.source))}</b>
        <span>${esc(o.outcome)} ${icon("right")}</span>
        <small>${esc(o.access)}</small></a>`)}</div>`}
    ${r.corrections.length?`<aside class="notice">Unresolved correction · ${join(r.corrections,id=>`<a href="#source/${id}">PMID ${id}</a> `)}</aside>`:""}
    <p>${esc(r.reading)}</p>
    <p class="limit"><b>What would change this reading?</b> ${esc(r.change)}</p>
    ${comparing?"":`<a class="anchor" href="${pairUrl(ids)}">Compare these results ${icon("arrow")}</a>`}
  </section>`;
}

// Only validated map selections reach this view. A general two-record
// comparison can still span unrelated arrows or either arm.
function linkResults(link,relation) {
  const {items,rows,back,url,title}=link;
  const [a,b]=items, same=a.x===b.x;
  const record=data.cell_evidence.links[link.key];
  const pair=record&&[...record.comparisons,...record.related].find(c=>
    [c.first,c.second].every(id=>items.some(v=>v.o.id===id)));
  const citation=o=>S.get(o.source).access==="Registry results"?"Registry results · "+o.source:sourceLabel(S.get(o.source));
  // On small screens a time point or comparison group at the end of a long
  // outcome may be clipped. Lead with the short role for similar names.
  const starts=o=>o.outcome.slice(0,20).toLowerCase();
  const names=grouped(rows,v=>[starts(v.o)]);
  const option=o=>(names.get(starts(o)).length>1?o.role+" · ":"")+o.outcome+" · "+citation(o)+" · "+o.id;
  const picker=({o},i)=>`<label>Result ${i+1}
    <select data-side="${i}" title="${esc(option(o))}">${join(rows,v=>`<option value="${v.o.id}"${v.o===o?" selected":""}${v===items[1-i]?" disabled":""}>${esc(option(v.o))}</option>`)}</select></label>`;
  const summary=({x,b,o,r},i)=>`<section class="ex-result HOST" data-observation="${o.id}">
    <div class="ex-result-label">${i+1} · ${esc(citation(o))} <span>${esc(x.design)}</span></div>
    <h2><a href="#o/${o.id}">${esc(o.outcome)}${icon("right")}</a></h2>
    <p class="ex-specific">${esc(o.contrast)}</p>
    <p class="ex-find">${hostEvidence.direction(r)} ${esc(o.estimate)}</p>
    <p class="ex-interval">${esc(o.uncertainty)}</p>
    <p class="ex-direct">${hostEvidence.chip(b.fit)} ${esc(b.scope)}</p>
    <a class="ex-story" href="#network/experiment/${x.id}">${esc(x.title)} ${icon("arrow")}</a>
  </section>`;
  const fields=[["Limits","qualification"],["Population","population"],["Denominator","denominator"],
    ["Measured in","compartment"],["Time window","window"],["Design","design"],["Study label","study"],
    ["Source location","locator"]];
  if(items.some(v=>v.o.corroboration))fields.push(["Subsequent check","corroboration"]);
  return `<div class="page comparison link-results">
    <div class="between"><a class="return" href="${esc(back)}">${icon("left")} Return to this link</a>
      <a class="chip" data-swap href="${esc(url([b.o.id,a.o.id]))}">Swap results</a></div>
    ${sectionHead("Human experiments · "+total(rows.length,"result")+" on this link",title)}
    <div class="ex-pickers pair" data-link="${link.key}">${join(items,picker)}</div>
    ${link.example?`<div class="ex-insight"><strong>${esc(link.example.question)}</strong> ${esc(link.example.reading)}</div>`:""}
    ${pair?`<div class="ex-insight cell-reading" data-assessment="${esc(pair.assessment)}"><strong>Comparing these reports · ${esc(pair.assessment)}</strong>
      ${esc(pair.note)}<p><b>Who contributed?</b> ${esc(pair.sampling)}</p></div>`:""}
    <p class="ex-relation" role="status">${same?"Two outcomes from one comparison. Check the denominator for each.":esc(relation)}
      Directions refer to the named reference in each result.</p>
    <div class="pair ex-summaries">${join(items,summary)}</div>
    ${join(fields,([name,key])=>`<section class="compare-field"><h3>${name}</h3><div class="pair">
      ${join(items,({o},i)=>`<div><small>${i+1} · ${esc(o.role)}</small>${esc(o[key]||"—")}</div>`)}</div></section>`)}
    <h2>${a.o.source===b.o.source?"Shared source":"Sources"}</h2>
    ${a.o.source===b.o.source && a.o.access===b.o.access && !S.get(a.o.source).checks?.some(c=>c.results)?
      sourceNote(S.get(a.o.source),a.o.access):
      `<div class="pair">${join(items,({o})=>sourceNote(S.get(o.source),o.access,o.id))}</div>`}
    <a class="return" href="${esc(back)}">${icon("left")} Return to this link</a>
  </div>`;
}

function comparison(keys,link=null) {
  const readings=entries.filter(q=>keys.includes(q.focus.host) && keys.includes(q.focus.clinical));
  const rows=getObs(keys);
  const [a,b]=rows, left=S.get(a.source), right=S.get(b.source);
  const direct=a.study===b.study;
  const traces=followup.filter(r=>keys.includes(r.measurement) && keys.includes(r.clinical));
  const overlap=studyGroup(a).some(id=>studyGroup(b).includes(id));
  const reg=left.registrations.filter(k=>right.registrations.includes(k));
  const relation=direct?(left===right?"Both observations share a study label and a source. Check which participants contributed to each result.":
    "Two sources use the same study label. Check the analysis groups before treating the results as independent."):
    overlap?"A pooled or follow-up report identifies an overlapping study. Do not add these groups.":
    left===right?"One report contains both observations under different study labels. Check the populations separately.":
    reg.length?"The reports share a registration. This alone cannot establish participant overlap.":
    "These records have different study labels. Participant overlap or independence may still be unknown.";
  if(link)return linkResults(link,relation);
  const fields=[["Clinical or experimental setting",o=>o.setting],["Population",o=>o.population],["Comparison",o=>o.contrast],
    ["Denominator",o=>o.denominator],["Observation period",o=>o.window],["Measured in",o=>o.compartment],
    ["Design",o=>o.design],["Result",o=>o.estimate],["Uncertainty",o=>o.uncertainty],["Limits",o=>o.qualification],
    ["Study label",o=>o.study],["Source location",o=>o.locator]];
  if(rows.some(o=>o.corroboration)) fields.push(["Subsequent check",o=>o.corroboration||"—"]);
  return `<div class="page comparison"><div class="between"><a class="return" href="#questions">${icon("left")} All questions</a>
    <button data-clear-pair>Clear comparison</button></div>
    ${sectionHead("Two observations","Read the comparisons together",relation)}
    ${join(traces,r=>`<section class="guide"><b><a href="#followup/${r.id}">${esc(r.name)} ${icon("arrow")}</a> · ${esc(r.timing)}</b>
      <p>${esc(r.sequence)}</p><p>${esc(r.finding)}</p><p class="limit">${esc(r.limit)}</p></section>`)}
    ${join(readings,q=>selectedReading(q,true))}
    <div class="pair">
      ${join(rows,o=>`<div class="arm ${o.arm}">${role(o.arm)}
        <h2><a href="#o/${o.id}">${esc(o.outcome)} ${icon("right")}</a></h2>
        <span class="fine">${esc(studyTitle(o.source))} · ${esc(o.access)}</span></div>`)}</div>
    ${join(fields,([label,read])=>`<section class="compare-field"><h3>${label}</h3><div class="pair">
      ${join(rows,(o,i)=>`<div><small>${i+1} · ${esc(studyTitle(o.source))}</small>${esc(read(o))}</div>`)}</div></section>`)}
    <div class="pair after">${join(rows,o=>sourceNote(S.get(o.source),o.access,o.id))}</div>
    <div class="guide">Each result retains its original scale. The atlas makes no calculation across groups.</div>
    <h2>Questions using these records</h2>${join(getQuestions(rows),questionLink)}
  </div>`;
}

function linkage(q) {
  const rows=members(q);
  const clinical=rows.filter(o=>o.arm==="PATHOGEN"), host=rows.filter(o=>o.arm==="HOST");
  const matches=host.flatMap(h=>clinical.filter(p=>p.study===h.study).map(p=>[h,p]));
  const traces=followupByQuestion.get(q.id)||[];
  const paired=traces.filter(r=>edition.earlier.includes(r.timing));
  const choices=paired.length?paired:traces;
  const common=unique(matches.map(([h])=>h.study));
  const pooled=unique(host.flatMap(h=>clinical.filter(p=>h.study!==p.study)
    .flatMap(p=>studyGroup(h).filter(id=>studyGroup(p).includes(id)))));
  const routes=caseByQuestion.get(q.id)||[];
  return `<div class="connection"><p class="fine">${esc(edition.links[q.link])}</p>
    ${common.length?`<p class="fine"><b>Both arms</b> · ${esc(common.join(" · "))}</p>`:""}
    ${pooled.length?`<p class="fine"><b>Overlapping report</b> · ${esc(pooled.join(" · "))}</p>`:""}
    ${join(choices,r=>`<a class="anchor time-pair" href="${pairUrl([r.measurement,r.clinical])}">Compare · ${esc(r.name)} · ${esc(r.timing)} ${icon("arrow")}</a>`)}
    ${join(routes,r=>`<a class="anchor" href="#case/${r.id}">Clinical example ${icon("arrow")}</a>`)}
  </div>`;
}

const studyInfo = o => `<div class="context-tags">${join(Object.entries(o.context),([key,v])=>
  `<a class="chip" title="${esc(data.context_fields[key].meaning)}" href="#${o.arm.toLowerCase()}?${key}Filter=${encodeURIComponent(v)}">${esc(v)}</a>`)}</div>`;
const profile = s => [
  ["Participants",s.population_groups.length?s.population_groups.join(" · ")+" ("+s.population_basis.toLowerCase()+")":""],
  ["Study location",s.study_setting],["Age indexing",s.age_headings.join(" · ")]
].filter(([,value])=>value);
const summaryFields = rows => rows.length ? `<dl>${join(rows,([name,val])=>
    `<dt>${esc(name)}</dt><dd>${esc(val)}</dd>`)}</dl>` : "";
const regRow = r => rowLink("registry/"+r.id,r.name,r.id+" · "+total(sourcesByReg.get(r.id).length,"source"));
function regPage(r) {
  const sources=sourcesByReg.get(r.id);
  return `<div class="page narrow"><a class="return" href="#registries">${icon("left")} Trial registrations</a>
    ${sectionHead("Registration · "+r.id,r.name)}
    ${ext(r.url,r.register)}
    ${summaryFields([["Age eligibility",r.eligibility],["Registry sites",r.sites]].filter(([,v])=>v))}
    <aside class="guide">Registry eligibility and site listings describe who could participate and where a trial was listed. Check the actual study population for each reported measurement.</aside>
    <h2>Linked reports</h2>${join(sources,studyRow)}
    <h2>Related questions</h2>${join(getQuestions(sources.flatMap(s=>observationsBySource.get(s.id))),questionLink)}
  </div>`;
}

function sourcePage(s) {
  const rows=observationsBySource.get(s.id);
  const groups=unique(rows.map(o=>o.study));
  const direct=unique(rows.flatMap(studyGroup));
  const other=studies.filter(r=>r!==s && observationsBySource.get(r.id).some(o=>studyGroup(o).some(id=>direct.includes(id))));
  return `<div class="page narrow">
    <a class="return" href="#sources">${icon("left")} Sources</a>
    ${sectionHead("Source record · "+s.id,sourceLabel(s))}${immuneMap.backlink("s/"+s.id)}${sourceNote(s)}
    ${cytokineView.entry(s.id)}
    ${hostEvidence.links(hostEvidence.forRecords(observationsBySource.get(s.id)),"Experiments in this report")}
    ${summaryFields([["Study labels",groups.join(" · ")],...profile(s),
      ...(s.includes?.length?[["Overlap noted",s.includes.join(" · ")]]:[])])}
    ${s.age_headings.length?'<p class="fine">Age indexing uses PubMed headings and cannot establish who contributed to each measurement.</p>':""}
    <h2>${total(rows.length,"observation")}</h2>${evidence(rows)}
    <h2>Questions</h2>${join(getQuestions(rows),questionLink)}
    ${s.registrations.length?`<h2>Trial registrations</h2>
      ${join(s.registrations,k=>regRow(R.get(k)))}`:""}
    ${other.length?`<h2>Reports with related study labels</h2>
      <p>Reports can share participants even when the measurements and follow-up differ.</p>${join(other,studyRow)}`:""}
    </div>`;
}
function withheld(r) {
  return `<div class="notice"><b>${esc(r.status)}</b> · ${ext(r.url,r.title)}
    <p>${esc(r.reason)} ${esc(r.resolve)}</p>
    ${r.notice_url?ext(r.notice_url,"Source notice"):""} · <a href="#q/${r.entry}">${esc(Q.get(r.entry).name)}</a></div>`;
}

function mappingList(t) {
  return !t.mappings.length?"":`<section class="mapping-list"><h2>External references</h2>
    ${join(t.mappings,m=>`<div class="mapping"><span class="tag">${esc(m.relation)}</span>
      <div>${ext(m.url,m.identifier)} · ${esc(m.label)}<small>${esc(m.basis)} · checked ${esc(m.checked)}${m.paired?" · paired with "+esc(m.paired):""}</small>
      ${m.note?`<p>${esc(m.note)}</p>`:""}</div></div>`)}
    <p class="fine">These references describe the term. They do not imply that a study measured every part of it.
      <a href="#vocabulary">About the terminology</a></p></section>`;
}
function vocabularyPage() {
  return `<div class="page narrow"><a class="return" href="#dictionary">${icon("left")} Dictionary</a>
    ${sectionHead("Identifiers and scope","About the terminology",
      "IKHIS definitions are written for interpreting human evidence. The linked identifiers locate related concepts in specialist vocabularies.")}
    ${summaryFields([["Concept","Names the intended biological concept."],["Broader category","Leaves out a distinction specified in the atlas."],
      ["Example","Names one case within the atlas concept."],["Related process or structure","Provides biological context without asserting equivalence."],
      ["Human protein","A reviewed human UniProtKB record."],["Encoding gene","The gene identified by its HGNC symbol and identifier in the protein record."],
      ["Ingredient","An active ingredient in RxNorm. The formulation, indication and regimen belong to the study."],
      ["Example protein or gene","One qualified pair within a broader group. The study may have measured several products at once."]])}
    <h2>Credits and release dates</h2>
    <p>Local interpretations and scope notes are separate from source labels. The terminology file records a release or record basis and the date checked for every link.</p>
    ${join(data.vocabularies,v=>{
      const mapped=terms.filter(t=>t.mappings.some(m=>m.identifier.startsWith(v.id+":")));
      const basis=mapped.flatMap(t=>t.mappings).find(m=>m.identifier.startsWith(v.id+":")).basis;
      return `<div class="source-guide">${ext(v.url,v.name)} · ${esc(basis)}
        <small><a href="#dictionary?vocabulary=${v.id}">${total(mapped.length,"term")} indexed ${icon("right")}</a></small></div>`;
    })}
    <p>${esc(edition.terminology)}</p>
    <p>Refer to the individual providers for terms of reuse, including ${ext("https://creativecommons.org/licenses/by/4.0/","CC BY 4.0")} where applicable.</p>
  </div>`;
}
