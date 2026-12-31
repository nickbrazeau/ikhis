// All links refer to the same molecules, populations and HOST comparisons as the network.
const cytokineView=(()=>{
  const sc=data.cytokines, {profiles:shots,cells,rna}=sc;
  const catalog=sc.terms.concat(sc.other);
  const inputs=new Map(shots.map(s=>[s.stimulus,s])), terms=new Map(catalog.map(t=>[t.term,t]));
  const recipients=new Map(cells.map(t=>[t.term,t])), names=byId(data.network.nodes);
  const label=k=>names.get(k)?.name||"";
  const shortName=k=>k==="mol.thpo"?"TPO":label(k);
  const outputs=grouped(rna,r=>[r.target]), byInput=grouped(rna,r=>[r.stimulus]);
  const outsideRows=k=>sc.comparisons[k].map(id=>hostEvidence.X.get(id));
  const listed=k=>!terms.get(k).scope&&!inputs.has(k)&&!outputs.has(k);
  const roles={
    input:k=>inputs.has(k),output:k=>outputs.has(k),listed,
    other:k=>!!terms.get(k).scope,
    linked:k=>sc.comparisons[k].length>0,
    gap:k=>listed(k)&&!sc.comparisons[k].length
  };
  const controls=new Map(shots.map(s=>[s.experiment,s]));
  const tabNames={grid:"Cell responses",rna:"RNA changes",index:"Molecule index"};
  const pagesize=60;
  const routeBase="#network/cytokines";
  const normalized=s=>fold(s).replaceAll(" ","");
  const labels=new Map(catalog.map(t=>[t.term,[t.name||"",t.genes,label(t.term),...termWords(T.get(t.term))]
    .map(normalized)]));
  const groupNames=unique(shots.map(s=>s.group));
  const types=unique(catalog.map(t=>t.group));
  const calls={upregulated:"Up",downregulated:"Down",neither:"Neither"};
  const breadth=[["","Any response"],["yes","Meets threshold"],["no","Below threshold"],["all","All 12 met"]];
  const num=v=>Number(v.toPrecision(4)).toString().replace("-","−");
  const signed=v=>(v>0?"+":"")+num(v);
  const select=(key,title,options,value)=>`<select name="${key}" aria-label="${title}" title="${title}">
    ${join(options,([k,n])=>`<option value="${esc(k)}" ${value===k?"selected":""}>${esc(n)}</option>`)}</select>`;
  function url(s={}){
    const q=new URLSearchParams();
    for(const [k,v] of Object.entries(s)) if(v && !(k==="view"&&v==="grid")) q.set(k,v);
    return routeBase+(q.size?"?"+q:"");
  }
  const go=(s,title,cls="")=>`<a href="${esc(url(s))}" class="${cls}">${esc(title)}</a>`;
  const netLink=(k,title)=>`<a href="#network/${k}">${esc(title)} ${icon("arrow")}</a>`;
  const titleLink=(k,title)=>go(k,title,"cy-open");
  function entry(k){
    if(recipients.has(k))return titleLink({cell:k},"Compare all inputs in "+recipients.get(k).name);
    if(k==="mol.ifna")return titleLink({view:"index",group:"interferon"},"Explore individual interferons");
    if(k==="mol.chemokine")return titleLink({view:"index",group:"chemokine"},"Explore all chemokine entries");
    if(k==="read.cytokine-breadth"||k===sc.source||k==="F13")return titleLink({},"Open the Cytokine Dictionary");
    const s=inputs.get(k)||controls.get(k);
    if(s)return titleLink({signal:s.stimulus},`${label(s.stimulus)} · ${s.count} of 12 met the criterion`);
    if(outputs.has(k))return titleLink({view:"rna",target:k},`See ${outputs.get(k).length} RNA results for ${label(k)}`);
    return terms.has(k)?titleLink({view:"index",signal:k},"See this name in the molecule index"):"";
  }
  function edge(e){
    const x=inputs.get(e.source);
    if(!x)return "";
    if(x.example===e.target)return titleLink({signal:e.source,who:e.target},"Compare this cell with the other eleven");
    const row=byInput.get(e.source)?.find(r=>r.target===e.target && r.result);
    return row?titleLink({view:"rna",signal:e.source,target:e.target,row:String(row.row)},"Trace the RNA measurements"):"";
  }
  function state(params){
    const view=Object.hasOwn(tabNames,params.get("view"))?params.get("view"):"grid";
    const has=(key,all)=>all.has(params.get(key))?params.get(key):"";
    const one=(key,list)=>list.includes(params.get(key))?params.get(key):"";
    return {view,q:(params.get("q")||"").slice(0,100),cell:view==="index"?"":has("cell",recipients),
      group:view==="rna"?"":one("group",view==="index"?types:groupNames),
      call:one("call",view==="rna"?Object.keys(calls):view==="index"?Object.keys(roles):["yes","no","all"]),
      signal:has("signal",view==="index"?terms:inputs),who:view==="grid"?has("who",recipients):"",
      target:view==="rna"?has("target",outputs):"",row:view==="rna"?one("row",rna.map(r=>String(r.row))):"",
      page:view==="rna"?Math.min(Math.ceil(rna.length/pagesize),Math.max(1,parseInt(params.get("page"),10)||1)):0};
  }
  function filtered(s){
    const key=normalized(s.q), matches=k=>labels.get(k)?.some(t=>t.includes(key));
    if(s.view==="index")return catalog.filter(t=>(!s.group||s.group===t.group)&&matches(t.term)&&
      (!s.call||roles[s.call](t.term)));
    if(s.view==="rna")return rna.filter(r=>(!s.signal||s.signal===r.stimulus)&&(!s.target||s.target===r.target)&&
      (!s.cell||s.cell===r.cell)&&(!s.call||s.call===r.classification)&&(matches(r.stimulus)||matches(r.target)));
    return shots.filter(p=>{
      const count=s.cell?Number(p.values.find(v=>v.cell===s.cell).strong):p.count;
      return (!s.group||p.group===s.group) && (!s.call||(s.call==="all"?p.count===12:s.call==="yes"?count>0:count===0))
        && (matches(p.stimulus)||p.receptors.flat().some(g=>normalized(g).includes(key)));
    });
  }
  const dot=v=>`<i aria-hidden="true" class="cy-dot${v?" hit":""}"></i>`;
  const outcome=v=>v.strong?"Met criterion":"Below criterion";
  function grid(s,rows){
    let previous;
    return `<table class="cy-grid" aria-label="RNA response by input and population">
      <thead><tr><th scope="col">Stimulus</th>${join(cells,c=>`<th scope="col" class="${s.cell===c.term?"cy-col":""}">
      <a href="${esc(url({...s,cell:s.cell===c.term?"":c.term,who:""}))}" title="${esc(c.name)}" aria-label="Highlight ${esc(c.name)}">${esc(c.short)}</a></th>`)}
      <th scope="col" title="Populations meeting the criterion out of twelve">Of 12</th></tr></thead>
      <tbody>${join(rows,p=>{
        const k=p.stimulus, selected=s.signal===k, group=p.group!==previous;
        previous=p.group;
        return `${group?`<tr class="cy-group"><th colspan="14"><span>${esc(p.group)}</span></th></tr>`:""}
          <tr data-cy-key="${k}" class="${selected?"cy-chosen":""}">
          <th scope="row">${go({...s,signal:k,who:""},shortName(k)+(p.note?" *":""))}</th>
          ${join(p.values,v=>{
            const text=label(k)+" · "+recipients.get(v.cell).name+" · "+outcome(v)+" · "+num(v.magnitude);
            return `<td class="${s.cell===v.cell?"cy-col":""}"><a href="${esc(url({...s,signal:k,who:v.cell}))}"
              title="${esc(text)}" aria-label="${esc(text)}" ${selected&&v.cell===s.who?'aria-current="true"':""}>${dot(v.strong)}</a></td>`;
          })}<td class="cy-number">${p.count}</td></tr>`;
      })}</tbody></table>`;
  }
  const brief=t=>t.genes.replaceAll(",",", ");
  function directory(s,rows){
    return `<table class="cy-list cy-index" aria-label="Study roles and other human comparisons">
      <thead><tr><th>Signal</th><th>Genes</th><th>Input</th><th>RNA rows</th><th>Other tests</th><th>Map</th></tr></thead>
      <tbody>${join(rows,t=>{
        const k=t.term, n=outputs.get(k)?.length, m=sc.comparisons[k].length;
        return `<tr data-cy-key="${k}" class="${s.signal===k?"cy-chosen":""}"><th scope="row">${go({...s,signal:k},label(k))}</th>
        <td>${esc(brief(t))}</td>${t.scope?'<td colspan="2">Outside screen</td>':
          `<td>${inputs.has(k)?go({signal:k},"Yes"):"—"}</td><td>${n?go({view:"rna",target:k},n):"—"}</td>`}
        <td>${m?go({...s,signal:k},m):roles.gap(k)?go({...s,signal:k},"Gap"):t.scope?"Name only":"—"}</td>
        <td>${netLink(k,"View")}</td></tr>`;
      })}</tbody></table>`;
  }
  function table8(s,rows){
    const count=Math.ceil(rows.length/pagesize);
    s.page=Math.min(s.page,count);
    if(s.row){
      const idx=rows.findIndex(r=>String(r.row)===s.row);
      if(idx!==-1)s.page=Math.floor(idx/pagesize)+1;
    }
    const batch=rows.slice((s.page-1)*pagesize,s.page*pagesize);
    const pager=`<div class="cy-pages">${s.page>1?go({...s,page:s.page-1,row:""},"Previous"):""}
      ${s.page} / ${count} ${s.page<count?go({...s,page:s.page+1,row:""},"Next"):""}</div>`;
    return `<table class="cy-list cy-rna" aria-label="Reported RNA changes versus PBS">
      <thead><tr><th>Input</th><th>Cell</th><th>RNA</th><th title="Log₂ fold change">log₂ FC</th><th>Adj. P</th><th>Call</th></tr></thead>
      <tbody>${join(batch,r=>`<tr class="${s.row===String(r.row)?"cy-chosen":""}" data-cy-key="${r.row}">
        <td>${go({signal:r.stimulus,who:r.cell},shortName(r.stimulus))}</td>
        <td>${esc(recipients.get(r.cell).short)}</td>
        <th scope="row">${go({...s,row:r.row},label(r.target))}</th>
        <td>${signed(r.log2fc)}</td><td>${num(r.adjusted_p)}</td>
        <td>${go({...s,row:r.row},calls[r.classification],"cy-"+r.classification)}</td></tr>`)}
      </tbody></table>${count>1?pager:""}`;
  }
  const hints={
    grid:`${dot(true)} Met criterion ${dot(false)} Below <span>· 24 h vs PBS · Select a dot for magnitude</span>`,
    index:"Other tests count HOST comparisons outside the screen. A dash means no entry here.",
    rna:"Log₂ fold change vs PBS. <span>“Neither” is an author category. An unlisted row has no value here.</span><span class='cy-compact'>Open a row for adjusted P.</span>"
  };
  function outside(k){
    return hostEvidence.links(outsideRows(k),"Other human comparisons");
  }
  function source(row){
    return `<p class="map-note">Oesinghaus et al. · bioRxiv v1 · ${esc(row)}<br>
      ${netLink("s/"+sc.source,"Study and limitations")} · ${ext(sc.url,"Supplement")}</p>`;
  }
  function profile(s,p){
    const k=p.stimulus, name=label(k), c=s.who||s.cell, item=p.values.find(v=>v.cell===c);
    const n=byInput.get(k)?.length||0, list=outputs.get(k)?.length||0;
    const other={view:"rna",signal:k};
    const def=terms.get(k);
    const rows=p.values.map(v=>`<a class="cy-pair ${c===v.cell?"active":""}" href="${esc(url({...s,who:v.cell}))}">
      ${dot(v.strong)}<span>${esc(recipients.get(v.cell).name)}</span><b>${num(v.magnitude)}</b></a>`);
    const pairRows=item?byInput.get(k)?.filter(r=>r.cell===c).length:0;
    return `${item?`<div class="cy-focus"><span>${esc(recipients.get(c).name)}</span>
      <strong>${dot(item.strong)} ${outcome(item)}</strong>
      <p>Magnitude ${item.magnitude} · 24 h vs PBS</p>
      ${netLink(c,"Cell on map")} ${pairRows?go({...other,cell:c},pairRows+" RNA rows"):""}</div>`:""}
      <p class="map-intro"><b>${p.count} of 12</b> cell populations met the study’s strong RNA criterion with ${esc(name)}.</p>
      ${p.note?`<p class="cy-note">${esc(p.note)}</p>`:""}
      <p class="map-note">${esc(sc.limit)}</p>
      <div class="cy-links">${netLink(k,"Molecule on map")} ${netLink("experiment/"+p.experiment,"HOST comparison")}</div>
      ${n?titleLink(other,`${n} RNA rows after ${name}`):'<p class="map-note">Table 8 lists no RNA rows for this input.</p>'}
      ${list?titleLink({view:"rna",target:k},`${list} rows measuring ${name} RNA`):""}
      ${outside(k)}
      <h3>Population <span>Magnitude</span></h3>
      <p class="map-note">The unsigned score summarizes RNA changes within a population. Filled dots follow Table 4 independently of the rounded Table 3 scores.</p>
      <div class="cy-pairs">${rows.join("")}</div>
      <h3>Input and receptor annotations</h3>
      <p><b>${esc(brief(def))}</b> · ${esc(T.get(k).definition)}</p>
      <p class="map-note">${p.receptors.length?"Table 2 lists "+esc(p.receptors.map(r=>r.join(" + ")).join(" or "))+".":"Table 2 leaves the receptor annotation empty."}
      These are study annotations. The screen cannot attribute a change to any particular receptor or population acting alone.</p>
      ${source("Tables 2–4, row "+p.row)}`;
  }
  function readout(r){
    const t=terms.get(r.target), c=recipients.get(r.cell);
    return `<p class="map-intro">${esc(label(r.stimulus))} versus PBS · ${esc(c.name)} · 24 hours</p>
      <div class="cy-focus"><span>${esc(brief(t))} RNA</span><strong>${signed(r.log2fc)} log₂ fold change</strong>
      <p>Adjusted P = ${r.adjusted_p} · ${esc(r.classification)}</p></div>
      ${r.subunit_log2fc.length>1?`<p>Reported chain values · ${r.subunit_log2fc.map(signed).join(" / ")}</p>
      <p class="map-note">The overall value summarizes multiple transcripts. The order here follows the source. Opposing chain changes can accompany an overall zero. The protein complex was not measured.</p>`:""}
      <p class="map-note">One mixed blood-cell screen in 12 donors. RNA counts were aggregated by donor and cell population. This row gives no donor count or confidence interval. Changes can be indirect. Protein secretion and activity remain open.</p>
      ${r.classification==="neither"?'<p class="cy-note">The authors assigned neither direction. This label cannot establish equivalence, even when the adjusted P value is small.</p>':""}
      ${titleLink({signal:r.stimulus,who:r.cell},"View this input and population")}
      ${titleLink({view:"rna",target:r.target},"All RNA rows for "+label(r.target))}
      <div class="cy-links">${netLink(r.stimulus,"Input on map")} ${netLink(r.target,"Output on map")} ${netLink(r.cell,"Cell on map")}</div>
      ${r.result?netLink("o/"+r.result,"Read the illustrated result"):netLink("experiment/"+inputs.get(r.stimulus).experiment,"Parent comparison")}
      <p class="map-note">${esc(T.get(r.target).apart)}</p>${source("Table 8, row "+r.row)}`;
  }
  function indexEntry(t){
    const k=t.term, n=outputs.get(k)?.length, def=T.get(k);
    const tests=t.scope?`<p class="cy-note">Outside the Cytokine Dictionary. ${esc(t.scope)}</p>`:
      `${inputs.has(k)?titleLink({signal:k},"View this stimulus in the cell grid"):"<p>No separate input in Table 2.</p>"}
       ${n?titleLink({view:"rna",target:k},n+" reported RNA rows"):"<p>No separate RNA output in Table 8.</p>"}
       ${roles.gap(k)?'<p class="cy-note">No comparison in this atlas resolves this gene separately. A shared product cannot establish a result for this gene.</p>':""}`;
    return `<p class="map-intro">${esc(def.definition)}</p>
      <p class="map-note">${esc(def.apart)}</p>
      <p><b>${esc(brief(t))}</b> · ${esc(t.group)}</p>
      ${tests}
      <div class="cy-links">${netLink(k,"View on map")} <a href="#term/${k}">Dictionary entry ${icon("arrow")}</a></div>
      ${outside(k)}${t.scope?"":source(t.row==="-"?"Table 8 output label":"Table 6, row "+t.row)}`;
  }
  const intro=`<details class="cy-method"><summary>About the screen</summary>
    <p>One preprint, 12 healthy donors aged 34–75. The authors compared mixed peripheral blood mononuclear cells
    with PBS controls after 24 hours. Some inputs are growth factors or complement fragments. Screen groups follow Table 2.
    Receptor genes are annotations. A strong response refers to a gene-expression profile, without a sign or a claim of direct action.</p>
    <p>Of 16 annotated populations, 12 have Table 4 results. Plasmacytoid dendritic cells have magnitudes only.
    Innate lymphoid cells, plasmablasts and granulocytes are also outside this grid. A blank in Table 8 cannot establish no change.</p>
    <p>* ${esc(inputs.get("mol.cd40l").note)}</p>
    <p>${esc(sc.credit)} ${netLink("s/"+sc.source,"Source")} · ${ext(sc.url,"Workbook")} · ${ext(sc.license,"Dataset terms")}</p></details>`;
  const choices=(list,all)=>[["",all],...list.map(v=>[v,v])];
  function controlsFor(s){
    const opts=[["","All populations"],...cells.map(c=>[c.term,c.name])];
    const options=s.view==="index"?[["","All roles"],["input","Added stimulus"],["output","Measured RNA"],["listed","Listed only in screen"],
      ["other","Outside the screen"],["linked","Other human tests"],["gap","Unresolved genes"]]:
      s.view==="rna"?[["","Any RNA call"],...Object.entries(calls)]:s.cell?breadth:
        [["","All profiles"],["yes","At least one met"],["no","None met"],["all","All 12 met"]];
    const signals=xs=>[...xs].map(k=>[k,label(k)]).sort((a,b)=>a[1].localeCompare(b[1],"en",{numeric:true}));
    return `<form id="cy-filters">
       <input name="q" value="${esc(s.q)}" type="search" maxlength="100" aria-label="Search the cytokine view" placeholder="${s.view==="grid"?"Name, gene or receptor":"Name or gene"}">
       ${s.view!=="rna"?select("group","Study group",choices(s.view==="index"?types:groupNames,"All groups"),s.group):
         select("signal","Added stimulus",[["","All inputs"],...signals(inputs.keys())],s.signal)+
         select("target","RNA label",[["","All outputs"],...signals(outputs.keys())],s.target)}
       ${s.view!=="index"?select("cell","Cell population",opts,s.cell):""}
       ${select("call","Classification",options,s.call)}
       ${go({view:s.view},"Reset","cy-reset")}</form>`;
  }
  function render(box,params){
    const s=state(params), rows=filtered(s), gridMode=s.view==="grid", rnaMode=s.view==="rna";
    const picked=rows.find(r=>rnaMode?String(r.row)===s.row:(r.stimulus||r.term)===s.signal);
    const html=rows.length?(gridMode?grid(s,rows):rnaMode?table8(s,rows):directory(s,rows)):
      `<div class="cy-empty">No matching rows. ${s.view!=="index"&&s.q?go({view:"index",q:s.q},"Search the molecule index")+" · ":""}${go({view:s.view},"Clear filters")}</div>`;
    const units=gridMode?["input","inputs"]:rnaMode?["row","rows"]:["entry","entries"];
    const count=rows.length.toLocaleString("en-US")+" "+units[rows.length===1?0:1];
    const tabs=join(Object.entries(tabNames),([v,t])=>`<a href="${url({view:v})}" ${v===s.view?'aria-current="page"':""}>${t}</a>`);
    const prev=box.querySelector(".cy-scroll"), scroll=prev?.scrollTop||0, left=prev?.scrollLeft||0;
    const same=prev?.dataset.view===s.view && prev?.dataset.page===String(s.page);
    const control=document.activeElement.closest("#cy-filters")?.contains(document.activeElement)?document.activeElement:null;
    const field=control?.name, offset=field==="q"?control.selectionStart:null;
    box.innerHTML=`<div class="cy-header"><h2>${s.view==="index"?"Cytokines and related signals":"Human Cytokine Dictionary"}</h2>${intro}</div>
      <nav aria-label="Cytokine tables">${tabs}</nav>
      ${controlsFor(s)}
      <div class="cy-line"><b aria-live="polite">${count}</b><div>${hints[s.view]}</div>
        <button type="button" data-map="${rnaMode?"rna":gridMode?"matrix":"signals"}" title="Download the full table">CSV ↓</button></div>
      <div class="cy-scroll" data-view="${s.view}" data-page="${s.page}" tabindex="0" aria-label="${tabNames[s.view]}">${html}</div>
      <div class="cy-foot">${netLink("s/"+sc.source,"Oesinghaus et al. · preprint")}<span>${gridMode?"* CD40L differs in the text and table":rnaMode?"Choose an RNA label to view the source row":"183 reference entries + 3 RNA labels + "+sc.other.length+" other names"}</span></div>`;
    const container=box.querySelector(".cy-scroll");
    if(same && !field){container.scrollTop=scroll; container.scrollLeft=left;}
    function reveal(){
      if(!picked)return;
      const tr=box.querySelector(".cy-chosen"), point=tr.querySelector('[aria-current="true"]')||tr;
      const bounds=container.getBoundingClientRect(), r=point.getBoundingClientRect();
      if(r.top<bounds.top+45 || r.bottom>bounds.bottom)container.scrollTop+=r.top-bounds.top-container.clientHeight*.45;
      if(point!==tr && (r.left<bounds.left+100 || r.right>bounds.right))container.scrollLeft+=r.left-bounds.left-container.clientWidth*.56;
    }
    if(field){
      const el=box.querySelector("#cy-filters").elements.namedItem(field);
      el?.focus({preventScroll:true});
      if(el&&offset!=null)el.setSelectionRange(offset,offset);
    }
    const title=!picked?"":rnaMode?label(picked.stimulus)+" → "+label(picked.target)+" RNA":label(s.signal);
    const body=!picked?"":gridMode?profile(s,picked):rnaMode?readout(picked):indexEntry(picked);
    return {title,body,kind:tabNames[s.view],cyState:s,field,focus:container,reveal};
  }
  function bind(box,signal){
    const update=form=>{
      const view=box.querySelector(".cy-scroll").dataset.view;
      return url({view,...Object.fromEntries(new FormData(form))});
    };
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
  function csv(mode){
    const tail=["source","doi","comparison","credit","dataset_terms"];
    const common=[sc.source,sc.doi,"24 h vs PBS in mixed human PBMCs","Oesinghaus et al. 2025, bioRxiv v1",sc.license];
    let cols, rows;
    if(mode==="matrix"){
      cols=["input_id","stimulus","group","receptor_annotation","cell_id","cell","magnitude_table3","strong_table4","tables2_3_4_row","experiment","result","limit","discrepancy"];
      rows=shots.flatMap(p=>p.values.map(v=>[p.stimulus,terms.get(p.stimulus).name,p.group,
        p.receptors.map(r=>r.join(",")).join("|"),v.cell,recipients.get(v.cell).label,v.magnitude,
        v.strong,p.row,p.experiment,p.result,sc.limit,p.note]));
    }else if(mode==="rna"){
      cols=["input_id","stimulus","cell_id","cell","target_id","output_label","genes","log2fc","subunit_log2fc","adjusted_p","classification","table8_row","experiment","illustrated_result","limit"];
      rows=rna.map(r=>[r.stimulus,terms.get(r.stimulus).name,r.cell,recipients.get(r.cell).label,r.target,
        terms.get(r.target).name,terms.get(r.target).genes,r.log2fc,r.subunit_log2fc.join(","),
        r.adjusted_p,r.classification,r.row,inputs.get(r.stimulus).experiment,r.result||"","RNA only. Neither and unlisted are distinct."]);
    }else{
      cols=["term","label","source_label","genes","table6_row","group","subgroup","stimulus","rna_rows",
        "other_experiments","other_sources","scope"];
      rows=catalog.map(t=>{
        const k=t.term, tests=outsideRows(k);
        const other=unique(tests.map(x=>hostEvidence.source(x).id)).join("|");
        return [k,label(k),t.name||"",t.genes,t.row||"",t.group,t.subgroup||"",inputs.has(k),outputs.get(k)?.length||0,
          sc.comparisons[k].join("|"),other,t.scope||T.get(k).apart,
          ...(t.scope?["","","Outside the screen","IKHIS",""]:[sc.source,sc.doi,"Reference list and RNA labels",common[3],sc.license])];
      });
    }
    // Only typed numbers bypass formula protection, so negative fold changes stay numeric.
    const field=v=>typeof v==="number"?String(v):csvValue(v);
    return "\uFEFF"+[[...cols,...tail].join(","),...rows.map(row=>(mode==="signals"?row:row.concat(common)).map(field).join(","))].join("\r\n");
  }
  return {entry,edge,bind,render,csv,url,filtered,state};
})();
