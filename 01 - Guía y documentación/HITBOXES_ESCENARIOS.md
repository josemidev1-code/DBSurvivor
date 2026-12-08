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
