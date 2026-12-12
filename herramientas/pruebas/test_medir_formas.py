import os, sys, unittest
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(RAIZ, 'herramientas'))
import medir_formas


class MedirFormas(unittest.TestCase):
    def test_mancha_sintetica(self):
        im = Image.new('RGBA', (20, 20))
        for x in range(10):
            for y in range(10): im.putpixel((x, y), (255, 0, 0, 255))
        for x in (15, 16):
            for y in (15, 16): im.putpixel((x, y), (255, 0, 0, 255))
        self.assertAlmostEqual(medir_formas.manchas(im), 4 / 104)

    def test_linea_base(self):
        p = medir_formas.problemas(medir_formas.medir(os.path.join(RAIZ, '02 - Código del juego/animaciones_juego.js')))
        # antes de quitar el polvo al montar (tarea 2) había 21 formas con manchas sueltas
        self.assertEqual(p['sueltos'], [])
        # La referencia de 7a832c7b0 solo incluía 171 formas. El catálogo de
        # 27849974f ya tenía 313. Identificar las alertas revisadas por nombre
        # evita que una nueva quede oculta por la desaparición de otra.
        bajas = set("""
            goku/1 gokuui/1 gokuui/3 gokuui/4 gokubroly/1 gokuyardratswl/0
            gohan/3 bardock/0 vegetto/2 cell/3 e_dabura/0 e_blue/0 e_silver/0
            vegetaue/2 gohanadult/1 bra/1 vegetaxenossj4/0 gokumuitorneoanime/0
            tora/0 vegetaexploradorhd/0 gokuevilssj2/0 gokussj4daima/0 bramajin/0
            gohanfut/0 dyspo/0 brolyfan/0 vegettofan/0
        """.split())
        escala = set("""
            gokuultradios/0 uub/0 ginyu/0 e_ginyu/0 e_drum/0 vegetasuper/2
            kyabe/0 gokuevilssj2/0 gohanmanga/0 blackfan/0
        """.split())
        self.assertSetEqual(set(p['agachadas']), bajas)
        self.assertSetEqual(set(p['desiguales']), escala)

    def test_umbral_de_vuelo_y_escala(self):
        filas = [dict(id='normal', altoWalk=71, altoIdle=100, Cast=1.14),
                 dict(id='baja', altoWalk=69, altoIdle=100, Walk=1),
                 dict(id='grande', Hurt=1.16), dict(id='pequena', Kick=.84)]
        p = medir_formas.problemas(filas)
        self.assertEqual(p['agachadas'], ['baja'])
        self.assertEqual(p['desiguales'], ['grande', 'pequena'])


if __name__ == '__main__':
    unittest.main()
