"""Compara el mismo 'piccoloB' sin rebautizar: cuatro llegadas fuera de alcance en la revisión pública y en el candidato. Los temporizadores de salvas siguen un reloj del ensayo."""
import subprocess,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parents[2];motor='02 - Código del juego/script.js';ref='f208b9da376b76787775808ba5cf856efe54ca43';old=subprocess.check_output(['git','-C',str(base),'show',ref+':'+motor],text=True)
def medir(b,viejo):
 p=b.new_page(viewport={'width':760,'height':520});p.route('https://**',lambda x:x.abort())
 if viejo:p.route('**/script.js*',lambda z:z.fulfill(body=old,content_type='application/javascript'))
 p.add_init_script('window.requestAnimationFrame=f=>1');p.goto((base/'index.html').as_uri());p.wait_for_function('!!window.AS',polling=80);p.evaluate("AS.start('krilin','budokai');AS.enemySprite('piccoloB')");p.wait_for_function("AS.enemySprite('piccoloB').pk?.Attack3",polling=80)
 r=p.evaluate("""()=>{const A=AS,out=[];for(const [m,j] of [['kaio',3],['lookout',3],['paoz',4],['bosque',4],['budokai',1]]){
 let seed=5;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);A.start('krilin',m);const s=A.S,p=A.P;s.bossIdx=j-1;s.t=180*j-.01;s.minute=99;s.spawnT=s.evT=999;s.waveIdx=8;s.ringIdx=5;p.iframe=1e6;p.need=1e8;p.moves={};p.order=[];p.sigs=[];A.tick(1/30);
 const e=s.boss,I=s.isl;if(e.type!=='piccoloB')throw Error('Otro actor '+m);let sec=0,cola=[],balas=new Set,act=[],tipos={},normal=setTimeout;
 try{window.setTimeout=(f,ms=0)=>{cola.push([sec+ms/1000,f]);return 1};for(let k=0;k<30*9;k++){sec+=1/30;A.tick(1/30);const listas=cola.filter(z=>z[0]<=sec);cola=cola.filter(z=>z[0]>sec);for(const q of listas)q[1]();
   let num=0;for(const q of A.eshots())if(!balas.has(q)){balas.add(q);num++;tipos[q.k]=(tipos[q.k]||0)+1}if(num)act.push([k,num])}}
 finally{window.setTimeout=normal}
 out.push({m,j,et:A.ET[e.type].n,ai:e.ai,nombre:I.name,tabla:e.spr.pk===A.scHero('piccolo',0),brazo:!!e.brazo23,tipos,act,cnt:e.cnt||0})}return out}""");p.close();return r
with sync_playwright() as pw:
 kw=dict(headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--allow-file-access-from-files'])
 if os.getenv('BROWSER_BIN'):kw['executable_path']=os.environ['BROWSER_BIN']
 b=pw.chromium.launch(**kw);a=medir(b,True);n=medir(b,False);print('Otros cuatro encuentros sin modificar:');print(json.dumps(n[:4],ensure_ascii=False));print('Torneo anterior:',a[-1]);print('Torneo actual:',n[-1])
 assert a[:4]==n[:4],(a,n);assert a[-1]['et']=='PICCOLO DAIMAKU' and a[-1]['ai']=='frieza' and not a[-1]['brazo'] and a[-1]['tipos'].get('ball',0)>0,a[-1]
 if n[-1]['brazo']:assert not n[-1]['tipos'] and n[-1]['tabla'],n[-1]
 b.close()
