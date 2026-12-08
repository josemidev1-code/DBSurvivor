"""QA táctil Chromium (Playwright): BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/jardin_murasaki_tactil.py [partida.gif]
    Sin teclado ni ratón. El circuito acelera el reloj para llegar al encuentro y evita daño al jugador; la salida se ensaya a 1 PV del jefe.
    El GIF opcional se graba en otra partida con estadísticas y daño normales, antes de la prueba de salida.
"""
import io, json, math, os, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE=Path(__file__).resolve().parents[2]
CLOCK="""window.__q=[];window.requestAnimationFrame=f=>(__q.push(f),__q.length);
window.__frame=(n=1)=>{for(let i=0;i<n;i++){window.__t=(window.__t||performance.now())+1000/60;__q.splice(0).forEach(f=>f(__t))}};"""
ROUTE="""([tx,ty])=>{const A=AS,I=A.S.isl,ox=I.x,oy=I.y,sx=A.P.x-ox,sy=A.P.y-oy,step=5;
const free=(a,b)=>{const d=Math.hypot(a[0]-b[0],a[1]-b[1]),n=Math.max(1,Math.ceil(d/2));
 for(let i=1;i<=n;i++){const x=a[0]+(b[0]-a[0])*i/n,y=a[1]+(b[1]-a[1])*i/n;if(Math.hypot(x,y)>164.8||A.solid(ox+x,oy+y,6.6))return false}return true};
const x=Math.round(sx/step),y=Math.round(sy/step),mx=Math.round(tx/step),my=Math.round(ty/step),q=[[x,y]],seen=new Map([[x+','+y,null]]);
let end=null;for(let i=0;i<q.length;i++){const [x,y]=q[i];if(x===mx&&y===my){end=[x,y];break}
 for(const [dx,dy] of [[1,0],[0,1],[-1,0],[0,-1],[1,1],[-1,1],[1,-1],[-1,-1]]){const X=x+dx,Y=y+dy,k=X+','+Y;
 if(!seen.has(k)&&free([x*step,y*step],[X*step,Y*step])){seen.set(k,[x,y]);q.push([X,Y])}}}
if(!end)throw Error('Ruta no encontrada '+tx+','+ty);
const coords=[];for(let p=end;p;p=seen.get(p.join(',')))coords.push(p.map(i=>i*step));
coords.reverse();coords[0]=[sx,sy];const out=[];let i=0;while(i<coords.length-1){let z=coords.length-1;while(z>i+1&&!free(coords[i],coords[z]))z--;out.push(coords[z]);i=z}return out}"""

def start(context):
    page=context.new_page();errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.add_init_script(CLOCK);page.goto((BASE/'index.html').as_uri())
    page.wait_for_function('window.AS&&window.JardinMurasaki')
    page.evaluate("""()=>{const A=AS;A.start('goku','musculo');A.P.x=36;A.P.y=16;A.place(A.P,5);window.__origen=[A.P.x,A.P.y];A.S.t=179.99;A.S.spawnT=999;A.tick(.1);
    if(!A.S.isl?.jardinMurasaki||A.S.boss?.type!=='murasakiB')throw Error('Entrada incorrecta');
    window.__pointers=[];for(const e of ['pointerdown','pointermove','pointerup','pointercancel'])document.addEventListener(e,v=>__pointers.push([v.type,v.pointerType,v.isTrusted]));
    __frame(2)}""")
    return page,errors,context.new_cdp_session(page)

def touch(cdp,kind,x=0,y=0):
    cdp.send('Input.dispatchTouchEvent',{'type':kind,'touchPoints':([] if kind in ('touchEnd','touchCancel') else [{'x':x,'y':y,'id':1,'radiusX':5,'radiusY':5}])})

def at(page):
    return page.evaluate("()=>[AS.P.x-AS.S.isl.x,AS.P.y-AS.S.isl.y]")
def drag(cdp,center,dx,dy):
    d=math.hypot(dx,dy) or 1
    touch(cdp,'touchMove',round(center[0]+43*dx/d),round(center[1]+43*dy/d))
