# Tenkaichi · primer jefe de campaña

**Alcance:** solo `budokai / piccoloB / etapa 1 / !endless`. La ficha de ese escenario, el aviso previo y la barra identifican a **Ma Junior**. La definición compartida de `piccoloB`, sus apariciones en otros escenarios, el arte y todos los ataques quedan intactos. `S.isl.budokaiMaJunior` distingue este encuentro; no identifica todos los Piccolos del juego.

**Referencia:** el sitio oficial distingue al padre del hijo y documenta la participación de Majunior en la [23.ª edición](https://en.dragon-ball-official.com/news/01_479.html) y el [propio recinto](https://en.dragon-ball-official.com/news/01_833.html). Se reutiliza el atlas ya elegido por el juego para Piccolo base (083): capa/turbante y uniforme morado. No se afirma que la hoja se dibujara para ese combate. El minuto 3, los espectadores, el límite jugable circular y la recompensa siguen siendo una adaptación, no una réplica ni un final por ring-out.

**Lugar:** plataforma y cuatro escaleras del escenario original, antesala, banderas y gradas de los mismos tiles. La franja exterior de gradas separa pista y público; la entrada norte está detrás de la escalera para no cortarla. No hay océano ni casa de Kame. En la base pública, a 760×390 / DPR 2, el cartel llegó a cubrir 128 centros de píxel opacos del fotograma real de carga (semilla 34554, primeros 7 cuadros). Se presenta el nombre dentro de la barra de vida; ningún otro jefe cambia por este ajuste.

**Verificación reproducible** (Python Playwright + Chromium; permite apertura local):
```sh
BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/majunior_torneo_arena.py muestra.gif
```
Abre el menú y la ficha de Budokai; adelanta el reloj al hito sin forzar qué jefe sale. Contrasta los 120 registros contra el script público `11fab2d7` (debe estar en Git): 119 idénticos y las demás 23 listas de jefes intactas. Intercepta el fotograma que realmente llega a Canvas y lo compara por identidad con `as-piccolo-0`, no por nombre de catálogo. Cinco exclusiones, 48 apariciones válidas en ocho sectores, siete bases físicas, cuatro escaleras (228 pasos), cuatro bordes, regreso a (8,16), cofre real y 10 zeni. El ensayo del último golpe baja la vida del jefe a uno; **no** es una victoria natural. Los GIF se graban aparte con movimiento táctil de Chromium, sin variar PV, daño ni IA (320×568 / 760×390, prueba de rótulos a DPR 1/2). No es un teléfono físico.
