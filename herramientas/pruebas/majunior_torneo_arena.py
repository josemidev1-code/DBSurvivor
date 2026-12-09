"""Chromium · campaña, superficies y Canvas reales. BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/majunior_torneo_arena.py [muestra.gif]
La comparación lee exclusivamente script.js del commit público base; no ejecuta una copia del selector artificial.
"""
import io,json,math,os,subprocess,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
if __package__:from .bills_claro import quitar_traslados_posteriores
else:from bills_claro import quitar_traslados_posteriores
ROOT=Path(__file__).resolve().parents[2]
BASE='f208b9da376b76787775808ba5cf856efe54ca43'
MATRIZ="""()=>{let out=[];for(const m of AS.maps())for(let k=0;k<5;k++){AS.start('goku',m);const s=AS.S;s.t=[180,360,540,720,900][k]-.01;s.bossIdx=k;s.spawnT=999;AS.tick(.08);const I=s.isl;out.push([m,k+1,s.boss.type,I.from,I.map,I.name,I.landmark||null,!!I.jardinMurasaki,!!I.namekDodoria,!!I.budokaiMaJunior,s.banner.text,s.banner.sub])}return out}"""
INIT="""window.__q=[];window.requestAnimationFrame=f=>__q.push(f);window.t=performance.now();window.step=()=>{t+=1000/60;__q.splice(0).forEach(f=>f(t))};window.frame=n=>{for(let k=0;k<n;k++)step()};"""
def pagina(b,dims,dpr=1,old=None,mapa='budokai',actor='piccolo'):
 p=b.new_page(viewport=dict(width=dims[0],height=dims[1]),device_scale_factor=dpr,has_touch=True,is_mobile=True)
 err=[];p.on('pageerror',lambda e:err.append(str(e)));p.add_init_script(INIT)
 if old:p.route('**/script.js*',lambda q:q.fulfill(status=200,content_type='application/javascript',body=old))
 p.goto((ROOT/'index.html').as_uri());p.wait_for_function('!!window.AS&&!!__q.length')
 p.evaluate("document.querySelector('#start').click();document.querySelector('[data-k=play]').click()")
 fichas=p.locator('[data-map]').evaluate_all("aa=>Object.fromEntries(aa.map(x=>[x.dataset.map,x.querySelector('.bosses').textContent]))")
 p.locator('[data-map="'+mapa+'"]').click();p.wait_for_function("([m,a])=>AS.S.map===m&&AS.scHero(a,0)?.ok",arg=[mapa,actor])
 return p,err,fichas
