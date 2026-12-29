// Readable local views of parts of the same network. Every interactive item
// keeps the id of its endpoint in the full drawing or in the evidence index.
const networkFocus=(()=>{
  const n=data.network, regions=byId(n.regions), vertices=byId(n.nodes);
  const tone=k=>"#"+regions.get(vertices.get(k).family).color;
  const region=k=>regions.get(vertices.get(k).family);
  const ink="#183a41", muted="#536a70", grey="#96abae", paper="#fbfbf8";
  const pen=document.createElement("canvas").getContext("2d");
  const font="Arial, Helvetica, sans-serif";
  const key=e=>e.source+"~"+e.target;
  const label=k=>vertices.get(k)?.name || T.get(k).label;
  const colorFor={HOST:"#086a61",PATHOGEN:"#9c4827",CONTEXT:"#52667b"};
  const fillFor={HOST:"#eef8f3",PATHOGEN:"#fcf2ea",CONTEXT:"#f3f6f9"};
  function wrap(s,max,size,weight=600){
    pen.font=weight+" "+size+"px "+font;
    const lines=[];
    let line="";
    for(const word of s.split(/\s+/)){
      if(!word)continue;
      const test=line?line+" "+word:word;
      if(pen.measureText(test).width<=max) {line=test;continue;}
      if(line) lines.push(line);
      line="";
      for(const c of word){
        if(pen.measureText(line+c).width>max){lines.push(line);line="";}
        line+=c;
      }
    }
    if(line) lines.push(line);
    return lines;
  }
  function words(x,y,lines,size,color=ink,bold=600,lineHeight=size*1.23){
    return `<text x="${x}" y="${y}" font-family="${font}" font-size="${size}" font-weight="${bold}"
      text-anchor="middle" fill="${color}">${join(lines,(s,i)=>`<tspan x="${x}" y="${y+lineHeight*(i-(lines.length-1)/2)+size*.34}">${esc(s)}</tspan>`)}</text>`;
  }
  function tile(x,y,w,h,bg,stroke,r=13){
    return `<rect class="tile" x="${x-w/2}" y="${y-h/2}" width="${w}" height="${h}" rx="${r}" fill="${bg}" stroke="${stroke}" stroke-width="1.4"/>`;
  }
  function target(k,title,content){
    return k ? `<g class="focus-item" data-target="${esc(k)}" role="link" tabindex="0" aria-label="${esc(title)}">
      <title>${esc(title)}</title>${content}</g>`:content;
  }
  function node(k,x,y,w,h,size,primary=false){
    const c=tone(k);
    return target(k,label(k),tile(x,y,w,h,primary?c:"#fff",c)+
      words(x,y,wrap(label(k),w-15,size),size,primary?"#fff":ink));
  }
  function path(d,color=grey,width=1.6,dash=""){
    return `<path d="${d}" fill="none" stroke="${color}" stroke-width="${width}" ${dash?`stroke-dasharray="${dash}"`:""}/>`;
  }
  function porthole(x,y){
    return `<circle cx="${x}" cy="${y}" r="3" fill="${paper}" stroke="${grey}" stroke-width="1.6"/>`;
  }
  function relation(e,d,x,y,dir,cx,cy,maxWidth,size,onPath=false){
    const c=e.kind==="context"||e.kind==="observation"?muted:tone(e.source);
    const dash=e.kind==="observation"?"6 5":"";
    const markers={action:'<path d="M-8 -5L0 0L-8 5"/>',restraint:'<path d="M0 -7V7"/>',
      context:'<circle r="4" fill="white"/>',observation:'<rect x="-4" y="-4" width="8" height="8" fill="white"/>'};
    const mark=`<g transform="translate(${x} ${y}) scale(${dir} 1)" fill="none" stroke="${c}" stroke-width="2.3">${markers[e.kind]}</g>`;
    const lines=wrap(e.verb,maxWidth,size);
    const ty=cy-8-lines.length*size*.59;
    const hit=tile(cx,ty,maxWidth,lines.length*size*1.22+14,"transparent","none",5);
    const name=[label(e.source),e.verb,label(e.target)].join(" ");
    return target(key(e),name+(onPath?" · "+hostEvidence.stepLabel(e):""),
      path(d,"transparent",19)+path(d,c,2,dash)+mark+hit+words(cx,ty,lines,size,c)+
      (onPath?stepStatus(e,cx,cy+18):""));
  }
  const armLabel=o=>({HOST:"HOST",PATHOGEN:"PATHOGEN",CONTEXT:"Context"})[o.arm];
  function labeled(x,y,w,h,rows,caption,color,fill,size,cap=12,k="",title=""){
    const block=(rows.length-1)*size*1.23+size;
    const content=tile(x,y,w,h,fill,color,11)+
      words(x,y-(block+9)/2,[caption],cap,color,600)+words(x,y+(cap+9)/2,rows,size,ink);
    return target(k,title,content);
  }

  // A question branches to the paired results. Source nodes stay separate
  // unless the source id itself is shared. The branches have no arrows.
  function comparison(q,center,available,height){
    const a=O.get(q.focus.host),b=O.get(q.focus.clinical);
    const arms=[a,b],same=a.source===b.source,wide=available>620;
    const w=wide?Math.min(available-24,904):Math.max(367,available-4);
    const mid=w/2, gap=wide?58:18, wd=(w-gap)/2-10;
    const x=[10+wd/2,w-10-wd/2], centerWidth=Math.min(w-30,wide?342:253);
    const size=wide?19:14, small=wide?15:12.9;
    const title=wrap(label(center),centerWidth-24,size);
    const capHeight=title.length*size*1.23+26;
    const out=arms.map(o=>wrap(o.outcome,wd-25,size));
    const src=arms.map(o=>wrap(sourceLabel(S.get(o.source)),wd-20,small));
    const cardHeight=Math.max(...out.map(l=>l.length))*1.23*size+(wide?65:43);
    const srcHeight=24+Math.max(...src.map(l=>l.length))*1.23*small;
    const spacing=wide?Math.min(106,Math.max(70,height*.156)):42;
    const first=10+capHeight/2,y1=10+capHeight,top=y1+spacing,y=top+cardHeight/2;
    const from=top+cardHeight, to=from+spacing;
    const h=to+srcHeight+10;
    const fork=y1+spacing/2;
    let g=path(`M${mid} ${y1}V${fork}M${x[0]} ${top}V${fork+12}Q${x[0]} ${fork} ${x[0]+12} ${fork}H${x[1]-12}Q${x[1]} ${fork} ${x[1]} ${fork+12}V${top}`);
    g+=node(center,mid,first,centerWidth,capHeight,size,true);
    g+=porthole(mid,fork);
    for(const i of [0,1]){
      const o=arms[i], c=colorFor[o.arm];
      const branch=`M${x[i]} ${from}V${same?from+spacing/2:to}`;
      g+=path(branch,grey,1.65,"4 4");
      g+=labeled(x[i],y,wd,cardHeight,out[i],armLabel(o)+" · "+(i?"Clinical":"Measurement"),
        c,fillFor[o.arm],size,wide?13.6:12,"o/"+o.id,o.outcome);
      if(!same) g+=words(x[i]+(wide?56:41),from+spacing/2,["Source"],small,muted,400);
    }
    if(same){
      g+=path(`M${x[0]} ${from+spacing/2}H${x[1]}M${mid} ${from+spacing/2}V${to}`,grey,1.65,"4 4");
      g+=porthole(mid,from+spacing/2);
    }
    for(const i of same?[0]:[0,1]){
      const xx=same?mid:x[i],yy=to+srcHeight/2;
      const link=tile(xx,yy,wd,srcHeight,"#fff",grey,srcHeight/2)+words(xx,yy,src[i],small,muted);
      g+=target("s/"+arms[i].source,sourceLabel(S.get(arms[i].source)),link);
    }
    return {g,w,h,caption:"One question · Two selected measurements · "+(same?"One source":"Two sources")};
  }

  // Preserve the subject and object even when a neighbor is drawn to
  // the left, or several incoming and outgoing edges share a small screen.
  function neighbors(k,connections,available){
    const wide=available>=760 && connections.length>=2;
    const large=available>610;
    const w=wide?Math.min(available-24,1050):large?Math.min(available-12,700):Math.max(420,available-6);
    const margin=12, cw=wide?w*.205:w*.274, tw=wide?w*.188:w*.296;
    const axis=wide?w/2:margin+cw/2;
    const size=large?16:14, verb=large?14:12.5;
    const left=[],right=[];
    // Split evenly first, then prefer upstream on the left.
    const order=[...connections].sort((a,b)=>Number(a.source===k)-Number(b.source===k));
    if(wide) left.push(...order.splice(0,Math.floor(order.length/2)));
    right.push(...order);
    const count=right.length;
    const termHeight=id=>(large?22:14)+wrap(label(id),(id===k?cw:tw)-16,size).length*size*1.23;
    const other=e=>e.source===k?e.target:e.source;
    const span=Math.max(...connections.map(e=>termHeight(other(e))))+(large?39:13);
    const ch=Math.max(termHeight(k),count*9+12);
    const compact=!large && count>4;
    const pitch=e=>Math.max(43,termHeight(other(e))+10);
    const h=compact?right.reduce((n,e)=>n+pitch(e),0)+10:Math.max(count*span,ch+32);
    let g="";
    for(const [side,items] of [[-1,left],[1,right]]){
      const end=side>0?w-margin-tw/2:margin+tw/2;
      const start=axis+side*(cw/2+5);
      const edge=end-side*(tw/2+5);
      const distance=Math.abs(start-edge);
      const bend=Math.min(38,distance*.23);
      const area=distance-bend-12;
      const cx=(start+edge+side*bend)/2;
      let cursor=5;
      for(const [i,e] of items.entries()){
        const id=other(e),dx=i-(items.length-1)/2;
        const y=compact?cursor+pitch(e)/2:h/2+dx*span,sy=h/2+dx*9;
        cursor+=pitch(e);
        const step=(items.length-1)/2-Math.abs(dx);
        const turnX=start+side*(10+step*6);
        const d=y===sy?`M${start} ${sy}H${edge}`:`M${start} ${sy}H${turnX}V${y}H${edge}`;
        const outgoing=e.source===k;
        g+=relation(e,d,outgoing?edge:start,outgoing?y:sy,outgoing?side:-side,cx,y,area,verb);
        g+=node(id,end,y,tw,termHeight(id),size);
      }
    }
    g+=node(k,axis,h/2,cw,ch,size,true);
    return {g,w,h,caption:"Direct connections · Select a line to read the relationship"};
  }
  function pair(e,available){
    const wide=available>600;
    const w=wide?Math.min(available-24,918):Math.max(439,available-4);
    const size=wide?19:15;
    const keys=[e.source,e.target], area=w*(wide ? .322 : .305);
    const sides=[area/2+10,w-area/2-10];
    const shared=region(e.source)===region(e.target);
    const span=6+Math.max(...keys.map(k=>wrap(label(k),area-16,size).length))*size*1.23;
    const nodeHeight=span+24;
    const y=(wide?176:118)+nodeHeight/2,s=wide ? .9 : .6;
    const x1=sides[0]+area/2+6,x2=sides[1]-area/2-6;
    let g=relation(e,`M${x1} ${y}H${x2}`,x2,y,1,w/2,y,x2-x1-12,wide?16:13);
    for(const [i,k] of (shared?[e.source]:keys).entries()){
      const fam=region(k),x=shared?w/2:sides[i];
      const name=wrap(fam.title,shared?w-28:area+3,wide?16:12.5);
      const icon=`<use href="#art-${fam.id}" transform="translate(${x} ${wide?62:41}) scale(${s}) translate(-82 -63)"/>`;
      g+=target(fam.id,fam.title,icon+words(x,wide?140:94,name,wide?16:12.5,tone(k)));
    }
    for(const [i,k] of keys.entries()){
      g+=node(k,sides[i],y,area,nodeHeight,size);
    }
    const h=y+nodeHeight/2+16;
    return {g,w,h,caption:"Select a concept for its other connections"};
  }


  function stepStatus(e,x,y){
    const c=hostEvidence.controlled(e);
    return `<g class="step-status">${tile(x,y,110,22,c?"#dcefe7":"#f4e9d9","none",6)}
      ${words(x,y,[hostEvidence.stepLabel(e)],12,c?"#12594e":"#784321")}</g>`;
  }
  function chain(links,available,height){
    const ids=[links[0].source,...links.map(e=>e.target)];
    const vertical=available<600 || height>available*.95;
    if(vertical){
      const w=Math.min(520,Math.max(available,358)),mid=w/2;
      const size=height>460?17:15, dy=height>460?92:67, hh=height>460?45:36;
      const wd=Math.min(w-20,340),top=hh/2+7;
      const h=2*top+dy*links.length;
      let g=join(ids,(id,i)=>node(id,mid,top+dy*i,wd,hh,size,i===0));
      for(const [i,e] of links.entries()){
        const a=top+dy*i+hh/2+3,b=top+dy*(i+1)-hh/2-4;
        const c=tone(e.source);
        const head=e.kind==="context"?'M-3 0a3 3 0 1 0 6 0a3 3 0 1 0-6 0':
          e.kind==="restraint"?"M-7 0H7":"M-4 -6L0 0L4 -6";
        const mark=`<g transform="translate(${mid} ${b})">${path(head,c,2.1)}</g>`;
        const hit=tile(mid,(a+b)/2,wd,b-a+6,"transparent","none");
        g+=target(key(e),e.verb+" · "+hostEvidence.stepLabel(e),hit+path(`M${mid} ${a}V${b}`,c,2)+mark+
          words(mid+85,(a+b)/2,[e.verb],height>460?14:12.5,c)+stepStatus(e,mid-85,(a+b)/2));
      }
      return {g,w,h,caption:"Select a step to inspect its meaning"};
    }
    // A two-row serpentine diagram leaves space for the relationship verb.
    const cols=Math.ceil(ids.length/2), w=Math.min(1070,Math.max(available,cols*306));
    const margin=14,wd=w/cols*.535,head=(w-2*margin-wd)/(cols-1);
    const dy=194,top=72,hh=78;
    const centers=ids.map((id,i)=>[margin+wd/2+head*(i<cols?i:2*cols-1-i),i<cols?top:top+dy]);
    let g=join(ids,(id,i)=>node(id,...centers[i],wd,hh,17,i===0));
    if(ids.length%2){
      const family=region(ids[0]),xx=centers[0][0];
      g+=target(family.id,family.title,
        `<use href="#art-${family.id}" transform="translate(${xx} ${top+dy-12}) scale(.76) translate(-82 -63)"/>`+
        words(xx,top+dy+52,[family.title],14,tone(ids[0])));
    }
    for(const [i,e] of links.entries()){
      const [x,y]=centers[i],[ex,ey]=centers[i+1];
      if(y===ey){
        const d=Math.sign(ex-x), a=x+d*(wd/2+6), b=ex-d*(wd/2+6);
        g+=relation(e,`M${a} ${y}H${b}`,b,y,d,(a+b)/2,y,Math.abs(b-a)-10,15,true);
      }else{
        const a=y+hh/2+6,b=ey-hh/2-6,c=tone(e.source);
        const head=e.kind==="context"?"M-4 0a4 4 0 1 0 8 0a4 4 0 1 0-8 0":
          e.kind==="restraint"?"M-8 0H8":"M-5 -8L0 0L5 -8";
        const mark=`<g transform="translate(${x} ${b})">${path(head,c,2.3)}</g>`;
        g+=target(key(e),e.verb+" · "+hostEvidence.stepLabel(e),path(`M${x} ${a}V${b}`,c,2)+mark+
          tile(x-82,(a+b)/2,170,52,"transparent","none")+words(x-86,(a+b)/2-11,[e.verb],15,c)+
          stepStatus(e,x-86,(a+b)/2+12));
      }
    }
    return {g,w,h:top*2+dy,caption:"Select a step to inspect its meaning"};
  }

  // Records fan out only to their actual tags, source, or reported results.
  // A neutral dotted line is catalog membership, never an effect.
  function records(k,items,available,height,page){
    const wide=available>610, size=wide?16:14;
    const w=wide?Math.min(available-24,856):Math.max(358,available-6);
    const gap=wide?58:24, wd=(w-gap)/2-12, x=[12+wd/2,w-12-wd/2];
    const mid=w/2, src=k.startsWith("s/"), obs=k.startsWith("o/");
    const record=src?S.get(k.slice(2)):obs?O.get(k.slice(2)):T.get(k);
    const head=src?sourceLabel(record):obs?record.outcome:record.label;
    const source=obs?S.get(record.source):null;
    const category=src?"Source":obs?"Reported by "+(sourceLabel(source).length>36?source.id:sourceLabel(source)):"Dictionary term";
    const block=src||obs?w-40:Math.min(w-50,430);
    const title=wrap(head,block-22,size+1);
    const step=wide?6:height<484?2:4, count=items.length;
    const start=Math.min(page*step,Math.floor((count-1)/step)*step);
    const rows=items.slice(start,start+step);
    const line=title.length*(size+1)*1.23+43;
    let g=labeled(mid,10+line/2,block,line,title,category,ink,"#f2f6f4",size+1,wide?13:12,
      obs?"s/"+record.source:"",category);
    let top=line+(wide?46:32);
    let prev=line+10;
    for(let i=0;i<rows.length;i+=2){
      const pair=rows.slice(i,i+2);
      const info=pair.map(d=>obs?{key:d.id,name:label(d.id),kind:d.type,bg:"#fff",c:vertices.has(d.id)?tone(d.id):muted}:
        {key:"o/"+d.id,name:d.outcome,kind:armLabel(d)+" result",bg:fillFor[d.arm],c:colorFor[d.arm]});
      const names=info.map(d=>wrap(d.name,wd-23,size));
      const tall=Math.max(...names.map(lines=>lines.length))*size*1.23+(wide?50:39);
      const yy=top+tall/2;
      g+=path(`M${mid} ${prev}V${yy}M${mid-gap/2} ${yy}H${mid+(info.length===2?gap/2:0)}`,grey,1.7,"4 3");
      g+=porthole(mid,yy);
      for(const [j,d] of info.entries()){
        g+=labeled(x[j],yy,wd,tall,names[j],d.kind,d.c,d.bg,size,wide?12.2:12,d.key,d.name);
      }
      prev=yy;
      top+=tall+(wide?18:10);
    }
    const what=obs?"Indexed concepts":src?"Results in this source":"Results tagged with this term";
    return {g,w,h:top,caption:what,page:start/step,pages:Math.ceil(count/step),
      range:(start+1)+"–"+(start+rows.length)+" of "+count};
  }
  // Keep the landmarks selectable when the filter panel occupies
  // half a phone screen. Counts use contrasts and never imply sample size.
  function families(counts,available,height) {
    const tall=height>available*.96, byRow=grouped(n.regions,r=>[r.row]);
    const longest=Math.max(...[...byRow.values()].map(row=>row.length));
    const cols=tall?byRow.size:longest, rows=tall?longest:byRow.size;
    const w=Math.max(available,cols*103),cw=w/cols;
    const dy=Math.min(151,Math.max(86,height/rows)), h=rows*dy;
    let g="";
    for(const r of regions.values()){
      const place=r.col+(longest-byRow.get(r.row).length)/2;
      const x=((tall?r.row:place)+.5)*cw,y=((tall?place:r.row)+.5)*dy;
      const n=counts.get(r.id)?.length||0;
      const size=Math.min(16,Math.max(12,cw*.105)), lines=wrap(r.title,cw-8,size);
      const c=n?"#"+r.color:muted;
      const s=Math.min(.65,(dy-2.6*size-7)/126);
      const center=y-size*1.24, right=x+s*68;
      g+=target(r.id,r.title+" · "+total(n,"comparison"),
        tile(x,y,cw-5,dy-5,n?"#fff":paper,"none",8)+
        `<use href="#art-${r.id}" opacity="${n?1:.28}" transform="translate(${x-5} ${center}) scale(${s}) translate(-82 -63)"/>`+
        `<circle cx="${right}" cy="${center-dy*.11}" r="11" fill="${c}" stroke="#fff" stroke-width="1.5"/>`+
        words(right,center-dy*.11,[String(n)],12,"white")+
        words(x,y+dy/2-size*1.43,lines,size,n?ink:muted));
    }
    return {g,w,h,caption:"Select a family to filter the comparisons"};
  }

  function measuredLinks(matches,markers,available,height,page) {
    const wide=available>610, w=wide?Math.min(available-28,895):Math.max(420,available-5);
    const step=wide?94:79, size=wide?17:14, side=w*.294, mid=w/2;
    const count=Math.max(2,Math.floor((height-100)/step));
    page=Math.min(page,Math.ceil(matches.length/count)-1);
    const start=page*count, items=matches.slice(start,start+count);
    const x=side+14, end=w-x;
    let g="";
    for(const [i,e] of items.entries()){
      const y=step*(i+.5), tag=markers.get(key(e));
      for(const [k,pos] of [[e.source,side/2+6],[e.target,w-side/2-6]]){
        const ht=wrap(label(k),side-15,size).length*size*1.23+20;
        g+=node(k,pos,y,side,ht,size);
      }
      g+=relation(e,`M${x} ${y}H${end}`,end,y,1,mid,y,end-x-12,wide?15:13);
      g+=target(key(e),tag,tile(mid,y+17,end-x-6,23,"#ebf4f1","none",5)+
        words(mid,y+17,[tag],wide?13:11.7,colorFor.HOST));
    }
    return {g,w,h:step*items.length,page,pages:Math.ceil(matches.length/count),
      range:(start+1)+"–"+(start+items.length)+" of "+matches.length,caption:"Select a relationship for its exact measurements"};
  }

  // The fork encodes the study contrast independently of the biological
  // arrows. Links on the full chart are highlighted only for mapped roles.
  function experiment(x,available,height){
    const wide=available>620, compact=height<407;
    const w=wide?Math.min(available-30,866):Math.max(365,available-8);
    const mid=w/2, gap=wide?56:25, side=mid-gap/2-10;
    const size=wide?18:14, cap=wide?14:12, step=size*1.23;
    const pad=compact?34:wide?54:43, space=compact?28:wide?78:48;
    const top=12, names=[x.change,x.reference].map(s=>wrap(s,side-24,size));
    const conditions=pad+step*Math.max(...names.map(t=>t.length));
    const origin=top+conditions, junction=origin+space/2;
    const resultWidth=wide?w*.78:w-48, lineX=(w-resultWidth)/2-13;
    const cue={Higher:"↑",Lower:"↓",Earlier:"←",Faster:"→",Mixed:"↕",Inconclusive:"?"};
    const center=[side/2+10,w-side/2-10];
    let g="",y=origin+space;
    for(const i of [0,1]){
      const label=i?"Reference":"Condition";
      g+=labeled(center[i],top+conditions/2,side,conditions,names[i],label,
        i?muted:colorFor.HOST,i?"#fff":fillFor.HOST,size,cap);
      g+=path(`M${center[i]} ${origin}V${junction}H${mid}`);
    }
    g+=path(`M${mid} ${junction}V${y}`)+porthole(mid,junction);
    let prev=y;
    for(const [i,r] of x.results.entries()){
      const o=O.get(r.observation), rows=wrap(o.outcome,resultWidth-30,size);
      const ht=pad+step*rows.length, cy=y+ht/2;
      if(x.results.length>1){
        const start=i?`M${lineX} ${prev}`:`M${mid} ${y}H${lineX}`;
        g+=path(`${start}V${cy}H${lineX+13}`,grey,1.5,"4 3")+porthole(lineX,cy);
      }
      const direction=(cue[r.direction]?cue[r.direction]+"  ":"")+r.direction;
      g+=labeled(mid,cy,resultWidth,ht,rows,direction,ink,"#fff",size,cap,
        "o/"+o.id,o.outcome+" · "+r.direction);
      prev=cy;
      y+=ht+(compact?9:16);
    }
    const s=hostEvidence.source(x), title=sourceLabel(s);
    const ref=title+"   ·   "+x.design;
    const lines=wrap(ref,w-28,cap);
    const sh=lines.length*cap*1.23+12;
    g+=target("s/"+s.id,title,tile(mid,y+sh/2,w-20,sh,paper,"none",8)+
      words(mid,y+sh/2,lines,cap,muted));
    return {g,w,h:y+sh+8,caption:"Outcomes relative to the reference · Select a result for its study record"};
  }

  return {chain,comparison,experiment,families,measuredLinks,neighbors,pair,records};
})();
