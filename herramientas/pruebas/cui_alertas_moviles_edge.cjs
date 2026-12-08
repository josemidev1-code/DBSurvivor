// Encuentros controlados en el index real; la opción CUI_REPORTE solo guarda las capturas.
const assert=require('node:assert/strict');
module.exports=async function pantallaCui(ev,wait,call){
 const css=process.env.CUI_REPORTE;const fs=require('node:fs'),path=require('node:path');
 for(const [w,h] of [[760,390],[320,568]]){
  await call('Emulation.setDeviceMetricsOverride',{width:w,height:h,deviceScaleFactor:1,mobile:false});
  await ev("dispatchEvent(new Event('resize'));AS.start('goku','namek');AS.enemySprite('cuiE')");
  for(let i=0;i<80;i++){if(await ev("!!AS.enemySprite('cuiE').pk?.Cast"))break;await wait(80)}
  for(const scene of ['centro','pareja','borde']){
   const r=await ev(`(()=>{const scene=${JSON.stringify(scene)};AS.start('goku','namek');const p=AS.P,s=AS.S;p.sigs=[];p.moves={};s.spawnT=99999;s.banner=null;AS.enemies().length=0;
    const VW=innerWidth/2,VH=innerHeight/2,wide=innerWidth>innerHeight,OFF=scene==='borde'?[[12,38-(VH/2+10)]]:scene==='pareja'?(wide?[[-82,10],[-67,22]]:[[24,64],[37,75]]):(wide?[[-74,6]]:[[28,56]]);
    outer:for(let y=-166;y<200;y+=8)for(let x=-100;x<160;x+=8){if(!AS.solid(x,y,6)&&OFF.every(([a,b])=>!AS.solid(x+a,y+b,9))){p.x=x;p.y=y;break outer}}
    let now=performance.now();for(let i=0;i<48;i++){now+=1000/30;__loop(now)}s.banner=null;const E=OFF.map(([dx,dy])=>{const e=AS.spawnAt('cuiE',dx,dy);e.x=p.x+dx;e.y=p.y+dy;e.spd=0;e.powT=e.choreoCd=0;e.shootT=2;return e});
    const old=KAME_ENEMIGOS.guide,recs=[];let tick=0;
    KAME_ENEMIGOS.guide=(g,e,x,y,...opt)=>{if(!E.includes(e))return old(g,e,x,y,...opt);
     const o={i:E.indexOf(e),tick,x,y,body:e.dh??e.h,marks:[],line:[],speech:[]},img=g.drawImage,rect=g.fillRect;
     g.drawImage=function(c,xx,yy,...a){if(c.width===37&&c.height===12)o.speech.push([xx,yy,37,12]);return img.call(this,c,xx,yy,...a)};
     g.fillRect=function(xx,yy,ww,hh){if(g.fillStyle==='#ffdc9e')o.marks.push([xx,yy,ww,hh]);if(g.fillStyle==='#ffb173')o.line.push([xx,yy,ww,hh]);return rect.call(this,xx,yy,ww,hh)};
     try{return old(g,e,x,y,...opt)}finally{g.drawImage=img;g.fillRect=rect;recs.push(o)}
    };
    try{for(tick=0;tick<6;tick++){now+=1000/30;__loop(now)}}finally{KAME_ENEMIGOS.guide=old}
    const frame=recs.filter(o=>o.tick===5),inter=(a,b)=>a[0]<b[0]+b[2]&&a[0]+a[2]>b[0]&&a[1]<b[1]+b[3]&&a[1]+a[3]>b[1];
    let duplicate=false,occlude=false,cut=false;for(const e of frame)for(const box of e.speech){if(box[0]<0||box[1]<0||box[0]+box[2]>VW||box[1]+box[3]>VH)cut=true;
     for(const a of frame){if(e.i!==a.i&&a.speech.some(b=>inter(box,b)))duplicate=true;if([...a.line,...a.marks].some(b=>inter(box,b)))occlude=true}}
    return {scene,VW,VH,actors:frame.length,active:E.map(e=>e.choreo?.key),speeches:frame.flatMap(e=>e.speech).length,marks:frame.map(e=>e.marks.length),lines:frame.map(e=>e.line.length),occupied:occlude,cut,duplicate,rects:frame.map(e=>({i:e.i,x:e.x,y:e.y,body:e.body,speech:e.speech})),dist:E.map(e=>Math.hypot(e.x-p.x,e.y-p.y)),error:window.__err.filter(x=>!String(x).includes('favicon'))}
   })()`);
   if(css){fs.mkdirSync(css,{recursive:true});const snap=await call('Page.captureScreenshot',{format:'png',fromSurface:true});fs.writeFileSync(path.join(css,[w,h,scene].join('-')+'.png'),Buffer.from(snap.data,'base64'))}
   console.log(JSON.stringify({w,h,...r}));assert.equal(r.actors,scene==='pareja'?2:1);assert(r.active.every(k=>k==='fintaCui'));assert(r.marks.every(n=>n===3)&&r.lines.every(n=>n>=10));if(scene==='centro')assert.equal(r.speeches,1);
   {assert.deepEqual(r.error,[]);assert.equal(r.occupied,false);assert.equal(r.cut,false);assert.equal(r.duplicate,false);if(scene==='pareja')assert.equal(r.speeches,1);if(scene==='borde')assert.equal(r.speeches,0)}
  }
 }
};
