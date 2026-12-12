// node herramientas/comprobar_ritmo.cjs [--detalle]
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const leer=n=>fs.readFileSync(path.join(__dirname,'../02 - Código del juego',n),'utf8');
const src=leer('script.js');
const c=vm.createContext({window:{},SPRITES_DATA:[],clamp:(x,a,b)=>Math.max(a,Math.min(x,b))});
function tramo(a,b){
 const i=src.indexOf(a),j=src.indexOf(b,i);
 assert(i>=0&&j>i,a);
 vm.runInContext(src.slice(i,j),c);
}
vm.runInContext(leer('animaciones_juego.js')+';var ANIM_SET=window.ANIM_SET;',c);
const originales=Object.values(c.ANIM_SET.h).flatMap(Object.values);
tramo('const HAIR=[','function heroPal');
tramo('const MV={','function sigList(');
tramo('const SCPACK=','// v13:');
tramo('// hand-picked animations','// big face of a form');
tramo('function spriteHero(','\n');
tramo('function attackPose(','function attackRelease(');
tramo('function varAnim(','\n');
const kits=c.auditKits(),{MV,SCPACK}=vm.runInContext('({MV,SCPACK})',c);
let formas=0,propias=0,total=0,sin=0;
for(const {id,tecnicas} of kits)for(const [f,key] of Object.entries(SCPACK.h[id])){
 const pk=SCPACK.s[key];let n=0;formas++;
 for(const {id:k} of tecnicas){
  assert(MV[k],k);
  const clip=c.attackClip(pk,c.attackPose(MV[k]),0,k);
  assert(clip,id+'/'+f+'/'+k);total++;
  const nombre=Object.keys(pk).find(a=>pk[a]===clip);
  if(nombre==='Tecnica_'+k){propias++;n++}
  if(process.argv.includes('--detalle'))console.log([id,f,k,nombre,clip[2].length].join('\t'));
 }
 if(!n)sin++;
}
console.log({jugables:kits.length,formas,total,propias,genericas:total-propias,sin});
let revisadas=0;
for(const {anims} of originales){
 revisadas++;
 for(const a of Object.values(anims)){
  const total=a.du.reduce((x,y)=>x+y,0);let t=0;
  a.du.forEach((d,i)=>{
   assert.equal(c.attackFrame(a,(t+d/2)/total),i);
   assert.equal(c.fasePaso(a,(t+d/2)*9/60),i);t+=d;
  });
  assert.equal(c.attackFrame(a,1),a.du.length-1);
 }
}
for(const hz of [30,60,120,144]){
 let h=0;for(let i=0;i<hz/6;i++)h=c.suavizarAltura(h,3,1/hz);
 assert(Math.abs(h-3*(1-.75**10))<1e-8);
 assert.equal(c.suavizarAltura(h,0,0),h);
}
console.log(revisadas,'formas comprobadas. Altura coherente a 30, 60, 120 y 144 Hz.');
const carga={du:[1,3,2,6]};
assert.deepEqual([0,.2,.6,.8,1].map(t=>c.cuadroCarga(carga,t)),[0,1,1,2,2]);
assert.equal(c.cuadroCarga({du:[5,5]},1),0);
assert.equal(c.cuadroCarga({du:[5]},1),0);
// Las manos siguen cada pose si hay una lista completa, o los dos extremos
// en los proyectos anteriores. También comprueba la recuperación por forma.
let especiales=0;
for(const {id} of kits)for(const key of Object.values(SCPACK.h[id])){
 const pk=SCPACK.s[key];
 assert.equal(c.poseDisparo(pk,pk.Cast,'cast',.23,.24),null);
 assert.equal(c.poseDisparo(pk,pk.Cast,'cast',.1,.24),pk.Cast);
 assert.equal(c.poseDisparo(pk,pk.Cast,'cast',.05,.24),pk.Idle);
 assert.equal(c.poseDisparo(pk,pk.Attack,'atk',.05,.24),null);
 for(const [name,strip] of Object.entries(pk)){
  if(!name.startsWith('Tecnica_'))continue;
  const [,,du,,,origen]=strip;
  if(!origen)continue;
  assert(origen.length===2||origen.length===du.length,key+' '+name);
  if(origen.length>2)especiales++;
  for(let i=0;i<du.length;i++){
   const punto=c.puntoTecnica({du,origen},i,i===du.length-1);
   assert.equal(punto.length,2);
   assert(punto.every(v=>Number.isFinite(v)&&v>=0&&v<=1));
   if(origen.length===du.length)assert.equal(punto,origen[i]);
  }
 }
}
console.log(especiales,'técnicas con un punto de emisión por pose.');

// Comprobar la dirección de la carga y el disparo en las formas ya fusionadas.
const formasGoku=Object.values(SCPACK.h.goku);
assert.equal(formasGoku.length,10);
for(const key of formasGoku){
 const [,,du,,,origen]=SCPACK.s[key].Tecnica_kame;
 assert.equal(du.length,origen.length);
 assert(du.length>=4);
 for(const t of [.45,.6,.75,.86]){
  const i=c.cuadroCarga({du},t);
  assert(origen[i][0]<.5,key+' debe cargar detrás de la cadera');
 }
 assert(origen.at(-1)[0]>.7,key+' debe lanzar hacia delante');
}
assert.equal(c.escalaCargaKame(-.75,.75),0);
assert(c.escalaCargaKame(-.2,.75)>.5);
assert.equal(c.retrocesoGolpe(0,.2),0);
assert.equal(c.retrocesoGolpe(.16,.2),4);
assert.equal(c.alturaVuelo(0,1),0);
const falso={R:[{},{},{},{}],contacto:2};
assert.equal(c.cuadroCombo(falso,{i:0,t:.03,preparacion:.1}),1);
assert.equal(c.cuadroCombo(falso,{i:1,n:2,t:.1,step:.1}),2);
assert.equal(c.cuadroCombo(falso,{i:1,n:2,t:.03,step:.1}),3);
assert.equal(c.cuadroCombo(falso,{i:2,n:2,salida:.12},.11),2);
assert.equal(c.cuadroCombo(falso,{i:2,n:2,salida:.12},.01),3);
console.log('Carga trasera y extensión en diez formas, contacto, retirada y recuperación correctos.');
assert.equal(c.cargaCompacta('piccolo','makanko'),false);
assert.equal(c.cargaCompacta('gohanmanga','makanko'),true);
assert.equal(c.cargaCompacta('vegetayardrat','finalflash'),true);
