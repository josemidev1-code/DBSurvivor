"""Perfiles desechables file://; prepara el reloj de los hitos, no el banderín ni la concesión."""
from pathlib import Path
import os,json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[2];motor=(root/'02 - Código del juego/script.js').read_text()
probe="""window.prueba={golpe(){hurt(S.boss,1e9)},perder(){endGame(false)},pausa:pauseGame,reanuda:resume,forma:formasAbiertas,mapas:()=>Object.keys(MAPS).map(mapOpen),roster:openRoster};"""
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('BROWSER_BIN') or None,args=['--no-sandbox','--disable-dev-shm-usage'])
 for old in (False,True):
  ctx=b.new_context(viewport={'width':320,'height':568});p=ctx.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
  p.route('**/script.js*',lambda z:z.fulfill(body=motor.replace('window.AS={',probe+'window.AS={'),content_type='application/javascript'))
  p.add_init_script('requestAnimationFrame=()=>1;')
  def boot():
   p.goto((root/'index.html').as_uri());p.wait_for_function('!!window.prueba',polling=80)
  boot()
  if old:
   p.evaluate("""localStorage.setItem('animesurvivor-save',JSON.stringify({owned:{goku:1,vegeta:4,piccolo:2},tickets:47,zeni:838,pity:3,foo:17,sel:'goku',mprog:{namek:3}}))""");boot()
  owned=lambda:p.evaluate('AS.loadSave().owned')
  original=owned()
  assert original==({'goku':1,'vegeta':4,'piccolo':2} if old else {'goku':1})
  p.evaluate('prueba.roster()')
  if not old:
   for id,req in [('vegeta','primer jefe'),('piccolo','dos primeros')]:
    c=p.locator('#chars .card[data-id='+id+']');assert req in c.inner_text();c.evaluate('b=>b.click()');assert req in p.locator('#rInfo').inner_text() and p.locator('#rPrev').get_attribute('data-id')=='goku'
  def start():p.evaluate("AS.start('goku','kame');AS.P.need=1e8;AS.P.iframe=1e6")
  def trigger(n):p.evaluate('n=>{AS.S.t=n*180-.015;AS.S.bossIdx=n-1;AS.S.spawnT=999;AS.S.freeze=0;AS.tick(.2)}',n)
  start();p.evaluate('AS.S.endless=true;AS.S.nextEndless=0;AS.tick(.08);prueba.golpe()');assert owned()==original
  start();p.evaluate('AS.spawnBoss("raditz");prueba.golpe()');assert owned()==original
  start();p.evaluate('prueba.pausa()');trigger(1);assert p.evaluate('!AS.S.boss');p.evaluate('prueba.reanuda()');trigger(1)
  p.evaluate('prueba.perder()');assert owned()==original
  start();trigger(1);bank=p.evaluate('[AS.loadSave().tickets,AS.loadSave().zeni,AS.loadSave().pity]');p.evaluate('prueba.golpe()');assert p.evaluate('[AS.loadSave().tickets,AS.loadSave().zeni,AS.loadSave().pity]')==bank
  assert owned()['vegeta']==original.get('vegeta',1) and owned().get('piccolo')==original.get('piccolo')
  if not old:assert p.evaluate("prueba.forma('vegeta')")==0
  def back():return p.evaluate("()=>{for(const t of AS.pickups()){t.x=AS.S.isl.x+280;t.y=AS.S.isl.y+190};for(let i=0;i<150&&AS.S.isl;i++){if(AS.state==='levelup')AS.pick(0);AS.tick(.03)};return [AS.S.isl===null,AS.S.avisoRecluta?.text||'',AS.state]}")
  r=back();assert r[0] and r[2]=='play' and ('se une' in r[1])!=old,r
  p.evaluate('prueba.perder()');boot();assert owned()['vegeta']==original.get('vegeta',1)
  start();trigger(2);p.evaluate('prueba.golpe()');assert owned().get('piccolo')==original.get('piccolo')
  start();trigger(1);p.evaluate('prueba.golpe()');r=back();assert 'se une' not in r[1];trigger(2);assert p.evaluate('!!AS.S.boss'),p.evaluate('[AS.state,AS.S.t,AS.S.bossIdx,AS.S.freeze,AS.S.isl]');p.evaluate('prueba.golpe()');r=back();assert r[0] and ('se une' in r[1])!=old,r
  status=p.locator('#hitoAnunciado')
  contenido=status.inner_text();assert 'Siguiente: ' in contenido and ('se une' in contenido)!=old,contenido
  assert 'Siguiente:' in status.aria_snapshot() and 'desbloqueado' not in contenido and p.evaluate("document.activeElement.id!=='hitoAnunciado'")
  assert p.evaluate("AS.loadSave().mprog.kame===2 && prueba.mapas().length===24 && prueba.mapas().every(Boolean)")
  p.evaluate("AS.tick(4.5)");assert p.evaluate('!AS.S.avisoRecluta') and status.inner_text()==contenido
  boot();assert not status.inner_text();assert owned()==(original if old else {'goku':1,'vegeta':1,'piccolo':1})
  start();trigger(1);p.evaluate('prueba.golpe()');back();trigger(2);p.evaluate('prueba.golpe()');back();assert not status.inner_text()

  if old:assert p.evaluate("AS.loadSave().foo===17&&AS.loadSave().pity===3&&AS.loadSave().mprog.namek===3")
  for hero in ('vegeta','piccolo'):
   p.evaluate('prueba.roster()');p.locator('#chars .card[data-id='+hero+']').click();p.locator('#rPlayForm').click();p.locator('#mapCards [data-map=kame]').click()
   assert p.evaluate('[AS.state,AS.S.hid,AS.P.form]')==['play',hero,0];boot()
  assert not err,err;print('Guardado viejo' if old else 'Guardado nuevo',owned(),flush=True);ctx.close()
 b.close()
