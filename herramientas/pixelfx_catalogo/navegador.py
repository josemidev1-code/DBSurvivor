"""QA en navegador desde disco, sin red ni servidor (Playwright YA instalado en QA)."""
from pathlib import Path
import os,json,statistics,hashlib,time
from playwright.sync_api import sync_playwright
repo=Path(__file__).resolve().parents[2];url=(repo/'ui/pixelfx/catalogo/index.html').as_uri()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('BROWSER_BIN') or None,args=['--no-sandbox','--disable-dev-shm-usage'])
 c=b.new_context(offline=True,reduced_motion='reduce');p=c.new_page();err=[];net=[];req=[]
 p.on('pageerror',lambda e:err.append(str(e)));p.on('request',lambda r:(req.append(r.url),net.append(r.url) if r.url.startswith(('http:','https:')) else None))
 p.goto(url);assert not any('/paquetes/' in x for x in req)
 assert p.locator('#animar').is_disabled();p.locator('#ver').click();p.wait_for_function("document.querySelector('#estado').textContent.startsWith('Fotograma fijo:')")
 first={x.rsplit('/',1)[-1] for x in req if '/paquetes/' in x}; assert 0<len(first)<22,first
 result=p.evaluate("""async()=>{const r=[];for(const id of PixelFXCatalogo.ids){const {fx,core}=await PixelFXCatalogo.cargar(id),v=PixelFXEscena({fx,core}),a=new Uint8ClampedArray(v.w*v.h*4);let visible=0;for(let i=0;i<32;i++){v.update(fx.meta.duration/40);if([2,8,16,24,31].includes(i)){v.dibujar(a);for(let n=3;n<a.length;n+=4) if(a[n]){visible++;break}}}r.push([id,visible,!!fx.act,!!fx.meta.loop])}return r}""")
 ids=[i[0] for i in result];assert len(set(ids))==244 and len({i.split('/')[0] for i in ids})==21;assert hashlib.sha256(('\n'.join(sorted(ids))+'\n').encode()).hexdigest()=='7534cd23f3ab444a074b43e7ecacce163e96301fe56e9e35d69f1c45e57bb53b';assert not [i for i in result if not i[1]], [i for i in result if not i[1]]
 print('244/244 con píxeles visibles; categorías 21; actos',sum(i[2] for i in result),'bucles',sum(i[3] for i in result),'paquetes primera selección',sorted(first),flush=True)
 assert p.evaluate("PixelFXCatalogo.cargar('../ajeno').then(()=>false,()=>true)")
 p.emulate_media(reduced_motion='no-preference');p.locator('#animar').click();p.wait_for_function("document.querySelector('#estado').textContent.startsWith('Reproduciendo')");p.emulate_media(reduced_motion='reduce');p.wait_for_function("document.querySelector('#animar').disabled");assert p.locator('#animar').is_disabled()
 import shutil,tempfile
 with tempfile.TemporaryDirectory() as tmp:
  dest=Path(tmp)/'catalogo';shutil.copytree(repo/'ui/pixelfx/catalogo',dest);missing=dest/'paquetes/fire.js';missing.rename(dest/'reserva')
  p.goto((dest/'index.html').as_uri());p.select_option('#familia','fire');p.locator('#ver').click();p.wait_for_function("document.querySelector('#estado').textContent.startsWith('No se pudo')");(dest/'reserva').rename(missing);p.locator('#ver').click();p.wait_for_function("document.querySelector('#estado').textContent.startsWith('Fotograma fijo:')")
 p.emulate_media(reduced_motion='no-preference')
 assert not net,net
 p.goto((repo/'index.html').as_uri());p.wait_for_function("typeof document.querySelector('#start')?.onclick==='function'");p.evaluate("document.querySelector('#start').click();document.querySelector('#hSet').click();if(!ACC_CFG.photosens)document.querySelector('#sFlash').click()")
 assert p.locator('#catalogoFX').get_attribute('href').endswith('?seguro=1')
 target=p.locator('#catalogoFX').evaluate('e=>e.href');p.goto(target);assert p.locator('#animar').is_disabled()
 p.goto(url);p.evaluate("localStorage.setItem('animesurvivor-accessibility-v1',JSON.stringify({photosens:true}))");p.reload();assert p.locator('#animar').is_disabled();p.locator('#ver').click();p.wait_for_function("document.querySelector('#estado').textContent.startsWith('Fotograma fijo:')")
 c.close();assert not err,err;assert all(i.startswith('https://fonts.googleapis.com/') for i in net),net
 for name in ['BASE','CANDIDATO']:
  root=Path(os.environ['BASE']).resolve() if name=='BASE' and os.getenv('BASE') else repo;times=[];cnt=[]
  for i in range(5):
   c=b.new_context(offline=True);p=c.new_page();requests=[];p.on('request',lambda r:requests.append(r.url))
   start=time.perf_counter();p.goto((root/'index.html').as_uri(),wait_until='domcontentloaded');p.wait_for_function("typeof document.querySelector('#start')?.onclick==='function'");times.append(round((time.perf_counter()-start)*1000));cnt.append(sum('/pixelfx/catalogo/' in x for x in requests));c.close()
  assert not any(cnt);print(name,'arranque ms',times,'mediana',statistics.median(times),'peticiones catálogo',cnt)
 b.close()
