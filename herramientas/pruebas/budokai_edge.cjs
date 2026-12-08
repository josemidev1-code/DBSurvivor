/* Se ejecuta dentro del arnés de mapas (Edge por file://), sin consultar ni modificar el guardado real. */
'use strict';
const assert=require('node:assert/strict');
module.exports=async function budokai(ev,capture){
 const result=await ev(`(()=>{const A=AS;A.start('goku','budokai');A.P.need=1e7;A.P.iframe=1e6;A.S.spawnT=999;
 const w=__world.WORLD.budokai,pos=k=>(k+.5)*16,paths=[],checks=[];
 // Los ocho accesos, el borde exterior y el regreso al tatami: con radio de jugador y élite.
 const spokes=[[1,0],[0,1],[-1,0],[0,-1],[1,1],[-1,1],[-1,-1],[1,-1]];
 function trace(o,x,y,r){const ax=o.x,ay=o.y,n=Math.ceil(Math.hypot(x-ax,y-ay)/2);
  for(let i=1;i<=n;i++){const xx=ax+(x-ax)*i/n,yy=ay+(y-ay)*i/n;A.move(o,xx-o.x,yy-o.y,r);if(Math.hypot(o.x-xx,o.y-yy)>1)throw Error('Ruta cerrada en '+[Math.floor(xx/16),Math.floor(yy/16),r])}return n}
 for(const r of [5,10]){
  const o={x:pos(0),y:pos(0)};let steps=0;for(const [dx,dy] of spokes){steps+=trace(o,pos(dx*18),pos(dy*18),r);steps+=trace(o,pos(0),pos(0),r)}
  steps+=trace(o,pos(18),pos(0),r);for(const [x,y] of [[18,18],[-18,18],[-18,-18],[18,-18],[18,0],[0,0]])steps+=trace(o,pos(x),pos(y),r);
  paths.push({r,steps})
 }
 let banks=0;for(let y=-15;y<=15;y++)for(let x=-15;x<=15;x++)if(w.graderio(x,y)){banks++;
  if(!A.solid(pos(x),pos(y)))throw Error('Público sin colisión en '+x+','+y);
  const crate={x:pos(x),y:pos(y)};if(!A.place(crate,6)||A.solid(crate.x,crate.y,6))throw Error('Objeto irrecuperable')}
 for(const [a,b,c,d] of [[8,11,8,17],[-8,-11,-8,-17],[-11,8,-17,8],[11,-8,17,-8]]){
  const o={x:pos(a),y:pos(b)},hit=A.move(o,pos(c)-o.x,pos(d)-o.y,5);if(!hit||w.graderio(Math.floor(o.x/16),Math.floor(o.y/16)))throw Error('Grada atravesada');checks.push(!!hit)
 }
 const pts=[[18,0],[0,18],[-18,0],[0,-18]],mobs=pts.map(([x,y])=>{const e=A.spawnAt('saiba',pos(x)-A.P.x,pos(y)-A.P.y);e.hp=e.maxhp=1e6;e.dmg=0;e.spd=86;return e});
 A.tick(4.5);const distances=mobs.map(e=>Math.round(Math.hypot(e.x-A.P.x,e.y-A.P.y)));
 const origin={x:pos(18),y:pos(-3)};A.P.x=origin.x;A.P.y=origin.y;A.S.bossIdx=2;A.spawnBoss('raditz',false);
 const arrived=A.S.isl?.from==='budokai'&&A.S.isl?.map==='budokai';A.S.boss=null;A.enemies().splice(0);A.tick(3);
 const returned=!A.S.isl&&A.S.map==='budokai'&&Math.hypot(A.P.x-origin.x,A.P.y-origin.y)<2&&!A.solid(A.P.x,A.P.y,5);
 return {paths,banks,checks,arrived,returned,distances,state:A.state}
 })()`);
 assert.equal(result.banks,168);assert.equal(result.checks.length,4);assert.ok(result.arrived&&result.returned,JSON.stringify(result));assert.equal(result.state,'play');
 assert.ok(result.distances.every(k=>k<110),'Enemigos no regresan por las bocas: '+result.distances);
 if(capture){await ev(`(()=>{AS.start('goku','budokai');AS.P.x=196;AS.P.y=0;AS.S.spawnT=999;AS.P.iframe=0;for(let i=0;i<32;i++)__step();return 1})()`);await capture('budokai')}
 const load=await ev(`(()=>{const A=AS;A.start('goku','budokai');A.P.x=16*14;A.P.y=0;A.P.iframe=1e6;A.P.need=1e7;A.S.spawnT=999;window.__clock=performance.now();
  for(let i=0;i<110;i++){const a=i*2.39996;let e=A.spawnAt('saiba',Math.cos(a)*(72+i%47),Math.sin(a)*(70+i%43));e.hp=e.maxhp=1e5;e.dmg=0;if(A.solid(e.x,e.y,e.r))throw Error('Enemigo generado en público')}
  for(let i=0;i<12;i++)__step();const ms=[];for(let i=0;i<65;i++){const t=performance.now();__step();ms.push(performance.now()-t)}ms.sort((a,b)=>a-b);
  return {activos:A.enemies().filter(e=>!e.dead).length,p50:ms[32],p95:ms[61],estado:A.state}})()`);
 assert.ok(load.activos>=100);assert.equal(load.estado,'play');result.horda=load;
 return result
};
