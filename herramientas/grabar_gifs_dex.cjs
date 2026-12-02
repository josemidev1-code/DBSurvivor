// Graba GIF de cada técnica y transformación con el juego real para la Dex.
// Uso: python -m http.server 8765 (en la raíz) y luego: node herramientas/grabar_gifs_dex.cjs goku vegeta ...
// Deja PNG temporales en herramientas/_gifs_tmp/<id>/<clip>/ y un manifiesto; generar_gifs_dex.py los convierte en GIF.
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const RAIZ=path.join(__dirname,'..'),TMP=path.join(__dirname,'_gifs_tmp');
const CLIP={x:380,y:180,width:320,height:160},FPS=15;
async function grabar(p,dir,seg){fs.mkdirSync(dir,{recursive:true});const n=Math.round(seg*FPS);const t0=Date.now();
  for(let i=0;i<n;i++){await p.screenshot({path:path.join(dir,String(i).padStart(3,'0')+'.png'),clip:CLIP});
    const w=t0+(i+1)*1000/FPS-Date.now();if(w>0)await p.waitForTimeout(w)}}
async function preparar(p,hid){
  await p.evaluate(h=>{AS.start(h,'kame');if(window.__dexInt)clearInterval(window.__dexInt);
    AS.P.sigT=99;window.__dexInt=setInterval(()=>{const P=AS.P;if(!P)return;P.iframe=0;P.hp=Math.max(P.hp,1e6);P.x=0;P.y=0;P.sigN=9;P.newSig=null;AS.S.banner=null;
      const E=AS.enemies();for(let i=E.length-1;i>=0;i--){if(!E[i].__dummy)E.splice(i,1)}
      if(!E.length){AS.spawnAt('saiba',70,0);const e=AS.enemies()[AS.enemies().length-1];if(e)e.__dummy=1}
      for(const e of AS.enemies()){e.x=P.x+70;e.y=P.y;e.hp=e.maxhp=1e9;e.stun=99}
      AS.eshots().length=0;AS.gems().length=0},20)},hid);
  await p.waitForTimeout(3500)} // deja que se vaya el texto de ayuda
(async()=>{const ids=process.argv.slice(2);const b=await chromium.launch();
  const p=await b.newPage({viewport:{width:960,height:540}});p.on('pageerror',e=>console.log('ERROR',e.message));
  await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(1500);
  await p.evaluate(()=>{try{localStorage.setItem('as_noMusic','1')}catch(e){}});
  const man=fs.existsSync(path.join(TMP,'manifiesto.json'))?JSON.parse(fs.readFileSync(path.join(TMP,'manifiesto.json'))):{};
  for(const hid of ids){const out={tecnicas:[],formas:[]};
    await preparar(p,hid);const info=await p.evaluate(()=>({sigs:AS.sigInfo(),forms:AS.HDEF[AS.S.hid].forms}));
    for(let i=0;i<info.sigs.length;i++){const s=info.sigs[i];
      await preparar(p,hid);
      await p.evaluate(i=>{const P=AS.P;P.sigU=6;P.sel=i;P.sigCursor=i;P.sigTimers={};P.sigT=0},i);await p.waitForTimeout(100);
      await grabar(p,path.join(TMP,hid,'tec_'+s.id),2.6);out.tecnicas.push({...s,clip:'tec_'+s.id});console.log(hid,s.id)}
    for(let f=1;f<info.forms.length;f++){await preparar(p,hid);
      await p.evaluate(f=>{const P=AS.P;P.form=f-1;P.startForm=f-1;P.sigU=0},f);await p.waitForTimeout(400);
      const g=grabar(p,path.join(TMP,hid,'forma_'+f),2.8);await p.waitForTimeout(250);
      await p.evaluate(f=>{AS.P.startForm=f},f);await g;
      out.formas.push({n:f,desde:info.forms[f-1],nombre:info.forms[f],clip:'forma_'+f});console.log(hid,'forma',f)}
    man[hid]=out;fs.writeFileSync(path.join(TMP,'manifiesto.json'),JSON.stringify(man,null,1))}
  await b.close()})();
