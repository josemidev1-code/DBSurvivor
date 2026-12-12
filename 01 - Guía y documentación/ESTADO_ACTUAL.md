# Estado actual — AnimeSurvivor

**12 dic. 2026 — Prioridad para la próxima sesión.** Josemi quiere partir de los sprites ULSW buenos que ya tiene. Revisar la pixelación y buscar buenas referencias de poses en internet. Generar solo los fotogramas que falten y compararlos con el original para conservar silueta, complexión, proporciones, paleta y contornos. Goku debe mantener su físico y cargar el Kamehameha detrás de la cadera. Piccolo marca el nivel de animación para todo el plantel. Trabajo en pausa hasta mañana.

**12 dic. 2026 — Plantel y Kamehameha.** Goku base usa el pack 044 y el retrato del 215. Las diez formas principales cargan desde atrás. El Makankosappo de Piccolo conserva sus poses y su efecto. Revisados también Vegeta de Yardrat, Glorio, Gohan del manga, Bardock alternativo SSJ, Goku Black alternativo, Whis y Ozaru. Las 226 formas jugables tienen mejoras comunes de ritmo y reacción. Se usan secuencias específicas en 71 de 1.267 combinaciones. Hay tres vídeos en `ensayos/`. Pasan 57 pruebas Python y 12 comprobaciones Node. Pendientes la revisión en partida y las secuencias específicas de las demás formas. Ver el desglose con `node herramientas/comprobar_ritmo.cjs --detalle`.

**12 dic. 2026 — Poses con sprites adjuntos.** Revisadas 32 secuencias en 12 formas de ocho luchadores. Hay 46 combinaciones con secuencia propia de 1.267. En `03 - Dex/ensayos` están el vídeo de PixelFX y la propuesta del brazo de Goku (aún fuera del juego). El Goku redibujado se descartó porque era más delgado.

**12 dic. 2026 — Montaje.** Disponible `herramientas/montaje_piskel.py` para ensayar secuencias PNG y Piskel con PixelFX. Uso en README. La exportación es independiente del juego.

**12 dic. 2026 (Codex, sobre studio-pass).** Revisión de tiempos y auditoría de poses. De 1.267 combinaciones de forma jugable y técnica, 25 utilizan una secuencia específica. Faltan las poses nuevas y la revisión visual en partida. Ejecutar `node herramientas/comprobar_ritmo.cjs --detalle` para ver personaje, forma, técnica, animación y número de fotogramas.

**4 dic. 2026 (Claude, en el Mac de Josemi, `~/Desktop/DBSurvivor`):** Josemi respondió las 13 preguntas de `REVISION_2026-11-27.md` §6.2 (lista completa en la entrada del 4 dic. de `BITACORA.md`). Lo más importante: **se empieza solo con Goku** y se trabajan sus animaciones; el resto del plantel se desbloquea poco a poco. 4 ranuras con recargas cortas, cuerpo a cuerpo fuerte contra élites y jefes, fusión como técnica combinada, transformación a nivel 20 y 40 (30 si solo hay una forma), partidas de 15 min con 5 jefes, dificultades bloqueadas, mejoras con techo. Nombres: «Sala de entrenamiento», «Cápsulas de Bulma», «Shenron». Pendiente: maquetas del HUD (ahora), propuesta de jefes para los 12 huecos con élite y opciones de música libre. Aún no se ha tocado el código.

**29 nov. 2026 (Codex, rama `codex/auditoria-spritefusion`, integrada en `main`):** panel de producción en `03 - Dex/produccion.html`, enlazado desde la Dex. Presupuesto de Josemi: 765 créditos (51 intentos, 5 pruebas + 36 producción + 10 reintentos), sin gastar nada. Datos de la Dex del 15 nov.: 224 formas, 2.912 acciones; 236 faltan y 138 constan quietas, sin verificar visualmente. El panel exige revisión documentada y recursos autorizados antes de encolar una generación, permite filtros, cola y copia JSON. Ver `PLAN_ANIMACIONES_SPRITEFUSION.md`. Prueba de lógica Node y comprobaciones de HTML correctas; navegador local no disponible, pendiente prueba visual. No se modificó el juego ni se accedió a Sprite Fusion. Siguiente: revisar los packs autorizados con mayor impacto, recuperar secuencias y validar un piloto de hasta 5 intentos con Josemi.

