'use strict';
const el=k=>document.getElementById(k);let data,img,revision=0,rows=[];
function outline(ctx,poly,color,width,sx,sy){if(!poly?.length)return;ctx.beginPath();poly.forEach(([x,y],i)=>i?ctx.lineTo(sx*x,sy*y):ctx.moveTo(sx*x,sy*y));ctx.closePath();ctx.strokeStyle=color;ctx.lineWidth=width;ctx.stroke();}
function draw(){if(!data||!img)return;const i=+el('sample').value,r=data.frames[i],a=data.anchor,[w,h,cols]=data.tiles;
 const c=el('scene'),ctx=c.getContext('2d'),sx=c.width/data.size[0],sy=c.height/data.size[1];ctx.drawImage(img,i%cols*w,Math.floor(i/cols)*h,w,h,0,0,c.width,c.height);
 if(i===a?.index)for(const [j,alt] of data.alternatives.entries())if(j!==a.candidate)outline(ctx,alt.poly,'white',1,sx,sy);
 outline(ctx,r.poly,'#28ff76',3,sx,sy);
 const note=[];for(const [s,hand] of Object.entries(r.hands)){ctx.fillStyle=s==='left'?'#35e3fc':'#ff933c';for(const [x,y] of hand.tips){ctx.beginPath();ctx.arc(x*sx,y*sy,4,0,Math.PI*2);ctx.fill();}if(hand.distance_cm!=null)note.push(s+' '+hand.distance_cm.toFixed(2)+' cm');}
 const phase=phaseAt(r.frame);if(phase)note.push(phase);
 el('readout').textContent='Source frame '+r.frame+' · '+(note.join(' · ')||(r.poly?'No fingertip distance':'No visible mask'));drawGap();}
async function choose(){const rev=++revision,id=el('recording').value; resetPolicy();const url=new URL(location.href);if(url.searchParams.get('clip')!==id)url.searchParams.delete('hand');url.searchParams.set('clip',id);history.replaceState(null,'',url);
 const [res,sheet]=await Promise.all([fetch(id+'/selection.json').then(r=>{if(!r.ok)throw Error(r.status);return r.json();}),new Promise((res,rej)=>{const im=new Image();im.onload=()=>res(im);im.onerror=()=>rej(Error('Frame sheet unavailable'));im.src=id+'/frames.webp';})]);if(rev!==revision)return;data=res;img=sheet;el('caption').textContent=data.caption;
 const a=data.anchor;el('binding').textContent=(data.source==='named SAM candidates'?'Named candidates · '+data.query:'Unlabeled visual candidates')+(a?' · '+a.hand+' hand · closest gap '+a.gap_cm.toFixed(2)+' cm at frame '+a.frame:' · no measurable candidate');
 el('sample').max=data.frames.length-1;el('sample').value=a?.index||0;el('anchor').disabled=!a;el('raw').href=id+'/selection.json';el('original').href='../../../../clips/'+id+'/human.mp4';el('video-atoms').href='actions/?clip='+encodeURIComponent(id);el('human').src=el('original').href;draw();await loadProgram(id,rev);}
function show(){choose().catch(e=>el('error').textContent=e.message);}
el('recording').onchange=show;el('sample').oninput=draw;el('anchor').onclick=()=>{el('sample').value=data.anchor.index;draw();};
window.addEventListener('DOMContentLoaded',()=>fetch('index.json').then(r=>r.json()).then(x=>{rows=x;for(const r of x)el('recording').add(new Option(r.id,r.id));el('totals').textContent=x.filter(r=>r.frame!=null).length+' of '+x.length+' nonrolling uniform-sample clips have a selection. '+x.filter(r=>r.source==='unlabeled SAM proposals').length+' used unlabeled visual proposals.';const q=new URLSearchParams(location.search).get('clip');el('recording').value=x.some(r=>r.id===q)?q:'part4/pick_place_food/81';show();}).catch(e=>el('error').textContent=e.message));
