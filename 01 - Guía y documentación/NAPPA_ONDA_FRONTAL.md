# Nappa: onda de choque en el Yermo

**Dónde.** Solo el segundo jefe de Tierra · Yermo (6:00). Deben coincidir jefe `nappa`, campaña `tierra`, puesto 2, sin infinito y `S.isl.tierraNappa === true` procedente de Tierra. No cambia el Nappa jugador, el élite `nappaE`, su aparición en Planeta Vegeta, el director, las recompensas ni el daño por contacto del cuerpo.

**Por qué.** En la ficha [oficial de Nappa](https://en.dragon-ball-official.com/news/01_759.html), *Shock Wave* se produce con un gesto de sus dedos y la explosión ocurre ante él. No es su ataque bucal: la misma ficha enumera ambas técnicas por separado. Aquí el levantamiento de la mano y el estallido frontal vienen de aquella técnica. El frente en cuña, alcance, cadencia, colores y daños son decisiones del juego; la ciudad no aparece en esta arena ni se reproduce la destrucción de una ciudad.

**Qué había antes.** Dos apariciones del jefe en los primeros cinco hitos de los 24 mapas: Tierra 2 y Planeta Vegeta 3. En el `index.html` público de referencia `47327865`, ambos usan la embestida tipo `dash` a +1,97 / +5,60 / +9,23 / +12,87 / +16,50 segundos (semilla 317); no hay rayo ni proyectiles en esa ventana de 18 s. La rama escrita «Bomber DX» no se activa para este jefe: `shootT===0`. La prueba carga el atlas antes de avanzar el reloj.

**Cómo jugarlo.** Nappa se afianza, levanta la mano y fija **una dirección** hacia la posición en ese momento, sin seguimiento. Dos bordes segmentados y tres flechas marcan hacia dónde saldrá la onda. Tras 1,05 s se abre una única cresta transversal; tarda 0,54 s en recorrer de 10 a 122 píxeles de mundo. Pasar de lado o por detrás sirve: no hay daño dentro de toda la cuña a la vez ni al cruzar el suelo ya recorrido. Solo puede acertar una vez. Hay 0,53 s de recuperación más 3,65 s antes de preparar otra onda. No empieza sin salida caminable de las pisadas del jugador; se interrumpe por KO/aturdimiento y respeta invulnerabilidad. Sin destellos de pantalla o shake añadidos; también en modo fotosensible quedan la dirección, los bordes y la cresta.

**Arte.** Sin importación de medios. El atlas ya activo de Nappa, pack 403 de Strice12 y colaboradores (créditos del juego), contiene `Cast[0]`, `Up[0]` (mano en alto y destello en los dedos), `Cast[1]` e `Idle[0]`. El abanico, la cresta y los escombros se dibujan en Canvas. Ningún dibujo oficial se ha incorporado.

**Reproducir en cloud.** Requiere Chromium, Python con Playwright/Pillow, Node. Lanzar desde la raíz:
```sh
BROWSER_BIN=/tmp/chromium python herramientas/pruebas/nappa_patron_anterior.py
node herramientas/pruebas/nappa_frente_geometria.cjs
BROWSER_BIN=/tmp/chromium python herramientas/pruebas/nappa_frente_navegador.py --gif /tmp/qa-nappa
VISTA=320x568 BROWSER_BIN=/tmp/chromium python herramientas/pruebas/nappa_frente_navegador.py --gif /tmp/qa-nappa
```
El navegador carga el índice real, fija la semilla y adelanta el reloj al jefe (no es una partida natural de seis minutos). Los controles para la misma ID fuera de alcance y para Vegeta cargan sus propios combates. En terreno combinado el director coloca a Nappa y suelta el ataque normalmente; el caso quieto y la esquiva por teclado comparten el mismo comienzo. Los cuatro bordes son preparaciones de QA independientes. Sin el parche de arena se permite un estudio explícito (`--estudio`) que **no** puede exportar GIF ni representar la ubicación final.
