'use strict';
const el=id=>document.getElementById(id);
const colors={left:'#00789a',right:'#ab572d'};
let records=[], selected=null, curves=null, request=0;
async function get(path,json=true){const r=await fetch(path);if(!r.ok)throw Error(path+' '+r.status);return json?r.json():r.text();}
function link(label,url){const a=document.createElement('a');a.href=url;a.textContent=label;return a;}
function seek(frame){el('human').pause();el('human').currentTime=(frame+.1)/selected.fps;el('scrub').value=frame;draw();}
function draw(){
  if(!curves||!selected)return;
  const c=el('curve'),ctx=c.getContext('2d'),L=60,R=799,T=18,B=280;
  const all=Object.values(curves).flat().filter(Number.isFinite);
  const max=Math.max(5,Math.ceil(Math.max(0,...all)/5)*5),last=Math.max(1,selected.source_frames-1);
  const x=i=>L+i/last*(R-L),y=v=>B-v/max*(B-T);
  ctx.clearRect(0,0,c.width,c.height);ctx.font='18px system-ui';ctx.textAlign='right';
  for(let i=0;i<=4;i++){const val=max*i/4;ctx.strokeStyle='#d7dfda';ctx.beginPath();ctx.moveTo(L,y(val));ctx.lineTo(R,y(val));ctx.stroke();ctx.fillStyle='#3c5148';ctx.fillText(val.toFixed(val%1?1:0),L-8,y(val)+5);}
  ctx.textAlign='left';ctx.fillText('cm',8,20);ctx.fillText('0',L,310);ctx.textAlign='right';ctx.fillText('frame '+last,R,310);
  for(const [side,values] of Object.entries(curves)){
    ctx.strokeStyle=colors[side];ctx.lineWidth=3;ctx.beginPath();let connected=false;
    values.forEach((v,i)=>{if(v==null){connected=false;return;}if(connected)ctx.lineTo(x(i),y(v));else ctx.moveTo(x(i),y(v));connected=true;});ctx.stroke();
  }
  for(const e of selected.episodes){for(const [key,dash] of [['close_frame',[]],['open_frame',[6,5]]]){
    if(e[key]==null)continue;ctx.setLineDash(dash);ctx.lineWidth=2;ctx.strokeStyle=key==='close_frame'?'#238457':'#8057a0';ctx.beginPath();ctx.moveTo(x(e[key]),T);ctx.lineTo(x(e[key]),B);ctx.stroke();}}
  ctx.setLineDash([]);const t=+el('scrub').value;ctx.strokeStyle='#111';ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(x(t),T);ctx.lineTo(x(t),B);ctx.stroke();
  el('frame').textContent=t+' · '+(t/selected.fps).toFixed(2)+' s';
}
async function select(id){
 const rev=++request,r=records.find(v=>v.id===id)||visibleRecords()[0],base=r.id+'/';
 if(!visibleRecords().includes(r)){el('scope').value='all';fillRecordings();}
 selected=r;curves=null;el('recording').value=r.id;history.replaceState(null,'','#'+r.id);
 el('prompt').textContent=r.caption;el('binding').textContent='Tracked object · '+r.item+' ('+r.query_source+') · '+r.pattern;
 el('human').src=base+'human.mp4';el('execution').hidden=true;el('robot').removeAttribute('src');el('robot').load();el('scrub').max=r.source_frames-1;el('scrub').value=0;el('error').textContent='';
 const list=el('events');list.replaceChildren();
 for(const e of r.episodes){
  const p=document.createElement('p');p.append(e.hand+' hand · ');
  for(const [key,name,sharp] of [['close_frame','Close','sharp_close'],['open_frame','Open','sharp_open']]){
   const f=e[key];if(f==null){
    const range=e[(key==='close_frame'?'close':'open')+'_range'];
    if(range){p.append(name+' somewhere between frames ');for(const [i,n] of range.entries()){
     if(i)p.append(' and ');const btn=document.createElement('button');btn.textContent=n;btn.onclick=()=>seek(n);p.append(btn);
    }}else p.append(name+' time unknown  ');
    continue;
   }
   const b=document.createElement('button');b.textContent=name+' at '+f+' · '+(e[sharp]?'sharp':'gradual');b.title='Jump to frame '+f;b.onclick=()=>seek(f);p.append(b);
  }
  if(e.middle){
   const m=e.middle,metrics=['Wrist displacement '+(100*Math.hypot(...m.hand_delta_m)).toFixed(1)+' cm'];
   if(m.peak_turn_deg!=null)metrics.push('peak turn '+m.peak_turn_deg.toFixed(1)+'°');
   if(m.joint_rise_m!=null)metrics.push('wrist and object rise '+(100*m.joint_rise_m).toFixed(1)+' cm');
   const detail=document.createElement('small');detail.textContent=metrics.join(' · ');p.append(detail);
  }
  list.append(p);
 }
 if(!r.episodes.length)list.textContent='No sustained near interval.';
 el('status').textContent=r.status==='compiled'?'Program for the '+r.hand+' hand · '+r.mode+' · frames '+r.close_frame+'–'+r.open_frame+'.':r.reason;
 const files=el('files');files.replaceChildren(link('Phase measurements',base+'phases.json'),link('Distance samples',base+'curves.json'),link('Wrist and object motion',base+'motion.npz'));
 const [dist,source,trace]=await Promise.all([get(base+'curves.json'),r.status==='compiled'?get(base+'policy.py',false):null,r.status==='compiled'?get(base+'execution.json'):null]);
 if(rev!==request)return;curves=dist;el('legend').textContent=Object.keys(dist).map(s=>s+' hand in '+(s==='left'?'blue':'brown')).join(' · ')+' · solid green = close candidate · dashed purple = open candidate';draw();
 if(source){el('python').textContent=source;el('execution').hidden=false;el('robot').src=base+el('camera').value+'.mp4';
 el('score').textContent=trace.trials.map((t,i)=>'Layout '+(i+1)+' '+(t.result.success?'passed':'failed')).join(' · ')+' · Disabled closure '+(trace.disabled_close.success?'passed':'failed')+'.';
 const failures=trace.trials.filter(t=>!t.result.success);
 if(failures.length){
  const t=failures[0].result,notes=[];
  if(t.policy_error)notes.push(t.policy_error);
  if(t.final_hand_contact)notes.push('the gripper still touched the object after opening');
  if(!t.support_contact)notes.push('the proxy lacked contact with its required support');
  if(t.held_pose_errors?.length)notes.push('largest held-position error '+Math.max(...t.held_pose_errors.map(e=>e.position_cm)).toFixed(1)+' cm');
  if(notes.length)el('score').textContent+=' In the first failed layout, '+notes.join(', ')+'.';
 }
 files.append(link('Executed Python',base+'policy.py'),link('API trace and outcomes',base+'execution.json'));}
}
function show(id){select(id).catch(e=>{el('error').textContent=e.message;});}
function resolved(r){return r.pattern==='one cycle'||r.pattern==='one coordinated cycle';}
function focused(r){return resolved(r)||r.pattern==='cycle compatible across a gap';}
function visibleRecords(){return el('scope').value==='all'?records:records.filter(focused);}
function fillRecordings(){
 const options=visibleRecords().map(r=>new Option(r.id+' · '+r.item,r.id));
 el('recording').replaceChildren(...options);
}
el('recording').onchange=()=>show(el('recording').value);
el('scope').onchange=()=>{
 fillRecordings();const current=visibleRecords().find(r=>r===selected)||visibleRecords()[0];show(current.id);
};
window.onhashchange=()=>{if(records.length)show(decodeURIComponent(location.hash.slice(1)));};
el('camera').onchange=()=>{if(selected?.status==='compiled')el('robot').src=selected.id+'/'+el('camera').value+'.mp4';};
el('scrub').oninput=()=>seek(+el('scrub').value);
el('human').ontimeupdate=()=>{if(!selected)return;el('scrub').value=Math.min(selected.source_frames-1,Math.floor(el('human').currentTime*selected.fps));draw();};
function coverageTable(audit){
 const keys=['both fingertips','either fingertip'];
 const table=document.createElement('table'),head=table.createTHead().insertRow();
 for(const name of ['Observed across '+audit.total+' clips','Both fingertips','Either fingertip']){
  const th=document.createElement('th');th.scope='col';th.textContent=name;head.append(th);
 }
 const body=table.createTBody();
 for(const [key,label] of [['complete interval','Both edges visible'],['near, incomplete interval','Near, incomplete interval'],['measured, no near sample','Measured, never near'],['missing distance','No usable distance']]){
  const row=body.insertRow();const th=document.createElement('th');th.scope='row';th.textContent=label;row.append(th);
  for(const k of keys)row.insertCell().textContent=audit.summary[k][key]||0;
 }
 const note=document.createElement('p');note.textContent='Allowing gaps in distance while tracking the same object shows the ordered trend in '+audit.ordered['both fingertips']+' clips using both fingertips and '+audit.ordered['either fingertip']+' using either fingertip. These counts allow more than one interval in a recording.';
 el('coverage').replaceChildren(table,note);
}
Promise.all([get('results.json'),get('coverage.json')]).then(([rows,audit])=>{
 records=rows;const runs=rows.filter(r=>r.status==='compiled');
 el('totals').textContent=rows.filter(focused).length+' of '+rows.length+' are compatible with the focused pattern. '+rows.filter(resolved).length+' have both boundaries resolved, including '+rows.filter(r=>r.pattern==='one coordinated cycle').length+' coordinated two-hand episode. '+rows.filter(r=>r.pattern==='cycle compatible across a gap').length+' have a boundary inside a tracking gap. '+runs.length+' programs ran in two layouts each. '+runs.reduce((a,r)=>a+r.passes,0)+' of '+(runs.length*2)+' physical checks passed.';
 coverageTable(audit);fillRecordings();show(decodeURIComponent(location.hash.slice(1)));
}).catch(e=>{el('error').textContent=e.message;});
