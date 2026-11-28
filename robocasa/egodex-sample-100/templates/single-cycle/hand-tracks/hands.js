'use strict';
const el=id=>document.getElementById(id);
let rows=[],revision=0,base='',selected;
async function get(path,json=true){const r=await fetch(path);if(!r.ok)throw Error(path+' '+r.status);return json?r.json():r.text();}
function row(t,values){const r=el(t).insertRow();for(const v of values)r.insertCell().textContent=v;}
function percent(h,n){return (100*h/n).toFixed(1)+'%';}
function stats(data,audit){
 const sums={};for(const key of ['baseline','frame','video']){
  let tips=0,hits=0,gaps=0,frames=0,programs=0,passes=0;
  for(const r of data){const m=r[key==='video'?'video':'frame'].metrics,p=r[key];
   tips+=m.visible_tips;hits+=key==='baseline'?m.baseline_tip_hits:m.track_tip_hits;
   frames+=m.paired_hand_frames;gaps+=key==='baseline'?m.baseline_distances:m.track_distances;
   if(p.status==='compiled'){programs++;passes+=p.passes;}
  }
  sums[key]=[percent(hits,tips),gaps+' / '+frames,programs+' / '+data.length,passes+' / '+(2*programs)];
 }
 ['Projected fingertips inside mask','Hand–frames with a distance','Programs produced','Fixture trials passed'].forEach((s,i)=>row('metrics',[s,...['baseline','frame','video'].map(k=>sums[k][i])]));
 for(const [reason,example] of [['No object query','Two surface-wiping instructions'],['No saved SAM candidate','Wooden bolt or lightning connector'],['Candidates failed filters','Furniture leg or bread'],['Competing object instances','Two “food item” clips']])row('audit',[reason,audit.counts[reason],example]);
 const f=audit.frames;el('frameAudit').textContent='Across '+f.sampled.toLocaleString()+' sampled frames, '+f.object_mask_frames.toLocaleString()+' had an accepted object mask. Of those, '+f.distance_frames.toLocaleString()+' yielded at least one hand distance ('+percent(f.distance_frames,f.object_mask_frames)+'). The six recordings without a query were skipped before frame sampling.';
}
function showError(e){el('error').textContent=e.message;}
async function show(){
 const rev=++revision, key=el('method').value,id=el('recording').value,r=rows.find(v=>v.id===id);
 if(!r)return;selected=r[key];base=key+'/'+id+'/';const folder=base;
 const url=new URL(location.href);url.searchParams.set('clip',id);url.searchParams.set('method',key);history.replaceState(null,'',url);
 el('methodLabel').textContent=el('method').selectedOptions[0].text;el('caption').textContent=r.caption;
 el('overlay').src=folder+'comparison.mp4';el('original').href='../'+id+'/human.mp4';el('old').href='../#'+id;el('curves').href=folder+'curves.json';el('phases').href=folder+'phases.json';
 el('phase').textContent='Previous · '+r.baseline.pattern+'. Track-prompted · '+selected.pattern+'. '+(selected.reason||'');
 el('codeBox').hidden=true;el('robot').removeAttribute('src');el('robot').load();el('events').replaceChildren();el('error').textContent='';
 const i=await get(folder+'phases.json');if(rev!==revision)return;
 for(const e of i.episodes){const line=document.createElement('p');line.append(e.hand+' · ');for(const [k,name] of [['close','Close'],['open','Open']]){
  const range=e[k+'_range'];const values=e[k+'_frame']!=null?[e[k+'_frame']]:range||[];if(!values.length){line.append(name+' unknown  ');continue;}
  line.append(name+' ');for(const f of values){const b=document.createElement('button');b.textContent=f;b.onclick=()=>{el('overlay').pause();el('overlay').currentTime=(f+.1)/i.fps;};line.append(b);}
 }el('events').append(line);}
 if(selected.status==='compiled'){const src=await get(folder+'policy.py',false);if(rev!==revision)return;
  el('code').textContent=src;el('codeBox').hidden=false;el('robot').src=folder+el('camera').value+'.mp4';
  el('score').textContent=selected.passes+' of 2 simulated layouts passed. Disabled-gripper control '+(selected.disabled_close_passed?'passed.':'failed.');
 }
}
el('recording').onchange=el('method').onchange=()=>show().catch(showError);
el('camera').onchange=()=>{if(selected?.status==='compiled')el('robot').src=base+el('camera').value+'.mp4';};
Promise.all([get('comparison.json'),get('uniform-audit.json')]).then(([data,audit])=>{
 rows=data;stats(rows,audit);for(const r of rows)el('recording').add(new Option(r.id+' · '+r.item,r.id));
 const q=new URLSearchParams(location.search);if(rows.some(r=>r.id===q.get('clip')))el('recording').value=q.get('clip');
 if(q.get('method')==='frame')el('method').value='frame';
 return show();
}).catch(showError);
let nearData=null,sheet=null,nearRev=0;
function drawNearest(){
 if(!nearData||!sheet)return;
 const i=+el('nearFrame').value,r=nearData.frames[i],c=el('nearImage'),ctx=c.getContext('2d'),[w,h,cols]=nearData.tiles;
 ctx.drawImage(sheet,(i%cols)*w,Math.floor(i/cols)*h,w,h,0,0,c.width,c.height);
 const sx=c.width/nearData.size[0],sy=c.height/nearData.size[1];
 const paths=r.candidates.map((p,j)=>[p,j]);paths.sort((a,b)=>(a[1]===r.selected)-(b[1]===r.selected));
 for(const [poly,j] of paths){ctx.beginPath();for(const [n,[x,y]] of poly.entries()){
  if(n)ctx.lineTo(x*sx,y*sy);else ctx.moveTo(x*sx,y*sy);}ctx.closePath();ctx.strokeStyle=j===r.selected?'#2dff6c':'#fff';ctx.lineWidth=j===r.selected?3:1;ctx.stroke();}
 for(const [s,a] of Object.entries(r.hands)){ctx.fillStyle=s==='left'?'#32daf6':'#ff9646';for(const [x,y] of a.tips||[]){ctx.beginPath();ctx.arc(x*sx,y*sy,4,0,2*Math.PI);ctx.fill();}}
 const d=Object.entries(r.hands).filter(([s,g])=>g.distances_cm).map(([s,g])=>s+' '+((g.distances_cm[0]+g.distances_cm[1])/2).toFixed(1)+' cm');
 el('nearReadout').textContent='Frame '+r.frame+' · '+(r.selected==null?'instance unresolved':d.join(' · ')||'missing hand distance');
}
async function selectNearest(){
 const rev=++nearRev,id=el('ambiguous').value;const address=new URL(location.href);address.searchParams.set('object',id);history.replaceState(null,'',address);const p='nearest/'+id+'/nearest.json';
 const [d,img]=await Promise.all([get(p),new Promise((res,rej)=>{const im=new Image();im.onload=()=>res(im);im.onerror=()=>rej(Error('Could not load RGB frames'));im.src='../../contact/'+id+'/frames.webp';})]);
 if(rev!==nearRev)return;nearData=d;sheet=img;el('nearData').href=p;
 const n=d.frames.filter(f=>f.selected!=null).length;
 el('nearSummary').textContent=d.anchor?'Query “'+d.query+'” · '+d.anchor.hand+' hand · frames '+d.anchor.frames.join('–')+'. Closest sustained approach '+d.anchor.worst_gap_cm.toFixed(1)+' cm. The runner-up was at least '+d.anchor.minimum_lead_cm.toFixed(1)+' cm farther at those two frames. The instance was tracked on '+n+' of '+d.frames.length+' samples.':'No unique nearest instance could be associated across two adjacent samples.';
 el('nearFrame').max=d.frames.length-1;el('nearFrame').value=d.anchor?.index||0;drawNearest();
}
el('ambiguous').onchange=()=>selectNearest().catch(showError);el('nearFrame').oninput=drawNearest;
Promise.all([get('nearest-index.json'),get('nearest-coverage.json')]).then(([rows,coverage])=>{el('recovered').textContent='Distance availability rose from 74 to '+(coverage.total-coverage.summary['either fingertip']['missing distance'])+' of '+coverage.total+' clips. The five cases added '+rows.reduce((a,r)=>a+r.measured,0)+' sampled frames with a distance.';for(const r of rows)el('ambiguous').add(new Option(r.id+' · '+r.query,r.id));const desired=new URLSearchParams(location.search).get('object');el('ambiguous').value=rows.some(r=>r.id===desired)?desired:'part4/pick_place_food/1265';return selectNearest();}).catch(showError);
