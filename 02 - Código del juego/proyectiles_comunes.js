// Efectos originales de ki genérico. Una imagen precalculada por dirección/fase y un solo blit por bala.
const KI_COMUN=(()=>{
 const defs={
  pulso:{i:0,r:4,cx:12,cy:4,colors:['','#3e2d38','#de8536','#ffce63','#fff4ba'],rows:[
   '           ooo','         oommmoo','     oooommhhhhoo','  ooommhhhccchhho','oommmhhccccccchho',
   '  ooommhhcccchhho','     oooommhhhhoo','         oommmoo','           ooo']},
  rafaga:{i:1,r:4,cx:9,cy:3,colors:['','#3c3048','#e89542','#ffdf81','#fff7cd'],rows:[
   '    ooooooo',' ooommmmhhhoo','   oohhcccccho','      oohccchho','   oohhcccccho',' ooommmmhhhoo','    ooooooo']},
  hostil:{i:2,r:3,cx:7,cy:4,colors:['','#492637','#ce4f46','#ff9860','#ffe3aa'],rows:[
   '       o','    o oho','   omohcho',' oohmhc cho','ohmmoh   cho',' oohmhc cho','   omohcho','    o oho','       o']}
 };
 const ink={o:1,m:2,h:3,c:4};
 const motion=typeof matchMedia==='function'?matchMedia('(prefers-reduced-motion: reduce)'):null;
 const quiet=photo=>Boolean(photo||motion?.matches);
 const cache=new Array(96),dirs=16;const hits=new WeakMap(),hitCap=10;
 function player(id){return id==='kiblast'?'pulso':id==='renzoku'?'rafaga':null}
 function bake(kind,dir,phase){const d=defs[kind],size=35,mid=size>>1;
  const cv=document.createElement('canvas');cv.width=cv.height=size;const g=cv.getContext('2d'),img=g.createImageData(size,size),data=img.data;
  const a=dir*Math.PI*2/dirs,co=Math.cos(a),si=Math.sin(a),rgb=d.colors.map(c=>c?[parseInt(c.slice(1,3),16),parseInt(c.slice(3,5),16),parseInt(c.slice(5,7),16)]:null);
  for(let y=0;y<size;y++)for(let x=0;x<size;x++){
   const dx=x-mid,dy=y-mid,xx=Math.round(dx*co+dy*si)+d.cx,yy=Math.round(-dx*si+dy*co)+d.cy;
   let tone=ink[(d.rows[yy]||'')[xx]];
   // El latido desplaza un reflejo interno, sin cambiar el tamaño del núcleo ni alternar el brillo global.
   if(phase&&tone===3&&xx===d.cx-2&&yy===d.cy-1)tone=4;
   if(phase&&tone&&xx<d.cx-6&&((xx+yy)&1)&&kind!=='hostil')tone=0;
   if(!tone)continue;const i=(y*size+x)*4,v=rgb[tone];data[i]=v[0];data[i+1]=v[1];data[i+2]=v[2];data[i+3]=255
  }
  g.putImageData(img,0,0);return cv
 }
 function draw(g,kind,p,x,y,time,w,h,photo){const def=defs[kind];if(!def)return false;
  const scale=p.r/def.r;if(!(scale>0))return true;const over=18*scale;
  if(x < -over||y < -over||x>w+over||y>h+over)return true;
  const dir=(Math.round(Math.atan2(p.vy,p.vx)*dirs/(Math.PI*2))+dirs)%dirs,phase=quiet(photo)?0:((time*6|0)&1);
  const key=((def.i*dirs+dir)<<1)|phase;const im=cache[key]||(cache[key]=bake(kind,dir,phase));
  const size=im.width*scale;
  g.drawImage(im,Math.round(x-(im.width>>1)*scale),Math.round(y-(im.height>>1)*scale),size,size);return true
 }
 function hit(S,x,y,vx,vy,enemy){let a=hits.get(S);if(!a){a=[];hits.set(S,a)}if(a.length>=hitCap)return false;
  const n=Math.hypot(vx,vy)||1;a.push({x,y,nx:vx/n,ny:vy/n,t:S.t,enemy});return true}
 function contacts(g,S,X,Y,photo){const a=hits.get(S);if(!a||!a.length)return;photo=quiet(photo);g.save();
  for(let i=a.length-1;i>=0;i--){const q=a[i],t=S.t-q.t;if(t>=.13){a.splice(i,1);continue}
   const r=photo?3:2+t*46,x=Math.round(X(q.x)),y=Math.round(Y(q.y));
   g.fillStyle=photo?'#614454':q.enemy?'#ffac80':'#ffdd8a';for(const side of [-1,1]){const xx=x-q.ny*side*r,yy=y+q.nx*side*r;
    g.fillRect(Math.round(xx),Math.round(yy),2,1);if(!photo){g.fillRect(Math.round(xx-q.nx*1.4),Math.round(yy-q.ny*1.4),1,1)}}
  }g.restore()
 }
 return {player,draw,hit,contacts,quiet};
})();