# DragonBall Survivor

Juego de supervivencia (estilo PokéSurvivor / Vampire Survivors) con personajes de Dragon Ball en pixel art.
**Para jugar: doble clic en `index.html`** o en la web: https://josemidev1-code.github.io/DBSurvivor/ (GitHub Pages, se actualiza al subir a `main`).

## Montar poses y probar efectos de PixelFX

Con Python 3 y Pillow, desde la raíz del proyecto, indica los PNG o archivos de Piskel de una sola capa en el orden de reproducción. Puedes repetir entradas. Usa una carpeta de salida nueva.

```sh
python3 herramientas/montaje_piskel.py inicio.png carga.png disparo.png --fps 12 --impacto 3 --salida ensayo
```

Abre `ensayo/poses.piskel` en Piskel para editar las poses o `ensayo/ensayo.html` con doble clic para probar los efectos sin conexión. El primer fotograma es el 1. Pulsa en la escena para elegir el punto del efecto. Los PNG se alinean abajo y al centro sin cambiar de escala. El montaje usa una velocidad común. El botón de guardado exporta un JSON con el punto en píxeles desde la esquina superior izquierda de la pose. Es una referencia para integrar el efecto a mano. El juego no la carga automáticamente.

## Qué hay en la carpeta

Mapa visual: abre `ABREME - GUIA DEL PROYECTO.html` con doble clic.

```
DBSurvivor/
├─ index.html                       ▶ EL JUEGO (doble clic)
├─ ABREME - GUIA DEL PROYECTO.html   guía visual del proyecto
├─ README.md · AGENTS.md · CLAUDE.md
├─ 01 - Guía y documentación/       estado, bitácora, inventarios, créditos
│   └─ Histórico/                    documentos antiguos ya cumplidos
├─ 02 - Código del juego/           la programación del juego (se genera con las herramientas)
├─ 03 - Dex/                        la Dex (se genera con herramientas/generar_dex.py)
├─ 04 - Piskel/                     animaciones para editar en piskelapp.com
├─ sprites/                         packs de sprites originales (materia prima)
├─ ui/                              logo, esferas, Shenron y botones del menú
└─ herramientas/                    programas para montar animaciones, Dex y Piskel
```

`sprites/`, `ui/` y `herramientas/` conservan su nombre porque el juego y los programas los usan por dentro.
Cada carpeta principal tiene un `LEEME.md` que explica qué hay dentro.

| Documento | Para qué sirve |
|---|---|
| `01 - Guía y documentación/ESTADO_ACTUAL.md` | Resumen breve y relevo |
| `01 - Guía y documentación/BITACORA.md` | Diario: lo que pediste y lo que se hizo |
| `01 - Guía y documentación/Cambios propuestos por Josemi.md` | Tus ideas y cambios para el juego |
| `01 - Guía y documentación/INVENTARIO_ANIMACIONES.md` | Qué tiene animado cada forma (se regenera) |
| `01 - Guía y documentación/SPRITES_PENDIENTES.md` | Personajes sin sprites y packs por meter |
| `01 - Guía y documentación/CREDITOS_RECURSOS.md` | Autores de los recursos |
| `01 - Guía y documentación/TAREAS_CODEX.md` | Prioridades para la siguiente IA |
| `herramientas/GUIA_ANIMACIONES.md` | Cómo elegir y revisar animaciones |

## Cómo está ahora (12/12/2026)

Los 118 luchadores y sus 226 formas jugables usan el nuevo ritmo de vuelo, contacto, retirada y reacción al daño. Las diez formas del Goku principal cargan el Kamehameha desde la cadera. Hay 71 de 1.267 combinaciones de forma y técnica con animación específica. Las otras 1.196 usan animaciones compartidas por tipo de ataque.

Los ensayos permiten ver [el Kamehameha de Goku](ensayos/Kamehameha.mp4), [diez ataques con PixelFX](ensayos/Tecnicas.mp4) y [los movimientos de todo el plantel](ensayos/Plantel.mp4). Son reproducciones aisladas de las poses y los efectos del juego. Los ensayos de la Dex que aparecen a continuación corresponden a la tanda anterior.

Se han montado 32 secuencias de Goku, Vegeta, Gohan, Piccolo, Krilin, Trunks, Freezer y Cell en Piskel. En `03 - Dex/ensayos/Tecnicas.mp4` se ven cuatro ejemplos con PixelFX. El ensayo de Genkidama con el antebrazo articulado está fuera del juego.

