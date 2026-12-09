"""Compara el rótulo pintado por el juego y sus vecinos, en Chromium. No se guardan imágenes.
BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/hud_planetas_compactos.py
"""
import os,subprocess
from PIL import ImageChops
from playwright.sync_api import sync_playwright
if __package__:from .hud_goku_resolucion import open_game,ROOT,SCRIPT,raw
else:from hud_goku_resolucion import open_game,ROOT,SCRIPT,raw
BASE='b04e0e7107f53b0efe88f55dd8112b0d58d61f72'
NOMBRES={'bills':'PLANETA DE BILLS','kaio':'PLANETA DE KAIO'}
# No se inyecta ningún texto ni se suplanta el corte: es la última pasada en color de la fuente de canvas.
SONDA="""()=>{const p=CanvasRenderingContext2D.prototype,orig=p.fillText;window.pintados=[];p.fillText=function(s,x,y,...d){if(['#b6cadd','#fcbe6f'].includes(this.fillStyle)){const m=this.measureText(s);
 pintados.push({s,x,y,color:this.fillStyle,ancho:m.width,iz:x-m.actualBoundingBoxLeft-1,de:x+m.actualBoundingBoxRight+1})}return orig.call(this,s,x,y,...d)}}"""
def paso(p,m,k):
 p.evaluate("""([m,k])=>{AS.start('goku',m);if(k){AS.S.bossIdx=k-1;AS.S.t=k*180-.01;AS.S.spawnT=999;AS.tick(.08)}window.pintados=[];frame()}""",[m,k])
 colores=p.evaluate('pintados');rot=[q for q in colores if q['color']=='#b6cadd'];bol=[q for q in colores if q['color']=='#fcbe6f']
 if rot:assert len(rot)==len(bol)==1 and rot[0]['y']==bol[0]['y'] and rot[0]['iz']>bol[0]['de'],(rot,bol)
 return (rot[0] if rot else None,bol[0] if bol else None)
def ensayo(b,src,w,h,dpr):
 p,e=open_game(b,src,w,h,dpr);p.evaluate(SONDA)
 menu=p.evaluate("Object.fromEntries([...document.querySelectorAll('#mapCards [data-map]')].map(a=>[a.dataset.map,a.querySelector('h3').textContent]))")
 assert len(menu)==24 and all(menu[k]==v for k,v in NOMBRES.items())
 rows={};imgs={};esc=p.evaluate("(()=>{const [w,h,s,d]=__cara.geom();return s*d*(s*d/2>1?1:2)/2})()")
 for m,k in [(m,0) for m in menu]+[('bills',1),('bills',5),('bills',2),('paoz',5)]:
  tag,ball=paso(p,m,k);rows[m,k]=(tag,ball)
  if tag and ((m in NOMBRES and not k) or k):
   # Píxeles de la fila completa dentro del panel: incluye icono, contador y nombre, nunca la escena animada.
   x,y=tag['x'],tag['y'];panel=p.evaluate("""()=>{const [vw,vh,s,d]=__cara.geom(),hw=vw*2/(s*d/2>1?1:2),rw=Math.min(129,Math.floor((hw-12)*.30)),cx=Math.round((hw-rw)/2);return cx+rw+3}""")
   box=(round((panel+2)*esc),round((y-1)*esc),round((x+3)*esc),round((y+9)*esc))
   imgs[m,k]=(raw(p).crop(box),box,esc)
 assert not e,e;p.close();return menu,rows,imgs
def main():
 base=subprocess.check_output(['git','-C',str(ROOT),'show',BASE+':'+SCRIPT]).decode();fixed=(ROOT/SCRIPT).read_text()
 with sync_playwright() as pw:
  b=pw.chromium.launch(headless=True,executable_path=os.getenv('BROWSER_BIN') or None,args=['--no-sandbox','--allow-file-access-from-files'])
  for w,h in [(320,568),(760,390)]:
   for dpr in [1,2]:
    menu,old,antes=ensayo(b,base,w,h,dpr);assert len(old)==28
    menus,neu,ahora=ensayo(b,fixed,w,h,dpr);assert menus==menu
    oculto=w==320 and dpr==1;abrevia=(w,dpr) in [(320,2),(760,1)]
    cortos={('bills',0):'BILLS',('kaio',0):'KAIO',('bills',1):'BILLS',('bills',5):'BILLS',('paoz',5):'KAIO'}
    for key,(a,bol) in old.items():
     v,bola=neu[key];assert bol==bola,(key,bol,bola)
     if oculto:assert a==v==None
     elif key in cortos and abrevia:
      assert a['s']=='PLANETA DE' and v['s']==cortos[key] and (a['x'],a['y'])==(v['x'],v['y'])
     else:assert a==v,(key,a,v)
     if key in cortos and not abrevia and not oculto:
      assert v['s']==('PLANETA DE BILLS' if cortos[key]=='BILLS' else 'PLANETA DE KAIO')
    for key,(im,box,esc) in antes.items():
     other,bb,sc=ahora[key];assert bb==box and sc==esc
     delta=ImageChops.difference(im,other).getbbox()
     if abrevia and key in cortos:
      a,bol=old[key];v,_=neu[key];assert delta and delta[0]+box[0]>=int(min(a['iz'],v['iz'])*esc)-1 and delta[2]+box[0]<=int(max(a['de'],v['de'])*esc)+1 and delta[0]+box[0]>bol['de']*esc,(key,box,delta,a,v,bol)
     else:assert delta is None,(key,box,delta)
    print(w,h,'DPR',dpr,'sin rótulo' if oculto else 'BILLS / KAIO' if abrevia else 'nombres completos','· 24 tarjetas y 28 estados',flush=True)
  b.close()
if __name__=='__main__':main()
