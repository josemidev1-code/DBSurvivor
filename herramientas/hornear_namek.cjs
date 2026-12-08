/* Hornea un único PNG indexado del relieve de Namek. Node estándar; sin imágenes ni paquetes externos. */
'use strict';
const fs=require('node:fs'),path=require('node:path'),zlib=require('node:zlib');
const repo=path.resolve(__dirname,'..'),file=path.join(repo,fs.readdirSync(repo).find(s=>s.startsWith('02 -')),'namek_aldea.js');
const {B,costa,sendero,borde}=require(file),[L,T,W,H]=B,width=W*16,height=H*16,stride=width+1,rows=Buffer.alloc(stride*height);
const pal=['000000'],alfas=[0],keys=new Map();
function put(x,y,color,alpha=255){if(x<L*16||y<T*16||x>=(L+W)*16||y>=(T+H)*16)return;const tag=color+':'+alpha;let idx=keys.get(tag);if(!idx){idx=pal.length;pal.push(color);alfas.push(alpha);keys.set(tag,idx)}rows[(y-T*16)*stride+1+x-L*16]=idx}
function srect(x,y,n,m,c){for(let j=y;j<y+m;j++)for(let i=x;i<x+n;i++)put(i,j,c)}
function hash(x,y,k){let u=Math.imul(x,374761393)+Math.imul(y,668265263)+Math.imul(k,982451653)|0;u=Math.imul(u^u>>>13,1274126177);return((u^u>>>16)>>>0)/4294967296}
for(let y=T*16;y<(T+H)*16;y++)for(let x=L*16;x<(L+W)*16;x++){
 const tx=(x+.5)/16,ty=(y+.5)/16,edge=borde(tx,ty),q=hash(x>>1,y,31),grain=hash(x>>2,y>>2,9);
 if(edge<.3)continue;const mix=Math.min(1,Math.max(0,(edge-.3)/5.25)),alpha=Math.round((mix*mix*(3-2*mix))*12)*255/12|0;if(!alpha)continue;
 const d=costa(tx,ty),r=sendero(tx,ty),wave=Math.sin(tx*4+ty*.44)*.05+Math.sin(ty*2.7)*.055;
 const apron=Math.hypot((tx-12.5)/4.3,(ty+7.4)/2.0),moss=Math.sin(tx*.85+ty*.32)+.6*Math.cos(ty*.74-tx*.15);
 let c=d< -1.3?'358b79':d<-.76?'3d9d86':d<-.34?'50ad91':d<-.13+wave?'6fbf9c':
 d<.02+wave?'b5d7ac':d<.20?'d8d6a1':d<.34?'a6ba89':d<.57?'8fab88':
 apron<.94+.08*Math.sin(ty*1.55+tx*.8)?(grain>.95?'91a697':q>.97?'a3b29f':'96ab9c'):
 r<.55+.13*Math.sin(tx*1.1+ty*.7)+.09*Math.cos(ty*2.35)?(q>.96?'8aaf9f':grain>.99?'a2bfaa':'8db5a3'):
 r<.85+.13*Math.sin(ty*2+tx)?'82b09f':
 moss>1.10?'78ae9b':moss<-.97?'69a899':'72ac9e';
 if(d<-1.15&&q>.992)c='78bfa3';if(d>.65&&r>1.12&&q>.988)c='89b8a6';put(x,y,c,alpha)
}
// Relieve, vegetación baja y ondas verdes: sin colisión ni destellos que parezcan proyectiles.
for(let y=(T+4)*16;y<(T+H-4)*16;y+=6)for(let x=(L+4)*16;x<(L+W-4)*16;x+=7){
 const n=hash(x,y,49),d=costa(x/16,y/16),r=sendero(x/16,y/16);
 if(n<.15&&d<-.2&&d>-.8){srect(x,y,4,1,'81c5a6');srect(x+3,y-1,2,1,'81c5a6')}
 else if(n<.05&&d>.45&&r>1.50){srect(x,y,3,1,'619987');srect(x+1,y-2,1,2,'8fbc9e')}
}
// Surcos cortos y brotes del huerto occidental. Tintes apagados; los cultivos no son recompensas.
for(let y=13;y<62;y+=8)for(let x=-186;x< -153;x++){if(x< -183&&y===53)continue;
 put(x,y,'83a38d');if(x%6===0){srect(x,y-2,1,3,'4d8c72');srect(x-1,y-1,1,1,'a2c2a0')}}
const tab=Array.from({length:256},(_,i)=>{for(let j=0;j<8;j++)i=i&1?0xedb88320^(i>>>1):i>>>1;return i});
function block(k,bytes){const name=Buffer.from(k),payload=Buffer.concat([name,bytes]),out=Buffer.alloc(bytes.length+12);let crc=0xffffffff;
 for(const n of payload)crc=tab[(crc^n)&255]^(crc>>>8);out.writeUInt32BE(bytes.length);payload.copy(out,4);out.writeUInt32BE((crc^0xffffffff)>>>0,out.length-4);return out}
const head=Buffer.alloc(13);head.writeUInt32BE(width);head.writeUInt32BE(height,4);head[8]=8;head[9]=3;
const png=Buffer.concat([Buffer.from([137,80,78,71,13,10,26,10]),block('IHDR',head),block('PLTE',Buffer.from(pal.join(''),'hex')),block('tRNS',Buffer.from(alfas)),block('IDAT',zlib.deflateSync(rows,{level:9})),block('IEND',Buffer.alloc(0))]);
if(pal.length>256)throw Error('Paleta indexada demasiado grande: '+pal.length);
const value="const PNG_NAMEK='data:image/png;base64,"+png.toString('base64')+"';",s=fs.readFileSync(file,'utf8');
if((s.match(/const PNG_NAMEK='[^']*';/g)||[]).length!==1)throw Error('Marcador de horneado no unívoco');
fs.writeFileSync(file,s.replace(/const PNG_NAMEK='[^']*';/,value));console.log(width+'×'+height+', '+pal.length+' colores, '+png.length+' bytes');
