import tempfile
import unittest
from pathlib import Path
from PIL import Image
from herramientas.montaje_piskel import montar, leer_piskel


class Montaje(unittest.TestCase):
    def test_orden_repeticion_y_alineacion(self):
        with tempfile.TemporaryDirectory() as tmp:
            carpeta = Path(tmp)
            a, b = carpeta/'a.png', carpeta/'b.png'
            Image.new('RGBA', (2, 2), 'red').save(a)
            Image.new('RGBA', (4, 6), 'blue').save(b)
            salida = carpeta/'salida'
            montar([a,b,a], salida, 15, 2)
            frames, fps = leer_piskel(salida/'poses.piskel')
            self.assertEqual((len(frames), fps), (3,15))
            self.assertEqual(frames[0].getbbox(), (1,4,3,6))
            self.assertEqual(frames[0].tobytes(), frames[2].tobytes())
            self.assertEqual(frames[1].getpixel((0,0)), (0,0,255,255))
            html = (salida/'ensayo.html').read_text(encoding='utf8')
            self.assertIn('"impacto": 2', html)
            self.assertNotIn('/*MOTOR*/', html)
            with self.assertRaises(FileExistsError):
                montar([a], salida)
            with self.assertRaises(ValueError):
                montar([a], carpeta/'otro', impacto=2)
            montar([salida/'poses.piskel',a], carpeta/'otro')
            frames, fps = leer_piskel(carpeta/'otro'/'poses.piskel')
            self.assertEqual((len(frames),fps),(4,15))
