/* Windows + Node 22+: prueba de usuario real por file://, con un perfil desechable de Edge. */
const {spawn}=require('node:child_process'),fs=require('node:fs'),os=require('node:os'),path=require('node:path');
const assert=require('node:assert/strict'),{pathToFileURL}=require('node:url');
const wait=ms=>new Promise(r=>setTimeout(r,ms));
async function run(){
 const dir=fs.mkdtempSync(path.join(os.tmpdir(),'dbsurvivor-plantel-'));
 const edge=path.join(process.env['ProgramFiles(x86)'],'Microsoft/Edge/Application/msedge.exe');
 const proc=spawn(edge,['--headless=new','--disable-gpu','--no-first-run','--disable-extensions','--remote-debugging-port=0','--user-data-dir='+dir,'about:blank'],{stdio:'ignore',windowsHide:true});
 let ws,seq=0;const calls=new Map();
 try{
  let port;for(let i=0;i<100&&!port;i++){await wait(150);try{port=fs.readFileSync(path.join(dir,'DevToolsActivePort'),'utf8').trim().split(/\s/)[0]}catch{}}
  assert.ok(port,'No ha arrancado Edge');
  const pages=await(await fetch('http://127.0.0.1:'+port+'/json/list')).json();
  ws=new WebSocket(pages.find(x=>x.type==='page').webSocketDebuggerUrl);
  await new Promise((ok,no)=>{ws.onopen=ok;ws.onerror=no});
  ws.onmessage=({data})=>{const m=JSON.parse(data),cb=calls.get(m.id);if(cb){calls.delete(m.id);m.error?cb[1](Error(m.error.message)):cb[0](m.result)}};
  const call=(method,params={})=>new Promise((yes,no)=>{calls.set(++seq,[yes,no]);ws.send(JSON.stringify({id:seq,method,params}))});
  const ev=async expression=>{const r=await call('Runtime.evaluate',{expression,returnByValue:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description||r.exceptionDetails.text);return r.result.value};
  async function ready(){for(let i=0;i<150;i++){await wait(200);if(await ev("typeof document.querySelector('#start')?.onclick==='function'"))return}throw Error('Juego no arranca')}
  await call('Page.enable');await call('Runtime.enable');
  await call('Page.addScriptToEvaluateOnNewDocument',{source:`const raf=requestAnimationFrame.bind(window);window.requestAnimationFrame=cb=>cb.name==='loop'?(window.__loop=cb,1):raf(cb);window.__errors=[];window.addEventListener('error',e=>__errors.push(e.message));`});
  const media=process.argv.includes('--capturas'),out=path.join(__dirname,'_revisar/proyectiles');
  for(const [width,height,photo] of [[900,600,true],[1366,900,false]]){
   await call('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:false});
   await call('Page.navigate',{url:pathToFileURL(path.resolve(__dirname,'..','index.html')).href});await ready();
   await ev(`ACC_CFG.photosens=${photo};ACC_CFG.shake=0;document.querySelector('#start').click();AS.start('goku','kame');AS.enemySprite('cuiE');`);
   for(let i=0;i<60;i++){if(await ev("typeof __loop==='function'&&Boolean(AS.enemySprite('cuiE').pk?.Idle)"))break;await wait(100)}
   // Smoke + rendimiento: 240 diseños realistas, 2 radios, 16 ángulos. El cache caliente no crea más lienzos.
   const load=await ev(`(()=>{const c=document.createElement('canvas');c.width=480;c.height=280;const g=c.getContext('2d'), kinds=['pulso','rafaga','hostil'],mk=document.createElement.bind(document);
    let alloc=0;document.createElement=(n,...x)=>{if(n==='canvas')alloc++;return mk(n,...x)};
    const step=k=>{for(let i=0;i<240;i++){const kind=kinds[i%3],a=i%16*Math.PI/8,p={r:kind==='hostil'?3:(i%2?4:6),vx:Math.cos(a),vy:Math.sin(a)};KI_COMUN.draw(g,kind,p,12+i%20*22,12+(i/20|0)*20,k,480,280,ACC_CFG.photosens)}};
    try{step(0);step(.2);const warm=alloc,st=performance.now();for(let i=0;i<20;i++)step(i%2*.2);const ms=performance.now()-st;
     const rendered=k=>{const el=mk('canvas');el.width=el.height=40;const g=el.getContext('2d');KI_COMUN.draw(g,k,{r:k==='hostil'?3:4,vx:1,vy:0},20,20,0,40,40,ACC_CFG.photosens);return Array.from(g.getImageData(0,0,40,40).data).filter((_,j)=>j%4===3).join('')};
     const states={t:0};let accepts=0;for(let i=0;i<12;i++)if(KI_COMUN.hit(states,20,20,1,0,false))accepts++;states.t=1;KI_COMUN.contacts(g,states,x=>x,y=>y,ACC_CFG.photosens);
     return {warm,total:alloc,ms,shapes:new Set(kinds.map(rendered)).size,accepts,after:KI_COMUN.hit(states,20,20,1,0,false),noSpecial:['masenko','gekiretsu','scatter','kame','finalflash'].every(x=>!KI_COMUN.player(x))};
    }finally{document.createElement=mk}})()`);
   assert.equal(load.shapes,3);assert.equal(load.accepts,10);assert.equal(load.after,true);assert.equal(load.noSpecial,true);assert.equal(load.total,load.warm);assert.equal(load.warm,photo?48:96);
   console.log(width+'x'+height+' · fotosensible '+photo+' · 240 efectos × 20 en '+load.ms.toFixed(1)+' ms · '+load.total+' entradas · 3 siluetas diferentes en alfa');
   for(const [id,kind] of [['kiblast','pulso'],['renzoku','rafaga'],['cuiE','hostil']]){
    const res=await ev(`(()=>{const id=${JSON.stringify(id)},kind=${JSON.stringify(kind)},take=${media&&photo},bad=kind==='hostil';
     AS.start('goku','kame');const p=AS.P,s=AS.S;p.sigs=[];p.moves={};p.sigU=1;p.sigTimers={};p.sigT=0;p.hp=9999;s.spawnT=99999;AS.enemies().length=0;
     let now=performance.now(),tick=()=>{now+=1000/30;__loop(now)},place;
     scan:for(let y=-72;y<=72;y+=12)for(let x=-90;x<=90;x+=12){const xx=p.x+x,yy=p.y+y;if(!AS.solid(xx,yy,7)&&!AS.solid(xx+82,yy,9)){place=[xx,yy];break scan}}
     if(!place)throw Error('Sin suelo libre');[p.x,p.y]=place;for(let i=0;i<35;i++)tick();
     const e=AS.spawnAt('cuiE',82,0);e.x=p.x+82;e.y=p.y;e.hp=9999;e.maxhp=e.hp;e.spd=0;e.shootT=bad?.15:9999;e.kx=e.ky=0;
     if(!bad){p.sigs=[id];p.sigT=.14}const target=bad?p:e,hp=target.hp;
     const seen=new Set(),radii=new Set(),origin=KI_COMUN.draw,origHit=KI_COMUN.hit;let impacts=0,lastDraw=-1;
     const cv=document.querySelector('#game'),scale=2*Math.max(1,Math.floor(Math.round(Math.min(innerWidth,innerHeight)*devicePixelRatio/200)/2)),o=document.createElement('canvas');o.width=152*3;o.height=74*3;
     const ctx=o.getContext('2d');ctx.imageSmoothingEnabled=false;const frames=[];
     KI_COMUN.draw=(g,k,b,...args)=>{if(k===kind){seen.add(b);radii.add(b.r);lastDraw=i}return origin(g,k,b,...args)};
     KI_COMUN.hit=(s,x,y,vx,vy,enemy)=>{if(enemy===bad)impacts++;return origHit(s,x,y,vx,vy,enemy)};
     let i=0;try{for(;i<50;i++){tick();if(take&&i%2===0){ctx.drawImage(cv,cv.width/2-35*scale,cv.height/2-46*scale,152*scale,74*scale,0,0,o.width,o.height);frames.push(o.toDataURL('image/png').split(',')[1])}}}
     finally{KI_COMUN.draw=origin;KI_COMUN.hit=origHit}
     return {shots:seen.size,radii:[...radii],damage:hp-target.hp,impacts,frames,err:__errors,lastDraw};
    })()`);
    assert.deepEqual(res.err,[]);assert.ok(res.shots>=1,id+' no dibujado: '+JSON.stringify({...res,frames:0}));assert.deepEqual(res.radii,[kind==='hostil'?3:4]);assert.ok(res.damage>0,id+' sin colisión: '+JSON.stringify({...res,frames:0}));if(kind==='hostil'||photo)assert.ok(res.impacts>0,id+' sin contacto local');
    if(media&&photo){const dest=path.join(out,kind);fs.mkdirSync(dest,{recursive:true});res.frames.forEach((f,i)=>fs.writeFileSync(path.join(dest,String(i).padStart(3,'0')+'.png'),Buffer.from(f,'base64')))}
    console.log(id+' · '+res.shots+' proyectiles renderizados · radio '+res.radii+' · daño '+res.damage+' · contactos locales '+res.impacts);
   }
  }
 }finally{ws?.close();proc.kill();await wait(600);try{fs.rmSync(dir,{recursive:true,force:true,maxRetries:3,retryDelay:200})}catch{console.warn('Perfil de prueba temporal: '+dir)}}
}
run().catch(e=>{console.error(e);process.exitCode=1});
