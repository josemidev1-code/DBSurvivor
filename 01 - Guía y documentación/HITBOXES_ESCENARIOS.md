# Colisiones al pie del escenario

Para inspeccionarlas en partida, activa **VER COLISIONES** en ajustes. El contorno marca el volumen que bloquea los pies; un tejado, una copa o una sombra pueden cubrir al personaje sin convertir todo el dibujo en una pared.

| Escenario | Bloqueos comprobados en su dibujo real | Lo que debe dejar pasar |
| --- | --- | --- |
| Kame House | Casa (rectángulo redondeado en la base), mesa, tronco de palmera, tortuga | Agua del litoral; paso bajo el borde alto del tejado y de las hojas fuera de su huella |
| Monte Paoz | Casa, pino, árbol de copa ancha y roca | Puente; la copa y el suelo alrededor del tronco no son una pared |
| Tenkaichi Budokai | Templo, farol, mástil de bandera (desplazado 4 px hacia el poste) y gradas macizas | Escaleras, accesos al cuadrilátero; la tela de la bandera no bloquea |
| Base Red Ribbon | Torre, carga, barracón, caja, bidón y vehículo | Emblema del patio y pasillos entre los edificios |

Los edificios y las gradas usan una base rectangular con esquinas redondeadas. Los elementos orgánicos conservan elipses: roca y tronco ocupan su pie, no una caja del tamaño de toda la ilustración. Helechos, juncos, cráteres y escombros planos no bloquean. Los enemigos siguen comprobando su propio radio. Al iniciar partida o regresar de la isla del jefe se busca una posición libre antes de mostrar al jugador. Esto corrige el inicio de Namek, que anteriormente se solapaba con el decorado hasta el primer paso.

## Cómo repetirlo

Desde la raíz, en Windows con Edge instalado, ejecuta `node herramientas/comprobar_mapas_rutas_edge.cjs`. Define `DBSURVIVOR_MAPA_QA` con un directorio de salida si quieres conservar capturas e informe. Se prueba el juego real en navegador, no una segunda implementación del escenario.

- Cuatro mapas: 17 tipos de objetos identificados en el dibujado real. Se comprueba que haya un píxel opaco en su base y que el jugador de radio 5 se detenga al acercarse. En 63 aproximaciones laterales con punto de partida libre no atravesó el objeto.
- Ocho recorridos con eventos táctiles nativos simulados en el navegador (dos lados por mapa): se empujó el joystick hacia el obstáculo y se retrocedió. No es una prueba en un teléfono físico.
- 34 gemas/objetos soltados dentro de estas huellas se recolocaron y pudieron recogerse. En los cuatro mapas se entró y salió del portal de jefe. La prueba de Tenkaichi cubre además las 168 casillas de grada.
- 24 mapas: cero apariciones iniciales dentro de un sólido; los 192 destinos de la muestra de travesía siguen siendo alcanzables. Los escenarios no se han inspeccionado a mano objeto por objeto. No se garantiza cada región del mundo infinito.

### Monte Paoz: raíces del árbol de copa ancha

El árbol pixelado de 32 × 32 cargaba la huella estrecha del dibujo provisional: se podía pasar por los dos laterales del tronco marrón andando en vertical. Solo esa imagen usa ahora 10 px de semiancho en el pie (antes 4); la altura, la copa transitable y el árbol de reserva de 22 × 26 no cambian.

Prueba comparada en Chromium: `python herramientas/pruebas/paoz_raices.py` (opcional: `BROWSER_BIN` o `--gif salida.gif`; Playwright y, para el GIF, Pillow 10.1+). Abre la portada y selecciona Monte Paoz por su tarjeta. El test compara el jugador a pie con el código público anterior en el árbol de la casilla (−3, −10): ocho cruces indebidos antes, ocho paradas y dos rodeos completos ahora. Comprueba además el recorrido seco de Paoz en 617 pasos, dos premios recuperables y, en una muestra de 53 × 53 casillas en cada uno de cuatro mapas, 51 árboles de copa ancha actualizados frente a 412 huellas de otros objetos que no cambian. El GIF recorta dos partidas con los mismos gestos táctiles simulados, sin oleadas ni técnicas automáticas; no es una prueba en móvil físico.
