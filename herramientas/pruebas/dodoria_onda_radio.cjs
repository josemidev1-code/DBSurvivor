const fs=require('node:fs'),vm=require('node:vm'),path=require('node:path'),assert=require('node:assert/strict');
const ctx={};vm.runInNewContext(fs.readFileSync(path.resolve(__dirname,'../../02 - Código del juego/dodoria_onda_namek.js'),'utf8')+';this.H=DODORIA_NAMEK',ctx);const H=ctx.H;
const I={x:0,y:0,from:'namek',map:'namek',namekDodoria:true},e0={type:'dodoria',boss:true,x:63,y:0,dmg:12},s={map:'namek',isl:I,bossIdx:1};
assert(H.es(e0,s));for(const q of [{...s,isl:{...I,namekDodoria:false}},{...s,isl:{...I,from:'kame'}},{...s,isl:null},{...s,endless:true},{...s,bossIdx:2},{...s,map:'yardrat'}])assert(!H.es(e0,q));assert(!H.es({...e0,type:'ginyuB'},s));
function intento(off,accion,hz){const e={...e0},p={x:0,y:0};let intentos=0,hits=0,cambios=0,cd=null,aviso=null,ciclos=[],hp=0,now=0;
 for(let f=0;f<hz*11;f++){const a=e.ondaNamek?.tiro;if(a&&a.t>.2&&cambios===0){cambios++;p.y=off;if(accion==='stun')e.stun=1;if(accion==='ko')e.dead=true}
  if(e.dead||e.stun>0){H.tick(e,1/hz,p,I,166,()=>false,()=>{},()=>{throw Error('daño cancelado')});assert.equal(e.ondaNamek.tiro,null);break}
  H.tick(e,1/hz,p,I,166,()=>false,()=>{},d=>{intentos++;if(accion==='inmune')return false;hp+=d;hits++;return true});now+=1/hz;
  const b=e.ondaNamek?.tiro;if(b&&b!==aviso){aviso=b;ciclos.push(now)}if(b&&cambios===1&&ciclos.length===1){assert.equal(b.x,0);assert.equal(b.y,0)}
  if(ciclos.length>1){cd=ciclos[1]-ciclos[0];break}
 }return {intentos,hits,hp,cd}}
for(const hz of [15,30,60,120]){let r=intento(H.R,'',hz);assert.equal(r.hits,1);assert.equal(r.hp,15);assert(r.cd>=H.GOLPE+H.VUELTA+H.CD-.001);
 assert.equal(intento(H.R+.01,'',hz).intentos,0);assert.equal(intento(0,'inmune',hz).hits,0);assert.equal(intento(0,'ko',hz).intentos,0);assert.equal(intento(0,'stun',hz).intentos,0)}
assert.equal(H.puedeSalir(0,0,I,166,(x,y)=>Math.hypot(x,y)>12),false);assert.equal(H.puedeSalir(160,0,I,166,()=>false),true);
console.log('OK: 15/30/60/120 Hz; radio 22 inclusive/22,01 fuera; impacto único instantáneo; aviso inmóvil, aturdimiento/KO/invulnerabilidad y recarga; si no cabe una esquiva no se prepara la onda.');
