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
  await call('Page.navigate',{url:pathToFileURL(path.resolve(__dirname,'..','index.html')).href});
  await ready();await roster(['goku']);
  const legacy={owned:{goku:2,vegeta:4,piccolo:1},sel:'vegeta',tickets:1,zeni:1200,daily:new Date().toISOString().slice(0,10)};
  await ev("localStorage.setItem('animesurvivor-save',"+JSON.stringify(JSON.stringify(legacy))+")");
  await call('Page.reload');await wait(800);await ready();await roster(['goku','piccolo','vegeta']);
  const saved=await ev("JSON.parse(localStorage.getItem('animesurvivor-save'))");
  for(const key of Object.keys(legacy))assert.deepEqual(saved[key],legacy[key],key);
  if(process.argv.includes('--retrato'))await require('./pruebas/retrato_hud_edge.cjs')(ev,call);
  if(process.argv.includes('--decisiones'))await require('./pruebas/decisiones_edge.cjs')(ev,call);
  if(process.argv.includes('--pixelfx'))await require('./pruebas/pixelfx_edge.cjs')(ev);
  if(process.argv.includes('--supervivencia'))await require('./pruebas/supervivencia_edge.cjs')(ev);
  console.log('Partida antigua: conserva copias, seleccion, saldo y fecha de recompensa.');
 }finally{ws?.close();proc.kill();await wait(600);try{fs.rmSync(dir,{recursive:true,force:true,maxRetries:3,retryDelay:200})}catch{console.warn('Perfil de prueba temporal: '+dir)}}
}
run().catch(e=>{console.error(e);process.exitCode=1});
