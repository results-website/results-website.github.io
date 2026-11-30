'use strict';
const el=id=>document.getElementById(id),rat={usable:'Usable goal program',partial:'Partial goal program',wrong:'Incorrect goal or logic',abstain:'Unresolved'};
const picks=[['Turning a bottle cap','part4/screw_unscrew_bottle_cap/1577'],['Plate layout','part5/stack_unstack_plates/4785'],['Phone wiping','part5/wipe_screen/668'],['Table wiping','part1/clean_surface/4282'],['Pouring','part4/pour/1664'],['Rigid transfer','part2/basic_pick_place/3078']];
let rows=[],current,programs,stamp=0,timer=null;
const q=new URLSearchParams(location.search);let reading=q.get('reading')==='1',revealed=false;
function link(id,mode){let p=new URLSearchParams({clip:id,pass:mode});return '?'+p;}
function option(s,v,t){s.add(new Option(t,v));}
function stop(){clearInterval(timer);timer=null;el('play').textContent='Play';}
function render(){if(!programs)return;const r=programs[el('mode').value],view=r.replays?.[+el('layout').value];if(!view)return;let i=+el('step').value;drawScene(view,i,el('projection').value==='side');let f=view.frames[i];el('event').textContent=(i+1)+' / '+view.frames.length+' · '+[f.side,f.op].filter(Boolean).join(' ');}
function layout(){stop();if(!programs)return;const r=programs[el('mode').value];if(!r.replays)return;const n=r.replays[+el('layout').value].frames.length;el('step').max=n-1;el('step').value=0;render();}
function camera(){if(!programs)return;const r=programs[el('mode').value],v=el('robot');v.pause();v.hidden=!r.cameraPrefix;el('camlabel').hidden=!r.cameraPrefix;if(r.cameraPrefix)v.src='clips/'+current.id+'/'+r.cameraPrefix+'-'+el('camera').value+'.mp4';else{v.removeAttribute('src');v.load();}}
function showCycle(record,mode){
 const audit=record.result.cycle;
 el('cyclePanel').hidden=mode!=='cycle';
 el('detailedCaption').textContent=programs.cycle.result.cycle.caption;
 const panel=el('cycleDetails');panel.open=false;
 if(mode!=='cycle')return;
 const labels={'revised':'Revised to match the caption.','no baseline':'Caption available. No baseline Python to edit.','keep':'Editor retained the original program.','invalid edit':'Original retained. The proposed edit did not compile.','unsupported':'Original retained. The requested action was unsupported.','failed replay':'Original retained. The candidate failed a layout check.','kept after comparison':'Original retained after comparing the two programs.','unchanged':'The editor produced the same executable program.'};
 el('cycleDecision').textContent=labels[audit.disposition];
 el('cycleReason').textContent=audit.reason;
 const edits=el('cycleEdits');edits.replaceChildren();
 if(audit.disposition==='revised'){
  const old=programs.changes.result.events, next=record.result.events;
  for(let i=0;i<Math.max(old.length,next.length);i++){
   const a=old[i]||{},b=next[i]||{};
   const fields=['hand','part','op','feature','brace','relation','dest','starts','orientation','degrees','restore','brace_lift_cm'];
   const changes=fields.filter(k=>a[k]!==b[k]).map(k=>k+' '+(a[k]??'none')+' → '+(b[k]??'none'));
   if(changes.length){const li=document.createElement('li');li.textContent='Step '+(i+1)+' · '+changes.join(', ');edits.append(li);}
  }
 }
 if(audit.match&&audit.disposition==='revised')el('cycleDecision').textContent+=' The separate video check '+({edit:'preferred the edit.',baseline:'preferred the original.',tie:'was tied.'}[audit.match.video_preference]);
 el('baselineLink').href=link(current.id,'changes');
 const votes=el('cycleVotes');votes.replaceChildren();
 const candidate=record.proposed;el('attemptPanel').hidden=!candidate;el('attemptPanel').open=false;setPanelCode(el('attemptSource'),candidate?.source);
 if(audit.match){
  for(const [i,v] of [...audit.match.caption_votes,audit.match.video_vote].entries()){
   const p=document.createElement('p');
   const winner={A:v.order[0],B:v.order[1],TIE:'tie'}[v.choice];
   p.textContent=(i===2?'Video check':'Caption check '+(i+1))+' · '+winner+' · A = '+v.order[0]+', B = '+v.order[1]+'. '+v.raw;
   votes.append(p);
  }
 }
}
function update(){
 stop();const m=el('mode').value,r=programs[m],s=r.result,dir='clips/'+current.id+'/';history.replaceState({},'',reading?'?reading=1&n='+rows.indexOf(current):link(current.id,m));
 showCycle(r,m);
 el('review').textContent=r.source?'CaP-X · '+(s.api_profile==='two_arm'?'two arms with sampled grasps':'single Franka arm'):'Unresolved';
 el('note').textContent=s.events.some(a=>a.twist)?'The program replays a measured wrist turn. A completed thread release requires a separate check.':'';
 el('why').textContent=s.error||((s.status==='prefix')?'The compiler recovered only the initial part of the action.':'');
 el('modelPanel').hidden=!r.reading;el('modelPanel').open=false;el('modelRead').textContent=r.reading||'';
 el('grips').textContent=r.replays?'Gripper calls · '+(s.layouts[0].grippers.map(([op,side,part])=>side+' '+op+' ('+part+')').join(' → ')||'none'):'';
 setPanelCode(el('source'),r.source,'No program emitted.');el('download').hidden=!r.source;el('download').href=dir+m+'.py';el('sim').hidden=!r.replays;
 el('checks').textContent=r.replays?s.layouts.map((x,i)=>'Layout '+('AB'[i])+' · '+(x.ok?'passed':x.error||x.checks.filter(y=>!y[1]).map(y=>y[0]).join(', ')+' failed')).join('   /   '):'No program to execute.';
 el('physical').hidden=!r.physics;if(r.physics)el('trials').textContent=r.physics.map(t=>(t.disable_close?'Closing disabled':'Layout '+(t.seed===11?'A':'B'))+' · '+(t.success?'object lifted and placed':t.error||'object did not reach its goal')).join(' / ');camera();
 const e=Object.values(s.evidence||{}).map(v=>typeof v==='string'?v:'Color components, fingertip proximity and final positions establish the stack order and destinations.');
 for(const a of s.events){if(a.twist)e.push(a.twist.method+' Frames '+a.twist.frames.join('–')+', '+a.twist.degrees+'°.');if(a.stroke)e.push((a.stroke.method||(a.stroke.units==='cm'?'Turning points measured in the hand track give a distance and a named direction for each pass.':'Hand-track turning points projected into the estimated work surface give relative positions.'))+' '+(a.stroke.points.length-1)+' passes.'+(a.stroke.contact_coverage?' Valid contact projections cover '+Math.round(a.stroke.contact_coverage*100)+'% of the estimated interval.':''));if(a.degrees)e.push('Tracked wrist rotation supplies an approximate '+a.degrees+'° tilt.');}
 el('measure').textContent=e.join(' ')||'The observations file contains the visual readings and the proposed bindings.';el('record').href=dir+'programs.json';layout();
}
async function load(){stop();programs=null;el('cyclePanel').hidden=true;el('captionPanel').open=false;el('detailedCaption').textContent='';setPanelCode(el('source'),null,'Loading program…');el('download').hidden=true;el('sim').hidden=true;el('physical').hidden=true;el('modelPanel').hidden=true;el('note').textContent='';el('review').textContent='';el('why').textContent='';const token=++stamp;current=rows.find(x=>x.id===el('clip').value);const {id,caption,external,review}=current,dir='clips/'+id+'/';el('id').textContent=id+' · '+current.duration.toFixed(2)+' s · '+current.split;el('caption').textContent=caption;el('title').textContent=id.split('/')[1].replaceAll('_',' ');el('reference').textContent=review.goal;
 el('human').src=(external?'../../':'')+dir+'human.mp4';el('sheet').src=dir+'tracks.webp';el('observations').href=dir+'observations.json';el('prior').hidden=!external;el('prior').href='../../?clip='+encodeURIComponent(id);el('measurePanel').open=false;
 const res=await fetch(dir+'programs.json');if(!res.ok)throw Error('Program records did not load.');const data=await res.json();if(token!==stamp)return;programs=data;update();}