**27 nov. 2026 (Claude, rama `arreglos-bloque1`, fusionada en `main` y publicada el 28 nov. a petición de Josemi):** revisión completa en `REVISION_2026-11-27.md` y Bloque 1 hecho (fusión sin congelar, mapas con élite en el hueco del jefe ganables, guardado completo, bolas grandes, teclado y protección del cuerpo a cuerpo provisional). `script.js?v=195`. Comprobaciones: 9 de 10 en verde (`comprobar_formas` espera la decisión sobre el deseo de transformación). Siguiente: que Josemi juegue y responda las 13 preguntas de la sección 6.2 de la revisión; después, Bloque 2 (limpiar lo que promete y no hace).

**15 nov. 2026 (sesión 21 — Assets, Esferas del Dragón, Objetos y FX en Pixel Art):** Incorporación de 43 nuevos archivos en `05 - Sprites nuevos encontrados/04_Assets_y_Objetos/` clasificados en 4 categorías: Esferas del Dragón maestras y recortadas transparentes (184px, 32px y 24px), Shenron invocación pixel art, Radar del Dragón animado (50 frames), Nube Kinton SWL completa, Semillas Senzu, Scouters, mega hoja de ataques LSW (4050x3400), auras de todas las fases, proyectiles de ki, cráteres de suelo y HUD en pixel art puro sin pérdidas. Catálogo completo en `INDICE_SPRITES_NUEVOS.md` y créditos en `CREDITOS_RECURSOS.md`.

**16 nov. 2026 (limpieza):** carpetas ordenadas: `03 - Dex/` y `04 - Piskel/` (antes `dex/` y `piskel_animaciones/`), documentos antiguos en `01 - Guía y documentación/Histórico/`, `herramientas/_revisar/` fuera de git (se regenera). Mapa visual en `ABREME - GUIA DEL PROYECTO.html`.

**14 nov. 2026 (DB Dex):** nueva `03 - Dex/index.html` al estilo de PMD Sprite Collab: cada personaje con sus animaciones en movimiento, su estado (animada, 1 fotograma o falta) y filtros para saber qué animar con Piskel. Trae estadísticas del juego y datos de dragonball-api.com; lo que no tiene la API, inventado como en el anime. API estática en `03 - Dex/api/v1/`. Se regenera con `python herramientas/generar_dex.py`.

**13 nov. 2026 (título y PokéSurvivor):** título nuevo en pixel art (DRAGON BALL con la esfera en la O y SURVIVOR debajo; `herramientas/generar_titulo.py` → `ui/titulo.png`). Botón «Cambiar opciones (R)» al subir de nivel (1 por partida + mejora «Consejo de Kaio»). Pantalla final con récord, casillas, maestría y botón Mejoras. **Estilo nuevo:** logo sacado de la foto (solo DRAGON BALL; SURVIVOR con la letra de DAIMA, versión C elegida por Josemi el 14 nov.), inicio con el mapa de fondo, marcos pixel art de 9 trozos en ventanas y HUD e iconos propios del menú (`herramientas/generar_interfaz.py` → `interfaz.css`). Escape vuelve a pausar. Pendiente de que Josemi lo valore. Ver la bitácora.

**11 nov. 2026 (Kamehameha con PixelFX):** el Kamehameha y sus variantes usan el efecto propio `herramientas/efectos_pixelfx/fx/kamehameha.js` (carga, rayo estable e impacto). Aprobado por Josemi. Transformación con pixelfx al estilo de la serie (`fx/transformacion.js`), sin aura permanente. Galick Gun, Final Flash, Masenko (ahora rayo) y Makankosappo con su estilo propio; el resto de rayos del jugador, el Kienzan, el Taiyoken los impactos cuerpo a cuerpo (golpe final con parada corta), la recogida de objetos, la columna de luz de las esferas, la subida de nivel el clima de los escenarios (`CLIMA`) y los rayos, muertes y llegadas de enemigos y jefes, también con pixelfx. Pendiente de que Josemi lo valore. Ver la bitácora.



Actualizado: 5 de noviembre de 2026.



