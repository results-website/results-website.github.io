'use strict';
let contactData,contactSheet;
function objectOverview(){
  const c=objectReport.counts,vis=objectReport.contact;
  el('visual-counts').textContent='Across 100 human recordings, SAM 3 had a named query for '+vis.queried+' and a retained mask in '+vis.visible+'. The contact detector proposed '+(vis.events['likely grasp']||0)+' grasp intervals and '+(vis.events['likely release']||0)+' release intervals. These are candidate events.';
  el('object-counts').textContent=objectReport.covered+' of the 100 recordings have an executable object-relative program in at least one library. Codex variants passed both fixture layouts on '+c.codex.both+' of '+c.codex.executed+' executable clips. Qwen variants passed both on '+c.qwen.both+' of '+c.qwen.executed+'.';
}
async function showObjects(row,rev){
  const area=el('object-methods');area.replaceChildren();
  await Promise.all(['codex','qwen'].map(async au=>{
    const box=mk('article'),r=objectReport.clips[row.id][au],base='actions/'+row.id+'/'+au+'/';
    box.append(mk('h3',label(au)+' support template'));area.append(box);
    if(r.status!=='executed'){box.append(mk('p','Unresolved · '+r.reason));return;}
    const v=mk('video');v.controls=true;v.playsInline=true;v.preload='metadata';v.dataset.base=base;v.src=base+el('view').value+'.mp4';box.append(v);
    const [source,trace]=await Promise.all([get(base+'policy.py',false),get(base+'trace.json')]);if(rev!==revision)return;
    const labelOp={place_in:'Place inside',place_on:'Place on',wipe:'Wipe',insert:'Insert',extract:'Extract',turn:'Turn',tilt_pour:'Pour'};
    box.append(mk('p',labelOp[r.op]+' · '+(r.item||'fixture wiping cloth')+' → '+r.target));
    box.append(mk('p','Fixture outcome · '+r.passed.filter(Boolean).length+' / 2 layouts passed. Movie shows layout 1 ('+(r.passed[0]?'passed':'failed')+').'));
    const pre=mk('pre',source.split('\n\n\n')[1]);pre.className='policy-main';box.append(pre);
    const params=mk('p');params.className='small';params.textContent='Support recordings · '+r.support.join(', ');box.append(params);
    const raw=details('Measured object outcomes',JSON.stringify(trace.map(x=>({seed:x.seed,...x.result})),null,2));box.append(raw);
    const links=mk('p');links.className='links';links.append(link('Full executed Python',base+'policy.py'),link('Action parameters and evidence',base+'action.json'),link('Executed API calls',base+'trace.json'),link('Robot and object states',base+'states.npz'));box.append(links);
  }));
}
function showEvidenceFrame(){
  if(!contactSheet||!contactData?.frames.length)return;
  const index=Number(el('contact-frame').value),row=contactData.frames[index];
  const [tw,th,cols]=contactData.tiles,c=el('contact-image'),ctx=c.getContext('2d');
  ctx.drawImage(contactSheet,(index%cols)*tw,Math.floor(index/cols)*th,tw,th,0,0,c.width,c.height);
  const sx=c.width/contactData.size[0],sy=c.height/contactData.size[1];ctx.save();ctx.scale(sx,sy);
  if(row.mask){const pts=row.mask.poly;ctx.beginPath();pts.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));ctx.closePath();ctx.fillStyle='rgba(112,242,150,.3)';ctx.fill();ctx.strokeStyle='#8aff96';ctx.lineWidth=2;ctx.stroke();}
  for(const [s,h] of Object.entries(row.hands)){if(!h.tips)continue;ctx.fillStyle=s==='left'?'#70edff':'#ffc04d';for(const [x,y] of h.tips){ctx.beginPath();ctx.arc(x,y,4,0,2*Math.PI);ctx.fill();ctx.strokeStyle='#151a18';ctx.lineWidth=1;ctx.stroke();}}
  ctx.restore();
  el('contact-readout').textContent='Frame '+row.frame+' · '+(row.frame/30).toFixed(2)+' s · '+(row.mask?'mask score '+row.mask.score.toFixed(2):'object unresolved');
  el('contact-hands').textContent=['left','right'].map(s=>s+' · '+row.hands[s].state+(row.hands[s].aperture_cm==null?'':' · opening '+row.hands[s].aperture_cm+' cm')).join('   |   ');
}
async function showContact(row,rev){
  contactSheet=null;contactData=null;
  const v=el('contact-view'),ev=el('contact-events'),links=el('contact-links'),slider=el('contact-frame'),base='contact/'+row.id+'/';
  v.hidden=true;ev.replaceChildren();links.replaceChildren();el('contact-empty').textContent='Loading mask evidence…';el('contact-description').textContent='';
  const d=await get(base+'evidence.json');if(rev!==revision)return;
  links.append(link('Mask, fingertip and motion evidence',base+'evidence.json'));
  if(!d.query){el('contact-empty').textContent='A distinct object to track could not be identified from the instruction.';return;}
  el('contact-empty').textContent='SAM 3 query · '+d.query+' · visible in '+d.visible+' of '+d.sampled+' sampled frames.';
  el('contact-description').textContent='Green outlines the selected object. Cyan and orange mark the left and right thumb and index fingertips. Event ranges are zero-based source frames at 30 Hz.';
  const sheet=new Image();sheet.src=base+'frames.webp';await sheet.decode();if(rev!==revision)return;
  contactSheet=sheet;contactData=d;slider.max=d.frames.length-1;slider.value=0;v.hidden=false;
  const jump=f=>{slider.value=d.frames.findIndex(x=>x.frame===f);showEvidenceFrame();};
  for(const event of d.events){
    const line=mk('p'),name=mk('strong',event.hand+' · '+event.kind+' ');line.append(name);
    const anchors=event.kind==='likely grasp'?[['Last separate',event.lo],['First near',event.first_near],['Moving together',event.confirmed]]:event.kind==='likely release'?[['Last near',event.lo],['Separate, object at rest',event.hi]]:[['Moving together',event.confirmed]];
    for(const [name,f] of anchors){const b=mk('button',name+' · '+f);b.onclick=()=>jump(f);line.append(b);}
ev.append(line);
  }
  if(!d.events.length)ev.append(mk('p','No grasp or release transition met the evidence threshold.'));
  const useful=d.events.find(e=>e.kind==='likely grasp')||d.events[0];
  if(useful)jump(useful.confirmed);else showEvidenceFrame();
}
document.addEventListener('DOMContentLoaded',()=>{
  el('contact-frame').oninput=showEvidenceFrame;
  el('contact-seek').onclick=()=>{if(!contactData)return;const t=contactData.frames[Number(el('contact-frame').value)].frame;el('human').pause();el('human').currentTime=(t+.2)/30;};
});