El reproductor usa los tiempos de los sprites al desplazarse y recibir daño. En los proyectiles con varias poses de carga reserva la última para el lanzamiento. Para consultar las poses por forma y técnica, ejecuta `node herramientas/comprobar_ritmo.cjs --detalle`.

- **29 nov. (rama `codex/auditoria-spritefusion`, integrada en `main`):** auditoría de producción de animaciones desde la Dex, con 374 acciones sin asignar o quietas, revisión manual y presupuesto de 765 créditos de Sprite Fusion sin consumir. Ver `03 - Dex/produccion.html` y `01 - Guía y documentación/PLAN_ANIMACIONES_SPRITEFUSION.md`. No se tocó el motor ni los sprites.

- **27 nov. (rama `arreglos-bloque1`, ya en `main`):** revisión completa en `01 - Guía y documentación/REVISION_2026-11-27.md` (38 fallos, 13 decisiones para Josemi y hoja de ruta en 11 bloques). Bloque 1 hecho: la fusión ya no congela el juego, los mapas con un élite en el hueco del jefe se pueden ganar, el guardado ya no pierde datos al recargar, las bolas grandes estallan una vez, la tecla mantenida no acorta recargas ni elige cartas, y el cuerpo a cuerpo ya no da invulnerabilidad sin fin (provisional). Comprobaciones: 9 de 10 en verde; `comprobar_formas` espera la decisión sobre el deseo de transformación.

- La biblioteca `antigravity sprites/` y `Recursos pendientes/` se quitaron el 14 nov. 2026 (siguen en el historial de git).
- Actualización Codex: técnicas automáticas con recargas individuales, arenas emblemáticas, legados de jefe, combo ki/patada, más cofres y vegetación animada. Detalle, pruebas y límites en `01 - Guía y documentación/Histórico/CAMBIOS_COMBATE_2026-11-04.md`.
- Pendiente principal: revisar y seleccionar los ataques extra de cada pack; todavía no se ha hecho para todo el catálogo.

- **Control manual exclusivo de ataques por teclado numérico**: El jugador comienza cada partida con 2 ataques. Mediante las teclas 1, 2, 3... (o teclado numérico Numpad) o toque en el HUD, el jugador decide cuál ataque usar de forma exclusiva: SOLO se ejecuta el ataque activo elegido, sin disparos automáticos simultáneos del resto de técnicas. Al subir de nivel se desbloquean más ranuras y al derrotar jefes se pueden fusionar técnicas.
- **Fusión de técnicas al derrotar jefes**: Al vencer al jefe de mapa y abrir su cofre, se activa la opción estelar de fusionar dos ataques del jugador en una técnica legendaria superior con efectos expansivos y multiplicadores de daño.
- **Panel de subida de nivel cuadrado**: Interfaz de recompensas y nivel rediseñada en formato estrictamente cuadrado (aspect-ratio 1:1) con estética Dragon Ball, sin expandirse horizontalmente hacia los lados.
- **Plantel unificado ('vienen de una')**: Eliminadas las tarjetas redundantes sueltas (Goku GT, Goku UI, Goku Super, Vegeta Ego, Vegeta GT, etc.). Cada héroe aparece una sola vez con todas sus formas integradas y elegibles directamente (Goku con 10 transformaciones, Vegeta con 9, Gohan con 5, Trunks con 4).
- **Selección de personajes y transformaciones**: Foto de perfil fija en la cuadrícula del plantel y animación en movimiento dinámico al seleccionarlo. Se puede elegir cualquier transformación disponible para empezar a jugar directamente en esa forma con sus estadísticas y auras activas.
- **62 personajes jugables**, con sus formas, todos sacados de `sprites/` y revisados a ojo. Nadie encoge al transformarse.
- Nuevos de la sesión 7: Goku película Broly (4 formas), Vegeta Blue manga (2), Vegeta Dios de Broly (1),
  Black Time Breaker (3), Goku Black fanmade (4) y Goku alternativo (Místico, Ikari y Bestia). Las 17 formas tienen guardia, impulso, combo, patada, ki, aura, daño, muerte y retrato.
- Sesión 9: 31 técnicas nuevas (cada personaje tiene su lista propia), 12 eventos en partida, HUD y subida de nivel como
  PokéSurvivor, rayos y bolas de ki sacados de los packs, portadas de los mapas, y suelos, árboles y rocas reales
  (pack Ninja Adventure, CC0, generados con `herramientas/montar_escenarios.py` en `02 - Código del juego/escenarios_tiles.js`).
