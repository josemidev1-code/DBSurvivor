# Nappa: el segundo encuentro de Tierra vuelve al Yermo

**Problema reproducido.** En el director 47327865 (mismo motor que 304c0180), al llegar a 6:00 en Tierra · Yermo, el segundo Nappa aparecía en el Torneo de Artes Marciales. Se sustituye únicamente esa combinación por una meseta del mapa Tierra: arena y cañón de su terreno original, dos agujas rocosas, dos rocas, un cactus y un cráter transitable. No hay texturas o sprites nuevos ni se ha reutilizado el Yermo de Gizard. El espacio entre obstáculos ofrece una salida por cada lado. Es una composición de supervivencia, no una reconstrucción exacta de una escena.

**Aislamiento.** Solo si el mapa es `tierra`, el jefe es `nappa`, el índice es 2 y no es infinito, la arena activa `S.isl.tierraNappa === true`. El centro conserva el suelo de Tierra y el borde de la meseta remata en losetas de cañón, no en agua ni gradas. El Nappa de Planeta Vegeta (etapa 3) y el mismo ID forzado en Gizard, infinito u otra etapa quedan fuera. Este cambio de terreno no modifica a Nappa, sus gestos ni su daño.

**QA.** En Chromium se comparan las otras 119 filas del director (incluyendo la bandera de la arena de Dodoria), cinco casos negativos, 40 apariciones en ocho sectores y dos vías con radio 6. Se verifican cinco huellas, el cráter atravesable, el retorno a (8,16), el cofre real recogido y un testigo de 10 zeni. La prueba de salida baja los PV del jefe a uno para abreviar; no equivale a completarlo a dificultad normal. La grabación de 5,2 s se hace en otra partida con estadísticas normales. Las pruebas táctiles son en Chromium emulado, 760×390 y 320×568 a DPR 1/2.

```sh
BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/nappa_yermo_arena.py [horizontal.gif vertical.gif]
BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/namek_dodoria_arena.py
BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/jardin_murasaki_navegador.py
```

El [perfil oficial de Nappa](https://en.dragon-ball-official.com/news/01_759.html) sitúa su intervención junto a Vegeta en la invasión de la Tierra. La geografía concreta de esta arena adapta el Yermo que ya tenía el juego; no se atribuye al manga su disposición de rocas.

### Llegada legible en móvil

El rótulo específico de Nappa se integra en la barra ya existente del jefe («NAPPA · TIERRA · YERMO», o «NAPPA · YERMO» si hay menos espacio). No hay cartela duplicada sobre los luchadores durante la introducción. Al terminar el aviso vuelve el nombre normal. Es independiente del cambio de terreno y no modifica las otras apariciones de Nappa ni las propiedades de ningún ataque. `JEFE_HUD=nappa BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/dodoria_entrada_hud.py` verifica los textos y cajas pintados en ambos tamaños y densidades. Repítase con `JEFE_HUD=dodoria` para el comportamiento anterior. Se comprueba también que otros avisos y la llegada de Murasaki sigan visibles.
