# Primer Vegeta en el planeta de Bills

Al elegir Planeta de Bills, el primer jefe a las 3:00 es Vegeta. Antes el director lo llevaba a la playa de Kame y lo anunciaba allí. Ahora solo este encuentro de campaña usa una zona del mismo terreno de Bills: el claro al suroeste de la pirámide. Se conservan el césped, el agua, la pirámide y las rocas flotantes ya presentes. El exterior se oscurece donde termina el espacio de combate; llegar al borde no hace daño. Se puede rodear la base de la pirámide por ambos lados. No hay un escenario o sprite nuevo.

**Alcance de la adaptación:** el sitio oficial describe [el combate sin transformaciones de Goku y Vegeta en el planeta de Bills](https://en.dragon-ball-official.com/news/01_2398.html). Esto respalda la ubicación, no que la ronda reproduzca ese duelo. El Vegeta que realmente dibuja el juego es `as-vegeta-0`, pack **097 Vegeta Sayajin Saga**: conserva su atuendo de Z; no es una representación del traje de ese entrenamiento de Super. El cartel dice solo **PLANETA DE BILLS**. No se toca su IA, ataques, equipo, forma o estadísticas. Whis sigue en su quinto encuentro anterior; corregirlo sería otra tarea. Infinito no cambia.

## Cómo verificar

`BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/bills_claro.py`, con Playwright. Un argumento de prefijo guarda dos PNG de la partida. Se abre la tarjeta real y se adelanta el reloj al primer jefe; la prueba del retorno con un último golpe a un PV es separada.

- Frente al hash **público 928321fd68034965eff549e9daa8f53904f40ee4**, solo cambia 1 de 120 hitos del director; se verifican también cinco contextos negativos (Whis, otro mapa, otra etapa y modo infinito).
- 80 apariciones cubren los ocho sectores sin choque con Vegeta ni agua; cuatro accesos secos de ida y vuelta suman 688 pasos. Los cuatro lados del zócalo detienen los pies; un recorrido detrás del techo sigue abierto. Se contrastan 441 celdas con el agua nativa del recorte, sin convertirlo en una isla marina.
- El perímetro respeta los radios físicos de 3/4/5/13 px. Una moneda soltada dentro de la base se recoloca, regresa y entrega sus 10 zeni; el cofre de jefe y el punto (8,16) también se recuperan.
- El joystick simulado y el render real se ejercitaron a 320 × 568 y 760 × 390. Son capturas de Chromium, no sesiones en dispositivos físicos. Las pruebas históricas de otros jefes verifican estrictamente la transición de esta fila antes de cotejar sus referencias antiguas.
