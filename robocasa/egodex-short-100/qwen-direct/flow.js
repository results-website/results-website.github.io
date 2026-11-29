'use strict';
const byId=id=>document.getElementById(id);
const titles={example:'Qwen3-VL-8B', '9b':'Qwen3.5-9B'};
const labels={full:'Full match',partial:'Partial match',miss:'Miss'};
let catalog,serial=0;
async function read(path,json=false) {
  const res=await fetch(path);
  if(!res.ok) throw Error('Could not load '+path);
  return json?res.json():res.text();
}
function tag(name,text,cls){const n=document.createElement(name);if(text)n.textContent=text;if(cls)n.className=cls;return n;}
function link(text,href){const a=tag('a',text);a.href=href;return a;}
function reviewedText(r){return r?labels[r.rating]+' · '+r.note:'This clip has no independent flow review.';}
function changeFilter(preferred){
  const mode=byId('filter').value,rows=catalog.clips.filter(r=>mode==='all'||({reviewed:!!r.reference,different:r.review?.example.rating!==r.review?.['9b'].rating,reverse:!!r.reverse,robot:r.transfer})[mode]);
  const s=byId('clip');s.replaceChildren(...rows.map(r=>new Option(r.id+' · '+r.duration.toFixed(2)+' s',r.id)));
  s.value=rows.some(r=>r.id===preferred)?preferred:rows[0].id;
  update().catch(fail);
}
function stepComments(code){
  const comments=code.split('\n').map(line=>line.trim()).filter(line=>line.startsWith('#')).map(line=>line.replace(/^#+\s*/, ''));
  const numbered=comments.filter(line=>/^(?:step\s+)?\d+[.):\s-]/i.test(line));
  if(numbered.length>=2)return numbered;
  return comments.filter(line=>/^(?:grasp|pick|place|put|move|open|close|release|lift|lower|pull|push|remove|insert|rotate|turn|twist|hold|align|slide|stack|unstack|attach|detach|unscrew|screw|steady|stabilize|disconnect|connect|repeat|withdraw|carry|separate|press|tilt|pour|wipe|scrub|gather)\b/i.test(line));
}
function panel(row,key,dir,code){
  const p=tag('article',null,'model');p.append(tag('h3',titles[key]));
  const r=row.review?.[key];p.append(tag('span',r?labels[r.rating]:'Unreviewed','verdict'));
  if(r)p.append(tag('p',r.note,'note'));
  if(r?.rating==='full')p.append(tag('p',r.encoded?'The calls express the core sequence.':'Some core actions appear only in the description.'));
  if(row.truncated.includes(key))p.append(tag('p','Generation reached the 850-token limit.'));
  const steps=stepComments(code);
  if(steps.length){const body=tag('ol');for(const step of steps)body.append(tag('li',step));
    p.append(tag('h4','Step comments from the model'),body);}
  const source=tag('details');source.open=!steps.length;const pre=tag('pre');pre.id='model-code-'+key;source.append(tag('summary','Full model-written Python'),pre);setPanelCode(pre,code);
  p.append(source,link('Python',dir+key+'/policy.py'),document.createTextNode(' · '),link('Raw response and prompt',dir+key+'/response.json'));
  if(row.transfer){
    const s=row.rollouts[key],d=tag('details'),summary=tag('summary','Robot transfer test');
    d.append(summary,tag('p',s.passed?'The block was lifted and released into the tray.':'The block did not meet the complete lift-and-place criterion.'));
    if(s.error)d.append(tag('p','Execution stopped. '+s.error));
    if(s.video){const v=tag('video');v.controls=true;v.playsInline=true;v.preload='none';
      const cam=tag('select');cam.setAttribute('aria-label',titles[key]+' robot camera');cam.className='camera';
      cam.add(new Option('External camera','external'));cam.add(new Option('Demo camera pose','head'));
      const set=()=>{v.src=dir+key+'/'+cam.value+'.mp4';};cam.onchange=set;set();d.append(cam,v);
    }else d.append(tag('p','The arm received no valid movement command.'));
    d.append(link('Execution trace',dir+key+'/rollout.json'));p.append(d);
  }
  return p;
}
async function update(){
  const id=byId('clip').value,token=++serial,row=catalog.clips.find(r=>r.id===id),dir='clips/'+id+'/';
  const q='?clip='+encodeURIComponent(id),parent='../'+q;
  history.replaceState({},'',q);byId('readable').href='readable/'+q;byId('parent').href=parent;byId('other').href=parent;byId('repairs').href='repairs/'+(row.reference?q:'');
  byId('human').pause();byId('human').src='../clips/'+id+'/human.mp4';byId('human').poster='../clips/'+id+'/poster.jpg';
  byId('frames').src=dir+'frames.webp';byId('identity').textContent=id+' · '+row.duration.toFixed(2)+' s';
  byId('task').textContent=id.split('/')[1].replaceAll('_',' ');byId('caption').textContent=row.caption;
  byId('reference').textContent=row.reference||'This recording is outside the 24-clip review sample. The video and sampled frames are available for inspection.';
  byId('events').replaceChildren(...row.events.map(ev=>{const b=tag('button',ev.time.toFixed(2)+' s · '+ev.event);b.onclick=()=>{const v=byId('human');v.pause();v.currentTime=Math.min(ev.time,v.duration||ev.time);};return b;}));
  byId('models').replaceChildren();setPanelCode(byId('plain-code'),null);setPanelCode(byId('reverse-code'),null);byId('reverse').hidden=!row.reverse;byId('reverse').open=false;
  const methods=['example','9b','plain',...(row.reverse?['reverse']:[])];
  const sources=await Promise.all(methods.map(k=>read(dir+k+'/policy.py')));
  if(token!==serial)return;
  byId('models').replaceChildren(...methods.slice(0,2).map((k,i)=>panel(row,k,dir,sources[i])));
  setPanelCode(byId('plain-code'),sources[2]);byId('plain-review').textContent=reviewedText(row.review?.plain);byId('plain-raw').href=dir+'plain/response.json';
  if(row.reverse){byId('reverse-note').textContent=row.reverse;setPanelCode(byId('reverse-code'),sources[3]);byId('reverse-raw').href=dir+'reverse/response.json';}
}
function fail(e){byId('error').textContent=e.message;}
async function init(){catalog=await read('index.json',true);
  byId('totals').textContent='Flow review on 24 randomly selected recordings';
  for(const key of ['example','9b','plain']){const n=catalog.counts[key],r=tag('tr');r.append(tag('th',titles[key]||'8B · API descriptions alone'));
    for(const col of ['full','partial','miss','encoded'])r.append(tag('td',String(n[col]||0)));byId('scores').append(r);}
  byId('filter').onchange=()=>changeFilter(byId('clip').value);byId('clip').onchange=()=>update().catch(fail);
  changeFilter(new URLSearchParams(location.search).get('clip')||catalog.default);
}
init().catch(fail);
