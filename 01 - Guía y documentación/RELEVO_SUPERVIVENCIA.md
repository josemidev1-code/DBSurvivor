# Sesión jugable: DBSurvivor · Supervivencia

En Windows: abre `index.html` con doble clic, pulsa para empezar y elige **Jugar → Kame House → Goku** (el orden de selección puede depender de tu partida). Mueve a Goku con WASD o flechas. Alterna las técnicas listas por defecto; un número da prioridad a esa ranura para el próximo disparo. Si prefieres que **solo** se use la técnica elegida, cambia **Ajustes → Técnicas**.

- Oleadas: los primeros segundos de cada minuto preparan el empuje y sus últimos 14 s dan margen para recoger experiencia. A 1:05 desembarca la primera formación especial en Kame House. En las emboscadas circulares hay una salida. Se mantiene la identidad de enemigos de cada mapa.
- Subidas de nivel: cuando las opciones estén disponibles, se ofrecen tanto una mejora de una técnica del personaje como una pasiva; la tercera opción puede variar. No se asignaron técnicas genéricas a ningún personaje.
- Campaña: cinco jefes desde el minuto 3 hasta el 15 (3, 6, 9, 12, 15). El quinto cierra la campaña; después es opcional continuar en infinito. El nivel del jugador ya no escala indefinidamente la vida y el daño de los enemigos.
- Pruebas: `node herramientas/comprobar_enemigos.cjs` (24 mapas, cronología y cinco finales), `node herramientas/comprobar_guardado_fusion.cjs`, `node herramientas/comprobar_plantel_edge.cjs --supervivencia` (Edge de Windows, perfil de prueba). Esta última prueba usa el juego real y adelanta el reloj para comprobar encuentros: no equivale a ganar una partida manual de 15 minutos.
- Pendiente de diseño y pruebas humanas: balance completo por dificultad y mapa, HUD Scouter y elección de cuatro técnicas entre todas las de cada personaje. No se han retirado ranuras ni personajes. Las técnicas y la fidelidad visual se validan personaje por personaje.

Inventario: AUDITORIA_KITS_JUGABLES.md recoge los nombres y técnicas de los 118 personajes visibles en un perfil sin personajes creados por el jugador. Tener una lista propia no demuestra que la selección ni la animación sean canónicas.

Transformaciones: se empieza en base, salvo una forma previamente adquirida y elegida. Con una sola evolución aparece al nivel 30; con dos, al 20 y 40; con tres, al 20, 30 y 40. Si hay todavía más, aparecen cada 10 niveles. No se piden tickets para evolucionar.
