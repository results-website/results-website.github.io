'use strict';
const el = id => document.getElementById(id);
const video = el('video'), robot = el('robot-video');
const labels = {both:'Two moving hands', left:'Left hand only', right:'Right hand only', unresolved:'Unresolved'};
let rows = [], draw, active = null, visible = [], poses = null, revision = 0;
const get = async (path, type='json') => {
  const r = await fetch(path);
  if (!r.ok) throw Error(path+' · HTTP '+r.status);
  return type==='json' ? r.json() : r.text();
};
function node(type, text='') {const n=document.createElement(type); n.textContent=text; return n;}
function link(text,url) {const a=node('a',text);a.href=url;return a;}
function fail(e) {el('error').textContent=e.message;}
function state(row) {
  const threshold = Number(el('threshold').value);
  const activeSides = [];
  for (const side of ['left','right']) {
    const s = row.estimate.sides[side];
    if (!s || s.valid_windows<5 || s.total_windows<5) return 'unresolved';
    const needed = threshold*s.total_windows;
    if (s.active_windows>=needed) activeSides.push(side);
    else if (s.active_windows+s.total_windows-s.valid_windows>=needed) return 'unresolved';
  }
  return activeSides.length===2 ? 'both' : activeSides[0] || 'unresolved';
}
const folder = r => 'clips/'+r.id+'/';
function syncUrl(id, replace) {
  const u = new URL(location.href);
  for (const [key,id] of [['hand','hand'],['q','query'],['cutoff','threshold'],['program','program']]) {
    const v=el(id).value;
    if (!v || (key==='cutoff'&&v==='.15')) u.searchParams.delete(key);
    else u.searchParams.set(key,v);
  }
  u.hash=id || '';
  if(u.href!==location.href)history[replace?'replaceState':'pushState'](null,'',u);
}
function overlay() {
  const canvas=el('overlay'), ctx=canvas.getContext('2d');
  ctx.clearRect(0,0,canvas.width,canvas.height);
  if(!active)return;
  const f=Math.min(active.frames-1,Math.max(0,Math.floor(video.currentTime*30+0.001)));
  el('time').textContent='Frame '+(f+1)+' of '+active.frames;
  if(poses && el('pose-toggle').checked)drawHandPoses(ctx,poses,f);
}
function media(v, src) {
  v.pause();
  if(src)v.src=src;
  else v.removeAttribute('src');
  v.load();
}
function measurements(r) {
  el('prediction').textContent=labels[state(r)];
  const bars=el('activity-bars');bars.replaceChildren();
  for(const side of ['left','right']){
    const s=r.estimate.sides[side], line=node('div');line.className='activity-label';
    const [lo,hi]=s?.active_fraction_bounds || [0,1];
    const pct=n=>(n*100).toFixed(1)+'%';
    line.append(node('span',side==='left'?'Left active windows':'Right active windows'),node('span',lo===hi?pct(lo):pct(lo)+' – '+pct(hi)));
    const bar=node('div');bar.className='track';
    for(const [cls,w] of [['upper',hi],['lower',lo]]){const fill=node('span');fill.className=cls;fill.style.width=(w*100)+'%';bar.append(fill);}
    bars.append(line,bar);
  }
  el('known-hand').textContent=r.declared_hand?'EgoDex hand attribute: '+r.declared_hand+'.':'EgoDex provides no hand attribute for this recording.';
}
function selectClip(r, replace=false) {
  if(!r)return;
  syncUrl(r.id,replace);
  el('position').textContent='Draw '+(rows.indexOf(r)+1)+' / '+rows.length;
  const at=visible.indexOf(r);el('prev').disabled=at<=0;el('next').disabled=at>=visible.length-1;
  for(const card of el('grid').children)card.setAttribute('aria-current',String(card.dataset.id===r.id));
  measurements(r);
  if(active?.id===r.id)return;
  const ticket=++revision,base=folder(r);
  el('template-comparison').href='templates/#'+r.id;
  active=r;poses=null;el('error').textContent='';
  el('original-command').textContent='python get_sample_video.py '+r.id+' --out original.mp4';
  el('record').textContent=r.id;el('title').textContent=r.title;el('caption').textContent=r.caption?'“'+r.caption+'”':'Source caption unavailable';
  video.poster=base+'poster.jpg';media(video,base+'human.mp4');overlay();
  get(base+'poses.json').then(p=>{if(revision===ticket){poses=p;overlay();}}).catch(e=>{if(revision===ticket)fail(e)});
  el('downloads').replaceChildren(link('Original 3D poses (.hdf5.gz)',base+'original.hdf5.gz'),link('2D hand tracks',base+'poses.json'),link('Clip measurements',base+'clip.json'));
  el('version-box').hidden=!r.legacy;el('version').value='observed';showProgram();
}
let programRevision=0;
function currentRun(){return el('version').value==='legacy'?active?.legacy:active?.robot;}
function showProgram(){
  const r=active,run=currentRun(),seq=++programRevision;
  el('run').hidden=!run;el('code-detail').open=false;el('code').textContent='';el('fit').replaceChildren();
  if(!run){media(robot,null);el('robot-note').textContent=r.reason;return;}
  const files=folder(r)+run.directory+'/';
  if(el('version').value==='legacy'){
    const name=run.kind==='routed'?'Earlier hand-assigned policy':'Earlier single-arm baseline';
    el('robot-note').textContent=name+' · '+(run.passed?'Passed':'Failed')+' the object-effect check in its task fixture.';
  } else {
    el('robot-note').textContent='Compiled from 3D hand motion with the task name and caption hidden. The execution measures how closely each Franka follows the demonstrated motion.';
    const box=el('fit'),details=r.motion_detail;
    if(details){
      const bits=[];
      if(details.cycles)bits.push(details.cycles+' repeated stroke cycles');
      if(details.grip_transitions)bits.push(details.grip_transitions+' inferred finger opening/closing transitions');
      if(details.relative.length)bits.push('moving origin for the '+details.relative.join(' and ')+' hand');
      if(details.partial)bits.push('only reliably moving hands included');
      if(bits.length)box.append(node('p',bits.join(' · ')+'.'));
    }
    for(const [side,m] of Object.entries(run.arms)){
      box.append(node('p',side[0].toUpperCase()+side.slice(1)+' gripper · '+m.position_rmse_cm+' cm RMS position error against the hand track ('+m.generated_path_rmse_cm+' cm for the commanded path, '+m.hold_still_rmse_cm+' cm if the gripper stayed at its starting position). Scored '+Math.round(m.coverage*100)+'% of source frames.'));
    }
    if(Object.keys(run.arms).length===2)box.append(node('p','Contact between the two robots in '+run.interarm_contact_frames+' of '+run.frames+' simulated frames.'));
    for(const [side,m] of Object.entries(run.proxy))box.append(node('p',side+' pinch-site proxy · '+m.two_pad_frames+' frames of two-finger contact, '+m.peak_rise_cm+' cm maximum rise.'));
    box.append(node('small','The scene uses a generic work surface. A pinch followed by a lift can add a test block at that site. The demonstrated object and task outcome are unverified.'));
  }
  media(robot,files+el('camera').value+'.mp4');
  el('robot-links').replaceChildren(link('Python',files+run.source),link('Action representation',files+run.representation),link('Execution trace',files+'trace.json'),link('Executed joint states and goals',files+'robot-states.npz'));
  get(files+run.source,'text').then(s=>{if(seq===programRevision)el('code').textContent=s}).catch(e=>{if(seq===programRevision)fail(e)});
}
el('version').onchange=showProgram;

