"""Crea borradores de animación a coste cero desde capas PNG originales/autorizadas.

Usa poses clave e interpolación de piezas rígidas, sin IA ni red, con píxeles nítidos.
Produce un .piskel monocapa editable, hoja PNG, GIF y tiras por capa para revisar.
No importa nada al juego ni cambia sprites/ o las configuraciones de animación.
"""
import argparse
import base64
import hashlib
import io
import json
import math
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

IDENTIDAD = {'dx': 0, 'dy': 0, 'ang': 0}


def entero(v, minimo, maximo, nombre):
    if type(v) is not int or not minimo <= v <= maximo:
        raise ValueError(f'{nombre}: entero esperado entre {minimo} y {maximo}')
    return v


def par(v, nombre, limite=512):
    if not isinstance(v, list) or len(v) != 2:
        raise ValueError(f'{nombre}: se esperan dos coordenadas')
    return tuple(entero(n, -limite, limite, nombre) for n in v)


def leer_rig(path):
    path = Path(path)
    raw = json.loads(path.read_text(encoding='utf-8'))
    w = entero(raw.get('ancho'), 8, 256, 'ancho')
    h = entero(raw.get('alto'), 8, 256, 'alto')
    n = entero(raw.get('fotogramas'), 2, 64, 'fotogramas')
    fps = entero(raw.get('fps', 12), 1, 60, 'fps')
    capas = raw.get('capas')
    if not isinstance(capas, list) or not 1 <= len(capas) <= 16:
        raise ValueError('Se necesitan entre 1 y 16 capas, de atrás hacia delante')
    if w*h*n*len(capas) > 8_000_000:
        raise ValueError('Demasiados píxeles: reduce lienzo, capas o fotogramas')
    nombre = raw.get('nombre', 'borrador')
    if not isinstance(nombre, str) or not nombre.strip() or len(nombre) > 100:
        raise ValueError('Nombre de borrador inválido')
    recursos = []
    nombres = set()
    for i, c in enumerate(capas):
        label = c.get('nombre', f'Capa {i+1}')
        if not isinstance(label, str) or not label.strip() or label in nombres:
            raise ValueError('Cada capa debe tener un nombre distinto')
        nombres.add(label)
        f = c.get('archivo')
        if not isinstance(f, str) or Path(f).is_absolute() or Path(f).suffix.lower() != '.png':
            raise ValueError(f'{label}: archivo PNG relativo al rig')
        base = path.parent.resolve()
        src = (base / f).resolve()
        if not src.is_relative_to(base):
            raise ValueError(f'{label}: la ruta sale de la carpeta del rig')
        with Image.open(src) as original:
            if original.width > 256 or original.height > 256:
                raise ValueError(f'{label}: PNG demasiado grande')
            im = original.convert('RGBA')
        if not im.getchannel('A').getbbox():
            raise ValueError(f'{label}: la capa está vacía')
        if any(im.getchannel('A').histogram()[1:255]):
            raise ValueError(f'{label}: alpha parcial; prepara pixel art sin antialias')
        pivot = par(c.get('pivote'), f'{label}.pivote')
        if not (0 <= pivot[0] <= im.width and 0 <= pivot[1] <= im.height):
            raise ValueError(f'{label}: pivote fuera de su imagen')
        origin = par(c.get('origen'), f'{label}.origen')
        claves = c.get('claves', [])
        if not isinstance(claves, list):
            raise ValueError(f'{label}: claves debe ser una lista')
        ks = []
        for k in claves:
            frame = entero(k.get('f'), 0, n-1, f'{label}.f')
            dx = entero(k.get('dx', 0), -256, 256, f'{label}.dx')
            dy = entero(k.get('dy', 0), -256, 256, f'{label}.dy')
            ang = entero(k.get('ang', 0), -360, 360, f'{label}.ang')
            ks.append((frame, {'dx': dx, 'dy': dy, 'ang': ang}))
        ks.sort(key=lambda q: q[0])
        if len({f for f, _ in ks}) != len(ks):
            raise ValueError(f'{label}: fotograma clave duplicado')
        if not ks or ks[0][0] != 0:
            ks.insert(0, (0, dict(IDENTIDAD)))
        recursos.append({'nombre': label, 'archivo': f, 'sha256': hashlib.sha256(src.read_bytes()).hexdigest(),
                         'im': im, 'pivote': pivot, 'origen': origin, 'claves': ks})
    return {'nombre': nombre, 'w': w, 'h': h, 'n': n, 'fps': fps, 'capas': recursos}


