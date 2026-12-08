/* QA del file:// que abre el jugador. Windows, Node 22+, Edge instalado; perfil de prueba aislado. */
'use strict';
const fs=require('node:fs'),path=require('node:path'),os=require('node:os'),{spawn}=require('node:child_process'),{pathToFileURL}=require('node:url'),assert=require('node:assert/strict');
const wait=t=>new Promise(r=>setTimeout(r,t)); const out=process.env.DBSURVIVOR_MAPA_QA;
async function run(){
 const dir=fs.mkdtempSync(path.join(os.tmpdir(),'dbsurvivor-mapas-'));
 const exe=path.join(process.env['ProgramFiles(x86)'],'Microsoft/Edge/Application/msedge.exe');
 const proc=spawn(exe,['--headless=new','--disable-gpu','--no-first-run','--disable-extensions','--remote-debugging-port=0','--user-data-dir='+dir,'about:blank'],{stdio:'ignore',windowsHide:true});
 let ws;try{
 let port;for(let i=0;i<120&&!port;i++){await wait(150);try{port=fs.readFileSync(path.join(dir,'DevToolsActivePort'),'utf8').trim().split(/\s/)[0]}catch{}}
 assert.ok(port,'No arrancó Edge');const page=(await(await fetch('http://127.0.0.1:'+port+'/json/list')).json()).find(p=>p.type==='page');
 ws=new WebSocket(page.webSocketDebuggerUrl);await new Promise((ok,no)=>{ws.onopen=ok;ws.onerror=no});
 const calls=new Map(),errors=[];let seq=0;ws.onmessage=({data})=>{const m=JSON.parse(data),cb=calls.get(m.id);if(cb){calls.delete(m.id);m.error?cb[1](Error(m.error.message)):cb[0](m.result)}if(m.method==='Runtime.exceptionThrown')errors.push(m.params.exceptionDetails.exception?.description||m.params.exceptionDetails.text)};
 const call=(method,params={})=>new Promise((yes,no)=>{calls.set(++seq,[yes,no]);ws.send(JSON.stringify({id:seq,method,params}))});
 const ev=async expression=>{const r=await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description||r.exceptionDetails.text);return r.result.value};
 await call('Page.enable');await call('Runtime.enable');
 await call('Emulation.setDeviceMetricsOverride',{width:900,height:640,deviceScaleFactor:1,mobile:false});
 await call('Page.addScriptToEvaluateOnNewDocument',{source:`
   window.__callbacks=[];window.requestAnimationFrame=(fn)=>{__callbacks.push(fn);return __callbacks.length};window.__step=()=>{window.__clock=(window.__clock||performance.now())+1000/60;__callbacks.splice(0).forEach(f=>f(__clock))};
   Object.defineProperty(window,'RUTAS_MAPA',{get(){return window.__api},set(api){const fn=api.install;api.install=d=>{window.__world=d;fn(d)};window.__api=api}});
 `});
 await call('Page.navigate',{url:pathToFileURL(path.resolve(__dirname,'..','index.html')).href});
 for(let i=0;i<150;i++){await wait(150);if(await ev("!!window.AS&&!!window.__callbacks.length"))break}
 assert.ok(await ev("!!window.AS&&!!window.__callbacks.length"));
 await ev("document.querySelector('#start').click();document.querySelector('[data-k=play]').click()");
 const maps=await ev("[...document.querySelectorAll('#mapCards [data-map]')].map(e=>e.dataset.map)");
 assert.equal(maps.length,24);assert.equal(new Set(maps).size,24);assert.equal(maps[0],'kame');assert.equal(maps[1],'paoz');
 assert.deepEqual(await ev("Object.keys(RUTAS_MAPA.weather).sort()"),[...maps].sort());
 const rows=[];if(out)fs.mkdirSync(out,{recursive:true});
 if(process.argv.includes('--namek')){const cap=out&&(async n=>{const {data}=await call('Page.captureScreenshot',{format:'png',fromSurface:true});fs.writeFileSync(path.join(out,n+'.png'),Buffer.from(data,'base64'))});const ver=await require('./pruebas/namek_aldea_edge.cjs')(ev,cap);assert.deepEqual(errors,[]);console.log(JSON.stringify(ver));return}
 for(const id of maps){
  const row=await ev(`(()=>{const id=${JSON.stringify(id)},w=__world.WORLD[id];document.querySelector('[data-map="'+id+'"]').click();AS.P.iframe=1e6;AS.P.need=1e7;__step();__step();
    const counts={},keys=new Map(Object.entries(__world.DECOR).map(([k,v])=>[v,k]));let wet=0,solid=0;
    for(let y=-22;y<=22;y++)for(let x=-22;x<=22;x++){if(w.wet?.(x,y))wet++;if(w.special(x,y))continue;const d=w.decor(x,y,__world.h2(x,y,3));if(!d)continue;const k=keys.get(d);if(!k)throw Error('Decoración sin identificar: '+id);counts[k]=(counts[k]||0)+1;const hit=AS.obstacle(x,y);if(hit){solid++;if(!AS.solid(hit.x,hit.y,0))throw Error('Colisión discordante '+id)}}
    return {id,state:AS.state,actual:AS.S.map,wet,solid,decor:Object.keys(counts).join(',')};
  })()`);assert.equal(row.state,'play',id);assert.equal(row.actual,id);rows.push(row);
 }
 const route=await ev(`(()=>{const failures=[],result=[];const routes={
 kame:[[[0,0],[4.3,1.25],[12.25,7],[11.3,9.25],[3.6,9],[.5,4.2],[0,0]],[[0,0],[-4.7,1.8],[-12.6,3.5]]],
 paoz:[[[-10,-1.7],[-6,-3.15],[2,-1.15],[10,1.1],[10,21],[3.5,21.6],[-7.7,13],[-10,8],[-10,-1.7]]]};
 for(const [id,chains] of Object.entries(routes)){AS.start('goku',id);const w=__world.WORLD[id];for(const chain of chains){const o={x:chain[0][0]*16,y:chain[0][1]*16};let samples=0;for(let j=1;j<chain.length;j++){
  const [a,b]=chain[j-1],[c,d]=chain[j],n=Math.ceil(Math.hypot(c-a,d-b)*8);
  for(let i=1;i<=n;i++){const x=(a+(c-a)*i/n)*16,y=(b+(d-b)*i/n)*16;if(w.wet(Math.floor(x/16),Math.floor(y/16)))failures.push(id+' agua '+(x/16).toFixed(1)+','+(y/16).toFixed(1));
   AS.move(o,x-o.x,y-o.y,5);if(Math.hypot(x-o.x,y-o.y)>1)failures.push(id+' atasco '+(x/16).toFixed(1)+','+(y/16).toFixed(1));samples++}}
 result.push({id,samples})}
 }
 AS.start('goku','kame');const house=AS.obstacle(0,-5),turtle=AS.obstacle(3,2);AS.start('goku','paoz');const home=AS.obstacle(2,-4);
 const pw=__world.WORLD.paoz;return {result,failures:failures.slice(0,8),house:!!house,turtle:!!turtle,home:!!home,water:pw.wet(0,10),eastDry:!pw.wet(10,17),westDry:!pw.wet(-10,3)};
 })()`);assert.equal(route.house&&route.turtle&&route.home&&route.water&&route.eastDry&&route.westDry,true);assert.deepEqual(route.failures,[]);
 const stress=[];for(const [id,tx,ty] of [['kame',0,0],['paoz',10,16]]){
   const perf=await ev(`(()=>{AS.start('goku','${id}');AS.P.x=${tx}*16;AS.P.y=${ty}*16;AS.P.iframe=0;AS.P.need=1e7;AS.S.spawnT=999;window.__clock=performance.now();for(let i=0;i<32;i++)__step();return 1})()`);
   if(out){const {data:png}=await call('Page.captureScreenshot',{format:'png',fromSurface:true});fs.writeFileSync(path.join(out,id+'.png'),Buffer.from(png,'base64'))}
   const timings=await ev(`(()=>{AS.S.spawnT=999;for(let i=0;i<110;i++){let a=i*2.39996;let e=AS.spawnAt('saiba',Math.cos(a)*(65+i%41),Math.sin(a)*(58+i%39));e.hp=e.maxhp=1e5;e.dmg=0}for(let i=0;i<12;i++)__step();
    const ms=[];for(let i=0;i<65;i++){const t=performance.now();__step();ms.push(performance.now()-t)}ms.sort((a,b)=>a-b);return {id:'${id}',state:AS.state,enemies:AS.enemies().filter(x=>!x.dead).length,p50:ms[32],p95:ms[61],finite:Number.isFinite(AS.P.x+AS.P.y)}})()`);
   assert.equal(timings.state,'play');assert.ok(timings.enemies>=100);assert.ok(timings.finite);stress.push(timings);
 }
 const tournament=await require('./pruebas/budokai_edge.cjs')(ev,out&& (async name=>{const {data}=await call('Page.captureScreenshot',{format:'png',fromSurface:true});fs.writeFileSync(path.join(out,name+'.png'),Buffer.from(data,'base64'))}));
 const travel=await require('./pruebas/redribbon_y_travesia_edge.cjs')(ev,maps,out&&(async name=>{const {data}=await call('Page.captureScreenshot',{format:'png',fromSurface:true});fs.writeFileSync(path.join(out,name+'.png'),Buffer.from(data,'base64'))}));
 const feet=await require('./pruebas/huellas_escenario_edge.cjs')(ev,call,out&&(async name=>{const {data}=await call('Page.captureScreenshot',{format:'png',fromSurface:true});fs.writeFileSync(path.join(out,name+'.png'),Buffer.from(data,'base64'))}));for(const q of travel.matrix){assert.ok(!q.spawnSolid&&!q.after,q.id+' inició solapado')}
 assert.deepEqual(errors,[]);const report={maps:rows,routes:route.result,stress,tournament,travel,feet};
 if(out)fs.writeFileSync(path.join(out,'mapas.json'),JSON.stringify(report,null,2));
 console.log(JSON.stringify(report));
 }finally{ws?.close();proc.kill();await wait(800);try{fs.rmSync(dir,{recursive:true,force:true,maxRetries:3,retryDelay:200})}catch{console.warn('Perfil temporal '+dir)}}
}
run().catch(e=>{console.error(e);process.exitCode=1});