## Últimas novedades implementadas (Sesión 20 - Antigravity)
1. **Recopilación y catálogo exhaustivo de 45 hojas completas en estilo LSW / ULSW**:
   - Cumpliendo la regla del usuario: sprites en pixel art pequeño (~32 a 55 px de altura) con la estética nativa de Dragon Ball Legendary Super Warriors, descartando estilos grandes (Mugen/Extreme Butoden).
   - Enfoque en hojas con **recuadro de retrato (pixel art de la cara)** en cabecera y el conjunto completo de movimientos abajo (guardia, impulso/vuelo/dash, combos de combate, patadas, proyectiles ki, daño y muerte).
   - Organización en una carpeta independiente: `05 - Sprites nuevos encontrados/` (14.3 MB en total) para no mezclar con las carpetas actuales:
     - `01_Hojas_Completas_Con_Retrato/` (21 hojas maestras con portrait y movimientos completos de Cooler, Freezer 2, Super Janemba, Uub, Vegeta Ultra Ego/Xeno, Goku Kaioken/Dañado/Ultimate, Gogeta SSJ, Black SSJ, Cabba SSJ2, Caulifla, Kefla, Majuub, Tenshinhan, Videl...).
     - `02_Personajes_Faltantes_del_Anime/` (16 hojas de personajes retirados o pendientes: Zarbon, Babidi, Dr. Gero / A20, Burter, Recoome, Pui Pui, Yamu, Tao Pai Pai, Toppo, Rey Vegeta, Omega Shenron, Bojack, Magetta, Lord Slug, Meca Freezer, Nail).
     - `03_Nuevas_Formas_y_Mejoras/` (8 hojas de expansiones: Goku Daima SSJ4, Vegeta Daima SSJ3, Shallot SSB, Future Gohan a un brazo, Krilin Niño clásico, Granolah Full Power, Gamma 1 y 2, Glorio Daima).
   - Catálogo completo con tabla descriptiva en `05 - Sprites nuevos encontrados/INDICE_SPRITES_NUEVOS.md`.

## Novedades anteriores (Sesión 19 - Antigravity)
1. **Accesibilidad total de menús para niños de 5 años y navegación intuitiva**:
   - **Barra universal de navegación superior (`.menuTopBar`)**: Implementada en todos los 10 menús y modales del juego (`#roster`, `#shop`, `#rank`, `#settings`, `#mine`, `#gacha`, `#forge`, `#train`, `#credits`, `#maps`). Cuenta con un botón grande, táctil y evidente `◀ VOLVER` a la izquierda, título nítido en el centro y botón de cierre `✕` en rojo de alto contraste a la derecha. La barra es fija (`position: sticky`), garantizando que aunque haya scroll siempre esté visible y al alcance de un clic o toque con el dedo.
   - **Salida universal por teclado (`Escape` y `Backspace`)**: Cualquier modal o menú abierto se cierra de inmediato regresando al menú principal sin posibilidad de atascarse o perderse.
   - **Botón de jugar pulsante estilo PokéSurvivor**: Botón principal del Hub con la Nube Kinton dorada (`¡A LUCHAR! / JUGAR`), tamaño aumentado y halo de luz vibrante para atracción visual inmediata.
2. **Integración completa de Pixel Arts de Dragon Ball en menús y mejoras**:
   - **Menú Principal (Hub)**: Sustitución de iconos genéricos o emojis por pixel arts oficiales cargados desde `OBJ_IMG`: Nube Kinton (`kinton`), Scouter (`scouter`), Pesas de Kaio (`pesas`), Cápsula Hoi-Poi (`capsulacorp`), Esfera de 4 estrellas (`esfera4`), Radar del Dragón (`radar`), Bastón Nyoibo (`bastongoku`) y Scouter Rojo (`scouterRojo`).
   - **Mejoras permanentes (`drawTrain`)**: Las 10 mejoras de entrenamiento ahora muestran sus sprites de Dragon Ball a 36x36px: Pesas de Kaio (Daño), Cápsula Médica (Salud), Armadura Saiyan (Defensa), Nube Kinton (Velocidad), Cápsula de Ki (Recarga), Radar del Dragón (Atracción), Bolsa de Senzus (Regeneración), Cápsula Dorada (Sabiduría/XP), Corporación Cápsula (Fortuna/Zeni) y Esfera de 4 estrellas (Poder Crítico).
   - **Tienda Hoi-Poi (`drawShop`)**: Iconos de Cápsulas Hoi-Poi (`capsulacorp`), Cápsulas Doradas (`capsulaDorada`) y Esferas (`esfera7`) para adquisición de tickets de deseo.
