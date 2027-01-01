// Runs only in the standalone test copy built by reader_check.py.
function checkPages() {
  const check=(ok,why)=>{if(!ok) throw new Error(why)};
  const $=sel=>main.querySelector(sel), all=sel=>[...main.querySelectorAll(sel)];
  const errors=[], links=new Set();
  let pages=0;
  function checkSize(path){
    if(main.scrollWidth>main.clientWidth+1)errors.push("overflow "+path+" "+(main.scrollWidth-main.clientWidth));
  }
  function jump(path, checkOverflow=true) {
    route("#"+path);
    check($("h1") && !$("h1").textContent.includes("unavailable"),"bad page "+path);
    check(!/(>undefined<|\/undefined"|nan%|>\[object Object\])/i.test(main.innerHTML),"undefined on "+path);
    check(unique(all("[id]").map(e=>e.id)).length===all("[id]").length,"duplicate IDs "+path);
    if(checkOverflow) checkSize(path);
    all("a[href^='#']").forEach(a=>links.add(a.getAttribute("href")));
    pages++;
  }
  { // record
    for (const [prefix,list] of [["o",observations],["source",studies],["term",terms],["archive",inventory],["pilot",pilot],["events",eventTopics],["settings",profiles],["disorders",disorders],["followup",followup],["registry",registrations]]) {
      for(const item of list){
        jump(prefix+"/"+item.id);
        const chart=prefix==="o" && plots[item.id];
        if(!chart) continue;
        const bars=all(".mini .bar"), values=chart.values.map(v=>Number(v.replaceAll(",","")));
        const scale=chart.label.includes("%") ? 100 : Math.max(...values);
        check(bars.length===values.length,"missing chart group "+item.id);
        bars.forEach((bar,i)=>{
          check(bar.querySelector("span").textContent===chart.groups[i],"plot label "+item.id);
          check(bar.querySelector("b").textContent===chart.values[i],"plot value "+item.id);
          const width=parseFloat(bar.querySelector("i i").style.width);
          check(Math.abs(width-100*values[i]/scale)<.001,"plot scale "+item.id);
        });
      }
    }
  }
  { // reader
    for (const [prefix,list] of [["case",clinical],["family",families],["tissues",families]]) for(const item of list)jump(prefix+"/"+item.id);
    jump("synthesis");
    check(all("a[href^='#synthesis/']").length===families.length,"worked comparison index");
    for(const r of synthesis){
      jump("synthesis/"+r.id);
      check(main.innerText.includes(r.answer) && main.innerText.includes(r.change) &&
        r.observations.every(id=>$("a[href='#o/"+id+"']")) &&
        r.followup.every(id=>$("a[href='#followup/"+id+"']")),"incomplete comparison "+r.id);
      jump("family/"+r.id);
      check($("a[href='#synthesis/"+r.id+"']") &&
        all(".source-limit").length===C.get(r.id).sections.filter(s=>s.source_limit).length,"chapter notes "+r.id);
    }
    for (const [name,expected] of [
      ["support=includes",q=>members(q).some(o=>o.access==="Abstract")],
      ["support=none",q=>members(q).every(o=>o.access!=="Abstract")],
      ["support=includes&pairAccess=beyond",q=>members(q).some(o=>o.access==="Abstract") && !q.focus.abstract_arms.length],
      ["pairAccess=abstract",q=>q.focus.abstract_arms.length>0],
      ["pairAccess=both",q=>q.focus.abstract_arms.length===2],
      ["pairAccess=beyond",q=>!q.focus.abstract_arms.length],
      ["pairAccess=pending",q=>q.focus.corrections.length>0],
      ["pairRelation=Earlier+measurement",q=>q.focus.relation==="Earlier measurement"],
      ["link=Shared+trial&pairRelation=Different+study+labels",q=>q.link==="Shared trial" && q.focus.relation==="Different study labels"]
    ]) {
      jump("questions?"+name);
      check(main.innerText.includes(entries.filter(expected).length+" of "+entries.length+" records"),"pair filter "+name);
    }
    jump("questions?support=both");
    check(main.innerText.includes(entries.filter(r=>r.abstract_arms.length===2).length+" of "+entries.length+" records"),
      "abstract arm filter");
    for(const category of ["trial","safety","course"]) {
      jump("questions?clinicalScope="+category);
      const total=entries.filter(r=>r.clinical_limit===category || (category==="safety" && r.clinical_limit==="trial")).length;
      check(total>0 && main.innerText.includes(total+" of "+entries.length+" records"),"clinical scope "+category);
    }
    jump("tissues");
    check(all(".cases a").length===families.length && all("#all-sites .chip").length===terms.filter(t=>t.type==="tissue or compartment").length &&
      all("#all-cells .chip").length===terms.filter(t=>t.type==="cell or cell state").length,"tissue directory");
    for(const panel of tissuePanels){
      jump("tissues/"+panel.family.id);
      check(all(".specimen").length===panel.observations.length, "tissue sources "+panel.family.id);
      check(main.innerText.includes(panel.anatomy.limit),"tissue limits");
    }
    for(const q of entries) {
      jump("q/"+q.id);
      if(q.scope_note)check(main.innerText.includes(q.scope_note),"assay caution "+q.id);
      if(q.paired_with)check(main.innerText.includes("same two featured results"),"reused pair "+q.id);
      check(all(".evidence details").length===q.observations.length,"evidence "+q.id);
      const r=q.focus, chosen=$(".selected-reading");
      check(chosen && chosen.textContent.includes(r.reading) && chosen.textContent.includes(r.change) &&
        chosen.textContent.includes(r.relation) && chosen.querySelector("a[href='#compare/"+r.host+","+r.clinical+"']") &&
        [r.host,r.clinical].every(id=>chosen.querySelector("a[href='#o/"+id+"']").textContent.includes(O.get(id).access)) &&
        r.corrections.every(id=>chosen.querySelector("a[href='#source/"+id+"']")),"selected pair "+q.id);
      if(q.source_limit) check(main.innerText.includes(q.source_limit),"source limits "+q.id);
      if(workedQuestion.has(q.id)) check($("a[href='#synthesis/"+q.family+"']"),"worked link "+q.id);
      if(q.link==="Individual follow-up"){
        const pairs=followup.filter(r=>r.questions.includes(q.id) && edition.earlier.includes(r.timing));
        const direct=all(".connection a[href^='#compare/']");
        check(pairs.length && direct.length===pairs.length && pairs.every(r=>
          direct.some(a=>a.getAttribute("href")==="#compare/"+r.measurement+","+r.clinical && a.textContent.includes(r.timing))),
        "individual comparison and timing "+q.id);
      }
      for(const b of all("[data-jump]")){
        b.click();
        check(document.getElementById(b.dataset.jump).open,"jump "+q.id);
      }
      const expand=$("[data-expand]");
      if ($(".evidence details:not([open])")) expand.click();
      checkSize("expanded "+q.id);
      check(!$(".evidence details:not([open])"),"expand "+q.id);
      expand.click();
      check(!$(".evidence details[open]"),"collapse "+q.id);
    }
    for(const hash of [...links]){
      if(!hash.startsWith("#compare/")) continue;
      jump(hash.slice(1));
      const expected=entries.filter(q=>hash===pairUrl([q.focus.host,q.focus.clinical]));
      for(const q of expected) check($(".selected-reading a[href='#q/"+q.id+"']") &&
        main.textContent.includes(q.focus.change),"pair backlink "+q.id);
    }
    for(const q of entries.filter(q=>q.id==="replacement" || q.id==="replacement-endpoints")){
      jump("compare/"+q.focus.clinical+","+q.focus.host);
      check($(".selected-reading a[href='#q/"+q.id+"']") && main.textContent.includes(q.focus.reading),
        "reverse pair backlink "+q.id);
    }
    selected.splice(0);
    jump("functions");
    for(const path of ["coverage","questions","pathogen","clinical","host","context","inventory","sources","registries","vocabulary","dictionary","search?q=IgG"]) jump(path);
  }
  { // features
    for(const p of ["functions","clinical","coverage","host","pathogen","context","sources","registries","vocabulary","dictionary","inventory","questions","search"])jump(p);
    jump("coverage");
    check($('a[href="#network/cells?view=links&filter=No+control"]')?.textContent.includes("6 still lack one")&&
      $('a[href="#network/cells?view=links&filter=v0.10+gaps"]')?.textContent.includes("25 gaps")&&
      $('a[href="#network/cells?view=links&filter=New+since+v0.10"]')?.textContent.includes("19 gained a control")&&
      $('a[href="#network/cells?view=links&filter=Independent+agreement"]'),
      "missing link control counts");
    const guide=all(".function-coverage a").map(a=>a.hash.slice("#network/".length));
    const functions=terms.filter(t=>t.type==="function");
    check(guide.length===functions.length&&functions.every(t=>guide.includes(t.id)),"function guide");
    for(const k of Object.keys(data.experimental_review.functions)){
      const note=T.get(k).measurement;
      check($(".ex-review-functions a[href='#network/"+k+"']") &&
            $(".ex-review-functions a[href='#network/experiment/"+note.experiment+"']"),"missing review "+k);
      check($(".ex-review-functions").textContent.includes(note.reason),"missing review limit "+k);
    }
    for(const group of ["arrows","other","unmapped","related","steps"])
      check($("a[href='#network/experiments?review="+group+"']"),"missing review filter "+group);
    check(!main.textContent.includes("undefined"),"coverage headings");
    const comparisons=data.network.experiments;
    const summary=$(".ex-coverage");
    check(summary.scrollWidth<=summary.clientWidth+1,"experiment table overflow");
    const coverageRows=all(".ex-coverage tbody tr");
    check(coverageRows.length===families.length+1,"experimental coverage rows");
    for(const [i,tr] of coverageRows.entries()){
      const f=families[i]?.id;
      const rows=comparisons.filter(x=>!f||x.family===f);
      const listed=rows.flatMap(x=>x.results.map(r=>O.get(r.observation)));
      const marked=unique(rows.flatMap(x=>x.links.filter(b=>b.fit!=="Related readout").map(b=>b.source+"~"+b.target)));
      const values=[...tr.querySelectorAll("td")].map(td=>Number(td.textContent));
      check(values[0]===rows.length && values[3]===listed.length && values[4]===unique(listed.map(o=>o.source)).length
        && values[5]===marked.length,"wrong experimental coverage "+f);
      for(const link of tr.querySelectorAll("a")){
        const url=new URLSearchParams(link.hash.split("?")[1]);
        check((url.get("family")||"")===(f||"") && hostEvidence.directory(url).rows.length===Number(link.textContent),
          "wrong experiment filter "+link.hash);
      }
    }
    const reviewed=all("a[href*='?recheck=']").map(link=>[link.getAttribute("href").slice(1),link.textContent]);
    check(all(".review-panel").length===3 && reviewed.length>0,"evidence review");
    check(all(".review-panel a[href^='#q/']").length===data.verification.pairs.length,"original pairs");
    check(all(".review-panel a[href^='#o/']").length===data.verification.pairs.flatMap(r=>r.original).length,"original results");
    const populationLinks = all(".population tbody a").map(link=>[link.getAttribute("href").slice(1),link.textContent]);
    check(all(".population tbody tr").length===families.length+1,"population rows");
    for(const [href,expected] of [...populationLinks,...reviewed]){
      jump(href,false);
      check($("#result-list [role=status]").innerText.split(" ")[0]===expected,"wrong coverage filter "+href);
    }
    const searches=[
      "pathogen?q=CVID","pathogen?q=shingles","pathogen?event=og.clostridioides-difficile","pathogen?event=og.cytomegalovirus",
      "pathogen?state=drug.canakinumab","host?site=cell.nk","host?q=ANC","host?q=IL-1%CE%B2","questions?link=HOST+only","sources?access=Abstract",
      "dictionary?q=plasmablast","search?q=vedolizumab","search?q=8490166","search?q=neutrophil",
      "pathogen?endpointFilter=Reactivation","pathogen?frameFilter=Course+in+diagnosed+cases","dictionary?vocabulary=UBERON","search?q=HGNC%3A6018",
      "sources?mesh=Infant","host?age=Older+adults","pathogen?age=Children+and+adolescents&family=F02","host?registered=yes","pathogen?location=Italy","sources?family=F02&age=Older+adults",
      "settings?family=F04","settings?q=transplant","registries?register=ISRCTN","sources?q=ISRCTN65360827"
    ];
    for(const s of searches){
      jump(s);
      const count=Number($("#result-list [role=status]").innerText.split(" ")[0]);
      check(count>0,"no results "+s);
    }
    jump("interventions");
    check($("#result-list [role=status]").innerText.startsWith(interventions.length+" "),"intervention count");
    jump("interventions?scope=idsa&q=ruxolitinib");
    check(all("#result-list a[href^='#term/']").length===2,"routes for one ingredient");
    jump("interventions?clinicalRole=Shared+background&q=tacrolimus");
    check($("a[href='#term/drug.tacrolimus']"),"shared treatment");
    jump("interventions?scope=host&hostRole=Measurement+probe");
    check($("a[href='#term/pt.oral-cholera-vaccine']"),"single-arm probe");
    jump("term/pt.vedolizumab");
    check($(".intervention a[href='#compare/gut-dendritic,bowel-tested']") &&
      $(".intervention a[href='#pathogen?state=pt.vedolizumab']"),"treatment guide connections");
    jump("disorders");
    check(all("a[href^='#disorders/']").length===11,"disorders index");
    jump("disorders/iuis-05");
    check(all(".condition").length===5 && $("a[href='#compare/lad-cd18,lad-admissions']"),"phagocyte readings");
    jump("term/state.22q");
    check($("a[href='#disorders/iuis-10']"),"chromosomal disorders reference");
    jump("search?q=VEXAS");
    check($("a[href='#disorders/iuis-11']"),"search includes phenocopies");
    jump("events");
    check($("#result-list [role=status]").innerText.startsWith(eventTopics.length+" "),"clinical topic count");
    jump("events?family=F08&q=CMV");
    check($("a[href='#events/cmv']"),"topic filter");
    jump("events/sars-cov-2");
    const covid=Topics.get("sars-cov-2");
    check(all(".evidence details").length===topicRows(covid).length,"topic detail");
    check($("#ev-community-variant summary").innerText.includes(T.get("event.covid-pcr").label),"endpoint match");
    jump("pathogen?topic=sars-cov-2");
    check(["clarity-test","vroom-infections","renal-care-december","community-symptoms","phosp-recovery"].every(k=>$("#ev-"+k)),"topic filter");
    jump("pathogen?topic=tb&topicRole=Part+of+a+broader+result");
    check($("#ev-themba-condition") && !$("#ev-yoo-tb"),"same-topic role");
    jump("term/event.ulcer-recurrence");
    check($("a[href='#events/wounds']"),"dictionary to outcome");
    jump("o/cart-infections-late");
    check($("a[href='#events/meningitis']"),"event from observation");
    jump("settings");
    check($("#result-list [role=status]").innerText.startsWith(profiles.length+" "),"profile count");
    const profile=Profiles.get("tonsil-history");
    jump("settings/"+profile.id);
    check(all(".evidence details").length===profile.observations.length,"profile detail");
    jump("pathogen?profile="+profile.id);
    check(all(".evidence details").length===profile.observations.length &&
      profile.observations.every(k=>$("#ev-"+k)),"profile filter");
    jump("term/site.tonsil");
    check($("a[href='#settings/tonsil-history']"),"dictionary to clinical setting");
    jump("o/tonsil-episodes");
    check($("a[href='#settings/tonsil-history']"),"observation to clinical setting");
    jump("followup");
    check(all("a[href^='#followup/']").length===followup.length,"follow-up index");
    for(const r of followup){
      jump("compare/"+r.clinical+","+r.measurement);
      check($("a[href='#followup/"+r.id+"']") && main.innerText.includes(r.limit),"follow-up link from comparison "+r.id);
    }
    selected.splice(0);
    jump("followup/kidney-cmv");
    check(all(".trace-step").length===2 && $("a[href='#o/cmv-disease']") &&
       $("a[href='#compare/cmv-reactivity,cmv-disease']"),"follow-up comparison");
    jump("q/transplant-response");
    check($("a[href='#followup/kidney-cmv']"),"individual follow-up");
    jump("pilot");
    check(all("a[href^='#pilot/']").length===18,"pilot index");
    jump("pilot/F04a");
    check($("a[href='#o/renal-care-matched']") && $("a[href*='34671782']"),"pilot preprint");
    jump("pathogen?q=F04a");
    check($("#ev-renal-care-matched"),"pilot lookup");
    jump("inventory?mapped=no");
    check($("#result-list [role=status]").innerText.startsWith("10 "),"reference inventory");
    jump("archive/C1-O3");
    check(main.innerText.includes("revised consensus") && main.querySelector('a[href="#q/post-graft-infection"]'),"reference reason or clinical link");
    jump("archive/P01-C3");
    check(main.querySelectorAll(".evidence details").length===4,"historical split");
    jump("pathogen?q=CVID");
    check($("#ev-cvid-viral") && !$("#ev-cvid-diary"),"clinical vs context");
    jump("pathogen?event=og.cytomegalovirus");
    check(!$("#ev-P02-P3"),"CMV indexed as C difficile");
    jump("host");
    $("#filter").value="glyphtest1234";
    $("#filter").dispatchEvent(new Event("input",{bubbles:true}));
    check($(".empty"),"no empty state");
    $("[data-reset]").click();
    for (let n=0; $("[data-more]") && n<observations.length; n++) $("[data-more]").click();
    check(all(".evidence details").length===observations.filter(o=>o.arm==="HOST").length,"clean filters");
    jump("search?q=%3Csvg%20onload%3Dalert(1)%3E");
    check(!main.querySelector("svg[onload]"),"unsafe search markup");
    jump("q/neutrophil-supply");
    $("[data-pick]").click();check(!queue.hidden,"compare queue");
    jump("o/P01-P1");$("[data-pick]").click();check(queue.querySelector("a.call"),"compare button");
    jump(queue.querySelector("a.call").getAttribute('href').slice(1));
    check($(".comparison").innerText.includes("share a study label"),"same study denied");
    check($('.comparison').innerText.includes("6.10 vs 0.21"),"no result");
    check(queue.hidden,"compare queue visible");
    const tray=selected.join(","), net=data.network;
    for(const [key,rows] of hostEvidence.support){
      const ids=rows.flatMap(({b})=>b.observations);
      if(ids.length<2)continue;
      jump("compare/"+ids.slice(0,2).join(",")+"?link="+key);
      const options=all("[data-side='0'] option");
      const prefixes=new Set(options.map(o=>o.textContent.slice(0,20).toLowerCase()));
      check(options.length===ids.length && prefixes.size===ids.length,"ambiguous short choices "+key);
      check(options.every(o=>o.textContent.includes(O.get(o.value).outcome)),"missing outcome "+key);
    }
    for(const [key,r] of Object.entries(data.cell_evidence.links))for(const c of [...r.comparisons,...r.related]){
      jump("compare/"+[c.first,c.second].join(",")+"?link="+key);
      const reading=()=>[c.note,c.assessment,c.sampling].every(s=>$(".cell-reading")?.textContent.includes(s));
      check(reading(),"missing cell comparison note "+key);
      jump($("[data-swap]").hash.slice(1));
      check(reading(),"swap lost cell comparison note "+key);
      const other=all("[data-side='0'] option").find(o=>o.value!==c.first&&
        ![...r.comparisons,...r.related].some(v=>[c.first,o.value].every(i=>[v.first,v.second].includes(i))));
      if(other){
        jump("compare/"+[c.first,other.value].join(",")+"?link="+key);
        check(!$(".cell-reading"),"note leaked to different pair "+key);
      }
    }
    for(const r of net.path_examples){
      const step=r.id+"/"+(net.paths.find(p=>p.id===r.id).points.indexOf(r.source)+1);
      const pair=r.source+"~"+r.target, suffix="?link="+pair+"&step="+step;
      const ids=[r.first,r.second], bindings=net.experiments.flatMap(x=>x.links).filter(b=>b.source===r.source&&b.target===r.target);
      const choices=bindings.flatMap(b=>b.observations).sort().join(",");
      jump("compare/"+ids.join(",")+suffix);
      check(selected.join(",")===tray && queue.hidden,"lost tray "+r.id);
      check($(".ex-insight").textContent.includes(r.reading) && $(".return").hash==="#network/path/"+step,"lost path "+r.id);
      check(all(".ex-result").length===2 && all(".ex-pickers select").length===2,"missing linked comparison "+r.id);
      all(".ex-result").forEach((box,i)=>{
        const id=ids[i], b=bindings.find(b=>b.observations.includes(id)), field=$("[data-side='"+i+"']");
        check(box.dataset.observation===id && box.innerText.includes(b.scope) &&
          box.querySelector(".ex-fit").dataset.fit===b.fit && box.innerText.includes(O.get(id).estimate),"bad fit "+id);
        check(field.value===id && [...field.options].map(o=>o.value).sort().join(",")===choices &&
          [...field.options].every(o=>o.disabled===(o.value===ids[1-i])),"bad choices "+id);
      });
      jump($("[data-swap]").hash.slice(1));
      check($(".ex-result").dataset.observation===r.second && $(".ex-insight").textContent.includes(r.reading),
        "swap lost its reading "+r.id);
    }
    jump("compare/cord-expanded-anc,cord-expanded-treated?link=cell.hspc~fn.maintain-neutrophil-supply&step=F04/2");
    check(!$(".ex-insight") && $(".return").hash==="#network/cell.hspc~fn.maintain-neutrophil-supply",
      "unrelated example or step");
    check($(".ex-relation").textContent.includes("same study label") &&
      $(".ex-result").textContent.includes("Registry results"),"missed shared study or registry");
    jump("compare/cf-layer,cf-particles?link=site.cilia~fn.clear-surfaces");
    check(!$(".link-results") && $(".comparison"),"attached a sibling result to the wrong arrow");
    selected.splice(0);
    const extract=csvRows(observations);
    check(extract.split("\r\n").length===observations.length+1 && !extract.includes("[object Object]"),"CSV");
    check(extract.includes("NCT04038047") && extract.includes("CVID") && extract.includes("study_setting"),"CSV incomplete");
    check(extract.includes("corroboration") && extract.includes("recheck") && extract.includes("DailyMed"),"review CSV");
    const historical=O.get("felty-history"), marrow=O.get("felty-marrow");
    check(!csvRows([historical]).includes("reference 59") && csvRows([marrow]).includes("reference 59"),
      "marrow check assigned to clinical history");
    check(csvRows([O.get("ulcer-activity")]).includes("Study context only"),"missing context label");
    check(csvRows([O.get("switch-test")]).includes("Figure 1E discussion") &&
      !csvRows([O.get("switch-phenotype")]).includes("Figure 1E discussion"),"separate phenotype and response sources");
    jump("o/felty-history");
    check(!main.querySelector(".reference a[href*='academia.edu/19871553']"),"unrelated result check");
    jump("o/felty-marrow");
    check(main.querySelector(".reference a[href*='academia.edu/19871553']"),"missing result check");
    check(extract.includes("topic_roles") && extract.includes("tb=Part of a broader result"),"topic CSV");
    check(csvValue("=A1").charCodeAt(1)===39, "formula escaping");
    jump("family/F12");
  }
  for(const hash of links){
    const [prefix,key] = hash.slice(1).split("?")[0].split("/");
    if(prefix==="network")check(immuneMap.valid(hash.slice(9)),"bad network link "+hash);
    else if(key&&prefix==="compare")check(key.split(",").every(k=>O.has(k)),"bad pair "+hash);
    else if(key)check(({q:Q,o:O,term:T,archive:H,pilot:Pilot,events:Topics,settings:Profiles,disorders:Disorders,followup:Followup,source:S,family:F,tissues:F,case:Cases,registry:R,synthesis:Synthesis})[prefix]?.has(key),"bad target "+hash);
    else check(["functions","host","context","pathogen","dictionary","clinical","registries","inventory","questions","coverage","sources","search","vocabulary","tissues","pilot","events","settings","disorders","interventions","followup","synthesis"].includes(prefix),"unknown index "+hash);
  }
  jump("functions");
  check(errors.length===0,errors.slice(0,9).join(", "));
  return pages+" views and "+links.size+" internal links";
}

async function checkExports() {
 const expect=(ok,v)=>{if(!ok)throw new Error(v)};
 route("#coverage");
 const files=new Map();
 let blob;
 const originalURL=URL.createObjectURL,originalClick=HTMLAnchorElement.prototype.click;
 URL.createObjectURL=b=>{blob=b;return "blob:local";};
 HTMLAnchorElement.prototype.click=function(){files.set(this.download,blob)};
 try {
   for(const btn of main.querySelectorAll("[data-download]"))btn.click();
   route("#pathogen?frameFilter=Course+in+diagnosed+cases");
   main.querySelector("[data-export-list]").click();
 } finally {URL.createObjectURL=originalURL; HTMLAnchorElement.prototype.click=originalClick;}
 expect(files.size===3,'files');
 const records=JSON.parse(await files.get("ikhis-"+edition.version+".json").text());
 expect(JSON.stringify(records)===JSON.stringify(data),"incomplete JSON");
 const csv=await files.get("ikhis-"+edition.version+".csv").text();
 const lines=csv.trim().split(/\r?\n/);
 const headers=lines.shift().split(',');
 expect(lines.length===records.observations.length,"row count");
 const fromLine=line=>Object.fromEntries([...line.matchAll(/"((?:""|[^"])*)"(?:,|$)/g)].map((m,i)=>[headers[i],m[1].replaceAll('""','"')]));
 const rows=lines.map(fromLine);
 const roles=grouped(records.topics.flatMap(t=>Object.entries(t.uses).flatMap(
   ([role,ids])=>ids.map(id=>({id,topic:t.id,role})))),r=>[r.id]);
 for(let i=0;i<lines.length;i++){
    const row=rows[i], o=observations[i];
    expect(Object.keys(row).length===headers.length,'column length '+i);
    expect(Object.entries(o.context).every(([k,v])=>row[k]===v),'missing filters '+i);
    expect(row.source===o.source && row.id===o.id && row.title===S.get(o.source).title,"source "+row.id);
    const profile=profileByObs.get(o.id);
    expect(row.profile===(profile?.id||"") && row.profile_name===(profile?.name||"") && row.profile_group===(profile?.group||""),"profile "+i);
    const outcomes=roles.get(o.id)||[];
    expect(row.clinical_topics===outcomes.map(r=>r.topic).join(" ") &&
      row.topic_roles===outcomes.map(r=>r.topic+"="+r.role).join("|"),"topic and role "+i);
    expect(row.questions===relatedTo(o).map(q=>q.id).join(" "),'question '+i);
    const x=data.network.experiments.find(x=>x.results.some(r=>r.observation===o.id));
    expect(row.experiment_id===(x?.id||""),"experiment "+i);
    const areas=unique([...relatedTo(o).map(q=>q.family),...(x?[x.family]:[])]);
    expect(row.families===areas.join(" ")&&areas.length>0,"families "+i);
    expect(row.locator===o.locator && row.access===o.access,"access "+i);
    expect(row.corroboration===(o.corroboration||""),"supplementary evidence "+i);
    expect(row.recheck===(records.verification.labels[records.verification.records[o.id]]||""),"review "+i);
    expect(row.terms===o.terms.join(" "),"terms "+i);
    const src = S.get(o.source);
    expect(row.reading===(src.reading||"") && row.pending_correction===(src.pending_correction?"true":""), "correction "+i);
    const checked=(src.checks||[]).filter(c=>!c.results?.length || c.results.includes(o.id));
    const links=row.checks ? row.checks.split("|") : [];
    expect(links.length===checked.length &&
      checked.every((c,j)=>links[j].endsWith(" · "+c.url)), "verification "+i);
    expect(row.estimate===o.estimate || row.estimate==="'"+o.estimate,"estimate "+i);
    expect(row.arm===o.arm && row.url===S.get(o.source).url,"record "+i);
 }
 const filtered=await files.get("ikhis-"+edition.version+"-pathogen.csv").text();
 const subset=filtered.trim().split(/\r?\n/).slice(1).map(fromLine);
 const target=rows.filter(o=>o.arm==='PATHOGEN' && o.frame==="Course in diagnosed cases");
 expect(JSON.stringify(subset)===JSON.stringify(target) && subset.length>40, "incomplete filtered export");
 expect(headers.length===59,"export fields");
 route("#functions");
 return rows.length+" observations, "+headers.length+" fields, "+subset.length+" filtered rows";
}

(async()=>{
  const status = document.getElementById("test-report");
  try {
    const result = checkPages() + ". Downloads checked for " + await checkExports();
    status.textContent = "Reader checks passed at " + innerWidth + " px. " + result + ".";
    console.log(status.textContent);
  } catch (error) {
    status.textContent = "Reader check failed. " + error.message;
    status.style.color = "#a34a2c";
    console.error(error);
  }
})();
