# Dos élites en Kame House: Nam y Tambourine

**Problema que resuelve:** Nam (desde 140 s) y Tambourine (160 s) entraban después de Raditz con el mismo combo de élite; Tambourine disparaba además la bala por defecto. Estos dos enemigos ahora enseñan dos respuestas distintas: apartarse de un punto o cruzar un carril. No se modifican la tabla de aparición, las estadísticas ni los demás roles.

| Enemigo | Referencia | Adaptación jugable |
| --- | --- | --- |
| Nam | [Dragon Ball Official, Namu](https://en.dragon-ball-official.com/news/01_390.html): salto y descenso con los brazos en cruz en el 21.º torneo. | Primero marca el punto, flexiona las piernas, abre los brazos al subir y recoge los antebrazos antes de caer. La marca no persigue al jugador. Golpe solo al tocar suelo (0,86 s, radio 11); recuperación visible. No salta a través de decorado sólido. |
| Tambourine | [Dragon Ball Official, Tambourine](https://en.dragon-ball-official.com/news/01_1803.html): carga su ki y dispara un rayo por la boca. | Se separa para apuntar. Dos hileras discontinuas enmarcan el carril fijo; al acabar la carga, sale un rayo fino de la boca. Puede acertar una vez durante su ventana 0,86–1,02 s. Límites laterales del aviso a 6 unidades del centro: son el mismo margen usado para el torso del jugador. La longitud termina ante un obstáculo. |

Sustituyen (no se suman a) los dos golpes genéricos, la bala genérica y el daño por roce de estos dos. Solo se permite uno de estos duelos a la vez; comparte además el presupuesto ordinario de avisos. Un jefe vivo, un aturdimiento o un KO impiden el remate. Ni el suelo ni el carril parpadean; sin pantallazos ni sacudidas añadidas.

**Arte:** ninguna descarga/incorporación de medios. El juego abre bajo demanda ocho celdas que ya existían en el repositorio, packs 477 (Nam, atribuido a LSW-Sprite) y 467 (Tambourine, atribuido a KrystalDragonX546). Para que el rayo dibujado coincida con su colisión, en la celda 030 solo se muestra el cuerpo desde la boca hacia atrás. La paleta y las medidas son decisiones de diseño del juego, no afirmaciones sobre la serie. Que un archivo preexistiera en Git no certifica una licencia nueva.

**Prueba:** `node herramientas/comprobar_duelos_torneo_edge.cjs` en Windows con Edge; `--capturas` para regenerar los fotogramas de las dos esquivas. Arranca `index.html`, simula input de movimiento y verifica acertar, esquivar, interrumpir, límites espaciales y temporales, cancelación por KO, jefe y obstrucción, y no más de un duelo con diez élites. Los GIF se guardan aparte, no son dependencias del juego.