3. **Cinemática de Shenron limpia y deseos exclusivos de personajes**:
   - **Shenron como protagonista exclusivo**: Se eliminaron elementos recargados (nubes de tormenta, bolas giratorias y destellos cegadores). Ahora se muestra únicamente la silueta imponente de Shenron flotando sobre un cielo nocturno estrellado con sus ojos carmesí iluminados.
   - **Deseos centrados 100% en personajes**: Eliminada cualquier recompensa de monedas Zeni del dragón sagrado. Shenron ahora otorga recompensas directas de guerreros: Desbloqueo de nuevo personaje, Despertar de atributos (+8%), Maestría de combate o Tickets sagrados de deseos.
4. **Caché actualizada**: `script.js?v=155` y `style.css?v=83`.

## Novedades anteriores (Sesión 18 - Antigravity)

1. **Rediseño integral de HUD, pixel art de mejoras y menú de subida de nivel estilo PokéSurvivor**:

   - **Sustitución de todas las mejoras pasivas (`CARDS`) por sprites oficiales en pixel art auténtico**: Eliminados por completo los dibujos procedimentales rudimentarios con `px()` y `pball()` (corazón de 8 bits, cubo rojo plano, reloj azul). Ahora cada mejora tiene un sprite oficial de 32x32 de Dragon Ball:

     - `power` («Entrenamiento»): Pesas pesadas de combate de Kaio (`pesas`).

     - `hp` («Gravedad x100»): Cápsula médica Hoi-Poi de salud vital (`capsulaVida`).

     - `armor` («Armadura Saiyan»): Pechera oficial Saiyan de Vegeta (`armaduraSaiyan`).

     - `speed` («Sin pesas»): Nube Kinton mágica voladora (`kinton`).

     - `cd` («Control del Ki»): Cápsula azul de ki concentrado (`capsulaKi`).

     - `magnet` («Rastreador»): Scouter de rastreo de combate (`scouter`).

     - `regen` («Semillas Senzu»): Bolsa de alubias de Karin (`senzuBolsa`).

     - `xp` («Sabiduría de Kaio»): Cápsula dorada legendaria (`capsulaDorada`).

     - `crit` («Espíritu Saiyan»): Destello de impacto Super Saiyan dorado/rojo (`crit`).

     - `knockback` («Kiai de Choque»): Ondas de choque sónicas concéntricas (`knockback`).

     - `zenkai` («Poder Zenkai»): Llama Kaio-ken / Zenkai ardiente saiyan (`zenkai`).

     - `area` («Concentración»): Cúpula esférica de barrera de energía dorada (`area`).

     - `aura_burst` («Aura Destructora»): Llamas de aura Super Saiyan viva con relámpagos (`aura_burst`).

   - **Iconos de técnicas de combate (`MV`) a resolución nativa 32x32**: Ataques físicos y cuerpo a cuerpo (`punch`, `kick`, `lariat`, etc.) renderizados con el guantelete Saiyan de impacto y chispas (`melee`), espadas con la espada mágica Z de Trunks (`sword`), y ondas de energía con núcleos blancos radiantes y auras de plasma.

   - **Rediseño del modal de subir de nivel (`#levelup` y `.up`)**: Cuadro ergonómico y equilibrado, casillas cuadradas (44x44px) con sprites de 32x32 pixel-perfect, píldoras de tipo estilizadas con esquinas redondeadas (`NUEVA TÉCNICA`, `NIVEL X`, `EVOLUCIÓN`, `FUSIÓN`, `CURA TOTAL`), tipografía retro jerárquica y tecla de atajo cuadrada.

   - **HUD en partida limpio y despejado**: Retiradas las dos filas de iconos flotantes de técnicas y cartas pasivas que saturaban la pantalla superior izquierda (las pasivas se consultan organizadamente en la pausa). Barra de vida esbelta estilo PokéSurvivor (nombre y nivel integrados, barra de HP esmeralda/ámbar/roja con brillo y barra de EXP dorada). Arriba centro con tiempo, 7 esferas sutiles y K.O. Abajo centro con el dock de ranuras de ataque estilizado.

   - **Caché actualizada**: `script.js?v=154` y `style.css?v=82`.



