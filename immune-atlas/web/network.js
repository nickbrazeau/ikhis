// The graph and study reader share canonical identifiers. A mention in a
// shared question must never generate a new biological interaction.
const immuneMap = (() => {
  const net=data.network, evidence=hostEvidence;
  const regions=byId(net.regions), nodes=byId(net.nodes), refs=byId(net.reading);
  const edgeKey=e=>e.source+"~"+e.target;
  const edges=new Map(net.links.map(e=>[edgeKey(e),e]));
  const touching=grouped(net.links,e=>[e.source,e.target]);
  const questions=grouped(entries,q=>[q.family]);
  // Study tags are an index. Keep them separate from the authored claim and
  // from the study pair chosen to illustrate the parent question.
  function recordsFor(e,qs){
    const covers=(o,k)=>o.terms.includes(k);
    const related=unique(qs.flatMap(members)).filter(o=>covers(o,e.source)||covers(o,e.target));
    const together=(results.get(e.source)||[]).filter(o=>covers(o,e.target));
    return {
      both:unique([...related.filter(o=>together.includes(o)),...together]),
      one:related.filter(o=>!together.includes(o))
    };
  }
  const listed=grouped(entries,q=>q.terms);
  const results=grouped(observations,o=>o.terms);
  const examples=grouped(net.links,e=>e.reading.filter(k=>k.startsWith("@")).map(k=>k.slice(1)));
  const netName=k=>nodes.get(k)?.name || T.get(k)?.label || regions.get(k)?.title;
  const keysOf=q=>q.terms.filter(k=>nodes.has(k));
  const related=k=>unique([...(listed.get(k)||[]),...(results.get(k)||[]).flatMap(relatedTo)]);
  const nameOf=k=>netName(k) || "";
  const homeOf=k=>nodes.get(k)?.family;
  const familyOf=q=>keysOf(q).find(k=>homeOf(k)===q.family && k.startsWith("fn.")) || keysOf(q).find(k=>k.startsWith("fn."));
  const familyTitle=r=>esc(r.title);
  const byRegion=grouped(net.nodes,n=>[n.family]);
  const arrow=evidence.arrow;
  const types={action:"Action",restraint:"Restraint",context:"Structure or context",observation:"Study comparison"};
  const $=s=>main.querySelector(s);
  const all=s=>[...main.querySelectorAll(s)];
  const color=id=>"#"+regions.get(id).color;
  const href=k=>"#network"+(k?"/"+k:"");
  function valid(k) {
    k=k.split("?")[0];
    if(k==="experiments"||k==="cytokines"||k==="cells")return true;
    if(k.startsWith("experiment/"))return evidence.X.has(k.slice(11));
    if(k.startsWith("path/")){
      const parts=k.split("/"), p=walks.get(parts[1]);
      return !!p && (parts.length===2 || parts.length===3 && p.points.slice(1).some((_,i)=>String(i+1)===parts[2]));
    }
    return !k || ["full","guide","paths"].includes(k) || regions.has(k) || (k.startsWith("region/") && regions.has(k.slice(7))) || T.has(k) || edges.has(k) ||
      (k.startsWith("q/") && Q.has(k.slice(2))) || (k.startsWith("o/") && O.has(k.slice(2))) ||
      (k.startsWith("s/") && S.has(k.slice(2)));
  }
  const backlink=k=>`<a class="back-map" href="${href(k)}">${icon("join")} View in the network ${icon("arrow")}</a>`;
  const go=k=>{ if(location.hash===href(k)) route(); else location.hash=href(k); };
  const linked=(k,text,cls="")=>`<a class="${cls}" href="${href(k)}">${esc(text)}</a>`;
  const dot=k=>`<i class="map-dot" style="--dot:${color(k)}"></i>`;
  const chip=k=>`<a class="map-chip" href="${href(k)}">${homeOf(k)?dot(homeOf(k)):""}${esc(netName(k))}</a>`;
  const cloud=ks=>`<div class="map-cloud">${join(ks,chip)}</div>`;
  const heading=(title,n="")=>`<h3>${esc(title)}${n!==""?`<span>${n}</span>`:""}</h3>`;
  const detailLink=(key,label)=>`<a class="map-open-record" href="#${key}">${esc(label)} ${icon("arrow")}</a>`;
  const qLink=q=>`<a class="map-line" href="${href("q/"+q.id)}"><span>${esc(q.name)}<small>${familyTitle(regions.get(q.family))} · ${esc(q.focus.relation)}</small></span>${icon("right")}</a>`;
  const oLink=o=>`<a class="map-line" href="${href("o/"+o.id)}"><span>${esc(o.outcome)}<small>${armName[o.arm]} · ${esc(sourceLabel(S.get(o.source)))} · ${esc(o.access)}</small></span>${icon("right")}</a>`;
  const edgeLabel=e=>[netName(e.source),e.verb,netName(e.target)].join(" ");
  function edgeLink(e){
    return `<a class="map-line map-relation" href="${href(edgeKey(e))}">
      <span>${esc(netName(e.source))} <em>${esc(e.verb)} <b aria-label="${types[e.kind]}">${arrow[e.kind]}</b></em> ${esc(netName(e.target))} ${evidence.badge(e)}</span>${icon("right")}</a>`;
  }
  function limited(rows,item,count=5,unit="more"){
    return join(rows.slice(0,count),item)+(rows.length>count?
      `<details class="map-more"><summary>${rows.length-count} ${esc(unit)}</summary>${join(rows.slice(count),item)}</details>`:"");
  }
  const studyList=qs=>qs.length ? heading("Human comparisons",qs.length)+limited(qs,qLink) : "";
  const tagList=rows=>rows.length ? heading("Tagged results",rows.length)+limited(rows,oLink,4) : "";
  function branchGuide(f){
    return join(f.branches,branch=>`<section class="map-function-group">
      <h4>${esc(branch.title)}</h4><p>${esc(branch.reading)}</p>
      ${cloud(branch.functions)}</section>`);
  }
  function functionSupport(k){
    const hits=data.function_coverage[k];
    if(!hits)return "";
    const {varied,response,other,related}=hits;
    const text=varied+response ? total(varied+response,"connected link")+" with a varied input or measured response in a controlled comparison. Check which endpoint was measured." :
      other ? "A connected link has a varied input or measured response under another design. No controlled comparison marks these links." :
        related ? "Related measurements only. The experiments do not directly test this function." :
        "No experiment is mapped to the links for this function yet.";
    return `<p class="map-note map-support">${esc(text)}</p>`;
  }
  function regionPanel(id){
    const f=F.get(id), r=regions.get(id), qs=questions.get(id), ns=byRegion.get(id);
    const across=net.links.filter(e=>(homeOf(e.source)===id)!==(homeOf(e.target)===id));
    return `<p class="map-intro">${esc(f.capability)}.</p>
      ${cellView.entry(id)}${cytokineView.entry(id)}
      ${detailLink("network/experiments?family="+id,"Explore experiments in this family")}
      ${evidence.forFamily(id)}
      ${heading("Follow a path")}${walkLink(walks.get(id))}
      ${heading("Start with a human comparison")}${qLink(Q.get(r.example))}
      ${heading("Functions",f.branches.flatMap(b=>b.functions).length)}${branchGuide(f)}
      ${heading("Between families",across.length)}${limited(across,edgeLink,4)}
      ${heading("Other concepts")}${cloud(ns.filter(n=>!n.id.startsWith("fn.")).map(n=>n.id))}
      ${studyList(qs)}${detailLink("family/"+id,"Read the full chapter")}`;
  }
  function termPanel(k){
    const t=T.get(k), near=touching.get(k)||[], rows=results.get(k)||[], qs=related(k);
    return `<p class="map-intro">${esc(t.definition)}</p>
      ${!nodes.has(k)?`<p class="map-note">${qs.length?"This term appears in study records. On the full map, the highlights show the functions indexed in those questions.":"This dictionary entry has no study result in this edition."}</p>`:""}
      ${t.apart?`<p class="map-note">${esc(t.apart)}</p>`:""}
      ${cellView.entry(k)}${cytokineView.entry(k)}
      ${retirementNote(t)}${functionSupport(k)}${functionReading(t,true)}
      ${evidence.links(evidence.forTerm(k),"Experiments on these links",2)}
      ${near.length?heading("Connections",near.length)+join(near,edgeLink):""}
      ${studyList(qs)}${tagList(rows)}
      ${detailLink("term/"+k,"Open dictionary entry")}`;
  }
  function edgePanel(e,step=""){
    const reading=e.reading.filter(k=>!k.startsWith("@")).map(k=>refs.get(k));
    const qs=e.reading.filter(k=>k.startsWith("@")).map(k=>Q.get(k.slice(1)));
    const {both,one}=recordsFor(e,qs);
    return `<div class="map-subject">${chip(e.source)}
        <div><span aria-hidden="true">${arrow[e.kind]}</span> ${esc(e.verb)}</div>
        ${chip(e.target)}</div>
      <p class="map-intro">${esc(e.explanation)}</p>
      ${cellView.onMap(edgeKey(e))}
      ${cytokineView.edge(e)}
      ${evidence.forEdge(e,step)}
      ${reading.length?heading("Background reading")+join(reading,r=>`<p class="map-citation">${ext(r.url,r.topic)}<small>${esc(r.accession)}</small></p>`):""}
      ${both.length?heading("Results tagged with both concepts",both.length)+
        `<p class="map-note">The same record mentions both concepts. That alone does not test the relationship.</p>`+limited(both,oLink,3):""}
      ${one.length?heading("Results tagged with one concept",one.length)+limited(one,oLink,3):""}
      ${qs.length?heading("Related human comparisons",qs.length)+`<p class="map-note">Each question pairs a host measurement with a clinical finding. Its featured results may address a different part of the question.</p>`+join(qs,qLink):""}
      ${heading("Explore further")}${join([e.source,e.target],k=>`<a class="map-line" href="${href(k)}"><span>${esc(T.get(k).label)}<small>${esc(T.get(k).definition)}</small></span>${icon("right")}</a>`)}`;
  }

  const walks=byId(net.paths);
  const segments=p=>p.points.slice(1).map((b,i)=>edges.get(p.points[i]+"~"+b));
  const walkLink=p=>`<a class="map-line" href="${href("path/"+p.id)}"><span>${esc(p.title)}
    <small>${dot(p.id)}${familyTitle(regions.get(p.id))} · ${segments(p).filter(evidence.controlled).length} of ${p.points.length-1} steps with controls</small></span>${icon("right")}</a>`;
  function pathIndex(){
    const steps=evidence.pathEdges, withInput=steps.filter(e=>evidence.controlled(e)==="Input varied");
    const withResponse=steps.filter(e=>evidence.controlled(e)==="Response measured");
    const remaining=steps.filter(e=>!evidence.controlled(e));
    return `<p class="map-intro">Follow a path to compare two results on one link. Select a step to see the evidence behind it.</p>
      <p class="map-note">Across ${steps.length} distinct links, controlled studies varied an input on ${withInput.length} and measured a response on ${withResponse.length} more. Shared steps count once.</p>
      ${remaining.length?`<details class="map-more"><summary>${remaining.length} steps without a controlled input or response</summary>
        ${join(remaining,e=>`<a class="map-line" href="${href(edgeKey(e))}"><span>${esc(edgeLabel(e))}<small>${evidence.stepLabel(e)}</small></span>${icon("right")}</a>`)}
      </details>`:`<a class="ex-open" href="#network/experiments?review=steps">Review the previously open steps ${icon("arrow")}</a>`}
      ${join(net.regions,r=>walkLink(walks.get(r.id)))}
      <p class="map-note">Each path is a reading guide. It cannot establish the combined effect of several steps in a person.</p>`;
  }
  function pathSelection(k){
    const [,id,step]=k.split("/"),p=walks.get(id),r=regions.get(id);
    const seq=segments(p), e=seq[Number(step)-1], view=e?[e]:seq;
    const jump="path/"+id;
    const tabs=`<div class="map-steps">
      <a href="${href(jump)}" ${!e?'aria-current="step"':""}>Whole path</a>
      ${join(seq,(s,i)=>`<a href="${href(jump+"/"+(i+1))}" title="${esc(edgeLabel(s))}" aria-label="Step ${i+1} · ${esc(edgeLabel(s))}" ${s===e?'aria-current="step"':""}>${i+1}</a>`)}</div>`;
    const content=`<p class="map-intro">${esc(p.reading)}</p>
      <ol class="map-sequence">${join(seq,(s,i)=>`<li><a href="${href(jump+"/"+(i+1))}">
        <b>${i+1}</b><span>${esc(netName(s.source))} <em>${esc(s.verb)} ${arrow[s.kind]}</em> ${esc(netName(s.target))} ${evidence.stepBadge(s)}</span>${icon("right")}</a></li>`)}</ol>
      ${evidence.exampleLink(p)}
      <p class="map-note">With control means the input or response was compared against a paired or parallel control or an assigned group. Other designs include changes over time. A related result alone cannot test the step.</p>
      ${detailLink("network/experiments?family="+id,"See the family’s experiments")}
      ${heading("A related human comparison")}${qLink(Q.get(r.example))}
      <p class="map-note">The comparison addresses part of this path. It does not test every step together.</p>`;
    return {title:p.title,kind:e?"Step "+step+" of "+seq.length:"Reading path",family:id,anchor:"",origin:"",
      points:e?[e.source,e.target]:p.points,lines:view.map(edgeKey),
      body:tabs+(e?edgePanel(e,id+"/"+step):content)+detailLink("network/paths","All "+walks.size+" paths")};
  }

  function resultPanel(o) {
    const s=S.get(o.source);
    return `<p class="map-intro">${esc(o.estimate)}</p>
      <p class="map-note">${esc(o.uncertainty)}</p>
      ${cytokineView.entry(o.screen)}
      <dl class="map-result">${join([["Comparison",o.contrast],["Population",o.population],
        ["Denominator",o.denominator],["Timing",o.window],["Limit",o.qualification],["Later check",o.corroboration]],([k,v])=>
          v?`<dt>${k}</dt><dd>${esc(v)}</dd>`:"")}</dl>
      ${evidence.links(evidence.forRecords([o]),"Experimental comparison")}
      ${heading("Reported in")}
      ${linked("s/"+s.id,sourceLabel(s)+" · "+o.access)}
      <p class="map-note">${esc(o.locator)}</p>${sourceNote(s,o.access,o.id)}
      ${detailLink("o/"+o.id,"Read the complete record")}
      ${heading("Indexed concepts")}${cloud(o.terms)}
      ${studyList(relatedTo(o))}`;
  }
  function sourcePanel(s){
    const rows=observationsBySource.get(s.id);
    return `${sourceNote(s)}${cytokineView.entry(s.id)}
      ${detailLink("source/"+s.id,"Read the source record")}
      ${evidence.links(evidence.forRecords(rows),"Experiments in this report")}
      ${heading("Study results",rows.length)}${limited(rows,oLink,10)}`;
  }
  function armNode(o) {
    const s=S.get(o.source);
    return `<a class="branch branch-${o.arm}" href="${href("o/"+o.id)}">
      ${role(o.arm)}
      <strong>${esc(o.outcome)}</strong>
      <small>${esc(sourceLabel(s))} · ${esc(o.access)}</small></a>`;
  }
  function questionPanel(q){
    const r=q.focus, a=O.get(r.host), b=O.get(r.clinical);
    const others=members(q).filter(o=>o!==a&&o!==b);
    return `<p class="map-intro">${esc(q.question)}</p>
      ${questionContext(q,true)}
      <div class="map-branch">
        ${chip(familyOf(q))}
        <div class="map-fork">${armNode(a)}${armNode(b)}</div>
      </div>
      <div class="map-comparison">
        <strong>${esc(r.relation)}</strong>
        <p>${esc(r.reading)}</p>
        ${r.trace?detailLink("followup/"+r.trace,"Check the timing"):""}
      </div>
      ${join(r.corrections,k=>`<p class="map-alert">${linked("s/"+k,"Check the correction for "+sourceLabel(S.get(k)))}</p>`)}
      ${sourceLimit(q)}
      ${detailLink("compare/"+a.id+","+b.id,"Compare the two measurements")}
      <p class="map-note">${esc(q.boundary)}</p>
      ${evidence.links(evidence.forQuestion(q),"Related HOST comparisons")}
      ${examples.has(q.id)?heading("Related map links")+join(examples.get(q.id),edgeLink):""}
      ${heading("Concepts in this question")}${cloud(q.terms)}
      ${others.length?heading("More results",others.length)+limited(others,oLink):""}
      ${detailLink("q/"+q.id,"Read the full question")}`;
  }
  function guide(){
    return `<p class="map-intro">Select a family, then a connection to see what it means. Each line describes one relationship. Following several arrows does not establish a clinical effect.</p>
      ${heading("Reading the diagram")}<div class="map-kinds">${legend()}</div>
      <p>Color identifies a concept’s home family. A filled label marks a function. The other symbols identify cells, molecules and tissues.</p>
      <p>${linked("paths","Follow one path per family")} to check which steps have controls. Each path includes a question about two results. Choose Compare results on any link with several readings to view them side by side.</p>
      ${heading("Experiments on the chart")}
      <p>${linked("experiments","Explore human experiments")} by family, setting, comparison and endpoint. Each marker identifies the most specific comparison available for a link.</p>
      <p>${linked("cells?view=links","Review cell and function links")} to find comparisons with and without controls, count reports and check for shared studies.</p>
      ${Object.values(data.experimental_review.links).some(row=>row.open_question)?
        detailLink("network/experiments?review=other","Which arrows still lack a controlled comparison?"):""}
      ${evidence.note}
      ${heading("Two kinds of human evidence")}
      <p>${role("HOST")} Human studies measure responses such as changes in cell counts or antibody levels. Some assign an intervention. Others observe a response over time.</p>
      <p>${role("PATHOGEN")} Clinical studies record illness or infection outcomes in people with altered immunity. The groups and timing can differ between the two measurements.</p>
      <p>Background reading explains the biology. Individual studies have their own populations, measurements and limits.</p>
      ${heading("Getting around")}
      <p>Drag to move. Scroll, pinch or use + and − to zoom. The arrow keys pan the drawing. Press / to search, Home for the overview and Escape to close a selection.</p>
      ${heading("Browse a family")}${join(net.regions,r=>`<a class="map-line" href="${href(r.id)}"><span>${dot(r.id)}${familyTitle(r)}</span>${icon("right")}</a>`)}
      <p class="map-note">Evidence edition ${esc(edition.version)} · ${esc(edition.date)}. Selected relationships. Independent clinical review pending.</p>
      ${detailLink("coverage","Sources and limitations")}`;
  }

  // Search the same records as the reader. Prefer a named concept or a
  // specific result over a match buried in a long paper description.
  const index=[];
  function add(key,label,category,record,aliases=[]){
    const names=[label,...aliases].map(fold);
    index.push({key,label,category,names,text:names.join(" ")+" "+(searchText.get(record)||"")});
  }
  for(const r of net.regions) {
    const f=F.get(r.id), prior=["F04","F13"].includes(r.id)?["Coordination"]:[];
    add(r.id,r.title,"Family",r,[r.id,f.name,r.examples,...prior,...f.branches.map(b=>b.title)]);
    index.at(-1).text+=" "+fold([f.capability,f.examples,...f.branches.map(b=>b.reading)].join(" "));
  }
  for(const t of [...terms].sort((a,b)=>Number(nodes.has(b.id))-Number(nodes.has(a.id)))){
    const aliases=[netName(t.id),...termWords(t)];
    const plurals=t.type==="cell or cell state"?aliases.filter(a=>!a.endsWith("s") && a.length>4).map(a=>a+"s"):[];
    add(t.id,netName(t.id),t.type,t,[t.id,...aliases,...plurals]);
  }
  const captions=new Map(net.overview.map(e=>[edgeKey(e),e.label]));
  add("cells","Cells and functions","Measured links",data.cell_index,["cell guide","cell types","immune cells"]);
  add("cytokines","Human Cytokine Dictionary","Study grid",data.cytokines,["cytokines","cytokine screen"]);
  for(const p of net.paths) add("path/"+p.id,p.title,"Path",p);
  for(const e of net.links){
    const k=edgeKey(e);
    add(k,edgeLabel(e),types[e.kind],e,captions.has(k)?[captions.get(k)]:[]);
    index.at(-1).text+=" "+fold(e.explanation);
  }
  for(const x of evidence.all) add("experiment/"+x.id,x.title,"Experiment",x,[x.id]);
  for(const q of entries) add("q/"+q.id,q.name,"Human comparison",q,[q.id]);
  for(const s of studies) add("s/"+s.id,sourceLabel(s)+" · "+s.title,"Source",s,[s.id,"PMID "+s.id,s.pmc||"",s.doi||""]);
  for(const o of observations) add("o/"+o.id,o.outcome,armName[o.arm]+" result",o,[o.id]);
  function matches(raw) {
    const needle=fold(raw), words=needle.split(" ");
    if(!needle) return index.slice(0,regions.size);
    const bins=[[],[],[],[],[]];
    for(const v of index){
      const rank=v.names.includes(needle)?0:v.names.some(t=>t.startsWith(needle))?1:
        v.names.some(t=>t.includes(" "+needle))?2:v.names.some(t=>t.includes(needle))?3:4;
      if(rank!==4 || (bins[4].length<12 && words.every(w=>includesWord(v.text,w)))) bins[rank].push(v);
    }
    return bins.flat().slice(0,12);
  }
  function suggestions(){
    const raw=$("#map-find").value.trim(), rows=matches(raw);
    const menu=$("#map-options");
    menu.innerHTML=`<div class="map-search-label">${raw?(rows.length?"Go to":"No matching map records"):"Explore a family"}</div>`+
      join(rows,v=>`<a href="${href(v.key)}"><span>${esc(v.label)}</span><small>${esc(v.category)}</small></a>`)+
      (raw?detailLink("search?q="+encodeURIComponent(raw),"Search all evidence"):"");
    menu.hidden=false;
    $("#map-find").setAttribute("aria-expanded","true");
  }
  function hideSuggestions(){
    $("#map-options").hidden=true;
    $("#map-find").setAttribute("aria-expanded","false");
  }

  const glyph=d=>`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${d}"/></svg>`;
  const glyphs={minus:"M5 12h14",fit:"M4 9V4h5m6 0h5v5m0 6v5h-5m-6 0H4v-5M8 12h8m-4 4V8",close:"M6 6l12 12M6 18 18 6",
    find:"M18 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0zm-2.5 4.5 5.5 6",guide:"M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0zM9.4 9a2.7 2.7 0 1 1 4 2.5Q12 12 12 13.5M12 16.5v.1",
    diagram:"M9 6H5v4m10-4h4v4M5 14v4h4m10-4v4h-4M8 12h8",home:"M3 5h18v14H3zM3 12h18M9 5v14m6-14v14"};
  const button=(key,label,image,text="")=>`<button type="button" data-map="${key}" aria-label="${esc(label)}" title="${esc(label)}">${image}${text?`<span>${esc(text)}</span>`:""}</button>`;
  const legend=()=>join(Object.keys(types),kind=>{
    const mark={action:"M21 3l7 5-7 5",restraint:"M27 2v12",context:"M22 8a3.5 3.5 0 1 0 7 0 3.5 3.5 0 0 0-7 0",observation:"M22 5h6v6h-6z"};
    return `<span><svg aria-hidden="true" viewBox="0 0 32 16"><path d="M2 8h${kind==="context"||kind==="observation"?20:25}" ${kind==="observation"?'stroke-dasharray="4 4"':""}/><path d="${mark[kind]}"/></svg>${types[kind]}</span>`;
  })+`<span class="ex-fit" data-fit="Input varied">Input varied</span><span class="ex-fit" data-fit="Response measured">Response measured</span>`;
  const sheet=()=>document.querySelector("#network-sheet").content.querySelector("svg");
  const logo=document.querySelector("header .logo").outerHTML;
  const grid=sheet().querySelector(".detailed").dataset;
  const W=Number(grid.regionWidth),H=Number(grid.regionHeight);
  const whole={x:0,y:0,w:Number(grid.width),h:Number(grid.height)};
  const rowSizes=grouped(net.regions,r=>[r.row]);
  const place=r=>r.col+(whole.w/W-rowSizes.get(r.row).length)/2;
  const mobileSize={x:0,y:0,w:rowSizes.size*130,h:whole.w/W*148+2};
  let shell,stage,svg,observer,session,layer="",current="",selection,frameId;
  let cx=0,cy=0,scale=1,w=1,h=1,transformed=false;
  let detail,overview,small,byNode,byEdge,byCaption,byHeader;
  function mount(){
    document.body.classList.add("map-open");
    main.innerHTML=`<div id="map-shell">
      <div class="map-top">
        <a href="#network" class="map-brand">${logo}<b>IKHIS</b><h1>Human immune network</h1></a>
        <form id="map-search" role="search">
          ${glyph(glyphs.find)}
          <input type="search" id="map-find" placeholder="Find a cell, molecule, study…" autocomplete="off" maxlength="150"
            aria-label="Search the immune network" aria-controls="map-options" aria-expanded="false">
          <kbd>/</kbd><div id="map-options" hidden></div>
        </form>
        <div class="map-actions">
          <a href="#functions" title="Open the evidence index">${icon("book")} <span>Evidence</span></a>
          <div class="map-save">
            ${button("save","Export the network",icon("download"),"Export")}
            <div id="map-files" hidden>
              <button type="button" data-map="poster">Wall chart <small>SVG</small></button>
              <button type="button" data-map="table">Relationships <small>CSV</small></button>
              <button type="button" data-map="contrasts">Experiment links <small>CSV</small></button>
              <button type="button" data-map="matrix">Cytokine grid <small>CSV</small></button>
              <button type="button" data-map="rna">RNA changes <small>CSV</small></button>
              <button type="button" data-map="signals">Cytokine index <small>CSV</small></button>
              <button type="button" data-download="json">Network and studies <small>JSON</small></button>
            </div>
          </div>
          <a href="#network/guide" title="How to read the network" aria-label="How to read the network">${glyph(glyphs.guide)}</a>
        </div>
      </div>
      <div class="map-body">
        <section class="map-field" aria-label="Immune relationships">
          <div class="map-tools">
            <div class="map-modes">
              <a href="#network">Overview</a><a href="#network/full">Full <span>network</span></a><a href="#network/paths">Paths</a><a href="#network/experiments">Experiments</a>
              <a href="#network/cells">Cells</a><a href="#network/cytokines">Cytokines</a>
            </div>
            <span id="map-context"></span>
            <span id="map-hover" aria-hidden="true" hidden></span>
            <div class="map-zoom">
              ${button("out","Zoom out",glyph(glyphs.minus))}
              ${button("fit","Fit current selection",glyph(glyphs.fit))}
              ${button("in","Zoom in",icon("plus"))}
            </div>
          </div>
          <div class="map-stage" tabindex="0" aria-label="Use arrow keys to pan, plus or minus to zoom, and slash to search.">
            <svg class="map-drawing" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
              role="group" aria-label="Map of ${regions.size} immune families"></svg>
          </div>
          <section id="cells-screen" hidden aria-label="Cells and functions"></section>
          <section id="cy-screen" hidden aria-label="Human Cytokine Dictionary"></section>
          <div id="map-pager" hidden></div>
          <div class="map-bottom">
            <div id="map-key" class="map-kinds">${legend()}</div>
            <p id="map-tip"></p>
          </div>
        </section>
        <aside id="map-panel" aria-label="Selected relationship" hidden>
          <div class="map-panel-bar"><div id="map-crumb"></div><button type="button" data-map="alternate" hidden></button>${button("close","Close the selection",glyph(glyphs.close))}</div>
          <div id="map-reading" tabindex="0"><h2 aria-live="polite" id="map-title"></h2><div id="map-copy"></div></div>
        </aside>
      </div>
    </div>`;
    shell=$("#map-shell");stage=$(".map-stage");svg=$(".map-drawing");
    session=new AbortController();
    const template=sheet();
    svg.append(template.querySelector("defs").cloneNode(true));
    detail=template.querySelector(".detailed").cloneNode(true);
    overview=document.querySelector("#network-overview").content.querySelector(".overview").cloneNode(true);
    small=portrait();
    localGraph=document.createElementNS(svg.namespaceURI,"g");
    localGraph.setAttribute("class","map-local");
    svg.append(overview,small,detail,localGraph);
    const elements=(selector,key)=>new Map(all(selector).map(g=>[g.dataset[key],g]));
    byNode=elements(".m-node","concept");
    byEdge=elements(".m-edge","link");
    byCaption=elements(".m-caption","link");
    byHeader=elements(".m-header","region");
    // Each visible path and its label select the same edge. The path owns the keyboard stop.
    for(const g of all("[data-link],[data-concept],[data-region]")){
      const k=keyOf(g);
      const text=edges.has(k)?edgeLabel(edges.get(k)):nameOf(k);
      if(g.classList.contains("m-caption")) {g.setAttribute("aria-hidden","true");continue;}
      g.setAttribute("tabindex","0");g.setAttribute("role","link");g.setAttribute("aria-label",text);
      if(!g.querySelector("title")){
        const title=document.createElementNS(svg.namespaceURI,"title");
        title.textContent=text;
        g.prepend(title);
      }
    }
    $("#map-files").previousElementSibling.setAttribute("aria-expanded","false");
    bind();
    observer=new ResizeObserver(resize);
    observer.observe(stage);
  }
  function close(){
    if(!shell) return;
    observer.disconnect();
    session.abort();
    cancelAnimationFrame(frameId);
    pointers.clear();
    unmark();
    document.body.classList.remove("map-open");
    shell=stage=svg=overview=small=detail=selection=byNode=byEdge=byCaption=byHeader=null;
    localGraph=localBox=null;
    layer=current="";
  }
  function exportMap(format){
    let body, type, name;
    if(format==="poster"){
      body=new XMLSerializer().serializeToString(sheet());
      type="image/svg+xml"; name="network.svg";
    } else if(format==="contrasts"){
      body=evidence.csv(); type="text/csv"; name="experiment-links.csv";
    } else if(["matrix","rna","signals"].includes(format)){
      body=cytokineView.csv(format); type="text/csv"; name="cytokines-"+format+".csv";
    } else {
      const rows=net.links.map(e=>{
        const key=edgeKey(e), review=data.experimental_review, row=review.links[key]||review.introduced[key];
        const cell=data.cell_evidence.links[key], prior=cell?.prior, gap=cell?.gap, first=cell?.comparisons[0];
        return [e.source,netName(e.source),e.kind,e.verb,e.target,netName(e.target),e.explanation,
          e.reading.filter(k=>!k.startsWith("@")).map(k=>refs.get(k).url).join(" "),
          e.reading.filter(k=>k.startsWith("@")).map(k=>k.slice(1)).join(" "),
          ...evidence.roles.map(role=>(evidence.support.get(key)||[]).filter(({b})=>b.fit===role).map(({x})=>x.id).join(" ")),
          evidence.controlled(e)||"",evidence.stepNames(e).join(" "),row?.was?review.edition:"",
          row?.was||"",row?.now||"",row?.access.join(" | ")||"",row?.example||"",
          row?.current_access.join(" | ")||"",row?.open_question||"",row?.edition||"",
          prior?data.cell_evidence.edition:"",prior?(prior.role||"No control"):"",
          cell?.reports.join(" ")||"",cell?.studies.join(" ")||"",
          cell?.controlled.join(" ")||"",cell?.controlled_studies.join(" ")||"",cell?.example||"",
          first?[first.first,first.second].join(" "):"",first?.note||"",first?.assessment||"",
          first?JSON.stringify(cell.comparisons):"",gap?data.cell_evidence.review.edition:"",
          gap?.example||"",gap?.reports.join(" ")||"",gap?.focus||"",gap?.fit||"",gap?.note||"",
          cell?.related.length?JSON.stringify(cell.related):""];
      });
      body="\uFEFF"+["source_id,source,kind,relationship,target_id,target,explanation,reading_urls,related_questions,input_varied,response_measured,related_readout,controlled_role,path_steps,baseline_edition,baseline_evidence,current_evidence,measured_access,example_experiment,current_access,open_question,introduced_in,"+
        "cell_baseline,cell_previous_role,cell_reports,cell_studies,cell_controlled_reports,cell_controlled_studies,cell_example,cell_compare,cell_note,cell_assessment,cell_reviews,"+
        "cell_review_edition,cell_review_previous_result,cell_review_reports,cell_review_focus,cell_review_fit,cell_review_note,cell_related_reviews",
        ...rows.map(r=>r.map(csvValue).join(","))].join("\r\n");
      type="text/csv";name="relationships.csv";
    }
    const a=document.createElement("a");
    a.href=URL.createObjectURL(new Blob([body],{type:type+";charset=utf-8"}));
    a.download="ikhis-"+name;
    a.click();
    setTimeout(()=>URL.revokeObjectURL(a.href),1000);
  }

  function choose(k,params){
    const s={family:"",title:"",kind:"",body:"",points:[],lines:[],origin:"",anchor:""};
    if(!valid(k)){
      return {...s,kind:"Network",title:"Record unavailable",body:detailLink("network","Return to the map")};
    }
    if(!k || k==="full") return s;
    if(k==="cells") return {...s,...cellView.render($("#cells-screen"),params)};
    if(k==="cytokines") return {...s,...cytokineView.render($("#cy-screen"),params)};
    if(k==="experiments") return {...s,...evidence.directory(params)};
    if(k.startsWith("experiment/")) return {...s,...evidence.detail(evidence.X.get(k.slice(11)),params,edges)};
    if(k==="paths") return {...s,kind:"IKHIS",title:walks.size+" paths through the network",body:pathIndex()};
    if(k.startsWith("path/")) return pathSelection(k);
    if(k==="guide") return {...s,kind:"IKHIS",title:"Reading the network",body:guide()};
    if(regions.has(k)) return {...s,family:k,anchor:k};
    if(k.startsWith("region/")){
      const r=regions.get(k.slice(7));
      return {...s,family:r.id,title:r.title,kind:"Function family",anchor:r.id,body:regionPanel(r.id)};
    }
    if(edges.has(k)){
      const e=edges.get(k);
      return {...s,family:homeOf(e.source),title:netName(e.source)+" "+arrow[e.kind]+" "+netName(e.target),
        kind:types[e.kind],body:edgePanel(e),points:[e.source,e.target],lines:[k]};
    }
    if(T.has(k)){
      const t=T.get(k), near=touching.get(k)||[];
      const points=near.length?unique([k,...near.flatMap(e=>[e.source,e.target])]):
        unique(related(k).flatMap(keysOf)).filter(i=>i.startsWith("fn."));
      return {...s,family:homeOf(k)||homeOf(points[0]),title:t.label,kind:t.type,body:termPanel(k),
        points,lines:near.map(edgeKey),origin:near.length?k:""};
    }
    const id=k.slice(2);
    if(k.startsWith("q/")){
      const q=Q.get(id);
      return {...s,family:q.family,title:q.name,kind:"Human comparison",body:questionPanel(q),
        points:keysOf(q),origin:familyOf(q)};
    }
    const o=k.startsWith("o/")?O.get(id):null, source=o?S.get(o.source):S.get(id);
    const rows=o?[o]:observationsBySource.get(id);
    const points=unique(rows.flatMap(r=>r.terms)).filter(t=>nodes.has(t));
    const families=unique(points.map(homeOf));
    const note=points.length?"The map highlights tagged concepts. A tag can describe the setting as well as a measurement.":
      "This record has no direct cell, molecule, tissue or function tag. Related questions supply context only.";
    return {...s,family:families.length===1?families[0]:"",title:o?o.outcome:sourceLabel(source),
      kind:o?armName[o.arm]+" result":"Source",body:`<p class="map-note">${note}</p>`+
        (o?resultPanel(o):sourcePanel(source)),points};
  }
  // The overview keeps its original geography. In the experiment index its
  // family labels count matching contrasts. Its connecting lines stay contextual.
  function updateOverview(){
    const counts=selection.counts;
    for(const g of all(".m-area")){
      const id=g.dataset.region, name=netName(id), n=counts?.get(id)?.length||0;
      g.classList.toggle("ex-muted",!!counts&&!n);
      g.setAttribute("aria-label",counts?name+" · "+total(n,"comparison"):name);
      if(overview.contains(g)){
        g.querySelector("text:last-of-type").textContent=counts?total(n,"comparison"):regions.get(id).examples;
      }else{
        let bubble=g.querySelector(".ex-count");
        if(!bubble){
          bubble=document.createElementNS(svg.namespaceURI,"g");
          bubble.setAttribute("class","ex-count");
          bubble.innerHTML=`<circle cx="30" cy="-24" r="12" fill="#155e5d" stroke="white" stroke-width="2"/>
            <text x="30" y="-20" text-anchor="middle" font-size="12" font-weight="600" fill="white"></text>`;
          g.append(bubble);
        }
        bubble.querySelector("text").textContent=n;
      }
    }
  }
  function highlight(){
    const {anchor,origin}=selection;
    // A long route can cross a family without belonging to it.
    const points=anchor?byRegion.get(anchor).map(n=>n.id):selection.points;
    const lines=anchor?net.links.filter(e=>homeOf(e.source)===anchor||homeOf(e.target)===anchor)
      .map(edgeKey):selection.lines;
    for(const el of all(".lit,.origin")) el.classList.remove("lit","origin");
    detail.classList.toggle("experiment-view",!!selection.markers);
    for(const el of all(".m-caption[data-evidence]")){
      const glyph=el.querySelector("g");
      if(!glyph)continue;
      const fit=selection.markers?selection.markers.get(el.dataset.link):el.dataset.evidence;
      glyph.style.display=fit?"":"none";
      if(!fit)continue;
      // A selected response may share a link with a different study that
      // varied its input. Use the selected comparison's role in this view.
      if(fit!==glyph.dataset.fit){
        glyph.dataset.fit=fit;
        glyph.innerHTML=fit==="Input varied"?'<path d="M0 -6L6 0 0 6 -6 0Z" fill="#036860"/>':
          '<circle r="4.5" fill="#fff" stroke="#13645f" stroke-width="2"/>';
      }
    }
    detail.classList.toggle("subdued",points.length>0);
    for(const k of points) byNode.get(k).classList.add("lit");
    if(origin) byNode.get(origin).classList.add("origin");
    for(const l of lines){
      byEdge.get(l).classList.add("lit");
      byCaption.get(l).classList.add("lit");
    }
    for(const k of unique(points.map(homeOf))) byHeader.get(k).classList.add("lit");
  }
  function show(k,params=new URLSearchParams()){
    if(!shell) mount();
    const activeFilter=k==="experiments" && document.activeElement?.closest("#experiment-filters")
      ?document.activeElement.name:null;
    current=k;
    const directory=k==="cytokines"||k==="cells";
    shell.classList.toggle("map-directory",directory);
    for(const [name,view] of [["cytokines",$("#cy-screen")],["cells",$("#cells-screen")]]){
      view.hidden=k!==name;
      if(view.hidden&&view.childElementCount)view.replaceChildren();
    }
    mode="";
    page=0;
    $("#map-pager").hidden=true;
    selection=choose(k,params);
    const {title,body,family,kind,anchor}=selection;
    const r=regions.get(family);
    shell.classList.toggle("map-paired",k.startsWith("q/"));
    shell.classList.toggle("map-experiments",!!selection.counts);
    shell.classList.toggle("map-experiment",!!selection.experiment);
    updateOverview();
    shell.classList.toggle("map-picking",k==="paths");
    shell.classList.toggle("map-family",regions.has(k));
    $("#map-find").value="";
    hideSuggestions();files(false);
    const panel=$("#map-panel");
    panel.hidden=!title;
    panel.style.setProperty("--region",r?color(family):"var(--teal)");
    $("#map-crumb").innerHTML=(r?linked(family,r.title)+"<span> / </span>":"")+esc(kind);
    $("#map-title").textContent=title;
    $("#map-copy").innerHTML=body;
    $("#map-reading").scrollTop=0;
    $("#map-context").innerHTML=anchor?
      `<a href="${href(k===anchor?"region/"+anchor:anchor)}">${dot(anchor)}${familyTitle(r)} <span>· ${total(questions.get(anchor).length,"question")} ${icon("right")}</span></a>`:
      (title?esc(kind):`<b>${net.nodes.length}</b> concepts <i>·</i> <b>${net.links.length}</b> relationships`);
    document.title=(title||r?.title||(k==="cells"?"Cells and functions":k==="cytokines"?"Cytokine Dictionary":"The human immune network"))+" · IKHIS";
    if(directory){
      cancelAnimationFrame(frameId);
      pointers.clear();
      unmark();
      shell.classList.remove("map-focused");
      $("[data-map=alternate]").hidden=true;
      for(const a of all(".map-modes a")){
        if(a.hash===href(k))a.setAttribute("aria-current","true");
        else a.removeAttribute("aria-current");
      }
      selection.reveal();
      if(!selection.field)(title?$("#map-reading"):selection.focus).focus({preventScroll:true});
      window.scrollTo(0,0);
      return;
    }
    highlight();
    pointers.clear();
    w=stage.clientWidth; h=stage.clientHeight;
    fit();
    const control=activeFilter && $("#experiment-filters")?.elements.namedItem(activeFilter);
    if(control) control.focus({preventScroll:true});
    else if(title) $("#map-reading").focus({preventScroll:true});
    else main.focus({preventScroll:true});
    window.scrollTo(0,0);
  }
  function files(open){
    $("#map-files").hidden=!open;
    $("#map-files").previousElementSibling.setAttribute("aria-expanded",String(open));
  }
  function dismiss(){
    if(!$("#map-files").hidden) return files(false);
    if(!$("#map-options").hidden){ hideSuggestions();stage.focus();return; }
    if(selection.experiment)return $(".ex-back").click();
    if(current==="cells"){
      if(!selection.title)return go("");
      location.hash=cellView.url(selection.cellState);
      return;
    }
    if(current==="cytokines"){
      const s=selection.cyState;
      if(!selection.title)return go("");
      location.hash=cytokineView.url({...s,row:"",signal:s.view==="rna"?s.signal:"",who:""});
      return;
    }
    if(selection.counts)return go(selection.state.family?"experiments"+evidence.query({...selection.state,family:""}):"");
    if(current.startsWith("path/"))return go("paths");
    go(selection.family && current!==selection.family ? selection.family : "");
  }

  const overviewMode=()=>!current || (selection.counts && !selection.family && mode!=="world") || current==="guide" || !valid(current) ||
    (current!=="full" && !selection.anchor && !selection.points.length);
  const portraitMode=()=>w/h<1.17 && w<880;
  const mapSize=()=>layer==="small"?mobileSize:layer==="local"?localBox:whole;
  const fitRatio=r=>Math.min(w/r.w,h/r.h);
  const clamp=(v,lo,hi)=>Math.min(hi,Math.max(lo,v));
  function switchLayer(next){
    unmark();
    layer=next;
    for(const [g,kind] of [[detail,"detail"],[overview,"overview"],[small,"small"],[localGraph,"local"]]){
      g.style.display=layer===kind?"":"none";
    }
    const dense=layer==="detail", focused=layer==="local";
    const toggle=$("[data-map=alternate]");
    toggle.hidden=!(reachable() && selection.points.length || selection.counts && selection.lines.length);
    toggle.textContent=focused?"On map":nodes.has(current)?"Neighbors":edges.has(current)||current.startsWith("path/")?"Close-up":"Study links";
    if(selection.counts)toggle.textContent=dense?(selection.family||selection.listArrows?"Links":"Families"):"On map";
    if(selection.experiment)toggle.textContent=focused?"On map":"Comparison";
    shell.classList.toggle("map-focused",focused);
    if(!focused) $("#map-pager").hidden=true;
    svg.setAttribute("aria-label",dense?"Detailed immune network":regions.size+" immune families");
    $("#map-key").hidden=!dense;
    $("#map-tip").textContent=dense?"Select a concept or line · Drag to move · Scroll or pinch to zoom":
      "Select a family to zoom in or a connection to see what it means";
    const walking=current==="paths"||current.startsWith("path/");
    if(current==="paths") $("#map-tip").textContent="Select an illustration to follow its path";
    if(selection.experiment && dense)$("#map-tip").textContent="Marked links show this comparison only · Select a link for all its studies";
    if(selection.counts)$("#map-tip").textContent=dense?"Highlighted connections match your filters":"Select a family to filter the experiments";
    for(const mode of all(".map-modes a")) {
      const selected=selection.counts||selection.experiment?mode.hash==="#network/experiments":walking?mode.hash==="#network/paths":!focused && mode.hash===(dense?"#network/full":"#network");
      if(selected) mode.setAttribute("aria-current","true"); else mode.removeAttribute("aria-current");
    }
  }
  function bounds(items,margin=38){
    const rects=items.map(n=>n.getBBox());
    const x=Math.min(...rects.map(r=>r.x))-margin, y=Math.min(...rects.map(r=>r.y))-margin;
    return {x,y,w:Math.max(...rects.map(r=>r.x+r.width))+margin-x,
      h:Math.max(...rects.map(r=>r.y+r.height))+margin-y};
  }
  function fit(wholeRegion=false){
    transformed=false;
    const auto=reachable() && !nodes.has(current) && !edges.has(current);
    if(selection.counts && mode!=="world" &&
       (selection.listArrows || selection.family && selection.lines.length || w<617))return drawLocal();
    if(mode==="local" || auto && mode!=="world") return drawLocal();
    switchLayer(overviewMode()?(portraitMode()?"small":"overview"):"detail");
    w=stage.clientWidth;h=stage.clientHeight;
    let r=mapSize(), zoom=2.2;
    const {anchor,points,lines,origin}=selection;
    if(selection.counts && layer==="detail"){
      if(selection.family){
        const reg=regions.get(selection.family);
        r={x:place(reg)*W+67,y:reg.row*H+20,w:W-134,h:H-107};
      }else if(points.length && points.length<18) r=bounds(points.map(k=>byNode.get(k)),65);
    }else if(anchor){
      const reg=regions.get(anchor);
      r={x:place(reg)*W+67,y:reg.row*H+20,w:W-134,h:H-107};
      if(!wholeRegion && w<720){
        const pick=familyOf(Q.get(reg.example));
        const start=homeOf(pick)===anchor?pick:byRegion.get(anchor).find(n=>n.id.startsWith("fn.")).id;
        r=bounds([byNode.get(start)],42);
        zoom=Math.max(.85,Math.min(1.15,w/440));
      }
    }else if(points.length && layer==="detail"){
      const at=points.map(k=>byNode.get(k));
      if(lines.length===1 && !origin) at.push(byEdge.get(lines[0]),byCaption.get(lines[0]));
      r=bounds(at,65);
      if(mode!=="world" && fitRatio(r)<.77 && reachable()) return drawLocal();
      // Distant cross-family neighbors stay highlighted, with a direct
      // entry in the sidebar. Keep the selected label readable at this scale.
      if(origin && fitRatio(r)<.69){
        const n=byNode.get(origin);
        const local=at.filter(v=>fitRatio(bounds([v,n],40))>=.69);
        r=bounds(local,50);
        zoom=1.35;
      } else if(points.length===1) zoom=1.25;
    }
    cx=r.x+r.w/2;cy=r.y+r.h/2;
    scale=Math.min(zoom,fitRatio(r))||1;
    draw();
  }
  function draw(){
    cancelAnimationFrame(frameId);
    const r=mapSize(), bw=w/scale,bh=h/scale;
    cx=clamp(cx,Math.min(bw/2,r.w/2),Math.max(r.w-bw/2,r.w/2));
    cy=clamp(cy,Math.min(bh/2,r.h/2),Math.max(r.h-bh/2,r.h/2));
    svg.setAttribute("viewBox",`${cx-bw/2} ${cy-bh/2} ${bw} ${bh}`);
    svg.classList.toggle("far",layer==="detail" && scale<.41);
  }
  function redraw(){
    transformed=true;
    cancelAnimationFrame(frameId);
    frameId=requestAnimationFrame(draw);
  }
  function resize(){
    if(!stage || stage.clientWidth===w && stage.clientHeight===h) return;
    w=stage.clientWidth;h=stage.clientHeight;
    if(!w || !h) return;
    if(!transformed || layer!=="detail") fit();
    else draw();
  }
  function zoom(factor,x=w/2,y=h/2){
    const old=scale;
    const mag=clamp(scale*factor,fitRatio(mapSize()),3.5);
    let px=cx+(x-w/2)/old,py=cy+(y-h/2)/old;
    if((layer==="overview"||layer==="small") && mag>fitRatio(mapSize())*1.72){
      // The portrait overview is a transpose of the large sheet.
      if(layer==="small") [px,py]=[py*whole.w/mobileSize.h,px*whole.h/mobileSize.w];
      switchLayer("detail");
      scale=Math.max(.53,fitRatio(whole)*2);
    }else if(layer==="detail" && overviewMode() && mag<fitRatio(whole)*1.42){
      fit();return;
    }else scale=mag;
    cx=px-(x-w/2)/scale;cy=py-(y-h/2)/scale;
    redraw();
  }
  function keyOf(el){return el?.dataset.target || el?.dataset.link || el?.dataset.concept || el?.dataset.region;}
  const targetOf=el=>el.closest("[data-target],[data-link],[data-concept],[data-region]");
  function follow(el){
    const id=keyOf(el);
    if(current==="paths" && regions.has(id))return go("path/"+id);
    if(selection.counts && regions.has(id))return go("experiments"+evidence.query({...selection.state,family:id}));
    if(current.startsWith("path/") && edges.has(id)){
      const p=walks.get(current.split("/")[1]);
      const step=segments(p).findIndex(e=>edgeKey(e)===id);
      if(step!==-1) return go("path/"+p.id+"/"+(step+1));
    }
    if(id) go(el.classList.contains("m-header")?"region/"+id:id);
  }
  const pointers=new Map();
  const midpoint=([a,b])=>({x:(a.x+b.x)/2,y:(a.y+b.y)/2,d:Math.hypot(a.x-b.x,a.y-b.y)});
  function pan(dx,dy){
    cx-=dx/scale;cy-=dy/scale;redraw();
  }
  function local(e){
    const r=stage.getBoundingClientRect();
    return {x:e.clientX-r.left,y:e.clientY-r.top};
  }
  let active="", marked=[];
  function unmark(){
    if(!active)return;
    for(const g of marked)g.classList.remove("marked");
    marked=[];active="";
    $("#map-hover").hidden=true;
  }
  function mark(el){
    const k=keyOf(el);
    if(k===active)return;
    unmark();
    if(!k || layer!=="detail" || !nodes.has(k) && !edges.has(k))return;
    active=k;
    const lines=edges.has(k)?[edges.get(k)]:touching.get(k);
    for(const e of lines){
      const i=edgeKey(e);
      marked.push(byEdge.get(i),byCaption.get(i),byNode.get(e.source),byNode.get(e.target));
    }
    for(const g of marked)g.classList.add("marked");
    const note=$("#map-hover");
    note.textContent=edges.has(k)?[netName(lines[0].source),lines[0].verb,arrow[lines[0].kind],netName(lines[0].target)].join(" "):
      T.get(k).label+" · "+total(lines.length,"connection");
    note.hidden=false;
  }
  function bindStage(){
    let moved=false, start=null, chosen=null;
    stage.addEventListener("pointerover",e=>{
      if(e.pointerType!=="touch" && !pointers.size) mark(targetOf(e.target));
    });
    stage.addEventListener("pointerleave",unmark);
    stage.addEventListener("dblclick",e=>{
      if(!targetOf(e.target)){
        const p=local(e);
        zoom(1.8,p.x,p.y);
      }
    });
    stage.addEventListener("wheel",e=>{
      if(e.metaKey) return;
      e.preventDefault();
      const p=local(e);
      zoom(Math.exp(clamp(-e.deltaY*(e.ctrlKey ? .014 : e.deltaMode ? .05 : .0028),-.65,.65)),p.x,p.y);
    },{passive:false});
    stage.addEventListener("pointerdown",e=>{
      if(e.button!==0 || pointers.size>=2) return;
      unmark();
      const p=local(e);
      if(!pointers.size){moved=false;start=p;chosen=targetOf(e.target);}
      else moved=true;
      pointers.set(e.pointerId,p);
      stage.setPointerCapture(e.pointerId);
      stage.focus({preventScroll:true});
    });
    stage.addEventListener("pointermove",e=>{
      if(!pointers.has(e.pointerId)) return;
      const p=local(e), a=pointers.get(e.pointerId);
      const multi=pointers.size===2;
      const mid=multi && midpoint([...pointers.values()]);
      if(!moved && Math.hypot(start.x-p.x,start.y-p.y)<5) return;
      moved=true;
      stage.classList.add("panning");
      pointers.set(e.pointerId,p);
      if(multi){
        const now=midpoint([...pointers.values()]);
        if(mid.d>1 && now.d>1) zoom(now.d/mid.d,mid.x,mid.y);
        pan(now.x-mid.x,now.y-mid.y);
      } else pan(p.x-a.x,p.y-a.y);
    });
    function up(e){
      if(!pointers.delete(e.pointerId)) return;
      if(!pointers.size){
        stage.classList.remove("panning");
        if(!moved && chosen && e.type==="pointerup") follow(chosen);
        chosen=null;
      }
    }
    for(const kind of ["pointerup","pointercancel","lostpointercapture"]) stage.addEventListener(kind,up);
    stage.addEventListener("click",e=>{if(!e.detail)follow(targetOf(e.target));});
    stage.addEventListener("focusout",unmark);
    stage.addEventListener("focusin",e=>{
      const g=targetOf(e.target);
      if(!g || layer!=="detail")return;
      mark(g);
      const b=g.getBBox();
      if(Math.abs(b.x+b.width/2-cx)>w/(2*scale)-90 || Math.abs(b.y+b.height/2-cy)>h/(2*scale)-50){
        cx=b.x+b.width/2;cy=b.y+b.height/2;draw();
      }
    });
  }

  function bind(){
    bindStage();
    const signal=session.signal;
    cellView.bind($("#cells-screen"),signal);
    cytokineView.bind($("#cy-screen"),signal);
    const input=$("#map-find"), form=$("#map-search"), menu=$("#map-options");
    input.addEventListener("focus",suggestions);
    input.addEventListener("input",suggestions);
    input.addEventListener("click",suggestions);
    form.addEventListener("submit",e=>{
      e.preventDefault();
      if(input.value.trim()) menu.querySelector("a")?.click();
    });
    form.addEventListener("keydown",e=>{
      if(!["ArrowDown","ArrowUp"].includes(e.key)) return;
      e.preventDefault();
      if(menu.hidden)suggestions();
      const choices=[input,...all("#map-options a")];
      const next=choices.indexOf(e.target)+(e.key==="ArrowDown"?1:-1);
      choices.at(next===choices.length?0:next).focus();
    });
    form.addEventListener("focusout",e=>{if(e.relatedTarget && !form.contains(e.relatedTarget))hideSuggestions();});
    shell.addEventListener("change",e=>{
      if(!e.target.closest("#experiment-filters"))return;
      const state=Object.fromEntries(new FormData(e.target.form));
      go("experiments"+evidence.query(state));
    });
    shell.addEventListener("pointerdown",e=>{
      if(!e.target.closest("#map-search")) hideSuggestions();
      if(!e.target.closest(".map-save")) files(false);
    });
    shell.addEventListener("click",e=>{
      const btn=e.target.closest("[data-map]");
      const link=e.target.closest("a");
      if(btn){
        const key=btn.dataset.map;
        if(key==="in" || key==="out") zoom(key==="in"?1.5:1/1.5);
        else if(key==="close") dismiss();
        else if(key==="fit") fit(true);
        else if(key==="alternate") alternate();
        else if(key==="previous"||key==="next"){
          page+=key==="next"?1:-1;
          drawLocal();
          const next=$("#map-pager [data-map="+key+"]");
          if(next && !next.disabled)next.focus();
        }
        else if(key==="save") files($("#map-files").hidden);
        else if(["poster","table","contrasts","matrix","rna","signals"].includes(key)){ exportMap(key);files(false); }
      }else if(link && !e.metaKey && !e.ctrlKey && !e.shiftKey && !e.altKey &&
               link.getAttribute("href")===location.hash && link.hash.startsWith("#network")){
        e.preventDefault();route();
      }else if(e.target.closest("[data-download]")) files(false);
    });
    document.addEventListener("keydown",e=>{
      if(e.altKey||e.ctrlKey||e.metaKey) return;
      if(e.key==="Escape"){e.preventDefault();dismiss();return;}
      if(e.target.matches("input,textarea,select")) return;
      if(e.key==="/"){e.preventDefault();input.focus();input.select();return;}
      if(current==="cytokines"||current==="cells"||e.target.closest("#map-reading, .map-actions, #map-search"))return;
      const target=targetOf(e.target);
      if((e.key==="Enter" || e.key===" ") && target){e.preventDefault(); follow(target);return;}
      const actions={
        "+":()=>zoom(1.45),"=":()=>zoom(1.45),"-":()=>zoom(1/1.45),"_":()=>zoom(1/1.45),
        "0":()=>fit(),Home:()=>go(""),ArrowLeft:()=>pan(105,0),ArrowRight:()=>pan(-105,0),
        ArrowUp:()=>pan(0,105),ArrowDown:()=>pan(0,-105)
      };
      if(Object.hasOwn(actions,e.key)){ e.preventDefault();actions[e.key](); }
    },{signal});
  }

  // The small screen transposes the same overview links for upright reading.
  // Put the full caption on each selectable relationship in the detail panel.
  function portrait(){
    const group=document.createElementNS(svg.namespaceURI,"g");
    group.setAttribute("class","portrait");
    const center=id=>{
      const r=regions.get(id);
      return [65+r.row*130,54+place(r)*148];
    };
    const short={F01:["Cell","renewal"],F05:["Antigen","presentation"],F06:["Clonal","selection"],
      F07:["Complement","and clearance"],F08:["Cellular","control"],F09:["Antibodies"],F10:["Immune","memory"],
      F11:["Regulation","and tolerance"],F12:["Repair and","recovery"],F13:["Signal","exchange"],F14:["Systemic","responses"]};
    const marks=join(net.overview,e=>{
      const a=homeOf(e.source),b=homeOf(e.target);
      const [x,y]=center(a),[u,v]=center(b);
      const dx=(u-x)/130,dy=(v-y)/148;
      const col=color(a),kind=edges.get(edgeKey(e)).kind;
      const j=dx&&dy?36:42;
      const sx=x+dx*j,sy=y+dy*(dx?21:dy===1?71:35);
      const tx=u-dx*j,ty=v-dy*(dx?21:dy===1?35:71);
      const diagonal=dx&&dy, mx=(sx+tx)/2;
      const angle=(diagonal?Math.atan2(dy*12,dx*29):Math.atan2(ty-sy,tx-sx))*180/Math.PI;
      const end=kind==="action"?'<path d="M-6 -4L0 0L-6 4"/>':
        kind==="restraint"?'<path d="M0 -5V5"/>':'<circle r="3" fill="white"/>';
      const d=diagonal?
        `M${sx} ${sy}Q${mx} ${sy+dy*12} ${mx} ${sy+dy*28}V${ty-dy*28}Q${mx} ${ty-dy*12} ${tx} ${ty}`:
        `M${sx} ${sy}L${tx} ${ty}`;
      return `<g class="m-arc" data-link="${edgeKey(e)}" stroke="${col}" stroke-width="1.8" fill="none">
        <path d="${d}" stroke-width="30" stroke="transparent"/>
        <path class="track" d="${d}"/><g transform="translate(${tx} ${ty}) rotate(${angle})">${end}</g>
        </g>`;
    });
    group.innerHTML=marks+join(net.regions,r=>{
      const [x,y]=center(r.id), lines=short[r.id]||[r.title];
      return `<g class="m-area" data-region="${r.id}" transform="translate(${x} ${y})">
         <rect x="-42" y="-37" width="84" height="104" fill="transparent"/>
         <use href="#art-${r.id}" transform="scale(.48) translate(-82 -63)" pointer-events="none"/>
         ${join(lines,(s,i)=>`<text text-anchor="middle" x="0" y="${46+i*17}" fill="#172f38" font-size="15" font-weight="bold" font-family="Georgia, serif">${esc(s)}</text>`)}
        </g>`;
    });
    return group;
  }

  let localGraph,localBox,mode="",page=0;
  // Draw a close-up whenever a link would be too small to read. "On map"
  // returns to the exact same nodes in the full fixed-coordinate network.
  function reachable(){
    return !!selection.experiment || T.has(current) && (nodes.has(current)||results.has(current)) || edges.has(current) ||
      /^(path|q|s|o)\//.test(current) && valid(current);
  }
  function closeup(){
    const id=current.slice(2);
    if(selection.counts){
      if(selection.listArrows || selection.family && selection.lines.length){
        return networkFocus.measuredLinks(selection.lines.map(k=>edges.get(k)),selection.markers,w,$(".map-field").clientHeight,page);
      }
      return networkFocus.families(selection.counts,w,h);
    }
    if(selection.experiment)return networkFocus.experiment(selection.experiment,w,h);
    if(current.startsWith("path/")){
      const lines=selection.lines.map(k=>edges.get(k));
      return lines.length===1?networkFocus.pair(lines[0],w):networkFocus.chain(lines,w,h);
    }
    if(nodes.has(current)) return networkFocus.neighbors(current,touching.get(current),w);
    if(edges.has(current)) return networkFocus.pair(edges.get(current),w);
    if(current.startsWith("q/")) return networkFocus.comparison(Q.get(id),selection.origin,w,h);
    const records=current.startsWith("s/")?observationsBySource.get(id):
      current.startsWith("o/")?O.get(id).terms.map(t=>T.get(t)):results.get(current);
    // The pager itself takes up vertical space. Use the outer field so
    // showing the control cannot change the number of results per page.
    return networkFocus.records(current,records,w,$(".map-field").clientHeight,page);
  }
  function drawLocal(){
    const {g,caption,range,pages,...dims}=closeup();
    localBox={x:0,y:0,w:dims.w,h:dims.h};
    localGraph.innerHTML=g;
    switchLayer("local");
    $("#map-tip").textContent=caption;
    $("#map-key").hidden=!(nodes.has(current)||edges.has(current)||current.startsWith("path/"));
    const pagesControl=$("#map-pager");
    pagesControl.hidden=!(pages>1);
    if(!pagesControl.hidden){
      page=dims.page;
      pagesControl.innerHTML=button("previous","Previous results",icon("left"))+
        `<span aria-live="polite">${range}</span>`+button("next","Next results",icon("right"));
      pagesControl.firstElementChild.disabled=!page;
      pagesControl.lastElementChild.disabled=page+1===pages;
    }
    w=stage.clientWidth;h=stage.clientHeight;
    cx=localBox.w/2;cy=localBox.h/2;scale=Math.min(fitRatio(localBox),1.17);
    svg.setAttribute("aria-label",caption);
    draw();
  }
  function alternate(){
    if(selection.counts){
      mode=layer==="detail"?"":"world";
      fit();return;
    }
    mode=layer==="local"?"world":"local";
    fit();
  }
  return {show,close,valid,backlink};
})();
