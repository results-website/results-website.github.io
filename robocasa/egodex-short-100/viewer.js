'use strict';
const el=id=>document.getElementById(id);
const get=async path=>{const r=await fetch(path);if(!r.ok)throw Error('Could not load '+path);return r;};
let catalog, clip, tracks, depthImg, seq=0, animation=0;
const colors={left:'#07879b',right:'#b16700'};
const clock=frame=>(frame/clip.fps).toFixed(2)+' s';
const label=s=>s? s[0].toUpperCase()+s.slice(1):'';
const mode=row=>el('filter').value==='' || ({'mask-review':!!row.mask_flags?.length,compiled:row.status==='compiled',conditional:row.onset==='onset unobserved',onset:row.onset==='approach observed',unresolved:row.status!=='compiled'})[el('filter').value];
function filter(preferred){
  const q=el('query').value.trim().toLowerCase();
  const rows=catalog.clips.filter(r=>mode(r)&&[r.id,r.object,r.caption].join(' ').toLowerCase().includes(q));
  const select=el('clip');select.replaceChildren(); for(const r of rows)select.add(new Option(r.id+' · '+r.duration.toFixed(2)+' s',r.id));
  el('empty').hidden=!!rows.length; el('body').hidden=!rows.length;
  if(!rows.length){++seq;el('human').pause();el('robot').pause();return;}
  select.value=rows.some(r=>r.id===preferred)?preferred:rows[0].id;
  loadClip().catch(fail);
}
function poly(ctx,points,w,h){
  if(!points || !points.length)return;
  ctx.beginPath();points.forEach(([x,y],i)=>ctx[i?'lineTo':'moveTo'](x*w/clip.size[0],y*h/clip.size[1]));ctx.closePath();
  ctx.fillStyle='rgba(80,236,122,.28)';ctx.fill();ctx.lineWidth=2;ctx.strokeStyle='#7cfd99';ctx.stroke();
}
function dot(ctx,contact,w,h){
  if(!contact)return;
  const [x,y]=contact.pixel;ctx.beginPath();ctx.arc(x*w/clip.size[0],y*h/clip.size[1],4,0,2*Math.PI);ctx.fillStyle='#ff477f';ctx.fill();ctx.strokeStyle='#fff';ctx.lineWidth=2;ctx.stroke();
}
function graph(frame){
  const canvas=el('graph'),ctx=canvas.getContext('2d'),w=canvas.width,h=canvas.height;
  ctx.clearRect(0,0,w,h);
  const rows=clip.observations, x=t=>38+(w-48)*t/Math.max(1,clip.samples.at(-1)),y=v=>h-26-(h-54)*Math.min(20,v)/20;
  ctx.font='14px system-ui';ctx.fillStyle='#40575b';
  for(const v of [0,3,5,10,20]){ctx.strokeStyle=v===3?'#a1c8ac':'#d8e1dd';ctx.beginPath();ctx.moveTo(38,y(v));ctx.lineTo(w-10,y(v));ctx.stroke();ctx.fillText(v===20?'≥20':v,6,y(v)+4);}
  ctx.fillText('cm',5,19);ctx.fillText('0 s',33,h-5);ctx.fillText(clip.duration.toFixed(1)+' s',w-45,h-5);
  if(clip.window){ctx.fillStyle='rgba(106,184,131,.15)';ctx.fillRect(x(clip.samples[clip.window.start]),24,x(clip.samples[clip.window.end])-x(clip.samples[clip.window.start]),h-50);}
  for(const [i,side] of ['left','right'].entries()){
    ctx.strokeStyle=ctx.fillStyle=colors[side];ctx.fillText(label(side),55+i*69,17);ctx.lineWidth=2;ctx.beginPath();let prev=false;
    for(const r of rows){const v=r.contacts[side];if(v){ctx[prev?'lineTo':'moveTo'](x(r.frame),y(v.gap_cm));}prev=!!v;}ctx.stroke();
  }
  ctx.strokeStyle='#273635';ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(x(frame),23);ctx.lineTo(x(frame),h-25);ctx.stroke();
}
function draw(){
  if(!clip)return;
  const f=Math.min(clip.samples.at(-1),Math.round(el('human').currentTime*clip.fps)),ids=clip.samples;
  let i=0;for(let j=1;j<ids.length;j++)if(Math.abs(ids[j]-f)<Math.abs(ids[i]-f))i=j;
  const r=clip.observations[i],ctx=el('joints').getContext('2d');ctx.clearRect(0,0,640,360);
  const contact=r?.contacts[clip.hand||clip.anchor?.hand];
  if(el('overlay').checked){poly(ctx,r?.mask,640,360);if(tracks)drawHandPoses(ctx,tracks,f);dot(ctx,contact,640,360);}
  const dep=el('depth').getContext('2d');dep.clearRect(0,0,320,180);
  if(depthImg){dep.drawImage(depthImg,(i%6)*240,Math.floor(i/6)*135,240,135,0,0,320,180);poly(dep,r?.mask,320,180);dot(dep,contact,320,180);}
  el('time').textContent='Video frame '+f+' · Measurement frame '+ids[i]+' · '+clock(ids[i]);
  el('depthinfo').textContent=clip.scale?'VGGT-Ω · Yellow is nearer, purple farther (0.1–1.2 m). Black pixels lack a depth estimate.'+(clip.scale_check_cm!=null?' Held-out hand-joint depth error: '+clip.scale_check_cm.toFixed(1)+' cm (median).':''):'VGGT-Ω · Relative depth. Metric calibration unavailable.';
  graph(f);
}
function tick(){draw();if(!el('human').paused)animation=requestAnimationFrame(tick);}
function setCamera(){if(clip?.execution)el('robot').src='clips/'+clip.id+'/'+el('camera').value+'.mp4';}
async function loadClip(){
  const id=el('clip').value,stamp=++seq,dir='clips/'+id+'/';
  el('human').pause();el('robot').pause();cancelAnimationFrame(animation);
  const record=await(await get(dir+'interaction.json')).json();
  if(stamp!==seq)return; clip=record;tracks=null;depthImg=null;
  history.replaceState({},'','?clip='+encodeURIComponent(id));
  el('qwen-direct').href='qwen-direct/?clip='+encodeURIComponent(id);
  el('task').textContent=id.split('/')[1].replaceAll('_',' ');el('caption').textContent=clip.caption;
  el('human').src=dir+'human.mp4';el('human').poster=dir+'poster.jpg';
  el('object').textContent='Object · '+(clip.object||'Unresolved');
  el('action').textContent='Visual description · '+(clip.vision.action||'Unavailable.');
  el('supported').textContent=clip.mask_source==='text mask'?'The object name was proposed from the video and matched to a text-prompted mask.':'The selected region came from hand-prompted segmentation. Its identity is unverified.';
  const g=clip.grasp_site,anchor=clip.anchor;
  el('jump').hidden=!anchor;el('jump').textContent=g?'Show estimated grasp site':'Show closest observation';
  el('jump').onclick=()=>{el('human').pause();el('human').currentTime=(g?.frame??anchor.frame)/clip.fps;draw();};
  el('grip').textContent=g?(clip.onset==='approach observed'?'Possible grasp onset between '+clock(clip.samples[clip.window.before])+' and '+clock(g.frame)+'. ':'The hand is already near the object at '+clock(g.frame)+'; the approach is unobserved. ')+label(clip.hand)+' hand · Near interval ends at '+clock(clip.samples[clip.window.end])+'.':clip.reason;
  el('location').textContent=g?'Estimated surface point at '+clock(g.frame)+' · Camera XYZ ['+g.camera_xyz_m.map(n=>n.toFixed(3)).join(', ')+'] m · '+g.finger+' gap '+g.gap_cm.toFixed(1)+' cm.':'';
  el('flag').textContent=clip.mask_flags?.join(' ')||'';
  const entry=g?(clip.onset==='approach observed'?'near from ':'first seen near at ')+clock(g.frame):'grasp unresolved';
  el('sequence').textContent='Identify '+clip.object+' → '+entry+' → '+(clip.hand_motion?.family||'action unresolved');
  const valid=!!clip.execution;
  el('robot').hidden=!valid;el('camera').disabled=!valid;el('reason').hidden=valid;el('reason').textContent=clip.reason||'';
  el('score').textContent=valid?'Proxy motion passed '+clip.execution.passes+'/2 layouts. Disabled-closing control '+(clip.execution.control?'passed.':'failed.'):'';
  if(valid)setCamera();else{el('robot').removeAttribute('src');el('robot').load();}
  const hand=clip.hand_motion;
  el('motion').textContent=valid?label(clip.hand)+' hand · '+hand.family+' · '+(hand.steps.map(s=>s.label?.replaceAll('_',' ')||s.kind).join(', ')||'named receiver')+'. '+(clip.both_fingers_near?'Both fingertips were within 3 cm for two consecutive samples. ':'')+(clip.co_motion?'Hand and masked surface moved together by at least 2 cm. ':'')+(clip.other_hand_near?'The other hand was also near the same object. ':'')+(clip.aperture_drop_cm!=null?'Measured aperture decrease around entry: '+Math.max(0,clip.aperture_drop_cm).toFixed(1)+' cm.':''):clip.reason;
  el('binding').hidden=!valid;el('binding').textContent=clip.mask_source==='text mask'?'Runtime name supplied as selected_object = '+JSON.stringify(clip.object)+'.':'The simulator binds selected_object to the proxy for the marked region. Deployment needs an instance handle or an object name.';
  el('code').hidden=!valid;setPanelCode(el('code'),null);el('py').hidden=!valid;el('trace').hidden=!valid;el('py').href=dir+'policy.py';el('trace').href=dir+'execution.json';el('raw').href=dir+'interaction.json';el('poses').href=dir+'poses.json';el('tracks3d').href=dir+'tracks3d.npz';
  draw(); const img=new Image();img.onload=()=>{if(stamp===seq){depthImg=img;draw();}};img.src=dir+'depth.webp';
  const [poses,code]=await Promise.all([(await get(dir+'poses.json')).json(),valid?(await get(dir+'policy.py')).text():'']);
  if(stamp===seq){tracks=poses;setPanelCode(el('code'),code);draw();}
}
function fail(e){el('error').textContent=e.message;}
async function start(){catalog=await(await get('index.json')).json();el('totals').textContent=catalog.summary;
  el('human').onplay=()=>{cancelAnimationFrame(animation);tick();};el('human').onseeked=draw;el('overlay').onchange=draw;el('camera').onchange=setCamera;el('clip').onchange=()=>loadClip().catch(fail);
  el('filter').onchange=el('query').oninput=()=>filter(el('clip').value);
  filter(new URLSearchParams(location.search).get('clip')||catalog.default);}
start().catch(fail);