## Novedades anteriores (Sesión 17 - Antigravity)

1. **Control manual exclusivo de ataques por teclado numérico para todos los personajes**:

   - **Disparo exclusivo por ranura**: Eliminado el bucle de fallback automático de `sigUpdate` que disparaba técnicas secundarias al entrar en cooldown la seleccionada.

   - **Desactivado el disparo simultáneo automático en `updateMoves`**: Restringido exclusivamente a pasivas orbitales de soporte continuo (`orbs`).

   - **Control reactivo por teclado numérico (`1` a `6`)**: Captura universal para teclas superiores (`Digit1`..`Digit6`), teclado numérico (`Numpad1`..`Numpad6`) y `e.key`.



## Novedades anteriores (Sesión 15 - Antigravity)

1. **Rediseño y tipografía legible del panel de subida de nivel (`#levelup`)**:

   - Eliminadas las fuentes microscópicas (7px, 7.5px y 8px) que volvían el texto casi ilegible.

   - **Título `#levelup h2` / `#luTitle`**: aumentado a **16px** en `Press Start 2P` con sombra épica naranja/negra.

   - **Subtítulo `.lusub` y `<kbd>`**: aumentados a **10px** con teclas doradas nítidas.

   - **Nombres de técnica / reliquia (`.up .nm`)**: aumentados a **12px** en negrita con sombra y contraste total.

   - **Etiqueta de nivel (`.up .lv`)**: aumentada a **9px** con borde dorado y fondo naranja intenso.

   - **Descripción de la técnica (`.up .ds`)**: aumentada a **16px** usando la tipografía retro arcade `VT323` en tono dorado suave (`#fef3c7`), logrando lectura cómoda e instantánea.

   - **Teclas de acceso rápido (`.up .key`)**: aumentadas a **12px** en recuadro dorado de 30×30 px.

   - **Iconos (`.up canvas`)**: aumentados a **48×48 px** con marco dorado pulido.

   - **Cuadro contenedor (`#levelup .lupanel`)**: ajustado a `width: min(520px, 94vw); min-height: min(480px, 90vh); aspect-ratio: 1 / 1.05;` con padding de 18px 20px, llenando el espacio armónicamente sin vacíos ni apretujones.



## Novedades anteriores (Sesión 14 - Antigravity)

1. **Rediseño estético y limpieza del fondo de la pantalla de inicio**:

   - Eliminado el desfile desordenado de personajes y sus sombras rectangulares oscuras (`drawTitleDemo`), que ensuciaban la hierba y entorpecían la visión del menú.

   - Sustituido por una presentación limpia, cinematográfica y elegante con viñeta suave y partículas doradas de ki.



## Novedades anteriores (Sesión 13 - Antigravity)

1. **Colección de Sprites Pixel Art de Objetos de Dragon Ball**:

   - Integrados 11 objetos y reliquias en pixel art auténtico (eliminando los dibujos por código): Nube Kinton, Bastón Nyoibo, Scouter verde y rojo, Bolsa de Senzu, Pesas Kaio, Vasija Mafuba, Cápsulas Hoi-Poi (azul, dorada y roja), y Armadura Saiyan.

2. **Animación y Cinemática Épica de Shenron (Supersonic Warriors 2 - NDS)**:

   - Sprites oficiales de Shenron de Nintendo DS (128×127 px), pose rugiendo (80×128 px), nubes oscuras de tormenta y relámpagos dorados.

   - Cinemática de deseos del Gachapón (`wish`) totalmente renovada con ojos carmesí brillantes y lluvia de confeti de estrellas.

3. **Recordatorio especial de lanzamiento — Escuadrón Ginyu**:

   - Comprometido e inmortalizado en `CREDITOS_RECURSOS.md` y `BITACORA.md`: al publicar el juego, todas las IAs del desarrollo colaborativo (Claude, Codex, Antigravity...) serán homenajeadas y caracterizadas como el mítico **Escuadrón Ginyu (Tokusentai!)** en pose heroica especial.



## Proyecto y reglas

- Juego de supervivencia Dragon Ball para navegador. Debe funcionar abriendo `index.html` con doble clic (sin servidores ni fetch runtime).

