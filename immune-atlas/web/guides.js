// A schematic tissue section for orientation, independent of any patient or study.
function tissueGuide() {
  const cell = (x,y,r,angle,fill,ink,n) => `<g transform="translate(${x} ${y}) rotate(${angle})">
    <path d="M0 -24Q21 -24 23 -6T19 14Q10 26 -7 22T-23 4Q-27 -19 0 -24Z" fill="${fill}" stroke="${ink}" stroke-width="1.2" transform="scale(${r/24})"/>
    <g transform="scale(${r/24})" fill="${ink}">
      <path d="M-13 -6Q-5 -17 4 -8C7 -5 3 -1 10 2C18 8 7 18 0 12C-5 7 0 4 -8 3Q-18 4 -13 -6Z" opacity=".84"/>
      ${Array.from({length:n},(_,i)=>`<circle r="1.4" opacity=".58" cx="${16*Math.cos(i*2.4)}" cy="${16*Math.sin(i*2.4)}"/>`).join("")}
    </g></g>`;
  const epi = Array.from({length:15},(_,i)=>{
    const x=4+i*34, y=73+12*Math.sin(i/2.25);
    const stalks=Array.from({length:6},(_,j)=>`<path d="M${4+j*5} 2q-1 -8 ${5+j%3} -15" />`).join("");
    return `<g transform="translate(${x} ${y}) rotate(${8*Math.cos(i/2.25)})">
      <path d="M1 8Q0 0 7 0H25Q34 0 33 10L31 54Q28 65 17 62Q1 62 3 51Z"
        fill="${['#d9ebe0','#c2ded2','#d2e9dc','#e3efe3'][i%4]}" stroke="#559888"/>
      <ellipse cx="17" cy="${40+i%4}" rx="7.4" ry="11" fill="#6ca394" opacity=".85"/>
      <circle cx="15" cy="40" r="3.1" fill="#457e74"/>
      <g fill="none" stroke-width="1.25" stroke="#498a7a">${stalks}</g></g>`;
  }).join("");
  const antibodies = [[65,30,32],[191,38,172],[306,18,30],[360,45,65],[394,170,30],[440,213,-24],[19,201,70]];
  return `<figure class="tissue">
    <svg viewBox="0 0 510 268" role="img" aria-label="Conceptual cross-section of an airway, showing antibodies above ciliated cells and immune cells on the tissue side.">
      <defs><pattern id="threads" width="58" height="38" patternUnits="userSpaceOnUse" patternTransform="rotate(-8)">
        <path stroke="#a2bbaf" stroke-width=".85" d="M-2 20q15 -13 31 0T60 20"/>
        <circle fill="#b1bcaf" cx="9" cy="7" r="1.4"/><circle fill="#b1bcaf" cx="34" cy="33" r="1"/>
      </pattern></defs>
      <path d="M0 134q72 27 134 3t117 -2t120 -4t139 6V264H0Z" fill="url(#threads)" opacity=".75"/>
      <path d="M1 39q78 26 141 6T269 42T393 44T509 40" fill="none" stroke="#86b9b1" stroke-width="9" opacity=".33"/>
      <path d="M1 136q64 25 127 3T255 139T383 139T509 141" fill="none" stroke="#498a7a" stroke-width="2.8"/>
      ${epi}
      <g stroke="#b8663e" stroke-linecap="round" stroke-width="3.8" fill="none">${join(antibodies,([x,y,r])=>
        `<path d="M0 10V0L-8 -10M0 0L8 -10" transform="translate(${x} ${y}) rotate(${r})"/>`)}</g>
      ${cell(90,203,29,11,"#f9d2ad","#aa5b3e",11)}
      ${cell(231,181,23,36,"#c5dfdc","#3c7c77",7)}
      ${cell(312,228,29,-21,"#e1dee9","#776b93",13)}
      ${cell(465,171,16,130,"#f5ceb9","#ad5e43",6)}
      <path d="M143 232C192 231 182 194 200 190" stroke="#44847d" stroke-width="1.6" stroke-dasharray="3 5" fill="none"/>
      <path d="M193 186l9 4-4 8" stroke="#44847d" stroke-width="1.6" fill="none"/>
    </svg>
    <figcaption>Airway surface · schematic
      <a href="#q/ciliary-transport">Transport</a> <a href="#q/surface-antibodies">Local antibody</a>
      <a href="#tissues">All tissues</a>
    </figcaption></figure>`;
}

const chapterRows = f => entries.filter(r=>r.family===f.id);
const familyLink = f => rowLink("family/"+f.id,f.id.slice(1)+" · "+f.name,C.get(f.id).title);
const caseLink = r => rowLink("case/"+r.id,r.name,Q.get(r.entry).name+" · "+Q.get(r.entry).link);
const getObs = ids => ids.map(k=>O.get(k));
const getQuestions = rows => unique(rows.flatMap(relatedTo));
const studyTitle = k => sourceLabel(S.get(k));
const hasNotice = s => !!(s.notice || s.catalog_note);