- 7 jugables más (Nappa, Ginyu, Jeice, Guldo, Uub, Mr. Satán, Androide 21) esperan en la rama
  `claude/quizzical-gates-9cf9c0`, sin fusionar todavía.
- **132 tipos de enemigo** con animaciones seleccionadas de sus propios personajes; además, la sombra del jugador (recuento del 27 nov., `comprobar_enemigos.cjs`).
- **11 tipos retirados temporalmente** por no tener secuencias completas revisadas (lista en `01 - Guía y documentación/SPRITES_PENDIENTES.md`).
  Los 24 mapas tienen cinco jefes en partida normal (2, 4, 6, 8 y 10 min) y casi todos dos más en infinito. En 12 huecos el jefe es un élite de refuerzo: desde el 27 nov. cuenta como jefe al caer, pero falta que Josemi elija qué jefe va en cada uno. Hay menos variedad de enemigos normales mientras se recuperan sus packs.
- Los enemigos con un único fotograma de vuelo flotan en guardia; durante la carga ya no se dibujan cuerpos por código.
- Logo del menú y esferas del dragón dibujados por ti.
- Senzu y radar con sprites de Legacy of Goku II; cápsulas de vitalidad (+25% vida), cápsulas de ki
  (técnica especial lista) y radar (atrae toda la experiencia), disponibles al romper cajas.
  El radar de Lady-Pixel aparece animado al atraer experiencia o detectar una esfera; créditos con enlaces y sin conexión.
- Ataques propios de la serie para cada villano (Death Ball, Esfera de Destrucción, Salto Temporal…), eventos aleatorios en partida (Reto de Kaio, meteoritos, Furia Saiyan…) y ficha animada de cada personaje.
- Jefes con daño corregido, vida sobre la cabeza de cada enemigo, bolas teledirigidas y panel de nivel azul (sesión 9).
- Gachapón de Shenron (con su sprite real), tienda, misiones, ranking, mejoras; todo desbloqueado de momento.
- El menú abre en menos de 1 segundo: los sprites se cargan al empezar la partida.
- Sesión 10, bloque 1: al moverse, ningún personaje lleva ya polvo ni chispas pegadas (21 formas arregladas al montar).
  Herramienta que propone los fotogramas de cada pack y localiza sus efectos (rayos, bolas, auras); como sus reglas
  solo aciertan un 25-35 %, la IA revisa todas las propuestas y el usuario solo lo que quede dudoso
  (ver «Proponer fotogramas» en `herramientas/GUIA_ANIMACIONES.md`). Pruebas: `python -m unittest discover -s herramientas/pruebas -t .`

- **2 nov. (ya en `main` y en GitHub):** tipos de enemigo (pegador, embestidor, tirador, élite) con
  avisos «!», roce por enemigo y tope de 6 balas; ajustes del cuerpo a cuerpo; noticias y enlace al rap de Porta en el
  menú; las transformaciones se despiertan con un deseo a Shenron (5 tickets × nº de forma). Detalle en
  `01 - Guía y documentación/00 - EMPIEZA AQUÍ - RELEVO CLAUDE.md`.

## Lo que falta (en este orden)

- Revisar en partida el contacto de los golpes y el origen de los rayos a izquierda y derecha. Completar las técnicas de las 196 formas que aún usan solo secuencias comunes.
- Revisar los 27 avisos de altura de vuelo y 10 de escala del catálogo completo con `python3 herramientas/medir_formas.py`. Algunas siluetas son horizontales o incluyen el aura.

**Pendiente pedido por Josemi (2 nov., 20:33):**
1. **Ataques personalizados para cada personaje**: hoy los nuevos usan las técnicas comunes de su familia (`FAMILIAS` en `herramientas/meter.py`); cada uno debe tener las suyas.
2. **Usar en partida las animaciones propias de cada personaje** (los ataques y efectos de su pack), no solo las poses comunes.
3. **Cuadrar los ataques estéticamente con las animaciones**: que el golpe, el ki y la técnica coincidan con el fotograma que se ve.