- Personajes y enemigos: usar sprites de `sprites/`, no dibujarlos por código. Revisar animaciones visualmente; anotar recursos pendientes en `01 - Guía y documentación/SPRITES_PENDIENTES.md`.

- Lee `AGENTS.md` para las reglas completas. Todo en español para el usuario.



## 6 nov. — El invento de Bulma
- Gachapón con máquina Hoi-Poi pixel art, cápsula que cae y rebota, humo y revelación del guerrero con su ataque/guardia. Apertura x1/x10, resumen de x100, salto, Escape, foco contenido y preferencia de movimiento reducido.
- Recompensas guardadas al tirar una sola vez. Pruebas navegador x1/x10/gratis, persistencia y saldo correctos. script.js?v=157, style.css?v=84. GitHub Pages no verificado en esta sesión.
- Revisión visual del gachapón: nuevo laboratorio y cápsula raster en ui/gacha, humo y trayectoria mejorados, personaje mayor sobre plataforma. script.js?v=158. Prueba visual correcta en móvil, sin errores de consola.


## 6 nov. — Auditoría e integración de sprites
- 125 selecciones corregidas en 91 formas. Combos continuos y enemigos con secuencias de ataque. Cinco incorporaciones desde packs locales completos.
- 307 formas montadas, índice sin rutas faltantes. Catálogo y pruebas de navegador sin errores de carga de sprites. Detalle y límites en Histórico/REVISION_SPRITES_2026-11-06.md.
- Siete archivos vacíos sin extensión apartados con manifest recuperable. Créditos y fotogramas duplicados conservados para mantener procedencia e índices.
- script.js?v=160, animaciones_juego.js?v=112. Guardado local, publicación pendiente.


## 6 nov. — Rediseño de HUD, interfaz y mejoras
- Sistema visual común (azul marino, naranja y dorado) en HUD, subida de nivel, pausa, Sala de entrenamiento, menú principal, barras de menú y pantalla final. Pendiente de la valoración de Josemi.
- Corregido VOLVER/X en los menús que quedaban abiertos. Iconos de objetos erróneos redibujados con `herramientas/generar_iconos_objetos.py`.
- Cuatro comprobaciones (`enemigos`, `formas`, `objetos`, `rotacion`) ya fallaban antes de este trabajo y siguen pendientes.
- script.js?v=167, style.css?v=90, ui_imagenes.js?v=67.


## 6 nov. — Resto de menús
- Josemi aprobó el estilo de la interfaz. Tienda, Ranking, Elige escenario, Cápsulas y Ajustes ya lo siguen. Personajes conserva las ventanas azules por decisión suya.
- script.js?v=170, style.css?v=91.


## 6 nov. — Enemigos que vienen a por ti
- Sprint de llegada y sin paradas; los tiradores ya no huyen. Primer contacto a los 2,7-5,5 s (antes 7,5-11,5 s). Pendiente de que Josemi lo valore jugando. Sustituye la decisión del 2 nov. de tiradores a distancia y avisos que paran.
- script.js?v=172.

## 6 nov. — Auditoría de sprites y primera tanda de ataques

- Auditoría en `AUDITORIA_ANIMACIONES.md` (`python herramientas/auditar_animaciones.py`): 93 carpetas con personajes sin usar, 17 % de imágenes usadas en los packs montados, 173 de 273 formas jugables sin ataques extra.
- Montados 31 ataques en 10 formas (`zz_tanda_ataques_2026_11_06.json`). El combo ya no lo pisa el disparo automático. Exportador a Piskel corregido. Falta el camino de vuelta de Piskel al juego.

## 6 nov. — Tanda 2 de ataques

- 41 animaciones más en Nappa, Ginyu, A16, A17, Turles, Zamasu, Toppo, Moro, Janemba y Frost (`zz_tanda_ataques_2_2026_11_06.json`). Quedan 163 de 273 formas jugables sin ataques extra. Tanda 3 propuesta en la bitácora.

## 6 nov. — Tanda 3 de ataques

- 48 animaciones más en 10 formas (`zz_tanda_ataques_3_2026_11_06.json`). Quedan 153 de 273 formas jugables sin ataques extra. Tanda 4 propuesta en la bitácora.

## 6 nov. — Tanda 4 de ataques

