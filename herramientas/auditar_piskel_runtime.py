"""Compara configuración, sprites montados y proyectos Piskel sin cambiar el juego.

Uso: python herramientas/auditar_piskel_runtime.py [--heroe trunks]
El resultado técnico NO equivale a una aprobación visual.
"""
import argparse
import base64
import collections
import io
import json
from pathlib import Path

from PIL import Image
import montar_animaciones as M
from importar_piskel import huella, leer_piskel

def cargar_runtime(path):
    texto = path.read_text(encoding='utf-8')
    return json.loads(texto[texto.index('{'):texto.rindex('}') + 1])['h']

def imagen_url(url):
    if not url.startswith('data:image/png;base64,'):
        raise ValueError('URL de PNG no válida')
    return Image.open(io.BytesIO(base64.b64decode(url.split(',', 1)[1], validate=True))).convert('RGBA')

def runs(frames, ticks):
    if len(frames) != len(ticks):
        raise ValueError('Número de duraciones distinto del de fotogramas')
    res = []
    for frame, tick in zip(frames, ticks):
        h = huella(frame)
        if res and res[-1][0] == h:
            res[-1][1] += tick
        else:
            res.append([h, tick])
    return res

def iguales_runs(a, b):
    return len(a) == len(b) and all(x[0] == y[0] and abs(x[1] - y[1]) <= 0.1 for x, y in zip(a,b))

