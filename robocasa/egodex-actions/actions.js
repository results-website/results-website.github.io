'use strict';
const el = id => document.getElementById(id);
const names = {roll_ball:'Roll ball',wipe_screen:'Wipe screen',clean_surface:'Clean surface'};
const human = el('human'), robot = el('robot'), select = el('example');
let examples, ex, mode = 'python', rows = [];
const key = x => x.family + '-' + x.clip;
function showSource(which) {
  mode=which;
  el('python').setAttribute('aria-pressed',String(which==='python'));
  el('ir').setAttribute('aria-pressed',String(which==='ir'));
  const text=which==='python'?ex.source:JSON.stringify(ex.ir,null,2);
  rows=text.trimEnd().split('\n').map(line=>{const span=document.createElement('span');span.textContent=line||' ';return span;});
  el('policy').replaceChildren(...rows); updateRobot();
}
function updateHuman() {
  if(!ex)return;
  const frame=Math.floor(human.currentTime*30);
  const action=ex.ir.actions.find(a=>a.frames[0]<=frame && frame<=a.frames[1]);
  el('sourcePhase').textContent='Source frame '+frame+' · '+(action?action.op.replaceAll('_',' ')+' · evidence at '+action.frames.join('–'):'outside the inferred action intervals');
}
function updateRobot() {
  if(!ex)return;
  const t=robot.currentTime*4+.04;
  const cmd=ex.timeline.filter(row=>row[0]<=t).pop(), settling=t>=ex.result.physics_seconds-1;
  el('executing').textContent='Simulation '+t.toFixed(1)+' s · '+(settling?'final settling':cmd?cmd[2]+' · policy line '+cmd[1]:'initial settling');
  rows.forEach((r,i)=>r.classList.toggle('active',mode==='python' && !settling && !!cmd && i+1===cmd[1]));
}
function choose() {
  ex=examples.find(x=>key(x)===location.hash.slice(1))||examples[0];select.value=key(ex);
  human.pause();robot.pause();human.src=ex.dir+'playback.mp4';robot.src=ex.dir+'franka.mp4';human.load();robot.load();
  el('caption').textContent=ex.caption;el('downloadCode').href=ex.dir+'predicted.py';
  const r=ex.result;
  el('outcome').textContent=(r.success?'Passed':'Failed')+' · layout '+r.seed;
  if(ex.ir.intent==='roll'){
    const count=r.segments.filter(s=>s.passed).length;
    el('metrics').textContent=count+' / '+r.goal_operations+' inferred rolls passed the contact, travel and rotation checks. Ball on the support after settling: '+(r.settled_on_table?'yes.':'no.');
  }else{
    el('metrics').textContent=(r.surface_coverage*100).toFixed(1)+'% of the target covered. '+r.loaded_sweeps+' measured sweeps under load for '+r.requested_sweeps+' requested, '+r.measured_reversals+' direction reversals. Peak normal force '+r.peak_normal_force_N.toFixed(1)+' N.';
  }
  el('failure').textContent=r.policy_error?'Program stopped. '+r.policy_error:'Program returned normally.';
  const files=[['Execution trace','trace.json'],['Action IR','actions.json'],['Original RGB',ex.clip+'.mp4'],['Original poses',ex.clip+'.hdf5'],['Franka video','franka.mp4']];
  el('files').replaceChildren(...files.map(([name,url])=>{const a=document.createElement('a');a.href=ex.dir+url;a.textContent=name;a.download='';return a;}));
  showSource(mode);updateHuman();
}
select.onchange=()=>{location.hash=select.value;};
el('python').onclick=()=>showSource('python');el('ir').onclick=()=>showSource('ir');
for(const evt of ['timeupdate','seeked','loadedmetadata']){
  human.addEventListener(evt,updateHuman);robot.addEventListener(evt,updateRobot);
}
fetch('examples.json').then(r=>{if(!r.ok)throw Error();return r.json();}).then(data=>{
  examples=data;select.replaceChildren(...data.map(x=>new Option(names[x.family]+' · clip '+x.clip+' · '+(x.result.success?'pass':'fail'),key(x))));choose();window.addEventListener('hashchange',choose);
}).catch(()=>{el('error').textContent='Rollout data could not be loaded. Reload to retry.';el('error').hidden=false;});
