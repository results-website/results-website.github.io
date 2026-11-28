'use strict';
const by = id => document.getElementById(id);
const video = by('video'), canvas = by('pose'), ctx = canvas.getContext('2d');
const cap = (x, a, b) => Math.max(a, Math.min(x, b));
const title = s => s[0].toUpperCase() + s.slice(1);
const defaultOrbit = {yaw: 1.1, pitch: .37};
let orbit = {...defaultOrbit}, bounds, drag;
let clip, frame = 0, mode = 'mesh', activeLine, loadNumber = 0;
let sheets = new Map(), rows = [], pendingFrame = null;
function showError(message) {
  by('error').textContent = message;
  by('error').hidden = !message;
}
function legend() {
  by('legend').innerHTML = mode === 'mesh'
    ? '<span class="dot"></span> Tracked index fingertip and thumb, shown when confident. Gold shows the SO-101 at its fitted joint angles.'
    : '<span class="dot"></span> Recorded human arm and hand &nbsp; <span class="dot robot"></span> SO-101 links and jaws. Drag to rotate. The grid is spaced 10 cm apart.';
}
function switchMode(which) {
  mode = which;
  by('mesh').setAttribute('aria-pressed', String(mode === 'mesh'));
  by('skeleton').setAttribute('aria-pressed', String(mode === 'skeleton'));
  by('viewtools').hidden = mode === 'mesh';
  canvas.style.cursor = mode === 'mesh' ? 'default' : 'grab';
  canvas.style.touchAction = mode === 'mesh' ? 'pan-y' : 'none';
  legend(); draw();
}
function loadSheet(index) {
  if (sheets.has(index)) return sheets.get(index);
  const img = new Image(), id = clip.id;
  img.onload = () => { if (clip?.id === id && mode === 'mesh' && sheetIndex() === index) draw(); };
  img.onerror = () => { if (clip?.id === id && mode === 'mesh') switchMode('skeleton'); };
  sheets.set(index, img);
  img.src = 'assets/' + id + '/render/' + index + '.webp';
  return img;
}
const fitFrame = () => Math.min(frame, clip.robot.length - 1);
const sheetIndex = () => Math.floor(fitFrame() / 12);
function project(p) {
  const [x,y,z] = p, c = Math.cos(orbit.yaw), s = Math.sin(orbit.yaw);
  return [x*s-y*c, (x*c+y*s)*Math.sin(orbit.pitch)-z*Math.cos(orbit.pitch)];
}
function resetBounds() {
  if (!clip) return;
  let xmin=Infinity, xmax=-Infinity, ymin=Infinity, ymax=-Infinity;
  for (let i=0; i<clip.human.length; i+=3) {
    for (const p of [...clip.human[i], ...clip.robot[Math.min(i,clip.robot.length-1)]]) {
      if (!p) continue;
      const [x,y]=project(p);
      xmin=Math.min(xmin,x); xmax=Math.max(xmax,x); ymin=Math.min(ymin,y); ymax=Math.max(ymax,y);
    }
  }
  bounds = {cx:(xmin+xmax)/2, cy:(ymin+ymax)/2, w:xmax-xmin, h:ymax-ymin};
}
function drawSkeleton(w,h) {
  const scale = Math.min(w*.9/bounds.w, h*.84/bounds.h);
  function xy(p) {
    const [x,y]=project(p);
    return [(x-bounds.cx)*scale+w/2,(y-bounds.cy)*scale+h/2];
  }
  function line(a,b,color,width) {
    if (!a || !b) return;
    ctx.beginPath(); ctx.moveTo(...xy(a)); ctx.lineTo(...xy(b));
    ctx.lineWidth=width; ctx.strokeStyle=color; ctx.stroke();
  }
  function dot(p,color,r) {
    if (!p) return;
    const [x,y]=xy(p);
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
  const index=sheetIndex(), image=loadSheet(index), cell=fitFrame()%12;
  if (image.complete && image.naturalWidth) {
    ctx.drawImage(image,cell%4*640,Math.floor(cell/4)*360,640,360,0,0,w,h);
  } else {
    ctx.fillStyle='#203541';ctx.fillRect(0,0,w,h);
    ctx.fillStyle='white';ctx.font='14px system-ui';ctx.fillText('Loading robot pose…',16,h/2);
  }
  if ((index+1)*12<clip.robot.length) loadSheet(index+1);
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
  by('phase').textContent=title(waypoint.phase)+' · jaw '+(waypoint.phase==='carry'?'closed':'open');
  by('waypoint').textContent=frame>fitFrame() ? 'Final fitted pose held' : (frame===waypoint.frame?'Waypoint at frame ':'Next waypoint at frame ')+waypoint.frame;
  if (activeLine!==waypoint.line || force) {
    if (rows[activeLine]) rows[activeLine].classList.remove('active');
    activeLine=waypoint.line;rows[activeLine].classList.add('active');
    for (const btn of by('phases').children) {
      if(btn.dataset.phase===waypoint.phase) btn.setAttribute('aria-current','step');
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
function populate() {
  by('meta').textContent='EgoDex test set · basic_pick_place/'+clip.id+' · '+title(clip.side)+' hand · '+clip.human.length+' frames at '+clip.fps+' Hz';
  by('task').textContent=clip.description;
  by('scrub').max=String(clip.human.length-1);
  const dir='assets/'+clip.id+'/';
  const src=by('source');src.replaceChildren();
  rows=clip.source.trimEnd().split('\n').map(line=>{
    const el=document.createElement('span');el.textContent=line||' ';src.append(el);return el;
  });
  by('code').scrollTop=0;by('code').scrollLeft=0;activeLine=undefined;
  by('phases').replaceChildren();
  for (const phase of ['approach','carry','withdraw']) {
    const tag=clip.tags.find(t=>t.phase===phase);
    if(!tag) continue;
    const btn=document.createElement('button');btn.dataset.phase=phase;btn.textContent=title(phase);
    btn.onclick=()=>seekTo(tag.frame);by('phases').append(btn);
  }
  const named=clip.metrics.named, chamfer=clip.metrics.chamfer;
  by('tested').textContent=named.scored_odd_frames+' reliable odd frames scored against human landmarks. The fit uses even frames. The program contains '+clip.tags.length+' Cartesian waypoints.';
  by('metrics').replaceChildren();
  for (const [label,key] of [['Pinch center','center_mean_mm'],['Paired tips','named_tip_mean_mm'],['Opening width','aperture_mean_abs_mm']]) {
    const row=by('metrics').insertRow();
    for(const txt of [label,named[key].toFixed(2)+' mm',chamfer[key].toFixed(2)+' mm'])row.insertCell().textContent=txt;
  }
  by('codefile').href=dir+'clip_'+clip.id+'.py';by('downloads').replaceChildren();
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
    const response=await fetch('assets/'+id+'/viewer.json');
    if(!response.ok) throw Error('Pose file unavailable');
    const result=await response.json();
    if(request!==loadNumber) return;
    clip=result;frame=0;orbit={...defaultOrbit};resetBounds();populate();
    updateFrame(0,true);
    video.src='assets/'+id+'/playback.mp4';video.load();
    video.playbackRate=Number(by('speed').value);
  } catch {
    if(request===loadNumber) showError('Could not load this example. Reload the page to try again.');
  }
}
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
by('reset').onclick=()=>{orbit={...defaultOrbit};resetBounds();draw();};
canvas.onpointerdown=e=>{
  if (mode!=='skeleton' || !clip)return;
  drag={x:e.clientX,y:e.clientY,...orbit};canvas.setPointerCapture(e.pointerId);
};
canvas.onpointermove=e=>{
  if(!drag)return;
  orbit.yaw=drag.yaw+(e.clientX-drag.x)*.009;orbit.pitch=cap(drag.pitch-(e.clientY-drag.y)*.009,-1.3,1.3);
  resetBounds();draw();
};
canvas.onpointerup=canvas.onpointercancel=()=>{drag=null;};
new ResizeObserver(draw).observe(canvas);
window.addEventListener('hashchange',loadClip);
legend();clock();loadClip();
