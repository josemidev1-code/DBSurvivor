import {writeFileSync} from 'node:fs';
import {resolve,join} from 'node:path';
import {pathToFileURL} from 'node:url';
const root=resolve(process.argv[2]), imp=p=>import(pathToFileURL(join(root,p)).href);
const {createFx,createFrame,composite}=await imp('src/core/index.js');
const spark=await imp('src/fx/impacts/hit-spark.js'),orb=await imp('src/fx/pickups/xp-orb.js');
function bake(name,mod,w,h,n,fps,palettes,origin){
 const stride=w*n*4,atlas=Buffer.alloc(stride*h*palettes.length);
 palettes.forEach((palette,row)=>{
  const instance=createFx(mod,{...(palette?{palette}:{}),light:.72});
  for(let i=0;i<n;i++){
   const [ox,oy]=origin(i/fps),frame=createFrame(w,h,Math.round(ox),Math.round(oy));
   instance.draw(frame,'front');const rgba=new Uint8ClampedArray(w*h*4);composite(frame,rgba);
   for(let y=0;y<h;y++)atlas.set(rgba.subarray(y*w*4,(y+1)*w*4),(row*h+y)*stride+i*w*4);
   instance.update(1/fps);
  }
 });writeFileSync(join(root,name+'.rgba'),atlas);
}
bake('hit-spark',spark,96,60,12,24,[null],()=>[-28,-45]);
// Track the orb centre instead of moving the pickup's perceived hitbox; only its tail orbits.
const blue=['#101535','#162657','#264485','#3678bb','#54a9ef','#85cdff','#c6efff','#fff'];
const red=['#2b0d1d','#4d1227','#79223c','#a63550','#db4a63','#ff8a9e','#ffc8d2','#fff'];
bake('xp-orb',orb,52,32,18,10,[blue,orb.meta.options.palette,red],t=>{
 const a=t/orb.meta.duration*Math.PI*2;
 return [16*Math.sin(a)-26,-20+9*Math.sin(a)*Math.cos(a)-1.2*Math.cos(a*2)-16];
});
