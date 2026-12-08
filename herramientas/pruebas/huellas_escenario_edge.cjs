/* Prueba arte, huellas, recolocación y el joystick nativo con contactos reales CDP. */
'use strict';
const assert=require('node:assert/strict');
module.exports=async function comprobarHuellas(ev,call,capture){
 const report=await ev(`(()=>{const A=AS,{WORLD,DECOR,h2,ctx}=__world;
 const sets={kame:['kamehouse','palm','turtle','kametable'],paoz:['gokuhouse','fpine','ftree','rock'],budokai:['budokai','lantern','flag'],
 redribbon:['rrtower','rrfreight','rrbarrack','crate','barrel','car']};const objs=[],nonblocking=[],back=[],touch={};
 for(const [id,names] of Object.entries(sets)){A.start('goku',id);A.P.iframe=1e6;A.P.need=1e7;A.S.spawnT=999;const w=WORLD[id];
  for(const name of names){const asset=DECOR[name];let best=null,dd=Infinity;
   for(let y=-26;y<=26;y++)for(let x=-26;x<=26;x++){if(x*x+y*y>=dd||w.special(x,y)||w.decor(x,y,h2(x,y,3))!==asset)continue;const q=A.obstacle(x,y);if(q){best={q,x,y};dd=x*x+y*y}}
   if(!best)throw Error('Falta el objeto '+id+'/'+name);const {x,y,q}=best;
   const sx=x*16+8+(h2(x,y,4)*8|0)-asset.width/2,sy=y*16+8+(h2(x,y,6)*8|0)-asset.height/2;
   let ink=null;try{const px=Math.max(0,Math.floor(q.x-sx)-1),py=Math.max(0,Math.floor(q.y-sy)-1),pixels=asset.getContext('2d').getImageData(px,py,3,3).data;ink=Array.from(pixels).some((v,i)=>i%4===3&&v>100)}catch(e){throw Error(name+' sin acceso al pixel: '+e)}
   if(!ink)throw Error('Huella fuera del dibujo '+id+'/'+name);A.P.x=q.x;A.P.y=q.y+q.ry+18;A.place(A.P,5);window.__clock=performance.now();
   const prior=ctx.drawImage;let drawn=0;ctx.drawImage=function(src,...args){if(src===asset)drawn++;return prior.call(this,src,...args)};
   try{for(let i=0;i<24;i++)__step()}finally{ctx.drawImage=prior}
   if(!drawn)throw Error('No dibujado en la partida '+id+'/'+name);
   let sides=0;for(const [dx,dy] of [[-1,0],[1,0],[0,-1],[0,1]]){const r=5,o={x:q.x+(q.rx+r+8)*dx,y:q.y+(q.ry+r+8)*dy};if(A.solid(o.x,o.y,r))continue;
    const h=A.move(o,-dx*24,-dy*24,r);if(!h||A.solid(o.x,o.y,r)||dx*(o.x-q.x)+dy*(o.y-q.y)<0)throw Error('Atravesó '+id+'/'+name);sides++}
   if(sides<2)throw Error('Caras accesibles insuficientes '+name);
   const item=A.putPickup({k:'zeni',x:q.x,y:q.y});A.dropGem(q.x,q.y,2);const gem=A.gems().at(-1);
   if(A.solid(item.x,item.y,4)||A.solid(gem.x,gem.y,3))throw Error('Premio sólido '+name);
   for(const v of [item,gem]){A.P.x=v.x;A.P.y=v.y;A.place(A.P,5);A.tick(.32)}
   if(A.pickups().includes(item)||A.gems().includes(gem))throw Error('Premio atrapado '+name);
   const allowTop=[-2,0,2].some(k=>!A.solid(q.x+k,q.y-q.ry-4,0));
   if(!allowTop)throw Error('Techo o copa bloquea la base '+id+'/'+name);
   objs.push({id,name,sides,shape:q.round?'recta':'elipse',ink,drawn:!!drawn});
   if(!touch[id]||name==='kamehouse'||name==='gokuhouse'||name==='budokai'||name==='rrfreight')touch[id]={x:q.x,y:q.y,rx:q.rx,ry:q.ry,name}
  }
  // Cuatro vueltas por distintas arenas: transferencia -> salida real -> retorno a una posición transitable.
  let q=touch[id];A.P.x=q.x;A.P.y=q.y+q.ry+16;A.place(A.P,5);const origin={x:A.P.x,y:A.P.y};A.S.bossIdx=3;A.spawnBoss('raditz',false);
  if(!A.S.isl||A.solid(A.P.x,A.P.y,5))throw Error('Teletransporte de entrada bloqueado '+id);
  A.S.boss=null;A.enemies().splice(0);A.tick(3);if(A.S.isl||Math.hypot(A.P.x-origin.x,A.P.y-origin.y)>2||A.solid(A.P.x,A.P.y,5))throw Error('Regreso de portal bloqueado '+id);back.push(id);
 }
 const flat={kame:[16,-12],paoz:[10,17],budokai:[0,6],redribbon:[0,0]};for(const [id,[x,y]] of Object.entries(flat)){A.start('goku',id);
 const o={x:x*16+3,y:y*16+8};if(A.move(o,10,0,5)||Math.abs(o.x-(x*16+13))>.1)throw Error('Suelo convertido en muro '+id);nonblocking.push(id)}
 for(const [id,name] of [['bosque','fern'],['pradera','reed'],['tierra','crater'],['futuro','rubble']]){A.start('goku',id);const w=WORLD[id];let free=false;
 for(let y=-25;y<=25&&!free;y++)for(let x=-25;x<=25&&!free;x++){if(w.special(x,y)||w.decor(x,y,h2(x,y,3))!==DECOR[name])continue;if(A.obstacle(x,y))throw Error('Decoración blanda bloqueada '+name);free=true}
 if(!free)throw Error('Decoración de control no localizada '+name);nonblocking.push(name)}
 return {objs,nonblocking,back,touch}
 })()`);
 await call('Emulation.setTouchEmulationEnabled',{enabled:true,maxTouchPoints:2});
 await ev("window.__touchlog=[];for(const k of ['pointermove','pointerdown','pointerup','pointercancel'])document.addEventListener(k,e=>__touchlog.push([e.type,e.clientX,e.target.id]),true)");
 const touchCases=[];for(const [id,q] of Object.entries(report.touch))for(const side of [-1,1]){
  const started=await ev(`(()=>{AS.start('goku','${id}');AS.P.x=${q.x+side*(q.rx+13)};AS.P.y=${q.y};AS.P.iframe=1e6;AS.P.need=1e7;AS.S.spawnT=999;
   if(AS.solid(AS.P.x,AS.P.y,5))throw Error('Origen táctil bloqueado');return {x:AS.P.x,y:AS.P.y}})()`);
  const cx=441,cy=273;
  const point=async(type,dx=0,dy=0)=>{const expected=cx+dx,n=await ev('__touchlog.length');
   await call('Input.dispatchTouchEvent',{type,touchPoints:type==='touchEnd'?[]:[{x:expected,y:cy+dy,id:1,radiusX:2,radiusY:2}]});
   if(type==='touchMove')await ev(`new Promise((resolve,reject)=>{let tries=0;const delivered=()=>{if(__touchlog.slice(${n}).some(e=>e[0]==='pointermove'&&Math.abs(e[1]-${expected})<2))resolve(true);else if(++tries<100)setTimeout(delivered,10);else reject(Error('PointerMove no llegó al canvas'))};delivered()})`)
  };
  await point('touchStart');await point('touchMove',-side*70,0);
  const inward=await ev("AS.tick(.48);({x:AS.P.x,y:AS.P.y,solid:AS.solid(AS.P.x,AS.P.y,5),state:AS.state,freeze:AS.S.freeze,log:__touchlog.slice(-5)})");
  await point('touchMove',side*70,0);await ev("AS.tick(.46)");await point('touchEnd');
  const end=await ev("({x:AS.P.x,y:AS.P.y,solid:AS.solid(AS.P.x,AS.P.y,5),state:AS.state,freeze:AS.S.freeze,log:__touchlog.slice(-5)})");
  assert.ok(!inward.solid&&!end.solid,id);assert.ok(side*(started.x-inward.x)>1&&side*(inward.x-q.x)>=q.rx+4,id+'/'+q.name+' no paró en el borde: '+[side,started.x,inward.x]);
  assert.ok(side*(end.x-inward.x)>8,id+' no pudo alejarse tras el contacto '+JSON.stringify({side,started,inward,end,q}));touchCases.push(id+':'+side);
 }
 await call('Emulation.setTouchEmulationEnabled',{enabled:false});
 if(capture){await ev(`(()=>{AS.start('goku','kame');AS.P.x=8;AS.P.y=-12;AS.P.iframe=0;AS.S.spawnT=999;document.querySelector('#sCol').click();window.__clock=performance.now();for(let i=0;i<28;i++)__step();return 1})()`);await capture('hitboxes-kame');await ev("document.querySelector('#sCol').click()")}
 return  {objetos:report.objs,planos:report.nonblocking,portales:report.back,contactos:touchCases};
};
