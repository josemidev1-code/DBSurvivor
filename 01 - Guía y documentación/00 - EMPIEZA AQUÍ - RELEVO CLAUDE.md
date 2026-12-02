# Empieza aquí — Relevo para Claude

## >>> SIGUIENTE SESIÓN (dejado el 2 dic. 2026): TRABAJAR A GOKU <<<

**Qué quiere Josemi ahora:** trabajar los personajes uno a uno, empezando por **Goku**: elegir de qué hoja de sprites sale cada transformación, y con qué fotogramas se hace cada movimiento y ataque, para que en el juego quede bien. Después, igual con el resto, y los mapas uno a uno empezando por Kame House. Conservar todos los personajes. Más adelante: más variedad de enemigos, subir de nivel demasiado fácil, mejoras genéricas y supervivencia imposible al final.

**Dónde está el trabajo**
- Rama `claude/awesome-mendel-v0i8ia` (aún **no** está en `main`). Si la sesión empieza en otra rama, trae esa: `git fetch origin claude/awesome-mendel-v0i8ia`.
- **Dex web con guardado** (la usa Josemi para elegir): https://claude.ai/artifact/USnYUW5MA85vz1BWsv9q5h. Se actualiza publicando en ese `url`. Lee sus elecciones con la herramienta ArtifactData (`url` de arriba):
  - colección `hojas`, documento `<pj>_<nnn>` (p. ej. `goku_026`) = `{voto: gusta|nogusta|eliminar, forma: 'f0'…|'nueva'|'movs', nota, sel: {marca: [índices de fotograma en orden]}}`.
  - colección `peticiones`, documento `<pj>` = `{texto}`.
  - Las marcas son las animaciones de la Dex (Guardia, Moverse, Puñetazos, Patadas, Ki, Poder/aura, Daño, Muerte, Combo 2, Combo 3, Patada 2, Rayo, Brazos arriba), más Embestida, Retrato, Pose inicial y `Técnica: <nombre>`.
- **Código de fotograma** que ve Josemi: fila-letra + columna (a1, a2… b1…) según la rejilla de cada hoja (`cols` en `03 - Dex/hojas.js`). Índice = fila×cols + (columna−1). El índice es el mismo que usan `herramientas/animaciones/*.json` (orden natural de los PNG del pack, `montar_animaciones.frames_del_pack`).
- **Hojas por personaje:** `python herramientas/hojas_personajes.py goku vegeta gohan piccolo krilin` → `03 - Dex/hojas.js` (en git) y `03 - Dex/hojas/` (rejillas PNG, **fuera de git**: regenéralas, unos 10 min). Nombre legible y número por personaje (`GOKU #27`). Goku: 91 hojas.
- **GIF de técnicas y transformaciones** del juego real: `python -m http.server 8765` + `node herramientas/grabar_gifs_dex.cjs <ids>` + `python herramientas/generar_gifs_dex.py`.
- **Montar la Dex web:** `python herramientas/dex_web.py <carpeta>` y publicar `index.html` con `files` (mapa en `<carpeta>/../dex_files.json`) y `root`.