FISICA="""()=>{const A=AS;
 for(const [m,id,k,end,map] of [['budokai','piccoloB',1,true,'kame'],['kaio','piccoloB',1,false,'kame'],['budokai','vegetaB',1,false,'kame'],['budokai','piccoloB',2,false,'budokai'],['kaio','piccoloB',3,false,'namek']]){
 A.start('goku',m);A.S.endless=end;A.S.bossIdx=k;A.spawnBoss(id,false);if(A.S.isl.budokaiMaJunior||A.S.isl.map!==map||A.S.banner.text.includes('MA JUNIOR')||id==='piccoloB'&&!A.S.banner.text.includes('DAIMAKU'))throw Error('Guarda demasiado amplia '+m)}
 function entrar(){A.start('goku','budokai');A.P.x=8;A.P.y=16;A.place(A.P,5);const from=[A.P.x,A.P.y];A.S.t=179.99;A.S.spawnT=999;A.P.iframe=1e5;A.P.need=1e7;A.tick(.08);return from}
 let rand=Math.random,seed=1977;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};let sectores=new Set;
 try{for(let i=0;i<48;i++){entrar();let I=A.S.isl,B=A.S.boss;if(A.solid(A.P.x,A.P.y,5)||A.solid(B.x,B.y,B.r)||Math.hypot(B.x-I.x,B.y-I.y)>166-B.r||Math.hypot(B.x-A.P.x,B.y-A.P.y)<B.r+5)throw Error('Aparición solapada');sectores.add(Math.floor(((Math.atan2(B.y-A.P.y,B.x-A.P.x)+2*Math.PI)%(2*Math.PI))/(Math.PI/4)))} }finally{Math.random=rand}
 if(sectores.size!==8)throw Error('Faltan sectores');const origen=entrar(),I=A.S.isl,B=A.S.boss;
 for(const [x,y] of [[0,-10],[5,-8],[-5,-8],[-7,-6],[7,-6],[7,6],[-7,6]]){const q=A.obstacle(I.x/16+x,I.y/16+y);if(!q||!A.solid(q.x,q.y,0))throw Error('Sin huella '+x+','+y)}
 let pasos=0;for(const [dx,dy] of [[0,1],[0,-1],[1,0],[-1,0]]){const o={x:I.x,y:I.y};for(let k=0;k<57;k++){A.move(o,dx*2,dy*2,6);pasos++}if(Math.hypot(o.x-I.x-dx*114,o.y-I.y-dy*114)>.3)throw Error('Escalera cortada '+dx+' '+dy);A.P.x=I.x+dx*200;A.P.y=I.y+dy*200;A.tick(.04);if(Math.abs(Math.hypot(A.P.x-I.x,A.P.y-I.y)-166)>1)throw Error('Perímetro');}
 A.P.x=I.x;A.P.y=I.y+40;B.hp=1;B.x=A.P.x+44;B.y=A.P.y;A.place(B,B.r);A.addMove('kiblast');
 for(let i=0;i<180&&A.S.boss;i++)A.tick(.1);if(A.S.boss||!A.S.bossKills)throw Error('Derrota fallida');
 const cofre=A.pickups().find(v=>v.bossReward),prev=!!A.S.mastery;if(!cofre&&!prev)throw Error('Falta cofre');
 const drop=A.putPickup({k:'zeni',x:I.x+28,y:I.y+19});for(let i=0;i<100&&A.S.isl;i++)if(A.state==='play')A.tick(.1);else A.pick(0);
 if(A.S.isl||A.S.map!=='budokai'||Math.hypot(A.P.x-origen[0],A.P.y-origen[1])>1||A.solid(A.P.x,A.P.y,5))throw Error('Mal retorno');
 let regreso=[A.P.x,A.P.y],z=A.S.zeni;function recoge(v){for(let j=0;j<180&&!v.got;j++){if(A.state!=='play'){A.pick(0);continue}const dx=v.x-A.P.x,dy=v.y-A.P.y,d=Math.max(.1,Math.hypot(dx,dy));A.move(A.P,2*dx/d,2*dy/d,5);A.tick(.05)}if(!v.got)throw Error('Objeto inalcanzable')}
 recoge(drop);const zeni=A.S.zeni-z;if(zeni!==10)throw Error('Zeni');if(cofre)recoge(cofre);return {origen,regreso,apariciones:48,sectores:sectores.size,huellas:7,escaleras:4,pasos,bordes:4,cofre:true,zeni}}"""
PINTA="""()=>{const A=AS,o=A.scHero('piccolo',0),f=new Map,g=CanvasRenderingContext2D.prototype,di=g.drawImage,ft=g.fillText,fr=g.fillRect;
 for(const [k,v] of Object.entries(o))if(v.R)for(const [n,i] of v.R.concat(v.L).entries())f.set(i,k+':'+n);
 window.__tinta={poses:[],tit:[],cajas:[]};g.drawImage=function(i){if(f.has(i)&&arguments.length===5)__tinta.poses.push(f.get(i));return di.apply(this,arguments)};
 g.fillText=function(t,x,y){if(this.fillStyle==='#fecaca'&&typeof t==='string'&&(t.includes('MA JUNIOR')||t.includes('DAIMAKU')))__tinta.tit.push([t,x,y,this.measureText(t).width]);return ft.apply(this,arguments)};
 g.fillRect=function(x,y,w,h){if(['#1f0a14','#101d2e'].includes(this.fillStyle))__tinta.cajas.push([this.fillStyle,x,y,w,h]);return fr.apply(this,arguments)};
 let seed=34554;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};A.start('goku','budokai');A.S.t=179.99;A.S.spawnT=999;A.tick(.1);frame(10);
 return [A.S.boss.spr.pk===o,A.SCPACK.h.piccolo[0],__tinta]}"""