def pose(claves, frame):
    """Interpolación lineal entre poses; desplazamiento entero, rotación sin antialias."""
    if frame <= claves[0][0]:
        return claves[0][1]
    for (f0, a), (f1, b) in zip(claves, claves[1:]):
        if f0 <= frame <= f1:
            t = (frame-f0)/(f1-f0)
            return {k: round(a[k]+(b[k]-a[k])*t) for k in IDENTIDAD}
    return claves[-1][1]


def transformar(capa, p, size):
    """Proyecta la pieza desde su pivote local a un pivote absoluto del lienzo."""
    px, py = capa['pivote']
    x = capa['origen'][0] + p['dx']
    y = capa['origen'][1] + p['dy']
    a = math.radians(p['ang'])
    co, si = math.cos(a), math.sin(a)
    # Movimiento horario (sistema de coordenadas de imagen), mapeo inverso.
    matrix = (co, si, px-co*x-si*y, -si, co, py+si*x-co*y)
    im = capa['im'].transform(size, Image.Transform.AFFINE, matrix,
                              resample=Image.Resampling.NEAREST, fillcolor=(0, 0, 0, 0))
    l, top, r, b = capa['im'].getchannel('A').getbbox()
    esquinas = [(x+co*(u-px)-si*(v-py), y+si*(u-px)+co*(v-py))
                for u in (l, r) for v in (top, b)]
    w, h = size
    posible_recorte = any(u < -0.001 or v < -0.001 or u > w+.001 or v > h+.001 for u, v in esquinas)
    return im, posible_recorte


def render(rig):
    size = (rig['w'], rig['h'])
    capas = [[] for _ in rig['capas']]
    frames, alertas = [], []
    for f in range(rig['n']):
        canvas = Image.new('RGBA', size)
        for i, c in enumerate(rig['capas']):
            im, clipping = transformar(c, pose(c['claves'], f), size)
            capas[i].append(im)
            canvas.alpha_composite(im)
            if clipping:
                alertas.append(f'Posible recorte: {c["nombre"]}, fotograma {f}')
        if not canvas.getchannel('A').getbbox():
            raise ValueError(f'Fotograma {f} vacío; revisa posiciones')
        frames.append(canvas)
    return frames, capas, alertas


def tira(frames):
    w, h = frames[0].size
    sheet = Image.new('RGBA', (w*len(frames), h))
    for i, f in enumerate(frames):
        # Sin máscara: conserva incluso RGB y alpha originales.
        sheet.paste(f, (w*i, 0))
    return sheet


def proyecto_piskel(rig, frames):
    buf = io.BytesIO()
    tira(frames).save(buf, format='PNG')
    layer = {'name': 'Borrador editable', 'opacity': 1, 'frameCount': len(frames),
             'chunks': [{'layout': [[i] for i in range(len(frames))],
                         'base64PNG': 'data:image/png;base64,'+base64.b64encode(buf.getvalue()).decode('ascii')}]}
    return {'modelVersion': 2, 'piskel': {'name': rig['nombre'], 'description': 'Borrador local; requiere revisión visual.',
            'fps': rig['fps'], 'height': rig['h'], 'width': rig['w'], 'layers': [json.dumps(layer)]}}


