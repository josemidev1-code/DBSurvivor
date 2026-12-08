// Se ejecuta dentro del Edge real que abre el index.html del jugador.
const assert=require('node:assert/strict');
module.exports=async function comprobarCui(ev,wait,call){
 if(process.argv.includes('--cui-movil'))return require('./cui_alertas_moviles_edge.cjs')(ev,wait,call);
 const media=process.argv.includes('--capturas-cui');
 await ev("AS.start('goku','namek');AS.enemySprite('cuiE')");
 for(let i=0;i<80;i++){if(await ev("!!AS.enemySprite('cuiE').pk?.Cast"))break;await wait(100)}
 for(const [map,action] of [['namek','quieto'],['namek','esquivar'],['namek','aturdir'],['kame','control']]){
  const r=await ev(`(()=>{const map=${JSON.stringify(map)},action=${JSON.stringify(action)};AS.start('goku',map);
   const take=${media}&&action==='esquivar',p=AS.P,s=AS.S;p.sigs=[];p.moves={};s.spawnT=99999;AS.enemies().length=0;
   let place;scan:for(const y of [16,0,32,-16,48,-32,64,-48,80])for(const x of [64,48,32,16,0,-16,80,-32,-48]){
    const xx=p.x+x,yy=p.y+y;let ok=true;for(let i=0;i<=85;i+=5)if(AS.solid(xx-i,yy,8))ok=false;
    for(let i=0;i<=35;i+=5)if(AS.solid(xx,yy+i,6))ok=false;if(ok){place=[xx,yy];break scan}}
   if(!place)throw Error('Escenario sin espacio de control');[p.x,p.y]=place;
   let now=performance.now();for(let i=0;i<38;i++){now+=1000/30;__loop(now)}
   const e=AS.spawnAt('cuiE',-85,0);e.x=p.x-85;e.y=p.y;e.spd=0;e.powT=e.choreoCd=0;e.shootT=.03;
   const frames=[],cv=document.querySelector('#game'),scale=2*Math.max(1,Math.floor(Math.round(Math.min(innerWidth,innerHeight)*devicePixelRatio/200)/2));const initial=p.hp,shots=new Map(),poses=new Set(),facings=[],origDraw=KI_COMUN.draw;
   let start=null,last=null,guideCount=0,drawn=0;
   const origGuide=KAME_ENEMIGOS.guide;KAME_ENEMIGOS.guide=(g,o,x,y,...opt)=>{if(o===e)guideCount++;return origGuide(g,o,x,y,...opt)};
   KI_COMUN.draw=(g,k,b,...args)=>{if(k==='hostil')drawn++;return origDraw(g,k,b,...args)};
   const key=type=>dispatchEvent(new KeyboardEvent(type,{code:'ArrowDown',key:'ArrowDown',bubbles:true}));
   try{for(let i=0;i<(action==='control'?36:84);i++){
    if(i===9&&action==='esquivar')key('keydown');if(i===21&&action==='esquivar')key('keyup');
    if(i===11&&action==='aturdir')e.stun=.54;
    now+=1000/30;__loop(now);const q=e.choreo;
    if(q){start??=s.t-q.t;last=q;const pp=KAME_ENEMIGOS.poseBase(e.spr.pk,KAME_ENEMIGOS.pose(e));
     if(!pp?.[0]?.R?.[pp[1]])throw Error('Falta una pose publicada de Cui');
     poses.add(Object.entries(e.spr.pk).find(x=>x[1]===pp[0])[0]+':'+pp[1]);
     facings.push([q.t,KAME_ENEMIGOS.izquierda(q),q.ux<0]);}
    if(take&&i%2===0&&i<70){const f=document.createElement('canvas');f.width=486;f.height=270;const g=f.getContext('2d');g.imageSmoothingEnabled=false;g.drawImage(cv,cv.width/2-113*scale,cv.height/2-52*scale,162*scale,90*scale,0,0,486,270);frames.push(f)}
    for(const b of AS.eshots())if(!shots.has(b))shots.set(b,[s.t-(start??0),b.a,b.r,b.extra?.vfxCom]);
   }}finally{key('keyup');KI_COMUN.draw=origDraw;KAME_ENEMIGOS.guide=origGuide}
   if(take)window.__cuiFrames=frames;return {n:frames.length,active:!!e.fintaNamek,shots:[...shots.values()],damage:initial-p.hp,poses:[...poses],look:facings.some(([t,left,aim])=>t<.30&&left!==aim),back:facings.some(([t,left,aim])=>t>.31&&left===aim),guideCount,drawn};
  })()`);
  if(media&&r.n){const fs=require('node:fs'),path=require('node:path'),dir=path.join(__dirname,'../_revisar/cui-namek');fs.mkdirSync(dir,{recursive:true});
   for(let i=0;i<r.n;i++){const clip=await ev(`(()=>{document.querySelector('#frameCui')?.remove();const f=__cuiFrames[${i}];f.style='position:fixed;top:0;left:0;z-index:2147483647;pointer-events:none';f.id='frameCui';document.body.appendChild(f);return {x:0,y:0,width:f.width,height:f.height,scale:1}})()`);const png=await call('Page.captureScreenshot',{format:'png',clip,fromSurface:true});fs.writeFileSync(path.join(dir,String(i).padStart(2,'0')+'.png'),Buffer.from(png.data,'base64'))}
   await ev("document.querySelector('#frameCui')?.remove();window.__cuiFrames=null")}
  const summary=JSON.stringify(r);assert.equal(r.active,map==='namek');
  if(action==='control'){assert.equal(r.shots.length,1,summary);assert.equal(r.guideCount,0);assert.equal(r.look,false);continue}
  assert.ok(r.guideCount>=5,summary);assert.ok(r.look,summary);
  if(action==='aturdir'){assert.equal(r.shots.length,0);assert.equal(r.damage,0);continue}
  assert.equal(r.shots.length,3,summary);assert.ok(r.poses.length>=3,summary);assert.ok(r.back);
  for(let i=0;i<3;i++){const [t,a,radius,kind]=r.shots[i];assert.ok(t>=.90+.16*i-1e-7&&t<.94+.16*i,summary);assert.ok(Math.abs(a-r.shots[0][1])<1e-8,'El carril persigue');assert.equal(radius,3);assert.equal(kind,'hostil')}
  assert.ok(r.drawn>0);assert.equal(r.damage>0,action==='quieto',summary);console.log('Cui en Namek · '+action+' · 3 disparos fijados en '+r.shots.map(s=>s[0].toFixed(2)).join('/')+' s · daño '+r.damage);
 }
 // Banco del dibujo real a escalas 1x y 2x. Mensaje local arriba; muescas y carril siguen presentes.
 const lectura=await ev(`(()=>{const items=[];for(const scale of [1,2]){
  const cv=document.createElement('canvas');cv.width=240*scale;cv.height=112*scale;const g=cv.getContext('2d',{willReadFrequently:true});g.setTransform(scale,0,0,scale,0,0);g.imageSmoothingEnabled=false;
  for(const [key,t] of [['fintaCui',.10],['fintaCui',.61],['fintaCui',.62],['fintaCui',.899],['tiro',.10]]){
   const e={type:key==='fintaCui'?'cuiE':'soldier',h:23,dh:23,choreo:{key,t,ux:1,uy:0,fire:0}};
   g.clearRect(0,0,240,112);KAME_ENEMIGOS.guide(g,e,52,80);const d=g.getImageData(0,0,cv.width,cv.height).data;
   const pix=(x,y)=>{const j=4*(scale*y*cv.width+scale*x);return [d[j],d[j+1],d[j+2],d[j+3]]};
   let texto=0,papel=0;for(let y=35;y<47;y++)for(let x=28;x<76;x++){const [r,a,b,v]=pix(x,y);if(r===41&&a===38&&b===56&&v)texto++;if(r===255&&a===243&&b===216&&v)papel++}
   const puntos=Array.from({length:11},(_,i)=>pix(70+i*13,67)[3]>0).filter(Boolean).length;
   const muescas=[47,51,55].filter(x=>pix(x,50)[3]).length;items.push({scale,key,t,texto,papel,puntos,muescas})
  }}return items})()`);
 for(const p of lectura){const conFrase=p.key==='fintaCui'&&p.t<.62;assert.equal(p.texto>40&&p.papel>35,conFrase,JSON.stringify(p));assert.equal(p.puntos,11,JSON.stringify(p));if(p.key==='fintaCui')assert.equal(p.muescas,3)}
 console.log('Cui: bocadillo local hasta 0,62 s sin tapar muescas ni carril, a 1x y 2x; no aparece en otros tiradores.');
 const limit=await ev(`(()=>{const k=KAME_ENEMIGOS,e={type:'cuiE',fintaNamek:true,x:0,y:0,dmg:12,anim:0,choreoCd:0};let n=0;
  const go=(dt,occ)=>k.tick(e,dt,80,0,true,occ,6,()=>n++);go(.01,6);const denied=!e.choreo;go(.01,0);go(.91,6);go(.16,5);go(.16,6);
  return [denied,n,k.available({type:'cuiE'})||null,k.available({type:'dodoria'})||null,k.available({type:'zarbon'})||null]})()`);
 assert.deepEqual(limit,[true,1,null,null,null]);
 console.log('Cui · interrumpido sin balas, tope de 6 respetado; fuera de Namek conserva disparo único. No cambia Dodoria/Zarbon.');
};