def pinta(p,original):
 mismo,atlas,marks=p.evaluate(PINTA);assert mismo and atlas=='as-piccolo-0' and marks['poses'],(mismo,atlas,marks)
 titulo=marks['tit'][-1];panel=next(c for c in marks['cajas'] if c[0]=='#1f0a14')
 assert titulo[1]-titulo[3]/2>=panel[1]-1 and titulo[1]+titulo[3]/2<=panel[1]+panel[3]+1
 assert any(c[0]=='#101d2e' for c in marks['cajas'])==original
 assert ('DAIMAKU' if original else 'MA JUNIOR') in titulo[0]
 return [atlas,marks['poses'][0],titulo[0]]
def main():
 with sync_playwright() as pw:
  b=pw.chromium.launch(headless=True,executable_path=os.getenv('BROWSER_BIN') or None,args=['--no-sandbox','--allow-file-access-from-files'])
  old=subprocess.check_output(['git','-C',str(ROOT),'show',BASE+':02 - Código del juego/script.js'])
  original,err,antes=pagina(b,(760,390),2,old);base=original.evaluate(MATRIZ);info=pinta(original,True);assert not err;original.close()
  p,err,ahora=pagina(b,(760,390),2);rows=p.evaluate(MATRIZ);cambios=[(a,v) for a,v in zip(base,rows) if a!=v];quitar_traslados_posteriores(cambios);assert len(base)==len(rows)==120 and len(cambios)==3,cambios
  torneo=next((a,v) for a,v in cambios if a[:2]==['poder',1]);a,v=torneo
  assert a[2:7]==['dyspoB','poder','kame','KAME HOUSE','kamehouse'] and v[2:7]==['dyspoB','poder','poder','TORNEO DEL PODER',None] and a[7:-1]==v[7:-1] and v[-1]=='TORNEO DEL PODER · derrota al jefe y elige una mejora';cambios.remove(torneo)
  lago=next((a,v) for a,v in cambios if a[:2]==['namek',2]);assert lago[0][2:7]==['zarbon','namek','budokai','TORNEO DE ARTES MARCIALES','budokai'] and lago[1][2:7]==['zarbon','namek','namek','NAMEK · ORILLA DEL LAGO',None];cambios.remove(lago)
  ant,nue=cambios[0];assert ant[:6]==['budokai',1,'piccoloB','budokai','kame','KAME HOUSE'] and nue[:10]==['budokai',1,'piccoloB','budokai','budokai','23.º TENKAICHI BUDOKAI','budokai',False,False,True] and nue[10]=='¡MA JUNIOR!'
  assert antes['lookout'].startswith('SUPER GARLIC JR. · ') and ahora['lookout']==antes['lookout'].removeprefix('SUPER ')
  assert len(antes)==24 and {k for k in antes if antes[k]!=ahora[k]}=={'budokai','lookout'} and ahora['budokai'].startswith('MA JUNIOR · ') and antes['budokai'].startswith('PICCOLO DAIMAKU · ')
  print(json.dumps({'base':info,'sin_cambios':116,'fichas_intactas':22,'antes':ant,'ahora':nue,'prueba':p.evaluate(FISICA)},ensure_ascii=False),flush=True);assert not err;p.close()
  for dim in [(760,390),(320,568)]:
   for dpr in [1,2]:
    p,err,_=pagina(b,dim,dpr);print(dim,dpr,pinta(p,False),flush=True)
    if dpr==2 and len(sys.argv)>1:
     from PIL import Image
     c=p.context.new_cdp_session(p);w,h=dim;cx=int(w*.19);cy=int(h*.58)
     def t(k,x=0,y=0):c.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':([] if k=='touchEnd' else [{'id':1,'x':x,'y':y}])})
     t('touchStart',cx,cy);t('touchMove',cx,cy-42);arr=[]
     for j in range(52):
      if j==26:t('touchMove',cx+27,cy-29)
      if j==40:t('touchEnd')
      p.evaluate('frame(6)');arr.append(Image.open(io.BytesIO(p.screenshot(scale='css'))).convert('RGB'))
     target=Path(sys.argv[1]);target=target.with_name(target.stem+('-horizontal' if w>h else '-vertical')+target.suffix);arr[0].save(target,save_all=True,append_images=arr[1:],duration=100,loop=0,optimize=True)
    assert not err,err;p.close()
  b.close()
if __name__=='__main__':main()
