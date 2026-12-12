# Animaciones para Piskel — E_OZARU (Forma 0)

Esta carpeta contiene las animaciones listas para abrir y editar en **Piskel** (https://www.piskelapp.com/).

## Cómo abrir en Piskel:
1. Entra a **https://www.piskelapp.com/p/create/sprite** en tu navegador.
2. Haz clic en el icono de carpeta de la barra derecha (**Import**).
3. Elige cualquiera de estas opciones:
   - **Import .piskel file**: selecciona el archivo `.piskel` de cualquier animación.
   - **Import animated GIF**: selecciona el archivo `.gif` (Piskel importa todos los fotogramas y la velocidad al instante).
   - **Import from picture**: selecciona el `_sheet.png` (pon el Frame size que se indica abajo).

## Volver al juego:
`python herramientas/importar_piskel.py editado.piskel --manifiesto "04 - Piskel/e_ozaru_0/origen.json" --heroe e_ozaru --forma 0 --anim attack --aplicar`
Después: `python herramientas/montar_animaciones.py e_ozaru` y revisión visual. Solo se aceptan sprites originales exportados.

## Animaciones disponibles:

| Animación | Fotogramas | Tamaño de celda | Archivo .piskel | GIF animado | Hoja Strip |
|---|---|---|---|---|---|
| **Idle** | 2 | 52x52 | [`e_ozaru_Idle.piskel`](Idle/e_ozaru_Idle.piskel) | [`e_ozaru_Idle.gif`](Idle/e_ozaru_Idle.gif) | [`e_ozaru_Idle_sheet.png`](Idle/e_ozaru_Idle_sheet.png) |
| **Walk** | 1 | 52x52 | [`e_ozaru_Walk.piskel`](Walk/e_ozaru_Walk.piskel) | [`e_ozaru_Walk.gif`](Walk/e_ozaru_Walk.gif) | [`e_ozaru_Walk_sheet.png`](Walk/e_ozaru_Walk_sheet.png) |
| **Attack** | 3 | 48x48 | [`e_ozaru_Attack.piskel`](Attack/e_ozaru_Attack.piskel) | [`e_ozaru_Attack.gif`](Attack/e_ozaru_Attack.gif) | [`e_ozaru_Attack_sheet.png`](Attack/e_ozaru_Attack_sheet.png) |
| **Kick** | 2 | 56x56 | [`e_ozaru_Kick.piskel`](Kick/e_ozaru_Kick.piskel) | [`e_ozaru_Kick.gif`](Kick/e_ozaru_Kick.gif) | [`e_ozaru_Kick_sheet.png`](Kick/e_ozaru_Kick_sheet.png) |
| **Cast** | 2 | 54x54 | [`e_ozaru_Cast.piskel`](Cast/e_ozaru_Cast.piskel) | [`e_ozaru_Cast.gif`](Cast/e_ozaru_Cast.gif) | [`e_ozaru_Cast_sheet.png`](Cast/e_ozaru_Cast_sheet.png) |
| **Pow** | 2 | 62x62 | [`e_ozaru_Pow.piskel`](Pow/e_ozaru_Pow.piskel) | [`e_ozaru_Pow.gif`](Pow/e_ozaru_Pow.gif) | [`e_ozaru_Pow_sheet.png`](Pow/e_ozaru_Pow_sheet.png) |
| **Hurt** | 2 | 48x48 | [`e_ozaru_Hurt.piskel`](Hurt/e_ozaru_Hurt.piskel) | [`e_ozaru_Hurt.gif`](Hurt/e_ozaru_Hurt.gif) | [`e_ozaru_Hurt_sheet.png`](Hurt/e_ozaru_Hurt_sheet.png) |
| **Faint** | 1 | 54x54 | [`e_ozaru_Faint.piskel`](Faint/e_ozaru_Faint.piskel) | [`e_ozaru_Faint.gif`](Faint/e_ozaru_Faint.gif) | [`e_ozaru_Faint_sheet.png`](Faint/e_ozaru_Faint_sheet.png) |