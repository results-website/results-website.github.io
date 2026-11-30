"use strict";
const el = id => document.getElementById(id);
const make = (tag, text) => { const n = document.createElement(tag); n.textContent = text; return n; };
const pretty = value => value.replaceAll("_", " ");
const labels = {video:["V","Video-derived plan","v"],caption:["C","Caption plan","c"],track:["T","Measured hand-track value","t"],usesTrack:["↳","Uses a hand-track value","t"],runtime:["R","Compiler or runtime geometry","r"],default:["D","Compiler fallback or minimum","d"]};
let index, current, card, request = 0, mode = "all", picked = -1, frameRequest;
function renderList(){
  const box=el("list"), query=el("search").value.trim().toLowerCase();
  box.replaceChildren();
  for(const [isReviewed, label] of [[true,"Presampled review set"],[false,"Remaining programs"]]){
    const filter=el("checkFilter").value;
    const group=index.clips.filter(c=>c.review===isReviewed && (filter==="" || (filter==="patterns" ? c.compositionApplied : filter==="composition" ? c.compositionChecked : filter==="loops" ? c.repeatedEpisodes : filter==="instances" ? c.instanceChanged : filter==="carry" ? c.measuredCarry : filter==="repaired" ? c.repaired : ["Reviewed discrepancy","Possible discrepancy","Uncertain"].includes(c.videoStatus))) && (!query || [c.id,pretty(c.family),c.title,c.label,c.actionLabel,c.review_grade,c.videoStatus].join(" ").toLowerCase().includes(query)));
    if(!group.length)continue;
    box.append(make("h3",label+" ("+group.length+")"));
    for(const c of group){
      const b=make("button",c.actionLabel);
      b.type="button";b.dataset.draw=c.draw;b.setAttribute("aria-current",String(card?.draw===c.draw));
      b.append(make("small",pretty(c.family)+" · draw "+c.draw+(c.repaired?" · repaired":"")+(c.review_grade?" · "+c.review_grade:"")));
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
    button.onclick=()=>{
      const evidence=current.trackVideo.measurements.find(s=>s.stage===idx+1 && s.parameter===key);
      const frame=evidence?.keys[0].frame ?? frames[0];
      setMovie(true,frame/current.fps,false);
    };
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
  el("counts").textContent=direct?direct+" line"+(direct===1?"":"s")+" with a measured value · "+via+" using a measured value further down.":"This program uses the action plan and execution-scene geometry. No measured hand-track value appears in its Python.";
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
  el("detail").textContent="C = caption plan · V = video plan · T = measured here · ↳ = uses a measured value · R = compiler or runtime · D = compiler default.";
  lineFilter();
}
let trackMode=false, pendingSeek=null;
function seek(s){
  const v=el("video");
  if(v.readyState>=1)v.currentTime=s;
  else pendingSeek={s,play:false};
}
function setMovie(tracks,seconds,play){
  const v=el("video");
  trackMode=tracks;
  el("originalView").setAttribute("aria-pressed",String(!tracks));
  el("trackView").setAttribute("aria-pressed",String(tracks));
  el("overlaytoggle").hidden=tracks;
  el("overlay").hidden=tracks;
  el("trackInfo").hidden=!tracks;
  el("player").classList.toggle("trackMovie",tracks);
  v.setAttribute("aria-label",tracks?"Hand tracks and code measurements":"Original EgoDex recording");
  const rel="clips/"+card.draw+"/"+(tracks?current.trackVideo.file:"video.mp4");
  if(v.getAttribute("src")!==rel){v.pause();pendingSeek={s:seconds,play};v.src=rel;v.load();}
  else {seek(seconds);if(play)v.play().catch(()=>{});else v.pause();}
  updateFrame();
}
function renderExtras(d,base){
  el("trackDownload").href=base+d.trackVideo.file;
  el("copyLabel").textContent="Copy label";
  el("codeLabel").textContent=d.codeLabel.text;
  const list=el("actionLinks");list.replaceChildren();
  d.codeLabel.actions.forEach((a,i)=>{
    const row=make("div","");
    const line=a.iteration_lines?.[0] ?? a.lines[0];
    const link=make("button",a.iteration_lines?.length?"Iteration inputs · line "+line:"Lines "+a.lines[0]+"–"+a.lines[1]);
    link.onclick=()=>{
      mode="all";lineFilter();
      lineDetail(line-1);
      const btn=el("code").children[line-1];btn.focus();btn.scrollIntoView({block:"nearest"});
    };
    row.append(link);
    if(d.codeLabel.actions.length>1)row.append(make("span",a.text));
    list.append(row);
  });
  const box=el("trackSteps");box.replaceChildren();
  const used=d.trackVideo.measurements;
  el("trackSummary").textContent=used.length?"Gold dots mark contributing observations. White rings mark selected times. Wrist arrows show orientation. Jump to a measurement below.":"Both hand tracks are shown for context. No hand-track sample supplies a numeric value in this program."+ (d.trackVideo.defaults.length?" The compiler used a minimum or fallback value.":"");
  for(const measurement of used){
    const group=make("div","");
    const parts=measurement.joints.map(n=>n.slice(measurement.hand.length).replace(/([A-Z])/g," $1").trim().toLowerCase().replace("hand","wrist"));
    group.append(make("strong","L"+measurement.lines.join(", ")+" · "+measurement.hand+" "+measurement.quantity+" · "+measurement.parameter+" = "+JSON.stringify(measurement.value)));
    group.append(make("small",parts.join(", ")+" · "+measurement.contributors.length+" contributing frames"));
    for(const a of measurement.keys){
      const btn=make("button",a.role+" · frame "+a.frame);
      btn.onclick=()=>setMovie(true,a.frame/d.fps,false);
      group.append(btn);
    }
    box.append(group);
  }
}

function updateFrame(){
  if(!current)return;
  const v=el("video"),frame=Math.max(0,Math.min(current.frames-1,Math.floor(v.currentTime*current.fps+0.001)));
  const c=el("overlay"),ctx=c.getContext("2d");ctx.clearRect(0,0,c.width,c.height);
  el("handkey").hidden=trackMode || !el("hands").checked;
  if(!trackMode && el("hands").checked){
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
  el("title").textContent=card.title;el("task").textContent="Original EgoDex task label · "+(d.label||"Unavailable");
  renderExtras(d,base);el("cues").replaceChildren();setMovie(trackMode,0,false);
  d.cues.forEach((cue,i)=>{const b=make("button",(i+1)+". "+cue.start_s.toFixed(1)+"–"+cue.end_s.toFixed(1)+" s · "+cue.text);b.onclick=()=>seek(cue.start_s);el("cues").append(b);});
  const loop=d.program.loop_compilation;
  el("loopComparison").hidden=!loop;
  if(loop){
    el("loopSummary").textContent=loop.expanded_lines+" lines expanded · "+d.program.source.trimEnd().split("\n").length+" lines with loops. The loop and its expanded Python issued the same CaP-X calls with the same arguments in both layouts.";
    el("expandedPython").href=base+"expanded.py";
  }
  const comp=d.program.composition;
  el("composition").hidden=!comp;
  if(comp){
    const answer=comp.proposal || {};
    el("compositionIdea").textContent=(comp.openProposal
      ? comp.model+"’s open-ended answer was “"+(comp.openProposal.pattern||"uncertain")+"”. Given the measured fits and the option to keep the original, it chose “"+(answer.pattern||"uncertain")+"”. "
      : comp.model ? comp.model+" proposed “"+(answer.pattern||"uncertain")+"”. " : "")+(answer.description||"");
    let result=(comp.trajectory_fit?"The trajectory fit supplied the published loop. ":comp.applied?"Applied. ":"Earlier program retained. ")+comp.reason;
    const fit=comp.trajectory_fit;
    if(fit)result+=" The "+fit.held_out+" was held out. Its predicted center is "+(100*fit.held_out_error_m).toFixed(1)+" cm from its estimated final center. The earlier program’s offset missed by "+(100*fit.previous_error_m).toFixed(1)+" cm.";
    const spacing=loop?.groups.find(g=>g.spacing)?.spacing;
    if(spacing)result+=" Measured fractions: "+spacing.measured.join(", ")+". The index sets the target fraction. Maximum adjustment: "+(100*spacing.max_error_fraction).toFixed(2)+" percentage points of the usable width.";
    const square=d.program.stages[0].corner_walk;
    if(square)result+=" Each edge is "+square.side_diameters+" item diameters, starting at "+square.heading_deg+"° from forward toward left. The next edge turns "+square.turn_deg+"°. The largest center discrepancy is "+square.max_error_diameters.toFixed(2)+" item diameters.";
    el("compositionResult").textContent=result;
    el("overhead").hidden=!Object.keys(comp.geometry?.final||{}).length;
    if(!el("overhead").hidden)el("overhead").src=base+"overhead.png";
    el("beforeComposition").hidden=!comp.applied;
    el("beforeComposition").href=base+"before-composition.py";
  }
  const audit=d.comparison;
  el("currentStatus").textContent=(audit.instanceChanges?.length?"Revised object and hand assignments":audit.changed?"Reviewed plan repair":"Original action plan")+(audit.measuredCarry?" · measured carry arc":"")+" · "+audit.videoStatus+(audit.measuredCarry || audit.instanceChanges?.length || comp?.applied?" (earlier policy)":"");
  const changes=audit.instanceChanges || [];
  el("instances").hidden=!changes.length;
  if(changes.length){
    el("instancePlan").textContent=changes.map(x=>x.kind==="distinct pickups" ? "Query “"+x.query+"” for each of "+x.count+" pickups (cues "+x.cues.join(", ")+")." : "The "+x.hand+" hand keeps holding the "+x.object+" through the other hand’s work, then sets it down.").join(" ");
    el("priorInstances").href=base+"before-instances.py";
    const summary=ls=>[...new Set(ls.flatMap(l=>l.error?[l.error]:l.checks.filter(x=>!x[1]).map(x=>x[0])))].join(", ")||"all checks passed";
    el("instanceTest").textContent="Same two geometric layouts. Earlier Python · "+summary(audit.beforeInstanceChecks)+". Current Python · "+summary(d.program.layouts)+".";
  }
  el("carryComparison").hidden=!audit.measuredCarry;
  el("carryComparison").href="carry/#draw-"+card.draw;
  el("oldCaption").textContent=audit.originalLabel;
  el("oldPython").href=base+(audit.changed?"baseline.py":audit.measuredCarry?"before-carry.py":audit.instanceChanges?.length?"before-instances.py":"policy.py");
  el("visualReading").textContent="Qwen’s independent reading of 16 frames · "+audit.observation;
  el("modelVerdict").textContent="Model check against the earlier program · "+audit.modelDecision+" · "+audit.modelReason;
  el("previous").open=false;
  const row=d.rowCheck;
  el("rowEvidence").hidden=!row;
  if(row){
    const m=row.measurement;
    el("rowText").textContent="Fingertip estimates were "+m.spacing_cm.join(", ")+" cm apart between successive placements. Positions below use the first and last sites as the ends of the row.";
    const body=el("rowNumbers");body.replaceChildren();
    m.items.forEach((item,i)=>{
      const tr=make("tr","");const name=make("th",item);name.scope="row";tr.append(name);
      const values=[m.fractions[i],row.final_frame_fractions?.[i],...(row.layouts||[]).map(l=>l.executed_fractions[i])];
      for(const v of values)tr.append(make("td",v==null?"—":(100*v).toFixed(1)+"%"));
      body.append(tr);
    });
    el("rowMethod").textContent=row.reference?"Final-frame positions use separately marked object centers and the camera pose. The layout columns use the final object centers after executing the Python, with a larger, rotated receiver in the second layout.":"The two hands and their selected samples can be inspected in Track evidence.";
  }
  el("review").hidden=!d.review;if(d.review){el("grade").textContent=d.review.grade+(d.review.sha256!==d.program.sha256?" · earlier policy":"");el("reviewtext").textContent=d.review.note;}
  el("download").href=base+"policy.py";el("data").href=base+"data.json";el("plan").textContent=d.plan;
  const ms=el("measurements");ms.replaceChildren();
  d.provenance.measurements.forEach((items,i)=>Object.entries(items).forEach(([key,m])=>{
    ms.append(make("p","Episode "+(i+1)+" · "+key+" = "+JSON.stringify(m.value)+". "+m.note+" Frames "+m.frames[0]+"–"+m.frames.at(-1)+"."));
  }));
  if(!ms.children.length)ms.append(make("p","No hand-track motion parameter appears in the emitted source."));
  el("omitted").textContent=d.program.omitted.length?"Planner-declared omissions · "+d.program.omitted.map(x=>"cue "+x.cue+" "+x.reason).join(" / "):"";
  el("checks").textContent=(d.program.profile==="single"?"Single-arm":"Two-arm")+" CaP-X contract passed. Exact Python executed in both synthetic layouts. Checks use the actual grasp session, the scene at release and the final arrangement. They score the generated plan.";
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
el("checkFilter").onchange=renderList;
el("labelJump").onclick=e=>{e.preventDefault();el("codeLabelHeading").scrollIntoView();};
el("search").oninput=()=>index && renderList();
el("hands").onchange=updateFrame;
const video=el("video");
el("originalView").onclick=()=>setMovie(false,video.currentTime,!video.paused);
el("trackView").onclick=()=>setMovie(true,video.currentTime,!video.paused);
video.addEventListener("loadedmetadata",()=>{
  if(!pendingSeek)return;
  const {s,play}=pendingSeek;pendingSeek=null;
  if(s)video.currentTime=s;
  if(play)video.play().catch(()=>{});
});
el("copyLabel").onclick=async()=>{try{await navigator.clipboard.writeText(current.codeLabel.text);el("copyLabel").textContent="Copied";}catch{el("copyLabel").textContent="Select label text to copy";}};
video.addEventListener("play",()=>{cancelAnimationFrame(frameRequest);animate();});
for(const evt of ["seeked","loadedmetadata","pause","timeupdate"])video.addEventListener(evt,updateFrame);
el("copy").onclick=async()=>{try{await navigator.clipboard.writeText(current.program.source);el("copy").textContent="Copied";}catch{el("copy").textContent="Use Download Python";}};
for(const b of document.querySelectorAll("[data-filter]"))b.onclick=()=>{mode=b.dataset.filter;lineFilter();};
window.addEventListener("hashchange",()=>{if(index)select();});
(async()=>{
  index=await getJSON("index.json");
  const grades=index.clips.filter(c=>c.review).reduce((out,c)=>{out[c.review_grade]=(out[c.review_grade]||0)+1;return out;},{});
  el("summary").textContent=index.attempted+" draws yielded 100 executable CaP-X programs across "+index.families+" EgoDex task categories. The ten clips selected in advance appear first. Their recorded visual reviews gave "+(grades.Matches||0)+" matches, "+(grades.Partial||0)+" partial matches and "+(grades["Misses goal"]||0)+" missed goals. Across the gallery, "+index.repaired+" programs have visually reviewed repairs. The regenerated policies use measured carry arcs in "+index.measuredCarries+" clips. Object identity or hand ownership changed in "+index.instanceChanges+" clips.";
  el("summary").textContent+=" Of "+index.clips.filter(c=>c.compositionChecked).length+" multi-action programs examined, "+index.clips.filter(c=>c.compositionApplied).length+" now express a spatial pattern as a loop.";
  const r=index.rejections;
  el("method").textContent="We shuffled "+index.sampling.pool.toLocaleString()+" original clips under seven seconds, excluding the 16-clip pilot (seed "+index.sampling.seed+"). Each draw had equal initial probability. We stopped at the 100th program that passed its API contract and ran in both geometric layouts. "+r.matching+" draws lacked a unique narrated match, "+r.compilation+" failed compilation, and "+r.execution+" failed execution. "+index.effects+" of the 100 passed every geometric effect check. The previous Python passed in "+index.priorEffects+" of the same 100 scenes when evaluated against the updated goals in both layouts. Review positions were sampled in advance with seed "+index.sampling.review_seed+". " + index.measured + " programs contain a measured motion value from the tracks. The planner was Qwen2.5-Coder-7B using the same two text-only calls as the pilot. Qwen3.5-9B independently described sampled frames and checked the original program. Automatic repair proposals came from the frames or the timed narration. Review selected proposals with a visible improvement. Every displayed caption was generated from the selected executable Python.";
  await select();
})().catch(fail);
