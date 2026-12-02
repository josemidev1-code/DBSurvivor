"""Hojas de sprites de cada personaje para la Dex: todas las hojas (packs) que hay en sprites/ de ese personaje,
cada una montada en una rejilla de fotogramas que se puede pulsar para elegir movimientos y ataques.

Uso:  python herramientas/hojas_personajes.py goku vegeta gohan piccolo krilin
Escribe: 03 - Dex/hojas/<id>/<n>.png (rejillas, no se suben a git) y 03 - Dex/hojas.js (window.DEX_HOJAS).
"""
import json, os, sys, re
from multiprocessing import Pool
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import montar_animaciones as M
from PIL import Image

RAIZ = M.RAIZ
SP = M.SPRITES
DEX = os.path.join(RAIZ, '03 - Dex')
EXT = ('.png', '.gif', '.jpg', '.jpeg')
# Qué carpetas son de cada personaje: palabras que deben aparecer en la ruta y palabras que la descartan.
GRUPOS = {
    'goku': (['goku'], ['black', 'gogeta', 'vegetto', 'vegito', 'gotenks']),
    'vegeta': (['vegeta'], ['vegetto', 'vegito', 'gogeta', 'baby', 'rey vegeta', 'king vegeta']),
    'gohan': (['gohan'], ['goten', 'gotenks']),
    'piccolo': (['piccolo', 'picoro'], []),
    'krilin': (['krilin', 'krillin'], []),
}


SAGA = {'00_Dragon_Ball_Z': 'Dragon Ball Z', '01_Dragon_Ball_Super': 'Dragon Ball Super', '02_GT': 'GT', '03_Daima': 'Daima',
        '04_Heroes_y_videojuegos': 'Heroes / videojuegos', '05_Fanmade_y_alternativos': 'Fanmade', '07_Personajes_sin_saga_concreta': 'Sin saga',
        '09_Packs_mixtos_por_revisar': 'Pack mixto'}
AUTORES = [(r'andr[eé]s(ito)?(\s*gamen(\s*anim\w*)?)?\b', 'Andrés Gamen'), (r'\bswl\s*\+?', 'estilo SWL'), (r'\bulsw\b', 'estilo ULSW'), (r'\blsw\b', 'estilo LSW'),
           (r'\bdbfz\b', 'estilo FighterZ'), (r'strice12', 'Strice12')]
SIGLAS = {'ssj': 'SSJ', 'ui': 'UI', 'mui': 'MUI', 'dbs': 'DBS', 'dbz': 'DBZ', 'gt': 'GT', 'hd': 'HD', 'tdp': 'TdP', 'exe': 'EXE', 'v1': 'v1', 'v2': 'v2', 'v3': 'v3'}


def titulo(nombre):
    """Nombre legible de una hoja: «Goku SSJ3 · Saga Majin Buu» y aparte el autor o estilo."""
    m = re.match(r'^(\d+)_(.*)$', nombre)
    num, t = (m.group(1), m.group(2)) if m else ('', nombre)
    autor = []
    for pat, nom in AUTORES:
        if re.search(pat, t, re.I):
            autor.append(nom)
            t = re.sub(pat, ' ', t, flags=re.I)
    t = re.sub(r'(?i)\b(by|hecho por|sprites?|sprite hd|mejorado|new versi[oó]n|animaci[oó]ns?|animations)\b', ' ', t)
    t = re.sub(r'[✓👍()\[\]]', ' ', t).replace('.', ' ')
    partes = [x.strip(' -_') for x in re.split(r',', t) if x.strip(' -_')]
    def bonito(x):
        return ' '.join(SIGLAS.get(w.lower(), w.upper() if re.match(r'(?i)^ssj\d*$', w) else w.capitalize() if w.isupper() or w.islower() else w) for w in x.split())
    partes = [bonito(x) for x in partes if x.strip()]
    return ' · '.join(partes) or nombre, num, ', '.join(autor)


