"""Piloto original de animación por capas: no usa ni modifica ningún sprite del juego."""
import argparse
import base64
import json
import math
import tempfile
import shutil
from pathlib import Path

from PIL import Image, ImageDraw

try:
    from .borrador_piskel import exportar, leer_rig
except ImportError:
    from borrador_piskel import exportar, leer_rig

PALETA = {
    'linea': '#18232d', 'teal0': '#254952', 'teal1': '#397d82', 'teal2': '#62b2ac',
    'navy0': '#253a51', 'navy1': '#3f5770', 'navy2': '#7592a4',
    'skin0': '#9b5b42', 'skin1': '#cc9362', 'skin2': '#efc991',
    'copper0': '#a04d36', 'copper1': '#d48143', 'cream': '#e5dcc0',
    'metal': '#a7d9ca', 'dark': '#111c28'
}


def dibujo(size, comandos):
    # Diseños de píxel originales, dibujados a resolución nativa para este piloto.
    image = Image.new('RGBA', size)
    d = ImageDraw.Draw(image)
    for tipo, puntos, color in comandos:
        getattr(d, tipo)(puntos, fill=PALETA[color])
    return image


def crear_piezas(folder):
    folder = Path(folder)
    sprites = {
        'cabeza': dibujo((16, 15), [
            ('polygon', [(4,0),(11,0),(14,3),(15,8),(13,9),(13,12),(10,14),(6,14),(3,11),(1,10),(1,4)], 'linea'),
            ('polygon', [(4,1),(10,1),(13,3),(13,7),(5,9),(2,8),(2,4)], 'teal0'),
            ('polygon', [(4,2),(10,2),(12,4),(12,5),(5,7),(3,6),(3,4)], 'teal1'),
            ('line', [(4,3),(9,2),(11,3)], 'teal2'),
            ('polygon', [(7,7),(12,6),(14,8),(12,9),(12,11),(10,13),(7,12),(5,10)], 'skin1'),
            ('polygon', [(8,8),(12,8),(12,10),(10,12),(8,11)], 'skin2'),
            ('rectangle', (10,7,13,8), 'dark'),
            ('point', (11,7), 'metal'),
            ('rectangle', (1,7,5,9), 'copper0'),
            ('rectangle', (2,7,5,8), 'copper1'),
            ('line', [(8,13),(10,13)], 'skin0'),
        ]),
        'torso': dibujo((15, 16), [
            ('polygon', [(3,0),(10,0),(13,3),(13,8),(11,12),(12,14),(10,15),(4,15),(2,13),(1,5)], 'linea'),
            ('polygon', [(3,1),(9,1),(12,4),(12,7),(10,11),(11,13),(4,13),(3,10),(2,5)], 'teal0'),
            ('polygon', [(4,2),(9,2),(11,4),(11,7),(9,10),(4,10),(3,5)], 'teal1'),
            ('line', [(4,3),(8,3),(10,5)], 'teal2'),
            ('polygon', [(3,0),(10,1),(11,3),(8,4),(3,3)], 'copper0'),
            ('line', [(4,1),(8,2),(10,2)], 'copper1'),
            ('rectangle', (4,12,10,14), 'navy0'),
            ('rectangle', (7,12,9,13), 'cream'),
            ('line', [(3,6),(4,9),(4,11)], 'navy0'),
        ]),
        'pierna_trasera': dibujo((15, 15), [
            ('polygon', [(8,0),(14,1),(13,7),(8,11),(7,13),(8,14),(1,14),(0,11),(5,8),(6,4)], 'linea'),
            ('polygon', [(9,1),(13,2),(12,6),(7,10),(6,12),(2,12),(1,11),(6,8),(7,4)], 'navy0'),
            ('line', [(9,2),(10,6),(6,9)], 'navy1'),
            ('polygon', [(1,11),(6,11),(7,13),(2,13)], 'teal0'),
            ('line', [(1,13),(6,13)], 'navy2'),
        ]),
        'pierna_frontal': dibujo((16, 15), [
            ('polygon', [(2,0),(8,0),(10,3),(10,7),(13,10),(15,11),(15,14),(7,14),(6,10),(4,8),(0,5)], 'linea'),
            ('polygon', [(2,1),(7,1),(9,3),(9,7),(12,10),(13,11),(8,12),(7,9),(5,7),(1,4)], 'navy1'),
            ('polygon', [(3,2),(6,2),(8,4),(8,6),(6,6),(3,4)], 'navy2'),
            ('polygon', [(8,10),(11,10),(14,12),(14,13),(8,13)], 'teal0'),
            ('line', [(8,12),(14,12)], 'teal1'),
            ('line', [(9,14),(14,14)], 'dark'),
        ]),
        'brazo_trasero': dibujo((12, 13), [
            ('polygon', [(1,0),(6,0),(8,4),(7,7),(10,8),(11,11),(9,12),(4,11),(1,6),(0,3)], 'linea'),
            ('polygon', [(2,1),(5,1),(7,4),(6,7),(4,8),(2,5),(1,3)], 'teal0'),
            ('line', [(2,2),(5,3)], 'teal1'),
            ('polygon', [(5,7),(8,8),(9,9),(9,11),(5,10)], 'skin0'),
            ('rectangle', (8,9,10,11), 'cream'),
        ]),
        'brazo_superior': dibujo((10, 7), [
            ('polygon', [(1,0),(5,0),(8,1),(9,3),(8,5),(4,6),(1,5),(0,3)], 'linea'),
            ('polygon', [(1,1),(5,1),(7,2),(8,3),(7,4),(4,5),(1,4)], 'teal1'),
            ('line', [(2,1),(5,1),(7,2)], 'teal2'),
            ('rectangle', (6,3,8,4), 'skin0'),
        ]),
        'antebrazo': dibujo((13, 8), [
            ('polygon', [(0,2),(4,1),(7,1),(8,0),(11,0),(12,2),(12,5),(11,7),(8,7),(6,6),(1,6),(0,4)], 'linea'),
            ('polygon', [(1,2),(5,2),(7,3),(7,5),(2,5),(1,4)], 'skin1'),
            ('line', [(2,2),(5,2),(6,3)], 'skin2'),
            ('rectangle', (6,1,8,6), 'copper0'),
            ('line', [(7,2),(7,5)], 'copper1'),
            ('polygon', [(9,1),(11,1),(11,3),(10,4),(11,5),(10,6),(8,6),(8,3)], 'cream'),
            ('line', [(10,2),(11,2)], 'metal'),
            ('point', (9,5), 'skin0'),
        ]),
    }
    for nombre, image in sprites.items():
        image.save(folder / f'{nombre}.png')


