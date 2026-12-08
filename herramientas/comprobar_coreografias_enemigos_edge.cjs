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
  await call('Page.addScriptToEvaluateOnNewDocument',{source:`try{localStorage.setItem('animesurvivor-accessibility-v1',JSON.stringify({photosens:true,shake:0}))}catch{};window.__err=[];const err=console.error;console.error=(...args)=>{window.__err.push(args.map(x=>String(x)).join(' '));err(...args)};const raf=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=(cb)=>cb.name==='loop'?(window.__loop=cb,1):raf(cb);`});
  await call('Emulation.setDeviceMetricsOverride',{width:900,height:600,deviceScaleFactor:1,mobile:false});
  await call('Page.navigate',{url:pathToFileURL(path.resolve(__dirname,'..','index.html')).href});
  await ready();await ev("document.querySelector('#start').click();AS.start('goku','kame')");
  for(let i=0;i<100;i++){if(await ev("typeof __loop==='function'&&Boolean(AS.enemySprite('raditz').pk?.Beam)"))break;await wait(100)}
  assert(await ev("typeof __loop==='function'&&Boolean(AS.enemySprite('raditz').pk?.Beam)"),'No cargó el pack o el bucle real');
  await require('./pruebas/cui_namek_edge.cjs')(ev,wait,call);if(process.argv.includes('--solo-cui'))return;
  const out=path.join(__dirname,'_revisar/enemigos/combate');
  const media=process.argv.includes('--capturas');if(media)fs.mkdirSync(out,{recursive:true});
  for(const [id,clip,expected] of [['saiba','Acido',1],['saibaB','Acido',1],['saibaX','Sacrificio',0],['soldier','Disparo',1],['soldierE','Rafaga',2],['raditz','Domingo',2],['raditzE','Domingo',2],['raditzssjE','Domingo',2]]){
   const result=await ev(`(()=>{
    const id=${JSON.stringify(id)},m=${media},clip=${JSON.stringify(clip)};AS.start('goku','kame');
    const p=AS.P,s=AS.S;p.sigs=[];p.moves={};p.hp=9999;s.spawnT=99999;AS.enemies().length=0;
    let Now=performance.now(),time=()=>{Now+=1000/30;__loop(Now)};
    const r=id==='saibaX'?22:clip==='Domingo'?58:85, boss=id==='raditz';let place;
    search:for(let a=-120;a<=120;a+=12)for(let b=-110;b<=110;b+=12){
     const x=p.x+a,y=p.y+b;if(!AS.solid(x,y,8)&&!AS.solid(x-r,y,boss?15:9)){place=[x,y];break search}
    }
    if(!place)throw Error('No hay suelo libre');
    [p.x,p.y]=place;for(let i=0;i<45;i++)time();
    const e=AS.spawnAt(id,-r,0);e.x=p.x-r;e.y=p.y;e.hp=9999;e.maxhp=e.hp;e.powT=0;e.choreoCd=0;
    if(!e.spr.pk?.Idle||!e.spr.pk?.Cast)throw Error('El pack no cargó: '+id);
    const sent=new Set(),poses=new Set(),shots=new Set(),frames=[],fx=[],dirs=[];
    const canvas=document.querySelector('#game'),scale=2*Math.max(1,Math.floor(Math.round(Math.min(innerWidth,innerHeight)*devicePixelRatio/200)/2));
    const o=document.createElement('canvas');o.width=148*3;o.height=98*3;
    const c=o.getContext('2d');c.imageSmoothingEnabled=false;
    const n=id==='saibaX'?35:id==='raditz'||id==='raditzE'?49:39;
    for(let i=0;i<n;i++){
     time();const script=e.choreo?KAME_ENEMIGOS.defs[e.choreo.key]:null,pose=KAME_ENEMIGOS.pose(e);
     if(pose){const use=KAME_ENEMIGOS.poseBase(e.spr.pk,pose);if(!use||!use[0].R[use[1]])throw Error('Pose de base no cargada');poses.add(Object.entries(e.spr.pk).find(([_,a])=>a===use[0])[0]+':'+use[1])}
     for(const b of AS.eshots())if(!shots.has(b)){shots.add(b);dirs.push([b.vx,b.vy]);if(script&&e.choreo.t+1e-8<script.warn)throw Error('Disparo antes del aviso')}
     if(m&&i%2===0){const xx=canvas.width/2-114*scale, yy=canvas.height/2-46*scale;
      c.drawImage(canvas,xx,yy,148*scale,98*scale,0,0,o.width,o.height);
      frames.push(o.toDataURL('image/png').split(',')[1])}
     if(e.fuse!==undefined&&!e.dead)fx.push(e.flash);
    }
    return {poses:[...poses],count:shots.size,dead:e.dead||false,dirs,flash:fx.some(x=>x>0),photosens:JSON.parse(localStorage.getItem('animesurvivor-accessibility-v1')).photosens,err:__err,frames}
   })()`);
   assert.equal(result.photosens,true);assert.deepEqual(result.err,[]);assert.ok(result.poses.length>=3, id+' poses '+result.poses);
   assert.equal(result.count,expected,id+' número de disparos');if(id==='saibaX'){assert.equal(result.dead,true);assert.equal(result.flash,false)}else if(clip==='Domingo')assert.ok(result.dirs[0][0]*result.dirs[1][0]<0,'Raditz no separa las ondas');else assert.ok(result.dirs.every(d=>d[0]>0),id+' no respeta la dirección');
   if(media&&!['saibaB','raditzE','raditzssjE'].includes(id)){const d=path.join(out,clip);fs.mkdirSync(d,{recursive:true});result.frames.forEach((f,i)=>fs.writeFileSync(path.join(d,String(i).padStart(2,'0')+'.png'),Buffer.from(f,'base64')))}
   console.log(id+' · '+result.poses.length+' poses · '+result.count+' disparos · capturado en index.html');
  }
  for(const [dist,hit] of [[35,true],[37,false]]){
   const hp=await ev(`(()=>{AS.start('goku','kame');const p=AS.P;p.sigs=[];p.moves={};p.iframe=0;AS.S.spawnT=99999;const e=AS.spawnAt('saibaX',0,0);let found=false;
    for(let i=0;i<60&&!found;i++){const x=p.x+(i%10-5)*20,y=p.y+(Math.floor(i/10)-3)*20;
    if(!AS.solid(x,y,6)&&!AS.solid(x+${dist},y,6)){p.x=x;p.y=y;e.x=x+${dist};e.y=y;found=true}}
    if(!found)throw Error('Sin par de puntos despejados');const initial=p.hp;e.fuse=.01;AS.tick(1/30);return initial-p.hp})()`);assert.equal(hp>0,hit,'Límite de explosión: '+dist);
  }
  console.log('Autodestrucción en partida: a 35 unidades alcanza; a 37 ya no.');
 }finally{ws?.close();proc.kill();await wait(600);try{fs.rmSync(dir,{recursive:true,force:true,maxRetries:3,retryDelay:200})}catch{console.warn('Perfil de prueba temporal: '+dir)}}
}
run().catch(e=>{console.error(e);process.exitCode=1});
