'use strict';
const byId=id=>document.getElementById(id);
let model,selection,allTracks,sheet,current,clipVersion=0,fragmentVersion=0,robotDir='';
async function read(path,type='json'){const r=await fetch(path);if(!r.ok)throw Error('Could not open '+path);return r[type]();}
function clearFragment(){++fragmentVersion;byId('code-panel').hidden=true;robotDir='';byId('robot').pause();byId('robot').removeAttribute('src');byId('robot').load();}
function option(parent,value,text){parent.add(new Option(text,value));}
function addText(parent,text,tag='p'){const e=document.createElement(tag);e.textContent=text;parent.append(e);return e;}
function sourceFrame(row){return model.grids.frames[row.point?.[0]??row.point_tile];}
function draw(row){
 const t=sourceFrame(row),i=selection.frames.findIndex(v=>v.frame===t);const c=byId('anchor'),ctx=c.getContext('2d'),[w,h,cols]=selection.tiles;
 ctx.drawImage(sheet,(i%cols)*w,Math.floor(i/cols)*h,w,h,0,0,c.width,c.height);
 const poly=row.point_polygon; if(poly?.length){ctx.beginPath();poly.forEach(([x,y],j)=>{ctx[j?'lineTo':'moveTo'](x*c.width/selection.size[0],y*c.height/selection.size[1]);});ctx.closePath();ctx.lineWidth=3;ctx.strokeStyle='#39ff79';ctx.stroke();}
 if(row.point){const x=row.point[1]*c.width/1000,y=row.point[2]*c.height/1000;ctx.beginPath();ctx.arc(x,y,6,0,Math.PI*2);ctx.fillStyle='#ffb028';ctx.fill();ctx.strokeStyle='#202020';ctx.lineWidth=2;ctx.stroke();}
 byId('anchor-note').textContent='Frame '+t+(row.point?' · Orange dot is Qwen’s point.':' · No usable point for this row.')+(poly?.length?' Green outlines the bound mask.':'');
}
function drawDistances(row){
 const canvas=byId('curve');canvas.hidden=!row.target;byId('curve-note').textContent='';if(!row.target)return;
 const xs=selection.frames.map(r=>r.frame),series={};
 for(const side of ['left','right'])series[side]=row.target==='nearest'?selection.frames.map(r=>r.hands[side].distance_cm):allTracks[Number(row.target.split('-')[1])-1].gaps[side];
 const valid=Object.values(series).flat().filter(Number.isFinite);const top=Math.max(10,Math.min(30,Math.ceil(Math.max(0,...valid)/5)*5));
 const ctx=canvas.getContext('2d'),x=t=>49+489*(t-xs[0])/Math.max(1,xs.at(-1)-xs[0]),y=v=>120-98*Math.min(v,top)/top;
 ctx.clearRect(0,0,550,148);ctx.font='12px system-ui';ctx.fillStyle='#d9e6db';
 ctx.fillRect(x(row.frames[0]),14,Math.max(3,x(row.frames[1])-x(row.frames[0])),106);
 for(const mark of [0,3,5,top]){ctx.lineWidth=1;ctx.strokeStyle='#aebfb3';ctx.beginPath();ctx.moveTo(49,y(mark));ctx.lineTo(538,y(mark));ctx.stroke();}
 ctx.fillStyle='#254438';ctx.fillText(top+' cm',0,25);ctx.fillText('0',28,122);ctx.fillText('Frame '+xs[0],49,143);ctx.textAlign='right';ctx.fillText(String(xs.at(-1)),538,143);ctx.textAlign='left';
 for(const [side,col] of [['left','#00788c'],['right','#ad4c07']]){
   ctx.strokeStyle=col;ctx.fillStyle=col;ctx.lineWidth=2;ctx.beginPath();let connected=false;
   series[side].forEach((v,i)=>{if(!Number.isFinite(v)){connected=false;return;}if(connected)ctx.lineTo(x(xs[i]),y(v));else ctx.moveTo(x(xs[i]),y(v));connected=true;});ctx.stroke();
   series[side].forEach((v,i)=>{if(Number.isFinite(v))ctx.fillRect(x(xs[i])-1,y(v)-1,2,2);});
 }
 byId('curve-note').textContent='Fingertip gap · teal left, orange right. Shading marks Qwen’s proposed time window.'+(valid.some(v=>v>top)?' Distances above '+top+' cm are clipped.':'');
}
function camera(){if(robotDir)byId('robot').src=robotDir+'/'+byId('camera').value+'.mp4';}
async function fragment(id){
 clearFragment();const token=fragmentVersion;const frag=model.fragments.find(f=>f.id===id);
 const dir=current+'/'+id;const [source,execution]=await Promise.all([read(dir+'/policy.py','text'),read(dir+'/execution.json')]);if(token!==fragmentVersion)return;
 byId('entry').textContent=frag.side+' hand · steps '+frag.rows.join(', ')+' · '+frag.verbs.join(' → ')+' · starts '+frag.entry+' · '+model.targets[frag.target];
 byId('source').textContent=source;byId('download').href=dir+'/policy.py';byId('trace').href=dir+'/execution.json';byId('scores').replaceChildren();
 for(const t of execution.trials)addText(byId('scores'),'Layout '+t.seed+' · '+(t.success?'Passed':t.issues.join('. ')),'li');
 if(execution.disabled_closing)addText(byId('scores'),'Grasp disabled · '+(execution.disabled_closing.success?'Passed':'Failed'),'li');
 robotDir=dir;camera();byId('code-panel').hidden=false;
}
function chooseStep(index,seek=true){
 const r=model.rows[index];if(seek){const url=new URL(location.href);url.searchParams.set('step',r.number);history.replaceState(null,'',url);}clearFragment();byId('stepTitle').textContent='Step '+r.number+' · '+r.description;
 byId('detail').textContent=r.seconds.join('–')+' s · '+r.hand+' · '+r.object+' · '+(r.raw_verb===r.verb?r.verb:r.raw_verb+' mapped to '+r.verb);
 byId('evidence').replaceChildren();byId('filters').replaceChildren();draw(r);drawDistances(r);
 for(const [i,b] of Array.from(byId('steps').querySelectorAll('button')).entries())b.setAttribute('aria-pressed',String(i===index));
 if(seek && byId('film').readyState>=1)byId('film').currentTime=r.seconds[0];
 if(r.target)addText(byId('evidence'),model.targets[r.target]+' · '+r.binding+'.');
 if(r.reason)addText(byId('evidence'),r.reason);
 const linked=[];
 for(const [side,m] of Object.entries(r.matches)){
   addText(byId('evidence'),side+' hand, frames '+m.start+'–'+m.end+' · '+m.evidence+(m.excluded?' · '+m.excluded:''));
   if(m.fragment){linked.push(m.fragment);const b=addText(byId('filters'),'View '+side+' program','button');b.onclick=()=>fragment(m.fragment).catch(fail);}
 }
 byId('shift').textContent='Time-reflection control · frames '+r.reflected_frames.join('–')+' · '+(r.reflected_matches.length?r.reflected_matches.join(' and ')+' also matched':'no hand matched');
 if(linked.length)fragment(linked[0]).catch(fail);
}
function fail(e){byId('error').textContent=String(e.message||e);}
async function loadClip(){
 const v=++clipVersion;const id=byId('clip').value;current=id;clearFragment();byId('error').textContent='';byId('steps').replaceChildren();byId('evidence').replaceChildren();byId('filters').replaceChildren();
 const url=new URL(location.href);if(url.searchParams.get('clip')!==id)url.searchParams.delete('step');url.searchParams.set('clip',id);history.replaceState(null,'',url);
 const [m,s,im,out,tracks]=await Promise.all([read(id+'/result.json'),read('../'+id+'/selection.json'),new Promise((yes,no)=>{const x=new Image();x.onload=()=>yes(x);x.onerror=()=>no(Error('Missing frame sheet'));x.src='../'+id+'/frames.webp';}),read(id+'/native.json'),read(id+'/tracks.json')]);
 if(v!==clipVersion)return;model=m;selection=s;allTracks=tracks;sheet=im;byId('caption').textContent=m.caption;
 byId('previous').href='../?clip='+encodeURIComponent(id);byId('film').src='../../../../../clips/'+id+'/human.mp4';
 byId('count').textContent=m.rows.length+' timed proposals · '+m.rows.filter(r=>Object.keys(r.matches).length).length+' with a hand-track match · '+m.fragments.length+' executed fragments';
 byId('raw').textContent=out.raw;byId('responses').href=id+'/native.json';byId('tracks').href=id+'/tracks.json';byId('report').href=id+'/result.json';byId('pages').replaceChildren();
 for(const [i,name] of m.grids.grids.entries()){const im=document.createElement('img');im.loading='lazy';im.alt='Chronological frame grid '+(i+1);im.src=id+'/'+name;byId('pages').append(im);}
 byId('discarded').textContent=(m.hit_limit?'The raw response reached its output limit. Last accepted step ends at '+Math.max(0,...m.rows.map(r=>r.seconds[1])).toFixed(1)+' s. The clip ends at '+(m.grids.frames.at(-1)/30).toFixed(1)+' s. ':'')+(m.malformed_lines.length?m.malformed_lines.length+' incomplete, out-of-range or malformed lines remain in the raw output.':'');
 m.rows.forEach((r,i)=>{const li=document.createElement('li'),b=document.createElement('button');const stamp=addText(b,r.seconds[0].toFixed(1)+' s','span');stamp.className='time';
 const text=addText(b,r.description,'span');addText(text,r.hand+' · '+r.verb+' · '+(Object.keys(r.matches).length?'motion match':'unresolved'),'small');b.onclick=()=>chooseStep(i);li.append(b);byId('steps').append(li);});
 if(m.rows.length){const best=m.fragments.find(f=>f.rows.length>1)||m.fragments[0];const step=Number(url.searchParams.get('step'));chooseStep(Number.isInteger(step)&&step>=1&&step<=m.rows.length?step-1:best?best.rows[0]-1:0,false);}
 else{byId('curve').hidden=true;byId('curve-note').textContent='';byId('stepTitle').textContent='No valid timed proposal';byId('detail').textContent='See the original response below.';byId('shift').textContent='';byId('anchor-note').textContent='';byId('anchor').getContext('2d').clearRect(0,0,800,450);}
}
byId('camera').onchange=camera;byId('clip').onchange=()=>loadClip().catch(fail);
read('index.json').then(s=>{byId('stats').textContent=s.clips+' clips · '+s.rows+' timed proposals · '+s.matched+' with matching hand evidence · '+s.multi+' multi-step fragments.';
 byId('control-total').textContent='Original intervals yielded '+s.matched+' matching proposals. Reflected intervals yielded '+s.reflected+' from the same '+s.rows+' proposals. '+s.matches_on_added_tracks+' original-window matches used additional Qwen-prompted masks. '+s.passed_both+' of '+s.fragments+' fragments passed both tabletop layouts.';
 for(const [reason,count] of Object.entries(s.unresolved_reasons).sort((a,b)=>b[1]-a[1]))addText(byId('unresolved-reasons'),count+' · '+reason,'li');
 for(const c of s.recordings)option(byId('clip'),c.id,c.id);const val=new URLSearchParams(location.search).get('clip');byId('clip').value=s.recordings.some(x=>x.id===val)?val:'part3/lock_unlock_key/1259';return loadClip();}).catch(fail);
