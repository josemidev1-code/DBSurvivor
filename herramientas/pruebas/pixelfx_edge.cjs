const assert=require('node:assert/strict');
module.exports=async function comprobarPixelFx(ev){
 const wait=ms=>new Promise(r=>setTimeout(r,ms));
 async function until(f,label){for(let i=0;i<100;i++){if(await ev(f))return;await wait(100)}throw Error(label)}
 await until("window.DBS_PIXELFX?.ready().impact&&DBS_PIXELFX.ready().xp",'No cargaron los dos atlas');
 const start=await ev(`(()=>{
  const A=AS;A.start('goku','kame');const p=A.P,s=A.S;
  p.iframe=1e5;p.need=1e6;s.freeze=1.5;
  const probe=window.pixelProbe={xpDraw:0,hitDraw:0,maxPerFrame:0,rows:[],frame:0,stop:false};
  const proto=CanvasRenderingContext2D.prototype,draw=proto.drawImage;
  proto.drawImage=function(im,...args){
    const src=im.currentSrc||'';
    if(src.endsWith('/pixelfx/xp-orb.png')){probe.xpDraw++;probe.frame++;if(!probe.rows.includes(args[1]))probe.rows.push(args[1])}
    if(src.endsWith('/pixelfx/hit-spark.png'))probe.hitDraw++;
    return draw.call(this,im,...args);
  };
  function sample(){probe.maxPerFrame=Math.max(probe.maxPerFrame,probe.frame);probe.frame=0;if(!probe.stop)requestAnimationFrame(sample)}
  requestAnimationFrame(sample);
  for(let i=0;i<60;i++)A.dropGem(p.x+40+(i%12)*3,p.y+18+Math.floor(i/12)*3,[1,5,20][i%3]);
  const e=A.spawnAt('saiba',23,2);e.hp=e.maxhp=1e6;e.spd=0;e.dmg=0;
  return {map:s.map,file:location.protocol}
 })()`);assert.deepEqual(start,{map:'kame',file:'file:'});
 await until("pixelProbe.xpDraw>0&&pixelProbe.rows.length===3",'No se dibujaron los tres valores de XP');
 await until("pixelProbe.hitDraw>0",'Ningún golpe real llegó a dibujar su chispa');
 const result=await ev(`(()=>{const A=AS,p=A.P,probe=pixelProbe;
    p.need=1e6;const before=p.xp;A.dropGem(p.x,p.y-6,5);A.tick(.25);
    const s={t:1};for(let i=0;i<25;i++){s.t+=.02;DBS_PIXELFX.hit(s,0,0,false,false)}
    const photos={t:1};DBS_PIXELFX.hit(photos,0,0,false,true);
    probe.stop=true;return {xp:p.xp-before,hit:probe.hitDraw,rows:probe.rows.sort((a,b)=>a-b),orbs:probe.maxPerFrame,q:s.pixelHits?.length||0,photos:!!photos.pixelHits}
 })()`);assert(result.xp>=5);assert(result.hit>0);assert.deepEqual(result.rows,[0,32,64]);assert(result.orbs>0&&result.orbs<=32);
 assert(result.q>0&&result.q<=5);assert.equal(result.photos,false);
 console.log('Kame House file://: impacto en combate, XP recogida, tres colores, '+result.orbs+' orbes dibujados como máximo; fotosensibilidad sin chispa.');
};
