// The evidence layer is authored for each specific map link. A shared tag,
// study or endpoint never assigns a measurement to the adjacent arrows.
const hostEvidence=(()=>{
  const net=data.network, all=net.experiments, X=byId(all);
  const review=data.experimental_review, prior="v"+review.edition;
  const added=Object.entries(review.introduced);
  const tracked={...review.links,...Object.fromEntries(added.map(([key,r])=>[key,{...r,arrow:true}]))};
  const arrows=Object.entries(tracked).filter(([,r])=>r.arrow);
  const other=arrows.filter(([,r])=>r.now==="other design");
  const limited=arrows.filter(([,r])=>r.limited);
  const openSteps=Object.values(review.links).filter(r=>r.step&&!r.was.startsWith("controlled"));
  const regions=byId(net.regions), nodes=byId(net.nodes);
  const pair=b=>b.source+"~"+b.target;
  const roles=["Input varied","Response measured","Related readout"];
  const related=roles[2];
  const support=grouped(all.flatMap(x=>x.links.map(b=>({x,b}))),({b})=>[pair(b)]);
  for(const rows of support.values()) rows.sort((a,b)=>roles.indexOf(a.b.fit)-roles.indexOf(b.b.fit));
  const edges=new Map(net.links.map(e=>[pair(e),e]));
  const steps=net.paths.flatMap(p=>p.points.slice(1).map((target,i)=>({
    source:p.points[i],target,step:p.id+"/"+(i+1)
  })));
  const stepsByLink=grouped(steps,e=>[pair(e)]);
  const stepNames=e=>(stepsByLink.get(pair(e))||[]).map(v=>v.step);
  const pathEdges=[...stepsByLink.keys()].map(k=>edges.get(k));
  const examples=byId(net.path_examples);
  const arrow={action:"→",restraint:"⊣",context:"─○",observation:"┄□"};
  const controlled=e=>support.get(pair(e))?.find(({x,b})=>x.group==="Controlled"&&b.fit!==related)?.b.fit;
  const stepLabel=e=>controlled(e)?"With control":
    !strongest(e)?"No comparison":strongest(e)===related?"Related only":"Other design";
  const stepBadge=e=>{
    const fit=controlled(e)||strongest(e);
    return `<span class="ex-step">${fit?chip(fit):""}${fit===related?"":`<small>${stepLabel(e)}</small>`}</span>`;
  };
  function exampleLink(p){
    const row=examples.get(p.id), step=p.points.indexOf(row.source)+1;
    const ids=[row.first,row.second];
    const link=linkedPair(pair(row),ids,p.id+"/"+step);
    return `<a class="ex-example" href="${esc(link.url(ids))}"><span>Compare two results · Step ${step} ${icon("arrow")}</span>
      ${esc(row.question)}</a>`;
  }
  // An arrow can reference only part of a comparison. Keep that exact subset
  // for the picker, deep links and the per-result scope in the reader.
  const choices=new Map([...support].map(([key,items])=>[key,
    items.flatMap(({x,b})=>b.observations.map(k=>({
      x,b,o:O.get(k),r:x.results.find(r=>r.observation===k)
    })))
  ]));
  function linkedPair(key,ids,step="") {
    const rows=choices.get(key);
    if(!rows || ids.length!==2 || ids[0]===ids[1])return null;
    const items=ids.map(id=>rows.find(v=>v.o.id===id));
    if(!items.every(Boolean))return null;
    const e=edges.get(key), origin=stepNames(e).includes(step)?step:"";
    const url=keys=>pairUrl(keys)+"?link="+key+(origin?"&step="+origin:"");
    const example=net.path_examples.find(r=>pair(r)===key && ids.includes(r.first) && ids.includes(r.second));
    return {key,items,rows,url,example,back:"#network/"+(origin?"path/"+origin:key),
      title:label(e.source)+" "+arrow[e.kind]+" "+label(e.target)};
  }
  const measures=x=>x.results.map(r=>O.get(r.observation));
  const source=x=>S.get(O.get(x.results[0].observation).source);
  const forRecords=rows=>unique(rows.map(o=>experimentByResult.get(o.id)).filter(Boolean));
  const forQuestion=q=>unique([...forRecords(members(q)),...all.filter(x=>x.see_also?.includes(q.id))]);
  const forTerm=k=>all.filter(x=>x.links.some(b=>b.source===k||b.target===k));
  const strongest=e=>support.get(pair(e))?.[0].b.fit;
  const label=k=>nodes.get(k).name;
  const more=(x,opts="")=>"#network/experiment/"+x.id+opts;
  const familyLink=k=>"#network/experiments?family="+k;
  const chip=fit=>`<span class="ex-fit" data-fit="${esc(fit)}">${esc(fit)}</span>`;
  const badge=e=>strongest(e)?chip(strongest(e)):"";
  const note=`<div class="ex-roles">
      <p>${chip(roles[0])} Investigators changed this input and recorded a response.</p>
      <p>${chip(roles[1])} The study measured a feature of this link. It may have varied a different input.</p>
      <p>${chip(related)} This comparison helps interpret the link without testing it. It gets no marker on the chart.</p>
      <p>A sequence of arrows does not show a combined effect. An unclear difference does not establish equivalence.</p></div>`;
  const compare=x=>`<div class="ex-pair"><div><b>Condition</b>${esc(x.change)}</div>
    <div><b>Reference</b>${esc(x.reference)}</div></div>`;
  const meta=x=>`${esc(x.system)} · ${esc(x.design)}`;
  const direction=r=>`<span class="ex-direction" data-outcome="${esc(r.direction)}">${esc(r.direction)}</span>`;
  function compact(x,opts="") {
    return `<a class="map-line ex-line" href="${esc(more(x,opts))}"><span>${esc(x.title)}
      <small>${meta(x)} · ${esc(sourceLabel(source(x)))}</small></span>${icon("right")}</a>`;
  }
  function links(xs,title="Related experiments",max=3) {
    if(!xs.length) return "";
    return `<section class="ex-ref"><h3>${esc(title)} <span>${xs.length}</span></h3>
      ${join(xs.slice(0,max),x=>compact(x))}
      ${xs.length>max?`<details class="map-more"><summary>${xs.length-max} more</summary>${join(xs.slice(max),x=>compact(x))}</details>`:""}
      </section>`;
  }
  function forFamily(id){
    const here=arrows.filter(([k])=>nodes.get(edges.get(k).source).family===id);
    const varied=here.filter(([,r])=>r.now==="controlled input").length;
    const measured=here.filter(([,r])=>r.now==="controlled response").length;
    return `<div class="ex-family-evidence">
      <p class="map-note">Of ${here.length} action or restraint arrows starting here, controlled comparisons
        varied the named input on ${varied} and measured a response on ${measured} more.</p>
      ${join(here.filter(([,r])=>r.open_question),([k,r])=>`<a class="map-line" href="#network/${k}">
        <span>Without a control<small>${esc(r.open_question)}</small></span>${icon("right")}</a>`)}
      </div>`;
  }
  function forEdge(e,step="") {
    const entries=support.get(pair(e))||[];
    if(!entries.length) return `<p class="ex-empty">No HOST comparison has been mapped to this link yet.
      <a href="${familyLink(nodes.get(e.source).family)}">Browse the family’s experiments</a></p>`;
    const rows=choices.get(pair(e)), example=net.path_examples.find(r=>pair(r)===pair(e));
    // Prefer two views of the same study when available. Never pool them.
    const other=rows.slice(1).find(v=>v.o.study===rows[0].o.study)||rows[1];
    const ids=example?[example.first,example.second]:other?[rows[0].o.id,other.o.id]:[];
    const link=linkedPair(pair(e),ids,step);
    const row=tracked[pair(e)];
    return `<section class="ex-edge"><h3>HOST comparisons <span>${entries.length}</span></h3>
      ${row?.edition?`<p class="map-note ex-review">Added in v${esc(row.edition)} ·
        <a href="#network/experiment/${row.example}">${esc(row.now)}</a> ·
        <a href="#network/experiments?review=added">See new arrows</a></p>`:""}
      ${row?.open_question?`<p class="map-note ex-review"><strong>Open question</strong> · ${esc(row.open_question)}
        Only time or group comparisons measure this link.
        <a href="#network/experiments?review=other">See all such arrows</a></p>`:
        row?.was&&row.was!==row.now?`<p class="map-note ex-review">${prior} · ${row.was}. Now ·
          <a href="#network/experiment/${row.example}">${row.now}</a>. Check the endpoint and result below.</p>`:""}
      ${row?.limited?`<p class="map-note ex-review">Limited access for ${esc(row.now)} · ${esc(row.current_access.join(" · "))}.
        <a href="#network/experiments?review=limited">See arrows with limited access</a></p>`:""}
      ${link?`<a class="ex-compare" href="${esc(link.url(ids))}"><span>Compare results
        <small>${rows.length===2?"Both results on this link":"Choose two of "+rows.length+" on this link"}</small></span>${icon("arrow")}</a>`:""}
      ${join(entries,({x,b})=>{
      const selected=x.results.filter(r=>b.observations.includes(r.observation));
      return `<article class="ex-match" data-role="${b.fit}">
        ${chip(b.fit)} <strong>${esc(x.title)}</strong>
        <div class="ex-meta">${meta(x)} · ${esc(sourceLabel(source(x)))}</div>
        ${compare(x)}
        ${join(selected,r=>{
          const o=O.get(r.observation);
          return `<a class="ex-measure" href="#network/o/${o.id}">${direction(r)} ${esc(o.outcome)} ${icon("right")}</a>
            <p>${esc(o.estimate)}</p><div class="ex-meta">${esc(o.access)}</div>`;
        })}
        <p class="ex-scope">${esc(b.scope)}</p>
        <a class="ex-open" href="${more(x)}">Study, uncertainty and source ${icon("arrow")}</a></article>`;
    })}</section>`;
  }
  const byGroup={
    "Controlled":"A parallel control, paired control or assigned comparison group. Randomized groups and randomized crossover studies specify random allocation.",
    "Over time":"An earlier time point is the reference. Even in a randomized study this estimate may concern a single arm.",
    "Group comparison":"Groups, sites, cell subsets or target systems differ. Their other differences can contribute to the result.",
    "Model reference":"The reference is a computed expectation. The researchers did not assign an intervention for this contrast."
  };
  const filters={
    family:["Family","All families",Array.from(regions.values(),r=>[r.id,r.title]).sort((a,b)=>a[1].localeCompare(b[1]))],
    group:["Comparison","All designs",Object.keys(byGroup).map(v=>[v,v])],
    system:["Setting","All settings",setFor(all,"system").map(v=>[v,v])],
    fit:["Link evidence","All roles",roles.map(v=>[v,v])],
    review:["Review on the map","All links",[
      ["arrows","Action and restraint arrows"],
      ["added","Arrows added after "+prior],
      ["inputs","Arrows with a controlled input"],
      ["responses","Controlled response only"],
      ["other","Arrows without a controlled result"],
      ["limited","Arrows with limited source access"],
      ["unmapped","Arrows unmapped in "+prior],
      ["related","Related measurements only in "+prior],
      ["steps","Previously open path steps"]]]
  };
  function parse(params) {
    const selected={};
    for(const [field,[,,choices]] of Object.entries(filters)){
      const value=params.get(field);
      if(value && choices.some(([id])=>id===value))selected[field]=value;
    }
    if(params.get("unclear")==="1")selected.unclear="1";
    return selected;
  }
  function query(state) {
    const value=new URLSearchParams(Object.entries(state).filter(([,v])=>v)).toString();
    return value?"?"+value:"";
  }
  function form(state) {
    return `<form id="experiment-filters" aria-label="Filter experiments">
      ${join(Object.entries(filters),([field,[title,any,choices]])=>`<label>${title}
        <select name="${field}"><option value="">${any}</option>${join(choices,([value,label])=>
          `<option value="${esc(value)}" ${value===state[field]?"selected":""}>${esc(label)}</option>`)}</select></label>`)}
      <label class="ex-check"><input type="checkbox" name="unclear" value="1" ${state.unclear?"checked":""}> Null or inconclusive results</label>
      </form>`;
  }
  const unclear=r=>["No clear difference","No response detected","Inconclusive"].includes(r.direction);
  // Match the binding before highlighting. A second link in an eligible
  // comparison may concern another outcome or have only a related readout.
  function reviewed(x,b,filter){
    if(!filter)return true;
    const r=tracked[pair(b)];
    if(!r||b.fit===related)return false;
    if(filter==="added")return !!r.edition;
    if(filter==="steps")return r.step&&!r.was.startsWith("controlled")&&x.group==="Controlled";
    if(filter==="inputs"||filter==="responses"){
      const role=filter==="inputs"?"Input varied":"Response measured";
      return r.arrow&&controlled(b)===role&&b.fit===role&&x.group==="Controlled";
    }
    if(filter==="limited")return r.arrow&&r.limited&&
      (r.now==="other design"||x.group==="Controlled"&&b.fit===controlled(b));
    return r.arrow&&(filter==="arrows"||filter==="other"&&r.now==="other design"||
      filter==="unmapped"&&r.was==="unmapped"||filter==="related"&&r.was==="related only");
  }
  const matching=(x,state)=>x.links.filter(b=>reviewed(x,b,state.review)&&(!state.fit||b.fit===state.fit) &&
    (!state.unclear||x.results.some(r=>unclear(r)&&b.observations.includes(r.observation))));
  function highlights(links) {
    const measured=links.filter(b=>b.fit!==related);
    const lines=unique(measured.map(pair));
    const markers=new Map();
    for(const b of measured) if(!markers.has(pair(b))||b.fit===roles[0])markers.set(pair(b),b.fit);
    return {lines,markers,points:unique(measured.flatMap(b=>[b.source,b.target]))};
  }
  function directory(params) {
    const state=parse(params), opts=query(state), family=state.family||"";
    const rows=all.filter(x=>(!family||x.family===family) && (!state.group||x.group===state.group)
      && (!state.system||x.system===state.system) && matching(x,state).length);
    const lit=highlights(rows.flatMap(x=>matching(x,state)));
    const listArrows=["other","limited","steps"].includes(state.review)&&lit.lines.length>0;
    const counts=grouped(rows,x=>[x.family]);
    const hits=total(rows.length,"comparison")+" · "+total(unique(rows.map(x=>source(x).id)).length,"source record");
    const highlightsText=lit.lines.length?total(lit.lines.length,"marked link"):
      rows.length?"Related measurements only":"No marked links";
    const title=family?regions.get(family).title+" experiments":"Human experiments";
    const body=`${form(state)}<div class="ex-summary"><b aria-live="polite">${hits}</b>
        ${opts?'<a href="#network/experiments">Reset</a>':""}</div>
      <p class="map-note">${highlightsText}. ${state.group?byGroup[state.group]:"Repeat measurements can come from the same people."}</p>
      ${state.review?`<p class="map-note">This review shows inputs and responses on the selected links.
        ${state.review==="inputs"?"The same comparison varies the named input and includes a control.":
          state.review==="responses"?"A controlled comparison measured the response. No controlled comparison here varied the named input.":
          state.review==="steps"?"Only comparisons with controls qualify.":"Related measurements alone do not qualify."}</p>`:""}
      ${state.review==="limited"?`<p class="map-note">Only an abstract, excerpt or supporting account was available
        for the comparisons behind each current label. Other designs may have full reports.</p>`:""}
      ${listArrows?`<div class="ex-review-list"><h3>${state.review==="steps"?"Path steps":"Arrows to review"}</h3>
        ${join(lit.lines,k=>{const e=edges.get(k);return `<a class="map-line" href="#network/${k}"><span>${esc(label(e.source))}
          <em>${esc(e.verb)}</em> ${esc(label(e.target))}${tracked[k].open_question?
            `<small>${esc(tracked[k].open_question)}</small>`:""}</span>${icon("right")}</a>`;})}</div>`:""}
      <details class="map-more ex-help"><summary>What the markers mean</summary>${note}</details>
      ${rows.length?join([...regions.values()].sort((a,b)=>a.id.localeCompare(b.id)),r=>{
        const matches=counts.get(r.id)||[];
        if(!matches.length)return "";
        return `<div class="ex-list" data-family="${r.id}">${!family?
          `<h3><a href="#network/experiments${esc(query({...state,family:r.id}))}">${esc(r.title)} ${icon("right")}</a><span>${matches.length}</span></h3>`:""}
          ${join(matches,x=>compact(x,opts))}</div>`;
      }):`<p class="ex-empty">No comparisons match these filters. <a href="#network/experiments">Show all experiments</a></p>`}
      <p class="map-note">These selected comparisons are a subset of the <a href="#host">full HOST index</a>.</p>`;
    return {title,kind:"HOST",family,body,...lit,counts,state,rows,listArrows};
  }
  function detail(x,params,edges) {
    const opts=query(parse(params)), records=measures(x), s=source(x);
    const summary=highlights(x.links);
    const body=`<a class="ex-back" href="#network/experiments${esc(opts)}">${icon("left")} ${opts?"Filtered comparisons":"All experiments"}</a>
      <div class="ex-meta">${meta(x)} · ${esc(sourceLabel(s))}</div>
      ${compare(x)}
      ${cytokineView.entry(x.id)}
      <p class="map-note">${byGroup[x.group]}</p>
      ${join(x.results,(r,i)=>{
        const o=records[i];
        return `<article class="ex-outcome">
          <a class="ex-measure" href="#network/o/${o.id}">${direction(r)} ${esc(o.outcome)} ${icon("right")}</a>
          <p>${esc(o.estimate)}</p>
          ${plot(o)||`<p class="map-note">${esc(o.uncertainty)}</p>`}
          <p class="ex-scope">${esc(o.qualification)}</p>
          <dl class="map-result">${join([["Population",o.population],["Compartment",o.compartment],["Denominator",o.denominator],
            ["Timing",o.window],["Source location",o.locator],["Access",o.access],["Subsequent check",o.corroboration]],
            ([k,v])=>v?`<dt>${k}</dt><dd>${esc(v)}</dd>`:"")}</dl>
          <a class="ex-open" href="#o/${o.id}">Full record · ${esc(o.id)} ${icon("arrow")}</a>
        </article>`;
      })}
      ${records.length===2?`<a class="map-open-record" href="#compare/${records[0].id},${records[1].id}">Compare the two readouts ${icon("arrow")}</a>`:""}
      <h3>What the map shows <span>${x.links.length}</span></h3>
      ${summary.lines.length?"":'<p class="map-note">This comparison provides context only. No arrow is highlighted as a measured relationship.</p>'}
      ${join(x.links,b=>{
        const e=edges.get(pair(b));
        return `<article class="ex-boundary">${chip(b.fit)}
          <a class="ex-measure" href="#network/${pair(b)}">${esc(label(b.source))} <em>${esc(e.verb)}</em> ${esc(label(b.target))} ${icon("right")}</a>
          <p>${esc(b.scope)}</p>
          ${records.length>1?join(b.observations,k=>`<a class="ex-record" href="#network/o/${k}">${esc(O.get(k).outcome)}</a>`):""}
        </article>`;
      })}
      <h3>Source record</h3>${sourceNote(s,unique(records.map(o=>o.access)).join(" · "))}
      ${links(all.filter(a=>a!==x && source(a)===s),"From the same source")}
      ${links(all.filter(a=>source(a)!==s && O.get(a.results[0].observation).study===records[0].study),"Same study label, other sources")}
      ${x.see_also?.length?`<h3>Related questions</h3><p class="map-note">The participants and endpoints can differ.</p>
        ${join(x.see_also,k=>`<a class="map-line" href="#network/q/${k}">${esc(Q.get(k).name)} ${icon("right")}</a>`)}`:""}
      <a class="ex-open" href="${familyLink(x.family)}">More from ${esc(regions.get(x.family).title)} ${icon("arrow")}</a>`;
    return {...summary,title:x.title,body,kind:x.group,family:x.family,experiment:x};
  }
  function functionGuide(){
    const levels=["Controlled input or response","Other designs only","Related measurements only","No experiment mapped"];
    const groups=levels.map(()=>[]);
    for(const f of families){
      for(const k of f.branches.flatMap(b=>b.functions)){
        const r=data.function_coverage[k];
        groups[r.varied+r.response?0:r.other?1:r.related?2:3].push(k);
      }
    }
    const earlier=new Set(followup.filter(r=>edition.earlier.includes(r.timing)&&O.get(r.measurement).arm==="HOST")
      .flatMap(r=>r.questions.map(k=>Q.get(k).family)));
    const missing=families.filter(f=>!earlier.has(f.id));
    return `<h2>Where experiments meet the diagram</h2>
      <p>Of the <a href="#network/experiments?review=arrows">${arrows.length} action and restraint arrows</a>,
      <a href="#network/experiments?review=inputs">${arrows.filter(([,r])=>r.now==="controlled input").length} have a controlled input</a>,
      <a href="#network/experiments?review=responses">${arrows.filter(([,r])=>r.now==="controlled response").length} more have a controlled response</a>
      and <a href="#network/experiments?review=other">${other.length} rely on other designs</a>.
      This includes <a href="#network/experiments?review=added">${added.length} arrows added since ${prior}</a>.
      The counts include unclear results. They cannot establish causation.</p>
      <p><a href="#network/experiments?review=limited">${total(limited.length,"arrow")} with limited source access</a>.
      For each of these arrows, the current label rests on abstracts, excerpts or supporting accounts.
      ${limited.length===1?`<a href="#network/${limited[0][0]}">${esc(label(edges.get(limited[0][0]).source))} →
      ${esc(label(edges.get(limited[0][0]).target))}</a>`:""}</p>
      <p>Revisit the ${prior} groups ·
      <a href="#network/experiments?review=unmapped">${arrows.filter(([,r])=>r.was==="unmapped").length} unmapped arrows</a> ·
      <a href="#network/experiments?review=related">${arrows.filter(([,r])=>r.was==="related only").length} with related measurements only</a> ·
      <a href="#network/experiments?review=steps">${openSteps.length} previously open path steps</a>.</p>
      <details class="ex-review-functions"><summary>Previously unmapped functions · ${Object.keys(review.functions).length}</summary>
        ${join(Object.keys(review.functions),k=>`<h3><a href="#network/${k}">${esc(label(k))}</a></h3>${functionReading(T.get(k))}`)}
      </details>
      <p>${groups[0].length} of ${Object.keys(data.function_coverage).length} functions touch a link with a varied input or
      measured response in a controlled comparison. A study may measure only the other end of a link.
      Choose a function to check the evidence. An empty link can still have background reading.</p>
      ${join(groups,(items,i)=>!items.length?"":`<details class="function-coverage"><summary>${levels[i]} · ${items.length}</summary>
        <div class="map-cloud">${join(items,k=>`<a class="map-chip" href="#network/${k}">${nodes.get(k).family} · ${esc(label(k))}</a>`)}</div></details>`)}
      ${missing.length?`<p>In ${missing.map(f=>`<a href="#family/${f.id}">${esc(f.name)}</a>`).join(" and ")},
        no question includes a HOST measurement classified as earlier, updated during follow-up or examined among later cases.
        <a href="#followup">Check timing and participant linkage</a>.</p>`:""}`;
  }
  function coverageTable(){
    const rows=data.experiment_coverage, stats=rows.at(-1);
    const nav=(n,state)=>n?`<a href="#network/experiments${esc(query(state))}">${n}</a>`:"0";
    return `<h2>Human experiments</h2>
      <p>The <a href="#network/experiments">comparison guide</a> covers ${stats.results} HOST results.
      ${stats.standalone} stand alone and ${stats.results-stats.standalone} also appear in questions.
      Select an underlined count to open those comparisons on the map.</p>
      <div class="table-wrap ex-coverage"><table>
        <thead><tr>${join(["Family","Comparisons","Controlled","Unclear","HOST results","Sources","Marked links"],
          name=>`<th scope="col">${name==="Comparisons"?'<span class="ex-long">Comparisons</span><span class="ex-short">All</span>':name}</th>`)}</tr></thead>
        <tbody>${join(rows,r=>{
          const f={family:r.family};
          return `<tr><th scope="row">${r.family?esc(F.get(r.family).name):"All distinct"}
            <span class="ex-short">${r.results} results · ${r.reports} sources · ${r.marked} marked links</span></th>
            <td>${nav(r.comparisons,f)}</td><td>${nav(r.controlled,{...f,group:"Controlled"})}</td>
            <td>${nav(r.unclear,{...f,unclear:"1"})}</td><td>${r.results}</td><td>${r.reports}</td><td>${r.marked}</td></tr>`;
        })}</tbody></table></div>
      <p>Controlled includes paired and parallel controls and assigned groups. Unclear counts comparisons with a null or
      inconclusive result. They can overlap. Marked links have a varied input or measured response in that selection.
      Source records include articles and trial registry results. Sources and links can appear in several families.</p>
      <p>On the <a href="#network/paths">${net.paths.length} reading paths</a>, ${pathEdges.filter(controlled).length} of ${pathEdges.length}
      distinct steps have a varied input or a measured response in a controlled comparison.
      Each path includes two results to read together.</p>${functionGuide()}`;
  }
  function csv(){
    const fields=["experiment_id","family","title","system","comparator_type","design","condition","reference",
      "result_id","direction","outcome","estimate","uncertainty","population","denominator","timing",
      "compartment","limit","study","source_id","source_url","access","locator","source_concept","target_concept","fit","scope",
      "path_steps","path_examples","result_contrast","report_url"];
    const rows=all.flatMap(x=>x.links.flatMap(b=>b.observations.map(k=>{
      const o=O.get(k), r=x.results.find(v=>v.observation===k);
      return [x.id,x.family,x.title,x.system,x.group,x.design,x.change,x.reference,
        k,r.direction,o.outcome,o.estimate,o.uncertainty,o.population,o.denominator,o.window,
        o.compartment,o.qualification,o.study,o.source,S.get(o.source).url,o.access,o.locator,b.source,b.target,b.fit,b.scope,
        stepNames(b).join(" "),
        net.path_examples.filter(a=>pair(a)===pair(b)&&(a.first===k||a.second===k)).map(a=>a.id).join(" "),
        o.contrast,S.get(o.source).reading||""];
    })));
    return "\uFEFF"+[fields.join(","),...rows.map(r=>r.map(csvValue).join(","))].join("\r\n");
  }
  // Search all roles. A hit lets the reader inspect a comparison. Only the
  // exact, reviewed matches above can highlight a link in the drawing.
  for(const x of all){
    const ks=unique(x.links.flatMap(b=>[b.source,b.target]));
    searchText.set(x,fold([x.id,x.title,x.change,x.reference,x.design,x.system,x.group,address(source(x)),
      termIndex(ks),...ks.map(label),...measures(x).map(o=>[o.id,o.outcome,o.study].join(" ")),
      ...x.results.map(r=>r.direction)].join(" ")));
  }
  return {all,X,parse,query,support,links,badge,roles,note,forFamily,forEdge,forTerm,forQuestion,forRecords,source,directory,detail,
    coverageTable,csv,linkedPair,chip,direction,arrow,controlled,stepLabel,stepBadge,exampleLink,pathEdges,stepNames};
})();
