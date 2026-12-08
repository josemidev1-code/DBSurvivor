const a=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const m=vm.runInNewContext(fs.readFileSync(path.join(__dirname,'../../02 - Código del juego/nappa_yermo.js'),'utf8')+';NAPPA_YERMO');
const b={x:0,y:0,u:1,v:0},at=d=>m.PRE+(d-m.INI)/(m.FIN-m.INI)*m.AVANCE;
for(const d of [10,23,70,122]){const h=m.semiancho(d),t=at(d);a.equal(m.barrido(b,d,h,t-.007,t),true);a.equal(m.barrido(b,d,h+.01,t-.007,t),false);a.equal(m.barrido(b,d,0,.2,.3),false);a.equal(m.barrido(b,d,0,2,2.1),false)}
a.equal(m.barrido(b,9.99,0,1.04,1.12),false);a.equal(m.barrido(b,122.01,0,1.57,1.59),false);
const I={x:0,y:0,from:'tierra',tierraNappa:true};const e={type:'nappa',boss:true},s={map:'tierra',bossIdx:2,isl:I};a(m.es(e,s));for(const q of [{...s,map:'vegetasei'},{...s,bossIdx:3},{...s,endless:true},{...s,isl:{...I,tierraNappa:false}},{...s,isl:{...I,from:'gizard'}}])a(!m.es(e,q));a(!m.es({...e,type:'nappaE'},s));a(!m.es({...e,boss:false},s));
let total=0;for(const hz of [15,30,60,120])for(const variante of ['quieto','lado','detras','tarde','invulnerable','aturdido','muerto','encajonado']){
 const jefe={x:0,y:0,r:8,dmg:12},p={x:72,y:0},dt=1/hz;let golpes=0,intento=0,stun=false;
 for(let f=0;f<4.2*hz;f++){const b=jefe.frenteYermo?.onda;
  if(b&&b.t>.35&&variante==='lado')p.y=Math.min(46,p.y+65*dt);
  if(b&&b.t>.45&&variante==='detras')p.x=-3;
  if(b&&b.t>.15&&variante==='tarde')p.y=b.t<at(72)+.15?35:0;
  if(b&&b.t>.6&&(variante==='aturdido'||variante==='muerto')){if(variante==='muerto')jefe.dead=true;else jefe.stun=.9;stun=true}
  m.tick(jefe,dt,p,I,166,()=>variante==='encajonado',()=>{},()=>{intento++;if(variante==='invulnerable')return false;golpes++;return true})
 }a.equal(golpes,variante==='quieto'?1:0,[hz,variante,golpes]);if(variante==='invulnerable')a.equal(intento,1);if(variante==='encajonado')a.equal(jefe.frenteYermo.cuenta,0);if(stun)a.equal(jefe.frenteYermo.onda,null);total++}
console.log('OK: 120/60/30/15 Hz; '+total+' combinaciones, 2 extremos, ancho exacto, retaguardia y frente ya pasado, aturdimiento/KO/invulnerabilidad, sin ruta y exclusiones.');
