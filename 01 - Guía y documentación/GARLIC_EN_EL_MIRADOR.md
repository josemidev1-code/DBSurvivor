# Garlic Jr. en el palacio de Kami

Al llegar a los tres minutos en **Templo de Kami**, el primer jefe entraba en Kame House. Ahora combate en la explanada del palacio entre las nubes. Se reutiliza la arena de palacio ya presente, con sus tiles, puerta, columnas y colisiones. Hay paso por los dos lados de la fachada; solo la base, no la parte superior de la cúpula, corta el movimiento.

El [resumen de Toei del episodio 108 de Dragon Ball Z](https://lineup.toei-anim.co.jp/ja/tv/dragonz/episode/108/) sitúa a Garlic Jr. en el reino celestial de Kami después de la batalla contra Freezer. El juego **adapta el lugar**, no reproduce el episodio. La partida dibuja el pack 414 de Garlic Jr.: bajo, con capa, no su transformación musculada. Por eso esta aparición dice **GARLIC JR.** en la ficha de campaña, el anuncio y la barra. La ficha global `SUPER GARLIC JR.` y las demás apariciones del enemigo se conservan; no se han modificado el cuerpo, IA, daño ni técnicas.

## Verificación

`BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/garlic_mirador.py` (Playwright). Un prefijo opcional guarda dos capturas de la partida al caminar hacia el palacio con el joystick simulado.

- El rango de comparación es la base pública `7e17efad901d7daad07634849f3ca8e676590492`: 119 de 120 hitos del director y 23 de 24 listas de jefes permanecen idénticos. También se ensayan seis contextos negativos, incluido el Garlic de Infierno, infinito y el cuarto jefe que ya utilizaba el palacio.
- 64 apariciones en ocho sectores, cinco rutas de ida y vuelta (818 pasos), cuatro caras de la base y una travesía por detrás de la cúpula. Tanto el cofre como una moneda soltada dentro de la base se recuperan al volver al punto inicial. Para este último golpe se prepara un jefe a un PV: no es una victoria natural de tres minutos.
- Chromium a 320 × 568 y 760 × 390, DPR 1 y 2, dibuja el atlas de Garlic, el palacio y el nombre local. El movimiento se prueba mediante eventos táctiles, no en un dispositivo físico.