> **Prioridad actual (2 nov.):** los puntos de `01 - Guía y documentación/Cambios propuestos por Josemi.md` primero
> (selección con retrato fijo, estadísticas con colores, inventario de sprites, ataques fieles…) y después la
> jugabilidad (enemigos que vengan de primeras sin esperar, cuerpo a cuerpo útil solo en algunas situaciones, Kaioken
> que se consigue aguantando y sube todas las estadísticas). La lista de bloques de abajo es la anterior.


Plan acordado con el usuario en la sesión 10 (bloque 1 hecho; diseño en `01 - Guía y documentación/Histórico/Planes y diseños/superpowers/specs/`):

1. **Bloque 2 · Técnicas de la serie** con el efecto dibujado en su propio pack (150 de 162 packs traen rayos, bolas
   o auras sin usar; ninguno genérico).
2. **Bloque 3 · Más personajes jugables** con los 168 packs de `sprites/` que no se usan (incluye decidir la rama
   `claude/quizzical-gates-9cf9c0` con 7 personajes nuevos).
3. **Bloque 4 · Enemigos**: recuperar los 35 retirados (Burter, Recoome…) con ataques propios.
4. **Bloque 5 · Experiencia y HUD** nuevos (al usuario el HUD actual le parece horroroso).
5. **Bloque 6 · Mecánicas nuevas.**

Entre bloque y bloque, jugar una partida para comprobar que sigue siendo divertido. Sigue pendiente sustituir lo
dibujado por código (`01 - Guía y documentación/Histórico/PIXEL_ART_POR_CODIGO.md`).

Comprobación de personajes: `node herramientas/comprobar_personajes.cjs`. Para aplicar las reglas de fotogramas y muerte a las incorporaciones de esta sesión:
`node herramientas/comprobar_personajes.cjs gokubroly vegetamanga vegetabroly blacktime blackfan gokualt`.

Comprobación de enemigos sin navegador: `node herramientas/comprobar_enemigos.cjs`.
Ejecuta las tablas y el director del juego durante 16 minutos simulados en cada mapa, con dibujo y sonido simulados.
No sustituye jugar una partida: el navegador de pruebas no permitió abrir el archivo local en la sesión 6.

Objetos: `node herramientas/comprobar_objetos.cjs`. Para regenerar los recortes, imágenes incrustadas y créditos:
`python herramientas/montar_objetos.py` (Pillow). Las condiciones y fuentes están en `ui/objetos/fuentes.json`;
el GIF de Lady-Pixel se conserva íntegro. Falta revisar estos objetos en una partida real.

## Reglas

- Solo sprites de `sprites/`, nada dibujado por código. Lo que no tenga sprites buenos se quita y se apunta en `01 - Guía y documentación/SPRITES_PENDIENTES.md`.
- Al moverse, los personajes vuelan o se impulsan (no caminan).
- Todo tiene que funcionar con doble clic en `index.html`.

> 3 nov.: las estadísticas de selección usan verde para vida, azul para velocidad y rojo para ataque. Pendiente revisión visual; siguen pendientes el retrato y el personaje completo en selección.


### 6 de noviembre — Cápsulas de Bulma
El gachapón ahora presenta una máquina Hoi-Poi en pixel art con caída, rebote, humo y revelación animada. Los lotes de diez se pueden abrir individualmente o saltar a los resultados. El lote de cien presenta su recompensa destacada y el resumen.


### 6 de noviembre — Revisión de sprites en partida
Se corrigieron 125 selecciones en 91 formas, la continuidad de los combos y las secuencias de ataque de los enemigos. Se incorporaron Tora, Vegeta explorador HD, Vegeta SSJ2 HD, Kyabe clásico y Goku Black LSW. El catálogo incluye 307 formas. Véase `01 - Guía y documentación/Histórico/REVISION_SPRITES_2026-11-06.md` para pruebas, limpieza y material pendiente.


### 6 de noviembre — Correspondencia de técnicas y sprites
El motor conserva la postura al lanzar proyectiles y respeta los tiempos de los fotogramas; los combos esperan a terminar su preparación antes de causar daño. Se corrigieron selecciones en 24 formas, separando puños, patadas y espadas y añadiendo poses específicas por técnica. Piskel permite devolver secuencias reordenadas al juego y conserva las pausas del original. Guía: `herramientas/GUIA_ANIMACIONES.md`.

Pendiente: continuar la revisión visual del resto del catálogo, especialmente técnicas que todavía usan una pose de reserva. Las comprobaciones de carga de todo el plantel no sustituyen esa revisión.
