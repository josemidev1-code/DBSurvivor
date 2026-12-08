# Primer jefe de Planeta Namek: el escenario de Dodoria

En `fe72ee687` se ejecutó el director mediante el juego de navegador: en Namek, a 3:00, el jefe real es **Dodoria**, pero aparecía Kame House, incluido el edificio rosa y el texto de la isla. El parche privado para esa combinación selecciona la arena namekiana ya implementada de la nave de Freezer. Usa la misma nave, suelo, rutas y huellas que la arena existente; el agua exterior en esta pelea usa los mismos azulejos animados del agua de Namek en vez del mar azul de Kame. No hay un atlas, un enemigo ni una arena añadidos.

Solo se activa para `S.map === 'namek'`, `id === 'dodoria'`, `S.bossIdx === 1` y modo **no infinito**. El director marca `S.isl.namekDodoria === true`. El tercero en Namek, Ginyu, sigue en su escenario anterior, sin dicha marca. No se toca el alcance de los ataques, el daño, las recompensas, las oleadas ni la aldea exterior. Se conserva el jardín de Murasaki.

Dodoria está en Namek en la obra original; la [ficha oficial](https://en.dragon-ball-official.com/news/01_3406.html) sitúa su intervención inicial en una aldea y la persecución posterior en el planeta. La arena junto a la nave es una **adaptación de supervivencia**, no la reproducción del punto exacto del episodio o del combate con Vegeta.

## Cómo verificar

```sh
BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/namek_dodoria_arena.py
BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/jardin_murasaki_navegador.py
node herramientas/comprobar_enemigos.cjs
```

El ensayo salta justo antes de cada umbral y deja que el director real decida. En las otras 119 filas se compara el resumen criptográfico con el obtenido del mismo juego en el SHA de partida: mapa, posición en el ciclo, jefe, arena, rótulo, monumento, bandera del jardín y texto de combate. Se prueban aparte cinco exclusiones (otro mapa, otro jefe, otro puesto y dos entradas en infinito), 40 apariciones con las ocho direcciones cubiertas, radio del jugador y del jefe, huella de la nave y dos vías de aproximación (128 pasos).

La prueba de salida baja los PV del jefe a uno, lo sitúa al alcance y permite al ataque automático infligir el último golpe; no afirma una victoria natural. Revisa el regreso exacto a (8,16), el cofre real recogido y un testigo de 10 zeni. Al añadir `muestra.gif` al comando se graban **otros** 5,2 segundos de juego a velocidad normal y control táctil en Chromium emulado: no se modifican los PV ni el daño durante esa grabación. No se ha medido el equilibrio o rendimiento en un teléfono físico.

### Intro móvil sin tapar la pelea

En esta única combinación, la barra del jefe muestra el nombre y el lugar durante su introducción; se omite la cartela adicional que ocupaba el centro. Al expirar el aviso vuelve el rótulo habitual de Dodoria. No se toca la duración del combate, la IA, el momento del primer golpe, el terreno ni las recompensas. El rótulo se acorta a «DODORIA · NAMEK» cuando no cabe el nombre de la nave. El resto de avisos de esta pelea y las demás arenas mantienen su tratamiento.

`BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/dodoria_entrada_hud.py` mide las cajas y el texto enviados a Canvas en 320×568 y 760×390, a DPR 1 y 2, desde el primer cuadro de pelea. Comprueba que se pinte el título dentro de la barra y ninguna cartela adicional antes de que expire, y que un aviso posterior y la llegada de Murasaki sigan visibles. Un argumento `comparativa.png` contrasta con la presentación anterior (commit 2cc455b8) desde el mismo control táctil; es una prueba emulada, no un teléfono físico ni una variante de ataque.
