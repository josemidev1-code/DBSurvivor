/* Lattice de tránsito físico, no un chequeo visual ni un plano completo del mundo infinito.
   Invocado desde comprobar_mapas_rutas_edge.cjs en un file:// real. */
'use strict';
const assert=require('node:assert/strict');
module.exports=async function comprobar(ev,maps,capture){
 const matrix=[];
 for(const id of maps){
  const row=await ev(`(()=>{const A=AS,id=${JSON.stringify(id)},r=5,N=37,offset=18,K=(x,y)=>(y+offset)*N+(x+offset);
   A.start('goku',id);const pos=k=>k*16,open=new Uint8Array(N*N),dist=new Int16Array(N*N).fill(-1),queue=new Int16Array(N*N);
   let count=0;for(let y=-offset;y<=offset;y++)for(let x=-offset;x<=offset;x++)if(!A.solid(pos(x),pos(y),r)){open[K(x,y)]=1;count++}
   const spawnSolid=A.solid(A.P.x,A.P.y,r);A.P.iframe=1e6;A.P.need=1e7;A.S.spawnT=999;A.tick(.1);const after=A.solid(A.P.x,A.P.y,r);
   let left=-1,nearest=Infinity;for(let y=-2;y<=2;y++)for(let x=-2;x<=2;x++){if(!open[K(x,y)])continue;const o={x:A.P.x,y:A.P.y},d=Math.hypot(pos(x)-o.x,pos(y)-o.y);if(d>=nearest)continue;A.move(o,pos(x)-o.x,pos(y)-o.y,r);if(Math.hypot(o.x-pos(x),o.y-pos(y))<.1){left=K(x,y);nearest=d}}
   if(left<0)throw Error(id+' sin salida desde su aparición');dist[left]=0;queue[0]=left;let first=0,last=1;
   while(first<last){const k=queue[first++],x=k%N-offset,y=(k/N|0)-offset;
    for(const [a,b] of [[x+1,y],[x-1,y],[x,y+1],[x,y-1]]){
     if(Math.abs(a)>offset||Math.abs(b)>offset)continue;const q=K(a,b);if(!open[q]||dist[q]>=0)continue;
     const o={x:pos(x),y:pos(y)};A.move(o,pos(a-x),pos(b-y),r);if(Math.abs(o.x-pos(a))>.1||Math.abs(o.y-pos(b))>.1)continue;
     dist[q]=dist[k]+1;queue[last++]=q
    }
   }
   const ends=[];for(const [sx,sy] of [[0,-1],[1,-1],[1,0],[1,1],[0,1],[-1,1],[-1,0],[-1,-1]]){
    let best=null,miss=99;for(let dy=-2;dy<=2;dy++)for(let dx=-2;dx<=2;dx++){
     const x=sx*16+dx,y=sy*16+dy,loss=dx*dx+dy*dy,k=K(x,y);if(loss<miss&&open[k]){miss=loss;best=k}
    }
    ends.push(best===null?-1:dist[best])
   }
   return {id,r,spawnSolid,after,tile:16,scanned:N*N,free:count,connected:last,reachable:ends.filter(v=>v>=0).length,shortest:ends}
  })()`);assert.equal(row.reachable,8,id+' sin salida en un sector '+JSON.stringify(row));matrix.push(row);
 }
 const base=await ev(`(()=>{const A=AS,id='redribbon',w=__world.WORLD[id],dc=__world.DECOR,road=w.special,t=p=>p*16+8;
 A.start('goku',id);A.P.iframe=1e6;A.P.need=1e7;A.S.spawnT=999;const o={x:t(0),y:t(0)};
 const route=[[10,0],[10,10],[-10,10],[-10,-10],[10,-10],[10,0],[0,0],[0,-15],[0,15],[0,0],[-17,0],[17,0],[0,0]];
 let steps=0;for(const [x,y] of route){const ox=o.x,oy=o.y,n=Math.ceil(Math.hypot(t(x)-ox,t(y)-oy)/2);for(let i=1;i<=n;i++){
  const xx=ox+(t(x)-ox)*i/n,yy=oy+(t(y)-oy)*i/n;A.move(o,xx-o.x,yy-o.y,9);if(Math.hypot(xx-o.x,yy-o.y)>.1)throw Error('Ruta de servicio cortada '+[xx,yy,o.x,o.y,x,y]);steps++}}
 // Comprobar la capa realmente dibujada, no solo el nombre del archivo o el tile lógico.
 const c=__world.ctx,prior=c.drawImage;let logoDraws=0;c.drawImage=function(src,...args){if(src===dc.rrlogo)logoDraws++;return prior.call(this,src,...args)};
 try{for(let y=-1;y<=0;y++)for(let x=-1;x<=1;x++)w.tile(x,y,x*16,y*16,0)}finally{c.drawImage=prior}
 const fixtures=[[3,-8,'rrtower'],[-5,-5,'rrfreight'],[-7,-6,'rrfreight'],[5,5,'rrbarrack'],[-5,6,'rrbarrack'],[5,-5,'car']];
 let loot=0;for(const [x,y,key] of fixtures){if(road(x,y)||w.decor(x,y,0)!==dc[key])throw Error('Decorado no visible '+key);
  const q=A.obstacle(x,y);if(!q)throw Error('Falta huella '+key);
  A.dropGem(q.x,q.y,2);const gem=A.gems().at(-1);const pickup=A.putPickup({k:'zeni',x:q.x,y:q.y});
  if(A.solid(gem.x,gem.y,3)||A.solid(pickup.x,pickup.y,4))throw Error('Premio inaccesible '+key);
  for(const item of [gem,pickup]){A.P.x=item.x;A.P.y=item.y;A.place(A.P,5);A.tick(.35)}
  if(A.gems().includes(gem)||A.pickups().includes(pickup))throw Error('Premio sin recoger '+key);loot+=2;
 }
 A.P.x=t(-10);A.P.y=t(3);const back={x:A.P.x,y:A.P.y};A.S.bossIdx=2;A.spawnBoss('raditz',false);const came=A.S.isl?.from===id;A.S.boss=null;A.enemies().splice(0);A.tick(3);
 return {steps,logoDraws,loot,returnOK:came&&!A.S.isl&&A.S.map===id&&Math.hypot(A.P.x-back.x,A.P.y-back.y)<2}
 })()`);assert.equal(base.logoDraws,6);assert.equal(base.loot,12);assert.ok(base.returnOK);
 if(capture){await ev(`(()=>{AS.start('goku','redribbon');AS.P.x=34;AS.P.y=-42;AS.P.iframe=0;AS.P.need=1e7;AS.S.spawnT=999;window.__clock=performance.now();for(let i=0;i<36;i++)__step();return 1})()`);await capture('redribbon')}
 const load=await ev(`(()=>{const A=AS;A.start('goku','redribbon');A.P.x=-60;A.P.y=-60;A.P.need=1e7;A.P.iframe=1e6;A.S.spawnT=999;window.__clock=performance.now();
  for(let i=0;i<110;i++){let a=i*2.39996;let e=A.spawnAt('saiba',Math.cos(a)*(66+i%59),Math.sin(a)*(62+i%47));e.hp=e.maxhp=1e5;e.dmg=0;if(A.solid(e.x,e.y,e.r))throw Error('Aparición dentro de una caja')}
  for(let i=0;i<12;i++)__step();const times=[];for(let i=0;i<65;i++){const t=performance.now();__step();times.push(performance.now()-t)}times.sort((a,b)=>a-b);
  return {activos:A.enemies().filter(e=>!e.dead).length,p50:times[32],p95:times[61],estado:A.state}})()`);
 assert.equal(load.estado,'play');assert.ok(load.activos>=100);return {base,load,matrix};
};
