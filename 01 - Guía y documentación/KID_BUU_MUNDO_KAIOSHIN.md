# La última arena de Kid Buu

En la campaña de Tenkaichi Budokai, el quinto hito (15:00) es Kid Buu. **No se lucha contra él en el torneo**: su final transportaba al planeta de Kaio, junto a la casita roja. Ahora lleva a un claro del **Mundo Kaioshin**. Es una adaptación de la ubicación, no una reproducción del relieve de una viñeta. La [historia oficial en 42 paneles](https://en.dragon-ball-official.com/news/01_3878.html) sitúa allí la lucha contra Buu puro; la [ficha oficial de Kaioshin del Este](https://en.dragon-ball-official.com/news/01_1908.html) explica que la espada de Gohan ya se había roto.

Se usan la hierba, los árboles y las lagunas del Mundo Kaioshin que ya tiene el juego. El campo central es seco y el borde oscurecido indica hasta dónde se puede caminar. El agua periférica sigue siendo transitable. No se dibujan la espada en su roca, un templo ni la casa de Kaio. Se conserva el cuerpo jugado de Kid Buu, pack **076** (`as-buu-4`), sin añadir formas, cambiar IA o alterar daño.

## Cómo verificar

`BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/kid_buu_kaioshin.py`. Un prefijo opcional guarda cuatro capturas, dos por orientación, en modo normal y fotosensible.

- Ante la versión pública `7d3f083e3c4cd09f2f0e128e445282c9356f9a84`, solo cambia la arena de este hito entre los 120. Los negativos incluyen Ma Junior, Whis, otros Buu y el mismo Kid Buu en infinito.
- El claro se centra en la casilla nativa (-15, -8). Se cotejan 625 casillas con el agua nativa. En el círculo interior de 9 casillas hay seis casillas de laguna y seis árboles. Se verifican 128 apariciones del director, repartidas en ocho sectores y, por separado, el anillo completo de 360 direcciones. Cuatro recorridos secos de ida y vuelta suman 728 pasos.
- En Chromium táctil a 320 × 568 y 760 × 390, normal y fotosensible, se dibujan el jefe, la hierba arbolada y el agua; la espada y la casa no se dibujan. En los cuatro contextos, el cofre final aparece bajo el jugador, abre tres cartas, y la victoria solo se guarda después de elegir. Se vuelve al Budokai al continuar en infinito, sin un segundo pago. Se conservan las partidas ajenas y el progreso persiste tras recargar.
- La prueba adelanta el reloj y prepara el **último golpe a un PV**; no afirma que se haya sobrevivido a quince minutos de juego normal.