function home() {
  return `<div class="home">
    <section class="intro"><div>
      <div class="eyebrow">Human immune atlas &nbsp; / &nbsp; Edition ${esc(edition.version)}</div>
      <h1>How human immunity works</h1>
      <p>Compare a measured immune response with a clinical outcome. Or start with an illness and trace the evidence back to the immune function in question.</p>
      <div class="intro-links">
        <a href="#host">${icon("HOST")} HOST measurements ${icon("arrow")}</a>
        <a href="#clinical">${icon("PATHOGEN")} Clinical examples ${icon("arrow")}</a>
      </div>
    </div>${tissueGuide()}</section>
    <div class="stats">${join([["questions",entries,"Questions"],["coverage",observations,"Observations"],
      ["dictionary",terms,"Dictionary terms"],["sources",studies,"Sources"]],([path,list,label])=>
      `<a href="#${path}"><b>${list.length}</b> ${label} ${icon("right")}</a>`)}</div>
    <section class="chapter-index">
      <div class="section-bar"><h2>${families.length} families of immune function</h2><a href="#questions">All questions ${icon("arrow")}</a></div>
      <div class="chapter-grid">${join(families,f=>`<a class="chapter-card" href="#family/${f.id}">
        <div class="between"><small>${f.id.slice(1)} &nbsp; / &nbsp; ${total(chapterRows(f).length,"question")}</small>${icon("arrow")}</div>
        <h3>${esc(f.name)}</h3><p>${esc(C.get(f.id).title)}</p></a>`)}</div>
    </section>
    <section class="begin"><div><h2>Start with a clinical observation</h2>
      ${join([clinical[0],clinical[1],clinical.at(-2)],caseLink)}
      <a class="anchor" href="#clinical">All ${clinical.length} clinical examples ${icon("arrow")}</a>
      <p><a href="#events">Browse ${eventTopics.length} clinical topics ${icon("arrow")}</a></p>
      <p><a href="#settings">Browse ${profiles.length} clinical settings ${icon("arrow")}</a></p>
      <p><a href="#interventions">Start with a treatment or vaccine ${icon("arrow")}</a></p>
      <p><a href="#disorders">Find immune disorders by IUIS group ${icon("arrow")}</a></p></div>
      <aside><h2>How to read an entry</h2>
        <p>Each question keeps the measured response, clinical observation and interpretation separate. Check who was measured, when and against what comparison.</p>
        <p>In ${entries.filter(q=>q.link==="Individual follow-up").length} questions, individual follow-up is the main comparison. <a href="#followup">Trace measurement and follow-up</a> to see who contributed to each result and where the sequence remains unclear.</p>
        <p><a href="#synthesis">Read ${synthesis.length} worked comparisons ${icon("arrow")}</a></p>
        <a class="anchor" href="#coverage">Coverage, limitations and downloads ${icon("arrow")}</a></aside>
    </section></div>`;
}

function familyNavigation(family, current) {
  return `<aside class="side-nav"><div class="family-nav"><h2 class="eyebrow">Function families</h2>
    ${join(families, f => `<a href="#family/${f.id}" ${f===family?'aria-current="true"':""}>
      <small>${f.id.slice(1)}</small><span>${esc(f.name)}</span><b>${chapterRows(f).length}</b></a>
      ${f===family && current ? `<div class="siblings">${join(chapterRows(f),r=>
        `<a href="#q/${r.id}" ${r===current?'aria-current="page"':""}>${esc(r.name)}</a>`)}</div>`:""}`)}
    <a class="all-q" href="#questions">All ${entries.length} questions ${icon("arrow")}</a></div></aside>`;
}

