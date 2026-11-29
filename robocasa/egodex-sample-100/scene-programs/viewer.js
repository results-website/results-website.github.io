'use strict';
const el = id => document.getElementById(id);
const args = new URLSearchParams(location.search);
const request = async path => {
  const response = await fetch(path);
  if (!response.ok) throw Error('Could not load ' + path);
  return response;
};
const changes = {
  original: 'Reference layout with a second movable object and a second receiver.',
  'item-only': 'The source objects moved while both receivers kept their original poses.',
  'target-only': 'The receivers moved while the source objects kept their original positions.',
  relocated: 'The source and destination moved independently. The wiping surface also rotated and changed size.',
  'colors-exchanged': 'Both pairs exchanged colors. The original words now select a different block and a different plate.',
  'new-instruction': 'The instruction explicitly names the desired objects in this scene.',
  'new-geometry': 'The instruction now requests a puck and the interior of a tray.',
  ambiguous: 'Two visible blocks match the requested color.',
  missing: 'The requested plate color is absent.'
};
let runs, tracks, current, generation = 0;
function option(select, value, title) { select.add(new Option(title, value)); }
function traceHand() {
  const ctx = el('tracks').getContext('2d');
  ctx.clearRect(0,0,640,360);
  if (tracks && el('overlay').checked) drawHandPoses(ctx, tracks, Math.min(tracks.frames-1, Math.floor(el('human').currentTime*tracks.fps)));
}
function animate() { traceHand(); if (!el('human').paused) requestAnimationFrame(animate); }
function setCamera() {
  if (!current || current.negative) return;
  el('robot').src = current.path + '/' + el('camera').value + '.mp4';
}
function showTrial() {
  const clip = runs.find(r => r.id === el('clip').value);
  current = clip.trials.find(t => t.id === el('trial').value);
  const t = current;
  history.replaceState({}, '', '?clip='+encodeURIComponent(clip.id)+'&scene='+encodeURIComponent(t.id));
  el('instruction').textContent = t.instruction;
  el('summary').textContent = t.negative ? (t.pass_test ? 'Stopped before robot motion.' : 'Rejection test failed.') :
    clip.evidence.operation === 'wipe' ? t.wiping.contact_cycles+' of '+t.wiping.expected_cycles+' back-and-forth cycles met the tool-contact criterion.' :
    t.pass_test ? 'The requested object was released and settled on the requested receiver.' : 'The requested placement failed its physical checks.';
  el('change').textContent = t.id === 'relocated' && clip.evidence.operation === 'place' ? 'The block and plate moved independently.' : changes[t.id];
  el('observation').src=t.path+'/endpoints.jpg';
  el('physical').textContent = t.negative ? 'No rollout video for a pre-motion rejection.' :
    'Measured grasped lift '+(t.lift_m*100).toFixed(1)+' cm · Other object moved at most '+(t.decoy_peak_displacement_m*1000).toFixed(1)+' mm.';
  if(t.wiping && !t.negative){
    const legs=t.commands_reached;
    el('physical').textContent+=' Gripper reached '+legs[0]+' of '+legs[1]+' stroke endpoints within 5 mm.';
  }
  el('rejection').hidden=!t.negative; el('rejection').textContent=t.policy_error || '';
  el('robot').hidden=t.negative; el('camera').disabled=t.negative;
  if(t.negative){el('robot').removeAttribute('src');el('robot').load();} else setCamera();
  el('roles').textContent=JSON.stringify(t.roles);
  el('result').href=t.path+'/result.json';
  el('coords').replaceChildren();
  for(const [name,pt] of t.endpoints){
    const row=el('coords').insertRow(); row.insertCell().textContent=name;
    for(const v of pt) row.insertCell().textContent=v.toFixed(3);
  }
  el('meaning').textContent = clip.evidence.operation==='wipe' ?
    'Grasp comes from the detected tool. The hand track supplies the reversal pairs A/B and C/D. The program rescales their relative layout to fit the observed surface and leaves room at the edges for the grasped tool.' :
    'Grasp comes from the detected item. Release is above the detected landing region, offset by the measured distance from the grasp to the object bottom.';
}
async function showClip(first=false) {
  const id=el('clip').value, clip=runs.find(r=>r.id===id), path='../clips/'+id, stamp=++generation;
  tracks=null; traceHand(); el('trial').replaceChildren();
  for(const t of clip.trials) option(el('trial'),t.id,t.title);
  const preferred=first?args.get('scene'):null;
  el('trial').value=clip.trials.some(t=>t.id===preferred)?preferred:clip.default_scene;
  el('human').src=path+'/human.mp4'; el('human').poster=path+'/poster.jpg';
  el('caption').textContent=clip.instruction;
  el('baseline').href='../templates/single-cycle/hand-tracks/nearest-all/actions/episodes/hand-only/?clip='+encodeURIComponent(id);
  el('policy').href=id+'/policy.py'; el('handdata').href=path+'/poses.json';
  el('evidence').textContent=clip.evidence.operation==='wipe' ?
    'The '+clip.evidence.hand+' hand track supplies '+clip.evidence.lanes.map(l=>l.cycles).join(' then ')+' reciprocal cycles. Each endpoint pair is the median of the measured hand reversals during that bout. The timed description supplies the default tool. Each scene executes the same source.' :
    'The height of the demonstrated carry arc above its start-to-end line was '+clip.evidence.carry_arch_ratio+' times its horizontal span. Python applies that ratio to the live grasp-to-target distance, with an 8 cm minimum clearance.';
  showTrial();
  const [data,code]=await Promise.all([(await request(path+'/poses.json')).json(),(await request(id+'/policy.py')).text()]);
  if(stamp===generation){tracks=data;el('code').textContent=code;traceHand();}
}
async function start(){
  const data=await (await request('index.json')).json(); runs=data.clips;
  for(const clip of runs) option(el('clip'),clip.id,clip.title);
  if(runs.some(r=>r.id===args.get('clip'))) el('clip').value=args.get('clip');
  el('scope').textContent=data.scope;
  const decisions=await (await request('catalog.json')).json();
  const list=el('coverage');
  for(const row of decisions){
    const p=document.createElement('p');
    if(row.roles){
      const a=document.createElement('a'); a.href=row.clip+'/policy.py';a.textContent=row.clip;p.append(a);
    }else{p.append(document.createTextNode(row.clip));}
    p.append(document.createTextNode(' · '+(row.reason || 'Compiled '+row.evidence.operation)+ ' · '+row.instruction));list.append(p);
  }
  el('clip').onchange=()=>showClip().catch(fail); el('trial').onchange=showTrial; el('camera').onchange=setCamera;
  el('human').onplay=animate; el('human').onseeked=traceHand; el('overlay').onchange=traceHand;
  await showClip(true);
}
function fail(e){el('error').textContent=e.message;}
start().catch(fail);
