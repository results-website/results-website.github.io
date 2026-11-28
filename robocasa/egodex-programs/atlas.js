'use strict';
const node = id => document.getElementById(id);
const human=node('human'), robot=node('robot'), select=node('task'), cam=node('camera');
let catalog=[], current, ir, hand, trace, source, comparison, revision=0, tab='plan', active=-1;
function get(path, format='json'){
  return fetch(path).then(r=>{if(!r.ok)throw Error('Could not load '+path+' ('+r.status+')');return format==='json'?r.json():r.text()});
}
function element(tag,text){const el=document.createElement(tag);if(text!==undefined)el.textContent=text;return el}
function link(label,url){const a=element('a',label);a.href=url;return a}
function word(s){return s.replaceAll('_',' ')}
const cm=m=>(m*100).toFixed(1)+' cm';
const signed=n=>Number(n).toFixed(1)+'°';
function describe(a){
  switch(a.op){
    case 'tip_over_receiver':return 'Tip the vessel '+signed(a.angle_deg)+' about its mouth';
    case 'recover_tilt':return 'Return the vessel to '+signed(a.angle_deg);
    case 'move_along_guide':return 'Slide '+cm(a.travel_m)+' toward the '+a.toward+' end';
    case 'turn_about_spindle':return 'Rotate about the spindle by '+signed(a.angle_deg);
    case 'press_at':return 'Press at ('+a.xy_m.map(cm).join(', ')+')';
    case 'trace_on_surface':return 'Draw a surface stroke through '+a.xy_m.length+' measured points';
    case 'lift_clear':return 'Lift clear · demonstrated rise '+cm(a.rise_m);
    case 'carry_to_support':return 'Carry to the support · lateral offset '+cm(a.lateral_m);
    case 'wipe_stroke':return 'Wipe by ('+a.delta_m.map(cm).join(', ')+')';
    case 'wipe_back_and_forth':return 'Wipe '+a.strokes+' strokes across '+cm(a.span_m);
    case 'roll_across':return 'Roll '+cm(a.observed_travel_m)+' along ('+a.direction_forward_left.join(', ')+')';
    case 'transport':return 'Transport · '+Object.entries(a.components).map(([k,v])=>k+' '+v).join(', ');
    default:return word(a.op).replace(/^./,s=>s.toUpperCase());
  }
}
function metrics(ex){
  const r=ex.result,f=ex.task;
  if(f==='clean_surface')return [['Loaded strokes',r.strokes_passed+' / '+r.strokes_scored],['Held lift',cm(r.held_lift_m)],['Peak table load',r.peak_cloth_surface_load_N+' N']];
  if(f==='wipe_screen')return [['Surface coverage',(100*r.surface_coverage).toFixed(1)+'%'],['Loaded sweeps',r.loaded_sweeps+' / '+r.requested_sweeps],['Reversals',r.measured_reversals]];
  if(f==='roll_ball')return [['Rolls passed',r.segments.filter(x=>x.passed).length+' / '+r.goal_operations],['First ball displacement',cm(r.segments[0].progress_m)],['First grounded rotation',r.segments[0].grounded_rotation_rad+' rad']];
  if(f==='basic_pick_place')return [['Held lift',cm(r.lift_m)],['Final XY error',(r.final_xy_error_m*1000).toFixed(1)+' mm'],['Released on support',r.placed?'Yes':'No']];
  if(ex.mode==='pour')return [['Beads in receiver',r.beads_in_receiver+' / '+r.beads_total],['Measured vessel tilt',signed(r.peak_vessel_tilt_deg)],['Held lift',r.lift_cm+' cm']];
  if(ex.mode==='slide')return [['Fixture travel',r.guide_travel_cm+' / '+r.guide_length_cm+' cm'],['Bilateral grasp',r.bilateral_grasp?'Yes':'No']];
  if(ex.mode==='turn')return [['Fixture rotation',signed(r.fixture_angle_deg)],['Program target',signed(r.commanded_angle_deg)]];
  if(ex.mode==='press')return [['Inferred presses',r.inferred_presses],['Physical key depressions',r.physical_key_presses],['Distinct keys or bubbles',r.distinct_keys]];
  if(ex.mode==='trace'){
    const m=[['Tool travel in contact',r.loaded_contact_travel_cm+' cm']];
    if('grains_moved'in r)m.push(['Grains moved',r.grains_moved+' / '+r.grains_total]);
    if('grains_in_dustpan'in r)m.push(['Grains in collection strip',r.grains_in_dustpan+' / '+r.grains_total]);
    return m;
  }
  return [['Held lift',r.lift_cm+' cm'],['Item on target support',r.on_goal?'Yes':'No'],['Footprint within goal',r.inside_target?'Yes':'No']];
}
const checks={
  clean_surface:'The free folded-cloth proxy must be grasped, lifted, put down while held, and moved under load along at least 80% of the scored strokes. It tests cloth travel. Surface cleanliness and fabric deformation are unmeasured.',
  wipe_screen:'A mounted pad must contact the fixed screen, reverse, cover at least 20% of it, and lift away. Smudge removal is unmeasured.',
  roll_ball:'Each segment requires tool contact, signed ball displacement and grounded rotation. The ball must finish on the table.',
  pour:'A freely grasped source vessel must rise over 2 cm and deliver at least three of five beads into the receiver. An open vessel and rigid beads approximate the bottle and liquid.',
  basic_pick_place:'The released object must settle inside the target footprint in contact with the support after a bilateral grasp and at least 2 cm of held lift.',
  slide:'The gripper must pinch the handle and move the fixture through at least 70% of its guide. The guide constrains alignment.',
  turn:'The gripper must pinch and rotate the spindle in the requested direction. The angular threshold is 65% of the commanded angle up to 90°, with a 15° minimum.',
  press:'At least two distinct spring-loaded elements must depress by 2 mm. Each down transition counts. Multiple transitions can occur within one commanded press.',
  write:'A mounted stylus must travel at least 2.5 cm in contact with the paper. The ink trail is drawn from measured contact points. Letter identity and legibility are unscored.',
  rake_smooth_zen_garden:'A mounted rake must travel at least 2.5 cm in contact and displace at least three grains by 1 cm. Pattern shape and fine sand deformation are unscored.',
  sweep_dustpan:'The mounted brush must contact the bed for at least 2.5 cm of travel, move at least three grains, and leave at least three in the marked collection strip.',
  carry:'The item must be pinched, lifted over 2 cm, released and supported in the target footprint. The bag and basket have rigid boundaries.'
};
const evidence={
  clean_surface:'The tracked hand knuckles provide the reversals, stroke vectors and lateral repositioning. The source starts during the wiping motion. Grasping a loose cloth is a robot setup step supplied by the compiler.',
  wipe_screen:'Reversals and lateral lanes are inferred from the wiping hand. The simulator supplies the screen pose and starts with the pad attached.',
  roll_ball:'The extractor tracks the red ball in RGB and back-projects its center onto a horizontal plane estimated from fingertip heights. Signed ball travel separates successive pushes through the recording.',
  basic_pick_place:'The object and destination come from the annotations. Wrist motion proposes grasp and release frames, vertical changes, sideways offsets and progress toward the goal. The gripper queries the robot scene for a grasp.',
  pour:'Wrist orientation identifies the tip and return phases. For this cola clip, the extractor detects the bottle axis in RGB and intersects its back-projection plane with a wrist-derived vertical pouring plane. The program holds the mouth over the sensed receiver.',
  slide:'The caption identifies the handle and the intended end of its guide. The magnitude of the largest projected hand stroke sets travel, capped at the fixture endpoint.',
  turn:'The dominant wrist rotation supplies the angle magnitude. The caption and the modeled fixture convention determine its sign.',
  press:'Dips in the tracked index fingertip produce candidate presses. Their relative positions set press locations; fingertip and contact identities are approximate.',
  trace:'Lower-height intervals of the index fingertip provide candidate contact strokes. Simplified planar offsets define their shape on the sensed surface. Tool geometry and contact depth come from shared rules.',
  carry:'Wrist speed and height propose pickup and release. The rise and transverse excursion set lift and carry parameters. The caption supplies object roles, and the runtime supplies the target support.'
};
const scope={
  insert_remove_drawer:'Only guided drawer travel is scored. The fixture has a travel stop and omits the plushie.',
  zip_unzip_case:'The proxy represents a guided zipper pull. Tooth engagement and fabric closure are unmeasured.',
  insert_remove_usb:'The plug starts constrained to a straight guide. Electrical connection and initial free-space alignment are unmeasured.',
  lock_unlock_key:'The key starts engaged in a vertical spindle. A latch and key insertion are outside the fixture.',
  screw_unscrew_bottle_cap:'The cap starts on a vertical spindle. Thread engagement, axial descent, and tightening torque are unmeasured.',
  play_piano:'This view tracks one index fingertip. Note identity, rhythm and the other fingers are unscored.',
  push_pop_toy:'The fixture uses spring-return plungers. Latching and per-bubble sequence agreement are unmeasured.',
  stack_remove_jenga:'An exposed top piece is free to move. The lower tower is fixed, so tower stability is unmeasured.',
  add_remove_lid:'A loose rectangular lid rests on a rigid cup. Seal-breaking force is unmeasured.',
  insert_remove_bagging:'The receiving opening stays open. Deforming or holding open a soft tote is unmeasured.',
  pick_place_food:'The proxy food is a free ellipsoid. Its final support and footprint determine placement.'
};
function take(id){return catalog.findIndex(x=>x.task===id)}
function jump(id){if(location.hash.slice(1)!==id)location.hash=id;else load(id)}
function renderTab(){
  if(!current)return;
  document.querySelectorAll('[data-tab]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.tab===tab));
  node('plan').hidden=tab!=='plan';node('code').hidden=tab==='plan';
  const code=node('code');code.replaceChildren();node('plan').replaceChildren();
  if(tab==='plan'){
    ir.actions.forEach((a,i)=>{const li=element('li');li.dataset.step=i;const b=element('button',describe(a));
      const range=a.frames;li.append(b,element('small',range?'f '+range.join('–'):'robot setup'));
      b.onclick=()=>{if(range)human.currentTime=range[0]/30;
        const cmd=trace.commands.find(c=>actionForLine(c.line)===i);
        if(cmd){const j=current.playback.physics_s.findIndex(t=>t>=cmd.t);if(j>=0)robot.currentTime=j/current.playback.fps}
      };node('plan').append(li)});
  }else{
    const lines=tab==='python'?source.trimEnd().split('\n'):JSON.stringify(ir,null,2).split('\n');
    const frag=document.createDocumentFragment();
    lines.forEach((s,i)=>{const span=element('span');span.className='line';span.dataset.line=i+1;span.append(element('b',i+1),document.createTextNode(s||' '));frag.append(span)});code.append(frag);
  }
  lastMark='';tick();
}
function actionForLine(n){
  if(n==null)return -1;
  const k=current.mapping.findIndex(m=>n-1<=m.end_line);
  return k===-1?current.mapping.length-1:k;
}
let lastMark='';
function tick(){
  if(!current||!ir)return;
  const frame=Math.min(hand.frames-1,Math.round(human.currentTime*30));
  const m=current.mapping.find(a=>a.frames&&frame>=a.frames[0]&&frame<=a.frames[1]);
  node('humanTime').textContent='Source frame '+frame;node('humanPhase').textContent=m?m.label:'Between inferred phases';
  const p=current.playback;const i=Math.min(p.physics_s.length-1,Math.max(0,Math.floor(robot.currentTime*p.fps+.001)));
  const t=p.physics_s[i],cmd=trace.commands.filter(c=>c.t<=t+.00001).at(-1);
  active=cmd?actionForLine(cmd.line):-1;
  node('robotTime').textContent=t.toFixed(2)+' s simulated';
  node('robotPhase').textContent=cmd?(cmd.api+' · line '+(cmd.line??'—')):'Settling';
  const mark=tab+':'+active+':'+(cmd?.line??'');
  if(mark!==lastMark){
    lastMark=mark;node('codeScroll').querySelectorAll('.activeLine,.activeAction').forEach(e=>e.classList.remove('activeLine','activeAction'));
    if(tab==='plan')node('plan').querySelector('[data-step="'+active+'"]')?.classList.add('activeAction');
    if(tab==='python'&&cmd?.line)node('code').querySelector('[data-line="'+cmd.line+'"]')?.classList.add('activeLine');
  }
  draw(frame);
}
function draw(frame){
  const overlay=node('skeleton');const ctx=overlay.getContext('2d');overlay.width=960;overlay.height=540;
  if(!node('overlay').checked||!hand)return;
  for(const [side,color] of [['left','#70edff'],['right','#ffc04d']]){
    const joints=hand.sides[side][frame];ctx.strokeStyle=color;ctx.fillStyle=color;ctx.lineWidth=3;ctx.lineCap='round';
    hand.chains.forEach(chain=>{ctx.beginPath();let connected=false;chain.forEach(idx=>{const [x,y]=joints[idx];if(x===hand.missing){connected=false;return}if(connected)ctx.lineTo(x*.96,y*.54);else ctx.moveTo(x*.96,y*.54);connected=true});ctx.stroke()});
    for(const [x,y] of joints){if(x===hand.missing)continue;ctx.beginPath();ctx.arc(.96*x,.54*y,2.7,0,7);ctx.fill()}
  }
  const obj=ir.evidence?.rgb_vessel?.samples?.find(s=>Math.abs(s.frame-frame)<=2);
  if(obj){const [a,b]=obj.axis_uv;ctx.strokeStyle='#ef57bd';ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(960*a[0],540*a[1]);ctx.lineTo(960*b[0],540*b[1]);ctx.stroke()}
  const ball=ir.evidence?.ball_center_track?.find(s=>Math.abs(s[0]-frame)<=1);
  if(ball){const [w,h]=ir.evidence.image_size;ctx.strokeStyle='#ef57bd';ctx.lineWidth=3;ctx.beginPath();ctx.arc(960*ball[1]/w,540*ball[2]/h,10,0,7);ctx.stroke()}
}
function media(el,url){el.src=url;el.load()}
async function load(id){
  const ix=take(id);if(ix<0)return;
  const ticket=++revision;human.pause();robot.pause();current=null;select.value=id;node('error').textContent='';
  const [ex,rep,poses,exec,code]=await Promise.all([get(id+'/example.json'),get(id+'/actions.json'),get(id+'/hand.json'),get(id+'/trace.json'),get(id+'/policy.py','text')]);
  if(ticket!==revision)return;
  current=ex;ir=rep;hand=poses;trace=exec;source=code;active=-1;lastMark='';
  node('heading').textContent=ex.title;node('caption').textContent='“'+ex.caption+'”';node('split').textContent='EgoDex test / '+id+' / clip '+ex.clip;
  node('position').textContent=(ix+1)+' / '+catalog.length;node('badge').textContent=ex.result.success?'Proxy check passed':'Proxy check failed';node('badge').classList.toggle('fail',!ex.result.success);
  document.querySelectorAll('.card').forEach(c=>c.setAttribute('aria-current',c.hash==='#'+id));
  human.poster=id+'/poster.jpg';robot.removeAttribute('poster');media(human,id+'/human.mp4');media(robot,id+'/'+cam.value+'.mp4');
  const dl=node('measures');dl.replaceChildren();metrics(ex).forEach(([k,v])=>dl.append(element('dt',k),element('dd',v)));
  node('criterion').textContent=checks[id]||checks[ex.mode];node('evidence').textContent=evidence[id]||evidence[ex.mode];node('special').textContent=scope[id]||'';
  if(id==='pour'&&comparison){const v=comparison.pour;node('special').textContent='With the same grasp and scene, wrist-only commanded '+signed(v.wrist_only.peak_command_deg)+' and delivered '+v.wrist_only.beads_in_receiver+'/5 beads. Zero tilt delivered '+v.no_tilt.beads_in_receiver+'/5.'}
  node('pyDownload').href=id+'/policy.py';const downloads=node('downloads');downloads.replaceChildren();
  for(const [name,file] of [['Original video','original.mp4'],['Original 3D poses + labels','original.hdf5'],['Projected hand poses','hand.json'],['Action IR','actions.json'],['Execution trace','trace.json'],['Robot states','robot-states.npz'],['External video','external.mp4'],['Head-camera video','head.mp4']]){
    const a=link(name,id+'/'+file);a.download='';downloads.append(a)
  }
  node('playPair').textContent='▶ Play both';node('codeScroll').scrollTop=0;renderTab();
}
function showError(e){node('error').textContent=e.message;console.error(e)}
function navigate(){const k=decodeURIComponent(location.hash.slice(1));if(k!=='browse')load(take(k)>=0?k:catalog[0].task).catch(showError)}
node('browseLink').onclick=e=>{e.preventDefault();node('browse').scrollIntoView({behavior:'smooth'})};
select.onchange=()=>jump(select.value);
for(const [id,step] of [['prev',-1],['next',1]])node(id).onclick=()=>jump(catalog[(take(select.value)+step+catalog.length)%catalog.length].task);
document.querySelectorAll('[data-tab]').forEach(b=>b.onclick=()=>{tab=b.dataset.tab;node('codeScroll').scrollTop=0;renderTab()});
cam.onchange=()=>{if(!current)return;const time=robot.currentTime,playing=!robot.paused;const url=current.task+'/'+cam.value+'.mp4';const generation=revision;
  robot.addEventListener('loadedmetadata',()=>{if(generation!==revision)return;robot.currentTime=time;if(playing)robot.play().catch(showError)},{once:true});media(robot,url)};
node('overlay').onchange=tick;
node('playPair').onclick=()=>{if(!current)return;if(!human.paused||!robot.paused){human.pause();robot.pause()}else{if(human.ended)human.currentTime=0;if(robot.ended)robot.currentTime=0;Promise.all([human.play(),robot.play()]).catch(showError)}};
node('match').onclick=()=>{if(!current)return;const p=current.playback;const i=Math.min(p.source_frames.length-1,Math.floor(robot.currentTime*p.fps));human.currentTime=p.source_frames[i]/30;human.pause()};
for(const el of [robot,human]){
  for(const event of ['timeupdate','loadeddata','seeked'])el.addEventListener(event,tick);
  for(const event of ['play','pause','ended'])el.addEventListener(event,()=>node('playPair').textContent=(!robot.paused||!human.paused)?'Ⅱ Pause both':'▶ Play both');
}
function animation(){if(!human.paused||!robot.paused)tick();requestAnimationFrame(animation)}
async function start(){
  [catalog,comparison]=await Promise.all([get('manifest.json'),get('comparisons.json')]);
  const count=catalog.filter(c=>c.success).length;
  node('total').textContent=count+' of '+catalog.length+' proxy checks passed';
  for(const c of catalog){select.add(new Option(c.title,c.task));const a=link('','#'+c.task);a.className='card';
    const img=element('img');img.src=c.task+'/poster.jpg';img.alt='';img.loading='lazy';a.append(img,element('strong',c.title),element('small',c.success?'Proxy check passed':'Proxy check failed'));
    a.onclick=e=>{e.preventDefault();jump(c.task);node('example').scrollIntoView({behavior:'smooth'})};node('cards').append(a)}
  const [a,b]=comparison.roll_ball;
  node('comparison').append(element('h3','What changed with the same instruction?'),element('p','Rolling clips '+a.clip+' and '+b.clip+' have the identical caption “'+a.caption+'” The compiler recovered '+a.operations+' and '+b.operations+' rolls. Their first inferred travels were '+cm(a.first.observed_travel_m)+' and '+cm(b.first.observed_travel_m)+'.'),link('Inspect the paired measurements and pouring controls','comparisons.json'));
  window.addEventListener('hashchange',navigate);if(location.hash==='#browse'){await load(catalog[0].task);node('browse').scrollIntoView()}else navigate();requestAnimationFrame(animation);
}
start().catch(showError);