function sourcesInline(ids) {
  return `<div class="inline-cites">${join(getObs(ids),o=>
    `<a href="#o/${o.id}" class="${o.arm}" title="${esc(o.outcome)}">
      ${icon(o.arm)} <span>${esc(o.outcome)}<small>${esc(studyTitle(o.source))} · ${esc(o.access)}${S.get(o.source).pending_correction?" · Correction scope unresolved":""}</small></span>${icon("right")}</a>`)}</div>`;
}
function familyPage(f) {
  const chapter = C.get(f.id), qs = chapterRows(f), rows = inFamily(f.id);
  const next = families[(families.indexOf(f)+1)%families.length];
  const counts = a => rows.filter(o=>o.arm===a).length;
  return `<div class="reader">${familyNavigation(f)}
    <article class="chapter">
      <a class="return" href="#functions">${icon("left")} Function families</a>
      <div class="chapter-intro">
        <div class="eyebrow">${f.id} &nbsp; / &nbsp; ${esc(f.name)}</div>
        <h1>${esc(chapter.title)}</h1><p class="question">${esc(chapter.lead)}</p>
        ${immuneMap.backlink(f.id)}
        <div class="shortcuts">
          <a class="anchor" href="#network/experiments?family=${f.id}">Experiments ${icon("arrow")}</a>
          <button class="anchor" data-scroll="family-questions">${total(qs.length,"question")} ${icon("down")}</button>
          ${join(["HOST","PATHOGEN","CONTEXT"],a=>`<a href="#${a.toLowerCase()}?family=${f.id}" class="${a}">${counts(a)} ${armName[a]}</a>`)}
        </div>
      </div>
      ${join(chapter.sections,(s,i)=>`<section class="passage">
        <div><div class="eyebrow">${f.id.slice(1)}.0${i+1}</div>
          <h2>${esc(s.heading)}</h2><p>${esc(s.text)}</p>${sourceLimit(s)}
          ${s.anatomy?`<a class="anchor" href="#tissues/${f.id}">Tissue guide · ${esc(s.anatomy.place)} ${icon("arrow")}</a>`:""}</div>
        <div><h3>Evidence</h3>${sourcesInline(s.observations)}</div></section>`)}
      ${workedLink(Synthesis.get(f.id))}
      <div class="open"><div class="eyebrow">Open question</div><p>${esc(chapter.open)}</p></div>
      <section id="family-questions" tabindex="-1"><h2>Questions in ${esc(f.name.toLowerCase())}</h2>
        <p>${esc(f.capability)}. Distinguish ${esc(f.distinction.toLowerCase())}.</p>
        ${join(qs,q=>rowLink("q/"+q.id,q.question,q.name+" · "+q.link))}</section>
      <section class="after"><h2>Capabilities in the dictionary</h2>
        ${join(f.branches,b=>`<h3>${esc(b.title)}</h3><p>${esc(b.reading)}</p>${chips(b.functions)}`)}</section>
      <section class="after"><h2>Across families</h2>
        ${questionLink(Q.get(chapter.across))}${familyLink(next)}</section>
    </article></div>`;
}

function clinicalPage() {
  return `<div class="page">
    ${sectionHead("Arm 02 · PATHOGEN","Start with a clinical event",
      "Who could experience the event? What counted as a case? Follow each example from the clinical denominator back to a host measurement.")}
    ${topicOverview()}
    <p><a href="#settings">Browse study populations ${icon("arrow")}</a> ·
      <a href="#disorders">Immune disorders by IUIS group ${icon("arrow")}</a></p>
    <a class="call" href="#pathogen">Explore all ${observations.filter(o=>o.arm==="PATHOGEN").length} clinical observations ${icon("arrow")}</a>
    <div class="cases">${join(clinical,caseLink)}</div>
    ${guidance()}
    <section class="after"><h2>Expert references</h2>${referenceGuide()}</section></div>`;
}
function casePage(r) {
  const q=Q.get(r.entry), rows=getObs(r.observations);
  return `<div class="page narrow case">
    <a class="return" href="#clinical">${icon("left")} Clinical examples</a>
    ${sectionHead("Clinical reading · "+F.get(q.family).name,r.name,r.start)}
    ${join(["PATHOGEN","CONTEXT","HOST"],a=>{
      const subset=rows.filter(o=>o.arm===a);
      const label={PATHOGEN:"What was counted?",CONTEXT:"What else was recorded?",HOST:"What was measured?"}[a];
      return subset.length ? `<section class="case-section ${a}">
        ${role(a)}<h2>${label}</h2>${evidence(subset)}</section>`:"";
    })}
    <div class="open"><div class="eyebrow">What connects the observations?</div><p>${esc(r.reading)}</p></div>
    ${questionLink(q)}${familyLink(F.get(q.family))}${rowLink("pathogen","All clinical observations")}
  </div>`;
}

function referenceGuide() {
  return join(edition.references,r=>`<div class="source-guide">${ext(r.url,r.title)}
    <small>${esc(r.date)}</small><p>${esc(r.role)}</p></div>`);
}

const tissuePanels=chapters.map(ch=>({family:F.get(ch.id), ...ch.sections.find(s=>s.anatomy)}));
const tissueLink=p=>rowLink("tissues/"+p.family.id,p.anatomy.place,p.family.name+" · "+p.heading);