def crear_rig(folder):
    folder = Path(folder)
    crear_piezas(folder)
    # Las doce poses derivan de las siete piezas de píxel del luchador original.
    # Retención de guardia/impacto, preparación y vuelta; pies en la misma línea.
    dx = [0,0,-1,-2,-2,1,3,3,2,0,0,0]
    dy = [0,0,1,1,2,0,-1,-1,0,1,0,0]
    upper = [75,75,95,120,145,20,-4,-4,35,80,75,75]
    lower = [-78,-78,-90,-105,-122,-35,-3,-3,-52,-85,-78,-78]
    n = len(dx)

    def capa(nombre, archivo, pivote, origen, claves=None):
        out = {'nombre': nombre, 'archivo': archivo+'.png', 'pivote': pivote, 'origen': origen}
        if claves:
            out['claves'] = claves
        return out

    torso = [dict(f=i, dx=dx[i], dy=dy[i]) for i in range(n)]
    cabeza = [dict(f=i, dx=dx[i], dy=dy[i]) for i in range(n)]
    hombro = (27, 20)
    hombro_keys = [dict(f=i, dx=dx[i], dy=dy[i], ang=upper[i]) for i in range(n)]
    codo_keys = []
    codo_base = (hombro[0]+7, hombro[1])
    for i in range(n):
        theta = math.radians(upper[i])
        cx = hombro[0]+dx[i]+round(7*math.cos(theta))
        cy = hombro[1]+dy[i]+round(7*math.sin(theta))
        codo_keys.append(dict(f=i, dx=cx-codo_base[0], dy=cy-codo_base[1], ang=lower[i]))
    capas = [
        capa('Pierna trasera','pierna_trasera',[10,2],[20,29]),
        capa('Pierna frontal','pierna_frontal',[3,2],[23,29]),
        capa('Brazo trasero','brazo_trasero',[2,1],[18,20],torso),
        capa('Torso','torso',[7,13],[23,30],torso),
        capa('Cabeza','cabeza',[8,13],[23,19],cabeza),
        capa('Brazo superior','brazo_superior',[1,3],list(hombro),hombro_keys),
        capa('Antebrazo y guante','antebrazo',[1,4],list(codo_base),codo_keys)
    ]
    data = {'nombre':'Aster - golpe directo (piloto original)', 'ancho':52, 'alto':48,
            'fotogramas':n, 'fps':14, 'capas':capas}
    p = folder/'rig.json'
    p.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
    return p


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--salida', type=Path, required=True)
    args = p.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        path = crear_rig(tmp)
        resultado = exportar(leer_rig(path),args.salida,demo=True)
        shutil.copytree(path.parent, args.salida/"fuentes")
    print(f'{resultado["fotogramas"]} fotogramas de un personaje original; 0 créditos.')
    for warning in resultado['alertas']:
        print('AVISO:',warning)


if __name__ == '__main__':
    main()
