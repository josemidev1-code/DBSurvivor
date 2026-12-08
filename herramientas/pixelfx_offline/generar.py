"""Regenera únicamente los dos atlas de PixelFX. Necesita red, Node >=22 y Pillow.
Sin npm, sin scripts de instalación del proveedor. Cada archivo se verifica antes de importarlo.
"""
import hashlib,json,subprocess,tempfile,urllib.request
from pathlib import Path
from PIL import Image
HERE=Path(__file__).resolve().parent
OUT=HERE.parent.parent/'ui'/'pixelfx'
REF='5294518ce7c72e48b6100a744596e0acf57f2826'
def bake():
    manifest=json.loads((HERE/'upstream-blobs.json').read_text(encoding='utf-8-sig'))
    with tempfile.TemporaryDirectory(prefix='dbs-pixelfx-') as tmp:
        tmp=Path(tmp)
        for name,sha in manifest.items():
            dest=tmp/name;dest.parent.mkdir(parents=True,exist_ok=True)
            data=urllib.request.urlopen('https://raw.githubusercontent.com/patch-gg/pixelfx/'+REF+'/'+name,timeout=35).read()
            assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==sha,name
            dest.write_bytes(data)
        (tmp/'package.json').write_text('{"type":"module"}')
        subprocess.run(['node','--permission','--allow-fs-read='+str(tmp),'--allow-fs-read='+str(HERE),'--allow-fs-write='+str(tmp),str(HERE/'render.mjs'),str(tmp)],check=True)
        OUT.mkdir(exist_ok=True,parents=True)
        for name,size in [('hit-spark',(96*12,60)),('xp-orb',(52*18,32*3))]:
            im=Image.frombytes('RGBA',size,(tmp/(name+'.rgba')).read_bytes())
            assert im.getchannel('A').getextrema()==(0,255),name
            im.save(OUT/(name+'.png'),optimize=True)
        (OUT/'LICENSE.txt').write_bytes((tmp/'LICENSE').read_bytes())
if __name__=='__main__':bake()
