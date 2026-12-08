const assert=require('node:assert/strict');
module.exports=async function(ev,call){
 const wait=ms=>new Promise(r=>setTimeout(r,ms));
 await ev(`(()=>{window.__faces={loads:[],shown:[]};let old=CanvasRenderingContext2D.prototype.drawImage;
 CanvasRenderingContext2D.prototype.drawImage=function(im,...args){if(this.canvas.width<=512&&this.canvas.height===this.canvas.width&&im instanceof HTMLImageElement){
 __faces.src=im;__faces.loads.push([im.naturalWidth,im.naturalHeight,this.canvas.width,this.imageSmoothingEnabled,args])}
 if(args[0]===8&&args[1]===15&&args[2]===22){__faces.shown.push([im.width,im.height,args,this.imageSmoothingEnabled]);__faces.last=im;}return old.call(this,im,...args)};})()`);
 for(const [w,h] of [[960,640],[844,390],[320,568]]){await call('Emulation.setDeviceMetricsOverride',{width:w,height:h,deviceScaleFactor:1,mobile:w!==960});
 for(const f of [0,1]){await ev("AS.start('goku','kame');AS.P.form="+f+";AS.P.iframe=1e5;__faces.shown=[]");await wait(700);
 const o=await ev(`(()=>{const q=__faces,im=q.last;let hash=0;if(im)for(const v of im.getContext('2d').getImageData(0,0,im.width,im.height).data)hash=(Math.imul(hash,31)+v)|0;return {shown:q.shown.length,last:q.shown.at(-1),loads:q.loads.slice(-2),hash};})()`);console.log(w,h,f,JSON.stringify(o));
 if(w===320)assert.equal(o.shown,0);else {assert(o.shown);if(!process.env.PORTRAIT_BEFORE){const n=o.last[0],rec=o.loads.find(q=>q[2]===n&&q[3]===false);assert.equal(n,f?38:42);assert(rec);assert.deepEqual(rec[4],[0,f?9:4,n,n,0,0,n,n]);assert.equal(o.last[3],false);if(f===0)global.baseHash=o.hash;else assert.notEqual(o.hash,global.baseHash)}}
 }}
};