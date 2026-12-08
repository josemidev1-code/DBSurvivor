/* Solo cuarto piso de Torre Músculo. Diseño ambiental original; no modifica el exterior Jingle.
   El portal anterior y la posición de retorno siguen siendo responsabilidad del motor. */
(function(root){
'use strict';
const HALF=208,WIDTH=HALF*2,tree=new Map();
const elementos=[[-5,-6,'ftree'],[0,-8,'ftree'],[6,-6,'ftree'],[-8,-3,'ftree'],[6,-2,'rock'],[-5,1,'rock'],[6,4,'ftree'],[-5,6,'ftree'],[1,7,'rock']].sort((a,b)=>a[1]-b[1]);
for(const [x,y,key] of elementos)tree.set((x+12)*32+y+12,key);
const piedras=[[-85,4,8,4],[-70,10,7,5],[-54,16,8,5],[-37,22,6,4]];
function alturaAgua(x,y){const bend=-63+7*Math.sin((y-1)*.059);return 1-Math.hypot((x-bend)/40,(y-6)/35)}
function losa(x,y){for(const [cx,cy,a,b] of piedras){const u=(x-cx)/a,v=(y-cy)/b;if(u*u+v*v<1)return true}return false}
function mojado(x,y){return alturaAgua(x,y)>.035&&!losa(x,y)}
function ruido(x,y,seed){let z=Math.imul(x,73856093)^Math.imul(y,19349663)^seed;z=Math.imul(z^z>>>13,1274126177);return(z^z>>>16)>>>0}
let papel;
function pintar(){
 const c=document.createElement('canvas');c.width=c.height=WIDTH;const g=c.getContext('2d'),img=g.createImageData(WIDTH,WIDTH),px=img.data;
 const tint=['25252b','463231','553a34','765142','a97452','cab087','bcac89','cbbe9c','b5a888','a69c7d','a29c75','8e9873','79916d','679376','538c79','4c897e','42827c','759b83','a4b9a2','88998a','708780','d4c8ad','8f7461','ced7b4','5d6654'].map(s=>[0,2,4].map(i=>parseInt(s.substring(i,i+2),16)));
 for(let j=0;j<WIDTH;j++)for(let i=0;i<WIDTH;i++){const x=i-HALF,y=j-HALF,r=Math.hypot(x,y),n=ruido(x,y,331),bed=alturaAgua(x,y),moss=Math.sin(x*.038+y*.018)+.7*Math.cos(y*.049-x*.021),p=(j*WIDTH+i)*4;
  let k=0;
  if(r<184&&r>169){const lap=Math.floor(r);k=lap>180?2:lap===180||lap===171?1:lap===179?4:3;
   if(k===3&&((x+y*2+Math.floor(y/15)*13)%41===0))k=2}
  else if(r<=169){const xcam=x*.065+Math.sin(y*.037)*.47;
   k=moss>1.0?10:7;if(moss>1.42)k=11;if(n%83===0)k=k===7?6:9;
   // Gravel combed around the pool; it stays calm behind fighters, with no flash or animated full-screen texture.
   if(bed>-.52&&bed<-.14&&(Math.floor((bed+.52)*60)%6===1)&&n%7!==0)k=8;
   if(moss<.35&&y>55&&n%9===1&&Math.sin(xcam)>.94)k=6;
   if(bed>-.105)k=bed<-.04?9:bed<.025?18:bed<.07?17:bed<.2?14:bed<.52?15:16;
   if(bed>.15&&n%193===0)k=17;
   if(bed>-.02&&losa(x,y))k=(n%7===2?18:19);
  }
  const col=tint[k];px[p]=col[0];px[p+1]=col[1];px[p+2]=col[2];px[p+3]=255;
 }
 g.putImageData(img,0,0);
 const box=(x,y,w,h,color)=>{g.fillStyle=color;g.fillRect(HALF+x,HALF+y,w,h)};
 // Screened north gallery: beams, paper panels and an inset doorway make the room read as an interior.
 for(let x=-108;x<108;x++){
  const base=-Math.round(Math.sqrt(166*166-x*x)),t=(x+108)%24;
  box(x,base-22,1,25,'#4e3933');box(x,base-20,1,16,t<3?'#725247':t<5?'#95694d':'#cbbe9c');
  if(t>4){box(x,base-14,1,1,'#a18260');box(x,base-8,1,1,'#a18260');if(t===14)box(x,base-20,1,17,'#987456')}
  box(x,base-3,1,5,'#805b43');box(x,base+1,1,2,'#483b34');
 }
 box(-23,-183,46,3,'#493733');box(-20,-180,40,17,'#724d3e');box(-15,-178,30,13,'#c3ab84');
 for(const x of [-14,-6,2,10,15])box(x,-178,1,13,'#997653');
 box(-15,-173,30,1,'#9b7955');box(-1,-179,3,16,'#654c3e');box(-21,-163,42,3,'#9a7359');box(-19,-160,38,2,'#b49573');
 // Small beds of reeds and inset gravel; no artificial wall around the pool.
 for(const [x,y] of [[-98,-8],[-95,-11],[-87,36],[-73,41],[-40,-20],[-44,-18]]){
  box(x,y,1,5,'#577861');box(x-2,y+2,1,2,'#62896a');box(x+1,y-1,1,3,'#71916e')}
 // A short plank approach and drainage joints are part of the ground, not invisible colliders.
 for(let y=116;y<161;y+=6){const w=Math.max(9,Math.floor(25-(159-y)*.12));box(-w,y,w*2,5,'#9c7d5e');box(-w,y,w*2,1,'#b29b74');box(-w+4+(y%9),y+3,5,1,'#8e735a')}
 return c
}
function draw(ctx,I,cx,cy,vw,vh,time,D,drawProp){
 if(!papel)papel=pintar();ctx.fillStyle='#25252b';ctx.fillRect(0,0,vw,vh);ctx.drawImage(papel,Math.round(I.x-cx)-HALF,Math.round(I.y-cy)-HALF);
 const ox=Math.round(I.x-cx),oy=Math.round(I.y-cy),phase=Math.floor(time*1.5)%4;
 ctx.fillStyle='#70a89a';for(const [x,y] of [[-76,-4],[-58,28],[-43,-7]])ctx.fillRect(ox+x+phase,oy+y,3,1);
 for(const [x,y,key] of elementos){const d=D[key];if(d)drawProp(d,ox+x*16+8-d.width/2,oy+y*16+8-d.height/2,time)}
}
root.JardinMurasaki=Object.freeze({
 encuentro:(mapa,id,indice,infinito)=>!infinito&&mapa==='musculo'&&id==='murasakiB'&&indice===1,
 arena:Object.freeze({map:'musculo',name:'TORRE MÚSCULO · JARDÍN 4.º',jardinMurasaki:true}),draw,mojado,
 decor:(x,y,D)=>Math.abs(x)>11||Math.abs(y)>11?null:D[tree.get((x+12)*32+y+12)]||null
});
})(window);
