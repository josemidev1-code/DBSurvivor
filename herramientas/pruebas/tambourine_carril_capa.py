"""Comparación de orden en la escena real de Kame. Recreación con posiciones fijas, no partida natural."""
import argparse,base64,io,json,os,subprocess,zlib,hashlib
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from playwright.sync_api import sync_playwright
ap=argparse.ArgumentParser();ap.add_argument('--base',default='5f7be0175f3d28b5527d6b9c89ca1e21c6c94b16');ap.add_argument('--out',type=Path);args=ap.parse_args()
root=Path(__file__).resolve().parents[2];out=args.out
if out:assert out.is_dir()
folder='02 - Código del juego/'
def source(n,arm):
 return subprocess.check_output(['git','show',args.base+':'+folder+n],cwd=root).decode() if arm=='A' else (root/folder/n).read_text()
def repl(s,a,b):
 assert s.count(a)==1,(a,s.count(a));return s.replace(a,b)
fixture=r"""
window.tamFixture={
 init(tipo,offset,seguro){
  let seed=873;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
  AS.start('hit','kame');ACC_CFG.photosens=seguro;S.t=214;S.bossIdx=1;S.waveIdx=WAVE_T.filter(t=>t<=S.t).length;S.banner=null;S.ev=null;S.flash=0;
  let loc=null;for(let yy=0;yy<210&&!loc;yy+=12)for(let xx=-160;xx<210&&!loc;xx+=12){let ok=true;
    for(let i=-70;i<=58&&ok;i+=4)for(let j of [-9,1,16]){if(AS.solid(xx+i,yy+j,5)||onWaterAt(xx+i,yy+j)){ok=false;break}}
    if(ok)loc=[xx,yy]}if(!loc)throw Error('No hay terreno claro');
  const [x,y]=loc;P.x=x;P.y=y;P.iframe=0;P.anim=0;P.moving=false;P.hov=0;
  enemies.length=gems.length=pickups.length=0;cam.shake=0;cam.x=x-VW/2;cam.y=y-10-VH/2;
  const e=AS.spawnAt(tipo,-65,-8);e.dueloCd=e.powT=0;e.stun=0;
  const crowd=[[-49,5,'soldier'],[-37,9,'saiba'],[-26,8,'soldier'],[-15,12,'saiba'],[-4,13,'soldier'],[10,12,'saiba'],[22,16,'soldier'],[33,17,'saiba'],[44,19,'soldier'],[-25,27,'saiba']];
  for(const [dx,dy,id] of crowd)AS.spawnAt(id,dx,dy);
  DUELOS_TORNEO.tick(e,1/60,P,true,false,solidHit,hitPlayer);
  if(!e.duelo)throw Error('No se inició '+tipo);
  qmaskCanvas.width=view.width;qmaskCanvas.height=view.height;
  qmaskCanvas2.width=view.width;qmaskCanvas2.height=view.height;
  this.e=e;this.start=[x,y];this.offset=offset;this.k=0;this.hits=[];this.cam0=[cam.x,cam.y];this.shifted=false;
  return {loc,duelo:{...e.duelo},crowd:enemies.map(v=>[v.type,v.x,v.y]),oldHP:P.hp}
 },
 ready(){return this.e&&enemies.every(v=>!enemySprite(v.type).pending)&&AS.scHero('hit',0)?.Idle&&(innerWidth<700||!!hudFace('hit',0))},
 frame(k,norail){const e=this.e;
  for(;this.k<k;this.k++){
   if(this.k===22&&this.offset&&!this.shifted){const s=e.duelo,dx=this.offset*(-s.uy),dy=this.offset*s.ux;P.x+=dx;P.y+=dy;this.shifted=true}
   DUELOS_TORNEO.tick(e,1/60,P,true,false,solidHit,(d)=>{this.hits.push([(this.k+1)/60,d]);hitPlayer(d)});
  }
  window.tamNoRail=norail;let seed=880;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
  cam.shake=0;[cam.x,cam.y]=this.cam0;P.hov=0;HUDST.hp=P.hp/stats().maxhp;
  qmaskCanvas.width=qmaskCanvas.width;qmaskCanvas2.width=qmaskCanvas2.width;render(214+k/60);present();
  return {im:cv.toDataURL(),mask:qmaskCanvas.toDataURL(),core:qmaskCanvas2.toDataURL(),t:e.duelo?.t,p:[P.x,P.y],hp:P.hp,hits:this.hits,duelo:e.duelo?{...e.duelo}:null}
 }};
"""
mask=r"""if(col==='#452e37'||col==='#ffc460'){
 for(const target of col==='#ffc460'?[qmaskCanvas,qmaskCanvas2]:[qmaskCanvas]){
  const m=target.getContext('2d');m.setTransform(g.getTransform());m.strokeStyle='white';m.lineWidth=w;m.setLineDash(dash);m.beginPath();m.moveTo(x0,y0);m.lineTo(x1,y1);m.stroke()
 }if(window.tamNoRail)return}"""
