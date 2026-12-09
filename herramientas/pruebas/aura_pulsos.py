"""Ficha de Aura Destructora: A/B en Chromium desde una gema real, sin tocar perfiles existentes."""
import os,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[2];motor='02 - Código del juego/script.js';base='d1cbb2f184c603f3038cd206ed4ca1cf18066c23'
fixture="""window.ensayoAura={oferta(n,pow){for(let seed=1;seed<256;seed++){AS.start('goku','kame');let k=seed;Math.random=()=>((k=(Math.imul(k,1664525)+1013904223)>>>0)/4294967296);P.cards.aura_burst=n;P.cards.power=pow;AS.dropGem(P.x,P.y,P.need);AS.tick(.1);if(document.querySelector('#ups [data-item=aura_burst]'))return [seed,[...document.querySelectorAll('#ups button')].map(b=>b.dataset.item)]}throw Error('No apareció la pasiva')},medir(){P.auraTick=0;let r=[];S.spawnT=999;P.sigT=99;P.iframe=1e5;P.moves={};P.order=[];P.sigs=[];S.ev=null;enemies=[];Math.random=()=>.61;let crear=(x,b)=>{AS.spawnAt('soldier',x,-3);let e=enemies.at(-1);e.hp=e.maxhp=1e4;e.spd=0;e.boss=b;e.atkCd=1e5;return e};let es=[crear(12,false),crear(-12,true)];for(let i=0;i<42;i++){update(1/60);r.push(es.map(e=>e.hp))}return r}};"""
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('BROWSER_BIN') or None,args=['--no-sandbox','--disable-dev-shm-usage']);previous={}
 for old in (True,False):
  src=subprocess.check_output(['git','-C',str(root),'show',base+':'+motor]).decode() if old else (root/motor).read_text()
  for w,h in ((320,568),(760,390)):
   p=b.new_page(viewport={'width':w,'height':h},has_touch=True);p.add_init_script('requestAnimationFrame=()=>1')
   p.route('**/script.js*',lambda z:z.fulfill(body=src.replace('window.AS={',fixture+'window.AS={'),content_type='application/javascript'))
   p.goto((root/'index.html').as_uri());p.wait_for_function('!!window.ensayoAura',polling=50)
   for n,power,nums in ((0,0,'0 → 4,8'),(1,0,'4,8 → 9,6'),(0,1,'0 → 5,376'),(1,1,'5,376 → 10,752')):
    options=p.evaluate('([n,t])=>ensayoAura.oferta(n,t)',[n,power]);card=p.locator('#ups button[data-item=aura_burst]');ds=card.locator('.ds')
    if not old:
     assert 'Daño base a enemigos cercanos: '+nums+' por pulso (0,3 s).' in ds.inner_text() and 'No afecta a jefes.' in ds.inner_text()
     assert ds.evaluate('e=>{const r=e.getBoundingClientRect(),c=e.closest("button").getBoundingClientRect();return r.left>=c.left&&r.right<=c.right+.5&&r.bottom<=c.bottom+.5&&e.scrollWidth<=e.clientWidth+1}')
    else:assert 'continuamente' in ds.inner_text()
    card.tap();rows=p.evaluate('ensayoAura.medir()');assert rows[0][0]<1e4 and all(z[1]==1e4 for z in rows),(n,power,rows[:2],rows[-1],p.evaluate('[AS.state,AS.P.cards]'))
    hits=[i for i,row in enumerate(rows) if i==0 or row[0]!=rows[i-1][0]];assert len(hits)>=2
    assert abs((1e4-rows[0][0])-(n+1)*16*(1+.12*power)*.3)<1e-8
    key=(w,n,power)
    if old:previous[key]=(options,rows)
    else:assert (options,rows)==previous[key]
   print(w,'antes' if old else 'corregido','4 estados; cartas y 42 cuadros por estado',flush=True);p.close()
 b.close()
