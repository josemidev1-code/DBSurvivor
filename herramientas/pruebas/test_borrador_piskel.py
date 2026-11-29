import base64
import io
import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image
from herramientas.borrador_piskel import demo_rig, exportar, leer_rig, pose, proyecto_piskel, render, transformar


class TestBorradorPiskel(unittest.TestCase):
    def test_interpolacion_y_pivote(self):
        keys = [(0, {'dx': 0, 'dy': 0, 'ang': 0}),
                (4, {'dx': 4, 'dy': -8, 'ang': 90})]
        self.assertEqual(pose(keys, 2), {'dx': 2, 'dy': -4, 'ang': 45})
        im = Image.new('RGBA', (3, 3))
        im.putpixel((1, 1), (255, 0, 0, 255))
        layer = {'im': im, 'pivote': (1, 1), 'origen': (3, 3)}
        out, clip = transformar(layer, {'dx': 2, 'dy': -1, 'ang': 0}, (8, 8))
        self.assertEqual(out.getpixel((5, 2)), (255, 0, 0, 255))
        self.assertFalse(clip)
        _, clip = transformar(layer, {'dx': 9, 'dy': 0, 'ang': 0}, (8, 8))
        self.assertTrue(clip)

    def test_demo_exportacion_y_formato_piskel(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp)/'source'
            source.mkdir()
            rig = leer_rig(demo_rig(source))
            frames, _, avisos = render(rig)
            self.assertEqual(len(frames), 8)
            self.assertFalse(avisos)
            self.assertGreater(len({f.tobytes() for f in frames}), 3)
            self.assertEqual(frames[0].tobytes(), frames[-1].tobytes())
            colores = {p for c in rig['capas'] for p in c['im'].get_flattened_data() if p[3]}
            self.assertTrue(all(p in colores for f in frames for p in f.get_flattened_data() if p[3]))
            data = proyecto_piskel(rig, frames)['piskel']
            capa = json.loads(data['layers'][0])
            png = capa['chunks'][0]['base64PNG'].split(',', 1)[1]
            strip = Image.open(io.BytesIO(base64.b64decode(png))).convert('RGBA')
            for i, f in enumerate(frames):
                w, h = f.size
                self.assertEqual(strip.crop((i*w, 0, (i+1)*w, h)).tobytes(), f.tobytes())
            out = Path(tmp)/'salida'
            manifest = exportar(rig, out, demo=True)
            self.assertTrue(manifest['demo'])
            self.assertEqual(manifest['tipo'], 'borrador_no_integrado')
            self.assertEqual(len(list((out/'fotogramas').glob('*.png'))), 8)
            with self.assertRaises(ValueError):
                exportar(rig, out)

    def test_rechaza_ruta_externa_y_alpha_parcial(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp)
            path = demo_rig(source)
            raw = json.loads(path.read_text(encoding='utf-8'))
            raw['capas'][0]['archivo'] = '../fuera.png'
            path.write_text(json.dumps(raw), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'ruta sale'):
                leer_rig(path)
            path = demo_rig(source)
            im = Image.new('RGBA', (12, 20), (255, 0, 0, 128))
            im.save(source/'cuerpo.png')
            with self.assertRaisesRegex(ValueError, 'alpha parcial'):
                leer_rig(path)


if __name__ == '__main__':
    unittest.main()
