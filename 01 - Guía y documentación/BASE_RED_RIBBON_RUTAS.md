# Base Red Ribbon: cuarto escenario con trazado propio

El emblema nunca se pintaba: su casilla pertenecía a las franjas especiales que ocultan los decorados. Las franjas amarillas formaban una cuadrícula infinita sin daño ni función de orientación. El emblema ahora se pinta al ras de una explanada transitable. La torre queda al norte, los contenedores al oeste, los vehículos al este y dos barracones al sur. El paseo rectangular conecta con dos ejes que atraviesan la explanada: una alternativa corta y otra amplia para esquivar grupos. Las marcas amarillas se limitan al muelle; no indican daño de suelo. Se conservan enemigos, objetos, jefes y progresión.

El [recorrido oficial de la base](https://en.dragon-ball-official.com/news/01_646.html) distingue torre de mando, sectores y barracones. El trazado y la pintura de píxeles son originales, no un plano ni una extracción de la serie.

## QA desde index.html en Edge

- `node herramientas/comprobar_mapas_rutas_edge.cjs`. Se instrumentó la pintura efectiva de las seis casillas del emblema. 1.824 posiciones con radio 9 sin chocar en el circuito y las salidas. Se localizaron seis hitos sólidos por su sprite y su huella; se recogieron 12 gemas/objetos que aparecieron dentro de ellas. Se comprobó el regreso al mismo punto tras la arena de jefe.
- En la zona de carga aparecieron 110 enemigos de prueba sin solaparse con las construcciones; 111 activos durante 65 pasos de carga con actualización y render. Mediana 3,2 ms, P95 5,8 ms en una ejecución local de Edge headless sin GPU (900×640). No es una promesa de FPS ni una partida de quince minutos.
- **24 mapas:** desde el punto real de inicio y con radio 5, una búsqueda de camino ejecuta los desplazamientos físicos del motor en una rejilla de 37×37 puntos cada 16 px. Ocho destinos cardinales/diagonales por escenario a unas 16 casillas; cuando el exacto está ocupado, elige el punto libre más próximo dentro de dos casillas antes de comprobar si hay camino. Se alcanzaron **192/192 destinos** sobre **32.856 puntos examinados**. La muestra no incluye todo el mundo ni todos los radios. El inicio de Namek, que se solapaba con el decorado antes del primer paso, se corrigió en el [lote de colisiones](HITBOXES_ESCENARIOS.md).
- Captura y JSON reproducibles con `DBSURVIVOR_MAPA_QA`. No se incluyó arte externo ni material de captura en el commit.
