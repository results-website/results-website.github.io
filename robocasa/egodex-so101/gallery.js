'use strict';
const by = id => document.getElementById(id);
const video = by('video'), canvas = by('pose'), ctx = canvas.getContext('2d');
const cap = (x, a, b) => Math.max(a, Math.min(x, b));
const title = s => s[0].toUpperCase() + s.slice(1);
// Same azimuth, elevation, and look-at point as the original external MuJoCo render.
const defaultOrbit = {yaw: 68*Math.PI/180, pitch: 19*Math.PI/180};
let orbit = {...defaultOrbit}, drag, viewpoint = 'head';
let clip, frame = 0, mode = 'mesh', activeLine, loadNumber = 0;
let sheets = new Map(), rows = [], pendingFrame = null, codeMode = 'policy', irLines = [];
const phaseNames = ['approach','carry','withdraw'];
function showError(message) {
  by('error').textContent = message;
  by('error').hidden = !message;
}
function legend() {
  const cameraLabel = viewpoint === 'head' ? 'Recorded video camera.' : 'Fixed external camera.';
  const skeletonLabel = viewpoint === 'head' ? cameraLabel : 'External camera. Drag to orbit.';
  by('legend').innerHTML = mode === 'mesh'
    ? cameraLabel + ' Gold shows the fitted SO-101. <span class="dot"></span> Tracked thumb and index fingertip when confident.'
    : skeletonLabel + ' <span class="dot"></span> Recorded human arm and hand &nbsp; <span class="dot robot"></span> SO-101 links and jaws. Grid spacing is 10 cm.';
}
function switchMode(which) {
  mode = which;
  by('mesh').setAttribute('aria-pressed', String(mode === 'mesh'));
  by('skeleton').setAttribute('aria-pressed', String(mode === 'skeleton'));
  const canOrbit = mode === 'skeleton' && viewpoint === 'external';
  by('viewtools').hidden = !canOrbit;
  canvas.style.cursor = canOrbit ? 'grab' : 'default';
  canvas.style.touchAction = canOrbit ? 'none' : 'pan-y';
  legend(); draw();
}
const fitFrame = () => Math.min(frame, clip.robot.length - 1);
const renderFrame = () => viewpoint === 'head' ? frame : fitFrame();
const sheetIndex = () => Math.floor(renderFrame() / 12);
function loadSheet(index) {
  if (sheets.has(index)) return sheets.get(index);
  const img = new Image(), id = clip.id, view = viewpoint;
  const isCurrent = () => clip?.id===id && mode==='mesh' && viewpoint===view && sheetIndex()===index;
  img.onload = () => { if (isCurrent()) draw(); };
  img.onerror = () => { if (isCurrent()) switchMode('skeleton'); };
  sheets.set(index, img);
  const folder = view === 'head' ? 'render-head' : 'render';
  img.src = 'assets/' + id + '/' + folder + '/' + index + '.webp';
  return img;
}
function drawSkeleton(w,h) {
  const external = viewpoint === 'external';
  const matrix = clip.camera.baseToCameraMm[frame];
  const cyaw = Math.cos(orbit.yaw), syaw = Math.sin(orbit.yaw);
  const cp = Math.cos(orbit.pitch), sp = Math.sin(orbit.pitch);
  const externalFy = 0.5/Math.tan(Math.PI/8); // The external view has a 45° vertical field of view.
  const [fx,fy,cx,cy] = external ? [externalFy*360/640,externalFy,0.5,0.5] : clip.camera.intrinsics;
  function cameraPoint(p) {
    const [x,y,z] = p;
    if (external) {
      const dx=x-165, dz=z-160, along=dx*cyaw+y*syaw;
      return [dx*syaw-y*cyaw, -along*sp-dz*cp, 750+along*cp-dz*sp];
    }
    return [0,4,8].map(k=>matrix[k]*x+matrix[k+1]*y+matrix[k+2]*z+matrix[k+3]);
  }
  const xy = ([x,y,z]) => [w*(fx*x/z+cx),h*(fy*y/z+cy)];
  const near = 6; // millimetres
  function line(a,b,color,width) {
    if (!a || !b) return;
    let start=cameraPoint(a), end=cameraPoint(b);
    if (start[2]<near && end[2]<near) return;
    if (start[2]<near || end[2]<near) {
      const t=(near-start[2])/(end[2]-start[2]);
      const intersection=start.map((v,i)=>v+t*(end[i]-v));
      if (start[2]<near) start=intersection; else end=intersection;
    }
    ctx.beginPath(); ctx.moveTo(...xy(start)); ctx.lineTo(...xy(end));
    ctx.lineWidth=width; ctx.strokeStyle=color; ctx.stroke();
  }
  function dot(p,color,r) {
    if (!p) return;
    const point=cameraPoint(p);
    if (point[2]<near) return;
    const [x,y]=xy(point);
    ctx.beginPath(); ctx.arc(x,y,r,0,Math.PI*2); ctx.fillStyle=color; ctx.fill();
  }
  ctx.fillStyle='#172c39';ctx.fillRect(0,0,w,h);ctx.lineCap='round';
  for (let i=-500;i<=500;i+=100) {
    line([i,-500,0],[i,500,0],'#29444e',.8);
    line([-500,i,0],[500,i,0],'#29444e',.8);
  }
  const hand=clip.human[frame], r=clip.robot[fitFrame()];
  const links=[[0,1],[1,2],[2,3],[3,4],[4,5],[5,7],[5,6],[6,8]];
  for (const [a,b] of links) line(r[a],r[b],'#ecae62',b<6?5:2.6);
  for (const p of r) dot(p,'#ffd29d',2.7);
  for (const [a,b] of clip.humanEdges) line(hand[a],hand[b],'#44d6c1',b<=2?3:1.45);
  for (const k of clip.tips) dot(hand[k],'#8dffe4',3.1);
}
function draw() {
  if (!clip) return;
  const rect=canvas.getBoundingClientRect(), w=rect.width, h=rect.height;
  if (!w || !h) return;
  const dpr=Math.min(devicePixelRatio||1,2), pw=Math.round(w*dpr), ph=Math.round(h*dpr);
  if (canvas.width!==pw || canvas.height!==ph) {canvas.width=pw;canvas.height=ph;}
  ctx.setTransform(dpr,0,0,dpr,0,0);
  if (mode==='skeleton') {drawSkeleton(w,h);return;}
  const index=sheetIndex(), image=loadSheet(index), cell=renderFrame()%12;
  if (image.complete && image.naturalWidth) {
    ctx.drawImage(image,cell%4*640,Math.floor(cell/4)*360,640,360,0,0,w,h);
  } else {
    ctx.fillStyle='#203541';ctx.fillRect(0,0,w,h);
    ctx.fillStyle='white';ctx.font='14px system-ui';ctx.fillText('Loading robot pose…',16,h/2);
  }
  if ((index+1)*12<(viewpoint==='head' ? clip.human.length : clip.robot.length)) loadSheet(index+1);
}
function updateFrame(value, force=false) {
  if (!clip) return;
  const next=cap(value,0,clip.human.length-1);
  if (!force && frame===next) return;
  frame=next;
  by('scrub').value=String(frame);
  by('counter').value=frame+' / '+(clip.human.length-1);
  by('scrub').setAttribute('aria-valuetext','Frame '+frame);
  const waypoint = clip.tags.find(t=>t.frame>=fitFrame()) || clip.tags[clip.tags.length-1];
  const compiled = codeMode!=='replay';
  const map=clip.policy.mapping;
  let index=map.findIndex(action=>action.frames[0]===frame && ['grasp','release'].includes(action.op));
  if(index<0) index=map.findIndex(action=>action.frames[0]<=frame && frame<=action.frames[1]);
  if(index<0) index=map.length-1;
  const action=map[index], key=compiled ? String(index) : waypoint.phase;
  const line=compiled ? (codeMode==='ir' ? irLines[index] : action.line) : waypoint.line;
  by('phase').textContent=compiled ? title(action.label) : title(waypoint.phase)+' · jaw '+(waypoint.phase==='carry'?'closed':'open');
  by('waypoint').textContent=compiled ? (frame>action.frames[1]?'Last inferred action ended at frame '+action.frames[1]:'Evidence at frames '+action.frames.join('–')) : frame>fitFrame() ? 'Final fitted pose held' : (frame===waypoint.frame?'Waypoint at frame ':'Next waypoint at frame ')+waypoint.frame;
  if (activeLine!==line || force) {
    if (rows[activeLine]) rows[activeLine].classList.remove('active');
    activeLine=line;rows[activeLine].classList.add('active');
    for (const btn of by('phases').children) {
      if(btn.dataset.phase===key) btn.setAttribute('aria-current','step');
      else btn.removeAttribute('aria-current');
    }
    if (by('follow').checked) {
      const box=by('code'), row=rows[activeLine];
      const y=row.getBoundingClientRect().top-box.getBoundingClientRect().top;
      if(y<4 || y>box.clientHeight-24) box.scrollTop+=y-box.clientHeight*.4;
    }
  }
  draw();
}
function timeFrame(t) {return Math.floor(t*clip.fps+.0001);}
function seekTo(value) {
  if (!clip) return;
  video.pause();
  const next=cap(value,0,clip.human.length-1);
  pendingFrame=next;
  if(video.readyState>=1) video.currentTime=(next+.25)/clip.fps;
  updateFrame(next,true);
}
function fromClock() {
  if (clip && pendingFrame===null && video.readyState>=2) updateFrame(timeFrame(video.currentTime));
}
function clock() {
  function tick(_,metadata) {
    if (clip && !video.paused && pendingFrame===null) updateFrame(timeFrame(metadata.mediaTime));
    video.requestVideoFrameCallback(tick);
  }
  if (video.requestVideoFrameCallback) video.requestVideoFrameCallback(tick);
  else video.addEventListener('timeupdate',fromClock);
}
function setButton() {
  const label=video.paused?'Play':'Pause';
  by('play').textContent=label;by('play').setAttribute('aria-label',label);
}
function populateCode() {
  const isIR=codeMode==='ir', replay=codeMode==='replay';
  for (const [id,mode] of [['taskcode','policy'],['ircode','ir'],['replaycode','replay']])
    by(id).setAttribute('aria-pressed',String(codeMode===mode));
  const file=replay ? 'clip_'+clip.id+'.py' : 'policy_'+clip.id+(isIR?'.ir.json':'.py');
  by('codefile').href='assets/'+clip.id+'/'+file+'?v=support-depth-1';
  by('codefile').textContent=isIR?'Download JSON':'Download .py';
  by('codehelp').textContent=isIR
    ? 'The extractor writes these ordered actions from the wrist track and labels. Distances are in metres. Advance and backtrack are fractions along the grasp-to-release direction.'
    : replay ? 'The calibrated CaP-X replay follows the fitted SO-101 waypoints.'
    : 'Every action below is compiled from this clip’s Action IR. Select an action to inspect its source frames. The animation shows the SO-101 fit.';
  by('codeevidence').hidden=replay;
  const src=by('source');src.replaceChildren();
  const text=isIR?JSON.stringify(clip.policy.ir,null,2):replay?clip.source:clip.policy.source;
  irLines=[];
  rows=text.trimEnd().split('\n').map((line,i)=>{
    if(isIR && line.trimStart().startsWith('"op":')) irLines.push(i);
    const el=document.createElement('span');el.textContent=line||' ';src.append(el);return el;
  });
  by('code').scrollTop=0;by('code').scrollLeft=0;activeLine=undefined;
  by('phases').replaceChildren();
  const links=replay
    ? phaseNames.map(phase=>({label:phase, key:phase, jump:clip.tags.find(t=>t.phase===phase)?.frame}))
    : clip.policy.mapping.map((a,i)=>({label:a.label, key:String(i), jump:a.frames[0]+(a.op==='transport'?1:0)}));
  for(const entry of links) {
    if(entry.jump===undefined)continue;
    const btn=document.createElement('button');btn.dataset.phase=entry.key;btn.textContent=title(entry.label);
    btn.onclick=()=>seekTo(entry.jump);by('phases').append(btn);
  }
}
function chooseCodeMode(which) {
  codeMode=which;
  if(clip) {populateCode();updateFrame(frame,true);}
}
const frankaVideo = by('frankaVideo');
let selectedTrial = null;
function updateExecutedLine() {
  if (!clip || !selectedTrial) return;
  const t = frankaVideo.currentTime + selectedTrial.first_frame_s;
  const last = selectedTrial.timeline.filter(entry => entry.t <= t + .00001).pop();
  if (!last || t >= selectedTrial.result.duration_s - 1) {
    by('execLine').textContent = last ? 'After program exit' : 'Before the first API call';
    by('execCode').textContent = last ? 'Measuring the settled object.' : 'Settling the initial scene.';
    return;
  }
  const lines = clip.policy.source.split('\n');
  const comment = lines.slice(0, last.line).reverse().find(line => line.startsWith('    # '));
  const action = comment?.includes(' · ') ? title(comment.split(' · ')[1]) : 'Placement check';
  by('execLine').textContent = action + ' · line ' + last.line + ' · ' + last.api;
  by('execCode').textContent = lines[last.line - 1].trim();
}
function drawSupportMap(support) {
  by('measuredView').hidden = !support;
  if (!support) return;
  by('sensorPitch').textContent = (support.pitch * 1000).toFixed(1) + ' mm';
  const canvas = by('supportMap'), ctx = canvas.getContext('2d');
  const [h, w] = support.shape;
  const scale = Math.min((canvas.width - 8) / w, (canvas.height - 8) / h);
  const x0 = (canvas.width - w * scale) / 2, y0 = (canvas.height - h * scale) / 2;
  ctx.fillStyle = '#142b38'; ctx.fillRect(0, 0, canvas.width, canvas.height);
  const bits = Uint8Array.from(support.mask.match(/../g), b => parseInt(b, 16));
  ctx.fillStyle = '#418b83';
  for (let index = 0; index < h * w; index++) {
    if (bits[index >> 3] & (128 >> (index % 8))) {
      ctx.fillRect(x0 + (index % w) * scale, y0 + (h - 1 - Math.floor(index / w)) * scale, scale + .3, scale + .3);
    }
  }
  ctx.strokeStyle = '#ffcc79'; ctx.lineWidth = 2.5;
  const pixels = scale / support.pitch;
  ctx.strokeRect(x0 + (support.lo[0] - support.origin[0]) * pixels,
    y0 + h * scale - (support.hi[1] - support.origin[1]) * pixels,
    (support.hi[0] - support.lo[0]) * pixels, (support.hi[1] - support.lo[1]) * pixels);
}
function selectTrial() {
  const trial = clip.franka.trials[by('frankaTrial').selectedIndex];
  selectedTrial = trial; drawSupportMap(trial.support);
  const r = trial.result, base = 'assets/' + clip.id + '/franka/trial-' + r.seed;
  frankaVideo.pause(); frankaVideo.src = base + '.mp4'; frankaVideo.load();
  by('execTrace').href = base + '.json';
  by('execVideoFile').href = base + '.mp4';
  by('execProgram').href = 'assets/' + clip.id + '/policy_' + clip.id + '.py';
  by('execOutcome').textContent = r.success ? 'Successful transfer' : 'Transfer failed';
  const cm = m => (m * 100).toFixed(1) + ' cm';
  const metrics = [
    ['Both fingers contacted object', r.grasp_contact ? 'Yes' : 'No'],
    ['Maximum lift while grasped', cm(r.lift_m)],
    ['Gripper released', r.released ? 'Yes' : 'No'],
    ['Settled on goal support', r.placed ? 'Yes' : 'No'],
    ['Final distance from goal center', cm(r.final_xy_error_m)]
  ];
  by('execMetrics').replaceChildren(...metrics.map(([label, value]) => {
    const group = document.createElement('div'), term = document.createElement('dt'), data = document.createElement('dd');
    term.textContent = label; data.textContent = value; group.append(term, data); return group;
  }));
  by('execStop').textContent = r.completed ? 'Program returned normally.' : 'Program stopped. ' + r.policy_error;
  updateExecutedLine();
}
function populateExecutions() {
  const trials = clip.franka?.trials || [];
  by('execBody').hidden = !trials.length;
  by('execCount').textContent = trials.length
    ? trials.filter(t => t.result.success).length + ' / ' + trials.length + ' successful transfers'
    : 'No recorded execution for this program version';
  if (!trials.length) return;
  const choices = trials.map(({result:r}) => new Option('Seed ' + r.seed + ' · ' + (r.success ? 'success' : 'failed'), r.seed));
  by('frankaTrial').replaceChildren(...choices); selectTrial();
}
by('frankaTrial').onchange = selectTrial;
for (const event of ['timeupdate','seeked','loadeddata']) frankaVideo.addEventListener(event, updateExecutedLine);
function populate() {
  populateExecutions();
  by('meta').textContent='EgoDex test set · basic_pick_place/'+clip.id+' · '+title(clip.side)+' hand · '+clip.human.length+' frames at '+clip.fps+' Hz';
  by('task').textContent=clip.description;
  by('scrub').max=String(clip.human.length-1);
  const dir='assets/'+clip.id+'/';
  populateCode();
  const policy=clip.policy, audit=policy.audit;
  by('demoevidence').textContent='The extractor found '+policy.ir.actions.filter(a=>a.op==='transport').length+' transport segments. The labels name the item and goal. Changes in wrist height and horizontal direction determine which movements appear in the program.';
  by('auditevidence').textContent='The automatic lift and release estimates are frames '+policy.lift+' and '+policy.release+'.'+(audit ? ' Independent video review marked lift-off at '+audit.lift_lo+'–'+audit.lift_hi+' and release at '+audit.release_lo+'–'+audit.release_hi+'.' : '');
  const named=clip.metrics.named, chamfer=clip.metrics.chamfer;
  by('tested').textContent=named.scored_odd_frames+' reliable odd frames scored against human landmarks. The fit uses even frames. The waypoint replay contains '+clip.tags.length+' Cartesian targets.';
  by('metrics').replaceChildren();
  for (const [label,key] of [['Pinch center','center_mean_mm'],['Paired tips','named_tip_mean_mm'],['Opening width','aperture_mean_abs_mm']]) {
    const row=by('metrics').insertRow();
    for(const txt of [label,named[key].toFixed(2)+' mm',chamfer[key].toFixed(2)+' mm'])row.insertCell().textContent=txt;
  }
  by('downloads').replaceChildren();
  const files=[['Action IR · JSON',dir+'policy_'+clip.id+'.ir.json'],['Original video · MP4',dir+clip.id+'.mp4'],['Original poses · HDF5',dir+clip.id+'.hdf5'],['Fitted joints & tool poses · NPZ',dir+'clip_'+clip.id+'.npz'],['Fit metrics · JSON','assets/fit_metrics.json']];
  for(const [name,url] of files) {
    const a=document.createElement('a'),li=document.createElement('li');
    a.textContent=name;a.href=url;a.download='';li.append(a);by('downloads').append(li);
  }
}
async function loadClip() {
  const id=location.hash.match(/^#clip-(122|96|154)$/)?.[1] || '122';
  const request=++loadNumber;
  frankaVideo.pause(); selectedTrial=null; frankaVideo.removeAttribute('src'); frankaVideo.load();
  by('execBody').hidden=true; by('execCount').textContent='';
  video.pause();clip=null;sheets=new Map();pendingFrame=null;by('play').disabled=true;showError('');
  video.removeAttribute('src');video.load();
  for (const link of document.querySelectorAll('.clips a')) {
    if(link.dataset.id===id)link.setAttribute('aria-current','page');else link.removeAttribute('aria-current');
  }
  try {
    const response=await fetch('assets/'+id+'/viewer.json?v=support-depth-1');
    if(!response.ok) throw Error('Pose file unavailable');
    const result=await response.json();
    if(request!==loadNumber) return;
    clip=result;frame=0;orbit={...defaultOrbit};populate();
    updateFrame(0,true);
    video.src='assets/'+id+'/playback.mp4';video.load();
    video.playbackRate=Number(by('speed').value);
  } catch {
    if(request===loadNumber) showError('Could not load this example. Reload the page to try again.');
  }
}
by('ircode').onclick=()=>chooseCodeMode('ir');
by('taskcode').onclick=()=>chooseCodeMode('policy');
by('replaycode').onclick=()=>chooseCodeMode('replay');
by('play').onclick=async()=>{
  if (!clip) return;
  if(!video.paused) {video.pause();return;}
  if(video.ended || frame>=clip.human.length-1) video.currentTime=0;
  pendingFrame=null;
  try {await video.play();} catch {showError('Video playback could not start. Try the original video download.');}
};
video.addEventListener('play',setButton);video.addEventListener('pause',setButton);
video.addEventListener('ended',()=>{if(clip)updateFrame(clip.human.length-1);setButton();});
video.addEventListener('loadedmetadata',()=>{if(clip && pendingFrame!==null)video.currentTime=(pendingFrame+.25)/clip.fps;});
video.addEventListener('loadeddata',()=>{if(clip)by('play').disabled=false;});
video.addEventListener('seeked',()=>{pendingFrame=null;if(video.paused)fromClock();});
video.addEventListener('error',()=>{if(clip && video.getAttribute('src'))showError('This browser could not open the playback video. Pose scrubbing and source downloads are available below.');});
by('scrub').oninput=e=>seekTo(Number(e.target.value));
by('back').onclick=()=>seekTo(frame-1);by('forward').onclick=()=>seekTo(frame+1);
by('speed').onchange=e=>{video.playbackRate=Number(e.target.value);};
by('follow').onchange=()=>updateFrame(frame,true);
by('mesh').onclick=()=>switchMode('mesh');by('skeleton').onclick=()=>switchMode('skeleton');
by('viewpoint').onchange=e=>{
  viewpoint=e.target.value;drag=null;orbit={...defaultOrbit};sheets=new Map();switchMode(mode);
};
by('reset').onclick=()=>{orbit={...defaultOrbit};draw();};
canvas.onpointerdown=e=>{
  if (mode!=='skeleton' || viewpoint!=='external' || !clip)return;
  drag={x:e.clientX,y:e.clientY,...orbit};canvas.setPointerCapture(e.pointerId);
};
canvas.onpointermove=e=>{
  if(!drag)return;
  orbit.yaw=drag.yaw+(e.clientX-drag.x)*.009;orbit.pitch=cap(drag.pitch-(e.clientY-drag.y)*.009,-1.3,1.3);
  draw();
};
canvas.onpointerup=canvas.onpointercancel=()=>{drag=null;};
new ResizeObserver(draw).observe(canvas);
window.addEventListener('hashchange',loadClip);
legend();clock();loadClip();
