'use strict';
const by = id => document.getElementById(id);
const video = by('video'), canvas = by('pose'), ctx = canvas.getContext('2d');
const cap = (x, a, b) => Math.max(a, Math.min(x, b));
const title = s => s[0].toUpperCase() + s.slice(1);
// Same azimuth, elevation, and look-at point as the original external MuJoCo render.
const defaultOrbit = {yaw: 68*Math.PI/180, pitch: 19*Math.PI/180};
let orbit = {...defaultOrbit}, drag, viewpoint = 'head';
let clip, frame = 0, mode = 'mesh', activeLine, loadNumber = 0;
let sheets = new Map(), rows = [], pendingFrame = null, codeMode = 'policy';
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
  const policy = codeMode==='policy';
  const phaseIndex=frame<=clip.policy.lift ? 0 : frame<=clip.policy.release ? 1 : 2;
  const phase=policy ? phaseNames[phaseIndex] : waypoint.phase;
  const line=policy ? clip.policy.lines[phaseIndex] : waypoint.line;
  by('phase').textContent=policy ? title(phase)+' reference' : title(phase)+' · jaw '+(phase==='carry'?'closed':'open');
  by('waypoint').textContent=policy ? 'Estimated human phase' : frame>fitFrame() ? 'Final fitted pose held' : (frame===waypoint.frame?'Waypoint at frame ':'Next waypoint at frame ')+waypoint.frame;
  if (activeLine!==line || force) {
    if (rows[activeLine]) rows[activeLine].classList.remove('active');
    activeLine=line;rows[activeLine].classList.add('active');
    for (const btn of by('phases').children) {
      if(btn.dataset.phase===phase) btn.setAttribute('aria-current','step');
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
  const policy=codeMode==='policy';
  by('taskcode').setAttribute('aria-pressed',String(policy));by('replaycode').setAttribute('aria-pressed',String(!policy));
  by('codefile').href='assets/'+clip.id+'/'+(policy?'policy_':'clip_')+clip.id+'.py?v=capx-franka-1';
  by('codehelp').textContent=policy
    ? 'CaP-Gym runs this task policy with its FrankaControlApi functions in scope. Scrubbing highlights the corresponding human phase. The animation shows the SO-101 fit.'
    : 'The replay calls CaP-X goto_pose for each fitted waypoint. Supply the calibrated base and tool transforms to replay() to express these poses in the target robot’s frame.';
  by('codeevidence').hidden=!policy;
  const src=by('source');src.replaceChildren();
  rows=(policy?clip.policy.source:clip.source).trimEnd().split('\n').map(line=>{
    const el=document.createElement('span');el.textContent=line||' ';src.append(el);return el;
  });
  by('code').scrollTop=0;by('code').scrollLeft=0;activeLine=undefined;
  by('phases').replaceChildren();
  for (const [index,phase] of phaseNames.entries()) {
    const tag=clip.tags.find(t=>t.phase===phase);
    if(!tag) continue;
    const btn=document.createElement('button');btn.dataset.phase=phase;btn.textContent=title(phase);
    btn.onclick=()=>seekTo(policy ? [0,clip.policy.lift+1,clip.policy.release+1][index] : tag.frame);by('phases').append(btn);
  }
 }
function chooseCodeMode(which) {
  codeMode=which;
  if(clip) {populateCode();updateFrame(frame,true);}
}
function populate() {
  by('meta').textContent='EgoDex test set · basic_pick_place/'+clip.id+' · '+title(clip.side)+' hand · '+clip.human.length+' frames at '+clip.fps+' Hz';
  by('task').textContent=clip.description;
  by('scrub').max=String(clip.human.length-1);
  const dir='assets/'+clip.id+'/';
  populateCode();
  const policy=clip.policy, audit=policy.audit;
  by('demoevidence').textContent='EgoDex names the item, source and destination. The estimated wrist rise is '+(100*policy.rise).toFixed(1)+' cm. CaP-X supplies the grasp position and orientation from the target scene.';
  by('auditevidence').textContent='The automatic lift and release estimates are frames '+policy.lift+' and '+policy.release+'.'+(audit ? ' Independent video review marked lift-off at '+audit.lift_lo+'–'+audit.lift_hi+' and release at '+audit.release_lo+'–'+audit.release_hi+'.' : '');
  const named=clip.metrics.named, chamfer=clip.metrics.chamfer;
  by('tested').textContent=named.scored_odd_frames+' reliable odd frames scored against human landmarks. The fit uses even frames. The waypoint replay contains '+clip.tags.length+' Cartesian targets.';
  by('metrics').replaceChildren();
  for (const [label,key] of [['Pinch center','center_mean_mm'],['Paired tips','named_tip_mean_mm'],['Opening width','aperture_mean_abs_mm']]) {
    const row=by('metrics').insertRow();
    for(const txt of [label,named[key].toFixed(2)+' mm',chamfer[key].toFixed(2)+' mm'])row.insertCell().textContent=txt;
  }
  by('downloads').replaceChildren();
  const files=[['Original video · MP4',dir+clip.id+'.mp4'],['Original poses · HDF5',dir+clip.id+'.hdf5'],['Fitted joints & tool poses · NPZ',dir+'clip_'+clip.id+'.npz'],['Fit metrics · JSON','assets/fit_metrics.json']];
  for(const [name,url] of files) {
    const a=document.createElement('a'),li=document.createElement('li');
    a.textContent=name;a.href=url;a.download='';li.append(a);by('downloads').append(li);
  }
}
async function loadClip() {
  const id=location.hash.match(/^#clip-(122|96|154)$/)?.[1] || '122';
  const request=++loadNumber;
  video.pause();clip=null;sheets=new Map();pendingFrame=null;by('play').disabled=true;showError('');
  video.removeAttribute('src');video.load();
  for (const link of document.querySelectorAll('.clips a')) {
    if(link.dataset.id===id)link.setAttribute('aria-current','page');else link.removeAttribute('aria-current');
  }
  try {
    const response=await fetch('assets/'+id+'/viewer.json?v=capx-franka-1');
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
