/* Windows + Node 22+: prueba de usuario real por file://, con un perfil desechable de Edge. */

const {spawn}=require('node:child_process'),fs=require('node:fs'),os=require('node:os'),path=require('node:path');

const assert=require('node:assert/strict'),{pathToFileURL}=require('node:url');

const wait=ms=>new Promise(r=>setTimeout(r,ms));

async function run(){

 const dir=fs.mkdtempSync(path.join(os.tmpdir(),'dbsurvivor-tarjetas-'));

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

  await call('Page.navigate',{url:pathToFileURL(path.resolve(__dirname,'../..','index.html')).href});await ready();
 const fichas=await ev(`(()=>{document.querySelector('#start').click();document.querySelector('[data-k=play]').click();return [...document.querySelectorAll('[data-map]')].map(e=>[e.dataset.map,e.querySelector('.bosses')?.textContent?.split(' · ')||[]])})()`);assert.equal(fichas.length,24);assert(fichas.every(([,j])=>j.length===5));const nombres=fichas.find(([id])=>id==='kame')[1];assert.deepEqual(nombres,['RADITZ','TURLES','FREEZER 2ª FORMA','ANDROIDE 16','CELL PERFECTO']);
 const data=await ev(`(()=>{const a=AS,s0=a.loadSave(),initial={owned:{...s0.owned},clear:{...s0.clear},runs:s0.st.runs||0};a.start('goku','kame');const rec=[];
 for(let i=0;i<5;i++){a.S.t=(i+1)*180-.01;a.tick(.04);const e=a.S.boss;if(!e||!e.boss)throw Error('Falta el jefe '+i);
 const id=e.type,final=!!e.final,p=a.P;p.iframe=1e5;p.need=1e8;e.x=p.x+12;e.y=p.y;e.hp=1;e.spd=0;e.dmg=0;e.powT=0;
 let card=null;for(let j=0;j<800;j++){const cofre=a.pickups().find(k=>k.k==='chest'&&k.bossReward);if(cofre&&a.state==='play'){p.x=cofre.x;p.y=cofre.y}if(a.state==='levelup'){const b=document.querySelector('#ups button');card=b?.innerText;b?.click();}else a.tick(.1);
 if(a.state==='end'||(a.S.bossKills>=i+1&&a.state==='play'&&!a.S.mastery&&card))break}
 rec.push({id,final,card:!!card,kills:a.S.bossKills,state:a.state})}
 const s=a.loadSave();return {initial,rec,after:{wins:s.st.wins,runs:s.st.runs,clear:s.clear,owned:s.owned,zeni:s.zeni},end:document.querySelector('#endTitle').textContent,unl:!!a.S.unl};})()`);
 assert.equal(data.initial.runs,0);assert.deepEqual(data.initial.owned,{goku:1});assert.deepEqual(data.rec.map(q=>q.id),['raditz','turles','freeza2B','a16B','cell']);assert.deepEqual(data.rec.map(q=>q.kills),[1,2,3,4,5]);assert.deepEqual(data.rec.map(q=>q.final),[false,false,false,false,true]);assert(data.rec.every(q=>q.card));assert.equal(data.after.wins,1);assert.equal(data.after.runs,1);assert.equal(data.after.clear.kame,0);assert(data.unl);assert.equal(data.rec[4].state,'end');
 const infinito=await ev(`(()=>{const a=AS,boton=[...document.querySelectorAll('#endBtns button')].find(b=>b.textContent.includes('INFINITO'));boton.click();const rand=Math.random;try{Math.random=()=>.99999;a.S.t=a.S.nextEndless;for(let i=0;i<100&&!a.S.boss;i++){if(a.state==='levelup')a.pick(0);else a.tick(.1)};return {infinito:a.S.endless,jefe:a.S.boss?.type,final:!!a.S.boss?.final};}finally{Math.random=rand}})()`);assert.equal(infinito.infinito,true);assert.equal(infinito.final,false);assert.equal(infinito.jefe,'golden');console.log('Tarjetas: 24/24; infinito preparado',infinito);
 await call('Page.reload');await wait(400);await ready();const restored=await ev('(()=>{const s=AS.loadSave();return {wins:s.st.wins,runs:s.st.runs,clear:s.clear,owned:s.owned,zeni:s.zeni}})()');assert.deepEqual(restored,data.after);
 console.log('PREPARADO, NO PARTIDA NATURAL',JSON.stringify(data));
 }finally{ws?.close();proc.kill();await wait(600);try{fs.rmSync(dir,{recursive:true,force:true,maxRetries:3,retryDelay:200})}catch{console.warn('Perfil de prueba temporal: '+dir)}}

}

run().catch(e=>{console.error(e);process.exitCode=1});
