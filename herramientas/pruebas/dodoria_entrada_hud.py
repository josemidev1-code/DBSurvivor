"""Instrumenta lo que Canvas pinta en el juego real, no una copia del HUD.
JEFE_HUD=dodoria (o nappa) y BROWSER_BIN=/ruta/a/chromium; python herramientas/pruebas/dodoria_entrada_hud.py [comparativa.png]
"""
import io,json,os,subprocess,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parents[2]
jefe=os.environ.get('JEFE_HUD','dodoria')
assert jefe in ('dodoria','nappa')
mapa,indice,lugar,marca,base_anterior={'dodoria':('namek',0,'NAMEK','namekDodoria','2cc455b8'),'nappa':('tierra',1,'YERMO','tierraNappa','f9300ee57')}[jefe]
init="""window.__q=[];window.__t=performance.now();window.requestAnimationFrame=f=>(__q.push(f),__q.length);
window.__marcas={};window.__pasos=n=>{for(let i=0;i<n;++i){window.__marcas={cajas:[],letras:[]};__t+=1000/60;__q.splice(0).forEach(f=>f(__t))}};
const P=CanvasRenderingContext2D.prototype,rect=P.fillRect,txt=P.fillText;
P.fillRect=function(x,y,w,h){if(__marcas.cajas&&['#101d2e','#1f0a14'].includes(this.fillStyle))__marcas.cajas.push([this.fillStyle,x,y,w,h]);return rect.apply(this,arguments)};
P.fillText=function(t,x,y){if(__marcas.letras&&this.fillStyle==='#fecaca'&&(t.includes('★')||t.includes('DODORIA')||t.includes('NAPPA')))__marcas.letras.push([t,x,y,this.measureText(t).width,parseFloat(this.font)]);return txt.apply(this,arguments)};"""
def run(b,size,dpr,old=None,grab=False):
    w,h=size;ctx=b.new_context(viewport={'width':w,'height':h},device_scale_factor=dpr,has_touch=True,is_mobile=True)
    p=ctx.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)));p.add_init_script(init)
    if old:p.route('**/script.js*',lambda r:r.fulfill(status=200,content_type='application/javascript',body=old))
    p.goto((base/'index.html').as_uri());p.wait_for_function('!!window.AS&&!!__q.length')
    p.evaluate("""([id,mapa,i,marca])=>{let seed=1238;Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};AS.start('goku',mapa);AS.S.t=(i+1)*180-.01;AS.S.bossIdx=i;AS.S.spawnT=999;AS.tick(.1);__pasos(2);
      if(!AS.S.isl[marca]||AS.S.boss.type!==id)throw Error('Encuentro incorrecto')}""",[jefe,mapa,indice,marca])
    # Mover con el dedo para encuadrar al guerrero y la nave. La partida no se invulnerabiliza ni se altera el ataque.
    c=ctx.new_cdp_session(p);cx=int(w*.19);cy=int(h*.58)
    def toque(k,x=0,y=0):c.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':([] if k=='touchEnd' else [{'id':1,'x':x,'y':y}])})
    def observar(fr):
        p.evaluate('n=>__pasos(n)',fr);v=p.evaluate('window.__marcas')
        cajas=[q for q in v['cajas'] if q[0]=='#1f0a14'];intro=[q for q in v['cajas'] if q[0]=='#101d2e']
        assert len(cajas)==1 and len(v['letras'])==1,(size,dpr,v)
        _,x,y,bw,bh=cajas[0];texto,tx,ty,medido,fuente=v['letras'][0]
        if old:assert intro and jefe.upper() in texto and lugar not in texto
        else:
            assert not intro and jefe.upper() in texto and lugar in texto
            assert tx-medido/2>=x-1 and tx+medido/2<=x+bw+1 and y<=ty<=y+bh-fuente,(size,dpr,cajas,v['letras'])
        return list(map(lambda v:round(v,1),[x,y,bw,bh])),texto
    caja,titulo=observar(1);toque('touchStart',cx,cy);toque('touchMove',cx,cy-40)
    for fr in (25,34):observar(fr)
    toque('touchEnd');observar(26)
    png=p.screenshot(scale='css') if grab else None
    observar(50);p.evaluate("()=>{for(let i=0;i<240&&AS.S.banner?.boss;i++)__pasos(1);__pasos(1)}");v=p.evaluate('__marcas');assert not any(q[0]=='#101d2e' for q in v['cajas']) and v['letras'][0][0]=='★ '+jefe.upper()+' ★',(v,p.evaluate('AS.S.banner'))
    if not old:
        # Otros avisos del mismo combate y la cartela normal de Murasaki no se suprimen.
        for mode in ('evento','otroJefe'):
            if mode=='evento':p.evaluate("AS.S.banner={t:2,text:'PRUEBA DE EVENTO',sub:'Comprobar visibilidad',boss:false};__pasos(2)")
            else:p.evaluate("AS.start('goku','musculo');AS.S.t=179.99;AS.S.spawnT=999;AS.tick(.1);__pasos(2)")
            assert p.evaluate("__marcas.cajas.some(q=>q[0]==='#101d2e')"),mode
    assert not err,err;ctx.close();return dict(pantalla=size,dpr=dpr,titulo=titulo,caja=caja),png
with sync_playwright() as pw:
    args={'headless':True,'args':['--no-sandbox','--disable-dev-shm-usage','--allow-file-access-from-files']}
    if os.getenv('BROWSER_BIN'):args['executable_path']=os.environ['BROWSER_BIN']
    b=pw.chromium.launch(**args);dprProfiles=(1,2);samples={}
    old=subprocess.check_output(['git','-C',str(base),'show',base_anterior+':02 - Código del juego/script.js']) if len(sys.argv)>1 else None
    for dims in [(760,390),(320,568)]:
        for density in dprProfiles:
            result,png=run(b,dims,density,grab=bool(old) and density==2)
            print(json.dumps(result,ensure_ascii=False),flush=True)
            if old and density==2:samples[dims]=(run(b,dims,density,old,True)[1],png)
    if old:
        from PIL import Image,ImageDraw,ImageFont
        W=768;out=Image.new('RGB',(W,640),'#13293a');d=ImageDraw.Draw(out)
        try:f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',13)
        except OSError:f=ImageFont.load_default()
        for row,dims in enumerate(samples):
            y=(0,231)[row]
            for i,buf in enumerate(samples[dims]):
                im=Image.open(io.BytesIO(buf)).convert('RGB');im.thumbnail((380,385),Image.Resampling.NEAREST);x=i*384+(380-im.width)//2
                d.text((i*384+8,y+2),('ANTES' if i==0 else 'AHORA')+' · '+str(dims[0])+'×'+str(dims[1]),font=f,fill='#ffebb9')
                out.paste(im,(x,y+21))
        out.save(sys.argv[1])
    b.close()
