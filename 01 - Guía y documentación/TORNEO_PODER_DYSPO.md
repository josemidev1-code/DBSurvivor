# Dyspo · primer combate de campaña del Torneo del Poder

En la base pública comprobada [`d69a78a50`](https://github.com/josemidev1-code/DBSurvivor/commit/d69a78a50ae897e81f57b0c91cb099f84675db1c), el mapa empezaba en el Torneo del Poder pero la llegada de Dyspo en 3:00 lo sustituía por Kame House. Ahora solo `poder / dyspoB / 1 / !endless` marca `S.isl.poderDyspo`. La identidad, el atlas de Dyspo, su IA, vida, ataques y los rótulos compartidos no se modifican. El [sitio oficial de Dragon Ball](https://es.dragon-ball-official.com/news/01_3224.html) sitúa allí a Dyspo y Toppo; no se afirma que 3:00 sea un momento de la serie ni se simula una eliminación por caída.

**Recinto:** conserva el núcleo claro, las bandas labradas, losas de la pista, cráteres, columnas, palco y vacío del propio escenario. No añade una imagen, cambia el tamaño de un sprite ni perfora la pista bajo los personajes. La corona exterior tiene marcas visibles también sin color: losas claras contra el vacío oscuro y estrellado. La misma curva delimita dibujo y juego, con el radio físico de cada entidad. Se llega al borde y se puede retroceder; no se cae ni se pierde un botín allí. Los cuatro accesos cardinales siguen libres y los cráteres son solo marcas de suelo.

**Ensayo reproducible** (el commit público `d69a78a50ae897e81f57b0c91cb099f84675db1c` debe estar disponible en Git):
```sh
BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/dyspo_recinto.py captura
```
Desde el menú real, elige el Torneo del Poder; el reloj se adelanta hasta el hito, sin escoger el jefe en su lugar. Contrasta los 120 registros contra la base: 119 iguales, incluido el valor de IA y los PV iniciales; prueba cinco falsas activaciones, incluido infinito. En el circuito, 64 apariciones en ocho sectores, cuatro columnas con huella, tres cráteres transitables, cuatro itinerarios de ida y vuelta (680 pasos) y cuatro radios para cuerpos/botín. El último golpe se prepara bajando a uno los PV; el cofre y los 10 zeni sí se recuperan y se verifica el regreso a (8,16).

Capturas de 320×568 (también en gris) y 760×390 en Chromium con táctil emulado, no un teléfono físico. La prueba toma muestras del fotograma real a ambos lados del borde; en 320 la diferencia mediana observada fue de 139/255. La grabación de 5,5 segundos de recorrido se hizo aparte, sin variar PV, daño ni IA, y no demuestra una victoria natural.
