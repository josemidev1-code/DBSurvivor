/* Solo escenario; no cambia el patrón de ningún enemigo. Requiere el juego real por file://. */
'use strict';
const assert=require('node:assert/strict');
module.exports=async function probar(ev,capture){
 const r=await ev(`(()=>{const A=AS,w=__world.WORLD.namek,D=__world.DECOR;A.start('goku','namek');A.P.need=1e7;A.P.iframe=1e6;A.S.spawnT=999;
 const spawn={x:A.P.x,y:A.P.y};if(Math.hypot(spawn.x,spawn.y)>1||A.solid(spawn.x,spawn.y,9))throw Error('La plaza no permite aparecer con holgura');
 const chains={norte:[[0,0],[-1,-4],[1.5,-8.4],[4,-9.6],[7,-9.7],[8.25,-6.7],[8.65,-5.3],[11,-4.3]],sur:[[0,0],[-.5,3],[1.8,6.8],[5.3,7.3],[7.8,5.3],[9.2,1.3],[10.4,-2],[11,-4.3]],aldea:[[0,0],[-3,0],[-5.9,-1.8],[-8,-1],[-9,-4.8],[-6.3,-7],[-2.2,-6.8],[-1,-4]]};
 const samples={};for(const [id,p] of Object.entries(chains)){let ct=0;for(const seq of [p,[...p].reverse()])for(const rad of [5,9]){
  const o={x:seq[0][0]*16,y:seq[0][1]*16};for(let k=1;k<seq.length;k++){
   const [ax,ay]=seq[k-1],[bx,by]=seq[k],n=Math.ceil(Math.hypot(ax-bx,ay-by)*16/2);
   for(let i=1;i<=n;i++){const x=(ax+(bx-ax)*i/n)*16,y=(ay+(by-ay)*i/n)*16;A.move(o,x-o.x,y-o.y,rad);
    if(w.wet(x>>4,y>>4)||Math.hypot(x-o.x,y-o.y)>.15||A.solid(o.x,o.y,rad))throw Error(id+' r'+rad+' cortado en '+(x/16).toFixed(2)+','+(y/16).toFixed(2));ct++}
  }}samples[id]=ct}
 const fixtures=[[-5,-4,'casaNamekAldea'],[-8,1,'casaNamekAldea'],[-4,3,'casaNamekAldea'],[-12,-2,'tree0'],[12,-8,'fship'],[14,4,'mesa'],[-7,6,'rock']];let loot=0,sides=0;
 for(const [x,y,n] of fixtures){if(w.special(x,y)||w.decor(x,y,0)!==D[n])throw Error('Hito invisible '+n);const q=A.obstacle(x,y);if(!q)throw Error('Sin huella '+n);
  for(const [dx,dy] of [[-1,0],[1,0],[0,-1],[0,1]]){const o={x:q.x+(q.rx+13)*dx,y:q.y+(q.ry+13)*dy};if(A.solid(o.x,o.y,5))continue;const hit=A.move(o,-dx*17,-dy*17,5);if(!hit||A.solid(o.x,o.y,5))throw Error('Atraviesa '+n);sides++}
  A.dropGem(q.x,q.y,2);const g=A.gems().at(-1),item=A.putPickup({k:'zeni',x:q.x,y:q.y});for(const [t,rad] of [[g,3],[item,4]]){
   if(A.solid(t.x,t.y,rad))throw Error('Botín atrapado '+n);A.P.x=t.x;A.P.y=t.y;A.place(A.P,5);A.tick(.32)}
  if(A.gems().includes(g)||A.pickups().includes(item))throw Error('No recogido '+n);loot+=2;
 }
 const lagoon=[[4,-4],[4,0],[3,2],[5,4]];for(const [x,y] of lagoon){if(!w.wet(x,y)||!w.special(x,y))throw Error('Laguna cosmética');const o={x:x*16+5,y:y*16+8};if(A.move(o,6,0,5)||Math.abs(o.x-(x*16+11))>.1)throw Error('Tierra/agua se convirtió en muro')}
 A.P.x=11*16;A.P.y=-4.3*16;const origin=[A.P.x,A.P.y];A.S.bossIdx=3;A.spawnBoss('raditz',false);const entered=A.S.isl?.from==='namek';A.S.boss=null;A.enemies().splice(0);A.tick(3);if(!entered||A.S.isl||Math.hypot(origin[0]-A.P.x,origin[1]-A.P.y)>2||A.solid(A.P.x,A.P.y,5))throw Error('Fallo al regresar del jefe');
 return {samples,spawn,objetos:fixtures.length,sides,loot,agua:lagoon.length,regreso:entered}
 })()`);assert.equal(r.loot,14);assert.ok(r.sides>=24);
 await ev(`(()=>{AS.start('goku','namek');AS.P.x=.90*16;AS.P.y=-4.5*16;AS.P.iframe=0;AS.P.need=1e7;AS.S.spawnT=999;window.__clock=performance.now();for(let i=0;i<35;i++)__step();return 1})()`);
 await ev("new Promise(r=>setTimeout(r,90))");await ev('__step()');
 if(capture)await capture('namek-aldea');
 const load=await ev(`(()=>{const A=AS;A.P.iframe=1e6;A.P.need=1e7;A.S.spawnT=999;for(let i=0;i<110;i++){
   const a=i*2.39996;let e=A.spawnAt('saiba',Math.cos(a)*(64+i%92),Math.sin(a)*(48+i%65));e.hp=e.maxhp=1e5;e.dmg=0;if(A.solid(e.x,e.y,e.r))throw Error('Enemigo en un muro '+i)}
  for(let i=0;i<16;i++)__step();const times=[];for(let i=0;i<65;i++){const t=performance.now();__step();times.push(performance.now()-t)}times.sort((a,b)=>a-b);
  return {activos:A.enemies().filter(e=>!e.dead).length,p50:times[32],p95:times[61],estado:A.state}})()`);
 assert.equal(load.estado,'play');assert.ok(load.activos>=100);return {...r,load}
};
