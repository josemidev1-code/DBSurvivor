# Animaciones para Piskel — E_WHIS (Forma 0)

Esta carpeta contiene las animaciones listas para abrir y editar en **Piskel** (https://www.piskelapp.com/).

## Cómo abrir en Piskel:
1. Entra a **https://www.piskelapp.com/p/create/sprite** en tu navegador.
2. Haz clic en el icono de carpeta de la barra derecha (**Import**).
3. Elige cualquiera de estas opciones:
   - **Import .piskel file**: selecciona el archivo `.piskel` de cualquier animación.
   - **Import animated GIF**: selecciona el archivo `.gif` (Piskel importa todos los fotogramas y la velocidad al instante).
   - **Import from picture**: selecciona el `_sheet.png` (pon el Frame size que se indica abajo).

## Volver al juego:
`python herramientas/importar_piskel.py editado.piskel --manifiesto "04 - Piskel/e_whis_0/origen.json" --heroe e_whis --forma 0 --anim attack --aplicar`
Después: `python herramientas/montar_animaciones.py e_whis` y revisión visual. Solo se aceptan sprites originales exportados.

## Animaciones disponibles:

| Animación | Fotogramas | Tamaño de celda | Archivo .piskel | GIF animado | Hoja Strip |
|---|---|---|---|---|---|
| **Idle** | 2 | 52x52 | [`e_whis_Idle.piskel`](Idle/e_whis_Idle.piskel) | [`e_whis_Idle.gif`](Idle/e_whis_Idle.gif) | [`e_whis_Idle_sheet.png`](Idle/e_whis_Idle_sheet.png) |
| **Walk** | 2 | 46x46 | [`e_whis_Walk.piskel`](Walk/e_whis_Walk.piskel) | [`e_whis_Walk.gif`](Walk/e_whis_Walk.gif) | [`e_whis_Walk_sheet.png`](Walk/e_whis_Walk_sheet.png) |
| **Attack** | 4 | 50x50 | [`e_whis_Attack.piskel`](Attack/e_whis_Attack.piskel) | [`e_whis_Attack.gif`](Attack/e_whis_Attack.gif) | [`e_whis_Attack_sheet.png`](Attack/e_whis_Attack_sheet.png) |
| **Kick** | 3 | 46x46 | [`e_whis_Kick.piskel`](Kick/e_whis_Kick.piskel) | [`e_whis_Kick.gif`](Kick/e_whis_Kick.gif) | [`e_whis_Kick_sheet.png`](Kick/e_whis_Kick_sheet.png) |
| **Cast** | 2 | 52x52 | [`e_whis_Cast.piskel`](Cast/e_whis_Cast.piskel) | [`e_whis_Cast.gif`](Cast/e_whis_Cast.gif) | [`e_whis_Cast_sheet.png`](Cast/e_whis_Cast_sheet.png) |
| **Pow** | 4 | 54x54 | [`e_whis_Pow.piskel`](Pow/e_whis_Pow.piskel) | [`e_whis_Pow.gif`](Pow/e_whis_Pow.gif) | [`e_whis_Pow_sheet.png`](Pow/e_whis_Pow_sheet.png) |
| **Hurt** | 2 | 50x50 | [`e_whis_Hurt.piskel`](Hurt/e_whis_Hurt.piskel) | [`e_whis_Hurt.gif`](Hurt/e_whis_Hurt.gif) | [`e_whis_Hurt_sheet.png`](Hurt/e_whis_Hurt_sheet.png) |
| **Faint** | 1 | 54x54 | [`e_whis_Faint.piskel`](Faint/e_whis_Faint.piskel) | [`e_whis_Faint.gif`](Faint/e_whis_Faint.gif) | [`e_whis_Faint_sheet.png`](Faint/e_whis_Faint_sheet.png) |