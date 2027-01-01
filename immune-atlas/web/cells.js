// Only explicit map bindings are eligible. A cell can be a target, a source or
// part of a mixed system. Reversing the guide never reverses a biological arrow.
const cellView=(()=>{
  const net=data.network, nodes=byId(net.nodes), regions=byId(net.regions);
  const guide=new Map(Object.entries(data.cell_index)), {X,support}=hostEvidence;
  const edges=new Map(net.links.map(e=>[e.source+"~"+e.target,e]));
  const isCell=k=>k.startsWith("cell.");
  const label=k=>nodes.get(k).name;
  const viewOf=k=>isCell(k)?"cells":"functions";
  const counterpart=(k,pair)=>pair.split("~").find(t=>t!==k);
  const nameOf=k=>T.get(k).label;
  const all=[...guide.keys()], cells=all.filter(isCell), functions=all.filter(k=>!isCell(k));
  const audit=data.cell_evidence, evidence=audit.links;
  const pairs=Object.keys(evidence).sort((a,b)=>{
    const r=evidence[a], s=evidence[b];
    return nodes.get(r.function).family.localeCompare(nodes.get(s.function).family)||
      nameOf(r.function).localeCompare(nameOf(s.function))||nameOf(r.cell).localeCompare(nameOf(s.cell));
  });
  const modeNames={cells:"Cells",functions:"Functions",links:"Links"};
  const lists={cells,functions,links:pairs};
  const filters=["Controlled","Over time","Group comparison","RNA screen only","No measured cell link"];
  const newControl=r=>r.prior&&!r.prior.role&&r.role;
  const previous="v"+audit.review.edition.replace(/\.0$/,"");
  const gapFilter=previous+" gaps", gainedFilter="New since "+previous;
  const verdicts=Object.keys(audit.assessments);
  const linkFilters={
    "No control":r=>!r.role,
    [gapFilter]:r=>r.gap,
    [gainedFilter]:r=>r.gap&&r.role,
    "New controls":newControl,
    "One report":r=>r.reports.length===1,
    "Multiple controlled reports":r=>r.controlled.length>1,
    ...Object.fromEntries(verdicts.map(label=>[label,r=>r.comparisons.some(c=>c.assessment===label)])),
    "Related outcome":r=>r.related.length,
    "Shared study ID":r=>r.shared,
    "Controlled":r=>r.role,
    "Input varied":r=>r.role==="Input varied",
    "Response measured":r=>r.role==="Response measured"
  };
  const countLinks=keys=>Object.fromEntries(Object.entries(linkFilters).map(([f,check])=>
    [f,keys.filter(p=>check(evidence[p])).length]));
  const totals=countLinks(pairs);
  const normalize=s=>fold(s.replace(/[δΔ]/g," delta ")).replaceAll(" ","");
  const index=new Map(all.map(k=>{
    const r=guide.get(k), partners=unique([r.partner,...r.pairs.map(p=>counterpart(k,p))]);
    const keys=[k,...partners];
    return [k,normalize([k,r.group,termIndex(keys),...keys.map(label),O.get(r.observation).outcome].join(" "))];
  }));

  function url(values){
    const params=new URLSearchParams();
    for(const key of ["view","group","filter","q","pick","via","result"]){
      if(values[key] && !(key==="view"&&values[key]==="cells"))params.set(key,values[key]);
    }
    return "#network/cells"+(params.size?"?"+params:"");
  }
  function entry(k){
    if(guide.has(k))return `<a class="map-open-record" href="${url({pick:k})}">${isCell(k)?"Explore functions measured with this cell":"Explore this function and its cells"} ${icon("arrow")}</a>`;
    if(regions.has(k))return `<a class="map-open-record" href="${url({view:"functions",group:k})}">Cells studied in these functions ${icon("arrow")}</a>`;
    return "";
  }
  const measured=pair=>support.get(pair).filter(({b})=>b.fit!=="Related readout");
  const linkIndex=new Map(pairs.map(pair=>{
    const r=evidence[pair], keys=[r.cell,r.function];
    const details=measured(pair).flatMap(({x,b})=>[x.title,x.change,x.reference,
      ...b.observations.map(id=>O.get(id).outcome)]);
    const review=r.gap?[r.gap.note,r.gap.focus,O.get(r.gap.focus).source,O.get(r.gap.focus).outcome]:[];
    return [pair,normalize([pair,termIndex(keys),...keys.map(label),...r.reports,...r.studies,...review,
      ...[...r.comparisons,...r.related].flatMap(c=>[c.assessment,c.first,c.second,c.note,c.sampling,
        ...[c.first,c.second].flatMap(id=>[O.get(id).source,O.get(id).contrast,sourceLabel(S.get(O.get(id).source))])]),
      ...r.reports.map(id=>sourceLabel(S.get(id))),...details].join(" "))];
  }));
  const labelCount=(n,word)=>n+" "+word+(n===1?"":"s");
  const status=r=>!r.role?"No control":newControl(r)?"New control":"Controlled";
  const depth=r=>labelCount(r.reports.length,"report")+" · "+labelCount(r.studies.length,"study ID");
  const preferred=(r,filter)=>filter==="Related outcome"&&r.related.length?r.related[0]:
    r.comparisons.find(c=>c.assessment===filter)||r.comparisons[0];
  const lead=(r,state={view:"links"})=>{
    const result=verdicts.includes(state.filter)?preferred(r,state.filter)?.first:
      [gapFilter,gainedFilter].includes(state.filter)&&r.role&&r.gap?r.gap.focus:r.example;
    return url({...state,pick:r.cell,via:r.function,result});
  };
  function reportComparison(pair,c){
    const ids=[c.first,c.second];
    const names=ids.map(id=>sourceLabel(S.get(O.get(id).source))).join(" / ");
    return `<a class="map-line cell-compare" data-assessment="${esc(c.assessment)}" href="${esc(hostEvidence.linkedPair(pair,ids).url(ids))}">
      <span>${esc(c.assessment)}<small>${esc(names)}</small><small>${esc(c.note)}</small>
        <small class="cell-open">Compare the results and samples</small></span>${icon("right")}</a>`;
  }
  function review(pair,filter){
    const r=evidence[pair], gap=r.gap, first=preferred(r,filter);
    const more=r.comparisons.filter(c=>c!==first);
    const record=(id,text)=>`<a href="#network/o/${id}">${esc(text)} · ${esc(sourceLabel(S.get(O.get(id).source)))}</a>`;
    return `${gap?`<div class="cell-gap" data-open="${!r.role}">
      <b>${previous} gap · ${r.role?"Control added":"Still open"}</b>
      <span>${esc(gap.note)}</span>${record(gap.example,"Earlier result")}
      ${record(gap.focus,r.role?"Controlled result":gap.fit==="Related readout"?gap.fit:"Uncontrolled result")}
      </div>`:""}
      ${first?reportComparison(pair,first):""}
      ${more.length?`<details class="cell-more"><summary>${labelCount(more.length,"more report pair")}</summary>
        ${join(more,c=>reportComparison(pair,c))}</details>`:""}
      ${join(r.related.filter(c=>c!==first),c=>reportComparison(pair,c))}`;
  }
  function onMap(pair){
    const r=evidence[pair];
    if(!r)return "";
    return `<a class="map-line cell-summary" href="${esc(lead(r))}"><span>${status(r)} · ${depth(r)}
      <small>Inspect this cell–function link</small></span>${icon("right")}</a>${review(pair)}`;
  }
  function coverage(){
    const show=(filter,text)=>`<a href="${esc(url({view:"links",filter}))}">${text}</a>`;
    return `<h2>Cell and function links</h2>
      <p>Of ${show("",pairs.length+" measured links")}, ${show("Controlled",totals.Controlled+" have controls")}.
      Investigators varied the named input on ${show("Input varied",totals["Input varied"])} and measured a response
      on ${show("Response measured",totals["Response measured"]+" more")}.
      Of the ${show(gapFilter,totals[gapFilter]+" gaps in "+previous)},
      ${show(gainedFilter,totals[gainedFilter]+" gained a control")} and
      ${show("No control",totals["No control"]+" still lack one")} in this atlas.</p>
      <p>${show("One report",totals["One report"]+" links have a single report")}.
      ${show("Multiple controlled reports",totals["Multiple controlled reports"]+" have multiple controlled reports")}.
      Inspect ${show("Independent agreement","independent agreement")}, ${show("Separate collections","separate collections")}
      and ${show("Shared study","shared studies")}. Different IDs can include the same donors.</p>`;
  }
  function summary(pair,filter,showReview=true){
    const r=evidence[pair];
    if(!r)return "";
    const items=measured(pair);
    const ctrl=r.role?`${labelCount(r.controlled.length,"controlled report")} · ${labelCount(r.controlled_studies.length,"study ID")}`:
      "This link has no controlled comparison in the atlas.";
    return `<div class="cell-depth"><b>${depth(r)} overall</b>
      <span>${ctrl}</span>
      ${newControl(r)&&!r.gap?`<span>Control added since v${esc(audit.edition)}</span>`:""}
      ${r.shared?"<span>Some reports share a study ID.</span>":""}
      ${r.reports.length>1?"<span>Different IDs can still include the same people.</span>":""}
      <details class="cell-sources"><summary>Study IDs and reports</summary>
        ${join(r.studies,study=>{
          const rows=items.filter(({b})=>O.get(b.observations[0]).study===study);
          const sources=unique(rows.map(({b})=>O.get(b.observations[0]).source));
          return `<div>${esc(study)}${join(sources,id=>{
            const controlled=rows.some(({x,b})=>x.group==="Controlled"&&O.get(b.observations[0]).source===id);
            return `<a href="#network/s/${id}">${esc(sourceLabel(S.get(id)))} · ${controlled?"Controlled":"Other design"}</a>`;
          })}</div>`;
        })}
      </details>
      ${showReview?review(pair,filter):""}</div>`;
  }
  function example(k,via,result){
    const row=guide.get(k), incoming=row.pairs.find(pair=>counterpart(k,pair)===via);
    if(!incoming)return row;
    // A cell and a function can feature different studies of the same link.
    // A result in a shared URL must belong to a measurement on this exact link.
    const matches=measured(incoming);
    const chosen=matches.find(({b})=>b.observations.includes(result));
    if(chosen)return {partner:via,pair:incoming,experiment:chosen.x.id,observation:result};
    const reverse=guide.get(via);
    if(reverse.pair===incoming)return {...reverse,partner:via};
    if(incoming===row.pair)return row;
    const {x,b}=matches.find(({x})=>x.group==="Controlled")||matches[0];
    return {partner:via,pair:incoming,experiment:x.id,observation:b.observations[0]};
  }
  function profile(k,via,result,state){
    const r=guide.get(k), t=T.get(k), {partner,pair,experiment,observation}=example(k,via,result);
    const o=O.get(observation), x=X.get(experiment), e=edges.get(pair), src=S.get(o.source);
    const b=measured(pair).find(item=>item.x===x&&item.b.observations.includes(o.id)).b;
    const others=b.observations.filter(id=>id!==o.id);
    const alternate=measured(pair).filter(item=>item.x!==x);
    const related=r.pairs.map(p=>counterpart(k,p));
    const reviewing=state.view==="links";
    return `${reviewing?review(pair,state.filter):""}<p class="map-intro">${esc(t.definition)}</p>
      ${t.apart?`<p class="map-note">${esc(t.apart)}</p>`:""}
      ${r.screen_only||guide.get(partner)?.screen_only?'<p class="cell-caution">RNA screen only. The cells were studied in a mixture. A change in RNA cannot establish a direct signal or a protein response.</p>':""}
      ${!r.pairs.length?'<p class="cell-caution">No measured cell link. The comparison below concerns a different level of the map.</p>':""}
      <h3>Example · ${esc(x.group)}</h3>
      <a class="map-line cell-on-map" href="#network/${pair}"><span>${esc(label(e.source))} ${hostEvidence.arrow[e.kind]} ${esc(label(e.target))}
        <small>${esc(e.verb)} · ${esc(b.fit)} · View link on map</small></span>${icon("join")}</a>
      ${summary(pair,state.filter,!reviewing)}
      <p>${esc(b.scope)}</p>
      <div class="cell-result">
        <p>${esc(o.contrast)}</p>
        <a class="map-line" href="#network/o/${o.id}"><span>${esc(o.outcome)}
          <small>${esc(o.estimate)}</small></span>${icon("right")}</a>
        <div class="cell-sample">
          <p><b>What was counted</b> ${esc(o.denominator)}</p>
          <p><b>When</b> ${esc(o.window)}</p>
        </div>
        <p>${esc(o.uncertainty)}</p>
        <p>${esc(o.qualification)}</p>
        ${join(others,id=>`<a class="map-line" href="#network/o/${id}"><span>${esc(O.get(id).outcome)}
          <small>${esc(O.get(id).estimate)}</small></span>${icon("right")}</a>`)}
        <a class="map-open-record" href="#network/experiment/${x.id}">Full comparison ${icon("arrow")}</a>
        <a class="cell-paper" href="#network/s/${src.id}">${esc(sourceLabel(src))} · ${esc(o.access)}</a>
        ${src.notice?`<p class="notice">${esc(src.notice)}</p>`:""}
      </div>
      ${alternate.length&&r.pairs.length?`<h3>Other comparisons on this link</h3>
        ${join(alternate,({x,b})=>`<a class="map-line cell-alternate" href="${esc(url({...state,pick:k,via:partner,result:b.observations[0]}))}">
          <span>${esc(x.title)}<small>${esc(x.group)} · ${esc(sourceLabel(S.get(O.get(b.observations[0]).source)))}</small></span>
          ${icon("arrow")}</a>`)}`:""}
      ${related.length?`<h3>${isCell(k)?"Linked functions":"Linked cells"} <span>${related.length}</span></h3>
        ${join(related,u=>`<a class="map-line" href="${esc(url({...(u===partner?state:{}),pick:u,via:k,result:u===partner?observation:""}))}"><span>${esc(nameOf(u))}
          <small>${u===partner?"Follow this link in reverse":"Explore this comparison"}</small></span>${icon("right")}</a>`)}`:""}
      <a class="map-open-record" href="#network/${k}">All map connections ${icon("arrow")}</a>
      <a class="map-open-record" href="#term/${k}">Dictionary and identifiers ${icon("arrow")}</a>`;
  }
  function groupOf(k){return isCell(k)?guide.get(k).group:nodes.get(k).family;}
  function render(box,params){
    const pick=guide.has(params.get("pick"))?params.get("pick"):"";
    const via=params.get("via"), result=params.get("result");
    const chosen=pick&&guide.get(pick).pairs.find(pair=>counterpart(pick,pair)===via);
    const byLink=params.get("view")==="links"&&(!pick||!!chosen);
    const view=byLink?"links":pick?viewOf(pick):params.get("view")==="functions"?"functions":"cells";
    const byCell=view==="cells", keys=lists[view];
    const groups=new Map((byCell?cells:functions).map(k=>[groupOf(k),guide.get(k).group]));
    const section=k=>groupOf(byLink?evidence[k].function:k);
    const controls=byLink?Object.keys(linkFilters):filters.filter(v=>v!==(byCell?"No measured cell link":"RNA screen only"));
    const state={view,q:params.get("q")||"",group:groups.has(params.get("group"))?params.get("group"):"",
      filter:controls.includes(params.get("filter"))?params.get("filter"):""};
    const active=box.querySelector("#cell-filters")?.contains(document.activeElement)?document.activeElement:null;
    const field=active?.name, offset=active?.selectionStart, before=box.querySelector(".cell-scroll");
    const same=before?.dataset.list===url(state);
    const top=same?before.scrollTop:0;
    const needle=normalize(state.q);
    const scope=keys.filter(k=>(!state.group||section(k)===state.group)&&
      (!needle||(byLink?linkIndex:index).get(k).includes(needle)));
    const counts=byLink&&scope.length!==pairs.length?countLinks(scope):totals;
    const hits=scope.filter(k=>{
      if(byLink)return !state.filter||linkFilters[state.filter](evidence[k]);
      const r=guide.get(k);
      return (!state.filter||state.filter===X.get(r.experiment).group||
        (state.filter==="RNA screen only"&&r.screen_only)||(state.filter==="No measured cell link"&&!r.pairs.length));
    });
    const blocks=grouped(hits,k=>[section(k)]);
    const option=(value,name,selected)=>`<option value="${esc(value)}"${value===selected?" selected":""}>${esc(name)}</option>`;
    function linkRow(pair){
      const r=evidence[pair], href=esc(lead(r,state)), c=preferred(r,state.filter);
      return `<a class="cell-row cell-pair" data-key="${pair}" href="${href}"${chosen===pair?' aria-current="true"':""}>
        <span class="cell-name"><b>${esc(nameOf(r.cell))}</b><small>${depth(r)}</small></span>
        <span>${esc(nameOf(r.function))}</span>
        <span class="cell-support"><span><b data-status="${status(r)}">${status(r)}</b>
          <small>${r.role?esc(r.role)+" · "+labelCount(r.controlled.length,"report"):esc(measured(pair)[0].x.design)}</small>
          ${c?`<small class="cell-verdict">${esc(c.assessment)}</small>`:""}</span>
          ${icon("right")}</span></a>`;
    }
    function row(k){
      const r=guide.get(k), sample=O.get(r.observation), x=X.get(r.experiment);
      const lead=url({...state,pick:k});
      return `<div class="cell-row" data-key="${k}"${pick===k?' aria-current="true"':""}>
        <a class="cell-name" href="${esc(lead)}" title="${esc(nameOf(k))}">
          <b>${esc(nameOf(k))}</b>${r.screen_only?"<small>RNA screen only</small>":""}</a>
        <div class="cell-links">${r.pairs.length?join(r.pairs,p=>{
          const u=counterpart(k,p);
          return `<a href="${url({pick:u,via:k})}" title="${esc(nameOf(u))}">${esc(label(u))}</a>`;
        }):'<span>No measured cell link</span>'}</div>
        <a class="cell-example" href="${esc(lead)}"><span>${esc(sample.outcome)}
         <small>${esc(x.group)} · ${esc(sourceLabel(S.get(sample.source)))}</small></span>${icon("right")}</a>
      </div>`;
    }
    const shortcut=(filter,label)=>`<a class="cell-shortcut" href="${esc(url({...state,filter}))}">${label} (${counts[filter]})</a>`;
    const help=verdicts.includes(state.filter)?audit.assessments[state.filter]+" A link can have several report pairs.":
      state.filter==="Related outcome"?"These pairs agree on a neighboring outcome. They are excluded from the controlled report count for the link.":
      [gapFilter,gainedFilter].includes(state.filter)?`These links lacked a control in ${previous}. Open a row to inspect both results and the limits of the comparison.`:
      "A control can test another input while measuring this response. Reports can share participants. No control means none is mapped here.";
    box.innerHTML=`<div class="cell-heading"><h2>Cells and functions</h2>
      <nav aria-label="Start with">${join(Object.entries(modeNames),([key,name])=>
        `<a href="${url({view:key})}"${key===view?' aria-current="true"':""}>${name} <b>${lists[key].length}</b></a>`)}
      </nav></div>
      <form id="cell-filters" data-view="${view}" role="search" aria-label="Cells and functions">
        <input type="search" name="q" value="${esc(state.q)}" aria-label="Cell, function or readout" placeholder="${byLink?"Find a cell, function, readout or report":"Find a cell, function or readout"}" autocomplete="off">
        <select name="group" aria-label="Group"><option value="">${byCell?"All cell groups":"All families"}</option>
          ${join([...groups],([key,name])=>option(key,name,state.group))}</select>
        <select name="filter" aria-label="${byLink?"Link evidence":"Featured comparison"}"><option value="">${byLink?"All evidence":"All examples"}</option>
          ${join(controls,v=>option(v,byLink?(v==="New controls"?"New since v"+audit.edition:v)+" ("+counts[v]+")":v,state.filter))}</select>
      </form>
      <div class="cell-status"><b aria-live="polite">${hits.length} of ${byLink&&state.filter?scope.length:keys.length}</b>
        ${byLink?state.filter?`<span>${esc(state.filter)} · ${hits.filter(k=>evidence[k].role).length} controlled among matches</span>`:
          `<span>${counts.Controlled} controlled</span>${shortcut(gapFilter,gapFilter)}${shortcut("Multiple controlled reports","Compare reports")}`:
          `<a class="cell-all-links" href="${url({view:"links"})}">Review ${pairs.length} measured links</a>`}
        ${state.filter||state.group||state.q?`<a href="${url({view})}">Clear filters</a>`:""}
      </div>
      <div class="cell-scroll" tabindex="0" data-list="${esc(url(state))}" aria-label="Measured relationships">
        <div class="cell-columns${byLink?" cell-pair-head":""}"><span>${byCell||byLink?"Population or state":"Function"}</span>
          <span>${byLink?"Function":byCell?"Linked functions":"Linked cells"}</span><span>${byLink?"Controlled comparison":"Featured readout"}</span></div>
        ${join([...blocks],([g,list])=>`<section><h3>${esc(groups.get(g))} <span>${list.length}</span></h3>${join(list,byLink?linkRow:row)}</section>`)}
        ${!hits.length?`<p>No entries match. <a href="${url({view})}">Show all ${view}</a></p>`:""}
      </div>
      <p class="cell-help">${byLink?
        esc(help):
        "Filters apply to featured examples. Choose a name for the comparison or follow a link to switch directions. Cells can be sources, responders or targets."}</p>`;
    const panel=box.querySelector(".cell-scroll");
    function reveal(){
      panel.scrollTop=top;
      const selected=panel.querySelector("[aria-current]");
      if(selected){
        const r=selected.getBoundingClientRect(), frame=panel.getBoundingClientRect();
        if(r.top<frame.top+36||r.bottom>frame.bottom)panel.scrollTop+=r.top-frame.top-Math.max(40,(panel.clientHeight-r.height)/2);
      }
      if(field){
        const input=box.querySelector("#cell-filters").elements.namedItem(field);
        input?.focus({preventScroll:true});
        if(input&&offset!=null)input.setSelectionRange(offset,offset);
      }
    }
    return {title:pick?nameOf(pick):"",family:pick?nodes.get(pick).family:"",kind:byLink?"Measured link":byCell?"Cell guide":"Function guide",
      body:pick?profile(pick,via,byLink&&!result?evidence[chosen].example:result,byLink?state:{}):"",cellState:state,field,focus:panel,reveal};
  }
  function bind(box,signal){
    const update=form=>url({view:form.dataset.view,
      ...Object.fromEntries(new FormData(form))});
    box.addEventListener("submit",e=>{e.preventDefault();location.hash=update(e.target);},{signal});
    box.addEventListener("change",e=>{
      if(e.target.tagName==="SELECT")location.hash=update(e.target.form);
    },{signal});
    box.addEventListener("input",e=>{
      if(e.target.name!=="q"||e.isComposing)return;
      const hash=update(e.target.form);
      if(location.hash!==hash){history.replaceState(null,"",hash);route();}
    },{signal});
  }
  return {entry,render,bind,url,onMap,coverage};
})();
