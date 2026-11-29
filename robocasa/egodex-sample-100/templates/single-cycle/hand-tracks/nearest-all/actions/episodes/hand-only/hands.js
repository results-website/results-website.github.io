'use strict';
const el=id=>document.getElementById(id);
const get=async(path,text=false)=>{const r=await fetch(path);if(!r.ok)throw Error(path+' · '+r.status);return text?r.text():r.json();};
let version=0,id,plan,record,source,shots,sprite,phase=0,frame=0,hand='';
const button=(parent,label,selected,click)=>{const b=document.createElement('button');b.textContent=label;b.setAttribute('aria-pressed',String(selected));b.onclick=click;parent.append(b);};
const listItem=(parent,t)=>{const x=document.createElement('li');x.textContent=t;parent.append(x);};
const sec=t=>(t/30).toFixed(2)+' s';
function seeks(t){
  const v=version;
  for(const key of ['human','robot']){
    const player=el(key);
    const seek=()=>{if(v===version && Number.isFinite(player.duration))player.currentTime=Math.min(t/30,player.duration);};
    if(player.readyState)seek();else player.addEventListener('loadedmetadata',seek,{once:true});
  }
}
function code(){
  if(!plan?.goals.length)return;
  const mode=el('code-scope').value;
  const blocks=source.split(/(?=^def (?:phase_\d+_|perform\())/m);
  el('source').textContent=mode==='all'?source:(mode==='order'?blocks.at(-1):blocks.find(x=>x.startsWith('def phase_'+(phase+1)+'_'))||'').trim();
}
function plot(r){
  const c=el('chart'),g=c.getContext('2d');g.clearRect(0,0,c.width,c.height);
  const all=Object.values(record.aperture_cm).flat().filter(Number.isFinite);
  const max=Math.max(10,Math.ceil(Math.max(0,...all)/2)*2),left=38,w=495,top=12,h=125;
  const x=t=>left+t/Math.max(1,plan.frames-1)*w,y=v=>top+h*(1-v/max);
  g.fillStyle='#dfede4';g.fillRect(x(r.window[0]),top,x(r.window[1])-x(r.window[0]),h);
  g.font='13px system-ui';g.lineWidth=1;g.strokeStyle='#c5d2c9';g.fillStyle='#375446';
  for(const v of [0,max/2,max]){g.beginPath();g.moveTo(left,y(v));g.lineTo(left+w,y(v));g.stroke();g.fillText(v+'',6,y(v)+4);}
  for(const [s,color] of [['left','#237354'],['right','#b45a2a']]){
    let start=true;g.beginPath();g.lineWidth=2;g.strokeStyle=color;
    for(const [i,v] of (record.aperture_cm[s]||[]).entries()){if(v==null){start=true;continue;}if(start)g.moveTo(x(i),y(v));else g.lineTo(x(i),y(v));start=false;}g.stroke();
  }
  g.strokeStyle='#283c32';g.lineWidth=1;g.beginPath();if(frame!==null){g.moveTo(x(frame),top);g.lineTo(x(frame),top+h);g.stroke();}g.fillText('0 s',left,160);g.fillText(sec(plan.frames-1),left+w-42,160);
}
function show(j,t,s='',seek=true){
  phase=j;frame=t;hand=s;const r=plan.goals[j];
  [...el('goals').children].forEach((b,i)=>b.setAttribute('aria-pressed',String(i===j)));
  const events=Object.entries(r.grips).flatMap(([side,rows])=>rows.map(e=>({...e,side}))).sort((a,b)=>a.frame-b.frame);
  el('events').replaceChildren();
  for(const e of events)button(el('events'),sec(e.frame)+' · '+e.side+' · '+e.op+(e.object?' · '+e.object:''),e.frame===frame && e.side===hand,()=>show(j,e.frame,e.side));
  if(!events.length)el('events').textContent='No aperture transition in this window.';
  el('instruction').textContent=r.goal+' · '+r.hand+' hand · '+r.object+(r.target==='none'?'':' → '+r.target);
  const parts=Object.entries(r.blocks).map(([side,blocks])=>{const ops=blocks.flatMap(b=>b.ops);const loops=ops.filter(o=>o.cycles).map(o=>o.cycles);return side+' hand: '+blocks.reduce((n,b)=>n+b.frames[1]-b.frames[0]+1,0)+' tracked frames'+(loops.length?', loop lengths '+loops.join(' and ')+' cycles':'');});
  el('motion').textContent=parts.join('. ')||'No continuous tracked hand motion in this window.';
  const trial=record.trials[0];const tests=trial?.attempts.filter(a=>a.phase===r.index && (!s || a.hand===s && a.frame===t))||[];
  el('assessment').textContent=tests.length?tests.map(a=>a.hand+' · '+a.object+' · '+a.longest_contact_frames+' successive two-pad frames · '+a.held_displacement_cm+' cm of held motion').join('. '):'No named grasp test for this selection.';
  const idx=shots.indexOf(t);const ctx=el('still').getContext('2d');
  el('still').hidden=idx<0;
  if(idx>=0)ctx.drawImage(sprite,(idx%6)*320,Math.floor(idx/6)*180,320,180,0,0,480,270);
  el('photo-note').textContent=idx<0?'This proposed phase starts after the recording ends at '+sec(plan.frames-1)+'.':'Original RGB · frame '+t+' · '+sec(t)+'.';
  plot(r);code();if(seek && t!==null)seeks(t);
  const u=new URL(location.href);u.searchParams.set('clip',id);u.searchParams.set('phase',r.index);if(t!==null)u.searchParams.set('frame',t);else u.searchParams.delete('frame');if(s)u.searchParams.set('hand',s);else u.searchParams.delete('hand');history.replaceState(null,'',u);
}
function camera(){el('robot').src=id+'/'+el('camera').value+'.mp4';}
async function load(){
  const v=++version;id=el('clip').value;el('error').textContent='';const u=new URL(location.href);
  const [p,r,src,frames,im]=await Promise.all([get(id+'/plan.json'),get(id+'/result.json'),get(id+'/policy.py',true),get(id+'/frames.json'),new Promise((resolve,reject)=>{const img=new Image();img.onload=()=>resolve(img);img.onerror=reject;img.src=id+'/frames.webp';})]);
  if(v!==version)return;
  plan=p;record=r;source=src;shots=frames;sprite=im;
  el('caption').textContent=r.caption;const covered=p.goals.filter(z=>Object.keys(z.blocks).length).length;
  el('coverage').textContent=covered+' / '+p.goals.length+' phases with some hand motion · '+p.arms.join(' and ')+' arm'+(p.arms.length===1?'':'s')+' · '+(r.trials[0]?.attempts.length||0)+' named grasp attempts.'+(r.truncated?' The Qwen description reached its output limit.':'');
  el('human').src='../../../../../../../clips/'+id+'/human.mp4';camera();
  el('previous').href='../?clip='+encodeURIComponent(id);el('h5').href='../../../../../../../clips/'+id+'/original.hdf5.gz';
  for(const [key,file] of [['policy-link','policy.py'],['plan-link','plan.json'],['trace-link','result.json']])el(key).href=id+'/'+file;
  el('raw-link').href='../'+id+'/qwen.json';
  el('goals').replaceChildren();p.goals.forEach((z,i)=>button(el('goals'),z.seconds[0].toFixed(1)+' s · '+z.goal,false,()=>show(i,z.preview)));
  el('trials').replaceChildren();
  for(const t of r.trials){const name=t.disabled_closing?'Shifted layout, grippers held open':t.shift_cm?'Blocks shifted '+t.shift_cm+' cm':'Original fixture';listItem(el('trials'),name+' · '+t.attempts.filter(x=>x.contact).length+' / '+t.attempts.length+' named attempts with sustained contact, '+t.attempts.filter(x=>x.moved).length+' moving a block at least 2 cm.');}
  el('tracking').textContent=Object.entries(r.trials[0]?.hands||{}).map(([s,h])=>s+' gripper tracking error '+h.command_tracking_rmse_cm+' cm RMS over '+h.frames+' commanded frames').join('. ');
  const same=u.searchParams.get('clip')===id,seekFrame=same&&u.searchParams.has('frame')?Number(u.searchParams.get('frame')):null,side=same?u.searchParams.get('hand')||'':'';
  let j=same?Math.max(0,Math.min(p.goals.length-1,(Number(u.searchParams.get('phase'))||1)-1)):0;
  if(seekFrame!==null&&side){const n=p.goals.findIndex(z=>(z.grips[side]||[]).some(e=>e.frame===seekFrame));if(n>=0)j=n;}
  if(p.goals.length)show(j,shots.includes(seekFrame)?seekFrame:p.goals[j].preview,side,seekFrame!==null);
}
el('camera').onchange=()=>{camera();if(frame!==null)seeks(frame);};el('clip').onchange=()=>load().catch(fail);el('code-scope').onchange=code;
function fail(e){el('error').textContent=String(e);}
get('index.json').then(x=>{el('stats').textContent=x.clips+' recordings · '+x.phase_motion+' / '+x.phases+' phases with a fitted hand motion · '+x.outside_phases+' proposed phases start after their clips end.';
  for(const cid of x.ids)el('clip').add(new Option(cid,cid));const val=new URLSearchParams(location.search).get('clip');el('clip').value=x.ids.includes(val)?val:'part4/setup_cleanup_table/172';return load();
}).catch(fail);