function filtered(id){const v=el('split').value;el('clip').replaceChildren();for(const r of rows.filter(r=>!v||r.split===v))option(el('clip'),r.id,r.id);if([...el('clip').options].some(o=>o.value===id))el('clip').value=id;load().catch(error);}
function error(e){el('error').textContent=e.message;}
fetch('index.json').then(r=>r.json()).then(data=>{rows=data.clips;let id=q.get('clip')||rows.find(r=>r.cycleDisposition==='revised')?.id||picks[0][1];if(q.has('clip')&&!rows.some(r=>r.id===id)){id=picks[0][1];el('error').textContent='The requested recording is outside this sample. Showing the plate example.';}const splits=[...new Set(rows.map(r=>r.split))];
 for(const s of splits)option(el('split'),s,s);for(const [title,id] of picks){const a=document.createElement('a');a.textContent=title;a.href=link(id,'cycle');a.onclick=e=>{if(e.ctrlKey||e.metaKey)return;e.preventDefault();el('mode').value='cycle';el('split').value='';filtered(id);};el('examples').append(a);}
 const edited=rows.filter(r=>r.cycleDisposition==='revised');const total=k=>rows.filter(r=>r[k]).length;
 el('cycleSummary').textContent=rows.length+' clips captioned · '+total('hasCode')+' original programs · '+edited.length+' edits preferred against the caption in both orders · '+edited.filter(r=>r.cycleVideoPreference==='edit').length+' of those also preferred in the separate video check. Two-layout geometric passes: '+total('layoutsPass')+' original, '+total('cycleLayoutsPass')+' after editing. Independent Franka transfers passing both layouts: '+total('physicalPass')+'/'+total('hasPhysics')+' original, '+total('cyclePhysicalPass')+'/'+total('cycleHasPhysics')+' after editing.';
 for(const row of edited){const a=document.createElement('a');a.href=link(row.id,'cycle');a.textContent=row.id.split('/').slice(-2).join(' / ').replaceAll('_',' ')+(row.hasPhysics&&row.cycleHasPhysics?' · Franka '+(row.physicalPass?'pass':'fail')+' → '+(row.cyclePhysicalPass?'pass':'fail'):'');el('editedExamples').append(a);}
 for(const split of [...splits,'All clips']){let sub=rows.filter(r=>split==='All clips'||r.split===split),row=el('scores').tBodies[0].insertRow();const h=document.createElement('th');h.scope='row';h.textContent=split;row.append(h);for(const n of [sub.length,...['hasCode','layoutsPass','hasPhysics','physicalPass'].map(k=>sub.filter(r=>r[k]).length)])row.insertCell().textContent=n;}
 if(data.modes.includes(q.get('pass')))el('mode').value=q.get('pass');if(reading){id=rows[Number(q.get('n'))]?.hasCode?rows[Number(q.get('n'))].id:picks[0][1];el('mode').value='changes';}filtered(id);readerUI();
}).catch(error);
el('split').onchange=()=>filtered();el('clip').onchange=()=>load().catch(error);el('mode').onchange=()=>programs&&update();el('camera').onchange=camera;el('layout').onchange=layout;el('projection').onchange=render;el('step').oninput=()=>{stop();render();};el('play').onclick=()=>{if(timer){stop();return;}const s=el('step');if(+s.value===+s.max)s.value=0;el('play').textContent='Pause';timer=setInterval(()=>{if(+s.value>=+s.max){stop();return;}s.value=+s.value+1;render();},240);};

function readerUI(){document.body.classList.toggle('reading',reading);document.body.classList.toggle('concealed',reading&&!revealed);el('reading').hidden=!reading;el('reader').textContent=reading?'Leave reading test':'Try the code-only reading test';el('reveal').disabled=revealed;}
function nextReader(){const pool=rows.filter(r=>r.hasCode&&r.id!==current?.id);if(!pool.length)return;revealed=false;el('mode').value='changes';el('split').value='';const row=pool[Math.floor(Math.random()*pool.length)];el('answer').value='';filtered(row.id);readerUI();}
el('reader').onclick=()=>{if(!rows.length)return;reading=!reading;revealed=false;if(reading)nextReader();else{readerUI();update();}};
el('another').onclick=nextReader;el('reveal').onclick=()=>{revealed=true;readerUI();};
