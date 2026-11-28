'use strict';
let contactData, contactSheet, distances, depthSheets, depthComparison;
function objectOverview(){
  const c=objectReport.counts,vis=objectReport.contact;
  const omega=vis.depth.omega, single=vis.depth['depth-pro'];
  const primary=omega||single, model=omega?'VGGT-Ω':'Depth Pro';
  const calib=omega?' Across paired clips, median frame-to-frame depth error on withheld knuckles was '+omega.step_cm+' cm with VGGT-Ω and '+single.step_cm+' cm with Depth Pro.':' The VGGT-Ω comparison is pending checkpoint access.';
  el('visual-counts').textContent=model+' produced fingertip-to-object distances in '+primary.measured+' of 100 clips. '+primary.near+' had at least one two-finger contact candidate.'+calib;
  const option=el('contact-model').querySelector('option[value="omega"]');
  option.disabled=!omega;el('contact-model').value=omega?'omega':'depth-pro';
  el('object-counts').textContent=objectReport.covered+' of the 100 recordings have an executable object-relative program in at least one library. Codex variants passed both fixture layouts on '+c.codex.both+' of '+c.codex.executed+' executable clips. Qwen variants passed both on '+c.qwen.both+' of '+c.qwen.executed+'. '+objectReport.uses_support_window+' of the '+(c.codex.executed+c.qwen.executed)+' executed programs used a complete '+(objectReport.support_window_file==='omega-distance-windows.json'?'VGGT-Ω':'Depth Pro')+' contact interval from a separate support demonstration when fitting movement. The frame inspector uses the selected human recording.';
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
function currentDistance(){return distances[el('contact-model').value];}
function frameButton(label,frame){
  const b=mk('button',label+' · '+frame);
  b.onclick=()=>{
    el('contact-frame').value=contactData.frames.findIndex(x=>x.frame===frame);
    showEvidenceFrame();
  };
  return b;
}
function showEvidenceFrame(){
  if(!contactSheet||!contactData?.frames.length)return;
  const index=Number(el('contact-frame').value),row=contactData.frames[index];
  const model=el('contact-model').value, measurement=currentDistance().frames[index];
  const [tw,th,cols]=contactData.tiles,c=el('contact-image'),ctx=c.getContext('2d');
  const depthView=el('contact-layer').value==='depth';
  const sheet=depthView?depthSheets[model]:contactSheet;
  const visible=!!sheet && (!depthView || measurement.depth_available);
  ctx.fillStyle='#15231e';ctx.fillRect(0,0,c.width,c.height);
  if(visible){
    ctx.drawImage(sheet,(index%cols)*tw,Math.floor(index/cols)*th,tw,th,0,0,c.width,c.height);
    const sx=c.width/contactData.size[0],sy=c.height/contactData.size[1];ctx.save();ctx.scale(sx,sy);
    if(row.mask){const pts=row.mask.poly;ctx.beginPath();pts.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));ctx.closePath();ctx.fillStyle='rgba(112,242,150,.25)';ctx.fill();ctx.strokeStyle='#8aff96';ctx.lineWidth=2;ctx.stroke();}
    for(const [s,h] of Object.entries(row.hands)){if(!h.tips)continue;ctx.fillStyle=s==='left'?'#70edff':'#ffc04d';for(const [x,y] of h.tips){ctx.beginPath();ctx.arc(x,y,4,0,2*Math.PI);ctx.fill();ctx.strokeStyle='#151a18';ctx.lineWidth=1;ctx.stroke();}}
    ctx.restore();
  }else{ctx.fillStyle='#fff';ctx.font='22px sans-serif';ctx.fillText('No object distance on this sample',24,c.height/2);}
  el('contact-readout').textContent='Frame '+row.frame+' · '+(row.frame/30).toFixed(2)+' s · '+(row.mask?'mask score '+row.mask.score.toFixed(2):'object unresolved');
  el('contact-hands').replaceChildren();
  for(const [side,h] of Object.entries(measurement.hands)){
    const ds=h.distances_cm;
    const line=mk('div',side+' · '+h.state+(ds?' · thumb '+ds[0].toFixed(1)+' cm, index '+ds[1].toFixed(1)+' cm':''));
    el('contact-hands').append(line);
  }
}
function showDistanceEvents(){
  const d=currentDistance(),list=el('contact-events');list.replaceChildren();
  const onset=d.events.filter(e=>e.kind==='contact onset').length;
  list.append(mk('p',onset+' contact onsets · '+(d.events.length-onset)+' contact ends'));
  for(const event of d.events){
    const line=mk('p');line.append(mk('strong',event.hand+' · '+event.kind+' '),
      frameButton('Before',event.lo),frameButton('After',event.hi));list.append(line);
  }
  const reviewed=depthComparison.spot_checks.filter(r=>r.id===contactData.id),spots=el('spot-events');
  spots.replaceChildren();el('spot-extra').hidden=!reviewed.length;
  for(const spot of reviewed){
    const line=mk('p'),modelState=spot[d.model].state;
    line.append(frameButton('Frame',spot.frame),mk('span',' RGB shows '+spot.hand+' hand '+spot.observation+' · depth rule gives '+modelState+'.'));spots.append(line);
  }
  el('depth-check').textContent=d.check_median_error_cm==null?'No depth cross-check available.':
    'Depth cross-check on withheld knuckles · '+d.check_median_error_cm.toFixed(1)+' cm median absolute error'+
    (d.check_step_error_cm==null?'':' · '+d.check_step_error_cm.toFixed(1)+' cm median frame-to-frame error')+'.';
}
async function showContact(row,rev){
  contactSheet=null;contactData=null;distances=null;depthSheets={};
  const v=el('contact-view'),motion=el('motion-events'),links=el('contact-links'),slider=el('contact-frame'),base='contact/'+row.id+'/';
  v.hidden=true;motion.replaceChildren();el('contact-events').replaceChildren();links.replaceChildren();el('motion-extra').hidden=true;el('spot-extra').hidden=true;
  el('depth-check').textContent='';el('contact-empty').textContent='Loading evidence…';el('contact-description').textContent='';
  const hasDA3=depthComparison.da3_clips.includes(row.id);
  const [d,single,video,da3]=await Promise.all([get(base+'evidence.json'),get(base+'distance.json'),objectReport.contact.depth.omega?get(base+'omega-distance.json'):null,hasDA3?get(base+'da3-distance.json'):null]);
  if(rev!==revision)return;
  links.append(link('SAM and motion data',base+'evidence.json'),link('Depth Pro distances',base+'distance.json'));
  const selector=el('contact-model');selector.querySelector('option[value="da3"]').disabled=!da3;
  if(selector.value==='da3' && !da3)selector.value=video?'omega':'depth-pro';
  if(da3)links.append(link('DA3 pilot distances',base+'da3-distance.json'));
  if(video)links.append(link('VGGT-Ω distances',base+'omega-distance.json'));
  if(!d.query){el('contact-empty').textContent='The instruction supplied no distinct object name to track. Contact is unknown.';return;}
  el('contact-empty').textContent='SAM 3 query · '+d.query+' · visible in '+d.visible+' of '+d.sampled+' sampled frames.';
  el('contact-description').textContent='Green outlines the object. Cyan and orange mark the left and right fingertips. On the depth view, yellow is closer (15 cm) and purple is farther (125 cm). Frame numbers start at zero at 30 Hz.';
  const image=async name=>{const img=new Image();img.src=base+name;await img.decode();return img;};
  const [sheet,vs,ss,ds]=await Promise.all([image('frames.webp'),video?.depth_frames?image('omega-depth.webp'):null,single.depth_frames?image('depth.webp'):null,da3?.depth_frames?image('da3-depth.webp'):null]);
  if(rev!==revision)return;
  contactSheet=sheet;contactData=d;depthSheets={'omega':vs,'depth-pro':ss,'da3':ds};distances={'omega':video,'depth-pro':single,'da3':da3};
  slider.max=d.frames.length-1;const primary=currentDistance();
  const firstNear=primary.frames.findIndex(f=>Object.values(f.hands).some(h=>h.state==='two fingertips near'));
  slider.value=firstNear>=0?firstNear:0;v.hidden=false;el('motion-extra').hidden=false;
  for(const event of d.events){
    const line=mk('p'),name=mk('strong',event.hand+' · '+event.kind+' ');line.append(name);
    const anchors=event.kind==='likely grasp'?[['Last separate',event.lo],['First near',event.first_near],['Motion with lift',event.confirmed]]:event.kind==='likely release'?[['Last near',event.lo],['Separate, object at rest',event.hi]]:[['Moving together',event.confirmed]];
    for(const [name,f] of anchors)line.append(frameButton(name,f));
    motion.append(line);
  }
  if(!d.events.length)motion.append(mk('p','No corroborating motion event was detected.'));
  showDistanceEvents();showEvidenceFrame();
}
document.addEventListener('DOMContentLoaded',()=>{
  el('contact-frame').oninput=showEvidenceFrame;
  el('contact-layer').onchange=showEvidenceFrame;
  el('contact-model').onchange=()=>{if(contactData){showDistanceEvents();showEvidenceFrame();}};
  el('contact-seek').onclick=()=>{if(!contactData)return;const t=contactData.frames[Number(el('contact-frame').value)].frame;el('human').pause();el('human').currentTime=(t+.2)/30;};
});
