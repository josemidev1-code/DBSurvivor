import base64
import io
import json
import tempfile
import unittest
from pathlib import Path
from PIL import Image
from herramientas.piloto_piskel_original import crear_rig
from herramientas.borrador_piskel import leer_rig, render, proyecto_piskel


class TestPilotoOriginal(unittest.TestCase):
    def test_fotogramas_originales_con_anclaje_y_paleta(self):
        with tempfile.TemporaryDirectory() as tmp:
            rig = leer_rig(crear_rig(tmp))
            frames, _, alerts = render(rig)
            self.assertEqual(len(frames), 12)
            self.assertEqual(len({f.tobytes() for f in frames}), 8)
            self.assertEqual(rig['fps'], 14)
            self.assertEqual(rig['n'], 12)
            self.assertEqual(len(rig['capas']), 7)
            self.assertFalse(alerts)
            self.assertEqual(frames[0].tobytes(), frames[-1].tobytes())
            pies = frames[0].crop((0, 39, 52, 48)).tobytes()
            self.assertTrue(all(f.crop((0, 39, 52, 48)).tobytes()==pies for f in frames))
            colores = {p for c in rig['capas'] for p in c['im'].get_flattened_data() if p[3]}
            self.assertTrue(all(p in colores for f in frames for p in f.get_flattened_data() if p[3]))
            proyecto = proyecto_piskel(rig, frames)['piskel']
            capa = json.loads(proyecto['layers'][0])
            im = Image.open(io.BytesIO(base64.b64decode(capa['chunks'][0]['base64PNG'].split(',')[1]))).convert('RGBA')
            self.assertEqual(im.size,(52*12,48))
            self.assertEqual(capa['frameCount'],12)
            self.assertTrue(all(im.crop((52*i,0,52*(i+1),48)).tobytes()==f.tobytes() for i,f in enumerate(frames)))


if __name__ == '__main__':
    unittest.main()
