"use strict";
const el = id => document.getElementById(id);
const make = (tag, text) => { const n = document.createElement(tag); n.textContent = text; return n; };
const pretty = value => value.replaceAll("_", " ");
const labels = {caption:["C","Caption plan","c"],track:["T","Measured hand-track value","t"],usesTrack:["↳","Uses a hand-track value","t"],runtime:["R","Compiler or runtime geometry","r"],default:["D","Compiler fallback or minimum","d"]};
let index, current, card, request = 0, mode = "all", picked = -1, frameRequest;
function renderList(){
  const box=el("list"), query=el("search").value.trim().toLowerCase();
  box.replaceChildren();
  for(const [isReviewed, label] of [[true,"Manually inspected"],[false,"Remaining programs"]]){
    const group=index.clips.filter(c=>c.review===isReviewed && (!query || [c.id,pretty(c.family),c.title,c.label,c.review_grade].join(" ").toLowerCase().includes(query)));
    if(!group.length)continue;
    box.append(make("h3",label+" ("+group.length+")"));
    for(const c of group){
      const b=make("button",c.title);
      b.type="button";b.dataset.draw=c.draw;b.setAttribute("aria-current",String(card?.draw===c.draw));
      b.append(make("small",pretty(c.family)+" · draw "+c.draw+(c.review?" · "+c.review_grade:"")));
      b.onclick=()=>{if(c.draw!==card?.draw){location.hash="draw="+c.draw;}};
      box.append(b);
    }
  }
  if(!box.children.length)box.append(make("p","No matching recordings."));
}
function fail(err){el("error").textContent=err.message;}
async function getJSON(path){const r=await fetch(path);if(!r.ok)throw new Error("Could not load "+path);return r.json();}
function readHash(){return Number(new URLSearchParams(location.hash.slice(1)).get("draw"));}
function highlight(tags){
  if(mode==="all")return true;
  if(mode==="track")return tags.includes("track") || tags.includes("usesTrack");
  if(mode==="runtime")return tags.includes("runtime") || tags.includes("default");
  return tags.includes(mode);
}
function lineDetail(i){
  picked=i;
  for(const line of el("code").children)line.classList.toggle("picked",Number(line.dataset.line)===i);
  const mark=current.provenance.lines[i];if(!mark)return;
  const details=el("detail");details.replaceChildren(make("strong","Line "+(i+1)+" · "+mark.role),make("div",mark.note));
  for(const idx of mark.stages){
    const s=current.program.stages[idx];
    const a=s.work_cue,b=s.end_cue;
    const button=make("button","Episode "+(idx+1)+" · "+s.hand+" hand · "+s.part+" · "+(a===b?"cue "+a:"work/end cues "+a+"–"+b));
    button.onclick=()=>seek(current.cues[a-1].start_s);
    details.append(button);
  }
  const refs=mark.uses || (mark.measurement?[mark.measurement]:[]);
  for(const [idx,key] of refs){
    const m=current.provenance.measurements[idx][key], frames=m.frames;
    const button=make("button",(m.measured?"Hand track":"Compiler default")+" · "+key+" = "+JSON.stringify(m.value)+" · frames "+frames[0]+"–"+frames.at(-1));
    button.onclick=()=>{el("hands").checked=true;updateFrame();seek(frames[0]/current.fps);};
    details.append(button);
  }
}
function lineFilter(){
  for(const b of document.querySelectorAll("[data-filter]"))b.setAttribute("aria-pressed",String(b.dataset.filter===mode));
  for(const line of el("code").children){
    const m=current.provenance.lines[Number(line.dataset.line)];
    line.classList.toggle("dim",Boolean(m && !highlight(m.tags)));
    line.classList.toggle("hit",mode!=="all" && Boolean(m && highlight(m.tags)));
  }
}
function renderCode(){
  const p=current.program, marks=current.provenance.lines;
  const box=el("code");box.replaceChildren();
  const lines=p.source.trimEnd().split("\n");
  const direct=marks.filter(m=>m?.tags.includes("track")).length, via=marks.filter(m=>m?.tags.includes("usesTrack")).length;
  el("counts").textContent=direct?direct+" line"+(direct===1?"":"s")+" with a measured value · "+via+" using a measured value further down.":"This program uses the caption plan and execution-scene geometry. No measured hand-track value appears in its Python.";
  lines.forEach((text,i)=>{
    const m=marks[i],line=make(m?"button":"div","");line.className="line";line.dataset.line=i;
    line.append(Object.assign(make("span",String(i+1)), {className:"num"}));
    const tags=make("span","");tags.className="tags";
    if(m){
      const names=[];
      for(const k of m.tags){const [letter,label,style]=labels[k];const badge=make("b",letter);badge.className=style;badge.title=label;tags.append(badge);names.push(label);}
      line.title=names.join(" · ")+" — "+m.note;
      line.setAttribute("aria-label","Line "+(i+1)+". "+names.join(", ")+". "+text);
      line.onclick=()=>lineDetail(i);
    }
    line.append(tags,make("span",text));box.append(line);
  });
  el("detail").textContent="C = caption plan · T = measured here · ↳ = uses a measured value · R = compiler or runtime · D = compiler default.";
  lineFilter();
}
function seek(s){const v=el("video");if(v.readyState)v.currentTime=s;else v.addEventListener("loadedmetadata",()=>{v.currentTime=s;},{once:true});}
function updateFrame(){
  if(!current)return;
  const v=el("video"),frame=Math.max(0,Math.min(current.frames-1,Math.floor(v.currentTime*current.fps+0.001)));
  const c=el("overlay"),ctx=c.getContext("2d");ctx.clearRect(0,0,c.width,c.height);
  el("handkey").hidden=!el("hands").checked;
  if(el("hands").checked){
    for(const [side,color] of [["left","#5affe3"],["right","#ff9e36"]]){
      const coords=current.joints[side][frame];
      ctx.fillStyle=color;ctx.strokeStyle="#172a29";ctx.lineWidth=1.5;
      coords.forEach((pt,j)=>{if(!pt)return;ctx.beginPath();ctx.arc(pt[0]*c.width,pt[1]*c.height,j===0?6:3.5,0,2*Math.PI);ctx.fill();ctx.stroke();});
    }
  }
  for(const [i,b] of [...el("cues").children].entries()){
    const cue=current.cues[i],last=i===current.cues.length-1;
    b.setAttribute("aria-current",String(cue.start_f<=frame && (frame<cue.end_f || last && frame===cue.end_f)));
  }
}
function animate(){updateFrame();if(!el("video").paused && !el("video").ended)frameRequest=requestAnimationFrame(animate);}
function render(){
  const d=current,base="clips/"+card.draw+"/";
  el("identity").textContent=pretty(card.family)+" · "+d.id+" · "+d.duration.toFixed(2)+" s";
  el("title").textContent=card.title;el("task").textContent="Dataset task label · "+(d.label||"Unavailable");
  const v=el("video");v.pause();v.src=base+"video.mp4";v.load();el("cues").replaceChildren();
  d.cues.forEach((cue,i)=>{const b=make("button",(i+1)+". "+cue.start_s.toFixed(1)+"–"+cue.end_s.toFixed(1)+" s · "+cue.text);b.onclick=()=>seek(cue.start_s);el("cues").append(b);});
  el("review").hidden=!d.review;if(d.review){el("grade").textContent=d.review.grade;el("reviewtext").textContent=d.review.note;}
  el("download").href=base+"policy.py";el("data").href=base+"data.json";el("plan").textContent=d.plan;
  const ms=el("measurements");ms.replaceChildren();
  d.provenance.measurements.forEach((items,i)=>Object.entries(items).forEach(([key,m])=>{
    ms.append(make("p","Episode "+(i+1)+" · "+key+" = "+JSON.stringify(m.value)+". "+m.note+" Frames "+m.frames[0]+"–"+m.frames.at(-1)+"."));
  }));
  if(!ms.children.length)ms.append(make("p","No hand-track motion parameter appears in the emitted source."));
  el("omitted").textContent=d.program.omitted.length?"Planner-declared omissions · "+d.program.omitted.map(x=>"cue "+x.cue+" "+x.reason).join(" / "):"";
  el("checks").textContent=(d.program.profile==="single"?"Single-arm":"Two-arm")+" CaP-X contract passed. Exact Python executed in both synthetic layouts. Geometric effects are scored against the generated plan.";
  const layouts=el("layouts");layouts.replaceChildren();
  for(const l of d.program.layouts){const missing=l.checks.filter(x=>!x[1]).map(x=>x[0]);layouts.append(make("p","Layout "+l.seed+" · "+(missing.length?"Failed effect checks · "+missing.join(", "):"All "+l.checks.length+" effect checks passed.")));}
  el("source").textContent="Matched narration · "+d.source_clip+" · Source SHA-256 · "+d.program.sha256;
  el("source").style.overflowWrap="anywhere";
  picked=-1;el("copy").textContent="Copy code";renderCode();renderList();updateFrame();
}
async function select(){
  const chosen=index.clips.find(c=>c.draw===readHash())||index.clips[0], token=++request;
  el("error").textContent="";
  try{const data=await getJSON("clips/"+chosen.draw+"/data.json");if(token!==request)return;
    card=chosen;current=data;render();el("content").hidden=false;
  }catch(err){if(token===request){el("content").hidden=true;fail(err);}}
}
el("search").oninput=()=>index && renderList();
el("hands").onchange=updateFrame;
const video=el("video");video.addEventListener("play",()=>{cancelAnimationFrame(frameRequest);animate();});
for(const evt of ["seeked","loadedmetadata","pause","timeupdate"])video.addEventListener(evt,updateFrame);
el("copy").onclick=async()=>{try{await navigator.clipboard.writeText(current.program.source);el("copy").textContent="Copied";}catch{el("copy").textContent="Use Download Python";}};
for(const b of document.querySelectorAll("[data-filter]"))b.onclick=()=>{mode=b.dataset.filter;lineFilter();};
window.addEventListener("hashchange",()=>{if(index)select();});
(async()=>{
  index=await getJSON("index.json");
  const grades=index.clips.filter(c=>c.review).reduce((out,c)=>{out[c.review_grade]=(out[c.review_grade]||0)+1;return out;},{});
  el("summary").textContent=index.attempted+" draws yielded 100 executable CaP-X programs across "+index.families+" EgoDex task categories. The ten programs selected in advance for review appear first. Manual video review found "+grades.Matches+" matches, "+grades.Partial+" partial matches and "+grades["Misses goal"]+" missed goals.";
  const r=index.rejections;
  el("method").textContent="We shuffled "+index.sampling.pool.toLocaleString()+" original clips under seven seconds, excluding the 16-clip pilot (seed "+index.sampling.seed+"). Each draw had equal initial probability. We stopped at the 100th program that passed its API contract and ran in both geometric layouts. "+r.matching+" draws lacked a unique narrated match, "+r.compilation+" failed compilation, and "+r.execution+" failed execution. "+index.effects+" of the 100 passed every geometric effect check. Review positions were sampled in advance with seed "+index.sampling.review_seed+". " + index.measured + " programs contain a measured motion value from the tracks. The planner was Qwen2.5-Coder-7B using the same two text-only calls as the pilot. Review notes were added after generation.";
  await select();
})().catch(fail);
