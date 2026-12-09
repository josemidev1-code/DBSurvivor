"""Retrato nativo de Goku: máscara, DPR, otros guerreros y entrada táctil en Chromium.
BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/hud_goku_resolucion.py [--muestra archivo.png]
"""
import argparse,base64,io,json,os,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[2]; SCRIPT='02 - Código del juego/script.js'
BASE='b59c59d61cfedb2781ebb5fa63db447db446b7fa'
INIT="""let seed=321;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
window.nuevoReloj=()=>seed=321;window.Q=[];window.requestAnimationFrame=f=>Q.push(f);window.t=1000;Object.defineProperty(performance,'now',{value:()=>t});
window.frame=()=>{t+=1000/60;Q.splice(0).forEach(f=>f(t))};window.grab=null;let original=CanvasRenderingContext2D.prototype.drawImage;
CanvasRenderingContext2D.prototype.drawImage=function(im,...args){if(grab&&((this.canvas.id==='game'&&im instanceof HTMLImageElement)||(args.length===4&&args[0]===8&&args[1]===15&&args[2]===22))){
const m=this.getTransform();grab.push({target:this.canvas.id||'intermedio',tipo:im.tagName,src:im instanceof HTMLImageElement&&im.src===window.testSrc,wh:[im.width,im.height],args,transform:[m.a,m.d,m.e,m.f],smoothing:this.imageSmoothingEnabled})}return original.call(this,im,...args)};"""
def open_game(b,script,w,h,dpr):
    p=b.new_page(viewport={"width":w,"height":h},device_scale_factor=dpr,has_touch=True,is_mobile=True)
    err=[];p.on('pageerror',lambda e:err.append(str(e)));p.add_init_script(INIT)
    # Consulta de geometría/espera de carga; el render procede del loop y present que ve el jugador.
    s=script.replace('window.AS={auditKits','window.__cara={hudFace,geom:()=>[VW,VH,SC,DPR,view.width,view.height]};window.AS={auditKits')
    p.route('**/script.js*',lambda q:q.fulfill(status=200,content_type='application/javascript',body=s))
    p.goto((ROOT/'index.html').as_uri());p.wait_for_function('!!window.AS&&!!Q.length',polling=20)
    p.evaluate("document.querySelector('#start').click();document.querySelector('[data-k=play]').click();document.querySelector('[data-map=paoz]').click()")
    assert p.evaluate("AS.S.map==='paoz'&&AS.state==='play'")
    return p,err
def png(data,mode='RGB'):return Image.open(io.BytesIO(base64.b64decode(data.split(',')[1]))).convert(mode)
def raw(p):return png(p.evaluate("document.querySelector('#game').toDataURL()"))
def shot(p,hid,form,dpr,wide):
    p.evaluate("""([h,f])=>{if(AS.S.hid!==h)AS.start(h,'paoz');AS.P.form=f;AS.S.spawnT=999;AS.P.sigT=999;window.testSrc=ANIM_SET.h[h][f].portrait;frame()}""",[hid,form])
    if wide:p.wait_for_function("([h,f])=>!!__cara.hudFace(h,f)",arg=[hid,form],polling=20)
    p.evaluate("nuevoReloj();grab=[];frame();")
    calls=p.evaluate("const x=grab;grab=null;x"); geo=p.evaluate("__cara.geom()");return raw(p),calls,geo
def same_except(a,b,box):
    d=ImageChops.difference(a,b)
    if box:ImageDraw.Draw(d).rectangle((box[0],box[1],box[2]-1,box[3]-1),fill=(0,0,0))
    return d.getbbox() is None
