const assert=require('node:assert/strict');
module.exports=async function(ev,call){
 const open=()=>ev("(()=>{const a=AS,p=a.P;p.need=1;a.dropGem(p.x,p.y,1);for(let n=0;n<12&&a.state==='play';n++)a.tick(.05);return a.state})()");
 const choices=()=>ev("[...document.querySelectorAll('#ups button')].map(b=>({t:b.dataset.choice,id:b.dataset.item,s:b.textContent}))");
 const delay=ms=>new Promise(r=>setTimeout(r,ms));
 await ev("AS.start('goku','kame');AS.P.iframe=1e5;AS.S.spawnT=100");
 assert.equal(await open(),'levelup');const initial=await choices();assert(initial.some(c=>c.t==='card'));assert(initial.some(c=>c.t==='sigup'&&c.s.includes('→')));assert.equal(new Set(initial.map(x=>x.t+x.id)).size,3);
 const old=await ev('AS.S.rerolls');await ev("document.querySelector('#luReroll').click()");assert.equal(await ev('AS.S.rerolls'),old-1);const second=await choices();assert.notDeepEqual(initial,second);
 await delay(350);await call('Input.dispatchKeyEvent',{type:'keyDown',key:'1',code:'Digit1',windowsVirtualKeyCode:49});await call('Input.dispatchKeyEvent',{type:'keyUp',key:'1',code:'Digit1'});assert.equal(await ev('AS.state'),'play');
 await call('Emulation.setDeviceMetricsOverride',{width:320,height:568,deviceScaleFactor:1,mobile:true});await call('Emulation.setTouchEmulationEnabled',{enabled:true});
 for(const stage of [0,1,2]){await ev("AS.start('goku','kame');AS.P.sigs=['kiblast','punch'];AS.P.sigB=[4,4];AS.P.cards="+(stage===0?'{}':stage===1?'{cd:1}':'{armor:1}')+";AS.P.iframe=1e5;AS.S.spawnT=100");
 assert.equal(await open(),'levelup');const cards=await choices(),master=cards.find(x=>x.t==='dominio');
 if(!stage){assert(!master);continue}assert(master);assert.equal(master.id,stage===1?'kiblast':'punch');
 const res=await ev("(()=>{const b=document.querySelector('[data-choice=dominio]'),r=b.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2,r.left>=0&&r.right<=innerWidth&&r.bottom<=innerHeight]})()");assert(res[2]);
 await call('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x:res[0],y:res[1]}]});await call('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});await delay(60);
 assert.equal(await ev('AS.P.dominio'),master.id);assert.equal(await open(),'levelup');assert(!(await choices()).some(x=>x.t==='dominio')); }
 await ev("AS.start('goku','kame')");assert.equal(await ev('!!AS.P.dominio'),false);
 const combat=await ev("(()=>{const run=dom=>{AS.start('goku','kame');const p=AS.P;p.sigs=['punch'];p.sigB=[4];p.dominio=dom;p.powT=0;p.iframe=1e5;const e=AS.spawnAt('saiba',12,0);e.hp=e.maxhp=1e6;e.dmg=e.spd=0;let hits;for(let i=0;i<180;i++){AS.tick(.034);if(p.combo&&!hits)hits=p.combo.n;if(hits&&e.hp<1e6)return [hits,true]}return [hits,false]};return [run(null),run('punch')]})()");assert.equal(combat[0][1],true);assert.equal(combat[1][1],true);assert.equal(combat[1][0],combat[0][0]+1);console.log('Combo real: '+JSON.stringify(combat));
 console.log('XP real: técnica/pasiva y cambio de cartas; 1 por teclado; dominio de proyectiles o combo según requisito; táctil a 320 px; único por partida y reinicio.');
};