# Animaciones para Piskel — BARDOCKALT (Forma 1)

Esta carpeta contiene las animaciones listas para abrir y editar en **Piskel** (https://www.piskelapp.com/).

## Cómo abrir en Piskel:
1. Entra a **https://www.piskelapp.com/p/create/sprite** en tu navegador.
2. Haz clic en el icono de carpeta de la barra derecha (**Import**).
3. Elige cualquiera de estas opciones:
   - **Import .piskel file**: selecciona el archivo `.piskel` de cualquier animación.
   - **Import animated GIF**: selecciona el archivo `.gif` (Piskel importa todos los fotogramas y la velocidad al instante).
   - **Import from picture**: selecciona el `_sheet.png` (pon el Frame size que se indica abajo).

## Volver al juego:
`python herramientas/importar_piskel.py editado.piskel --manifiesto "04 - Piskel/bardockalt_1/origen.json" --heroe bardockalt --forma 1 --anim attack --aplicar`
Después: `python herramientas/montar_animaciones.py bardockalt` y revisión visual. Solo se aceptan sprites originales exportados.

## Animaciones disponibles:

| Animación | Fotogramas | Tamaño de celda | Archivo .piskel | GIF animado | Hoja Strip |
|---|---|---|---|---|---|
| **Idle** | 2 | 62x62 | [`bardockalt_Idle.piskel`](Idle/bardockalt_Idle.piskel) | [`bardockalt_Idle.gif`](Idle/bardockalt_Idle.gif) | [`bardockalt_Idle_sheet.png`](Idle/bardockalt_Idle_sheet.png) |
| **Walk** | 1 | 48x48 | [`bardockalt_Walk.piskel`](Walk/bardockalt_Walk.piskel) | [`bardockalt_Walk.gif`](Walk/bardockalt_Walk.gif) | [`bardockalt_Walk_sheet.png`](Walk/bardockalt_Walk_sheet.png) |
| **Attack** | 4 | 62x62 | [`bardockalt_Attack.piskel`](Attack/bardockalt_Attack.piskel) | [`bardockalt_Attack.gif`](Attack/bardockalt_Attack.gif) | [`bardockalt_Attack_sheet.png`](Attack/bardockalt_Attack_sheet.png) |
| **Kick** | 4 | 94x94 | [`bardockalt_Kick.piskel`](Kick/bardockalt_Kick.piskel) | [`bardockalt_Kick.gif`](Kick/bardockalt_Kick.gif) | [`bardockalt_Kick_sheet.png`](Kick/bardockalt_Kick_sheet.png) |
| **Cast** | 2 | 62x62 | [`bardockalt_Cast.piskel`](Cast/bardockalt_Cast.piskel) | [`bardockalt_Cast.gif`](Cast/bardockalt_Cast.gif) | [`bardockalt_Cast_sheet.png`](Cast/bardockalt_Cast_sheet.png) |
| **Pow** | 2 | 124x124 | [`bardockalt_Pow.piskel`](Pow/bardockalt_Pow.piskel) | [`bardockalt_Pow.gif`](Pow/bardockalt_Pow.gif) | [`bardockalt_Pow_sheet.png`](Pow/bardockalt_Pow_sheet.png) |
| **Hurt** | 2 | 52x52 | [`bardockalt_Hurt.piskel`](Hurt/bardockalt_Hurt.piskel) | [`bardockalt_Hurt.gif`](Hurt/bardockalt_Hurt.gif) | [`bardockalt_Hurt_sheet.png`](Hurt/bardockalt_Hurt_sheet.png) |
| **Faint** | 1 | 60x60 | [`bardockalt_Faint.piskel`](Faint/bardockalt_Faint.piskel) | [`bardockalt_Faint.gif`](Faint/bardockalt_Faint.gif) | [`bardockalt_Faint_sheet.png`](Faint/bardockalt_Faint_sheet.png) |
| **Attack2** | 3 | 58x58 | [`bardockalt_Attack2.piskel`](Attack2/bardockalt_Attack2.piskel) | [`bardockalt_Attack2.gif`](Attack2/bardockalt_Attack2.gif) | [`bardockalt_Attack2_sheet.png`](Attack2/bardockalt_Attack2_sheet.png) |
| **Attack3** | 3 | 62x62 | [`bardockalt_Attack3.piskel`](Attack3/bardockalt_Attack3.piskel) | [`bardockalt_Attack3.gif`](Attack3/bardockalt_Attack3.gif) | [`bardockalt_Attack3_sheet.png`](Attack3/bardockalt_Attack3_sheet.png) |
| **Kick2** | 3 | 58x58 | [`bardockalt_Kick2.piskel`](Kick2/bardockalt_Kick2.piskel) | [`bardockalt_Kick2.gif`](Kick2/bardockalt_Kick2.gif) | [`bardockalt_Kick2_sheet.png`](Kick2/bardockalt_Kick2_sheet.png) |
| **Beam** | 2 | 62x62 | [`bardockalt_Beam.piskel`](Beam/bardockalt_Beam.piskel) | [`bardockalt_Beam.gif`](Beam/bardockalt_Beam.gif) | [`bardockalt_Beam_sheet.png`](Beam/bardockalt_Beam_sheet.png) |
| **Up** | 2 | 74x74 | [`bardockalt_Up.piskel`](Up/bardockalt_Up.piskel) | [`bardockalt_Up.gif`](Up/bardockalt_Up.gif) | [`bardockalt_Up_sheet.png`](Up/bardockalt_Up_sheet.png) |
| **Dash** | 1 | 48x48 | [`bardockalt_Dash.piskel`](Dash/bardockalt_Dash.piskel) | [`bardockalt_Dash.gif`](Dash/bardockalt_Dash.gif) | [`bardockalt_Dash_sheet.png`](Dash/bardockalt_Dash_sheet.png) |
| **Tecnica_kiblast** | 3 | 62x62 | [`bardockalt_Tecnica_kiblast.piskel`](Tecnica_kiblast/bardockalt_Tecnica_kiblast.piskel) | [`bardockalt_Tecnica_kiblast.gif`](Tecnica_kiblast/bardockalt_Tecnica_kiblast.gif) | [`bardockalt_Tecnica_kiblast_sheet.png`](Tecnica_kiblast/bardockalt_Tecnica_kiblast_sheet.png) |
| **Tecnica_riot** | 3 | 58x58 | [`bardockalt_Tecnica_riot.piskel`](Tecnica_riot/bardockalt_Tecnica_riot.piskel) | [`bardockalt_Tecnica_riot.gif`](Tecnica_riot/bardockalt_Tecnica_riot.gif) | [`bardockalt_Tecnica_riot_sheet.png`](Tecnica_riot/bardockalt_Tecnica_riot_sheet.png) |
| **Tecnica_finalspirit** | 4 | 60x60 | [`bardockalt_Tecnica_finalspirit.piskel`](Tecnica_finalspirit/bardockalt_Tecnica_finalspirit.piskel) | [`bardockalt_Tecnica_finalspirit.gif`](Tecnica_finalspirit/bardockalt_Tecnica_finalspirit.gif) | [`bardockalt_Tecnica_finalspirit_sheet.png`](Tecnica_finalspirit/bardockalt_Tecnica_finalspirit_sheet.png) |