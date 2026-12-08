# Torre Músculo: jardín del cuarto piso

**Candidato privado.** En el director normal de Torre Músculo, Murasaki es el primer jefe. Esa combinación abre su jardín en lugar de la isla Kame. Jingle sigue siendo el exterior nevado antes y después de la pelea. El selector no cambia los otros encuentros ni el modo infinito; tampoco modifica sprites, ataques, dificultad ni botín del jefe.

## Referencia y adaptación

[La guía oficial de Torre Músculo](https://en.dragon-ball-official.com/news/01_386.html) identifica el cuarto piso como un jardín japonés interior con árboles y estanque. [La ficha oficial de Murasaki](https://en.dragon-ball-official.com/news/01_2047.html) lo sitúa en ese piso. No se usaron imágenes de estas páginas. La galería de madera, las celosías, el trazado circular, la grava y las cuatro losas son una composición jugable original, no una reconstrucción exacta. Árboles y rocas proceden del propio juego.

La orilla permite rodear el estanque; entrar en el agua activa el terreno somero y las losas cuentan como suelo seco. Nueve árboles y rocas usan las huellas existentes del motor. El límite visible de la galería acompaña el radio jugable. La habitación se dibuja una vez a su resolución nativa; en cada cuadro solo se componen el fondo, unas ondas y los adornos.

## Comprobar

Con Python, Playwright y Chromium disponibles:

```sh
BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/jardin_murasaki_navegador.py
```

La prueba carga el juego real, adelanta el reloj a cada umbral y deja que el director escoja el jefe y la arena. Verifica todas las combinaciones de los 24 mapas por cinco jefes (119 sin cambios), un control de infinito, el nombre del cartel, las dos apariciones, nueve huellas y los cuatro costados del perímetro. Recorre un circuito de 174 pasos con el motor de colisiones. Acorta la derrota poniendo al jefe a 1 PV, deja que lo alcance la ráfaga del jugador y verifica el retorno, la recuperación de un objeto testigo y los 10 zeni que abona. No es una medición de rendimiento, prueba de equilibrio ni validación de una partida completa.

Para grabar **una pelea real** hasta las celosías (sin poner a 1 PV al jefe durante la grabación), añade los argumentos `entrada.png recorrido.gif` y ten Pillow disponible. También se genera `entrada-interior.png`. No se incluyen medios pregrabados en el juego.
