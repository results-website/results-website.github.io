'use strict';
const $ = id => document.getElementById(id);
const read = async (path, asText=false) => {
  const response = await fetch(path);
  if (!response.ok) throw Error(path+' returned '+response.status);
  return asText ? response.text() : response.json();
};
const option = (select, value, label) => select.add(new Option(label,value));
const item = (list, message) => {const li=document.createElement('li'); li.textContent=message; list.append(li);};
let cid, data, measures, photo, execution, index=0, loadId=0, runId=0;
function link(key,file){$(key).href=cid+'/'+file;}
function jump(t){
  const v=$('human');
  if(v.readyState) v.currentTime=t;
  else v.addEventListener('loadedmetadata',()=>{if(v.src.includes(cid))v.currentTime=t;},{once:true});
}
function plot(r){
  const c=$('chart'), g=c.getContext('2d'), tr=measures.tracks[r.binding], clock=measures.frames;
  g.clearRect(0,0,c.width,c.height); $('distance-note').textContent='';
  if(!tr){g.fillStyle='#475c51';g.fillText('No matching object track',14,38);return;}
  const l=42,top=12,h=125,w=495,last=clock.at(-1)||1,max=20;
  const tx=t=>l+t/last*w, ty=v=>top+h-h*Math.min(v,max)/max;
  g.fillStyle='#e2f0e8';g.fillRect(tx(r.seconds[0]*30),top,tx(r.seconds[1]*30)-tx(r.seconds[0]*30),h);
  g.font='13px system-ui';g.fillStyle='#476052';g.strokeStyle='#c9d6cd';
  for(const v of [0,3,5,10,20]){g.beginPath();g.moveTo(l,ty(v));g.lineTo(l+w,ty(v));g.stroke();g.fillText(v+'',15,ty(v)+4);}
  for(const [s,color] of [['left','#176e55'],['right','#b95826']]){
    g.lineWidth=2;g.strokeStyle=color;g.beginPath();let newLine=true;
    tr.gaps[s].forEach((v,i)=>{if(v==null){newLine=true;return;}if(newLine)g.moveTo(tx(clock[i]),ty(v));else g.lineTo(tx(clock[i]),ty(v));newLine=false;});g.stroke();
  }
  g.fillStyle='#40584b';g.fillText('0 s',l,h+top+20);g.fillText((last/30).toFixed(1)+' s',l+w-35,h+top+20);
  $('distance-note').textContent='Distance in cm. Left hand in green, right hand in orange. Shading shows Qwen’s time window. Gaps indicate missing depth or fingertips. The chart clips distances above 20 cm.';
}
function outcome(){
  const el=$('physical-note');el.textContent='';
  const phase=data.phases[index];if(!phase || !execution?.trials.length)return;
  const rows=execution.trials[0].events.filter(r=>r.phase===phase.index);if(!rows.length)return;
  const poses=rows.flatMap(r=>r.pose_errors_cm_deg_contact||[]);
  const rolls=rows.filter(r=>r.kind==='roll');
  let message='Fixture layout 11 · '+rows.filter(r=>r.pass).length+' / '+rows.length+' measured interactions passed for this phase.';
  if(poses.length) message+=' Largest pose error '+Math.max(...poses.map(x=>x[0])).toFixed(1)+' cm and '+Math.max(...poses.map(x=>x[1])).toFixed(1)+'°.';
  if(rolls.length) message+=' Largest cumulative endpoint error '+Math.max(...rolls.map(r=>r.cumulative_error_cm)).toFixed(1)+' cm.';
  el.textContent=message;
}
function selectPhase(i,seek=true){
  index=i;const r=data.phases[i];
  if(!r){$('goal').textContent='No parseable goal';return;}
  [...$('steps').querySelectorAll('button')].forEach((b,j)=>b.setAttribute('aria-pressed',String(i===j)));
  $('goal').textContent='Phase '+r.index+' · '+r.goal;
  $('status').textContent=r.issue||r.partial||(r.in_prefix?'Included in the episode’s executable motion.':'Motion supported here. An earlier requirement stops the episode program.');
  const c=$('photo'),g=c.getContext('2d');g.drawImage(photo,0,i*225,400,225,0,0,400,225);
  const info=data.preview[i];$('photo-note').textContent='Source frame '+info.frame+' ('+(info.frame/30).toFixed(2)+' s). '+(info.mask?'Teal outlines the selected mask. ':'No selected mask is visible in this frame. ')+'Visible fingertip projections are marked in green and orange.';
  plot(r);const list=$('evidence-list');list.replaceChildren();
  item(list,'Qwen proposed '+r.hand+' hand · '+r.object+(r.target.toLowerCase()==='none'?'':' → '+r.target)+'.');
  if(r.rows.length>1)item(list,r.rows.length+' consecutive model lines grouped into this interaction.');
  if(r.hand_correction)item(list,r.hand_correction);
  if(r.rolls.length)item(list,r.rolls.length+' measured pushes · '+r.rolls.map(x=>x.side).join(', ')+'.');
  for(const h of r.motions){
    const loop=h.steps.find(s=>s.kind==='strokes');
    item(list,h.hand+' hand · frames '+h.start+'–'+h.end+' · '+h.family+(loop?' · '+loop.pairs+' complete cycles':'')+'.');
  }
  outcome();if(seek)jump(r.seconds[0]);
  const u=new URL(location.href);u.searchParams.set('phase',r.index);history.replaceState(null,'',u);
}
function camera(){
  const path=cid+($('mode').value==='motion'?'/sequence':'');
  $('robot').src=path+'/'+$('camera').value+'.mp4';
}
async function program(){
  const key=++runId, version=loadId,motion=$('mode').value==='motion';
  const dir=cid+(motion?'/sequence':'');
  const [p,src,x]=await Promise.all([read(dir+'/plan.json'),read(dir+'/policy.py',true),read(dir+'/execution.json')]);
  if(key!==runId || version!==loadId)return;
  execution=x;outcome();$('scope').textContent=(motion?'Motion-only excerpt, phases '+p.scope.join('–')+'. ':'Episode program, starting with phase 1. ')+(p.initial?'The fixture establishes an initial grasp before entry. ':'The run starts with an open gripper. ')+(p.prefix+' of '+p.phases.length+' proposed phases contribute executable motion.');
  $('source').textContent=src; $('python').href=dir+'/policy.py'; $('trace').href=dir+'/execution.json';
  $('empty').textContent=x.trials.length?'Each recording shows one continuous run in fixture layout 11.':'Execution stops before the first robot command. This program has no rollout.';
  $('robot-area').hidden=!x.trials.length;$('scores').replaceChildren();
  if(x.trials.length){
    camera();
    for(const t of x.trials){
      const n=t.events.filter(e=>e.pass).length;
      item($('scores'),(t.disabled_motion?'Disabled motion':'Layout '+t.seed)+' · '+n+' / '+t.events.length+' measured interactions passed.'+(t.stop&&!t.disabled_motion?' Stop: '+t.stop:''));
    }
  }else{$('robot').removeAttribute('src');$('robot').load();}
}
async function clip(){
  const version=++loadId;cid=$('clip').value;$('error').textContent='';const params=new URL(location.href), same=params.searchParams.get('clip')===cid;
  params.searchParams.set('clip',cid);if(!same)params.searchParams.delete('phase');history.replaceState(null,'',params);
  const [d,q,m,im]=await Promise.all([read(cid+'/plan.json'),read(cid+'/qwen.json'),read(cid+'/measurements.json'),new Promise((resolve,reject)=>{const x=new Image();x.onload=()=>resolve(x);x.onerror=reject;x.src=cid+'/observations.webp';})]);
  if(version!==loadId)return;
  data=d;execution=null;measures=m;photo=im;$('caption').textContent=d.caption||cid;$('human').src='../../../../../../clips/'+cid+'/human.mp4';
  $('hand-only').href='hand-only/?clip='+encodeURIComponent(cid);
  $('atomic').href=cid.includes('/roll_ball/')?'../':'../?clip='+encodeURIComponent(cid);$('steps').replaceChildren();
  for(const [j,r] of d.phases.entries()){
    const li=document.createElement('li'),btn=document.createElement('button'),time=document.createElement('span'),label=document.createElement('span'),detail=document.createElement('small');
    time.className='time';time.textContent=r.seconds[0].toFixed(1)+' s';label.textContent=r.goal;detail.textContent=r.kind+' · '+r.object;
    label.append(detail);btn.append(time,label);btn.onclick=()=>selectPhase(j);li.append(btn);$('steps').append(li);
  }
  $('mode').replaceChildren();option($('mode'),'episode','Episode program');
  if(d.sequence)option($('mode'),'motion','Continuous motion excerpt · phases '+d.sequence.join('–'));
  $('raw').textContent=q.raw;$('parse').textContent=(q.truncated?'Model output reached its token limit. ':'')+(d.dropped.length?'Unparsed lines: '+d.dropped.join(' / '):'');
  link('proposal','qwen.json');link('plan','plan.json');link('measurement','measurements.json');
  const selected=Math.max(0,Math.min(d.phases.length-1,(Number(params.searchParams.get('phase'))||1)-1));selectPhase(selected,selected>0);await program();
}
function fail(e){$('error').textContent=String(e);}
$('mode').onchange=()=>program().catch(fail);$('camera').onchange=camera;$('clip').onchange=()=>clip().catch(fail);
read('index.json').then(x=>{
  $('summary').textContent=x.clips+' recordings · '+x.phases+' proposed goals after grouping repetitions · '+x.with_rollout+' episode programs with an executable prefix.';
  for(const id of x.ids)option($('clip'),id,id);const want=new URLSearchParams(location.search).get('clip');$('clip').value=x.ids.includes(want)?want:'part1/boil_serve_egg/283';return clip();
}).catch(fail);
