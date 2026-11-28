'use strict';
let paths={},program=null, displayedHand=null, handVersion=0, robotDirectory='';
function resetPolicy(){
  ++handVersion;paths={};program=null;displayedHand=null;robotDirectory='';
  el('phase').textContent='Loading the inferred interaction…';el('events').replaceChildren();
  el('program-panel').hidden=true;el('hand-controls').hidden=true;el('side').replaceChildren();el('error').textContent='';
  for(const name of ['robot','human']){el(name).pause();el(name).removeAttribute('src');el(name).load();}
}
function phaseAt(frame){
  const h=displayedHand;if(!h?.family)return '';
  if(h.close_range && frame>=h.close_range[0] && frame<=h.start)return 'estimated grasp window';
  if(h.open_range && frame>=h.end && frame<=h.open_range[1])return 'estimated release window';
  if(frame>=h.start && frame<=h.end)return 'inferred hold';
  return 'outside selected interval';
}
function drawGap(){
  if(!data)return;
  const c=el('gap'),ctx=c.getContext('2d'),rows=data.frames;
  const gaps=rows.flatMap(r=>Object.values(r.hands).map(h=>h.distance_cm)).filter(Number.isFinite);
  const top=Math.max(10,Math.ceil(Math.max(0,...gaps)/5)*5), first=rows[0].frame,last=rows.at(-1).frame;
  const x=f=>52+733*(f-first)/Math.max(1,last-first),y=d=>124-110*d/top;
  ctx.clearRect(0,0,c.width,c.height);ctx.font='13px system-ui';
  if(displayedHand){
    ctx.fillStyle='#dceadc';ctx.fillRect(x(displayedHand.start),10,Math.max(2,x(displayedHand.end)-x(displayedHand.start)),114);
  }
  for(const level of new Set([0,3,5,top])){
    ctx.strokeStyle=level===3||level===5?'#a1ada6':'#cdd8d1';ctx.beginPath();ctx.moveTo(51,y(level));ctx.lineTo(786,y(level));ctx.stroke();
  }
  ctx.fillStyle='#385146';ctx.fillText(top+' cm',2,17);ctx.fillText('0 cm',7,126);ctx.fillText('Frame '+first,52,145);
  ctx.textAlign='right';ctx.fillText(String(last),785,145);ctx.textAlign='left';
  for(const [side,color] of [['left','#00788c'],['right','#ad4c07']]){
    ctx.strokeStyle=color;ctx.fillStyle=color;ctx.lineWidth=2;ctx.beginPath();let connected=false;
    for(const r of rows){const d=r.hands[side].distance_cm;if(d==null){connected=false;continue;}
      if(connected)ctx.lineTo(x(r.frame),y(d));else ctx.moveTo(x(r.frame),y(d));connected=true;
    }ctx.stroke();
    for(const r of rows){const d=r.hands[side].distance_cm;if(d!=null)ctx.fillRect(x(r.frame)-1,y(d)-1,2,2);}
  }
  const xx=x(rows[+el('sample').value].frame);ctx.strokeStyle='#25362e';ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(xx,8);ctx.lineTo(xx,126);ctx.stroke();
}
function frameButton(label,frame){
  const button=document.createElement('button');button.textContent=label+' · '+frame;button.onclick=()=>{
    let best=0;data.frames.forEach((r,i)=>{if(Math.abs(r.frame-frame)<Math.abs(data.frames[best].frame-frame))best=i;});
    el('sample').value=best;draw();const movie=el('human');
    if(movie.readyState>=1 && Number.isFinite(movie.duration))movie.currentTime=Math.min(movie.duration,frame/30);
  };el('events').append(button);
}
const movementNames={stroke_start:'move to the start of the stroke',finish_stroke:'finish the stroke',return_wrist:'turn the wrist back',lift:'lift',lower:'lower',carry:'carry',shift:'translate',steady:'steady the object',tilt:'tilt',turn:'turn'};
function describe(h){
  const actions=h.close_range?['sample grasp','approach','close']:['enter holding the object'];
  if(h.target)actions.push('lift','move above '+h.target.name,'lower '+h.target.relation+' '+h.target.name);
  else for(const s of h.steps){
    if(s.kind==='strokes')actions.push(s.pairs+' back-and-forth cycle'+(s.pairs===1?'':'s')+(s.extra?' and one outward stroke':''));
    else actions.push(movementNames[s.label]);
  }
  if(h.open_range){actions.push('open');if(h.withdraw_m||h.target)actions.push('withdraw');}
  return actions.join(' → ');
}
function drawHeldPath(h){
  const pts=paths[h.hand];if(!pts)return;
  const ctx=el('held-path').getContext('2d');ctx.clearRect(0,0,820,208);
  const retained=h.steps.flatMap(s=>s.kind==='strokes'?s.references:[s]).map(ref=>ref.frame-h.start);
  const valid=pts.filter(Boolean);
  for(const [i,vertical] of [1,2].entries()){
    const left=i*410+7,w=391,top=28,height=154;
    const xs=valid.map(p=>p[0]),ys=valid.map(p=>p[vertical]);
    const xmin=Math.min(...xs),xmax=Math.max(...xs),ymin=Math.min(...ys),ymax=Math.max(...ys);
    const scale=Math.min((w-38)/Math.max(1,xmax-xmin),(height-28)/Math.max(1,ymax-ymin));
    const tx=p=>left+w/2+(p[0]-(xmax+xmin)/2)*scale,ty=p=>top+height/2-(p[vertical]-(ymax+ymin)/2)*scale;
    ctx.font='14px system-ui';ctx.fillStyle='#1a3c30';ctx.fillText(i===0?'Top view · X / Y':'Side view · X / Z',left,19);
    ctx.fillStyle='#f1f5f1';ctx.fillRect(left,top,w,height);ctx.strokeStyle='#527564';ctx.lineWidth=1.7;ctx.beginPath();
    let connected=false;for(const p of pts){if(!p){connected=false;continue;}if(connected)ctx.lineTo(tx(p),ty(p));else ctx.moveTo(tx(p),ty(p));connected=true;}ctx.stroke();
    for(const [indices,color,radius] of [[retained,'#27382e',2],[[0],'#197549',4],[[pts.length-1],'#cf5e1d',4]]){
      ctx.fillStyle=color;for(const j of indices){const p=pts[j];if(!p)continue;ctx.beginPath();ctx.arc(tx(p),ty(p),radius,0,Math.PI*2);ctx.fill();}
    }
    ctx.fillStyle='#345043';ctx.fillText('X span '+(xmax-xmin).toFixed(1)+' cm · '+(i===0?'Y':'Z')+' span '+(ymax-ymin).toFixed(1)+' cm',left,201);
  }
}
function selectCamera(){if(robotDirectory)el('robot').src=robotDirectory+'/'+el('camera').value+'.mp4';}
async function showHand(){
  const version=++handVersion,side=el('side').value;
  const h=program?.hands?.[side],dir='programs/'+data.id+'/'+side;
  displayedHand=h?.start!=null?h:null;el('events').replaceChildren();el('program-panel').hidden=true;draw();
  if(!h?.family){el('phase').textContent=h?.reason||program.reason||'No interaction inferred for this hand.';return;}
  el('phase').textContent=side[0].toUpperCase()+side.slice(1)+' hand · '+h.family+' · source frames '+h.start+'–'+h.end+
    (Object.keys(program.hands).length>1?' · Both hands have overlapping proximity. Each hand is evaluated separately.':'');
  if(h.close_range)frameButton('Estimated grasp, bracket '+h.close_range.join('–'),h.start);
  else frameButton('Enter already holding',h.start);
  if(h.open_range)frameButton('Estimated release, bracket '+h.open_range.join('–'),h.end);
  else frameButton('End during hold',h.end);
  el('actions').textContent=describe(h);drawHeldPath(h);
  const [source,execution]=await Promise.all([request(dir+'/policy.py','text'),request(dir+'/execution.json')]);
  if(version!==handVersion)return;
  el('policy').textContent=source;el('python-link').href=dir+'/policy.py';el('trace').href=dir+'/execution.json';
  robotDirectory=dir;selectCamera();el('setup').textContent=h.close_range?
    'The video starts at policy entry, before the predicted approach.':
    'The fixture grasps the object before policy entry. The video starts with that initialization complete.';
  el('metrics').replaceChildren();
  for(const trial of execution.trials){
    const li=document.createElement('li');li.textContent='Layout '+trial.seed+' · '+(trial.success?'Passed':trial.issues.join('. '));el('metrics').append(li);
  }
  const li=document.createElement('li');li.textContent='Grasp disabled · '+(execution.disabled_close.success?'passed':'failed');el('metrics').append(li);
  el('program-panel').hidden=false;
}
async function request(path,type='json'){const r=await fetch(path);if(!r.ok)throw Error('Could not load '+path+' ('+r.status+')');return r[type]();}
async function loadProgram(id,rev){
  const dir='programs/'+id;el('ir').href=dir+'/program.json';el('inputs-link').href=dir+'/inputs.json';el('motion-link').href=dir+'/motion.npz';
  const r=await fetch(dir+'/program.json');if(rev!==revision)return;
  if(r.status===404){el('phase').textContent='This selection has no published compiler run.';return;}
  if(!r.ok)throw Error('Could not load this program ('+r.status+')');
  const [current,handPaths]=await Promise.all([r.json(),request(dir+'/hand-path.json')]);if(rev!==revision)return;program=current;paths=handPaths;
  const sides=[program.primary,...Object.keys(program.hands).filter(s=>s!==program.primary)];
  for(const s of sides)el('side').add(new Option(s+(s===program.primary?' · selected hand':' · overlapping hand'),s));
  el('hand-controls').hidden=sides.length<2;
  const fromURL=new URL(location.href).searchParams.get('hand');el('side').value=sides.includes(fromURL)?fromURL:program.primary;
  await showHand();
}
el('side').onchange=()=>{const url=new URL(location.href);url.searchParams.set('hand',el('side').value);history.replaceState(null,'',url);showHand().catch(e=>el('error').textContent=e.message);};
el('camera').onchange=selectCamera;
request('programs/index.json').then(s=>{el('summary').textContent=s.primary_programs+' of '+s.clips+' recordings yielded a primary-hand program. '+s.both_edges+' have an estimated grasp followed by a later release. '+s.programs+' hand programs were executed.';}).catch(()=>{});
