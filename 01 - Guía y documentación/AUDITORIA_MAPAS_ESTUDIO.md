# Escenarios: pase de estudio y auditoría del 8 de diciembre de 2026

**Pedido:** pulir los mapas del juego, además del plantel y los enemigos que se trabajan en lotes separados. No se han cambiado los enemigos, los desbloqueos, las recompensas ni el orden de selección en este lote.

## Qué probar jugando

- **Kame House.** Desde casa baja a la costa y corre al sureste por el banco de arena. Al regresar por el arco sur puedes rodear a la horda sin pisar el agua que ralentiza; el paso del oeste lleva al pequeño islote de palmeras. El mar sigue siendo un atajo transitable más lento. Umigame, la mesa del patio y las palmeras proyectan sombra y solo bloquean por la base. La isla vecina tiene su zona de entrenamiento, lejos del centro del combate.
- **Monte Paoz.** El camino delante de la casa forma un circuito con dos cruces del arroyo: pasarela de madera ancha al este, vado de grava y lajas al oeste. No se penaliza como agua a quien usa el paso. La ruta mantiene terreno libre junto a la casa y el bosque sí conserva obstáculos. Recuperado un tipo de roca antes inalcanzable por dos límites de probabilidad en orden incorrecto.
- **Los 24 escenarios.** Partículas de ambiente más discretas y elegidas por escenario: nieve en Torre Músculo, salpicaduras pálidas en Kame, ceniza en el futuro, polvo en los cañones, etc. El ambiente secundario ya no arroja las mismas hojas sobre casi cualquier suelo. Máximo de 26 motas (antes 42). No sustituye a los avisos de ataque o al sistema de clima.
- **Correcciones compartidas.** Al terminar de cargar un sprite de decorado se invalidan las colisiones antiguas; evita árboles/rocas visibles sin su huella al arrancar. La caché de espacios vacíos también se acota aunque se atraviese mucho terreno sin objetos. Se eliminaron conversiones de cadenas y matrices por casilla al consultar hitos fijos de cinco escenarios. Las texturas de ruta están horneadas en dos PNG indexados propios y empaquetadas en un JS; no hay peticiones de red ni cálculo de curvas por enemigo.

### Referencias y licencias

