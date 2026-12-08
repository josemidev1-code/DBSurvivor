"""Auditoría del patrón público exacto anterior al candidato, desde el index real.
BROWSER_BIN=/ruta/chromium python herramientas/pruebas/dodoria_onda_base.py
"""
from pathlib import Path
import os,json,subprocess
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parents[2]
with sync_playwright() as pw:
 kw=dict(headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--allow-file-access-from-files'])
 if os.getenv('BROWSER_BIN'):kw['executable_path']=os.environ['BROWSER_BIN']
 b=pw.chromium.launch(**kw);p=b.new_page(viewport={'width':760,'height':390})
 hist=subprocess.check_output(['git','-C',str(base),'show','fe72ee68710f8db1fd635a137db45dd347e44b70:02 - Código del juego/script.js'],text=True);p.route('**/script.js*',lambda x:x.fulfill(body=hist,content_type='application/javascript'));p.route('https://**',lambda x:x.abort());p.add_init_script('window.requestAnimationFrame=f=>1');p.goto((base/'index.html').as_uri());p.wait_for_function('!!window.AS',polling=80)
 p.evaluate("AS.start('goku','namek');AS.enemySprite('dodoria');AS.enemySprite('blueB')")
 p.wait_for_function("AS.enemySprite('dodoria').pk?.Cast&&AS.enemySprite('blueB').pk?.Cast",polling=80)
 r=p.evaluate("""()=>{const out=[];for(const m of ['namek','redribbon']){
  let seed=317;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);AS.start('goku',m);const s=AS.S,p=AS.P;s.t=179.99;s.spawnT=s.evT=999;p.moves={};p.order=[];p.sigs=[];AS.tick(1/30);
  const e=s.boss,I=s.isl,born=s.t;let dash=null,beam=null,ballAt=null,shots=new Set(),kinds={},phase=0,bs;
  // Deja vivo el jefe y al jugador para observar dos ciclos; no fuerza ataques.
  p.iframe=1e5;for(let i=0;i<30*18;i++){AS.tick(1/30);const t=+(s.t-born).toFixed(2);
   if(!dash&&e.aiS>0)dash=[t,e.dx,e.dy];if(AS.ebeamT()!==null){beam??=t;if(bs===null||bs===undefined)phase++}bs=AS.ebeamT();
   for(const q of AS.eshots())if(!shots.has(q)){shots.add(q);kinds[q.k]=(kinds[q.k]||0)+1;ballAt??=t}}
  out.push({m,t:Math.round(born),jefe:e.type,arena:I.map,desde:I.from,ai:e.ai,shootT:e.shootT,shootDef:AS.ET[e.type]?.shoot||0,dash,beam,phase,ballAt,kinds,arte:Object.keys(e.spr.pk).filter(k=>['Attack','Cast','Pow','Walk','Idle'].includes(k))})
 }return out}""");print(json.dumps(r,ensure_ascii=False))
 assert r[0]['jefe']=='dodoria' and r[0]['arena']=='kame' and r[0]['ai']=='dash' and r[0]['dash'] and r[0]['phase']>=1 and r[0]['kinds'].get('ball',0)>=3 and 'eraser' not in r[0]['kinds'],r
 assert r[1]['jefe']=='blueB' and r[1]['dash'],r;b.close()
