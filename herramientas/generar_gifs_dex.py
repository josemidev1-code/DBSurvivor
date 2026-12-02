"""Convierte las capturas de grabar_gifs_dex.cjs en GIF para la Dex.
Uso: python herramientas/generar_gifs_dex.py  ->  03 - Dex/gifs/<id>/<clip>.gif y 03 - Dex/gifs.js
"""
import json, os
from PIL import Image
HERR = os.path.dirname(os.path.abspath(__file__))
TMP = os.path.join(HERR, '_gifs_tmp')
DEX = os.path.join(HERR, '..', '03 - Dex')
FPS = 15

def gif(src, dst):
    fs = sorted(f for f in os.listdir(src) if f.endswith('.png'))
    frames = [Image.open(os.path.join(src, f)).convert('RGB').quantize(colors=96, method=Image.Quantize.MEDIANCUT) for f in fs]
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    frames[0].save(dst, save_all=True, append_images=frames[1:], duration=round(1000 / FPS), loop=0, optimize=True, disposal=1)

def main():
    man = json.load(open(os.path.join(TMP, 'manifiesto.json'), encoding='utf-8'))
    viejo = {}
    ruta_js = os.path.join(DEX, 'gifs.js')
    if os.path.exists(ruta_js):
        viejo = json.loads(open(ruta_js, encoding='utf-8').read().split('=', 1)[1].rstrip().rstrip(';'))
    for hid, d in man.items():
        for item in d['tecnicas'] + d['formas']:
            src = os.path.join(TMP, hid, item['clip'])
            if os.path.isdir(src):
                gif(src, os.path.join(DEX, 'gifs', hid, item['clip'] + '.gif'))
            item['gif'] = f"gifs/{hid}/{item['clip']}.gif"
        viejo[hid] = d
    open(ruta_js, 'w', encoding='utf-8').write('// Generado por herramientas/generar_gifs_dex.py. No editar a mano.\nwindow.DEX_GIFS=' + json.dumps(viejo, ensure_ascii=False, separators=(',', ':')) + ';\n')
    print(len(viejo), 'personajes con GIF')

if __name__ == '__main__':
    main()
