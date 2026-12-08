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
  await call('Page.enable');await call('Page.addScriptToEvaluateOnNewDocument',{source:"window.__hudTexts=new Set();const ft=CanvasRenderingContext2D.prototype.fillText;CanvasRenderingContext2D.prototype.fillText=function(t,...a){__hudTexts.add(t);return ft.call(this,t,...a)}"});await call('Emulation.setDeviceMetricsOverride',{width:960,height:640,deviceScaleFactor:1,mobile:false});
  await call('Page.navigate',{url:pathToFileURL(path.resolve(__dirname,'..','..','index.html')).href});await ready();
  const out=process.env.QA_HUD_DIR; if(out)fs.mkdirSync(out,{recursive:true});
  for(const [w,h,touch] of [[960,640,false],[390,844,true],[844,390,true],[320,568,true]]){
   await call('Emulation.setTouchEmulationEnabled',{enabled:touch});await call('Emulation.setDeviceMetricsOverride',{width:w,height:h,deviceScaleFactor:1,mobile:touch});
   await ev("localStorage.removeItem('animesurvivor-accessibility-v1')");await call('Page.reload');await wait(250);await ready();await ev(`AS.start('goku','kame');const p=AS.P,s=AS.S;s.t=149;s.ringIdx=2;s.waveIdx=1;s.minute=2;s.balls=3;s.zeni=80;s.kills=147;s.spawnT=999;p.xp=4;p.lvl=8;p.sigU=3;p.hp=92;p.iframe=1e5;AS.enemies().splice(0);for(let n=0;n<14;n++){const a=n*2.39;let e=AS.spawnAt('soldier',Math.cos(a)*84,Math.sin(a)*84);e.hp=e.maxhp=1e4} `);await wait(320);
   const name=w+'x'+h;if(out){const data=(await call('Page.captureScreenshot',{format:'png'})).data;fs.writeFileSync(path.join(out,name+'.png'),Buffer.from(data,'base64'))}
   await ev("AS.P.sigU=6;AS.P.sigT=99;AS.S.banner={t:3,text:'RECOMPENSA DE LA OLEADA',sub:'Recoge la experiencia cercana y prepara la siguiente técnica'}");await wait(140);
   const fields=await ev(`(()=>{const q=document.querySelector('#bPause').getBoundingClientRect(),r=AS.P.barR,sc=2*Math.max(1,Math.floor(Math.round(Math.min(innerWidth,innerHeight)/200)/2));return {texts:[...__hudTexts],targets:r.map(b=>b.map(v=>v*sc)),pause:[q.x,q.y,q.width,q.height],width:innerWidth,height:innerHeight}})()`);
   assert(fields.texts.some(v=>v.startsWith('EXP '))&&fields.texts.some(v=>v.startsWith('JEFE '))&&fields.texts.some(v=>v.startsWith('AUTO ')),name+' etiquetas HUD');assert.equal(fields.targets.length,6);
   for(const [x,y,ww,hh] of fields.targets){assert(x>=0&&y>=0&&x+ww<=w&&y+hh<=h,name+' casilla fuera');if(touch)assert(ww>=44&&hh>=44,name+' área táctil '+ww);const [px,py,pw,ph]=fields.pause;assert(x+ww<=px||x>=px+pw||y+hh<=py||y>=py+ph,name+' solapa pausa')}
   for(const i of [0,5]){const [x,y,ww,hh]=fields.targets[i];await call('Input.dispatchMouseEvent',{type:'mousePressed',x:x+ww/2,y:y+hh/2,button:'left',clickCount:1});await call('Input.dispatchMouseEvent',{type:'mouseReleased',x:x+ww/2,y:y+hh/2,button:'left',clickCount:1});assert.equal(await ev('AS.P.sel'),i,name+' selección en combate')}
   const key=async(k,code,num,shift=false)=>{for(const type of ['keyDown','keyUp'])await call('Input.dispatchKeyEvent',{type,key:k,code,windowsVirtualKeyCode:num,modifiers:shift?8:0,...(k==='Enter'&&type==='keyDown'?{text:'\r',unmodifiedText:'\r'}:{})})};
   await ev("document.querySelector('#bMute').focus()");await key('Tab','Tab',9);assert.equal(await ev('document.activeElement.id'),'bPause');await key('Enter','Enter',13);await wait(80);
   assert.equal(await ev('document.activeElement.id'),'bResume');assert.match(await ev("document.querySelector('#pRun').textContent"),/EXP.*KO.*zeni/);
   await key('Tab','Tab',9);assert.equal(await ev('document.activeElement.id'),'bQuit');await key('Tab','Tab',9);assert.equal(await ev('document.activeElement.id'),'bResume');await key('Escape','Escape',27);assert.equal(await ev('AS.state'),'play');assert.equal(await ev('document.activeElement.id'),'bPause');
   await ev("for(const id of ['sContrast','sFlash']){const b=document.getElementById(id);if(b.getAttribute('aria-pressed')!=='true')b.click()}");assert.deepEqual(await ev("[document.querySelector('#sContrast').getAttribute('aria-pressed'),document.querySelector('#sFlash').getAttribute('aria-pressed')]"),['true','true']);
   await ev("AS.S.t=40;AS.S.waveIdx=0;AS.S.bossIdx=0;__hudTexts.clear()");await wait(100);assert(await ev("[...__hudTexts].some(t=>t.startsWith('OLA '))"),name+' siguiente oleada');
   console.log(name,'6 técnicas alcanzables; tamaño',fields.targets[0][2],'; mando y foco ida/vuelta; tiempo, EXP y jefe visibles.');

  }
 }finally{ws?.close();proc.kill();await wait(600);try{fs.rmSync(dir,{recursive:true,force:true,maxRetries:3,retryDelay:200})}catch{console.warn('Perfil de prueba temporal: '+dir)}}
}
run().catch(e=>{console.error(e);process.exitCode=1});