- 46 animaciones más en 10 formas (`zz_tanda_ataques_4_2026_11_06.json`). Quedan 143 de 273 formas jugables sin ataques extra. Corregida la pantalla congelada al transformarse en formas de aura plateada. Tanda 5 propuesta en la bitácora.

## 6 nov. — Tanda 5 de ataques

- 50 animaciones más en 10 formas (`zz_tanda_ataques_5_2026_11_06.json`). Quedan 133 de 273 formas jugables sin ataques extra. Tanda 6 propuesta en la bitácora.

## 6 nov. — Tanda 6 de ataques

- 45 animaciones más en 10 formas (`zz_tanda_ataques_6_2026_11_06.json`). Quedan 123 de 273 formas jugables sin ataques extra.

## 6 nov. — Tanda 7 de ataques

- 47 animaciones más en 10 formas (`zz_tanda_ataques_7_2026_11_06.json`). Quedan 113 de 273 formas jugables sin ataques extra.

## 6 nov. — Tanda 8 de ataques

- 45 animaciones más en 10 formas (`zz_tanda_ataques_8_2026_11_06.json`). Quedan 103 de 273 formas jugables sin ataques extra. Tanda 9 propuesta en la bitácora.

## 6 nov. — Tandas de ataques paradas

- Tanda 9 cerrada (`zz_tanda_ataques_9_2026_11_06.json`). Total: 399 animaciones nuevas en nueve tandas. Quedan 93 de 273 formas jugables sin ataques extra. **Josemi pidió parar aquí:** no seguir con más tandas hasta que juegue y lo valore.


## 6 nov. — Coherencia de las técnicas (Codex)
- Motor común para todo el plantel: preparación y lanzamiento conservan su acción; discos/bombas muestran lanzamiento; explosiones usan poder; tiempos de fotogramas e inicio del daño del combo sincronizados. Una espada no vuelve al primer fotograma al impactar.
- Correcciones de selecciones en 24 formas (17 IDs). Técnicas propias mediante `tecnica_ID`: Kamehameha, Genkidama, Masenko, Kienzan, Taiyoken, Kikoho, Dodonpa, Galick, Big Bang, Final Flash, Chocolate, Makankosappo, rayos oculares y ataques de espada de Janemba. `Origen` alinea proyectiles con manos, dedos, ojos o antena.
- Piskel tiene importación de vuelta al juego, con manifiesto del pack y validación de sprites originales. La exportación conserva los tiempos mediante repetición de fotogramas. Las carpetas históricas se conservan; la selección activa está en los JSON y en el LEEME regenerado.
- Navegador: 270 formas visibles y 1.522 combinaciones forma/técnica cargadas; 13 técnicas específicas probadas en preparación/lanzamiento. No equivale a una revisión visual completa de todas las formas. Siguen pendientes selecciones propias en el resto de técnicas que usan reservas.
- La comprobación de línea base Python ya fallaba: antes y después hay 1 forma con sueltos, 33 agachadas y 10 desiguales (el test antiguo espera 0/16/4). No se cambian esas expectativas para ocultarlo. La suite general se interrumpió durante el recálculo de cachés, después de verificar por separado las pruebas pertinentes.
- Versiones: script.js?v=177 y animaciones_juego.js?v=123. Publicación en GitHub Pages pendiente de verificar al cierre de sesión.


## 11 nov. — Plantel ordenado, selección y móvil (Claude)
- Selección: la ficha solo cambia al pulsar/tocar (pasar el ratón ya no cambia el personaje). Doble toque = jugar.
- Plantel de 169 a 117 sin repetidos: 37 versiones ocultas en `DUPLICADOS_ROSTER` (sprites conservados) y fanmade unidos como formas en GOKU FANMADE (13), GOKU BLACK FANMADE (7) y VEGETA XENO (2). Goku Yardrat y Kyabe con dos formas. Técnicas propias para 16 versiones que copiaban listas.
- Móvil: botones de 44 px, ficha compacta, menú en horizontal, barra de ataques más pequeña. Kame House ya no tapa al jugador al empezar.
- Tanda 10 de ataques empezada (2 formas). Quedan 68 formas visibles sin ataques extra.
- script.js?v=181, style.css?v=93, animaciones_juego.js?v=124.
