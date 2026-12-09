# Juegos de Cell · el tercer hito

En campaña, a los 9:00, Cell Perfecto combatía ante la nave de Freezer en Namek. Ahora pelea en el cuadrilátero de piedra que ya aparecía en su escenario. La ficha y el cuerpo activo siguen siendo Cell Perfecto (pack 023, `as-cell-2`); los primeros dos hitos, Imperfecto y Semiperfecto, son otros kits y no cambian. Tampoco cambian sus ataques, daño, velocidad, cartas o dificultad.

**Referencia de lugar, no reconstrucción de un episodio:** el [sitio oficial de Dragon Ball](https://en.dragon-ball-official.com/news/01_203.html) identifica a Cell perfecto y su torneo; [la ficha oficial del poder de Cell](https://en.dragon-ball-official.com/news/01_1258.html) describe cómo construyó la plataforma con roca. Se reutilizan las baldosas ocres y la estepa del mapa, sin importar imágenes ni dibujar otro ring.

**Regla de juego:** solo `arena/cell/3/!endless`. La piedra de 23×23 casillas es el terreno del duelo; la hierba exterior es decorativa mientras dura. El radio de los pies respeta los cuatro lados; las cuatro esquinas quedan accesibles y salir contra el borde no quita vida. El botín utiliza el mismo límite. Al regresar se recuperan las coordenadas del mundo abierto, incluido el acceso a la hierba.

**Ensayo reproducible** desde la raíz, con Chromium instalado:
```sh
BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/cell_cuadrilatero.py
```

- El selector y el director del juego adelantan el reloj. Comparación de los 120 hitos contra la referencia pública que fija el ensayo: una sola diferencia de escenario y cartel de entrada; también se cotejan IA, salud, daño, velocidad y radio. Controles explícitos: las dos formas anteriores, otra campaña, infinito, Ginyu en la nave, Whis y el Cui de Namek fuera de arena.
- 96 apariciones reales en ocho sectores y 360 rumbos ensayados. 729 centros de casilla contrastados con el suelo original; 1.552 pasos probando lados y esquinas en ambos sentidos, sin que un límite circular recorte las diagonales.
- Chromium táctil a 320×568 y 760×390, normal y con sensibilidad a destellos. En 45 cuadros se identifican el pack de Cell, la piedra y la estepa, sin nave ni pilares de la arena genérica.
- Prueba separada: Cell a un PV e inmovilizado para un impacto, cofre cerca de una esquina, retorno al mundo, recogida del cofre y de la moneda, elección entre tres cartas y continuación. No es una partida completa ni una victoria de campaña.

Sin añadir gráficos, cambiar la IA ni modificar los demás encuentros.
