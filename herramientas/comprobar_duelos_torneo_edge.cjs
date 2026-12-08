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
  await call('Emulation.setDeviceMetricsOverride',{width:960,height:600,deviceScaleFactor:1,mobile:false});
  await call('Page.navigate',{url:pathToFileURL(path.resolve(__dirname,'..','index.html')).href});await ready();
  await ev("ACC_CFG.photosens=true;ACC_CFG.shake=0;document.querySelector('#start').click();AS.start('goku','kame');AS.enemySprite('namE');AS.enemySprite('tambourineE')");
  for(let i=0;i<80;i++){if(await ev("typeof __loop==='function'&&Boolean(AS.enemySprite('namE').pk?.Idle)&&Boolean(AS.enemySprite('tambourineE').pk?.Idle)"))break;await wait(100)}
  await ev(`for(const type of ['namE','tambourineE'])DUELOS_TORNEO.tick({type,anim:0,powT:9},0,AS.P,false,false,()=>false,()=>{})`);await wait(300);
  const media=process.argv.includes('--capturas'),out=path.join(__dirname,'_revisar/duelos');
  for(const id of ['namE','tambourineE'])for(const action of ['hit','dodge','interrupt']){
   const res=await ev(`(()=>{const id=${JSON.stringify(id)},action=${JSON.stringify(action)},take=${media}&&action==='dodge';
    AS.start('goku','kame');const p=AS.P,s=AS.S;p.sigs=[];p.moves={};p.hp=9999;s.spawnT=99999;AS.enemies().length=0;
    let now=performance.now(),tick=()=>{now+=1000/30;__loop(now)},place;
    scan:for(let y=-110;y<=110;y+=8)for(let x=-110;x<=110;x+=8){const xx=x,yy=y,dry=(x,y)=>{const a=Math.floor(x/16),b=Math.floor(y/16);return a*a+b*b*1.6<41};let ok=true;
     for(let j=0;j<=68;j+=4)if(!dry(xx-j,yy)||AS.solid(xx-j,yy,8))ok=false;for(let j=0;j<39;j+=4)if(!dry(xx,yy+j)||AS.solid(xx,yy+j,6))ok=false;if(ok){place=[xx,yy];break scan}}
    if(!place)throw Error('Sin ruta despejada para el duelo');[p.x,p.y]=place;for(let i=0;i<36;i++)tick();
    const e=AS.spawnAt(id,-68,0);e.x=p.x-68;e.y=p.y;e.hp=9999;e.maxhp=e.hp;e.powT=0;e.dueloCd=0;e.stun=0;
    const cfg=DUELOS_TORNEO.cfg[id],poses=new Set(),hitAt=[],locked=[],frames=[],orig=p.hp,origPos=[p.x,p.y];let entered=0,ended=0,lastD=null,highest=0,was=false,shots=0,hitEarly=false,cover=false,bodyDraws=0;
    const cv=document.querySelector('#game'),scale=2*Math.max(1,Math.floor(Math.round(Math.min(innerWidth,innerHeight)*devicePixelRatio/200)/2)),o=document.createElement('canvas');o.width=166*3;o.height=116*3;const ctx=o.getContext('2d');ctx.imageSmoothingEnabled=false;
    const key=type=>dispatchEvent(new KeyboardEvent(type,{code:'ArrowDown',key:'ArrowDown',bubbles:true})),draw=DUELOS_TORNEO.draw;DUELOS_TORNEO.draw=(...args)=>{const drawn=draw(...args);if(drawn&&args[1]===e)bodyDraws++;return drawn};
    try{for(let i=0;i<58;i++){
      if(action==='dodge'&&i===8)key('keydown');if(action==='dodge'&&i===19)key('keyup');
      if(action==='interrupt'&&i===11)e.stun=.38;const hp=p.hp;tick();const a=e.duelo;
      if(a){if(!was)entered++;lastD=a;poses.add(DUELOS_TORNEO.pose(id,a.t));highest=Math.max(a.z,highest);
       locked.push(id==='namE'?[a.tx,a.ty]:[a.ox,a.oy,a.ux,a.uy,a.len]);if(p.hp<hp)hitAt.push(a.t);
       if(a.t<cfg.impact&&p.hp<hp)hitEarly=true;
      }else if(was)ended++;was=!!a;shots+=AS.eshots().length;
      if(take&&i%2===0){ctx.drawImage(cv,cv.width/2-106*scale,cv.height/2-76*scale,166*scale,116*scale,0,0,o.width,o.height);const f=document.createElement('canvas');f.width=o.width;f.height=o.height;f.getContext('2d').drawImage(o,0,0);frames.push(f)}
    }}finally{key('keyup');DUELOS_TORNEO.draw=draw}
    if(take)window.__frames=frames;return {poses:[...poses],entered,ended,highest,hp:orig-p.hp,hitAt,hitEarly,locked:new Set(locked.map(JSON.stringify)).size,shots,bodyDraws,dodgeY:p.y-origPos[1],n:frames.length,errors:__errors};
   })()`);
   const brief=JSON.stringify({...res,frames:0});assert.deepEqual(res.errors,[]);assert.equal(res.entered,1,brief);assert.equal(res.ended,1,brief);
   assert.equal(res.locked,1);assert.equal(res.shots,0);assert.equal(res.hitEarly,false);assert.ok(res.bodyDraws>3,id+' solo poses fallback');
   if(action==='hit'){assert.ok(res.hp>0,brief);assert.equal(res.hitAt.length,1);assert.ok(res.hitAt[0]>=.86&&res.hitAt[0]<.95,brief)}
   else assert.equal(res.hp,0,brief);if(action==='dodge')assert.ok(res.dodgeY>=15,brief);
   if(action!=='interrupt'){assert.ok(res.poses.length>=3,brief);if(id==='namE')assert.ok(res.highest>=30,brief)}
   if(media&&action==='dodge'){const folder=path.join(out,id);fs.mkdirSync(folder,{recursive:true});for(let i=0;i<res.n;i++){const clip=await ev(`(()=>{document.querySelector('#takeFrame')?.remove();const f=__frames[${i}];f.style='position:fixed;top:0;left:0;z-index:2147483647;pointer-events:none';f.id='takeFrame';document.body.appendChild(f);return {x:0,y:0,width:f.width,height:f.height,scale:1}})()`);const png=await call('Page.captureScreenshot',{format:'png',clip,fromSurface:true});fs.writeFileSync(path.join(folder,String(i).padStart(3,'0')+'.png'),Buffer.from(png.data,'base64'))}await ev("document.querySelector('#takeFrame')?.remove();window.__frames=null")}
   console.log(id+' · '+action+' · daño '+res.hp+' · impactos '+JSON.stringify(res.hitAt)+' · poses '+res.poses+' · objetivo fijo');
  }
  // Contratos exactos: ningún daño un tick antes, borde del carril y del aterrizaje, obstáculos, KO.
  const unit=await ev(`(()=>{const D=DUELOS_TORNEO;let stat=[];
   for(const id of ['namE','tambourineE'])for(const off of [0,.01]){
    const e={type:id,x:0,y:0,anim:0,r:8,dmg:12,dueloCd:0,powT:0},p={x:64,y:0};let hits=0;
    D.tick(e,.01,p,true,false,()=>false,()=>hits++);const a=e.duelo,d=D.cfg[id];
    if(id==='namE')p.y=d.r+off;
    else{p.x=a.ox+a.ux*40-a.uy*(d.r+off);p.y=12+a.oy+a.uy*40+a.ux*(d.r+off)}
    D.tick(e,d.impact-.01,p,true,false,()=>false,()=>hits++);const before=hits;
    D.tick(e,.011,p,true,false,()=>false,()=>hits++);stat.push([id,off,before,hits]);
   }
   const e={type:'namE',x:0,y:0,anim:0,r:8,dueloCd:0},p={x:55,y:0};D.tick(e,.01,p,true,false,x=>x>20&&x<34,()=>{});const wall=!e.duelo;
   e.dueloCd=0;D.tick(e,.01,p,true,true,()=>false,()=>{});const boss=!e.duelo;
   e.dueloCd=0;D.tick(e,.01,p,true,false,()=>false,()=>{});e.dead=true;D.tick(e,.9,p,true,false,()=>false,()=>{throw Error('Daño tras KO')});return {stat,wall,boss,ko:!e.duelo}
  })()`);assert.ok(unit.wall&&unit.boss&&unit.ko);assert.deepEqual(unit.stat.map(x=>[x[2],x[3]]),[[0,1],[0,0],[0,1],[0,0]]);
  const max=await ev(`(()=>{AS.start('goku','kame');const p=AS.P;p.sigs=[];p.moves={};p.hp=99999;AS.S.spawnT=99999;AS.enemies().length=0;
    for(let i=0;i<10;i++){const e=AS.spawnAt(i&1?'namE':'tambourineE',50*Math.cos(i*.6),50*Math.sin(i*.6));e.dueloCd=0;e.powT=0}
    let max=0;for(let i=0;i<110;i++){AS.tick(1/30);max=Math.max(max,AS.enemies().filter(x=>x.duelo).length)}return max})()`);assert.equal(max,1);
  console.log('Diez élites: máximo un duelo a la vez. Trayectoria bloqueada, KO y jefe vivo cancelan; bordes de daño y fases verificados.');
 }finally{ws?.close();proc.kill();await wait(600);try{fs.rmSync(dir,{recursive:true,force:true,maxRetries:3,retryDelay:200})}catch{console.warn('Perfil de prueba temporal: '+dir)}}
}
run().catch(e=>{console.error(e);process.exitCode=1});
