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
  const pairCount=cells.reduce((n,k)=>n+guide.get(k).pairs.length,0);
  const modeNames={cells:"Cells",functions:"Functions"};
  const filters=["Controlled","Over time","Group comparison","RNA screen only","No measured cell link"];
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
  function profile(k,via,result){
    const r=guide.get(k), t=T.get(k), {partner,pair,experiment,observation}=example(k,via,result);
    const o=O.get(observation), x=X.get(experiment), e=edges.get(pair), src=S.get(o.source);
    const b=measured(pair).find(item=>item.x===x&&item.b.observations.includes(o.id)).b;
    const others=b.observations.filter(id=>id!==o.id);
    const alternate=measured(pair).filter(item=>item.x!==x);
    const related=r.pairs.map(p=>counterpart(k,p));
    return `<p class="map-intro">${esc(t.definition)}</p>
      ${t.apart?`<p class="map-note">${esc(t.apart)}</p>`:""}
      ${r.screen_only||guide.get(partner)?.screen_only?'<p class="cell-caution">RNA screen only. The cells were studied in a mixture. A change in RNA cannot establish a direct signal or a protein response.</p>':""}
      ${!r.pairs.length?'<p class="cell-caution">No measured cell link. The comparison below concerns a different level of the map.</p>':""}
      <h3>Example · ${esc(x.group)}</h3>
      <a class="map-line cell-on-map" href="#network/${pair}"><span>${esc(label(e.source))} ${hostEvidence.arrow[e.kind]} ${esc(label(e.target))}
        <small>${esc(e.verb)} · ${esc(b.fit)} · View link on map</small></span>${icon("join")}</a>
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
        ${join(alternate,({x,b})=>`<a class="map-line cell-alternate" href="${url({pick:k,via:partner,result:b.observations[0]})}">
          <span>${esc(x.title)}<small>${esc(x.group)} · ${esc(sourceLabel(S.get(O.get(b.observations[0]).source)))}</small></span>
          ${icon("arrow")}</a>`)}`:""}
      ${related.length?`<h3>${isCell(k)?"Linked functions":"Linked cells"} <span>${related.length}</span></h3>
        ${join(related,u=>`<a class="map-line" href="${url({pick:u,via:k,result:u===partner?observation:""})}"><span>${esc(nameOf(u))}
          <small>${u===partner?"Follow this link in reverse":"Explore this comparison"}</small></span>${icon("right")}</a>`)}`:""}
      <a class="map-open-record" href="#network/${k}">All map connections ${icon("arrow")}</a>
      <a class="map-open-record" href="#term/${k}">Dictionary and identifiers ${icon("arrow")}</a>`;
  }
  function groupOf(k){return isCell(k)?guide.get(k).group:nodes.get(k).family;}
  function render(box,params){
    const pick=guide.has(params.get("pick"))?params.get("pick"):"";
    const view=pick?viewOf(pick):params.get("view")==="functions"?"functions":"cells";
    const byCell=view==="cells", keys=byCell?cells:functions;
    const groups=new Map(keys.map(k=>[groupOf(k),guide.get(k).group]));
    const controls=filters.filter(v=>v!==(byCell?"No measured cell link":"RNA screen only"));
    const state={view,q:params.get("q")||"",group:groups.has(params.get("group"))?params.get("group"):"",
      filter:controls.includes(params.get("filter"))?params.get("filter"):""};
    const active=box.querySelector("#cell-filters")?.contains(document.activeElement)?document.activeElement:null;
    const field=active?.name, offset=active?.selectionStart, before=box.querySelector(".cell-scroll");
    const same=before?.dataset.list===url(state);
    const top=same?before.scrollTop:0;
    const needle=normalize(state.q);
    const hits=keys.filter(k=>{
      const r=guide.get(k);
      return (!state.group||groupOf(k)===state.group) && (!needle||index.get(k).includes(needle)) &&
        (!state.filter||state.filter===X.get(r.experiment).group||
        (state.filter==="RNA screen only"&&r.screen_only)||(state.filter==="No measured cell link"&&!r.pairs.length));
    });
    const blocks=grouped(hits,k=>[groupOf(k)]);
    const option=(value,name,selected)=>`<option value="${esc(value)}"${value===selected?" selected":""}>${esc(name)}</option>`;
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
    box.innerHTML=`<div class="cell-heading"><h2>Cells and functions</h2>
      <nav aria-label="Start with">${join(Object.entries(modeNames),([key,name])=>
        `<a href="${url({view:key})}"${key===view?' aria-current="true"':""}>${name} <b>${key==="cells"?cells.length:functions.length}</b></a>`)}
      </nav></div>
      <form id="cell-filters" data-view="${view}" role="search" aria-label="Cells and functions">
        <input type="search" name="q" value="${esc(state.q)}" aria-label="Cell, function or readout" placeholder="Find a cell, function or readout" autocomplete="off">
        <select name="group" aria-label="Group"><option value="">${byCell?"All cell groups":"All families"}</option>
          ${join([...groups],([key,name])=>option(key,name,state.group))}</select>
        <select name="filter" aria-label="Featured comparison"><option value="">All examples</option>
          ${join(controls,v=>option(v,v,state.filter))}</select>
      </form>
      <div class="cell-status"><b aria-live="polite">${hits.length} of ${keys.length}</b>
        <span>${pairCount} measured links across the map</span>
        ${state.filter||state.group||state.q?`<a href="${url({view})}">Clear filters</a>`:""}
      </div>
      <div class="cell-scroll" tabindex="0" data-list="${esc(url(state))}" aria-label="Measured relationships">
        <div class="cell-columns"><span>${byCell?"Population or state":"Function"}</span>
          <span>${byCell?"Linked functions":"Linked cells"}</span><span>Featured readout</span></div>
        ${join([...blocks],([g,list])=>`<section><h3>${esc(groups.get(g))} <span>${list.length}</span></h3>${join(list,row)}</section>`)}
        ${!hits.length?`<p>No entries match. <a href="${url({view})}">Show all ${view}</a></p>`:""}
      </div>
      <p class="cell-help">Choose a name to read the comparison. Follow a link to switch directions.
        Cells may be sources, responders or targets. Groups overlap. Each link has a HOST measurement, which can include a null result.</p>`;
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
    return {title:pick?nameOf(pick):"",family:pick?nodes.get(pick).family:"",kind:byCell?"Cell guide":"Function guide",
      body:pick?profile(pick,params.get("via"),params.get("result")):"",cellState:state,field,focus:panel,reveal};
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
  return {entry,render,bind,url};
})();