[Travelogue oficial: Kame House](https://en.dragon-ball-official.com/news/01_799.html): pequeña isla del archipiélago, Umigame, muebles ocasionales al aire libre e isla de entrenamiento hacia el sureste. [Travelogue oficial: vecindario de Goku](https://en.dragon-ball-official.com/news/01_680.html): casa familiar a orillas de un arroyo y montañas para entrenar. Los vados, bancos de arena y rutas son adaptaciones de diseño, no geografías oficiales. El fondo nuevo, la mesa y el puente son dibujo propio. No se descargaron imágenes de la serie. Se conservan los recursos ya integrados.

## Auditoría por escenario

Muestreo determinista de 45 × 45 casillas centrado en el origen (no es todo el terreno infinito). **S** = decorados sólidos detectados por el motor; **A** = casillas que aplican la ralentización de agua. Un cero en A no significa que no haya suelos especiales. Se comprobó el punto central de cada huella contra la consulta de colisión, la entrada en juego y un render para las 24 tarjetas. Las propuestas de la última columna son pendientes, no contenido entregado.

| Escenario | S / A | Identidad que se conserva | Trabajo específico pendiente |
|---|---:|---|---|
| Kame House | 10 / 1571 | Archipiélago, casa, palmeras, Umigame y patio | Circuitos de estreno terminados; sesión humana larga para ajustar presión en las dos playas |
| Monte Paoz | 103 / 218 | Casa aislada, monte y arroyo | Circuito y dos cruces terminados; valorar la legibilidad del vado en móvil |
| Tenkaichi Budokai | 50 / 0 (+168 casillas de gradas) | Ring, público, faroles y templo al norte | 8 accesos, anillo exterior y colisión terminados; [detalle y pruebas](TENKAICHI_RUTAS.md) |
| Base Red Ribbon | 33 / 0 | Plataforma industrial, torre y suministros | Contrastar corredores y zonas de carga, comprobar el emblema del centro |
| Torre Músculo | 64 / 0 | Torre, nieve, hielo y aldea | Vuelta protegida entre casas, comparar avisos de hielo y fuego enemigo |
| Desierto | 37 / 45 | Oasis, cactus, palmeras, rocas | Conectar depresiones y oasis con pistas de orientación |
| Bosque | 99 / 0 | Senderos, troncos y copas grandes | Revisar oclusión de personajes al pasar bajo copas densas |
| Tierra / yermo | 17 / 0 | Cañones y cápsulas | Crear una bifurcación táctica entre las cápsulas, fácil de reconocer desde el suelo |
| Pradera | 64 / 400 | Lago, juncos y cápsula | Convertir orillas en enlaces y distinguirlas de Namek |
| Gizard | 72 / 0 | Mesetas y cápsula | Seleccionar pasos legibles entre mesetas sin duplicar el yermo |
| Planeta de Kaio | 33 / 0 | Casa, coche y Camino de la Serpiente | Probar anillo de entrenamiento y retorno por el camino a máxima densidad |
| Planeta Namek | 25 / 169 | Río, casas, nave de Freezer | Enlazar nave y poblado con dos líneas de aproximación |
| Yardrat | 83 / 0 | Vegetación alienígena, acantilados, cápsula | Crear puntos de referencia sin depender de un único color |
| Planeta Vegeta | 18 / 0 | Roca roja, lava y cápsulas | Aclarar suelo y márgenes de lava durante explosiones |
| Ciudad del Oeste | 47 / 0 | Avenidas, cúpulas y Capsule Corp. | Dar calles o plazas distintas a cada lado de la sede |
| Futuro de Trunks | 10 / 0 | Ciudad destruida, coches y ruinas | Orientación mediante una ruta de evacuación entre ruinas |
| Juegos de Cell | 15 / 0 | Ring y estepa | Separar aún más esquinas del ring de las zonas de impacto |
| Atalaya de Kami | 47 / 0 | Palacio, palmeras y plataforma | Validar lectura del borde, particularmente bajo el HUD inferior |
| Sala del Tiempo | 7 / 0 | Espacio blanco, templo y relojes | Referencias discretas de distancia sin llenar el vacío característico |
| Mundo Kaioshin | 78 / 213 | Espada Z, templo y estanques | Ruta de prueba entre espada y templo que no quede detrás de árboles |
| Infierno | 45 / 222 | Lagos de sangre y espinas | Separar visiblemente proyectiles rojos y orillas |
| Volcán | 37 / 0 | Volcanes, roca y coladas | Telegráficos de terreno coherentes con el daño/ausencia de daño real |
| Planeta de Bills | 59 / 209 | Pirámide, rocas flotantes y estanques | Referencias de entrada y salida alrededor de la pirámide |
| Torneo del Poder | 16 / 0 | Escombros, columnas y plataforma | Dar identidad jugable a los sectores de la plataforma |

**Restan 21 pases de trazado a medida** después del lote de Tenkaichi. Los 24 mapas ya tenían implementación de terreno propia; advertimos repetición sobre todo en familias de enemigos, oleadas y progresiones musicales, no «24 fondos idénticos». Las tablas de jefes desplazan al jugador a cinco arenas compartidas: no son 24 arenas finales distintas. Este lote no inventa o cambia la historia de cada combate.

## Pruebas y reproducción

Desde la raíz, en Windows con Edge y Node 22+:

- `node herramientas/comprobar_mapas_rutas_edge.cjs`: abre el index por **file://** en un perfil temporal, selecciona las 24 tarjetas, prueba el mapa/colliders/ambiente y dos cargas de 110 enemigos añadidos. Opcional: `DBSURVIVOR_MAPA_QA` como directorio para capturas y JSON.
- **1.000 posiciones** del personaje a lo largo de rutas reales con radio de 5 px: 277 y 106 en Kame, 617 en Paoz. Sin encallar ni ralentizarse; el arroyo fuera del cruce sí ralentiza. Se verifican Umigame, casa y la pasarela.
- Prueba local de 65 pasos medidos después de calentar el render, 111 enemigos activos por mapa, Edge headless sin GPU a 900 × 640. Kame mediana 4,5 ms / P95 7,3 ms; Paoz mediana 4,9 ms / P95 7,6 ms en esta ejecución. Son tiempos de pasos forzados del juego en este equipo, **no** FPS garantizados de pantalla ni una partida de quince minutos.
- `node herramientas/montar_rutas.cjs` regenera el atlas sin dependencias externas. Modelo: `02 - Código del juego/mapas_rutas.js`. Los originales de referencia y el escenario principal fuera de las zonas intervenidas no se sustituyeron.
- No se midieron móvil físico, mando ni satisfacción en una partida humana completa. La valoración humana de los tres trazados y los 21 rediseños restantes siguen abiertos.