def exportar(rig, destino, demo=False):
    frames, capas, alertas = render(rig)
    destino = Path(destino)
    if destino.exists() and (not destino.is_dir() or any(destino.iterdir())):
        raise ValueError('La salida ya existe y no está vacía; elige otra carpeta')
    destino.mkdir(parents=True, exist_ok=True)
    (destino/'borrador.piskel').write_text(json.dumps(proyecto_piskel(rig, frames)), encoding='utf-8')
    tira(frames).save(destino/'hoja.png')
    frames[0].save(destino/'vista.gif', save_all=True, append_images=frames[1:],
                   duration=round(1000/rig['fps']), loop=0, disposal=2)
    (destino/'fotogramas').mkdir()
    for i, f in enumerate(frames):
        f.save(destino/'fotogramas'/f'{i:03}.png')
    (destino/'capas').mkdir()
    for i, fs in enumerate(capas):
        tira(fs).save(destino/'capas'/f'{i:02}.png')
    mani = {'version': 1, 'tipo': 'borrador_no_integrado', 'demo': demo,
            'nombre': rig['nombre'], 'ancho': rig['w'], 'alto': rig['h'], 'fps': rig['fps'],
            'fotogramas': rig['n'], 'capas': [{k: v for k, v in c.items() if k != 'im'} for c in rig['capas']],
            'alertas': alertas, 'requiere_revision_visual': True}
    (destino/'borrador.json').write_text(json.dumps(mani, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    return mani


def demo_rig(carpeta):
    """Maniquí geométrico de prueba, no un personaje o sprite del juego."""
    carpeta = Path(carpeta)
    cuerpo = Image.new('RGBA', (12, 20))
    d = ImageDraw.Draw(cuerpo)
    d.rectangle((1, 1, 10, 9), fill='#7694ab')
    d.rectangle((3, 10, 8, 19), fill='#4d647a')
    cabeza = Image.new('RGBA', (10, 9))
    ImageDraw.Draw(cabeza).rectangle((1, 1, 8, 7), fill='#e9b76a')
    brazo = Image.new('RGBA', (14, 5))
    d = ImageDraw.Draw(brazo)
    d.rectangle((0, 1, 11, 3), fill='#d4e0d7')
    d.rectangle((11, 0, 13, 4), fill='#719e8d')
    for name, im in [('cuerpo', cuerpo), ('cabeza', cabeza), ('brazo', brazo)]:
        im.save(carpeta/f'{name}.png')
    raw = {'nombre': 'Prueba de movimiento local — maniquí', 'ancho': 48, 'alto': 40, 'fotogramas': 8, 'fps': 12,
           'capas': [
             {'nombre': 'Cuerpo', 'archivo': 'cuerpo.png', 'pivote': [6, 19], 'origen': [19, 34]},
             {'nombre': 'Cabeza', 'archivo': 'cabeza.png', 'pivote': [5, 8], 'origen': [19, 16]},
             {'nombre': 'Brazo', 'archivo': 'brazo.png', 'pivote': [1, 2], 'origen': [23, 18],
              'claves': [{'f': 0, 'ang': 70}, {'f': 2, 'ang': 120, 'dx': -2},
                         {'f': 3, 'ang': 0, 'dx': 3}, {'f': 4, 'ang': 0, 'dx': 4},
                         {'f': 6, 'ang': 70}, {'f': 7, 'ang': 70}]}
           ]}
    p = carpeta/'rig.json'
    p.write_text(json.dumps(raw, ensure_ascii=False), encoding='utf-8')
    return p


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    grupo = parser.add_mutually_exclusive_group(required=True)
    grupo.add_argument('--rig', type=Path, help='JSON con capas y poses clave')
    grupo.add_argument('--demo', action='store_true', help='Prueba geométrica, sin assets del juego')
    parser.add_argument('--salida', required=True, type=Path)
    parser.add_argument('--confirmar-derechos', action='store_true',
                        help='Confirmas que son recursos propios o con permiso de adaptación')
    args = parser.parse_args()
    try:
        if args.demo:
            with tempfile.TemporaryDirectory() as tmp:
                result = exportar(leer_rig(demo_rig(tmp)), args.salida, demo=True)
        else:
            if not args.confirmar_derechos:
                parser.error('Confirma primero que tienes derecho a modificar los recursos')
            result = exportar(leer_rig(args.rig), args.salida)
        print(f'{result["fotogramas"]} fotogramas · 0 créditos · {args.salida}')
        for alerta in result['alertas']:
            print('AVISO:', alerta)
        print('Abre borrador.piskel en Piskel y revisa. No se ha modificado el juego.')
    except (ValueError, OSError, KeyError, TypeError) as e:
        parser.exit(2, f'Error: {e}\n')


if __name__ == '__main__':
    main()
