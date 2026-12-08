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
  async function roster(expected){
   await ev("document.querySelector('#start').click()");
   for(let j=0;j<2;j++){
    await ev("document.querySelector('[data-k=roster]').click()");
    assert.deepEqual(await ev("Array.from(document.querySelectorAll('#chars .card:not(.locked)'),c=>c.dataset.id).sort()"),expected);
    assert.ok(await ev("document.querySelectorAll('#chars .card.locked').length>0"));
    await ev("document.querySelector('#rBack').click()");
   }
   console.log('Plantel abierto y reabierto: '+expected.join(', '));
  }
  await call('Page.enable');
  await call('Page.addScriptToEvaluateOnNewDocument',{source:`
   window.__qa={errors:[]};
   const orig=console.error;console.error=(...args)=>{__qa.errors.push(args.map(String).join(' '));orig(...args)};

  `});
  await call('Emulation.setDeviceMetricsOverride',{width:960,height:640,deviceScaleFactor:1,mobile:false});
  await call('Page.navigate',{url:pathToFileURL(path.resolve(__dirname,'..','..','index.html')).href});await ready();
  for(const os of [false,true]){
  await call('Emulation.setEmulatedMedia',{features:[{name:'prefers-reduced-motion',value:os?'reduce':'no-preference'}]});
  await ev(`document.querySelector('#sFlash').click();AS.start('goku','kame');AS.P.need=1e7;AS.P.hp=9;AS.P.iframe=999;AS.S.spawnT=999;AS.enemies().splice(0);window.__accFlags=[];
   var nativeFill=window.__nativeFill||(window.__nativeFill=CanvasRenderingContext2D.prototype.fillRect);
   CanvasRenderingContext2D.prototype.fillRect=function(x,y,w,h){const s=this.fillStyle;const red=s.startsWith('rgba(200, 20, 30,')||s.startsWith('rgba(239, 68, 68,')||s==='#ef4444'||s==='#fb7185',white=s.startsWith('rgba(255, 255, 230,');
    if((red||white)&&w>=20&&window.__accFlags.length<50000)window.__accFlags.push([Math.round(performance.now()),s,w,h]);return nativeFill.apply(this,arguments)}
   AS.S.flash=.4;AS.S.banner={t:4,text:'¡AVISO!',sub:'Accesibilidad'};`);await wait(1950);
  const a11y=await ev(`(()=>{const a=__accFlags,p=a.filter(r=>r[1].startsWith('rgba(200, 20, 30,')),wh=a.filter(r=>r[1].startsWith('rgba(255, 255, 230,')),alpha=s=>parseFloat(s.slice(s.lastIndexOf(',')+1)),col=q=>Array.from(new Set(q.map(r=>r[1])));return {setting:document.querySelector('#sFlash').textContent,draws:a.length,pulseColors:col(p).length,redAlpha:p.length?[Math.min(...p.map(r=>alpha(r[1]))),Math.max(...p.map(r=>alpha(r[1])))]:[],whiteMax:wh.length?Math.max(...wh.map(r=>alpha(r[1]))):null,colorsSolid:col(a).filter(s=>!s.startsWith('rgba')).slice(0,8),errors:__qa.errors}})()`);console.log('A11Y',JSON.stringify(a11y));assert.equal(a11y.pulseColors,2);assert.deepEqual(a11y.redAlpha,[.125,.25]);assert(a11y.whiteMax<=(os?.35:.08));
  }
 }finally{ws?.close();proc.kill();await wait(600);try{fs.rmSync(dir,{recursive:true,force:true,maxRetries:3,retryDelay:200})}catch{console.warn('Perfil de prueba temporal: '+dir)}}
}
run().catch(e=>{console.error(e);process.exitCode=1});