function refresh(want,replace=true) {
  const q=el('query').value.trim().toLowerCase().replaceAll('_',' ');
  const hand=el('hand').value, program=el('program').value;
  const counts={both:0,left:0,right:0,unresolved:0};
  visible=rows.filter(r=>{
    const h=state(r);counts[h]++;
    return (!hand||hand===h) && (!program||(program==='previous'?Boolean(r.legacy):Boolean(r.robot)===(program==='executed'))) && (!q || (r.id.replaceAll('_',' ')+' '+r.caption).toLowerCase().includes(q));
  });
  el('totals').textContent='At '+Math.round(Number(el('threshold').value)*100)+'% activity: '+counts.both+' two hands · '+counts.left+' left only · '+counts.right+' right only · '+counts.unresolved+' unresolved';
  el('matches').textContent=visible.length+' of '+rows.length;
  const grid=el('grid');grid.replaceChildren();
  for(const r of visible){
    const a=link('','#'+r.id);a.className='card';a.dataset.id=r.id;
    const img=node('img');img.src=folder(r)+'poster.jpg';img.loading='lazy';img.alt='';
    a.append(img,node('strong',r.title),node('small','Draw '+(rows.indexOf(r)+1)+' · '+labels[state(r)]));
    a.onclick=e=>{if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;e.preventDefault();selectClip(r);el('viewer').scrollIntoView({block:'start'});};
    grid.append(a);
  }
  el('viewer').hidden=!visible.length;
  if(!visible.length){
    ++revision;active=null;poses=null;media(video,null);media(robot,null);
    grid.append(node('p','No recordings match these filters.'));syncUrl('',true);return;
  }
  selectClip(visible.find(r=>r.id===want)||visible[0],replace);
}
function fromUrl() {
  const u=new URL(location.href);
  el('query').value=u.searchParams.get('q') || '';
  const h=u.searchParams.get('hand');el('hand').value=h&&Object.hasOwn(labels,h)?h:'';
  const prog=u.searchParams.get('program');el('program').value=['executed','none','previous'].includes(prog)?prog:'';
  const cutoff=u.searchParams.get('cutoff');el('threshold').value=Array.from(el('threshold').options).some(o=>o.value===cutoff)?cutoff:'.15';
  refresh(decodeURIComponent(u.hash.slice(1)));
}
el('prev').onclick=()=>selectClip(visible[visible.indexOf(active)-1]);
el('next').onclick=()=>selectClip(visible[visible.indexOf(active)+1]);
el('query').oninput=el('hand').onchange=el('program').onchange=el('threshold').onchange=()=>refresh(active?.id);
el('pose-toggle').onchange=overlay;
el('browse-link').onclick=e=>{e.preventDefault();el('browse').scrollIntoView();};
el('camera').onchange=()=>{if(!currentRun())return;const t=robot.currentTime,wasPlaying=!robot.paused,seq=programRevision;
  robot.addEventListener('loadedmetadata',()=>{if(programRevision===seq){robot.currentTime=t;if(wasPlaying)robot.play().catch(fail)}},{once:true});
  media(robot,folder(active)+currentRun().directory+'/'+el('camera').value+'.mp4');
};
for (const ev of ['loadeddata','seeked','timeupdate'])video.addEventListener(ev,overlay);
function animate(){if(!video.paused)overlay();requestAnimationFrame(animate);}
Promise.all([get('index.json'),get('sample.json')]).then(([index,sample])=>{
  rows=index.clips;draw=sample;
  el('scope').textContent='A uniform random sample of '+rows.length+' of the '+draw.population.toLocaleString('en-US')+' EgoDex recordings. The draw spans '+index.tasks+' task types across all seven release archives.';
  el('method').textContent='Each recording had equal probability. Seed '+sample.seed+' selected the clips without replacement before measuring motion or running the compiler. Results use the original draw order.';
  const observed=rows.filter(r=>r.compiler==='observed').length, previous=rows.filter(r=>r.legacy).length;
  el('experiment').textContent='The motion compiler produced '+observed+' programs for this draw. Earlier task-specific executions remain available on '+previous+' clips. Change the program selector on those clips to compare the two.';
  fromUrl();window.addEventListener('popstate',fromUrl);window.addEventListener('hashchange',fromUrl);requestAnimationFrame(animate);
}).catch(fail);
