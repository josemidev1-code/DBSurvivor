const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),p=require('node:path');
const H=vm.runInNewContext(fs.readFileSync(p.join(__dirname,'../../02 - Código del juego/brazo_majunior.js'),'utf8')+';BRAZO_MAJUNIOR');
const tab={L1:[[-27,-17.5]],L2:[[-39,-17.5]],R1:[[27,-17.5]],R2:[[39,-17.5]]};const I={x:0,y:0,map:'budokai',from:'budokai',budokaiMaJunior:true};
const s={isl:I,map:'budokai',bossIdx:1,endless:false},ent={boss:true,type:'piccoloB'};assert(H.es(ent,s));
for(const [e,v] of [[ent,{...s,endless:true}],[ent,{...s,bossIdx:2}],[ent,{...s,map:'lookout'}],[ent,{...s,isl:{...I,budokaiMaJunior:false}}],[{type:'piccoloB',boss:false},s],[{type:'vegetaB',boss:true},s]])assert(!H.es(e,v));
for(const t of [0,H.PRE,H.PRE+H.MED,H.PRE+H.MED+H.LARGO+.02])assert(H.gestoSinAura({brazo23:{agarre:{t}}}));assert(!H.gestoSinAura({}));assert(!H.gestoSinAura({brazo23:{agarre:{t:H.PRE+H.MED+H.LARGO+H.VUELTA+.001}}}));
let variantes=0;
for(const hz of [15,30,60,120])for(const dir of [-1,1])for(const modo of ['quieto','manoMedia','demasiadoLejos','espalda','arriba','despues','inmune','aturdido','muerto','sinSalida']){
 const dt=1/hz,e={x:0,y:3.5,r:9,dmg:12},q={x:39*dir,y:0};
 let intentos=0,danos=0,ultimo=null,sinTiron=true,acum=0,antes=0;const mover=(o,dx,dy)=>{o.x+=dx;o.y+=dy;if(o===q)acum+=Math.abs(dx)};
 for(let i=0;i<5*hz;i++){const a=e.brazo23?.agarre;
  if(a){if(a.t>.32&&modo==='manoMedia')q.x=27*dir;
   if(a.t>.32&&modo==='demasiadoLejos')q.x=50*dir;if(a.t>.32&&modo==='espalda')q.x=-39*dir;
   if(a.t>.32&&modo==='arriba')q.y=-16;if(a.t>.12&&modo==='despues')q.y=a.t<H.PRE+H.MED+H.LARGO+.02?19:0;
   if(a.t>.35&&modo==='aturdido')e.stun=1;if(a.t>.35&&modo==='muerto')e.dead=true
  }
  H.tick(e,dt,q,I,166,()=>modo==='sinSalida',mover,()=>{assert(e.brazo23.agarre.t>=H.PRE);intentos++;if(modo==='inmune')return false;danos++;return true},tab);
  if(!danos&&acum!==0)sinTiron=false;if(!ultimo&&e.brazo23.agarre)ultimo=e.brazo23.agarre;
  if(ultimo&&!e.brazo23.agarre)break
 }
 assert.equal(danos,['quieto','manoMedia'].includes(modo)?1:0,[modo,hz,dir,danos]);assert.equal(intentos,modo==='inmune'?1:danos);
 assert(sinTiron&&acum<=3.00001);if(danos)assert(acum>0);if(modo==='sinSalida')assert.equal(e.brazo23.cuenta,0);variantes++}
console.log('PASS: '+variantes+' combinaciones de tiempo, sentido, manos y cancelación. Sin daño detrás, al pasar la punta, al esquivar, en la retirada ni sin salida; tirón <=3 y tras golpe.');
