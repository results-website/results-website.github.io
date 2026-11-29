'use strict';
function drawScene(view, idx, side) {
 const canvas=document.getElementById('trace'),ctx=canvas.getContext('2d'),f=view.frames[idx];
 const coords=p=>side?[-p[1],p[2]]:[-p[1],p[0]];
 const surfaces=Object.entries(view.surfaces),names=Object.keys(f.objects);
 const pts=view.frames.flatMap(s=>[...Object.values(s.objects),...Object.values(s.hands)]).concat(surfaces.flatMap(([,v])=>v)).map(coords);
 const xs=pts.map(p=>p[0]),ys=pts.map(p=>p[1]),x0=Math.min(...xs),x1=Math.max(...xs),y0=Math.min(...ys),y1=Math.max(...ys);
 const W=canvas.width,H=canvas.height,plot=W*.66,scale=Math.min((plot-70)/Math.max(.10,x1-x0),(H-60)/Math.max(.10,y1-y0));
 const pos=p=>{const [x,y]=coords(p);return [plot/2+(x-(x0+x1)/2)*scale,H/2-(y-(y0+y1)/2)*scale];};
 const colors=['#007a69','#b45717','#596bb2','#9e4f78','#84731e','#526b74','#a8593a'];
 ctx.clearRect(0,0,W,H);ctx.lineWidth=2;
 for(const [,corners] of surfaces){ctx.beginPath();corners.map(pos).forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));ctx.closePath();ctx.fillStyle='#d9e6df';ctx.fill();ctx.strokeStyle='#688679';ctx.stroke();}
 names.forEach((name,i)=>{const color=colors[i%colors.length],p=f.objects[name],[x,y]=pos(p);ctx.strokeStyle=color;ctx.fillStyle=color;ctx.lineWidth=3;
   ctx.beginPath();let last;for(const s of view.frames.slice(0,idx+1)){const a=pos(s.objects[name]);if(last)ctx.lineTo(...a);else ctx.moveTo(...a);last=a;}ctx.globalAlpha=.50;ctx.stroke();ctx.globalAlpha=1;
   const width=Math.max(8,Math.min(95,view.extents[name][0]*scale)),height=Math.max(6,Math.min(80,view.extents[name][side?2:1]*scale));ctx.strokeRect(x-width/2,y-height/2,width,height);
   const up=pos(p.slice(0,3).map((v,k)=>v+p[k+3]*view.extents[name][2]/2));ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(...up);ctx.stroke();
   ctx.font='16px system-ui';ctx.fillRect(plot+6,22+i*24,12,12);ctx.fillText(name,plot+25,34+i*24,W-plot-35);
 });
 for(const [hand,p] of Object.entries(f.hands)){ctx.beginPath();ctx.fillStyle=hand==='left'?'#127b70':'#bb6623';ctx.strokeStyle='white';ctx.lineWidth=2;ctx.arc(...pos(p),6,0,2*Math.PI);ctx.fill();ctx.stroke();}
}
