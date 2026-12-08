# Tenkaichi Budokai: salir de la horda sin atravesar el público

Abre el juego como siempre, selecciona **Tenkaichi Budokai** y avanza hacia la derecha del tatami. Sigue el pasillo claro entre las gradas: lleva al camino exterior, desde donde puedes rodear la plaza y volver por otra boca. La entrada norte con faroles conserva la dirección del templo. Además de los cuatro pasillos cardinales hay pasos diagonales en las cuatro esquinas. Las gradas son ocho bloques sólidos de espectadores; nunca forman un muro continuo alrededor del jugador.

**Por qué se cambió:** el escenario antiguo dibujaba un anillo casi cerrado, solo abría el norte y dejaba caminar por el público. Además, una sustitución de texturas al cargar los recursos podía convertir los espectadores en un suelo genérico. Ahora la geometría que pinta los bancos es la misma que comprueba el movimiento. Las salidas se distinguen por su suelo, losas de borde y hueco entre tribunas, no por una flecha flotante que se confunda con un ataque. Se conservaron los rivales y la progresión.

**Fidelidad:** el torneo se celebra en un templo de artes marciales en Papaya y sus finales usan una arena exterior según el [sitio oficial de Dragon Ball](https://en.dragon-ball-official.com/news/01_833.html). Los accesos y el paseo perimetral son adaptación para las hordas, no la reproducción de un plano del manga. Los asientos, público y señales de suelo se generan en el propio motor, sin incorporar hojas ajenas.

**Prueba reproducible:** `node herramientas/comprobar_mapas_rutas_edge.cjs`. Edge abre el índice por file:// con un perfil temporal. El módulo de Tenkaichi establece:
- 4.224 pasos de dos píxeles para cada radio (5 y 10 px), por las ocho salidas en ambos sentidos y por todo el paseo perimetral.
- 168 centros de grada bloqueados. En las 168 casillas se encontró una posición válida para recuperar un objeto; nadie pierde un premio dentro del público. Intentar cruzar perpendicularmente cuatro bancadas sí detiene al personaje.
- Un enemigo por boca cardinal llegó al centro usando su IA normal y la segunda arena de jefe devuelve al jugador al punto de origen sin quedar dentro de una grada.
- 111 enemigos activos en la puerta este, sin aparecer sobre el público. En una ejecución de 65 pasos medidos tras el calentamiento: mediana 3,3 ms, P95 5,2 ms en Edge headless sin GPU a 900×640, no una garantía de FPS en otros equipos.
- Continúan pasando la apertura de las 24 tarjetas y las 1.000 posiciones de los circuitos anteriores de Kame y Paoz. En el torneo falta aún valoración humana de la dificultad durante los quince minutos completos.

Para guardar capturas y el registro en un directorio de prueba, señalarlo en la variable de entorno `DBSURVIVOR_MAPA_QA`. No se piden permisos al usuario para instalar paquetes.
