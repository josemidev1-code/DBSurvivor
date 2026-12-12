"""Monta PNG o proyectos Piskel de una capa y genera una vista previa con PixelFX."""
import argparse
import base64
import io
import json
from pathlib import Path
from PIL import Image
if __package__:
    from .importar_piskel import leer_piskel
else:
    from importar_piskel import leer_piskel

RAIZ = Path(__file__).resolve().parents[1]


def png_url(im):
    stream = io.BytesIO()
    im.save(stream, format='PNG')
    return 'data:image/png;base64,' + base64.b64encode(stream.getvalue()).decode()


def montar(archivos, destino, fps=None, impacto=None, efecto='plasma'):
    frames = []
    velocidades = set()
    for path in archivos:
        if path.suffix.lower() == '.piskel':
            partes, velocidad = leer_piskel(path)
            velocidades.add(velocidad)
            frames.extend(partes)
        elif path.suffix.lower() == '.png':
            with Image.open(path) as im:
                frames.append(im.convert('RGBA'))
        else:
            raise ValueError('Se admiten PNG y proyectos .piskel de una capa.')
    if fps is None and len(velocidades) > 1:
        raise ValueError('Hay varias velocidades. Elige una con --fps.')
    if fps is None:
        fps = next(iter(velocidades), 12)
    n = len(frames)
    if impacto is None:
        impacto = n
    if not (1 <= n <= 1024 and 0 < fps <= 60 and 1 <= impacto <= n):
        raise ValueError('Comprueba la velocidad, el número de poses y el impacto (desde 1).')
    w, h = max(i.width for i in frames), max(i.height for i in frames)
    cols = min(n, 8192 // w)
    rows = (n + cols - 1) // cols if cols else 0
    if max(w,h)>4096 or rows*h>8192 or w*h*cols*rows>16000000:
        raise ValueError('El montaje es demasiado grande. Divide la secuencia.')
    sheet = Image.new('RGBA', (cols*w, rows*h))
    layout = [[-1]*rows for _ in range(cols)]
    for i, frame in enumerate(frames):
        x, y = i % cols, i // cols
        layout[x][y] = i
        sheet.paste(frame, (x*w + (w-frame.width)//2, y*h+h-frame.height))
    url = png_url(sheet)
    layer = dict(name='Poses', opacity=1, frameCount=n,
                 chunks=[dict(layout=layout, base64PNG=url)])
    proyecto = dict(modelVersion=2, piskel=dict(name='Poses', width=w, height=h,
                    fps=fps, description='Secuencia sin efectos', layers=[json.dumps(layer)]))
    datos = dict(w=w,h=h,n=n,cols=cols,fps=fps,impacto=impacto,efecto=efecto,url=url)
    plantilla = Path(__file__).with_name('montaje_piskel.html').read_text(encoding='utf8')
    motor = (RAIZ/'02 - Código del juego'/'efectos_pixelfx.js').read_text(encoding='utf8')
    html = plantilla.replace('/*DATOS*/',json.dumps(datos)).replace('/*MOTOR*/',motor)
    destino.mkdir(parents=True,exist_ok=False)
    (destino/'poses.piskel').write_text(json.dumps(proyecto),encoding='utf8')
    (destino/'ensayo.html').write_text(html,encoding='utf8')
    sheet.save(destino/'poses.png')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('archivos', type=Path, nargs='+')
    p.add_argument('--salida', type=Path, required=True, help='Carpeta nueva')
    p.add_argument('--fps', type=float)
    p.add_argument('--impacto', type=int, help='Desde 1, por defecto la última pose')
    p.add_argument('--efecto', choices=['plasma','chispa','critico','implosion','ninguno'], default='plasma')
    args = p.parse_args()
    try:
        montar(args.archivos,args.salida,args.fps,args.impacto,args.efecto)
    except (OSError,ValueError,KeyError) as error:
        p.error(str(error))