def advance(page,n):
    page.evaluate("n=>__frame(n)",n)
def pad(page,selector):
    return page.locator(selector).evaluate("""e=>{const r=e.getBoundingClientRect();return {x:r.x+r.width/2,y:r.y+r.height/2,w:r.width,h:r.height,hit:document.elementFromPoint(r.x+r.width/2,r.y+r.height/2)===e}}""")
def tap(page,button):
    b=pad(page,button);assert b['hit'],(button,b)
    page.touchscreen.tap(b['x'],b['y']);return b

def test(browser,w,h):
    ctx=browser.new_context(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=True,has_touch=True)
    p,err,cdp=start(ctx);c=(round(w*.22),round(h*.5));p.evaluate("AS.P.iframe=1e5;AS.P.need=1e7;")
    assert p.evaluate("navigator.maxTouchPoints>0&&matchMedia('(pointer:coarse)').matches")
    for selector in ('#bPause','#bMute'):
        b=pad(p,selector);assert min(b['w'],b['h'])>=44 and b['hit'],(selector,b)
    # Touch the two actual unlocked slots, checking that the finger reaches canvas instead of overlapping DOM controls.
    slots=p.evaluate("""()=>{const d=Math.min(devicePixelRatio,2),scale=2*Math.max(1,Math.floor(Math.round(Math.min(innerWidth,innerHeight)*d/200)/2))/d;
    return AS.P.barR.map(r=>[(r[0]+r[2]/2)*scale,(r[1]+r[3]/2)*scale,r[2]*scale])}""")
    assert len(slots)>=2,slots
    for i in (1,0):
        x,y,_=slots[i];assert p.evaluate("([x,y])=>document.elementFromPoint(x,y)?.id==='game'",[x,y])
        p.touchscreen.tap(x,y);assert p.evaluate('AS.P.sel')==i and not p.evaluate('AS.P.moving')
    # First hit each edge with the player's actual controlled motion, not by teleporting to the border.
    edges=[];legs=0
    for name,g in [('E',(155,0)),('N',(0,-155)),('O',(-155,0)),('S',(0,155))]:
        # A fresh fight prevents random boss defeat from ending the navigation fixture on long runs.
        if edges:p.evaluate("""()=>{const A=AS;A.start('goku','musculo');[A.P.x,A.P.y]=__origen;A.place(A.P,5);A.P.iframe=1e5;A.P.need=1e7;A.S.t=179.99;A.S.spawnT=999;A.tick(.1);__frame(2);
            if(!A.S.isl?.jardinMurasaki||A.S.boss?.type!=='murasakiB')throw Error('Reentrada')}""")
        route=p.evaluate(ROUTE,list(g));touch(cdp,'touchStart',*c)
        for wx,wy in route:
            for _ in range(90):
                x,y=at(p);dx,dy=wx-x,wy-y;d=math.hypot(dx,dy)
                if d<2.8:break
                drag(cdp,c,dx,dy);advance(p,3 if d>7 else 1);legs+=1
            else:raise AssertionError(('Atasco',name,[x,y],[wx,wy]))
        drag(cdp,c,*g);advance(p,38)
        x,y=at(p);rr=math.hypot(x,y)
        assert 165.2<=rr<=166.7 and (x*g[0]+y*g[1])/155>150,(name,x,y,rr)
        edges.append([name,round(rr,2)])
        # Release/cancel without a stuck joystick; return inside the valid route by finger.
        touch(cdp,'touchEnd');advance(p,6);assert not p.evaluate('AS.P.moving')
        touch(cdp,'touchStart',*c);drag(cdp,c,-g[0],-g[1]);advance(p,12);touch(cdp,'touchCancel');advance(p,6)
        assert not p.evaluate('AS.P.moving') and math.hypot(*at(p))<160
    assert p.evaluate("AS.S.boss?.type==='murasakiB'")
    # Test the actual screen controls (and catch targets hidden by the overlay).
    tap(p,'#bMute');tap(p,'#bMute')
    tap(p,'#bPause');assert p.evaluate("AS.state==='pause'")
    saved=p.evaluate('[AS.S.t,AS.P.x,AS.P.y]');advance(p,30);assert saved==p.evaluate('[AS.S.t,AS.P.x,AS.P.y]')
    seguir=pad(p,'#bResume')
    if not seguir['hit']:p.locator('#bResume').evaluate("e=>e.scrollIntoView({block:'center'})")
    tap(p,'#bResume');assert p.evaluate("AS.state==='play'")
    # Defeat fixture: no claim of a normal-difficulty victory.
    exit_data=p.evaluate("""()=>{const A=AS,I=A.S.isl,b=A.S.boss;b.hp=1;b.x=A.P.x-24;b.y=A.P.y;A.place(b,b.r);
    A.addMove('kiblast');for(let i=0;i<160&&A.S.boss;i++)A.tick(.1);if(A.S.boss)throw Error('El ataque del jugador no derrotó al jefe');
    const d=A.putPickup({k:'zeni',x:I.x+61,y:I.y+56});for(let i=0;i<90&&A.S.isl;i++)if(A.state==='play')A.tick(.1);else A.pick(0);
    const pos=[A.P.x,A.P.y];if(Math.hypot(pos[0]-__origen[0],pos[1]-__origen[1])>1||A.S.isl||A.S.map!=='musculo'||A.solid(...pos,5)||!A.pickups().includes(d)||A.solid(d.x,d.y,4))throw Error('Retorno o botín inaccesible');
    return {origen:__origen,regreso:pos}}""")
    touch(cdp,'touchStart',*c);drag(cdp,c,1,1);advance(p,12);touch(cdp,'touchEnd');advance(p,3)
    assert p.evaluate('Math.hypot(AS.P.x-__origen[0],AS.P.y-__origen[1])>4&&!AS.P.moving')
    touches=p.evaluate("()=>{const a=__pointers;return {fiables:a.every(v=>v[1]==='touch'&&v[2]),cancel:a.some(v=>v[0]==='pointercancel')}}");assert all(touches.values()),touches
    assert not err,err;ctx.close()
    return {'pantalla':[w,h],'bordes':edges,'arrastres':legs,'ancho_tecnica_css_px':slots[0][2],'dos_tecnicas_tocables':True,'pausa_seguir':True,'seguir_visible_sin_scroll':seguir['hit'],'joystick_liberado_tras_cancelacion':True,'movimiento_tras_regreso':True,**exit_data,'errores_js':err}