def dec(s):
 return Image.open(io.BytesIO(base64.b64decode(s.split(',')[1])))
def main():
 data={};images={};summary=[];errs=[]
 with sync_playwright() as pw:
  b=pw.chromium.launch(headless=True,executable_path=os.getenv('BROWSER_BIN') or None,args=['--no-sandbox','--disable-dev-shm-usage','--allow-file-access-from-files'])
  for w,h in [(320,568),(760,390)]:
   for arm in ['A','B']:
    js=repl(source('script.js',arm),'window.AS={auditKits',fixture+'\nwindow.AS={auditKits')
    ds=repl(source('duelos_torneo.js',arm),'  g.strokeStyle=col;',mask+'\n  g.strokeStyle=col;')
    ds=repl(ds,'o[n]=im','o[n]=im;(window.tamImages||(window.tamImages={}))[id]=o')
    p=b.new_page(viewport={'width':w,'height':h},device_scale_factor=1);p.on('pageerror',lambda e:errs.append(str(e)))
    p.add_init_script("window.requestAnimationFrame=f=>1;window.qmaskCanvas=document.createElement('canvas');window.qmaskCanvas2=document.createElement('canvas');")
    p.route('https://**',lambda rt:rt.abort());p.route('**/script.js*',lambda rt:rt.fulfill(content_type='application/javascript',body=js));p.route('**/duelos_torneo.js*',lambda rt:rt.fulfill(content_type='application/javascript',body=ds))
    p.goto((root/'index.html').as_uri());p.wait_for_function('!!window.AS',polling=80);p.evaluate("AS.start('hit','kame');for(const id of ['namE','saiba','soldier','tambourineE'])AS.enemySprite(id)");p.wait_for_function("AS.scHero('hit',0)?.Idle&&['namE','saiba','soldier','tambourineE'].every(id=>!AS.enemySprite(id).pending)",polling=80)
    for safe in [False,True]:
     for typ,side in [('tambourineE',0),('tambourineE',9),('namE',0)]:
      start=p.evaluate('([a,b,c])=>tamFixture.init(a,b,c)',[typ,side,safe]);p.wait_for_function("(id)=>tamFixture.ready()&&Object.values(window.tamImages[id]||{}).length===4&&Object.values(tamImages[id]).every(im=>im.complete&&im.naturalWidth)",arg=typ,polling=80);print(w,arm,safe,typ,side,flush=True)
      for f in [10,32,49,53,70]:
       key=(w,safe,typ,side,f);r,z=p.evaluate('k=>[tamFixture.frame(k,false),tamFixture.frame(k,true)]',f)
       I=dec(r.pop('im')).convert('RGB');C=dec(r.pop('core'));M=dec(r.pop('mask'));N=dec(z['im']).convert('RGB');a=np.array(I,dtype='int16');n=np.array(N,dtype='int16')
       assert I.size==(w,h) and M.size==(w,h);maskA=np.asarray(M)[:,:,3]>0;core=np.asarray(C)[:,:,3]>=200
       assert not np.any(np.any(a!=n,axis=2)&~maskA),('suppressor affected nonrail pixel',key,np.argwhere(np.any(a!=n,axis=2)&~maskA)[:12])
       def dL(arr):
        c=arr/255;c=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4);return c@np.array([.2126,.7152,.0722])
       on,off=dL(a),dL(n);ratio=(np.maximum(on,off)+.05)/(np.minimum(on,off)+.05);
       vis=int(np.sum(((np.max(abs(a-n),axis=2)>=24)&core)));contrast=int(np.sum((ratio>=1.5)&core))
       data[(key,arm)]=(r,start,zlib.compress(a.astype('uint8').tobytes(),1),hashlib.sha256(np.array(N).tobytes()).digest(),np.packbits(maskA,axis=1),np.packbits(core,axis=1),int(np.sum(core)),vis,contrast)
       if f==32 and typ=='tambourineE':images[(w,safe,side,arm)]=I
    p.close()
  b.close()
 assert not errs,errs
 for (key,arm),a in data.items():
  if arm!='A':continue
  b=data[(key,'B')];w,safe,typ,side,f=key
  assert a[0]==b[0] and a[1]==b[1],('Simulation or placement differed',key)
  assert np.array_equal(a[3],b[3]) and np.array_equal(a[4],b[4]) and np.array_equal(a[5],b[5]),('Background or line path changed',key)
  diff=np.any(np.frombuffer(zlib.decompress(a[2]),dtype='uint8').reshape(-1,w,3)!=np.frombuffer(zlib.decompress(b[2]),dtype='uint8').reshape(-1,w,3),axis=2);allowed=np.unpackbits(a[4],axis=1)[:,:w].astype(bool);assert not np.any(diff&~allowed) and not diff[:80].any() and not diff[-65:].any(),('Outside rail/HUD',key)
  if typ=='namE' or f>=52:assert not diff.any(),('Nam or beam altered',key)
  else:assert a[6]>90 and b[7]>a[7] and b[8]>=a[8],(key,a[6:],b[6:])
  if f>=53 and typ=='tambourineE':
   hits=a[0]['hits'];assert (len(hits)==1 and .86<=hits[0][0]<.88) if side==0 else not hits,(key,hits)
  if f==32 and typ=='tambourineE':summary.append(dict(vista=w,seguro=safe,desplazamiento=side,pixeles_nucleo=a[6],visibles=[a[7],b[7]],contraste15=[a[8],b[8]],diferentes=int(diff.sum()),porcentajePantalla=round(100*diff.mean(),4)))
 print(json.dumps(summary,ensure_ascii=False,indent=2));print('PASS: 4 perfiles, quieto y desplazamiento perpendicular 9, 60 comparaciones A/B de fotogramas, Nam intacto, rayo sin cambios; horda reconstruida, no partida natural.',flush=True)
 if out:
  (out/'Tambourine_composicion_QA.json').write_text(json.dumps(summary,indent=2));font=ImageFont.truetype('DejaVuSans.ttf',14)
  for w,h in [(320,568),(760,390)]:
   for side in [0,9]:
    imgs=[images[(w,True,side,arm)] for arm in ['A','B']];tile=Image.new('RGB',(2*w,h+37),'#1c222b');d=ImageDraw.Draw(tile)
    for i,im in enumerate(imgs):
     tile.paste(im,(i*w,37));d.text((i*w+8,7),['ANTES · aviso entre cuerpos','CANDIDATO · aviso ante los cuerpos'][i],fill='#f7e5cd',font=font)
    tile.save(out/('Tambourine_orden_'+str(w)+'_'+str(side)+'.png'))
if __name__=='__main__':main()
