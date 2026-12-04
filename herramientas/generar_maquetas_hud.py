"""Genera «01 - Guía y documentación/Maquetas HUD.html»: dos propuestas de HUD
para que Josemi elija. Incrusta sprites reales del juego y la fuente para que
la página funcione con doble clic y sin conexión. No toca el juego.

Uso: python3 herramientas/generar_maquetas_hud.py
"""
import base64, json, re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "01 - Guía y documentación" / "Maquetas HUD.html"
PLANTILLA = Path(__file__).resolve().parent / "maquetas_hud_plantilla.html"


def uri(ruta, tipo="image/png"):
    return f"data:{tipo};base64," + base64.b64encode((RAIZ / ruta).read_bytes()).decode()


def tile(nombre):
    s = (RAIZ / "02 - Código del juego/escenarios_tiles.js").read_text(encoding="utf-8")
    d = json.loads(re.search(r"window.ESC_TILES=(\{.*?\});\s*\n", s, re.S).group(1))
    return d[nombre]["src"]


PK = "04 - Piskel/"
recursos = {
    "SUELO": tile("grass"),
    "GOKU": uri(PK + "goku_0/Idle/frame_00.png"),
    "GOKU_SSJ": uri(PK + "goku_1/Idle/frame_00.png"),
    "KAME": uri(PK + "goku_0/Tecnica_kame/frame_01.png"),
    "GENKI": uri(PK + "goku_0/Tecnica_genki/frame_01.png"),
    "SAIBA": uri(PK + "saibaman_0/Idle/frame_00.png"),
    "CELL": uri(PK + "cell_0/Idle/frame_00.png"),
    "MELEE": uri("ui/objetos/melee.png"),
    "AURA": uri("ui/objetos/aura_burst.png"),
    "SENZU": uri("ui/objetos/senzu.png"),
    "PESAS": uri("ui/objetos/pesas.png"),
    "KINTON": uri("ui/objetos/kinton.png"),
    "SCOUTER": uri("ui/objetos/scouter.png"),
    "ARMADURA": uri("ui/objetos/armaduraSaiyan.png"),
    "FUENTE": uri("herramientas/fuentes/press-start-2p-400-latin.woff2", "font/woff2"),
}
for i in range(1, 8):
    recursos[f"ESFERA{i}"] = uri(f"ui/esfera{i}.png")

html = PLANTILLA.read_text(encoding="utf-8")
for k, v in recursos.items():
    html = html.replace("{{" + k + "}}", v)
falta = re.findall(r"\{\{[A-Z0-9_]+\}\}", html)
assert not falta, falta
SALIDA.write_text(html, encoding="utf-8")
print("Escrito", SALIDA.relative_to(RAIZ), f"({len(html)//1024} KB)")