def film(browser,dest):
    from PIL import Image
    w,h=760,390;ctx=browser.new_context(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=True,has_touch=True)
    p,err,cdp=start(ctx);c=(130,215);frames=[]
    touch(cdp,'touchStart',*c)
    for i in range(46):
        if i in (0,14,28,37):drag(cdp,c,*{0:(0,-1),14:(.65,-1),28:(1,0),37:(-.8,-.4)}[i])
        advance(p,6)
        frames.append(Image.open(io.BytesIO(p.screenshot(scale='css'))).convert('RGB'))
    touch(cdp,'touchEnd');assert p.evaluate("AS.S.boss?.type==='murasakiB'&&AS.S.isl?.jardinMurasaki")
    frames[0].save(dest,save_all=True,append_images=frames[1:],duration=100,loop=0,optimize=True)
    assert not err,err;ctx.close()

with sync_playwright() as pw:
    args={'headless':True,'args':['--no-sandbox','--disable-dev-shm-usage','--allow-file-access-from-files']}
    if os.getenv('BROWSER_BIN'):args['executable_path']=os.environ['BROWSER_BIN']
    browser=pw.chromium.launch(**args)
    for viewport in [(760,390),(320,568)]:print(json.dumps(test(browser,*viewport),ensure_ascii=False),flush=True)
    if len(sys.argv)>1:film(browser,sys.argv[1])
    browser.close()