function tissuePage(key) {
  if (!key) {
    const names = group => terms.filter(t=>t.type===group).map(t=>t.id);
    return `<div class="page tissue-index">
      <a class="return" href="#functions">${icon("left")} Function families</a>
      ${sectionHead("Anatomy","Cells and tissues",
        "Where was the sample taken? Follow a tissue into a human study, check the number of donors and see how the measurement relates to immune function.")}
      <div class="shortcuts">
        <button class="anchor" data-scroll="all-sites">All tissues ${icon("down")}</button>
        <button class="anchor" data-scroll="all-cells">All cell types ${icon("down")}</button>
      </div>
      <div class="cases">${join(tissuePanels,tissueLink)}</div>
      <section id="all-sites" tabindex="-1"><h2>Tissues and compartments</h2>
        <p>Follow a term to its definition, questions and observations. A site may describe a sample, an assay or the location of an illness.</p>
        ${chips(names("tissue or compartment"))}</section>
      <section id="all-cells" tabindex="-1"><h2>Cells and cell states</h2>
        <p>Check how the authors identified the cells before comparing studies.</p>
        ${chips(names("cell or cell state"))}</section></div>`;
  }
  const p=tissuePanels.find(s=>s.family.id===key), a=p.anatomy;
  const q=Q.get(a.question), records=getObs(p.observations);
  const next=tissuePanels[(tissuePanels.indexOf(p)+1)%tissuePanels.length];
  return `<div class="page narrow tissue-index">
    <a class="return" href="#tissues">${icon("left")} Cells and tissues</a>
    ${sectionHead("Tissue guide · "+p.family.name,a.place,p.heading)}
    <p>${esc(p.text)}</p>
    <p class="notice">${esc(a.limit)}</p>
    <h2>Who contributed?</h2>
    ${join(records,o=>`<article class="specimen">
      <div class="between">${role(o.arm)} <small>${esc(studyTitle(o.source))}</small></div>
      <h3><a href="#o/${o.id}">${esc(o.outcome)} ${icon("arrow")}</a></h3>
      <p>${esc(o.population)}</p>
      <p><b>Sample</b> · ${esc(o.denominator)}</p>
      <p><b>Comparison</b> · ${esc(o.contrast)}</p>
      <p class="fine">${esc(o.compartment)} · ${esc(o.access)}</p>
    </article>`)}
    <section><h2>Terms in this reading</h2>${chips(a.terms)}</section>
    <section><h2>Continue reading</h2>
      ${rowLink("q/"+q.id,q.question,q.name+" · "+q.link)}
      ${familyLink(p.family)}${rowLink("tissues/"+next.family.id,next.anatomy.place,"Next tissue reading · "+next.family.name)}
    </section></div>`;
}

const workedLink = r => rowLink("synthesis/"+r.id,r.title,"Worked comparison · "+F.get(r.id).name);
function synthesisPage(r) {
  if(!r) return `<div class="page narrow">
    <a class="return" href="#functions">${icon("left")} Function families</a>
    ${sectionHead("Reading both arms",synthesis.length+" worked comparisons","What does each result tell us? Each family follows one claim through the people measured, the clinical outcomes and the strongest alternative explanations.")}
    <div class="guide"><b>Different questions</b> The studies differ in a way that matters to the conclusion, such as the timing or the group followed.
      <p><b>Dependent</b> The comparisons use some of the same participants or observations. These retrospective readings describe the selected contrasts. Formal pairwise assessment under the triangulation protocol remains open.</p></div>
    ${join(synthesis,s=>rowLink("synthesis/"+s.id,s.question,s.id+" · "+F.get(s.id).name+" · "+s.judgment))}
  </div>`;
  const f=F.get(r.id), next=synthesis[(synthesis.indexOf(r)+1)%synthesis.length];
  return `<div class="page narrow worked">
    <a class="return" href="#synthesis">${icon("left")} ${synthesis.length} worked comparisons</a>
    ${sectionHead(r.id+" · "+f.name,r.title,r.question)}
    <section class="open"><div class="eyebrow">What the evidence supports</div><p>${esc(r.answer)}</p></section>
    <div class="pair">${join([["HOST",r.host],["PATHOGEN",r.clinical]],([arm,value])=>
      `<section class="arm ${arm}">${role(arm)}<p>${esc(value)}</p></section>`)}</div>
    <h2>${esc(r.judgment)}</h2><p>${esc(r.comparison)}</p>
    <h2>Other explanations</h2><p>${esc(r.bias)}</p>
    <h2>What survives removal?</h2><p>${esc(r.without)}</p>
    <h2>What would change the reading?</h2><p>${esc(r.change)}</p>
    <h2>Timing and follow-up</h2>
    ${join(r.followup.map(k=>Followup.get(k)),v=>rowLink("followup/"+v.id,v.name,v.timing))}
    <h2>Check the observations</h2>${sourcesInline(r.observations)}
    <h2>Read in context</h2>${questionLink(Q.get(r.entry))}${familyLink(f)}
    ${rowLink("synthesis/"+next.id,next.title,"Next comparison · "+F.get(next.id).name)}
  </div>`;
}
