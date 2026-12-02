"""Monta la copia web de la Dex (para publicarla como página privada con guardado de elecciones).

Uso:  python herramientas/dex_web.py <carpeta_salida>
Copia la Dex con rutas planas: juego/ (ui_imagenes.js, animaciones_juego.js, interfaz.css), gifs/, hojas/.
Imprime el mapa de archivos (JSON) que hay que publicar junto a index.html.
"""
import json, os, re, shutil, sys
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
DEX = os.path.join(RAIZ, '03 - Dex')
JUEGO = os.path.join(RAIZ, '02 - Código del juego')


def main(out):
    if os.path.isdir(out):
        shutil.rmtree(out)
    os.makedirs(os.path.join(out, 'juego'))
    h = open(os.path.join(DEX, 'index.html'), encoding='utf-8').read()
    h = h.replace('../02 - Código del juego/', 'juego/')
    h = re.sub(r'<!doctype html>\s*<html lang="es">\s*<head>\s*', '', h)
    h = h.replace('<meta name="viewport" content="width=device-width,initial-scale=1">\n', '')
    h = h.replace('</head>\n<body>\n', '').replace('</body>\n</html>', '').replace('</body>', '')
    h = re.sub(r'<a href="produccion.html"[^>]*>.*?</a>', '', h)
    h = h.replace('<script src="datos.js"></script>', '<script>window.DEX_WEB=1</script>\n<script src="datos.js"></script>', 1)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(h)
    for f in ('datos.js', 'gifs.js', 'hojas.js'):
        shutil.copy(os.path.join(DEX, f), out)
    for d in ('gifs', 'hojas'):
        shutil.copytree(os.path.join(DEX, d), os.path.join(out, d))
    for f in ('ui_imagenes.js', 'animaciones_juego.js', 'interfaz.css'):
        shutil.copy(os.path.join(JUEGO, f), os.path.join(out, 'juego'))
    files = {}
    for d, _, fs in os.walk(out):
        for x in fs:
            r = os.path.relpath(os.path.join(d, x), out).replace(os.sep, '/')
            if r != 'index.html':
                files[r] = r
    json.dump(files, open(os.path.join(out, '..', 'dex_files.json'), 'w'))
    print(len(files), 'archivos')


if __name__ == '__main__':
    main(sys.argv[1])
