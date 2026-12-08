/* Terreno de autor para dos escenarios. La misma geometría gobierna el atlas y la pisada.
   Sin red, Canvas de terceros ni objetos por enemigo. Generar arte: node herramientas/montar_rutas.cjs */
(function(root,make){
  const api=make(); if(typeof module==='object'&&module.exports)module.exports=api;else root.RUTAS_MAPA=api;
})(typeof window==='object'?window:globalThis,function(){
'use strict';
const BOX={kame:[-31,-20,62,47],paoz:[-19,-12,39,39]};
// Islas del maestro, del entrenamiento (SE) y de las palmeras (O).
const shores=[[.5,-1.15,8.35,6.65],[13.2,8.2,6.6,4.35],[-13.65,3.8,4.4,3.3]];
const spits=[[-12.6,3.5,-4.7,1.8,1.25],[4.3,1.25,12.25,7,1.47],[.5,4.2,3.6,9,1.26],[3.6,9,11.3,9.25,1.26]];
const trail=[[-12,0,-6,-3.15],[-6,-3.15,2,-1.15],[2,-1.15,10,1.1],[10,1.1,10,21],[10,21,3.5,21.6],[3.5,21.6,-7.7,13],[-7.7,13,-10,8],[-10,8,-10,-1.7]];
function distance(x,y,a,b,c,d){const dx=c-a,dy=d-b,t=Math.max(0,Math.min(1,((x-a)*dx+(y-b)*dy)/(dx*dx+dy*dy)));return Math.hypot(x-a-dx*t,y-b-dy*t)}
function coast(x,y){
 let h=-100;for(const [a,b,rx,ry] of shores)h=Math.max(h,(1-Math.hypot((x-a)/rx,(y-b)/ry))*ry);
 for(const [a,b,c,d,r] of spits)h=Math.max(h,r-distance(x,y,a,b,c,d));
 return h+.18*Math.sin(x*1.16+y*.41)+.10*Math.cos(y*1.47-x*.37)+.15*Math.sin(x*.45-y*.68)
}
function path(x,y){let s=100;for(const [a,b,c,d] of trail)s=Math.min(s,distance(x,y,a,b,c,d));return s}
function river(x){return Math.sin(x/7)*5+Math.sin(x/17)*4+10}
// Crossings cover the river through its whole width PLUS both banks (tiles sampled at integer coordinates in WORLD).
function crossing(x,y){if(x>=8.75&&x<=11.25&&y>=14.9&&y<20.5)return 1;if(x>=-11.35&&x<=-8.65&&y>=.95&&y<7.8)return 2;return 0}
function within(id,x,y){const [l,t,w,h]=BOX[id];return x>=l&&y>=t&&x<l+w&&y<t+h}
const weather={
 kame:['spray','#a9d8da','#e1efca'],paoz:['leaf','#709851','#a0ac65'],budokai:['dust','#c7b995','#dbcaa6'],redribbon:['dust','#8f9881','#a6a891'],
 musculo:['snow','#b8d3df','#e3edf3'],desierto:['dust','#c49765','#dcb887'],bosque:['leaf','#72a353','#a1b168'],tierra:['dust','#b89263','#ccaf80'],
 pradera:['seed','#a7b976','#dbc793'],gizard:['dust','#c09567','#dac299'],kaio:['leaf','#a4bc6c','#d0cb89'],namek:['spore','#87c1ab','#abdaca'],
 yardrat:['spore','#aca6d4','#c9badd'],vegetasei:['ember','#cb896b','#deaf72'],capsule:['dust','#adb4bb','#c6bdad'],futuro:['ash','#8e8d92','#a9a6a3'],
 arena:['dust','#afaa8a','#c3bc9c'],lookout:['cloud','#c7dae3','#eeeeda'],time:['sparkle','#abb4c1','#d2cdbd'],kaioshin:['spore','#95b3a5','#c6c8a9'],
 infierno:['ember','#ce897a','#e4a77d'],volcan:['ember','#cd8864','#d6ab72'],bills:['sparkle','#aa9db9','#cab5c9'],poder:['ash','#908998','#a7a4ac']
};
function install({WORLD,TILES,DECOR,ctx,h2}){
 const atlas=rootAtlas();
 DECOR.kametable=patio();
 for(const id of ['kame','paoz']){
   const w=WORLD[id],old={...w},[l,t,width,height]=BOX[id],cells=new Int8Array(width*height),wet=new Uint8Array(width*height),routes=new Uint8Array(width*height);
   const img=new Image();img.src=atlas[id];const index=(x,y)=>(y-t)*width+x-l;
   // 0 original; 1 dry route; 2 dry land; 3 water. No trigonometry, allocation or atlas reads in movement/AI.
   for(let y=t;y<t+height;y++)for(let x=l;x<l+width;x++){
     const n=index(x,y),cx=x+.5,cy=y+.5;
     if(id==='kame'){const e=coast(cx,cy);if(e> -8.0){cells[n]=e>0?2:3;wet[n]=e<=0;routes[n]=e>0&&e<1.6}}
     else{const bridge=crossing(cx,cy),road=path(cx,cy)<1.70;
       if(bridge||road){cells[n]=bridge?1:2;wet[n]=!bridge&&Math.abs(y-river(x))<1.6;routes[n]=1}}
   }
   const cell=(x,y)=>within(id,x,y)?cells[index(x,y)]:0;
   w.wet=(x,y)=>cell(x,y)?!!wet[index(x,y)]:old.wet(x,y);
   w.special=w.wet;
   w.tile=(x,y,sx,sy,f)=>{
     const n=cell(x,y);
     if(!within(id,x,y)){old.tile(x,y,sx,sy,f);return}
     if(id==='kame'&&n===3)ctx.drawImage(TILES.sea[(f+((x+y)&1))%4],sx,sy);
     else if(id==='paoz'||n===0||!img.complete||!img.naturalWidth)old.tile(x,y,sx,sy,f);
     if(img.complete&&img.naturalWidth&&(id==='kame'||n===1||n===2)){
       if(id!=='paoz'||n===1||!w.wet(x,y))ctx.drawImage(img,(x-l)*16,(y-t)*16,16,16,sx,sy,16,16)
     }
     if(id==='kame'&&n===3&&h2(x,y,87)<.11){ctx.fillStyle=f&1?'#96d9d3':'#80c9ce';ctx.fillRect(sx+3+f,sy+8,3,1)}
   };
   w.decor=(x,y,v)=>{
     if(!within(id,x,y))return old.decor(x,y,v);
     if(id==='kame'){
       if(x===0&&y===-5)return DECOR.kamehouse;if(x===3&&y===2)return DECOR.turtle;
       if(x===-3&&y===-2)return DECOR.kametable;
       if((x===-5&&y===-4)||(x===5&&y===-2)||(x===-14&&y===3)||(x===14&&y===6)||(x===15&&y===8))return DECOR.palm;
       if(cell(x,y))return null
     }else{
       if(x===2&&y===-4)return DECOR.gokuhouse;
       if(routes[index(x,y)]||Math.abs(x-2)<4&&Math.abs(y+4)<3)return null
     }
     return old.decor(x,y,v)
   }
 }
}
// Mueble exterior propio a escala del resto del decorado. La huella solo ocupa la base.
function patio(){
 const c=document.createElement('canvas');c.width=26;c.height=19;const g=c.getContext('2d');
 function p(x,y,w,h,color){g.fillStyle=color;g.fillRect(x,y,w,h)}
 p(2,15,20,2,'rgba(48,64,43,.26)');p(5,17,14,1,'rgba(48,64,43,.18)');
 for(const [x,y] of [[2,9],[18,11]]){p(x,y,5,6,'#665847');p(x+1,y+1,3,2,'#d7c6a5');p(x,y+3,6,2,'#aa8d64');p(x+1,y+5,1,3,'#695e4a');p(x+4,y+5,1,3,'#695e4a')}
 p(11,10,3,6,'#766347');p(9,15,7,1,'#655943');p(7,6,10,6,'#907759');p(5,7,14,3,'#907759');
 p(7,6,10,1,'#f3d9ac');p(6,7,12,2,'#ddc092');p(8,9,9,1,'#c8a47f');
 p(12,4,3,3,'#bb6943');p(12,4,3,1,'#f1c77d');p(13,2,1,2,'#796d42');
 return c
}
function rootAtlas(){return window.RUTAS_ATLAS}
return {BOX,coast,path,river,crossing,within,weather,install}
});
