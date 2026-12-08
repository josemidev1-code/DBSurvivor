# Hermanos de Murasaki · candidato privado

**Alcance.** Solo el verdadero `murasakiB` y la marca `jardinMurasaki` del primer jefe de Torre Músculo. La élite sigue usando su shuriken y la versión de otros modos/mapas conserva su comportamiento anterior. Se mantiene una sola barra de jefe, una única derrota y una recompensa; los asistentes entran y salen como parte del ataque del sargento y no otorgan bajas ni XP independientes.

**Canon y adaptación.** [DRAGON BALL OFFICIAL, Murasaki](https://en.dragon-ball-official.com/news/01_2047.html), relatos 58 a 62: el cuarto piso y el engaño con cuatro hermanos idénticos son de la obra. Los relevos 1–2 y 3–4, el carril, las numeraciones y todos los tiempos son decisiones del juego, no una reproducción de esos planos. No se ha añadido arte: director y asistentes usan el mismo atlas de Murasaki ya cargado en la base (pack indexado 443, «Ninja Murasaki», LSW-Sprite). No se declara una autorización artística nueva.

**Cómo jugar.** Las flechas muestran el sentido del barrido; las marcas laterales delimitan los 9 px de contacto. Sal transversalmente. El primer hermano arranca tras 0,90 s y el segundo tras 2,20 s; nunca son peligrosos a la vez. El sargento se queda expuesto durante la recuperación de 1 s. El arranque del siguiente par exige además 3,20 s de recarga y una ruta de salida de 45 px libre. Se prueban anclajes más cortos en el borde; si no hay salida se pospone, en vez de disparar la antigua espiral. El empuje de 7 px respeta colisiones y perímetro y no desplaza al jugador invulnerable.

**Comprobación (Chrome/Edge/Chromium con Playwright, desde la raíz).**
- `node herramientas/pruebas/hermanos_murasaki_radio.cjs`: frontera exacta, un impacto por cuerpo, invulnerabilidad, KO y aturdimiento.
- `BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/hermanos_murasaki_navegador.py`: hito real del director, parejas completas, no solapar avisos con el cartel de llegada; en el centro y cuatro bordes compara quedarse quieto y salir a los 0,30 s con los mismos ocho soldados. Los ocho son estrés inyectado; normalmente el director limpia la horda al entrar. La prueba no promete que los soldados dejen de hacer daño. Añade una ruta al final para capturar ambos relevos del jefe sin recolocar a los luchadores. `MURASAKI_VISTA=320x568` o `760x390` cambia el tamaño de pantalla.
- `jardin_murasaki_navegador.py` y `jardin_murasaki_tactil.py`: premio y regreso, 119 rutas sin cambios, joystick y pausas. `comprobar_coreografias_enemigos_edge.cjs --solo-cui` comprueba la ausencia de regresión en Cui.

La revisión jugable y estética es independiente de estas pruebas. La rama no publica sprites, vídeos ni GIFs.
