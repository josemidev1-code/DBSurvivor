/* Adaptador local de DBSurvivor; arte de PixelFX 0.3.1, véase LICENSE.txt. */
(() => {
  'use strict';
  const base=new URL('.',document.currentScript.src),load=file=>{const im=new Image();im.src=new URL(file,base).href;return im};
  const spark=load('hit-spark.png'),orb=load('xp-orb.png'),motion=window.matchMedia('(prefers-reduced-motion: reduce)');
  const ready=(im,w,h)=>im.complete&&im.naturalWidth===w&&im.naturalHeight===h;
  function hit(s,x,y,flip,reduced){
    if(reduced||motion.matches)return true; // No sustituir por otro destello.
    if(!ready(spark,1152,60))return false;
    const queue=s.pixelHits||(s.pixelHits=[]),t=s.t;
    while(queue.length&&t-queue[0].born>=0.5)queue.shift();
    if(queue.length<5&&t>=(s.pixelNextHit||0)){
      queue.push({x,y,flip,born:t});s.pixelNextHit=t+.11;
    }
    return true;
  }
  function drawHits(s,ctx,X,Y,reduced){
    const hits=s.pixelHits;if(!hits)return;
    while(hits.length&&s.t-hits[0].born>=.5)hits.shift();
    if(reduced||motion.matches||!ready(spark,1152,60))return;
    for(const h of hits){
      const f=Math.max(0,Math.min(11,Math.floor((s.t-h.born)*24)));
      ctx.save();ctx.translate(X(h.x),Y(h.y));if(h.flip)ctx.scale(-1,1);
      ctx.drawImage(spark,f*96,0,96,60,-9,-8,32,20);ctx.restore();
    }
  }
  function drawOrb(ctx,x,y,value,phase,reduced){
    if(reduced||motion.matches||!ready(orb,936,96))return false;
    const row=value>=20?2:value>=5?1:0,f=((Math.floor(phase*10)%18)+18)%18;
    ctx.drawImage(orb,f*52,row*32,52,32,x-10,y-6,21,13);
    return true;
  }
  window.DBS_PIXELFX=Object.freeze({hit,drawHits,drawOrb,orbLimit:32,
    ready:()=>({impact:ready(spark,1152,60),xp:ready(orb,936,96)})});
})();
