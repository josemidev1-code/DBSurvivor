"""Observa la versión pública anterior, no sustituye la arena ni llama a la función de disparo."""
from pathlib import Path
import subprocess,os,json
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parents[2];motor='02 - Código del juego/script.js'
viejo=subprocess.check_output(['git','-C',str(base),'show','47327865:'+motor],text=True)
with sync_playwright() as pw:
 kw=dict(headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--allow-file-access-from-files'])
 if os.getenv('BROWSER_BIN'):kw['executable_path']=os.environ['BROWSER_BIN']
 b=pw.chromium.launch(**kw);p=b.new_page(viewport={'width':760,'height':520});p.route('**/script.js*',lambda q:q.fulfill(body=viejo,content_type='application/javascript'));p.route('https://**',lambda q:q.abort());p.add_init_script('window.requestAnimationFrame=f=>1');p.goto((base/'index.html').as_uri());p.wait_for_function('!!window.AS',polling=80)
 p.evaluate("AS.start('goku','tierra');AS.enemySprite('nappa')");p.wait_for_function("AS.enemySprite('nappa').pk?.Up",polling=80)
 r=p.evaluate("""()=>{const out=[];for(const [m,id,j] of [['tierra','nappa',2],['vegetasei','nappa',3]]){
 let seed=317;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 AS.start('goku',m);const s=AS.S,P=AS.P;s.bossIdx=j-1;s.t=180*j-.01;s.minute=99;s.spawnT=s.evT=999;s.waveIdx=8;s.ringIdx=5;P.iframe=1e5;P.moves={};P.order=[];P.sigs=[];AS.tick(1/30);
 const e=s.boss,T=s.t;if(e.type!==id)throw Error('Otro jefe');let en=false,ondas=false,disparos=new Set,embestidas=[];
 for(let i=0;i<30*18;i++){AS.tick(1/30);const z=e.aiS>0;if(z&&!en)embestidas.push(+((s.t-T).toFixed(2)));en=z;ondas||=AS.ebeamT()!==null;for(const q of AS.eshots())disparos.add(q.k)}
 out.push({m,j,arena:s.isl.name,ai:e.ai,shootT:e.shootT,embestidas,ondas,disparos:[...disparos]})}return out}""");print(json.dumps(r,ensure_ascii=False,indent=2))
 assert r[0]['arena']=='TORNEO DE ARTES MARCIALES' and all(x['ai']=='dash' and x['shootT']==0 and len(x['embestidas'])>=3 and not x['ondas'] and not x['disparos'] for x in r),r;b.close()
