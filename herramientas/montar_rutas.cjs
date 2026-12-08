/* Regenera dos atlas PNG a partir de la geometría compartida. Node sin dependencias.
   Composición nativa y propia; no se extrae arte del manga ni de recursos externos. */
'use strict';
const fs=require('node:fs'),path=require('node:path'),zlib=require('node:zlib');
const root=path.resolve(__dirname,'..'),code=path.join(root,fs.readdirSync(root).find(x=>x.startsWith('02 -')));
const {BOX,coast,path:trail,crossing,river}=require(path.join(code,'mapas_rutas.js'));
const crcTable=Array.from({length:256},(_,i)=>{for(let j=0;j<8;j++)i=i&1?0xedb88320^(i>>>1):i>>>1;return i>>>0});
function piece(name,data){const key=Buffer.from(name),raw=Buffer.concat([key,data]),out=Buffer.alloc(data.length+12);let crc=0xffffffff;
 for(const v of raw)crc=crcTable[(crc^v)&255]^(crc>>>8);out.writeUInt32BE(data.length);raw.copy(out,4);out.writeUInt32BE((crc^0xffffffff)>>>0,out.length-4);return out}
function hash(x,y,s){let h=Math.imul(x,374761393)+Math.imul(y,668265263)+Math.imul(s,982451653)|0;h=Math.imul(h^h>>>13,1274126177);return((h^h>>>16)>>>0)/4294967296}
function image(id){
 const [L,T,W,H]=BOX[id],w=W*16,h=H*16,stride=w+1,rows=Buffer.alloc(stride*h),palette=['000000'],indexes=new Map();
 function tint(hex){if(indexes.has(hex))return indexes.get(hex);const i=palette.push(hex)-1;indexes.set(hex,i);return i}
 function set(x,y,color){x-=L*16;y-=T*16;if(x>=0&&y>=0&&x<w&&y<h)rows[y*stride+x+1]=tint(color)}
 function rect(x,y,ww,hh,color){for(let j=0;j<hh;j++)for(let i=0;i<ww;i++)set(x+i,y+j,color)}
 for(let y=T*16;y<(T+H)*16;y++)for(let x=L*16;x<(L+W)*16;x++){
   const tx=(x+.5)/16,ty=(y+.5)/16,q=hash(x>>1,y,55);
   if(id==='kame'){
     const e=coast(tx,ty);if(e< -7.8||(e< -5.4&&hash(x>>1,y,31)<(-5.4-e)/2.4))continue;
     // Step highlights horizontally on the leeward side, never across an actor's silhouette.
     const glint=(Math.sin(tx*4+ty*.8)*.07+Math.sin(ty*2.7-tx*.6)*.06);
     const low=hash(x>>2,y>>2,22);
     const lawnShape=Math.max(1-Math.hypot((tx-.35)/5.7,(ty+1)/4.3),1-Math.hypot((tx-13.25)/3.8,(ty-8.0)/2.3));
     const lawn=lawnShape>.05*Math.sin(tx*.9+ty*.85)+.03*Math.cos(ty*1.6);
     const color=e< -3.8?(q>.992?'5ba8d5':'2a8ad2'):e< -2.7?'2c8fd0':e< -2.06?'318ed0':e< -1.62?'369ccc':e< -1.1?'41acce':e< -.50+glint?'56bcc7':e< -.13+glint?'80d1cb':
       e<.02+glint?'c1e9d8':e<.17?'e9efcd':e<.49?'d3bc89':e<.68?'e1cb97':lawn?(q>.985?'9daf6d':low>.98?'a5b674':'aabb75'):
       lawnShape>-.08+.05*Math.sin(tx*.9+ty*.85)+.03*Math.cos(ty*1.6)?'c7c082':q>.988?'e2c491':low>.985?'ebd5a4':'efd9a8';
     set(x,y,color)
   }else{
     let d=trail(tx,ty);const br=crossing(tx,ty);d+=.09*Math.sin(tx*2.2+ty*1.1)+.06*Math.sin(ty*4.3);
     if(!br&&d<1.17){const r=hash(x>>1,y,7);set(x,y,d>.98?'779750':d>.83?'9da461':d>.67?'ad9c68':r>.992?'a89060':r<.008?'d3bd85':'c4ad78')}
   }
 }
 // Sparse authored clusters. No particles or per-frame raster generation.
 if(id==='kame'){
   for(let y=T*16+3;y<(T+H)*16-3;y+=4)for(let x=L*16+3;x<(L+W)*16-4;x+=5){
     const n=hash(x,y,94),e=coast(x/16,y/16);
     if(e< -1.3&&e> -2.0&&n<.065){rect(x,y,4,1,'67b9d1');rect(x+3,y-1,2,1,'67b9d1')}
     if(e>1.1&&e<2.1&&n<.035){rect(x,y,2,1,'d3b986');rect(x+1,y-1,1,1,'f6e5bb')}
     if(e>2.85&&((x/16<5&&y/16<3)||(x/16>10&&y/16<10))&&n<.08){rect(x,y,3,1,'93a66c');set(x+1,y-1,'91a56c')}
   }
   // Rastrillos del campo de entrenamiento y dos toallas extendidas: señales planas, sin colisión sorpresa.
   function mat(x,y,a,b){rect(x,y+1,13,6,'b09e74');rect(x,y,12,6,a);rect(x+2,y,1,6,b);rect(x+9,y,1,6,b);for(let dx=0;dx<12;dx+=3)set(x+dx,y+6,'d1bd90')}
   mat(186,142,'bd8269','e9c79a');mat(211,146,'8aab9e','d7cf9f');
   for(const [x,y] of [[207,154],[213,155],[200,152]]){rect(x,y,3,1,'c0aa7e');set(x+1,y+1,'ccb78b')}
 }else{
   // Pasarela oriental de tablones vertical en el arroyo; huellas de uso y travesaños, sin barandillas invisibles.
   const ax=144,bx=176,top=239,bot=327;
   rect(ax+2,top,bx-ax-2,bot-top+1,'735c43');
   for(let yy=top;yy<=bot;yy+=5){const x=ax+(hash(yy,2,3)>.5?0:1);rect(x,yy,bx-ax,4,'a48050');rect(x,yy,bx-ax,1,'c8a06a');
     rect(x+7+(yy%11),yy+2,7,1,'b08e60');set(x+3,yy+1,'796746');set(bx-5,yy+1,'796746')}
   for(const x of [ax,bx-3])for(const yy of [top+2,(top+bot)>>1,bot-4]){rect(x,yy,3,4,'75583f');rect(x,yy,3,1,'b39b6a')}
   // Vado occidental: un lecho continuo de grava seca más pizarras redondeadas, no piedras flotantes que ralenticen.
   for(let yy=16;yy<125;yy++)for(let xx=-176;xx<-144;xx++){
     const d=Math.abs((xx+160)/16);if(d>1+Math.sin(yy/8)*.06)continue;
     const n=hash(xx>>1,yy>>1,4);set(xx,yy,n>.87?'a5a58c':n>.35?'949987':'8b9180')
   }
   for(let yy=19;yy<121;yy+=13)for(let col=0;col<2;col++){
     const xx=-175+col*14+Math.floor(hash(yy,col,1)*5),sz=7+(yy%3);
     rect(xx+1,yy,sz-2,1,'c5bca3');rect(xx,yy+1,sz,3,'b3b09b');rect(xx+1,yy+4,sz-1,1,'778578')
   }
 }
 if(palette.length>256)throw Error('Demasiados colores');
 const colors=Buffer.from(palette.join(''),'hex'),alpha=Buffer.from([0]),head=Buffer.alloc(13);head.writeUInt32BE(w);head.writeUInt32BE(h,4);head[8]=8;head[9]=3;
 return Buffer.concat([Buffer.from([137,80,78,71,13,10,26,10]),piece('IHDR',head),piece('PLTE',colors),piece('tRNS',alpha),piece('IDAT',zlib.deflateSync(rows,{level:9})),piece('IEND',Buffer.alloc(0))])
}
const atlas={};for(const id of Object.keys(BOX)){const png=image(id);atlas[id]='data:image/png;base64,'+png.toString('base64');console.log(id,png.length,'bytes')}
fs.writeFileSync(path.join(code,'mapas_rutas_atlas.js'),'// Generado por herramientas/montar_rutas.cjs; PNG indexados propios.\nwindow.RUTAS_ATLAS='+JSON.stringify(atlas)+';\n');