def audit(root, cfg, runtime, only=None):
    filas = []
    for hero, formas in sorted(cfg.items()):
        if only and hero not in only: continue
        for form, conf in sorted(formas.items()):
            if not conf.get('pack'): continue
            fid = f'{hero}/{form}'
            carpeta = root / '04 - Piskel' / f'{hero}_{form}'
            existentes = (runtime.get(hero, {}).get(form) or {}).get('anims', {})
            claves = M.claves_forma(conf)
            esperadas = {v:k for k,v in claves.items() if conf.get(k)}
            archivos = collections.defaultdict(list)
            for p in carpeta.glob('*/*.piskel'):
                archivos[p.parent.name].append(p)
            problemas_forma = []
            try:
                origen, _, _ = M.cargar_forma(conf)
            except (Exception, SystemExit) as e:
                origen = {}
                problemas_forma.append('No se pueden cargar los sprites de origen: ' + str(e))
            manifest = None
            if archivos:
                try:
                    manifest = json.loads((carpeta / 'origen.json').read_text(encoding='utf-8'))
                    if (manifest.get('heroe') != hero or str(manifest.get('forma')) != form or
                        manifest.get('pack') != conf['pack']):
                        problemas_forma.append('Manifiesto de otro personaje, forma o pack')
                        manifest = None
                    else:
                        manifest = {x['sha256']:x['indice'] for x in manifest['frames']}
                except FileNotFoundError:
                    problemas_forma.append('Falta manifiesto origen.json')
                except Exception as e:
                    problemas_forma.append('Manifiesto Piskel inválido: '+str(e))
            for extra in sorted(set(archivos)-set(esperadas)):
                problemas_forma.append('Proyecto Piskel sin selección actual: ' + extra)
            for extra in sorted(set(existentes)-set(esperadas)):
                problemas_forma.append('Clip en runtime sin selección actual: ' + extra)
            for nombre, key in esperadas.items():
                indices = conf[key]
                ticks = conf.get(key+'Du') or [M.DUR.get(nombre,12)]*len(indices)
                problemas = []
                notas = []
                if len(set(indices)) == 1:
                    notas.append('Pose fija (no secuencia de imágenes distintas)')
                if len(ticks) != len(indices) or any(not isinstance(t,(int,float)) or t<=0 for t in ticks):
                    problemas.append('Duraciones de configuración inválidas')
                ref = origen.get(nombre)
                if nombre not in existentes:
                    problemas.append('No existe en animaciones_juego.js')
                else:
                    a = existentes[nombre]
                    try:
                        im = imagen_url(a['url'])
                        if not (a['w']>0 and a['h']>0 and im.width==a['w']*len(indices) and im.height==a['h']):
                            problemas.append('Dimensiones/número de celdas del runtime no coinciden')
                        if a.get('du') != ticks:
                            problemas.append('Duraciones runtime distintas de configuración')
                        if ref:
                            esperado,w,h = M.tira(ref)
                            if ((a['w'],a['h'])!=(w,h) or im.size!=esperado.size or im.tobytes()!=esperado.tobytes()):
                                problemas.append('PNG de runtime distinto del montador actual')
                    except Exception as e:
                        problemas.append('Runtime ilegible: '+str(e))
                projects = archivos.get(nombre,[])
                if not projects:
                    problemas.append('Falta archivo .piskel')
                elif len(projects)>1:
                    problemas.append('Más de un .piskel para esta acción')
                else:
                    try:
                        frames,fps = leer_piskel(projects[0])
                        if abs(len(frames)*60/fps - sum(ticks))>0.1:
                            problemas.append('Duración total de Piskel distinta de configuración')
                        if manifest is not None and any(huella(x) not in manifest for x in frames):
                            problemas.append('Fotogramas de Piskel sin huella en el manifiesto')
                        if ref and not iguales_runs(runs(ref,ticks),runs(frames,[60/fps]*len(frames))):
                            problemas.append('Imágenes, orden o tiempos de Piskel distintos del origen seleccionado')
                    except Exception as e:
                        problemas.append('Piskel ilegible/no compatible con el importador: '+str(e))
                filas.append({'forma':fid,'accion':nombre,'indices':indices,'problemas':problemas,'notas':notas})
            if problemas_forma:
                filas.append({'forma':fid,'accion':'(forma)','indices':[],'problemas':problemas_forma,'notas':[]})
    for hero, formas in sorted(runtime.items()):
        if only and hero not in only: continue
        for form in formas:
            if not cfg.get(hero,{}).get(form,{}).get('pack'):
                filas.append({'forma':f'{hero}/{form}','accion':'(forma)','indices':[],'problemas':['Forma runtime sin pack en configuración'],'notas':[]})
    return filas

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--heroe', action='append',help='Limita a uno o más IDs (repetir opción)')
    a=ap.parse_args()
    root=Path(M.RAIZ)
    cfg=M.leer_config()
    runtime=cargar_runtime(root/'02 - Código del juego'/'animaciones_juego.js')
    filas=audit(root,cfg,runtime,a.heroe)
    out=root/'herramientas'/'_revisar'
    out.mkdir(parents=True,exist_ok=True)
    (out/'auditoria_piskel_runtime.json').write_text(json.dumps(filas,ensure_ascii=False,indent=2),encoding='utf-8')
    malos=[x for x in filas if x['problemas']]
    tipos=collections.Counter(p.split(':')[0] for x in malos for p in x['problemas'])
    lines=['# Auditoría técnica Piskel / juego','','No certifica orientación, anatomía, estilo, continuidad subjetiva ni licencia. Revisar visualmente las secuencias y probar el juego.','',
           f'- Formas con registros: {len(set(x["forma"] for x in filas))}',
           f'- Clips comprobados: {sum(x["accion"]!="(forma)" for x in filas)}',
           f'- Registros con incidencias: {len(malos)}',
           f'- Clips de pose fija: {sum(bool(x["notas"]) for x in filas)}','',
           '## Incidencias por tipo','']
    lines += [f'- {k}: {v}' for k,v in tipos.most_common()]
    lines += ['','## Detalle','','| Forma | Acción | Incidencias |','|---|---|---|']
    esc=lambda s:s.replace('|','\\|').replace('\n',' ')
    for x in malos:
        lines.append('| '+ ' | '.join([x['forma'],x['accion'],esc('; '.join(x['problemas']))])+' |')
    (out/'auditoria_piskel_runtime.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print('\n'.join(lines[:10]))
    print('Informe:',out/'auditoria_piskel_runtime.md')
if __name__=='__main__':
    main()