**Goku hoy en el juego** (`HDEF.goku.forms`): BASE (pack 215, DBS Broly, = GOKU #27), SUPER SAIYAN (220), SUPER SAIYAN 2 (055), SUPER SAIYAN 3 (147), SSJ BLUE (141). Las formas 5-9 (UI SEÑAL, UI DOMINADO, SSJ4 GT, KAIOKEN, SSJ DIOS) se copian de otros Goku (`ah.goku[5]=…` en `script.js`, cerca de la línea 7670) y **solo se alcanzan con el deseo de Shenron, que está roto**: en partida normal no se ven (FORM_LV = 0/10/20/30/40).

**Ya decidido por Josemi**
- Goku empieza la partida en Kame House con la **pose del bastón Nyoibo: GOKU #27 · e11** (índice 66 del pack 215). Ya marcado en la Dex web. **Falta meterlo en el juego.**
- Las hojas marcadas «eliminar» no se borran sin su confirmación.
- Prefiere decidir él: enséñale opciones. Para que las formas queden coherentes, conviene usar hojas del mismo autor o estilo (Andrés Gamen es el más numeroso).

**Primer paso:** lee las elecciones de Goku en la Dex web (`hojas` con `pj == goku` y `peticiones/goku`), resume a Josemi lo que ha marcado y lo que falta, y pásalo a `herramientas/animaciones/*.json` (regenera con las herramientas de `herramientas/GUIA_ANIMACIONES.md`). Revisa visualmente y graba GIF nuevos para que lo valore.

---

## Relevo anterior (28 nov. 2026)

**Objetivo de Josemi:** «quiero hacer como PokéSurvivor pero de Dragon Ball» y «vamos a mejorar el juego al máximo». Coge de PokéSurvivor las mecánicas y lo que lo hace divertido, no su aspecto ni su código: menús y HUD con estilo propio de Dragon Ball.

**Dónde está todo**
- Copia de trabajo: `C:\Users\josem\Desktop\dbsurvivor` (PC de Josemi, usuario `josem`). Repositorio `josemidev1-code/DBSurvivor`, rama `main`. La web (GitHub Pages) se actualiza sola al subir a `main`: https://josemidev1-code.github.io/DBSurvivor/
- Josemi aprueba subir a `main` directamente («Pásala ya a main», 28 nov.). Aun así, trabaja en una rama por bloque y pregúntale antes de fusionar.
- Identidad de git en este repositorio: `Claude <noreply@anthropic.com>` (ya configurada en local).

**Lee, por este orden**
1. `REVISION_2026-11-27.md`, en esta carpeta: estado de todo el juego, 38 fallos, comparación con PokéSurvivor y hoja de ruta en 11 bloques. Lo más importante son las secciones 4, 5, 6.2 (preguntas) y 6.5 (bloques).
2. `REFERENCIA_POKESURVIVOR.md`, en esta carpeta: cómo funciona PokéSurvivor sistema por sistema, con números e ideas adaptables. Es solo inspiración.
3. La última entrada de `BITACORA.md` (27 nov.): qué se hizo en el Bloque 1 y qué quedó pendiente.

**Hecho el 27-28 nov. (Bloque 1, ya en `main`, `script.js?v=195`)**
- Fusión sin congelar: copia de técnicas por partida (`P.sigs`, `baseSigs`, `sigList`) y técnica fusionada sacada de la real con +70 % de daño (`fusionMove`). Ya no se ofrecen cartas del sistema antiguo de armas, salvo las esferas en órbita. `openLevelUp` descarta una carta que falle.
- `kill()`: quien ocupa el hueco del jefe cuenta como jefe al caer, así que los mapas con un élite de refuerzo ya se pueden ganar.
- `loadSave` conserva todos los campos guardados.
- Bolas grandes: estallan una vez. Teclado: sin repetición de tecla y bloqueo de 300 ms en la subida de nivel.
- Cuerpo a cuerpo **provisional**: la protección del combo dura como mucho la mitad de la recarga real.
- Comprobaciones: 9 de 10 en verde, más una nueva (`comprobar_guardado_fusion.cjs`). `comprobar_formas` falla a propósito hasta que Josemi decida sobre las transformaciones.

**Primer paso de la nueva sesión**
1. Pregúntale a Josemi cómo le fue al jugar, sobre todo el cuerpo a cuerpo.
2. Hazle las 13 preguntas de `REVISION_2026-11-27.md` §6.2, de pocas en pocas y con opciones para elegir:
   1. ranuras (reserva automática, 4 ranuras o Q/E);
   2. cuerpo a cuerpo;
   3. fusión;
   4. formas y deseo de Shenron;
   5. plantel y gachapón;
   6. dificultades;
   7. duración de la partida;
   8. maqueta del HUD;
   9. retrato de la selección;
   10. nombres;
   11. techo de las mejoras;
   12. jefe para cada uno de los 12 huecos con élite (lista en la salida de `comprobar_enemigos.cjs`);
   13. música e iconos.
3. Empieza el **Bloque 2 · Limpiar la fachada** (§6.5): reliquias que no hacen lo que dicen, cápsula roja sin efecto, cápsula dorada que cuenta el zeni dos veces, textos de desbloqueo falsos, Escape en los menús, aviso del regalo diario, y fallos pequeños de eventos y enemigos. Son cambios pequeños, cada uno con su prueba. Lo que dependa de una respuesta de Josemi espera a esa respuesta.
4. Orden propuesto para después:
   - 3 · Selección y estadísticas;
   - 4 · HUD;
   - 5 · Equilibrio (antes, un contador de daño por técnica);
   - 6 · Progresión: cartas con valores, evolución de técnicas y Kaioken que se carga aguantando;
   - 7 · Técnicas propias;
   - 8 · Enemigos;
   - 9 · Menús y música;
   - 10 · Carga;
   - 11 · Mecánicas nuevas (calendario de jefes visible, torneo, poder tras el jefe, Zanzoken en Espacio…).

   Josemi puede cambiar el orden.

**Cómo probar (lo que funcionó el 27 nov.)**
- Servidor local: `.claude/launch.json` («animesurvivor», `python -m http.server 8765` desde la raíz). Si la herramienta de vista previa no lo encuentra, lanza ese mismo comando con `--directory` apuntando a la raíz del repositorio.
- Desde la consola del navegador, el juego expone `window.AS`:
  - `AS.start(héroe, mapa)`;
  - `AS.tick(seg)`: ojo, ejecuta `seg*30` pasos de 1/30 s, redondeando hacia arriba;
  - `AS.pick(i)`: elige carta;
  - `AS.dropGem(x,y,xp)`: fuerza subidas de nivel;
  - `AS.putPickup({k:'chest',bossReward:true,x,y})`: da el cofre de jefe con fusión;
  - `AS.spawnAt(tipo,dx,dy)`, `AS.S`, `AS.P` y `AS.enemies()`.
- Ids de mapa: namek, tierra, time, vegetasei, futuro, arena, kame, kaio, poder, bills, infierno, yardrat, kaioshin, redribbon, musculo, budokai, lookout, capsule, paoz, desierto, volcan, gizard, pradera, bosque.
- Comprobaciones: `node --check "02 - Código del juego/script.js"` y `node herramientas/comprobar_*.cjs`. Sube `script.js?v=` en `index.html` al cambiar el código.
- Los `.md` tienen saltos de línea CRLF: edítalos con la herramienta de edición, no con reemplazos de texto por script.
- Abrir `index.html` con doble clic no se ha podido probar desde el navegador integrado: pídele a Josemi que lo pruebe.

**Reglas que siguen valiendo:** las de `AGENTS.md` (bitácora con sus palabras, commits pequeños, solo sprites de `sprites/`, todo en español, doble clic en `index.html`) y las decisiones creativas siempre las elige Josemi entre opciones. Es un juego de fans: nada de venderlo, anuncios ni compras.

---

## Relevo anterior (11 nov. 2026; parte ya hecha, el resto entra en los bloques 7 y 4)

Josemi abrirá una sesión nueva y solo dirá «sigue». Trabaja en la rama `claude/nice-darwin-y7t5jp` (o la que indique el sistema), lee las últimas entradas de `BITACORA.md` y haz, en este orden:

0. **11 nov.: hechos los pasos 1 y 2 para el Kamehameha** (ver bitácora). Falta la opinión de Josemi y el resto de rayos.
1. **Comprueba que el plugin PixelFX está instalado** (skill `pixelfx`, repositorio `patch-gg/pixelfx`, MIT). Si no lo está, pídele a Josemi que escriba en Claude Code `/plugin marketplace add patch-gg/pixelfx` y luego `/plugin install pixelfx@pixelfx`, y que abra otra sesión. Si el skill pide una copia del repositorio, clónala en `herramientas/pixelfx/` y añade esa carpeta a `.gitignore`.
2. **Rehacer el Kamehameha para que quede guapo** (Josemi: «la animación es muy mala», «cambia mucho»). Hoy el rayo es un `BEAM` dibujado por código (`kame:BEAM(...)` en `02 - Código del juego/script.js`) y las poses salen de `beam` / `tecnica_kame` en `herramientas/animaciones/*.json`. Con PixelFX: buscar efectos (`node tools/list.mjs beam`), renderizarlos y mirarlos, y montar una bola que crece en las manos, un rayo con núcleo blanco y borde azul, y el impacto. El puente con el juego está en `herramientas/efectos_pixelfx/efectos.js`; se regenera `efectos_pixelfx.js` como explica su `LEEME.md` (el juego debe seguir abriéndose con doble clic). Probar con Goku, Gohan, Goten, Krilin y Cell; mandar un GIF a Josemi. Después, mismo trato al Galick Gun, Final Flash, Masenko y Makankosappo.
3. **Ataques NO genéricos, con variedad según la época de la serie** (petición expresa de Josemi). Hoy casi todos llevan el mismo relleno: «Ráfaga de Ki», «Combo de golpes», «Patada voladora», «Renzoku Energy Dan». Josemi no los quiere así: cada personaje debe tener técnicas suyas y de su etapa (Dragon Ball, Z, GT, Super, Daima, películas). Ejemplos: el combo de Yamcha es el Rōgafūfūken; el de Goku niño, el Jan Ken; Krilin usa el Kienzan y el Taiyoken; Tenshinhan, el Kikoho; Vegeta de la saga Saiyan, Galick Gun; Vegeta de Super, Final Flash y Gamma Burst Flash; Goku de GT, Kamehameha x10 y Puño del Dragón. Los SIGS están en `script.js` (`const SIGS=`, `SIGS_SERIE` y el bloque `Object.assign(SIGS,{...})` del 11 nov.). Se puede mantener un ataque cuerpo a cuerpo por personaje, pero con nombre y estilo propio. **No inventes técnicas**: si dudas del nombre, apúntalo y pregúntale. Enseña la lista propuesta a Josemi antes de aplicarla a todos.
4. **Guardias (idle) de frente**: Josemi prefiere una postura de pelea de lado o de tres cuartos si el pack la tiene. Hecho: Androides 16, 17 y 18, y Jiren (`herramientas/animaciones/zzzy_guardias_2026_11_11.json`). Faltan los de la lista de la bitácora del 11 nov. Si la guardia tiene un solo fotograma, pon `idleDu` con un solo valor (si no, falla `comprobar_personajes.cjs`).
5. **Seguir las animaciones**: quedan 63 formas visibles sin ataques extra (`AUDITORIA_ANIMACIONES.md`). Mirar siempre el pack (las escalas cambian dentro de un mismo pack) y revisar con `previsualizar.py`. No meter fotogramas con el brazo como estela pálida (Josemi lo ve como «brazo transparente»).

Al acabar cada bloque: commit, push, una línea en `ESTADO_ACTUAL.md` y la entrada de la bitácora. Josemi quiere GIFs de cómo va.

---


Actualizado el 2 de noviembre de 2026 (tarde). Usuario: Josemi. Proyecto: `C:\Users\soyjo\Desktop\ANIMESURVIVOR`.

## Qué quiere Josemi

Lee `Cambios propuestos por Josemi.md` en esta misma carpeta: es el documento completo de sus ideas y requisitos. Quiere un colaborador que aporte ideas concretas, explique sus motivos, respete sus decisiones visuales y trabaje por bloques, sin ejecutar todo de golpe. Habla en español, claro, sin hacerle esperar con preguntas repetidas. **Usa Claude Pro: ahorra contexto** (busca fragmentos, no leas los JS grandes enteros, evita subagentes salvo que los pida).

**Prioridad actual (2 nov.):** resolver primero los puntos de `Cambios propuestos por Josemi.md` y **después** volver a la jugabilidad. La última pregunta que quedó abierta fue por qué bloque empezar: «Selección y estadísticas» (puntos 4 y 5) o «Inventario de sprites» (punto 1).


## Estado (2 nov., noche)

- Selección: personajes de lado (sin retratos), ventanas azules 16 bits, estadísticas con colores. Letra Press Start 2P en todo. **No volver a proponer la recreativa ni el efecto CRT** (Josemi los rechazó).
- Josemi quiere **todos los packs completos como personajes jugables propios**; los incompletos fuera. 132 personajes (3 nov.; tandas 7-23 y DeviantArt). Lista de completos agotada; quedan los «a medias» de `PERSONAJES_POR_METER.md`; lista, procedimiento y atajo `herramientas/meter.py` en `PERSONAJES_POR_METER.md`. Vegeta terminado (salvo MUI 303, a medias). Siguiente: el resto de versiones de Goku.
- Pendiente de Josemi: permiso para incluir la letra en el proyecto (ahora se carga de Google Fonts y sin internet no se ve).

## Siguiente (2 nov., 20:35)

**Pendiente pedido por Josemi (2 nov., 20:33):**
1. **Ataques personalizados para cada personaje**: hoy los nuevos usan las técnicas comunes de su familia (`FAMILIAS` en `herramientas/meter.py`); cada uno debe tener las suyas.
2. **Usar en partida las animaciones propias de cada personaje** (los ataques y efectos de su pack), no solo las poses comunes.
3. **Cuadrar los ataques estéticamente con las animaciones**: que el golpe, el ki y la técnica coincidan con el fotograma que se ve.
4. Ya no quedan packs completos por meter. A medias solo el personaje sin identificar del pack 254 (pelo blanco, ropa verde): falta que Josemi diga quién es.
5. **DeviantArt (3 nov.)**: con hojas de DeviantArt volvieron 24 de los 35 enemigos retirados (Dodoria, Zarbon, Meca Freezer, Garlic Jr., Rey Vegeta, Burter, Whis, A19, Dabura, soldado Red Ribbon, Fasha, Ozaru, Freezer 2ª forma, Pui Pui, Yamu…) y dos jugables nuevos (Maestro Roshi y Tao Pai Pai con Dodonpa). Cada enemigo dispara con el color de su técnica (`col`/`col2` en `ET`). Quedan 11 retirados (bolita de Buu, saiyans renegados, Goku falso, Ozaru dorado, Zeno, esbirros de Garlic, demonio gigante, Shenron oscuro). Para bajar más: el navegador de la app desde el PC de Josemi (la nube no llega a DeviantArt); créditos en `CREDITOS_RECURSOS.md`. Hoja de efectos de ki y aura (GMKirito) bajada sin integrar.

## Estado de Git

- **`main` tiene todo lo del 2 nov.** (avance directo desde `claude/cuerpo-a-cuerpo`) y está **subido a GitHub** (`josemidev1-code/DBSurvivor`, privado), junto con todas las ramas locales.
- Desde el 2 nov. **`sprites/` también está en el repositorio** (420 MB, lo pidió Josemi). Siguen fuera `herramientas/_revisar/` y las cachés, que se regeneran.
- `claude/quizzical-gates-9cf9c0`: 7 personajes nuevos (Nappa, Ginyu, Jeice, Guldo, Uub, Mr. Satán, Androide 21), separada de `main` antes del HUD nuevo; fusionarla tendrá conflictos. Consultar antes.
- No borres ni fusiones ramas por tu cuenta.

## Lo que se hizo el 2 nov. (rama `claude/cuerpo-a-cuerpo`)

1. **Cuerpo a cuerpo (parte A):** `MELEE_AJ` en `script.js` (de cerca no disparan, el combo protege mientras dura, cada golpe empuja y aturde, el impulso para a 20 px). Por sí sola no mejoró: el 95 % del daño de cerca era por contacto.
2. **Tipos de enemigo (parte B):** `ROL_AJ`, `rolE`/`rolAI` antes de `update`. Pegador (avisa «!» 0,5 s y golpea), embestidor (se carga con línea roja y embiste), tirador (guarda 90-150 px y retrocede), élite («!» roja, 3 golpes, aguanta un golpe). Roce = daño continuo por enemigo pegado. Tope de 6 balas enemigas. Bot: cuerpo a cuerpo 100 → ~151 s, distancia 123 → ~130 s.
3. **Menú:** recuadro de noticias arriba a la izquierda y enlace al rap de Porta (https://www.youtube.com/watch?v=HunKXh1ikes).
4. **Transformaciones con un deseo a Shenron** (menú, permanente): botón `#gForma`, 5 tickets × número de forma, guardado `formas[héroe]`. Se bloquean **todas** las transformaciones (confirmado). En partida, aviso «FORMA BLOQUEADA».
5. Pruebas nuevas: `herramientas/comprobar_combate.cjs`, `comprobar_roles.cjs`, `comprobar_formas.cjs`. Depuración: `window.AS.aj` y `window.AS.rol` permiten cambiar los ajustes en marcha.
6. Diseño y plan en `01 - Guía y documentación/Histórico/Planes y diseños/superpowers/` (specs y plans del 2 nov.).

## Valoración de Josemi tras jugar (para el bloque de jugabilidad, después)

- «Lo que mola es que los enemigos te vengan ya de primeras y que no se esperen»: quitar o acortar mucho las esperas (avisos que paran al enemigo, tiradores que guardan distancia).
- «Los ataques cuerpo a cuerpo deben ser útiles, pero solo en algunas situaciones».
- **Kaioken:** que se consiga si duras X tiempo en la partida y aumente todas las estadísticas (fuerza y todo), como en la serie.

## Puntos de «Cambios propuestos» y su estado

| Punto | Estado | Falta de Josemi |
|---|---|---|
| 1. Todos los personajes y formas de `sprites/` | Sin empezar (≈168 packs sin usar; rama de 7) | Cómo tratar packs incompletos (les faltan animaciones: ki, daño, muerte, retrato…) |
| 2. Ataques fieles a la serie | Sin empezar | Confirmar nombres dudosos; no inventar |
| 3. Combate | Primera tanda hecha; seguir tras los demás puntos | Ver valoración arriba |
| 4. HUD, nitidez, efectos | HUD más pequeño y efectos reducidos (1 nov.), sin valorar. Faltan estadísticas con **vida verde, velocidad azul, ataque rojo** | Opinión sobre el HUD |
| 5. Selección: retrato fijo de la cara + personaje como en partida debajo | Sin empezar | ¿El retrato cambia con la transformación? |
| 6. Iconos del menú | Esperando | Los aporta él |
| 7. Noticias y música | Noticias y enlace hechos | Elegir música (no usar el rap como música de fondo sin permiso) |

## Mapa y forma de trabajar

- `index.html`: abrir con doble clic. `02 - Código del juego/script.js` (lógica; está dentro de una función, lo accesible desde fuera es `window.AS`), `style.css`, `utilidades.js`. `sprites.js` y `animaciones_juego.js` son recursos grandes generados.
- `sprites/`: originales. `herramientas/`: montaje y pruebas (`GUIA_ANIMACIONES.md` para animaciones). `INDICE_SPRITES.md` y `PRUEBAS_RAPIDAS.md` en esta carpeta.
- Comprobaciones: `node --check "02 - Código del juego/script.js"` y `node herramientas/comprobar_*.cjs` (formas, roles, combate, enemigos, personajes, objetos); `python -m unittest discover -s herramientas/pruebas -t .`.
- Servidor de pruebas: `.claude/launch.json` («animesurvivor», puerto 8765). El panel del navegador no ejecuta archivos locales (`file://`): **la apertura con doble clic no se ha podido comprobar** desde ahí. Si el panel queda oculto, el juego no se redibuja (usa `AS.tick`).
- Sube `script.js?v=` / `style.css?v=` en `index.html` al cambiarlos (ahora `v=86` y `v=69`).
- Anota cada petición y avance en `BITACORA.md`; actualiza este relevo y `ESTADO_ACTUAL.md` cuando cambie el estado.
