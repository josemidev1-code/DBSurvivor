"""Empaqueta solo src JS oficial. Entrada: checkout local exacto (sin instalar ni ejecutar npm)."""
from pathlib import Path
import subprocess as sp,sys,re,json,hashlib
base=Path(sys.argv[1]).resolve();out=Path(__file__).resolve().parents[2]/'ui/pixelfx/catalogo'
pin='5294518ce7c72e48b6100a744596e0acf57f2826'
def git(*a):return sp.check_output(['git','-C',str(base),*a])
assert git('rev-parse','HEAD').decode().strip()==pin
src={p:git('show',pin+':'+p).decode() for p in git('ls-tree','-r','--name-only',pin,'src').decode().splitlines() if p.endswith('.js')}
ids=re.findall(r'^  "([\w/-]+)": \w+,',src['src/fx/index.js'],re.M)
assert len(ids)==len(set(ids))==244
packs={};checks={}
for p,s in src.items():
 group=p.split('/')[2] if p.startswith('src/fx/') and p.count('/')==3 else 'core'
 packs.setdefault(group,{})[p]=s
 checks[p]=hashlib.sha256(s.encode()).hexdigest()
def js(j):return json.dumps(j,ensure_ascii=True,separators=(',',':'))
for k,v in sorted(packs.items()):
 (out/'paquetes'/(k+'.js')).write_text('/* Patch PixelFX MIT; véanse LICENSE y NOTICE.md. */\nPixelFXCatalogo.registrar('+js(k)+','+js(v)+');\n')
(out/'registro.js').write_text('/* Registro de IDs; no ejecuta efectos. */\nwindow.PixelFXRegistro=Object.freeze('+js(ids)+');\n')
(out/'origen.json').write_text(json.dumps({'revision':pin,'efectos':len(ids),'sha256_fuentes_utf8':checks},indent=2)+'\n')
for f in ('NOTICE.md','LICENSE'):(out/f).write_bytes(git('show',pin+':'+f))
print(len(ids),len(src),len(packs),'paquetes')
