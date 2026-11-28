'use strict';
function drawHandPoses(ctx, tracks, frame) {
  const sx = ctx.canvas.width / tracks.quantization;
  const sy = ctx.canvas.height / tracks.quantization;
  for (const [side, color] of [['left', '#70edff'], ['right', '#ffc04d']]) {
    const joints = tracks.sides[side][frame];
    if (!joints) continue;
    ctx.strokeStyle = ctx.fillStyle = color;
    ctx.lineWidth = 3;
    ctx.lineCap = 'round';
    for (const chain of tracks.chains) {
      ctx.beginPath();
      let connected = false;
      for (const idx of chain) {
        const [x, y] = joints[idx];
        if (x === tracks.missing) {
          connected = false;
          continue;
        }
        if (connected) ctx.lineTo(x * sx, y * sy);
        else ctx.moveTo(x * sx, y * sy);
        connected = true;
      }
      ctx.stroke();
    }
    for (const [x, y] of joints) {
      if (x === tracks.missing) continue;
      ctx.beginPath();
      ctx.arc(x * sx, y * sy, 2.7, 0, 2 * Math.PI);
      ctx.fill();
    }
  }
}
