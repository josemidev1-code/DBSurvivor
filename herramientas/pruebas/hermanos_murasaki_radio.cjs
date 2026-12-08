// Hitbox, intangibilidad y llamadas fuera del director: independiente del reloj de pared.
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const src=fs.readFileSync(path.resolve(__dirname,'../../02 - Código del juego/hermanos_murasaki.js'),'utf8'),ctx={};vm.runInNewContext(src+';this.H=HERMANOS_MURASAKI',ctx);
const H=ctx.H,I={x:0,y:0,jardinMurasaki:true},blank=()=>false,step=(p,x,y)=>{p.x+=x;p.y+=y};
function corre(off,perm=true){const a={x:0,y:0,ex:0,ey:1,len:52,ids:[1,2],t:0,impactos:[false,false]},e={type:'murasakiB',boss:true,x:80,y:55,dmg:10,hermanos:{ciclo:1,cd:0,turno:a}},p={x:0,y:off};
 let hits=0,at=[];for(let i=0;i<60;i++)H.tick(e,1/60,p,I,[e],blank,step,166,()=>{hits++;at.push(a.t);return perm});
 assert.equal(hits,0,'sin daño antes de que el cuerpo alcance la posición avisada');
 for(let i=0;i<25;i++)H.tick(e,1/60,p,I,[e],blank,step,166,()=>{hits++;at.push(a.t);return perm});
 return {hits,push:Math.abs(p.x),at,e,p,a}}
const dentro=corre(9),fuera=corre(9.01),inmune=corre(0,false);
assert.equal(dentro.hits,1);assert.equal(dentro.push,7);assert.equal(fuera.hits,0);assert.equal(inmune.hits,1);assert.equal(inmune.push,0);
for(const k of ['stun','dead']){const f=corre(9.01);f.e[k]=1;H.tick(f.e,.1,f.p,I,[f.e],blank,step,166,()=>assert.fail('cancelación'));assert.equal(f.e.hermanos.turno,null);const list=[];H.miembros(f.e,list);assert.equal(list.length,0)}
console.log('Barrido a 9 px impacta; 9,01 no. Golpe único, sin empuje si hay invulnerabilidad, sin actores tras KO/aturdimiento.');

const px={x:0,y:0},escena={x:0,y:0,ex:0,ey:1,len:52,ids:[1,2],impactos:[false,false]};
escena.galerias=[0,1].map(i=>H.galeria(escena,i,px,I,blank,166));
for(const [i,t] of [[0,.31],[1,1.67],[0,1.88],[1,3.16]]){
 const [x,y]=H.pos(escena,i,t),p={x,y};escena.t=t;escena.impactos=[false,false];
 const ref={boss:true,type:'murasakiB',x:80,y:55,dmg:10,hermanos:{ciclo:1,cd:0,turno:escena}};
 H.tick(ref,.001,p,I,[ref],blank,step,166,()=>assert.fail('Un pie que entra o se marcha nunca daña'));
 assert.equal(p.x,x);assert.equal(p.y,y);assert.deepEqual(escena.impactos,[false,false]);
}
console.log('Cuatro cruces exactamente sobre el jugador antes/después de los golpes, sin colisión, empuje ni daño.');
