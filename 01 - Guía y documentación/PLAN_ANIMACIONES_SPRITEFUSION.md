# Plan de producción de animaciones — 29 nov. 2026

Josemi dispone de 765 créditos de Sprite Fusion. No se ha generado nada ni se ha utilizado su cuenta. El objetivo es mejorar las animaciones sin gastar ni bloquear el desarrollo del juego.

## Punto de partida (datos reales, no revisión visual)

La instantánea de datos de la Dex (`03 - Dex/datos.js`, generada el 15 nov.) contiene 138 entradas, 224 formas y 2.912 acciones de animación (13 por forma; no se cuentan los retratos). No equivale al número de personajes que se pueden seleccionar en el plantel actual. De ellas, 2.538 tienen una selección aceptada por el inventario técnico, 138 constan con un fotograma y 236 no tienen selección propia.

| Acción | Sin asignar | Un fotograma |
|---|---:|---:|
| Guardia | 0 | 13 |
| Vuelo / movimiento | 0 | 0 |
| Puñetazos | 0 | 0 |
| Patadas | 0 | 0 |
| Ki | 0 | 0 |
| Poder / aura | 0 | 12 |
| Daño | 0 | 0 |
| Muerte | 29 | 0 |
| Combo 2 | 19 | 0 |
| Combo 3 | 50 | 0 |
| Patada 2 | 30 | 0 |
| Rayo | 27 | 0 |
| Brazos arriba | 81 | 113 |
| **Total** | **236** | **138** |

Según la auditoría anterior, se usaba el 19 % de las imágenes de los packs integrados. Un archivo no utilizado puede ser un efecto, repetido o inadecuado. Por tanto, ni los 374 registros pendientes ni las imágenes sin utilizar representan necesariamente animaciones a generar.

## Panel de trabajo

Abrir `03 - Dex/produccion.html` (o el enlace de producción en la cabecera de la Dex). Se lee la misma instantánea `datos.js` sin servidor y sin modificar el motor del juego. Si cambia el catálogo, regenerar la Dex con el flujo habitual de `herramientas/generar_dex.py`; el panel utiliza sus datos.

- Estado técnico separado de la revisión visual: asignada, un fotograma, sin asignar.
- Revisiones: sin revisar, correcta, mejorable, encontrada en pack, no encontrada tras revisar, no necesaria.
- Se exige evidencia antes de marcar «encontrada en pack», «mejorable» o «no encontrada». Apuntar el pack revisado y números concretos de fotograma en caso de recuperación.
- Prioridad y filtros por acción, personaje, estado y cola; enlace a la ficha de la Dex.
- Cola de generación solo para acciones que no se han encontrado después de revisar y cuyo material de partida está autorizado para el uso y la modificación.
- Guardado local con exportación/importación JSON. Los cambios son decisiones de planificación, no modifican los sprites ni el catálogo automáticamente.
- No hay acceso a la cuenta de Sprite Fusion. Los tres contadores de gasto son manuales.

## Método de tres niveles (29 nov.)

1. Recuperar secuencias existentes autorizadas y revisar tiempos/píxeles: 0 créditos.
2. Si hay piezas propias/autorizadas, probar `herramientas/borrador_piskel.py` + Piskel para poses, impulsos y golpes sencillos: 0 créditos. Registrar «Borrador Piskel» con una ruta y nota; no entra en la cola. Ver `herramientas/GUIA_PISKEL_LOCAL.md`. No es una IA de generación a partir de una imagen plana y no se integra automáticamente.
3. Sprite Fusion solo para una necesidad concreta de combate sin recurso ni alternativa local razonable, documentada y autorizada.

Priorizar técnicas que realmente se usan, enemigos/jefes con patrones visibles y animaciones complejas que cambian la silueta. No gastar por completar casillas opcionales o por corregir tiempos de sprites ya válidos. De los 36 intentos de producción, elegirlos solo tras revisar el piloto; los 10 reintentos siguen reservados.

## Presupuesto

15 créditos por intento según la documentación de Sprite Fusion de esta fecha: https://www.spritefusion.com/docs/pixel-art-generator/api/mcp

| Reserva | Intentos | Créditos |
|---|---:|---:|
| Pruebas controladas | 5 | 75 |
| Producción | 36 | 540 |
| Reintentos | 10 | 150 |
| Total | 51 | 765 |

En el panel, una tarea de la cola reserva un intento de producción sin gastar nada. Cuando realmente se haya hecho una generación, registrarla. No confundir intento con animación aceptada. La autorización de uso de assets debe verificarse por separado; no asumir que un pack encontrado en Internet sea reutilizable o modificable.

## Siguiente paso (sin coste)

1. Priorizar acciones de combate observadas en una partida; no exigir variantes extra cuando no aportan al personaje.
2. Abrir la ficha de la forma y su pack mediante `python herramientas/ver_pack.py "<pack>"`. Revisar poses, DPI/píxel, continuidad, transparencia, orientación, tamaño y anclaje antes de aprobar. No confundir un registro «asignada» con una secuencia visualmente validada.
3. Si hay material autorizado disponible, adaptar la selección con las herramientas existentes y revisar PNG/GIF; montar y probar solo tras la aprobación de Josemi. No mezclar packs.
4. Si no hay material, y se dispone de originales propios o con permiso de adaptación, realizar un piloto de máximo cinco intentos de Sprite Fusion; evaluar estabilidad del personaje, escala, paleta, fondo y continuidad. No abrir una tanda masiva hasta demostrar la calidad.
5. Investigar una alternativa local aprovechando la RTX 5080 para activos propios/autorizados. Evaluar calidad y coste real antes de comprometerse con otro servicio.
6. Revisar el saldo real con el MCP de Sprite Fusion si Josemi lo conecta; no gastar créditos de forma automática sin su visto bueno.

## Comprobaciones

`node herramientas/pruebas/test_produccion.cjs` valida datos reales, unicidad de tareas, presupuestos, evidencias y restricciones de cola. `node --check "03 - Dex/produccion.js"` comprueba sintaxis.
