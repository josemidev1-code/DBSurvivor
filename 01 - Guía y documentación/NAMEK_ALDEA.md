# Namek · La aldea junto a la laguna

**Qué cambia al jugar.** El punto inicial es una plaza despejada. Tres viviendas claras, ventanas oscuras y un huerto pequeño forman un poblado al oeste. Desde allí hay dos caminos secos hasta el costado de la nave: uno rodea la punta norte de la laguna y otro vuelve por el arco sur. El lazo del poblado permite rodear a la horda sin entrar en el agua. La laguna verde ralentiza; no es una pared. Las puertas son parte del decorado, no prometen entrar en un edificio.

**Canon y adaptación.** La [guía oficial del ecosistema](https://en.dragon-ball-official.com/news/01_1917.html) describe árboles y masas de agua verdes. El [reportaje oficial de los habitantes](https://en.dragon-ball-official.com/news/01_530.html) muestra viviendas, cultivos y aldeas durante la invasión de Freezer. Las tres cúpulas, los colores y el trazado son interpretaciones originales de escenario, no una copia de fotogramas ni una localización exacta atribuida al manga. La nave ya existía en el juego. No se altera el reparto, la cronología, las oleadas ni la IA.

**Implementación.** Nuevo módulo autónomo `02 - Código del juego/namek_aldea.js`, cargado por una línea tras `mapas_rutas.js`, más una huella específica para el zócalo de la cúpula en `script.js`. Las casas no reemplazan decorados de otros mapas. Los árboles, rocas y la nave reutilizan recursos ya presentes. El atlas de terreno de 768 × 640 (24.827 bytes PNG indexado, sin red) se decodifica al visitar el escenario. `node herramientas/hornear_namek.cjs` lo regenera con Node, sin dependencias externas. Cada paso de movimiento consulta banderas precalculadas por casilla, no calcula la costa.

**Repetir la prueba.** Con Node y Edge en Windows, desde la raíz:
1. `node herramientas/comprobar_mapas_rutas_edge.cjs --namek` abre el `index.html` de jugador por file://. Con `DBSURVIVOR_MAPA_QA` en una carpeta existente, guarda una captura real.
2. Vuelta por el norte: 724 pasos; por el sur: 796; lazo del poblado: 752. Total **2.272** puntos de 2 px con radios 5 y 9, ida/vuelta y sin pisar agua. El jugador aparece en (0,0) sin solaparse con el terreno.
3. Se comprobaron cuatro caras en cada uno de siete objetos; 14 recompensas expulsadas de sus colisiones y recogidas; agua atravesable en cuatro puntos; ida y vuelta a la arena de jefe con retorno junto a la nave. Prueba de carga de 65 pasos de motor con 111 enemigos activos, no una garantía de FPS ni una partida larga.
4. `node herramientas/comprobar_mapas_rutas_edge.cjs` prueba también las 24 tarjetas y la conectividad física de ocho destinos de muestra en cada escenario. No es una auditoría de cada casilla del mundo, de un móvil físico o del equilibrio de los patrones.

El código, las pruebas y la documentación no dependen de la historia opcional de Kame ni incluyen sus archivos. Ningún cambio en `main` ni despliegue.
