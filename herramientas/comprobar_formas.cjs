/* Formas por nivel y compatibilidad con los deseos antiguos ya pagados. */
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const src=fs.readFileSync(path.join(__dirname,'..','02 - Código del juego','script.js'),'utf8');
function section(a,b){const x=src.indexOf(a),y=src.indexOf(b,x);assert.ok(x>=0&&y>x);return src.slice(x,y)}
let save={tickets:4,formas:{triple:1}};
const H={};for(const [id,n] of Object.entries({ninguna:1,unica:2,dos:3,triple:4,cinco:6}))H[id]={forms:Array.from({length:n},(_,i)=>'F'+i)};
const c=vm.createContext({Math,HEROES:H,loadSave:()=>save,clamp:(v,a,b)=>Math.max(a,Math.min(v,b)),stats:()=>({maxhp:100}),cam:{},burst(){},sfx(){}});
vm.runInContext(section('function nivelForma','// moves:')+section('function formasAbiertas','// ---------- fin del deseo')+section('function checkForm()', '// ---------- update ----------').split("['#ffd23f','#ffffff','#fff6a8'])}}")[0]+"['#ffd23f','#ffffff','#fff6a8'])}}",c);
for(const [id,pairs] of Object.entries({ninguna:[[100,0]],unica:[[29,0],[30,1]],dos:[[19,0],[20,1],[39,1],[40,2]],triple:[[20,1],[30,2],[40,3]],cinco:[[60,5]]})){
 c.S={hid:id,forms:0};c.P={form:0,startForm:0};
 for(const [lvl,form] of pairs){c.P.lvl=lvl;c.checkForm();assert.equal(c.P.form,form,id+' en nivel '+lvl)}
}
assert.equal(c.formaInicial('triple',1),1);assert.equal(c.formaInicial('triple',2),0);assert.equal(c.formaInicial('triple',-1),0);
c.S={hid:'triple',forms:0};c.P={form:1,startForm:1,lvl:1};c.checkForm();assert.equal(c.P.form,1);
assert.deepEqual(save,{tickets:4,formas:{triple:1}});
console.log('Formas: inicio base y deseo heredado; niveles 20/30/40 y extensiones; sin cobros ni pérdida de formas.');
