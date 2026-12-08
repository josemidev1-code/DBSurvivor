const assert=require('node:assert/strict');
module.exports=async function comprobarSupervivencia(ev){
  const formas=await ev(`(()=>{const A=AS,save=A.loadSave();save.formas={goku:1};save.sel='goku';save.selForm={goku:0};
    document.querySelector('[data-k=roster]').click();document.querySelector('#rFormR').click();
    const opc=document.querySelector('#rPlayForm');const heredada=opc.textContent;opc.click();
    A.start('goku','kame');const inicioPagado=A.P.form;
    save.selForm.goku=2;A.start('goku','kame');const inicioVista=A.P.form,tickets=save.tickets;
    A.P.lvl=19;A.tick(.1);const antes=A.P.form;A.P.need=1;A.dropGem(A.P.x,A.P.y,1);
    for(let i=0;i<5;i++){A.tick(.1);if(A.state==='levelup')A.pick(0)}
    return {heredada,inicioPagado,inicioVista,antes,nivel:A.P.lvl,forma:A.P.form,sinCobrar:save.tickets===tickets}
  })()`);assert.match(formas.heredada,/JUGAR COMO/);assert.equal(formas.inicioPagado,1);
  assert.equal(formas.inicioVista,0);assert.equal(formas.antes,0);assert.equal(formas.nivel,20);assert.equal(formas.forma,1);assert(formas.sinCobrar);
  const first=await ev(`(()=>{
    const A=window.AS;A.start('goku','kame');const p=A.P,s=A.S;
    p.iframe=5000;p.need=1e8;
    for(let i=0;i<4;i++){const e=A.spawnAt('saiba',25+i*5,10);e.hp=e.maxhp=1e6;e.spd=0;e.dmg=0}
    const seen=new Set();for(let i=0;i<200;i++){A.tick(0.10);if(p.lastSig!=null)seen.add(p.lastSig)}
    return {map:s.map,state:A.state,tech:[...seen].sort(),initialSlots:p.sigU}
  })()`);
  assert.equal(first.map,'kame');assert.equal(first.state,'play');assert.equal(first.initialSlots,2);assert.deepEqual(first.tech,[0,1]);
  const wave=await ev(`(()=>{const A=AS;A.start('goku','kame');A.S.t=64.99;A.S.minute=1;A.tick(.04);return {name:A.S.banner?.text,n:A.enemies().filter(x=>x.type==='saiba').length}})()`);
  assert.equal(wave.name,'DESEMBARCO EN KAME HOUSE');assert(wave.n>=8);
  const boss=await ev(`(()=>{const A=AS;A.S.t=899.99;A.S.bossIdx=4;A.tick(.04);return {active:!!A.S.boss?.boss,final:A.S.boss?.final,count:A.S.bossIdx}})()`);
  assert.deepEqual(boss,{active:true,final:true,count:5});
  // Un único impacto basta en este escenario de integración. El motor causa el golpe, suelta el cofre y concede la victoria.
  const final=await ev(`(()=>{const A=AS,p=A.P,s=A.S,e=s.boss;p.iframe=1e5;p.need=1e8;
    e.x=p.x+12;e.y=p.y;e.hp=1;e.spd=0;e.dmg=0;e.powT=0;
    for(let i=0;i<500&&document.querySelector('#end').hidden;i++){
      if(A.state==='levelup'){A.pick(0)}else{A.tick(.1)}
    }
    const inf=[...document.querySelectorAll('#endBtns button')].find(b=>b.textContent.includes('INFINITO'));
    const victory=s.won&&!!inf&&!document.querySelector('#end').hidden;
    if(victory)inf.click();
    return {victory,endless:s.endless,state:A.state}
  })()`);assert.deepEqual(final,{victory:true,endless:true,state:'play'});
  const only=await ev(`(()=>{document.querySelector('#sTecnicas').click();const A=AS;A.start('goku','kame');A.P.iframe=5000;A.P.need=1e8;
    const e=A.spawnAt('saiba',20,10);e.hp=e.maxhp=1e6;e.spd=0;e.dmg=0;
    const seen=new Set();for(let i=0;i<180;i++){A.tick(.10);if(A.P.lastSig!=null)seen.add(A.P.lastSig)}
    return [...seen]})()`);assert.deepEqual(only,[0]);
  const choices=await ev(`(()=>{const A=AS;A.start('goku','kame');A.S.pending=1;A.P.lvl=3;A.tick(.1);
    const cards=[...document.querySelectorAll('#ups button')];
    const tags=cards.map(b=>b.querySelector('em')?.textContent);
    const passive=cards.find(b=>b.querySelector('em')?.textContent==='PASIVA');
    passive?.click();return {tags,accepted:Object.values(A.P.cards).some(n=>n>0),state:A.state}})()`);
  assert.ok(choices.tags.includes('ATAQUE'));assert.ok(choices.tags.includes('PASIVA'));assert.equal(choices.accepted,true);assert.equal(choices.state,'play');
  const kits=await ev('AS.auditKits()');assert(kits.length>0);
  for(const k of kits){assert(k.tecnicas.length>=2,k.id);assert(k.tecnicas.every(t=>!!t.nombre),k.id);}
  const sin=kits.filter(k=>!k.listaExplicita);
  console.log(kits.length+' personajes visibles, '+(kits.length-sin.length)+' con lista declarada; sin lista: '+sin.map(k=>k.id).join(', '));
  if(process.argv.includes('--exportar-kits')){
    const fs=require('node:fs'),path=require('node:path');
    const root=path.resolve(__dirname,'../..'),docs=fs.readdirSync(root).find(x=>x.startsWith('01 -'));
    const filas=kits.sort((a,b)=>a.id.localeCompare(b.id)).map(k=>'| '+k.nombre+' ('+k.id+') | '+(k.listaExplicita?'Declarada':'Provisional')+' | '+k.tecnicas.map(t=>t.nombre).join(' · ')+' |');
    fs.writeFileSync(path.join(root,docs,'AUDITORIA_KITS_JUGABLES.md'),['# Técnicas del plantel jugable','',
      'Inventario del juego real generado con comprobar_plantel_edge.cjs --supervivencia --exportar-kits. Una lista declarada puede ser compartida entre variantes o todavía contener ataques genéricos. No certifica fidelidad a la serie, ni la coreografía de poses. Las creaciones de aficionados no se consideran canon.','',
      '| Personaje | Lista | Técnicas jugables por orden |','|---|---|---|',...filas,''].join('\n'));
  }
  console.log('Kame House: rotaciÃ³n de dos tÃ©cnicas y modo exclusivo, desembarco y quinto jefe final verificados en Edge.');
};
