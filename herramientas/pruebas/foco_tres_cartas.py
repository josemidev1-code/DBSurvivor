"""Comprueba el foco real al ganar XP; usa navegador temporal y la versión pública anterior como control."""
from pathlib import Path
import os,subprocess
from playwright.sync_api import sync_playwright
base='7692b802b2fa75824a7e0ca9834f2e05bb7bf4f1'
root=Path(__file__).resolve().parents[2];motor='02 - Código del juego/script.js'
def run(browser,old,width,corrected):
 p=browser.new_page(viewport=dict(width=width,height=568 if width==320 else 390),has_touch=True)
 if old:
  src=subprocess.check_output(['git','show',base+':'+motor],cwd=root).decode()
  p.route('**/script.js*',lambda z:z.fulfill(body=src,content_type='application/javascript'))
 p.add_init_script('let seed=189;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);requestAnimationFrame=()=>1')
 p.goto((root/'index.html').as_uri());p.wait_for_function('!!window.AS',polling=50)
 p.evaluate("AS.start('goku','kame');AS.dropGem(AS.P.x,AS.P.y,AS.P.need);AS.tick(.3)")
 cards=p.locator('#ups button');assert cards.count()==3
 p.wait_for_function("document.activeElement===document.querySelector('#ups button')",polling=50)
 offers=cards.all_text_contents();p.keyboard.press('Shift+Tab')
 focus=p.evaluate("document.activeElement.id||document.activeElement.tagName");print(width,'corregido' if corrected else 'antes',focus,flush=True)
 if not corrected:assert not p.evaluate("document.activeElement.closest('#levelup')!==null")
 else:
  assert focus=='luReroll';p.keyboard.press('Tab');assert cards.first.evaluate("e=>e===document.activeElement")
  p.keyboard.press('Shift+Tab');p.keyboard.press('Enter');p.wait_for_function("!!document.querySelector('#luReroll').disabled&&document.activeElement===document.querySelector('#ups button')",polling=50)
  p.keyboard.press('Shift+Tab');assert cards.last.evaluate("e=>e===document.activeElement");p.keyboard.press('Tab');assert cards.first.evaluate("e=>e===document.activeElement")
  if width==320:cards.nth(1).tap()
  else:p.keyboard.press('Tab');p.keyboard.press('Enter')
  assert p.evaluate("AS.state==='play'&&document.querySelector('#levelup').hidden")
 p.close();return offers
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('BROWSER_BIN') or None,args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in (320,760):
  before=run(b,True,w,False)
  if os.getenv('SOLO_ANTES')!='1':assert run(b,False,w,True)==before
 b.close()
