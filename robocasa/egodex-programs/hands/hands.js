'use strict';
const el=s=>document.getElementById(s),task=el('task'),filter=el('filter'),human=el('human'),robot=el('robot');
const names={single:'One hand',bimanual:'Two hands',unresolved:'Unresolved'};
let rows=[],active,roles,packet,code='',detail=null,tracks=null,baseline=null,benchmark=null,rev=0,tab='plan';
const find=(url,type='json')=>fetch(url).then(r=>{if(!r.ok)throw Error(url+' '+r.status);return type==='json'?r.json():r.text()});
function tag(k,text){const e=document.createElement(k);e.textContent=text;return e}
function href(label,url){const a=tag('a',label);a.href=url;return a}
function error(e){el('error').textContent=e.message;console.error(e)}
function populate(){task.replaceChildren();for(const r of rows.filter(x=>!filter.value||x.mode===filter.value)){task.add(new Option(r.title,r.task))}el('count').textContent=task.length+' clips'}
function saveFilter(){const url=new URL(location.href);if(filter.value)url.searchParams.set('hand',filter.value);else url.searchParams.delete('hand');history.replaceState(null,'',url)}
function route(id){if(location.hash.slice(1)!==id){location.hash=id}else load(id).catch(error)}
function src(v,url){v.src=url;v.load()}
function pathVideo(){return active.execution==='simulated'?active.task+'/':'../'+active.task+'/'}
function arm(s){return s==='left'?'Arm 0 · left':'Arm 1 · right'}
function renderMotion(){
 if(!roles?.motion_only)return;
 const m=roles.motion_only,threshold=Number(el('activity').value);
 const moving=[],stats=[];let unknown=false;
 for(const side of ['left','right']){
  const s=m.sides[side];if(!s||s.valid_windows<5||s.total_windows<5){unknown=true;stats.push(side+' · insufficient tracking');continue}
  const lo=s.active_windows/s.total_windows,hi=(s.active_windows+s.total_windows-s.valid_windows)/s.total_windows;
  if(lo>=threshold)moving.push(side);else if(hi>=threshold)unknown=true;
  const pct=v=>(100*v).toFixed(1)+'%';stats.push(side+' · '+pct(lo)+(lo===hi?'':' to '+pct(hi)));
 }
 const predicted=unknown||!moving.length?'unresolved':moving.length===1?'single':'bimanual';
 el('motion-verdict').textContent=(predicted==='single'?'One moving hand · '+moving[0]:predicted==='bimanual'?'Two moving hands':'Motion count unresolved')+'   /   Contact-based assignment · '+names[roles.mode];
 el('motion-sides').textContent='Active half-second windows: '+stats.join('  |  ')+'.';
 const g=benchmark?.gallery,p=benchmark?.other_test_piano;
 if(g&&p)el('motion-score').textContent='At the default 15% cutoff, motion agreed with '+g.agreement+' of '+g.labeled+' resolved gallery assignments. On '+p.labeled+' additional piano test clips it matched the annotated playing hands in '+p.agreement+', disagreed in '+(p.labeled-p.agreement-p.abstained)+' and left '+p.abstained+' unresolved.';
}
el('activity').onchange=renderMotion;
function renderTab(){
 const has=packet.status==='generated';if(!has)tab='plan';
 el('code-tab').disabled=!has;el('plan-tab').setAttribute('aria-pressed',tab==='plan');el('code-tab').setAttribute('aria-pressed',tab==='code');
 el('plan').hidden=tab!=='plan';el('code').hidden=tab!=='code';el('code').textContent=code;el('plan').replaceChildren();
 if(!has){el('plan').append(tag('li',packet.reason));return}
 for(const a of packet.commands){const li=tag('li','');li.append(tag('span',(roles.mode==='single'?a.hand+' hand':arm(a.hand))+' · '+a.op.replaceAll('_',' ')+(a.object?' · '+a.object:'')+(a.angle_deg!==undefined?' · '+a.angle_deg+'°':'')),tag('small',a.frames?'f '+a.frames.join('–'):'robot setup'));el('plan').append(li)}
}
function draw(){
 if(!roles)return;const ctx=el('marks').getContext('2d');ctx.clearRect(0,0,960,540);const f=Math.round(human.currentTime*30);
 if(tracks&&el('poses').checked)drawHandPoses(ctx,tracks,f);
 const radius=roles.task==='roll_ball'?1:2;
 const nearest=roles.associations.reduce((best,x)=>Math.abs(x.frame-f)<Math.abs(best-f)?x.frame:best,-1e6);
 const points=Math.abs(nearest-f)<=radius?roles.associations.filter(a=>a.frame===nearest):[];
 el('evidence-frame').textContent='Source frame '+f+(points.length?' · '+points.map(a=>a.site+' / '+(a.hand??'ambiguous')).join(' · '):'');
 if(!el('points').checked)return;
 for(const a of points){const x=a.uv_pct[0]*9.6,y=a.uv_pct[1]*5.4;ctx.beginPath();ctx.strokeStyle=a.hand==='left'?'#74f4fc':a.hand==='right'?'#ffb433':'white';ctx.lineWidth=5;ctx.arc(x,y,11,0,2*Math.PI);ctx.stroke()}
}
function displayMetric(k,v){el('metrics').append(tag('dt',k),tag('dd',v))}
function controlText(result){if(!result)return '';return 'Control with support disabled: '+(result.task_effect_pass?'the primary object check passed':'the primary object check failed')+'; supporting contact during '+(100*result.support_contact_fraction).toFixed(0)+'% of working-arm motion.'}
function metrics(r){
 const m=r.result;el('metrics').replaceChildren();el('criteria').textContent='';el('control').textContent='';
 const comparison=el('baseline');comparison.replaceChildren();
 if(baseline){
  const effect=baseline.result;let label='Earlier single-arm fixture: '+(effect.success?'passed':'failed');
  if('beads_in_receiver' in effect)label+=' ('+effect.beads_in_receiver+'/'+effect.beads_total+' beads in its fixed receiver)';
  comparison.append(href(label,'../#'+r.task));
 }
 if(!m){el('criteria').textContent='No robot program was executed for this hand assignment.';return}
 if('task_effect_pass'in m){displayMetric('Primary object effect',m.task_effect_pass?'Pass':'Fail');displayMetric('Coordination',m.coordination_pass?'Pass':'Fail');
  if(m.support_contact_fraction!==undefined)displayMetric('Supporting contact',(100*m.support_contact_fraction).toFixed(1)+'% of working motion');
  if(m.arms_with_ball_contact)displayMetric('Arms contacting ball',m.arms_with_ball_contact.map(x=>'arm'+x).join(', ')||'None');
  el('criteria').textContent=m.arms_with_ball_contact?'Both arms must contact the moving ball and all predicted rolls must pass.':'Supporting contact must be present for at least 65% of the working arm’s pose commands by sampled simulation time. Pinching requires contact from both pads. The paper check measures a pressing contact.';
  el('control').textContent=controlText(detail?.disabled_support_control);
 }else{displayMetric('Physical check',m.success?'Pass':'Fail');el('criteria').textContent='This program is byte-identical to the single-arm execution linked below.'}
 for(const [k,title,unit] of [['fixture_angle_deg','Measured fixture turn','°'],['commanded_angle_deg','Requested turn','°'],['beads_in_receiver','Beads in receiver',' / 5'],['loaded_contact_travel_cm','Tool travel in contact',' cm'],['strokes_passed','Loaded cloth strokes passed',''],['grains_in_dustpan','Grains collected',' / 20'],['guide_travel_cm','Fixture travel',' cm'],['physical_key_presses','Measured key depressions','']])if(k in m)displayMetric(title,m[k]+unit);
 if(m.policy_error)el('criteria').textContent+=' Execution stopped: '+m.policy_error;
}
async function load(id){
 const row=rows.find(x=>x.task===id);if(!row)return;
 const seq=++rev;human.pause();robot.pause();el('error').textContent='';if(filter.value&&filter.value!==row.mode){filter.value='';populate();saveFilter()}task.value=id;
 const result=await Promise.all([find(id+'/roles.json'),find(id+'/program.json'),row.status==='generated'?find(id+'/routed.py','text'):'',row.execution==='simulated'?find(id+'/trace.json'):null,find('../'+id+'/hand.json'),row.execution==='simulated'?find('../'+id+'/example.json'):null]);
 if(seq!==rev)return;active=row;[roles,packet,code,detail,tracks,baseline]=result;
 el('id').textContent='EgoDex test / '+id+' / clip '+row.clip;el('title').textContent=row.title;el('caption').textContent='“'+roles.caption+'”';
 el('mode').textContent=names[row.mode]+(roles.coordination?' · '+roles.coordination:'');el('prompt-kind').textContent=packet.status==='generated'?'Robot prompt':'Observed hand roles';el('prompt').textContent=roles.prompt;el('role-note').textContent=roles.note;
 el('provenance').textContent=roles.source+'.';
 el('coverage').textContent=roles.annotation_hand?'Source hand attribute: '+roles.annotation_hand+'.':'The source has no explicit hand attribute.';
 renderMotion();
 el('without-review').textContent='Object or dataset evidence without visual-review labels: '+names[roles.without_review.mode]+'.';
 if(roles.coverage)el('coverage').textContent+=' Video review: '+roles.coverage+'.';
 human.poster='../'+id+'/poster.jpg';src(human,'../'+id+'/human.mp4');
 const hasVideo=row.execution!=='none';el('robot-film').hidden=!hasVideo;el('camera').hidden=!hasVideo;
 if(hasVideo)src(robot,pathVideo()+el('camera').value+'.mp4');else{robot.removeAttribute('src');robot.load()}
 el('sim-title').textContent=row.mode==='bimanual'?'Two-arm execution':'Robot execution';
 el('sim-state').textContent=hasVideo?(row.success?'Passed the proxy check':'Failed the proxy check'):'Program withheld';
 el('explain').textContent=hasVideo?(row.execution==='simulated'?'Each arm is independently actuated. The movie shows the generated hand-specific code running in MuJoCo.':'One Franka executes the generated single-hand program.') :packet.reason;
 el('download').hidden=!code;el('download').href=id+'/routed.py';renderTab();metrics(row);el('frames').replaceChildren();
 const frames=Array.from(new Set(roles.associations.map(x=>x.frame))).sort((a,b)=>a-b);
 const shown=frames.length<=9?frames:Array.from({length:9},(_,i)=>frames[Math.round(i*(frames.length-1)/8)]);
 for(const f of shown){const b=tag('button','Frame '+f);b.onclick=()=>{human.pause();human.currentTime=f/30;draw()};el('frames').append(b)}
 el('downloads').replaceChildren(href('Original atlas entry, source files and prior execution','../#'+id),href('Hand assignments + contact pixels',id+'/roles.json'),href('Hand-aware IR',id+'/program.json'));
 if(row.execution==='simulated')el('downloads').append(href('API trace and control',id+'/trace.json'),href('Executed robot states',id+'/robot-states.npz'));
 draw();
}
el('plan-tab').onclick=()=>{tab='plan';renderTab()};el('code-tab').onclick=()=>{tab='code';renderTab()};
el('camera').onchange=()=>{if(!active)return;const t=robot.currentTime,id=rev,playing=!robot.paused;robot.addEventListener('loadedmetadata',()=>{if(rev===id){robot.currentTime=t;if(playing)robot.play().catch(error)}},{once:true});src(robot,pathVideo()+el('camera').value+'.mp4')};
filter.onchange=()=>{populate();saveFilter();route(task.value)};task.onchange=()=>route(task.value);el('points').onchange=draw;el('poses').onchange=draw;
for(const event of ['seeked','timeupdate','loadeddata'])human.addEventListener(event,draw);
function nav(){
 const mode=new URLSearchParams(location.search).get('hand');filter.value=Object.hasOwn(names,mode)?mode:'';populate();
 const id=location.hash.slice(1);load(rows.some(r=>r.task===id)?id:filter.value?task.value:'screw_unscrew_bottle_cap').catch(error)
}
Promise.all([find('summary.json'),find('motion_benchmark.json')]).then(([summary,scores])=>{benchmark=scores;rows=summary.clips;const counts=summary.modes_without_review;el('without-review-count').textContent='Using only object or dataset evidence, removing the visual-review labels resolved '+(rows.length-(counts.unresolved||0))+' of '+rows.length+' clips. A playing-hand annotation identifies the piano clip and the RGB ball track identifies the pushing hands in the rolling clip.';window.addEventListener('hashchange',nav);nav()}).catch(error);