def area_ref(p):
    return png(p.evaluate("""async()=>{const im=new Image();im.src=window.ANIM_SET.h.goku['0'].portrait;await im.decode();const c=document.createElement('canvas');c.width=38;c.height=44;const g=c.getContext('2d');g.imageSmoothingEnabled=false;g.drawImage(im,0,0,38,44);return c.toDataURL()}"""),"RGBA")
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--base',default=BASE);ap.add_argument('--muestra',type=Path);args=ap.parse_args()
    base=subprocess.check_output(['git','-C',str(ROOT),'show',args.base+':'+SCRIPT]).decode();new=(ROOT/SCRIPT).read_text();rows=[];panels={}
    with sync_playwright() as pw:
        b=pw.chromium.launch(headless=True,executable_path=os.getenv('BROWSER_BIN') or None,args=['--no-sandbox','--allow-file-access-from-files'])
        for w,h in [(320,568),(760,390)]:
          for dpr in [1,2]:
            resultados=[]
            for fixed,script in [(False,base),(True,new)]:
                p,err=open_game(b,script,w,h,dpr);shots={}
                for hid,form in [('goku',0),('goku',1),('vegeta',0)]:
                    im,calls,geo=shot(p,hid,form,dpr,w==760);assert im.size==(w*dpr,h*dpr),(im.size,w,dpr)
                    assert len(calls)==(1 if w==760 else 0),calls
                    if calls:
                        call=calls[0];g=geo;fac=(1 if g[2]*dpr/2>1 else 2)*g[2]*dpr/2;box=tuple(round(k*fac) for k in (8,15,30,37));assert not call['smoothing']
                        if fixed and dpr==2 and (hid,form)==('goku',0):
                            assert call['target']=='game' and call['tipo']=='IMG' and call['src'] and call['wh']==[42,49] and call['transform']==[1,1,0,0],call
                            x,y,dw,dh=call['args'];assert (dw,dh)==(38,44) and x==box[0]+3 and y==box[1] and box[2]-box[0]==44
                            ref=area_ref(p);back=im.crop((x-1,y,x,y+dh)).resize((dw,dh))
                            back.paste(ref.convert('RGB'),mask=ref.getchannel('A'))
                            assert ImageChops.difference(im.crop((x,y,x+dw,y+dh)),back).getbbox() is None
                        else:assert call['target']=='intermedio' and call['wh']==([38,38] if hid=='goku' and form else [42,42] if hid=='goku' else [26,26]),call
                    else:box=None
                    if hid=='goku' and form==0 and w==760:
                        visto=Image.open(io.BytesIO(p.screenshot(scale='device'))).convert('RGB');assert visto.size==im.size
                        assert ImageChops.difference(im.crop(box),visto.crop(box)).getbbox() is None
                    shots[hid,form]=(im,box,calls,geo)
                # Sigue existiendo un solo canvas de juego; no hay una capa interactiva que tape la pausa o el campo.
                c=p.locator('#bPause').bounding_box();p.touchscreen.tap(c['x']+c['width']/2,c['y']+c['height']/2);assert p.locator('#pause').is_visible()
                p.locator('#bResume').tap();assert p.evaluate("AS.state==='play'");assert not err,err
                if w==760 and dpr==2:
                    shot(p,'goku',0,dpr,True)
                    stat=p.evaluate("""()=>{frame();const f=document.createElement;let canvases=0;document.createElement=function(k,...a){if(k==='canvas')canvases++;return f.call(this,k,...a)};
                      grab=[];try{for(let i=0;i<60;i++)frame();return {caras:grab.length,canvases,destino:grab[0].target}}finally{grab=null;document.createElement=f}}""")
                    assert stat['caras']==60 and stat['canvases']==0,(fixed,stat)
                    assert stat['destino']==('game' if fixed else 'intermedio'),stat
                    p.set_viewport_size({'width':320,'height':568});p.wait_for_function("document.querySelector('#game').width===640",polling=20)
                    p.evaluate("grab=[];frame();");assert p.evaluate("grab.length")==0
                    p.set_viewport_size({'width':760,'height':390});p.wait_for_function("document.querySelector('#game').width===1520",polling=20)
                    p.evaluate("grab=[];frame();");assert p.evaluate("grab.length")==1
                    p.evaluate("grab=null")
                resultados.append(shots);p.close()
            old,cur=resultados
            for key in old:
                a,box,aa,ga=old[key];v,bb,vc,gv=cur[key];assert ga==gv and bb==box
                # Mismo panel completo de vida/reloj/EXP, salvo el antiguo cuadrado de cara. El suelo no forma parte del HUD.
                top=(0,0,a.width,85)
                assert same_except(a.crop(top),v.crop(top),box if (key,dpr)==(('goku',0),2) else None),(w,dpr,key,'el HUD adyacente cambió')
                if w==760 and key==('goku',0):
                    u=a.crop(box);n=v.crop(box);assert (ImageChops.difference(u,n).getbbox() is not None)==(dpr==2)
                    pal_old=u.getcolors(4096);pal_new=n.getcolors(4096);pal_old,pal_new=len(pal_old),len(pal_new)
                    rows.append([w,h,dpr,aa[0]['transform'][0]*22,vc[0]['args'],pal_old,pal_new])
                    panels[dpr]=[u,n]
                elif key==('goku',0):rows.append([w,h,dpr,'oculto antes y después'])
        b.close()
    if args.muestra:
        # Ampliación idéntica por vecino más próximo, sin enfocar ni dibujar por encima de las caras.
        o=Image.new('RGB',(494,272),'#121928');d=ImageDraw.Draw(o);f=ImageFont.load_default(size=17);t=ImageFont.load_default(size=12)
        d.text((12,8),'Goku / retrato del HUD en partida',font=f,fill='white')
        for j,dpr in enumerate([1,2]):
            xx=12+j*244;d.text((xx,40),f'760 x 390 / DPR {dpr}',font=t,fill='#c5d6e5')
            for i,(tag,img) in enumerate(zip(['ANTES','AHORA'],panels[dpr])):
                x=xx+i*112;d.text((x,63),tag,font=t,fill='white');o.paste(img.resize((88,88),Image.Resampling.NEAREST),(x,85));o.paste(img,(x+22,184))
        d.text((12,245),'Arriba: detalle x2. Abajo: 44 pixeles fisicos, sin filtro.',font=t,fill='#c5d6e5');o.save(args.muestra)
    print(json.dumps(rows,ensure_ascii=False))
if __name__=='__main__':main()
