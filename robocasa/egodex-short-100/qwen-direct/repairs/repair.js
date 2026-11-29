'use strict';
const $=id=>document.getElementById(id);
const name={usable:'Usable goal program',partial:'Incomplete goal',wrong:'Wrong goal or logic',abstain:'No executable repair',conflict:'Goal conflict caught'};
let data,ver=0,dir='',current;
async function get(url,json=false){const r=await fetch(url);if(!r.ok)throw Error('Could not load '+url);return json?r.json():r.text();}
function node(tag,txt){const n=document.createElement(tag);n.textContent=txt;return n;}
function camera(){const v=$('robot');v.pause();if(current?.physical?.video){v.src=dir+$('camera').value+'.mp4';v.hidden=false;}else{v.removeAttribute('src');v.load();v.hidden=true;}}
async function load(){
 setPanelCode($('before'),null);setPanelCode($('after'),null);
 const seq=++ver,id=$('clip').value,mode=$('mode').value,row=data.clips.find(r=>r.id===id);
 const q='?clip='+encodeURIComponent(id),base='clips/'+id+'/';dir=base+mode+'/';
 history.replaceState({},'',q+(mode==='rgb'?'&mode=rgb':''));
 $('readable').href='../readable/'+q;$('direct').href='../'+q;$('tracks').href='../../'+q;$('id').textContent=id+' · '+row.duration.toFixed(2)+' s';$('caption').textContent=row.caption;$('task').textContent=id.split('/')[1].replaceAll('_',' ');
 const h=$('human');h.pause();if(h.getAttribute('src')!=='../../clips/'+id+'/human.mp4')h.src='../../clips/'+id+'/human.mp4';
 $('reference').textContent=row.reference;$('sheet').src=dir+'input.webp';$('hand').href=base+'evidence.json';$('raw').href=dir+'record.json';$('depth').href='../../clips/'+id+'/depth.webp';$('trace').open=false;
 const rec=await get(dir+'record.json',true);if(ver!==seq)return;current=rec;
 const assessment=row.review[mode];$('status').textContent=name[assessment.rating]+' · '+(rec.result.status==='compiled'?'Passed both geometric layouts':rec.result.status.replace('_',' '));
 $('judgment').textContent=assessment.note;$('steps').replaceChildren();
 for(const s of (rec.source?rec.result.stages:[])){let txt=s.hand+' arm · '+s.op.toLowerCase().replaceAll('_',' ')+' '+s.part;if(s.fixture)txt+=' at '+s.fixture;
 if(s.relation==='HELD')txt+=' and keep holding it';else if(s.relation!=='SEATED')txt+=' → '+s.relation.toLowerCase()+' '+s.dest;
 if(s.brace)txt+=' (other arm steadies '+s.brace+')';$('steps').append(node('li',txt));}
 const events=rec.result.layouts?.[0]?.gripper_events||[];$('grippers').textContent=events.length?'Executed gripper calls: '+events.map(([op,side,obj])=>side+' '+op+' ('+obj+')').join(' → '):'No executed gripper trace.';
 $('measures').replaceChildren();
 for(const [i,s] of rec.result.stages.entries()){
   const m=s.measure;$('measures').append(node('li',s.part+' · '+s.start.toFixed(2)+'–'+s.end.toFixed(2)+' s ('+(rec.result.timing_sources?.[i]||'estimated')+'). '+(mode==='rgb'?'RGB control.':m?.pinch_delta_cm?'Fingertip displacement [forward, left, up] '+m.pinch_delta_cm.join(', ')+' cm. Aperture '+m.aperture_range_cm.join('–')+' cm. Nearest measured mask gap '+(m.min_mask_gap_cm==null?'unavailable':m.min_mask_gap_cm+' cm')+'.':m?'Insufficient valid samples for a displacement estimate.':'The compiler rejected this candidate.')));}
 $('limits').textContent=rec.result.status!=='compiled'?rec.result.reason:rec.result.stages.some(s=>s.op!=='TRANSFER')?'Deployment requires a calibrated part-to-fixture pose and travel for the named connection.':'Placement uses the actual grasp offset and a localized support surface.';
 $('oldnote').textContent=row.review.original.note;$('outnote').textContent=rec.result.changes.join(' ')||rec.result.reason;
 const src='../clips/'+id+'/example/policy.py';const files=await Promise.all([get(src),rec.source?get(dir+'policy.py'):Promise.resolve(null)]);if(ver!==seq)return;
 setPanelCode($('before'),files[0]);setPanelCode($('after'),files[1],'No executable program was emitted.');$('py').hidden=!rec.source;$('py').href=dir+'policy.py';
 $('phys').hidden=!rec.physical;$('phys').open=false;
 if(rec.physical){const t=rec.physical.trials;$('phystext').textContent=t.filter(x=>!x.disable_close&&x.success).length+'/2 layouts passed. Closing-disabled control '+(t.find(x=>x.disable_close).success?'passed.':'failed.');}
 camera();
}
async function main(){
 data=await get('index.json',true);const t=node('table','');t.className='statstable';const hdr=node('tr','');for(const label of ['Program','Usable','Incomplete','Wrong','Abstained','Conflict caught'])hdr.append(node('th',label));t.append(hdr);
 for(const [key,label] of [['original','Original 8B draft'],['rgb','RGB repair'],['measured','Repair with tracks and depth']]){const tr=node('tr','');tr.append(node('th',label));for(const k of ['usable','partial','wrong','abstain','conflict'])tr.append(node('td',String(data.counts[key][k]||0)));t.append(tr);}
 $('stats').append(t);for(const r of data.clips)$('clip').add(new Option(r.id,r.id));
 const q=new URLSearchParams(location.search);$('clip').value=data.clips.some(r=>r.id===q.get('clip'))?q.get('clip'):data.default;$('mode').value=q.get('mode')==='rgb'?'rgb':'measured';
 $('clip').onchange=$('mode').onchange=()=>load().catch(fail);$('camera').onchange=camera;await load();
}
function fail(e){$('error').textContent=e.message;}
main().catch(fail);
