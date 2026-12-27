"use strict";

const data = JSON.parse(document.getElementById("data").textContent);
const {edition, families, entries, terms, observations, studies, history: inventory, plots} = data;
const byId = rows => new Map(rows.map(row => [row.id, row]));
const F = byId(families), Q = byId(entries), T = byId(terms), O = byId(observations);
const S = byId(studies), H = byId(inventory);
const main = document.querySelector("main");
const lookup = document.querySelector("#lookup");
const unique = a => [...new Set(a)];
const setFor = (rows, field) => unique(rows.map(r => r[field])).sort();
const relatedTo = o => entries.filter(q => q.observations.includes(o.id));
const members = q => q.observations.map(id => O.get(id));
const total = (n, name) => `${n} ${name}${n === 1 ? "" : "s"}`;
const esc = s => String(s ?? "").replace(/[&<>"']/g, c =>
  ({"&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;"})[c]);
const join = (rows, fn) => rows.map(fn).join("");
const routes = [["functions","Functions"],["host","HOST experiments"],["pathogen","PATHOGEN events"],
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
const sourceLabel = s => s.id.startsWith("NCT") ? s.author : `${s.author} · ${s.year}`;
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
  const max = p.label.endsWith("%") ? 100 : Math.max(...vals);
  return `<figure class="mini"><figcaption>${esc(p.label)}</figcaption>
    ${join(p.groups, (g,i) => `<div class="bar">
      <span>${esc(g)}</span><i aria-hidden="true"><i style="width:${100*vals[i]/max}%"></i></i><b>${esc(p.values[i])}</b>
    </div>`)}
    <a href="#o/${o.id}" aria-label="See source for ${esc(p.label)}">${esc(sourceLabel(S.get(o.source)))} ${icon("right")}</a></figure>`;
}

function side(q, arm) {
  const host = arm === "HOST";
  const rows = members(q).filter(o => o.arm === arm);
  const first = rows[0];
  return `<section class="arm ${arm}${!first ? " absent" : ""}">
    <div class="between">${role(arm)}<span class="fine">${host ? "Experimental" : "Clinical"}</span></div>
    <p>${esc(host ? q.host : q.clinical)}</p>
    ${first && plots[first.id] ? plot(first) : ""}
    ${first ? `<button class="anchor" data-jump="ev-${first.id}">${total(rows.length,"observation")} ${icon("down")}</button>`
              : '<span class="fine">Open question in this edition</span>'}
  </section>`;
}

function reader(q) {
  const family = F.get(q.family);
  const within = entries.filter(r => r.family === q.family);
  const pos = entries.indexOf(q);
  const prev = entries.at(pos-1), next = entries[(pos+1)%entries.length];
  const counts = f => entries.filter(r => r.family === f.id);
  const tabs = `<div class="family-nav"><h2 class="eyebrow">Function families</h2>
    ${join(families, f => `<a href="#q/${counts(f)[0].id}" ${f===family?'aria-current="true"':""}>
      <small>${f.id.slice(1)}</small><span>${esc(f.name)}</span><b>${counts(f).length}</b></a>
      ${f===family && within.length>1 ? `<div class="siblings">${join(within, r=>
        `<a href="#q/${r.id}" ${r===q?'aria-current="page"':""}>${esc(r.name)}</a>`)}</div>`:""}`)}
    <a class="all-q" href="#questions">All ${entries.length} questions ${icon("arrow")}</a></div>`;
  return `<div class="reader">
    <aside class="side-nav">${tabs}</aside>
    <article>
      <select aria-label="Choose question" class="mobile-families" data-switch>
        ${join(families, f => `<optgroup label="${f.id} · ${esc(f.name)}">${join(counts(f), r =>
          choice(r.id, f.id.slice(1)+" · "+r.name, q.id))}</optgroup>`)}
      </select>
      <div class="between lead"><div class="eyebrow">${family.id} &nbsp; / &nbsp; ${esc(family.name)}</div>
        <div class="stepper">
          <a aria-label="Previous question" title="${esc(prev.name)}" href="#q/${prev.id}">${icon("left")}</a>
          <span>${pos+1} / ${entries.length}</span>
          <a aria-label="Next question" title="${esc(next.name)}" href="#q/${next.id}">${icon("right")}</a>
        </div>
      </div>
      <h1>${esc(q.name)}</h1><p class="question">${esc(q.question)}</p>
      <div class="pair">${side(q,"HOST")}${side(q,"PATHOGEN")}</div>
      <section class="reading">
        <div class="read-head">${icon("join")}<h2>Reading the two arms</h2><span class="tag">${esc(q.link)}</span></div>
        <p>${esc(q.reading)}</p><p class="limit"><b>Limits</b> ${esc(q.boundary)}</p>
      </section>
      <div class="section-bar"><h2>Evidence</h2><button data-expand>Expand all</button></div>
      ${evidence(members(q))}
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

function sourceNote(s, access=s.access) {
  const ref = s.id.startsWith("NCT") ? s.id : "PMID "+s.id;
  const links = [ext(s.url,ref)];
  if (s.doi) links.push(ext("https://doi.org/"+s.doi,"DOI"));
  if (s.pmc) links.push(ext("https://pmc.ncbi.nlm.nih.gov/articles/"+s.pmc+"/","PMC"));
  if (s.reading && !s.reading.includes("pmc.ncbi.nlm.nih.gov")) links.push(ext(s.reading,"Reviewed copy"));
  return `<div class="reference"><span class="fine">${esc(s.journal)} · ${esc(access)}</span>
    <h3><a href="#source/${s.id}">${esc(s.title)}</a></h3>
    <div class="refs">${links.join("")}</div>
    ${s.notice ? `<p class="notice">${s.notice_url ? ext(s.notice_url,"Correction") : "Correction"} · ${esc(s.notice)}</p>`:""}</div>`;
}

function observation(o, standalone=false) {
  const src = S.get(o.source);
  const fields = [
    ["Population",o.population],["Design",o.design],["Compartment",o.compartment],
    ["Comparison",o.contrast],["Denominator",o.denominator],["Time window",o.window],
    ["Uncertainty",o.uncertainty],["Limits",o.qualification],["Location",o.locator]
  ];
  return `<div class="observation ${o.arm}">
    <div class="finding"><b>${esc(o.estimate)}</b>${standalone ? plot(o) : ""}</div>
    <dl>${join(fields, ([label,value])=>`<dt>${label}</dt><dd>${esc(value)}</dd>`)}</dl>
    ${sourceNote(src,o.access)}
    <div class="identifiers"><a href="#o/${o.id}">Record · ${o.id}</a>
    ${o.prior ? `<a href="#archive/${o.prior}">Prior record · ${o.prior}</a>` : ""}
    <span>Study · ${esc(o.study)}</span></div>
    ${chips(o.terms)}
    <div class="backlinks"><span>Read in</span> ${join(relatedTo(o), q =>
      `<a href="#q/${q.id}">${esc(q.name)} ${icon("arrow")}</a>`)}</div>
  </div>`;
}

function evidence(rows) {
  return `<div class="evidence">${join(rows, o => {
    const s = S.get(o.source);
    return `<details id="ev-${o.id}"><summary>
        ${role(o.arm)}
        <span class="summary-title">${esc(o.outcome)}<small>${esc(o.population)}</small></span>
        <span class="cite">${esc(sourceLabel(s))}<small>${esc(o.access)}</small></span>
        ${icon("plus")}</summary>${observation(o)}</details>`;
  })}</div>`;
}

function studyRow(s) {
  return `<a class="study-row" href="#source/${s.id}"><span>${esc(sourceLabel(s))}<small>${esc(s.journal)}</small></span>
    <strong>${esc(s.title)}<small>${esc(s.access)} · ${s.id}${s.notice ? " · Correction indexed" : ""}</small></strong>${icon("arrow")}</a>`;
}

function termPage(t) {
  const obs = observations.filter(o=>o.terms.includes(t.id));
  const qs = entries.filter(q=>q.terms.includes(t.id) || obs.some(o=>q.observations.includes(o.id)));
  const earlier = inventory.filter(h=>h.terms.includes(t.id));
  const children = terms.filter(x=>x.parent===t.id);
  const family = F.get(t.parent);
  return `<div class="page narrow">
    <a class="return" href="#dictionary">${icon("left")} Dictionary</a>
    ${sectionHead(t.type,t.label,t.definition)}
    ${t.apart ? `<p class="notice"><b>Keep distinct</b> ${esc(t.apart)}</p>`:""}
    <dl class="term-info">
      ${t.aliases.length?`<dt>Also indexed as</dt><dd>${esc(t.aliases.join(" · "))}</dd>`:""}
      ${t.wording?`<dt>Source wording</dt><dd>${esc(t.wording)}</dd>`:""}
      ${t.parent?`<dt>Broader concept</dt><dd>${family ? `<a href="#q/${entries.find(q=>q.family===family.id).id}">${esc(family.name)}</a>`:termChip(t.parent)}</dd>`:""}
      ${children.length?`<dt>Narrower terms</dt><dd>${chips(children.map(c=>c.id))}</dd>`:""}
      <dt>Record</dt><dd>${t.id} · ${esc(t.origin)}</dd>
    </dl>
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

const historyRow = h => rowLink("archive/"+h.id,h.id+" · "+h.measure,h.study+" · "+h.use);
function archivePage(h) {
  const current = observations.filter(o=>o.prior===h.id);
  return `<div class="page narrow"><a class="return" href="#inventory">${icon("left")} Earlier inventory</a>
    ${sectionHead("Prior record · "+h.id, h.measure, h.study)}
    <div class="notice">Earlier indexing only. ${current.length
       ? "See the linked observations below for this edition’s extraction."
       : "This record does not contribute an observation to this edition."}</div>
    <dl>${join([["Earlier use",h.use],["Unit",h.unit],["Scope",h.scope],["Location",h.locator],
          ["Amendment",h.amendment],["Qualification",h.limit]].filter(row=>row[1]),
          ([label,v])=>`<dt>${label}</dt><dd>${esc(v)}</dd>`)}</dl>
    ${ext(h.url,"Prior source")}<h2>Indexed terms</h2>${chips(h.terms)}
    ${current.length?`<h2>Current observations</h2>${evidence(current)}`:""}
  </div>`;
}

function coverage() {
  const counts = setFor(studies,"access").map(a=>[a, studies.filter(s=>s.access===a).length]);
  const mapped = new Set(observations.map(o=>o.prior).filter(Boolean));
  const qs = f => entries.filter(q=>q.family===f.id);
  const count = (rows,a) => rows.filter(o=>o.arm===a).length;
  const linked = new Set(observations.flatMap(o=>o.terms));
  return `<div class="page narrow">
    ${sectionHead("Edition "+edition.version+" · "+edition.date,"Coverage and limits",
      "This first collection samples all 12 function families. It is a research draft with selected studies and open questions. Independent clinical review is pending.")}
    <div class="metrics">${join([[entries,"Questions"],[observations,"Observations"],[studies,"Sources"],[terms,"Terms"]],
      ([v,label])=>`<div><b>${v.length}</b>${label}</div>`)}</div>
    <h2>Where each arm contributes</h2>
    <p>Counts below use distinct observations within each family. The same observation may inform several questions, so rows do not add up to the total. Each colored bar shows the composition of that row.</p>
    <div class="table-wrap"><table>
      <thead><tr><th scope="col">Family</th><th scope="col">Questions</th><th scope="col">HOST</th><th scope="col">Clinical</th><th scope="col">Context</th><th scope="col">Mix</th></tr></thead>
      <tbody>${join([...families,null], f=>{
        const q = f ? qs(f) : entries;
        const rows = unique(q.flatMap(members));
        const a = ["HOST","PATHOGEN","CONTEXT"].map(key=>count(rows,key));
        return `<tr><th scope="row">${f?`<a href="#q/${q[0].id}">${esc(f.name)}</a>`:"All unique"}</th>
          <td>${q.length}</td>${join(a,n=>`<td>${n}</td>`)}
          <td><div class="mix" aria-hidden="true">${join(a,n=>`<i style="flex:${n}"></i>`)}</div></td></tr>`;
      })}</tbody></table></div>
    <div class="legend">${join(["HOST","PATHOGEN","CONTEXT"],role)}</div>
    <h2>What links the observations?</h2>
    <p>A shared drug, disease or paper does not by itself establish a mechanism. The labels describe the main comparison in a question. Additional studies can have other designs.</p>
    ${join(Object.entries(edition.links),([kind,note])=>rowLink("questions?link="+encodeURIComponent(kind),
      kind+" · "+entries.filter(q=>q.link===kind).length,note))}
    <h2>Source access</h2>
    <p>Each source is a publication or a registry record. One trial can have several sources. Abstract-only readings may omit denominators, case definitions and timing.</p>
    ${join(counts,([a,n])=>rowLink("sources?access="+encodeURIComponent(a),a+" · "+n))}
    <h2>What is missing?</h2>
    <p>These examples are not a systematic sample of human immunity. Blood and selected clinical settings are prominent. Direct tissue measurements, childhood and later life, geography, exposure opportunity and individual follow-up remain uneven.</p>
    <p>${linked.size} of ${terms.length} terms have a direct observation in this edition. Older records include definition exercises, source corrections and measurements outside these questions. Their presence does not add clinical evidence.</p>
    ${rowLink("inventory?mapped=no","Earlier records without a direct crosswalk · "+(inventory.length-mapped.size))}
    ${rowLink("inventory","All earlier inventory records · "+inventory.length)}
    ${rowLink("context","Supporting context · "+count(observations,"CONTEXT"))}
    ${guidance()}
    <h2>Take the data with you</h2>
    <p>Download the full catalog with identifiers, terms, prior links, source locations and interpretations. The CSV contains one row per observation.</p>
    <div class="downloads"><button data-download="json">${icon("download")} Catalog JSON</button><button data-download="csv">${icon("download")} Observations CSV</button></div>
  </div>`;
}

// Search labels and aliases as words, including common Greek-letter spellings.
const fold = value => String(value).normalize("NFKD").toLowerCase()
  .replace(/\p{M}/gu,"").replace(/β/g," beta ").replace(/α/g," alpha ").replace(/γ/g," gamma ")
  .replace(/[^\p{Letter}\p{Number}]+/gu," ").trim();
const address = r => [r.url,r.id,r.author,r.journal,r.year,r.doi,r.pmc,r.title].join(" ");
const termIndex = keys => keys.flatMap(k=>[T.get(k).label,...T.get(k).aliases]).join(" ");
const includesWord = (text, word) => word.length<4 && /^[a-z]+$/.test(word)
  ? (" "+text+" ").includes(" "+word+" ") : text.includes(word);
const searchText = new Map();
for (const o of observations) {
  searchText.set(o,fold([o.id,o.study,o.setting,o.design,o.role,o.outcome,o.population,
    o.compartment,o.contrast,o.estimate,o.window,termIndex(o.terms),
    address(S.get(o.source)),...relatedTo(o).map(q=>q.name)].join(" ")));
}
for (const q of entries) searchText.set(q,fold([q.name,q.question,q.id,q.family,
  F.get(q.family).name,termIndex(q.terms),q.host,q.clinical,q.reading,q.boundary].join(" ")));
for (const t of terms) searchText.set(t,fold([t.label,t.id,t.type,t.definition,t.wording||"",...t.aliases].join(" ")));
for (const s of studies) searchText.set(s,fold(address(s)));
for (const h of inventory) searchText.set(h,fold([h.id,h.measure,h.scope,h.study,termIndex(h.terms)].join(" ")));
const hasPrior = new Set(observations.map(o=>o.prior).filter(Boolean));
const hasEvidence = new Set(observations.flatMap(o=>o.terms));
const familyOptions = families.map(f=>[f.id,f.name]);
const options = items => items.map(s=>[s,s]);

function browse(path) {
  const arm = path.toUpperCase();
  const shared = {
    questions: ["Function index","All questions","Choose a question by family or by the connection between the two arms.",
      entries,[["family","All families",familyOptions],["link","All relationships",options(Object.keys(edition.links))]]],
    dictionary: ["Definitions and distinctions","Dictionary","Find a term, its source wording and the observations that use it. Some definitions come from earlier work and have no current observation.",
      terms,[["type","All term types",options(setFor(terms,"type"))],
        ["current","All definitions",[["yes","With an observation"],["no","Without a direct observation"]]]]],
    sources: ["Publications and registries","Sources","Read a primary source or follow its observations back into the atlas. One study may have several reports.",
      [...studies].sort((a,b)=>sourceLabel(a).localeCompare(sourceLabel(b),"en")),
      [["access","All access levels",options(setFor(studies,"access"))],
       ["notice","All sources",[["yes","Correction indexed"]]]]],
    inventory: ["Earlier work","Prior inventory","Look up the earlier measurement labels, source locations and definition exercises. These links are excluded from the observation count.",
      inventory,[["use","All prior uses",options(setFor(inventory,"use"))],
        ["mapped","All records",[["yes","With a direct crosswalk"],["no","Without a direct crosswalk"]]]]],
    search: ["Whole atlas","Search","Search questions, observations, dictionary terms and sources. All processing stays in this file.",
      [...entries,...observations,...terms,...studies],[]]
  };
  if (shared[path]) return shared[path];
  const rows = observations.filter(o=>o.arm===arm);
  const text = {
    HOST:["Arm 01 · HOST","Human experiments","Look up an intervention, challenge, cell type or readout. Each record identifies what changed, where it was measured and when."],
    PATHOGEN:["Arm 02 · PATHOGEN","Clinical observations","Start with an infection, symptom, immune disorder or treatment. Distinguish detection from illness, complications and recovery."],
    CONTEXT:["Supporting evidence","Context","These records provide tissue, illness or design context outside the two primary comparisons."]
  };
  const topicOptions = types => terms.filter(t=>types.includes(t.type) &&
      rows.some(o=>o.terms.includes(t.id))).map(t=>[t.id,t.label]);
  const topic = arm==="PATHOGEN"
      ? ["event","Events and organisms",topicOptions(["clinical event","organism or syndrome"])]
      : ["site","Cells and tissues",topicOptions(["cell or cell state","tissue or compartment"])];
  return [...text[arm],rows,[["setting","All populations",options(setFor(rows,"setting"))],
    ["state","Conditions and interventions",topicOptions(["immune state","perturbation"])],
    topic,["role","All outcomes",options(setFor(rows,"role"))],["family","All families",familyOptions]]];
}

function renderListing(path,params) {
  const [kicker,title,description,rows,filters] = browse(path);
  const text = params.get("q") || "";
  const label = path==="search" ? "Search all records" : "Filter this list";
  const toolbar = `<div class="tools">
    <input id="filter" type="search" name="q" autocomplete="off" maxlength="150" value="${esc(text)}" aria-label="${label}" placeholder="${label}…">
    ${join(filters, ([field,caption,items])=>`<select name="${field}" aria-label="${caption}">
      ${choice("",caption,"")}${join(items,([key,value])=>choice(key,value,params.get(field)))}</select>`)}
    <button class="clear" data-reset>Clear</button></div>`;
  const navigation = path==="questions" ? '<a class="return" href="#functions">← Read by family</a>' : "";
  main.innerHTML = `<div class="page">
    ${navigation}${sectionHead(kicker,title,description)}${toolbar}
    ${path==="pathogen"?guidance():""}
    <div id="result-list"></div></div>`;
  const tools = main.querySelector(".tools");
  const results = main.querySelector("#result-list");
  const controls = [...tools.querySelectorAll("input,select")];
  function matches(row,field,val) {
    if (["site","event","state"].includes(field)) return row.terms.includes(val);
    if (field==="family" && row.arm) return relatedTo(row).some(q=>q.family===val);
    if (field==="mapped") return hasPrior.has(row.id)===(val==="yes");
    if (field==="current") return hasEvidence.has(row.id)===(val==="yes");
    if (field==="notice") return Boolean(row.notice);
    return row[field]===val;
  }
  function paint(update=true) {
    const settings = new URLSearchParams(controls.filter(c=>c.value).map(c=>[c.name,c.value]));
    const query = fold(settings.get("q") || "").split(" ").filter(Boolean);
    const found = rows.filter(row => query.every(word=>includesWord(searchText.get(row),word)) &&
      filters.every(([field])=>!settings.get(field)||matches(row,field,settings.get(field))));
    if (update) {
      if (path==="search") lookup.elements.q.value=controls[0].value;
      const url = "#"+path+(settings.size ? "?"+settings : "");
      try {window.history.replaceState(null,"",url);} catch { /* Isolated file viewers can restrict history. */ }
    }
    const drawn = {
      dictionary: items=>join(items,termRow), questions: items=>join(items,questionLink),
      sources: items=>join(items,studyRow), inventory: items=>join(items,historyRow)
    };
    let body = "";
    if (path==="search" && !query.length) {
      body = `<h2>Try a search</h2><div class="tokens">${join(["CVID","shingles","neutrophil","kidney transplant","plasmablast","IL-1β","malaria"],name=>
        `<a class="chip" href="#search?q=${encodeURIComponent(name)}">${esc(name)}</a>`)}</div>`;
    } else if (!found.length) {
      body = empty("No matches in this collection.","#"+path);
    } else if (path==="search") {
      const groups = [["Questions",Q,drawn.questions],["Observations",O,evidence],["Terms",T,drawn.dictionary],["Sources",S,drawn.sources]];
      body = join(groups,([name,idx,fn])=>{
        const matches = found.filter(o=>idx.get(o.id)===o);
        return matches.length ? `<h2>${name} · ${matches.length}</h2>${fn(matches)}`:"";
      });
    } else {
      body = (drawn[path]||evidence)(found);
    }
    const resultLabel = path==="search" && !query.length ? "Enter a term to search" : found.length+" of "+rows.length+" records";
    results.innerHTML = `<div class="section-bar"><span role="status" class="fine">${resultLabel}</span>
      ${found.length && !drawn[path] && path!=="search" ? '<button data-expand>Expand all</button>' : ""}</div>${body}`;
  }
  tools.addEventListener("input",()=>paint());
  tools.querySelector("[data-reset]").onclick=()=>{controls.forEach(c=>{c.value="";});paint();controls[0].focus();};
  paint(false);
}

function route(fragment=location.hash) {
  const [address,query] = fragment.slice(1).split("?");
  const [path="functions",key] = (address||"functions").split("/");
  const params = new URLSearchParams(query);
  const q = path==="functions" ? entries[0] : path==="q" && Q.get(key);
  const obs = path==="o" && O.get(key);
  const active = q ? "functions" : obs ? obs.arm.toLowerCase() :
    ({term:"dictionary",source:"sources",questions:"functions",archive:"coverage",inventory:"coverage",context:"coverage"})[path]||path;
  document.querySelector("#nav").innerHTML = join(routes,([id,name])=>
    `<a href="#${id}" ${active===id?'aria-current="page"':""}>${esc(name)}</a>`);
  lookup.elements.q.value = path==="search"?params.get("q")||"":"";
  if (q) main.innerHTML = reader(q);
  else if (path==="coverage") main.innerHTML = coverage();
  else if (path==="term" && T.has(key)) main.innerHTML = termPage(T.get(key));
  else if (path==="archive" && H.has(key)) main.innerHTML = archivePage(H.get(key));
  else if (obs) {
    main.innerHTML = `<div class="page narrow">
      <a class="return" href="#${obs.arm.toLowerCase()}">${icon("left")} ${armName[obs.arm]} index</a>
      ${sectionHead(obs.role+" · "+obs.id,obs.outcome)}${observation(obs,true)}</div>`;
  } else if (path==="source" && S.has(key)) {
    const s = S.get(key);
    const rows = observations.filter(o=>o.source===s.id);
    main.innerHTML = `<div class="page narrow">
      <a class="return" href="#sources">${icon("left")} Sources</a>
      ${sectionHead("Source record · "+s.id,sourceLabel(s))}${sourceNote(s)}
      <h2>${total(rows.length,"observation")}</h2>${evidence(rows)}
      <h2>Questions</h2>${join(unique(rows.flatMap(relatedTo)),questionLink)}</div>`;
  } else if (["questions","host","pathogen","dictionary","sources","context","inventory","search"].includes(path)) {
    renderListing(path,params);
  } else {
    main.innerHTML = '<div class="page"><h1>Record unavailable</h1><a href="#functions">Return to the atlas</a></div>';
  }
  document.title = (main.querySelector("h1")?.textContent || edition.title)+" · IKHIS";
  main.focus({preventScroll:true});
  window.scrollTo(0,0);
}

function download(format) {
  let body = JSON.stringify(data,null,2);
  if (format==="csv") {
    const fields = ["id","arm","study","source","design","role","setting","population","compartment",
      "contrast","outcome","denominator","window","estimate","uncertainty","qualification","locator",
      "terms","questions","access","url","prior"];
    const csv = value => '"'+String(value??"").replaceAll('"','""')+'"';
    const rows = observations.map(o=>{
      const s = S.get(o.source);
      const r = {...o, terms:o.terms.join(" "), questions:relatedTo(o).map(q=>q.id).join(" "), url:s.url};
      return fields.map(k=>csv(r[k])).join(",");
    });
    body = "\uFEFF"+[fields.join(","),...rows].join("\r\n");
  }
  const link = document.createElement("a");
  link.href=URL.createObjectURL(new Blob([body],{type:format==="csv"?"text/csv;charset=utf-8":"application/json"}));
  link.download="ikhis-"+edition.version+"."+format;
  link.click();
  setTimeout(()=>URL.revokeObjectURL(link.href),1000);
}

document.addEventListener("click",event=>{
  const button = event.target.closest("button");
  if (!button) return;
  if (button.dataset.jump) {
    const panel = document.getElementById(button.dataset.jump);
    panel.open = true;
    panel.querySelector("summary").focus({preventScroll:true});
    panel.scrollIntoView({block:"start"});
  } else if (button.hasAttribute("data-expand")) {
    const targets = [...main.querySelectorAll(".evidence details")];
    const open = targets.some(d=>!d.open);
    targets.forEach(d=>{d.open=open;});
    button.textContent = open?"Collapse all":"Expand all";
  } else if (button.dataset.download) download(button.dataset.download);
});
document.addEventListener("change",e=>{
  if (e.target.matches("[data-switch]")) location.hash="q/"+e.target.value;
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
    lookup.elements.q.focus();
    lookup.elements.q.select();
  }
});
window.addEventListener("hashchange",()=>route());
route();
