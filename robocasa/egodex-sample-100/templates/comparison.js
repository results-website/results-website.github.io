'use strict';
const el=id=>document.getElementById(id);
const mk=(tag,text='')=>{const e=document.createElement(tag);e.textContent=text;return e;};
const link=(text,url)=>{const a=mk('a',text);a.href=url;return a;};
const get=async(url,json=true)=>{const r=await fetch(url);if(!r.ok)throw Error(url+' · HTTP '+r.status);return json?r.json():r.text();};
const media=(v,url)=>{v.pause();v.src=url;v.load();};
const label=a=>a==='codex'?'Codex':'Local Qwen';
const title=s=>s.replaceAll('_',' ');
let data,current,poses,objectReport,revision=0;
function tr(body,values){const row=mk('tr');for(const v of values)row.append(mk('td',String(v)));body.append(row);}
function draw(){const c=el('pose'),ctx=c.getContext('2d');ctx.clearRect(0,0,c.width,c.height);if(poses&&el('toggle').checked)drawHandPoses(ctx,poses,Math.min(current.frames-1,Math.floor(el('human').currentTime*30)));}
function details(name,text){const d=mk('details');d.append(mk('summary',name),mk('pre',text));return d;}
function overview(){
  for(const au of ['codex','qwen']){const s=data.methods[au];tr(el('stats'),[label(au),s.correct_family+' / 100',(s.status.executed||0)+' / 100',s.scored,s.robot_cm+' cm',s.beat_hold+' / '+s.scored]);}
  const p=data.paired;el('paired').textContent='Across '+p.n+' clips scored for both libraries, Qwen had lower wrist error on '+p.qwen_lower+', Codex on '+p.codex_lower+', and '+p.ties+' tied to the reported precision.';
  const facts=[
    'Each author chose which of four support demonstrations to pool and how many phases to fit. Both saw the same anonymized hand-motion summaries. A shared compiler fits distances, wrist rotations and gripper changes, then emits CaP-X-style Python.',
    'For each new prompt, text retrieval shortlists three families. The same local Qwen model chooses a demonstrated variant and optionally binds an object name from the dataset inventory. Initial wrist poses register the robot. '+data.exact_prompt_count+' of the 100 prompts exactly repeat an instruction in the correct family’s four support clips.',
    'Wrist error is the median of clip-level position RMSEs against the held-out human wrist, after normalizing elapsed time. The comparison uses simulated end-effector positions. A missing predicted arm stays at its initial position for scoring. Only tracked, initially visible hands classified as active enter this metric.',
    'The room and household objects are absent from these simulations. Object names carry no 3D pose. Task completion, contact, force and grasp success are unmeasured. '+data.shared_sessions+' of the '+data.support_count+' support recordings share a session with a gallery recording. All support IDs and stored camera frames were checked for overlap.'
  ];el('method').replaceChildren(...facts.map(x=>mk('p',x)));
}
function renderSupport(fam){
  const area=el('support');area.replaceChildren();const list=mk('ul');
  for(const [k,s] of Object.entries(fam.examples)){const li=mk('li',k+' · '+s.id+' · '+(s.caption||'No directional caption'));li.append(mk('br'),mk('code',s.motion));list.append(li);}
  area.append(list);for(const au of ['codex','qwen'])area.append(details(label(au)+' authored template',JSON.stringify(fam.templates[au])),link(label(au)+' reusable Python','families/'+current.family+'/'+au+'.py'),mk('br'));
  area.append(details('Raw Qwen author response',fam.qwen_raw),link('Authoring input and support provenance','families/'+current.family+'/template.json'));
}
async function method(row,au,rev){
  const box=mk('article');el('methods').append(box);box.append(mk('h3',label(au)+' template'));
  const result=row.methods[au],base='runs/'+row.id+'/'+au+'/', family=result.pick?.split('/')[0];
  if(result.status==='executed'){
    const v=mk('video');v.controls=true;v.playsInline=true;v.preload='metadata';v.dataset.base=base;v.src=base+el('view').value+'.mp4';box.append(v);
  }else{const notice=mk('p',result.status+(result.reason?' · '+result.reason:''));notice.className='unavailable';box.append(notice);}
  if(result.pick)box.append(mk('p',title(result.task)+' · variant '+result.pick+' · support '+result.support+' · '+result.phases+' phases · object '+(result.object||'unbound')));
  if(result.metrics){const m=result.metrics;box.append(mk('p',(m.robot_cm===null?'No scoreable active wrist':'Wrist error '+m.robot_cm+' cm · holding still '+m.hold_cm+' cm')+' · robot '+(m.frames/30).toFixed(1)+' s · human '+(m.reference_frames/30).toFixed(1)+' s.'));}
  if(result.metrics){
    const table=mk('table'),header=mk('thead'),head=mk('tr'),body=mk('tbody'),wrap=mk('div'),drawer=mk('details');
    for(const text of ['Hand','Robot wrist error','Orientation error','Aperture agreement'])head.append(mk('th',text));
    header.append(head);table.append(header,body);wrap.className='scroll';wrap.append(table);
    for(const [side,h] of Object.entries(result.metrics.hands))tr(body,[side+(h.executed?'':' (held still)'),h.robot_cm+' cm',h.angle_deg+'°',h.aperture_agreement!=null?Math.round(h.aperture_agreement*100)+'% ('+h.aperture_frames+' frames)':'Unscored']);
    drawer.append(mk('summary','Per-hand execution measurements'),wrap);box.append(drawer);
  }
  const links=mk('p');links.className='links';links.append(link('Model decision and metrics',base+'result.json'));
  if(family)links.append(link('Selected family template','families/'+family+'/'+au+'.py'));
  if(result.status==='executed')links.append(link('Program',base+'policy.py'),link('Motion parameters',base+'program.json'),link('Executed states',base+'states.npz'));box.append(links);
  const [audit,code]=await Promise.all([get(base+'result.json'),result.status==='executed'?get(base+'policy.py',false):null]);if(revision!==rev)return;
  if(code)box.append(details('Executed CaP-X-style Python',code));
  box.append(details('Raw local model decision',audit.raw));
}
async function select(id){
  const row=data.clips.find(r=>r.id===id)||data.clips.find(r=>r.id==='part2/basic_pick_place/6896')||data.clips[0];current=row;const rev=++revision;poses=null;draw();el('error').textContent='';
  const n=data.clips.indexOf(row);el('clip').value=row.id;el('prev').disabled=!n;el('next').disabled=n===data.clips.length-1;
  if(location.hash.slice(1)!==row.id)history.replaceState(null,'','#'+row.id);
  const base='../clips/'+row.id+'/';el('original-page').href='../#'+row.id;el('selected-task').textContent=title(row.task);el('prompt').textContent=row.prompt;
  el('scene').textContent='Object inventory · '+(row.objects.join(', ')||'unavailable')+'   |   Demonstrated moving hands · '+(row.reference_active.join(' + ')||'unresolved');
  media(el('human'),base+'human.mp4');media(el('reference'),base+'observed/'+el('view').value+'.mp4');
  el('human-links').replaceChildren(link('2D hand tracks',base+'poses.json'),link('Source poses and labels',base+'original.hdf5.gz'));
  el('ref-links').replaceChildren(link('Reference code',base+'observed/policy.py'),link('Reference motion parameters',base+'observed/program.json'));
  el('methods').replaceChildren();el('support').replaceChildren();
  try{await Promise.all([showObjects(row,rev),showContact(row,rev),method(row,'codex',rev),method(row,'qwen',rev),get(base+'poses.json').then(v=>{if(rev===revision){poses=v;draw();}}),get('families/'+row.family+'/template.json').then(v=>{if(rev===revision)renderSupport(v);})]);}
  catch(e){if(rev===revision)el('error').textContent=e.message;}
}
el('view').onchange=()=>{if(!current)return;media(el('reference'),'../clips/'+current.id+'/observed/'+el('view').value+'.mp4');for(const v of document.querySelectorAll('video[data-base]'))media(v,v.dataset.base+el('view').value+'.mp4');};
el('clip').onchange=()=>{location.hash=el('clip').value;};
for(const [key,delta] of [['prev',-1],['next',1]])el(key).onclick=()=>{location.hash=data.clips[data.clips.indexOf(current)+delta].id;};
el('human').ontimeupdate=el('human').onseeked=el('toggle').onchange=draw;
window.onhashchange=()=>{if(data)select(decodeURIComponent(location.hash.slice(1)));};
(async()=>{[data,objectReport,depthComparison]=await Promise.all([get('comparison.json'),get('objects.json'),get('video-comparison.json')]);overview();objectOverview();data.clips.forEach((r,i)=>{const o=mk('option',(i+1)+' · '+title(r.task)+' · '+r.id.split('/').at(-1));o.value=r.id;el('clip').append(o);});await select(decodeURIComponent(location.hash.slice(1)));for(const p of await get('probes.json'))tr(el('probes'),[p.prompt,...['codex','qwen'].map(au=>{const m=p.methods[au];return m.error||(!m.pick?'Abstained':title(m.task)+' · '+(m.object||'unbound'));})]);})().catch(e=>el('error').textContent=e.message);
