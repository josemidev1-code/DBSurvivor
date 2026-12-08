// Verifica la relación temporal/geometría del aviso usando el mismo módulo que el juego.
const fs=require('node:fs'),vm=require('node:vm'),path=require('node:path'),assert=require('node:assert/strict');
const c=vm.createContext({});vm.runInContext(fs.readFileSync(path.resolve(__dirname,'../02 - Código del juego/enemigos_coreografia.js'),'utf8')+';this.k=KAME_ENEMIGOS',c);
const k=c.k;
for(const [id,n] of [['raditz',2],['raditzE',2],['raditzssjE',2],['saiba',1],['saibaB',1],['soldier',1],['soldierE',2]]){
 const e={type:id,x:10,y:15,dmg:12,anim:0,choreoCd:0},out=[];
 const advance=(dt,dx=90,dy=-3,occupied=0)=>k.tick(e,dt,dx,dy,true,occupied,6,(...s)=>out.push(s));
 advance(.01);const {key,ux,uy}=e.choreo,def=k.defs[key];advance(def.warn-.001,-90,20);
 assert.equal(out.length,0);assert.equal(e.choreo.ux,ux);assert.equal(e.choreo.uy,uy);
 advance(.002,-90,20);assert.equal(out.length,def.side.length);
 const s=out[0],l=k.lane(def,{ux,uy},def.side[0]);assert(Math.abs(s[0]-e.x-l.ox)<1e-8);
 assert(Math.abs(s[1]-e.y-l.oy)<1e-8);
 if(key==='domingo'){assert.equal(s[7],'domingo');assert.equal(s[6],'#ffca5c');assert(Math.abs(Math.cos(s[2]-out[1][2])+1)<1e-8)}
 assert.ok(Math.abs(s[8].life*def.speed-def.reach)<1e-8);assert.equal(k.pose(e)[1],2);
 advance(.25);assert.equal(out.length,n);advance(1);assert.equal(e.choreo,null);
 e.choreoCd=0;advance(.01);e.stun=.1;advance(2);assert.equal(out.length,n);assert.equal(e.choreo,null);
 e.stun=0;e.choreoCd=0;advance(.01,90,0,6);assert.equal(e.choreo,null);
}
console.log('Siete variantes de disparo sin seguimiento después del aviso, sin daño prematuro, con cancelación y presupuesto.');