def packs_de(pj):
    inc, exc = GRUPOS[pj]
    out = []
    for d, _, fs in os.walk(SP):
        rel = os.path.relpath(d, SP).replace(os.sep, '/')
        low = rel.lower()
        if rel.startswith(('06_', '08_')) or not any(w in low for w in inc) or any(w in low for w in exc):
            continue
        ims = sorted([x for x in fs if x.lower().endswith(EXT)], key=M.nat)
        if ims:
            out.append((rel, ims))
    return sorted(out)


def rejilla(n):
    cell = 64 if n <= 120 else 48 if n <= 300 else 36
    cols = min(n, 14 if cell == 64 else 18 if cell == 48 else 24)
    return cell, cols, -(-n // cols)


def montar(args):
    rel, ims, dst = args
    if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(os.path.join(SP, rel)):
        return dst
    cell, cols, rows = rejilla(len(ims))
    sheet = Image.new('RGB', (cols * (cell + 2) + 2, rows * (cell + 2) + 2), (233, 226, 214))
    for i, x in enumerate(ims):
        try:
            im = M.limpiar(os.path.join(SP, rel, x))
        except Exception:
            continue
        bb = im.getbbox()
        if not bb:
            continue
        im = im.crop(bb)
        s = min(cell / im.width, cell / im.height)
        s = max(1, int(s)) if s >= 1 else s
        im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.NEAREST)
        sheet.paste(im, (2 + (i % cols) * (cell + 2) + (cell - im.width) // 2, 2 + (i // cols) * (cell + 2) + (cell - im.height)), im)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    sheet.save(dst, optimize=True)
    return dst


def main():
    pjs = sys.argv[1:] or list(GRUPOS)
    hd = json.load(open(os.path.join(RAIZ, 'herramientas', 'hdef.json'), encoding='utf-8'))
    uso = {}
    for h, fs in M.leer_config().items():
        for f, s in fs.items():
            if s.get('pack'):
                forms = hd.get(h, {}).get('forms') or []
                nm = hd.get(h, {}).get('name', h).title()
                fo = forms[int(f)].title() if f.isdigit() and int(f) < len(forms) else f
                uso.setdefault(s['pack'], []).append({'h': h, 'f': f, 'txt': f'{nm} · {fo}' if len(forms) > 1 else nm})
    ruta_js = os.path.join(DEX, 'hojas.js')
    todo = {}
    if os.path.exists(ruta_js):
        todo = json.loads(open(ruta_js, encoding='utf-8').read().split('=', 1)[1].rstrip().rstrip(';'))
    trabajos = []
    for pj in pjs:
        lista = []
        for k, (rel, ims) in enumerate(packs_de(pj)):
            cell, cols, rows = rejilla(len(ims))
            img = f'hojas/{pj}/{k:03d}.png'
            trabajos.append((rel, ims, os.path.join(DEX, img)))
            partes = rel.split('/')
            tit, num, autor = titulo(partes[-1])
            lista.append({'id': f'{pj}_{k:03d}', 'codigo': f'{pj.upper()} #{k + 1}', 'titulo': tit, 'num': num, 'autor': autor,
                          'sagaNombre': SAGA.get(partes[0], partes[0]), 'ruta': 'sprites/' + rel, 'nombre': partes[-1], 'saga': partes[0],
                          'n': len(ims), 'cell': cell, 'cols': cols, 'rows': rows, 'img': img, 'uso': uso.get(rel, [])})
        todo[pj] = lista
        print(pj, len(lista), 'hojas', sum(x['n'] for x in lista), 'fotogramas', flush=True)
    with Pool(4) as p:
        for i, _ in enumerate(p.imap_unordered(montar, trabajos), 1):
            if i % 20 == 0:
                print(i, '/', len(trabajos), flush=True)
    open(ruta_js, 'w', encoding='utf-8').write('// Generado por herramientas/hojas_personajes.py. No editar a mano.\nwindow.DEX_HOJAS=' + json.dumps(todo, ensure_ascii=False, separators=(',', ':')) + ';\n')
    print('hecho')


if __name__ == '__main__':
    main()
