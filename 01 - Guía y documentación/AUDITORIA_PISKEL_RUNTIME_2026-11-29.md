# Auditoría de sincronización Piskel, selección y juego — 29 nov. 2026

Fuente: árbol y configuraciones de main commit `455d4fdb98194901e22389e7cf5ad2c71753f7d4`; catálogo Dex del 15 nov. No se han generado sprites ni gastado créditos. Las cifras no certifican calidad visual ni permisos de adaptación. Se verificó la estructura de las 235 carpetas Piskel y las 36 configuraciones JSON (incluida la raíz). El archivo runtime (13,19 MB) no se pudo descargar completo desde esta conexión; por eso esta auditoría remota no certifica igualdad píxel a píxel con el juego publicado.

## Hallazgos

- 224 formas de la Dex, todas con pack configurado. 313 formas con pack en la configuración global (incluye otras formas/enemigos).
- 235 carpetas Piskel, 2.998 archivos .piskel. Coincidencia directa de ID/forma para 214 de 224 formas de la Dex. Otras 21 carpetas no tienen coincidencia exacta; pueden ser alias/variantes antiguas, no borrar.
- 2.781 clips seleccionados en las 224 formas (14 acciones básicas/extra, incluido dash, más 25 clips de técnica propia en 10 formas). 2.683 tienen proyecto Piskel de nombre correspondiente; **98 no lo tienen**, todos en las diez formas sin carpeta exacta. Además, 58 proyectos de 45 formas no corresponden a una selección actual. No implica que esos archivos sean malos; no eliminarlos sin revisar.
- 129 de las 214 carpetas con proyectos correspondientes tienen manifiesto `origen.json`; **85 no lo tienen**, por lo que es necesario comprobar procedencia/exportar de nuevo antes de importar. En el árbol global hay 141 manifiestos.
- Solo 10 de 224 formas tienen más de un índice de fotograma para el vuelo. Las 214 restantes tienen un fotograma fijo. La Dex lo marca animado por diseño (pose de vuelo aceptada), pero eso no corresponde a una animación fluida.
- En una muestra dirigida a 8 formas conocidas (120 proyectos de acciones seleccionadas), todos se pudieron leer y 27 tienen duración total distinta de la configuración. Los 27 son Trunks Base (13/13) y Super Saiyan (14/14). Ejemplo: Idle, 2 celdas a 8 FPS (0,25 s) frente a 52 ticks a 60 Hz (0,867 s). No extrapolar el 22,5 % muestral a todo el plantel.

## Selecciones reales por acción (224 formas de la Dex)

| Acción | Sin selección propia | Un índice | Índices repetidos iguales | Dos o más índices distintos |
|---|---:|---:|---:|---:|
| Guardia | 0 | 13 | 0 | 211 |
| Vuelo | 0 | 214 | 0 | 10 |
| Ataque | 0 | 0 | 0 | 224 |
| Patada | 0 | 0 | 0 | 224 |
| Ki | 0 | 0 | 1 | 223 |
| Poder/aura | 0 | 12 | 0 | 212 |
| Daño | 0 | 1 | 4 | 219 |
| Muerte | 29 | 195 | 0 | 0 |
| Combo 2 | 19 | 0 | 0 | 205 |
| Combo 3 | 50 | 0 | 0 | 174 |
| Patada 2 | 30 | 0 | 0 | 194 |
| Rayo | 27 | 0 | 0 | 197 |
| Brazos arriba | 81 | 113 | 0 | 30 |
| Dash | 144 | 79 | 0 | 1 |

El número de índices diferentes es una condición necesaria, no suficiente para animar bien: puede haber imágenes idénticas o poses incompatibles. Una muerte fija o un dash de una pose pueden ser deliberados. Una acción sin clip puede reutilizar otra por diseño. No gastar créditos automáticamente por estos conteos.

## Sin carpeta Piskel exacta

- Nuova Shenron · Base (`nuova_0`): 7 clips configurados
- Bulma · Base (`bulma_0`): 7 clips configurados
- Tarble · Super Saiyan (`tarble_0`): 7 clips configurados
- Kibitoshin · Base (`kibitoshin_0`): 7 clips configurados
- Goku Dios Berserker · Dios Berserker (`gokudiosberserk_0`): 11 clips configurados
- Goku SSJ4 Dios · SSJ4 Dios (`gokussj4dios_0`): 13 clips configurados
- Goku UI Señal · UI Señal (`gokuuisign_0`): 14 clips configurados
- Goku Yardrat SSJ · Super Saiyan (`gokuyardratssj_0`): 12 clips configurados
- Goku Yardrat · Base (`gokuyardrat_0`): 13 clips configurados
- Goku Black SSJ Falso · SSJ Falso (`blackfalso_0`): 7 clips configurados

## Siguiente paso: auditor completo en el clon local

```bash
python herramientas/auditar_piskel_runtime.py
```

Genera `herramientas/_revisar/auditoria_piskel_runtime.md` y `.json`. Comprueba el pack, las celdas PNG reales en `animaciones_juego.js` contra el montador, duración, presencia de .piskel, orden y contenido de los fotogramas respecto a la selección, y manifiesto. No modifica ningún recurso. Probar con `--heroe trunks` primero. El auditor se verificó localmente con 4 clips de un piloto aislado de Trunks y una prueba negativa de tiempos modificados, no contra las 313 formas del clon completo.

## Proceso de aprobación visual

1. Corregir/exportar de nuevo los proyectos sin sincronía; no borrar los archivos antiguos hasta revisar.
2. Revisar guardia, vuelo, ataque, patadas, ki, daño y muerte en PNG/GIF real y juego: perfil o tres cuartos, consistencia de silueta, color/píxel, pies y efectos separados. No marcar «buena» por número de celdas.
3. Revisar técnicas reales de cada personaje en `SIGS` (no generar ataques innecesarios). Trunks: Ráfaga de Ki, Espada del Futuro, Burning Attack, Finish Buster, Heat Dome Attack y Masenko. El motor admite `tecnica_ID`.
4. Reutilizar secuencias de los packs del proyecto que sean aptas y estén autorizadas. Solo destinar créditos de Sprite Fusion a carencias confirmadas de material propio/autorizado. Cuenta no conectada; no se gastó nada.

## Informe por forma

| Forma (ID) | Proyectos Piskel | Manifiesto | Vuelo: índices | Faltan .piskel seleccionados | Proyectos sin selección actual |
|---|---:|---|---:|---|---|
| Goku · Base (`goku_0`) | 15 | Sí | 1 | — | — |
| Goku · Super Saiyan (`goku_1`) | 12 | Sí | 1 | — | — |
| Goku · Super Saiyan 2 (`goku_2`) | 14 | Sí | 1 | — | Attack3 |
| Goku · Super Saiyan 3 (`goku_3`) | 14 | Sí | 1 | — | — |
| Goku · SSJ Blue (`goku_4`) | 14 | Sí | 1 | — | — |
| Vegeta · Base (`vegeta_0`) | 17 | Sí | 1 | — | — |
| Vegeta · Super Saiyan (`vegeta_1`) | 14 | No | 1 | — | — |
| Vegeta · Super Vegeta (`vegeta_2`) | 14 | No | 1 | — | Up |
| Vegeta · Majin Vegeta (`vegeta_3`) | 16 | Sí | 1 | — | Attack3 |
| Vegeta · SSJ Blue (`vegeta_4`) | 14 | No | 1 | — | Up |
| Piccolo · Base (`piccolo_0`) | 19 | Sí | 1 | — | Up |
| Piccolo · Piccolo Naranja (`piccolo_1`) | 14 | Sí | 1 | — | Up |
| Krilin · Base (`krilin_0`) | 16 | Sí | 1 | — | Attack2 |
| Yamcha · Base (`yamcha_0`) | 14 | No | 1 | — | — |
| Goten · Super Saiyan (`goten_0`) | 14 | Sí | 1 | — | Attack3 |
| Gohan · Base (`gohan_0`) | 17 | Sí | 1 | — | Attack3 |
| Gohan · Super Saiyan (`gohan_1`) | 14 | No | 1 | — | Up |
| Gohan · Super Saiyan 2 (`gohan_2`) | 14 | No | 1 | — | — |
| Gohan · Definitivo (`gohan_3`) | 14 | Sí | 1 | — | Attack2, Attack3 |
| Trunks · Base (`trunks_0`) | 14 | No | 1 | — | Attack3 |
| Trunks · Super Saiyan (`trunks_1`) | 14 | No | 1 | — | — |
| Trunks · Base Manga (`trunks_2`) | 14 | No | 1 | — | Up |
| Androide 18 · Base (`a18_0`) | 14 | No | 1 | — | Up |
| Bardock · Base (`bardock_0`) | 14 | Sí | 1 | — | — |
| Bardock · Super Saiyan (`bardock_1`) | 14 | Sí | 1 | — | Up |
| Broly · Contenido (`broly_0`) | 14 | No | 1 | — | Up |
| Broly · Super Saiyan (`broly_1`) | 14 | Sí | 1 | — | Attack3, Up |
| Broly · Legendario (`broly_2`) | 14 | Sí | 1 | — | Attack3, Up |
| Broly · Super Saiyan 4 (`broly_3`) | 14 | Sí | 1 | — | Attack3 |
| Vegetto · Base (`vegetto_0`) | 14 | No | 1 | — | Attack3 |
| Vegetto · Super Vegetto (`vegetto_1`) | 14 | No | 1 | — | Up |
| Vegetto · Super Vegetto 2 (`vegetto_2`) | 14 | No | 1 | — | — |
| Vegetto · SSJ Blue (`vegetto_3`) | 14 | No | 1 | — | — |
| Gogeta · Super Gogeta (`gogeta_0`) | 14 | Sí | 1 | — | Attack3, Up |
| Gogeta · Super Saiyan 4 (`gogeta_1`) | 14 | No | 1 | — | Up |
| Gogeta · SSJ Blue (`gogeta_2`) | 14 | No | 1 | — | Up |
| Goku Black · Base (`black_0`) | 14 | No | 1 | — | Up |
| Goku Black · Super Saiyan (`black_1`) | 14 | Sí | 1 | — | Attack3 |
| Goku Black · Super Saiyan Rosé (`black_2`) | 14 | No | 2 | — | Up |
| Goku Ui · Ultra Instinto (`gokuui_3`) | 11 | Sí | 1 | — | — |
| Goku Ui · UI Dominado (`gokuui_4`) | 12 | Sí | 1 | — | — |
| Vegeta Ego · Ultra Ego (`vegetaue_3`) | 13 | No | 1 | — | — |
| Gotenks · Base (`gotenks_0`) | 13 | No | 1 | — | — |
| Kefla · Super Saiyan (`kefla_0`) | 13 | No | 1 | — | — |
| Kefla · SSJ Blue (`kefla_1`) | 13 | No | 1 | — | — |
| Caulifla · Base (`caulifla_0`) | 13 | No | 1 | — | — |
| Kale · Base (`kale_0`) | 11 | Sí | 1 | — | — |
| Kale · Berserker (`kale_1`) | 13 | Sí | 1 | — | — |
| Kyabe · Base (`kyabe_0`) | 11 | Sí | 1 | — | — |
| Kyabe · Super Saiyan (`kyabe_1`) | 13 | Sí | 1 | — | — |
| Gohan Adulto · Místico (`gohanadult_1`) | 12 | Sí | 1 | — | Attack2 |
| Gohan Adulto · Bestia (`gohanadult_2`) | 10 | Sí | 1 | — | — |
| Goku GT · Super Saiyan 4 (`gokugt_3`) | 13 | Sí | 1 | — | — |
| Vegeta GT · Super Saiyan 4 (`vegetagt_2`) | 13 | No | 1 | — | — |
| Goku Super · Kaioken (`gokusuper_1`) | 14 | Sí | 1 | — | — |
| Goku Super · SSJ God (`gokusuper_3`) | 14 | Sí | 1 | — | — |
| Vegeta Super · SSJ God (`vegetasuper_2`) | 13 | No | 1 | — | — |
| Vegeta Super · Blue Full Power (`vegetasuper_4`) | 13 | No | 1 | — | — |
| Trunks (Cell) · Base (`trunkscell_0`) | 13 | No | 1 | — | — |
| Trunks (Cell) · Ultra SSJ (`trunkscell_2`) | 13 | No | 1 | — | — |
| Maestro Roshi · Base (`roshi_0`) | 11 | Sí | 1 | — | — |
| Raditz · Base (`raditz_0`) | 13 | Sí | 1 | — | — |
| Raditz · Super Saiyan (`raditz_1`) | 13 | Sí | 1 | — | — |
| Saibaman · Base (`saibaman_0`) | 12 | Sí | 1 | — | — |
| Androide 16 · Base (`a16_0`) | 12 | No | 1 | — | — |
| Androide 17 · Base (`a17_0`) | 11 | No | 1 | — | — |
| Freezer · 1ª Forma (`freezer_0`) | 14 | No | 1 | — | — |
| Freezer · 3ª Forma (`freezer_1`) | 14 | Sí | 1 | — | Attack3, Up |
| Freezer · Forma Final (`freezer_2`) | 14 | No | 1 | — | Up |
| Freezer · 100% (`freezer_3`) | 14 | No | 1 | — | — |
| Freezer · Golden (`freezer_4`) | 14 | No | 1 | — | Up |
| Freezer · Black (`freezer_5`) | 14 | No | 1 | — | Up |
| Cooler · Forma Final (`cooler_0`) | 13 | No | 1 | — | — |
| Janemba · Super Janemba (`janemba_0`) | 14 | Sí | 1 | — | Attack2, Attack3 |
| Cell · Imperfecto (`cell_0`) | 13 | Sí | 1 | — | — |
| Cell · Semiperfecto (`cell_1`) | 14 | Sí | 1 | — | Up |
| Cell · Perfecto (`cell_2`) | 14 | Sí | 1 | — | Attack3, Up |
| Cell · Golden (`cell_3`) | 14 | Sí | 1 | — | Up |
| Cell · Majin (`cell_4`) | 14 | Sí | 1 | — | — |
| Majin Buu · Gordo (`buu_0`) | 15 | Sí | 1 | — | Up |
| Majin Buu · Maligno (`buu_1`) | 14 | No | 1 | — | Up |
| Majin Buu · Super Buu (`buu_2`) | 14 | No | 1 | — | — |
| Majin Buu · Buu Gohan (`buu_3`) | 14 | No | 1 | — | — |
| Majin Buu · Kid Buu (`buu_4`) | 14 | No | 1 | — | Up |
| Turles · Base (`turles_0`) | 13 | No | 1 | — | — |
| Turles · SSJ Maligno (`turles_1`) | 13 | No | 1 | — | — |
| Bills · Dios Destructor (`bills_0`) | 13 | No | 1 | — | — |
| Frost · 1ª Forma (`frost_0`) | 13 | No | 1 | — | — |
| Frost · Forma Final (`frost_1`) | 13 | No | 1 | — | — |
| Hit · Base (`hit_0`) | 12 | No | 1 | — | — |
| Zamasu · Base (`zamasu_0`) | 13 | Sí | 1 | — | — |
| Zamasu · Fusionado (`zamasu_1`) | 13 | Sí | 1 | — | — |
| Jiren · Base (`jiren_0`) | 14 | No | 1 | — | Up |
| Jiren · Máximo Poder (`jiren_1`) | 14 | No | 1 | — | Attack2, Attack3 |
| Jiren · Hakaishin (`jiren_2`) | 14 | No | 1 | — | — |
| Toppo · Base (`toppo_0`) | 13 | No | 1 | — | — |
| Moro · Ultra Instinto (`moro_0`) | 10 | No | 1 | — | — |
| Baby Vegeta · Super Baby (`babyvegeta_0`) | 13 | No | 1 | — | — |
| Bra · Base (`bra_0`) | 13 | Sí | 1 | — | — |
| Bra · Super Saiyan (`bra_1`) | 13 | Sí | 1 | — | — |
| Gohan DBS · Base (`gohandbs_0`) | 13 | No | 1 | — | — |
| Gohan DBS · Místico (`gohandbs_1`) | 13 | No | 1 | — | — |
| Gohan DBS · Ultra Instinto (`gohandbs_2`) | 12 | No | 1 | — | — |
| Gohan DBS · MUI (`gohandbs_3`) | 12 | No | 1 | — | — |
| Gohan DBS · Bestia (`gohandbs_4`) | 13 | No | 1 | — | — |
| Gohan Poseído · Poseído (`gohanposeido_0`) | 13 | Sí | 1 | — | — |
| Gohan Manga · Base (`gohanmanga_0`) | 12 | Sí | 1 | — | — |
| Bardock Leyendas · Base (`bardockalt_0`) | 13 | No | 1 | — | — |
| Bardock Leyendas · Super Saiyan (`bardockalt_1`) | 13 | No | 1 | — | — |
| Bardock Leyendas · Black (`bardockalt_2`) | 13 | No | 1 | — | — |
| Bardock Leyendas · Evolución (`bardockalt_3`) | 13 | No | 1 | — | — |
| Cumber · Base (`cumber_0`) | 12 | Sí | 1 | — | — |
| DLRX · Base (`dlrx_0`) | 12 | No | 1 | — | — |
| Saiyans Zombi · Gohan (`zombies_0`) | 13 | No | 1 | — | — |
| Saiyans Zombi · Goku (`zombies_1`) | 13 | No | 1 | — | — |
| Saiyans Zombi · Vegeta (`zombies_2`) | 13 | No | 1 | — | — |
| Broly Fanmade · SSJ Falso (`brolyfan_0`) | 13 | No | 1 | — | — |
| Broly Fanmade · Super Saiyan 3 (`brolyfan_1`) | 13 | No | 1 | — | — |
| Gogeta Fanmade · Blue Evolution (`gogetafan_0`) | 13 | No | 1 | — | — |
| Gogeta Fanmade · SSJ4 Blue (`gogetafan_1`) | 13 | No | 1 | — | — |
| Gogeta Fanmade · MUI (`gogetafan_2`) | 13 | No | 1 | — | — |
| Vegetto Fanmade · SSJ Dios (`vegettofan_0`) | 13 | No | 1 | — | — |
| Vegetto Fanmade · Dios Kaioken (`vegettofan_1`) | 13 | No | 1 | — | — |
| Vegetto Fanmade · Super Saiyan 4 (`vegettofan_2`) | 13 | No | 1 | — | — |
| Vegetto Fanmade · MUI (`vegettofan_3`) | 13 | No | 1 | — | — |
| Goku Xeno · Base (`gokuxeno_0`) | 13 | Sí | 1 | — | — |
| Goku Xeno · SSJ Dios (`gokuxeno_1`) | 13 | Sí | 1 | — | — |
| Goku Xeno · Super Saiyan 4 (`gokuxeno_2`) | 13 | Sí | 1 | — | — |
| Goku Saga Moro · Base (`gokumoro_0`) | 10 | Sí | 1 | — | Attack2, Faint |
| Goku Saga Moro · Super Saiyan (`gokumoro_1`) | 11 | Sí | 1 | — | Attack2, Attack3, Faint |
| Goku Saga Moro · SSJ Dios (`gokumoro_2`) | 11 | Sí | 1 | — | Attack2, Attack3, Faint |
| Goku Saga Moro · SSJ Blue (`gokumoro_3`) | 8 | Sí | 1 | — | — |
| Goku Saga Moro · Ultra Instinto (`gokumoro_4`) | 7 | Sí | 1 | — | — |
| Goku Película Broly · Base (`gokubroly_0`) | 15 | Sí | 1 | — | — |
| Goku Película Broly · Super Saiyan (`gokubroly_1`) | 12 | Sí | 1 | — | — |
| Goku Película Broly · SSJ Dios (`gokubroly_2`) | 13 | Sí | 1 | — | — |
| Goku Película Broly · SSJ Blue Perfecto (`gokubroly_3`) | 13 | Sí | 1 | — | — |
| Vegeta Blue Manga · SSJ Blue (`vegetamanga_0`) | 12 | Sí | 1 | — | — |
| Vegeta Blue Manga · SSJ Blue Perfecto (`vegetamanga_1`) | 13 | Sí | 2 | — | — |
| Vegeta Dios · Broly · SSJ Dios (`vegetabroly_0`) | 12 | Sí | 1 | — | — |
| Black Time Breaker · SSJ Dios (`blacktime_0`) | 12 | Sí | 1 | — | — |
| Black Time Breaker · SSJ Rosé (`blacktime_1`) | 11 | Sí | 2 | — | — |
| Black Time Breaker · SSJ Rosé 3 (`blacktime_2`) | 13 | Sí | 2 | — | — |
| Goku Black Fanmade · SSJ Rage (`blackfan_0`) | 11 | Sí | 2 | — | — |
| Goku Black Fanmade · Rosé Kaioken (`blackfan_1`) | 13 | Sí | 2 | — | — |
| Goku Black Fanmade · Rosé Ultra Instinto (`blackfan_2`) | 11 | Sí | 2 | — | — |
| Goku Black Fanmade · MUI (`blackfan_3`) | 13 | Sí | 1 | — | — |
| Goku Fanmade · Místico (`gokualt_0`) | 14 | Sí | 1 | — | — |
| Goku Fanmade · Ikari (`gokualt_1`) | 14 | Sí | 1 | — | — |
| Goku Fanmade · Bestia (`gokualt_2`) | 11 | Sí | 1 | — | — |
| Nappa · Base (`nappa_0`) | 12 | Sí | 1 | — | — |
| Capitán Ginyu · Base (`ginyu_0`) | 13 | No | 1 | — | — |
| Jeice · Base (`jeice_0`) | 13 | No | 1 | — | — |
| Guldo · Base (`guldo_0`) | 13 | No | 2 | — | — |
| Uub · Base (`uub_0`) | 13 | No | 1 | — | — |
| Mr. Satán · Base (`mrsatan_0`) | 13 | No | 2 | — | — |
| Androide 21 · Majin (`a21_0`) | 13 | No | 2 | — | — |
| Dyspo · Base (`dyspo_0`) | 13 | Sí | 1 | — | — |
| Kibito · Base (`kibito_0`) | 12 | Sí | 1 | — | — |
| Gohan Del Futuro · Super Saiyan (`gohanfut_0`) | 11 | Sí | 1 | — | — |
| Glorio · Base (`glorio_0`) | 13 | Sí | 1 | — | — |
| Hatchiyack · Base (`hatchiyack_0`) | 13 | Sí | 1 | — | — |
| Trunks GT · Base (`trunksgt_0`) | 10 | Sí | 1 | — | — |
| Nuova Shenron · Base (`nuova_0`) | 0 | No | 1 | Idle, Walk, Attack, Kick, Cast, Pow, Hurt | — |
| Rey Gomah · Base (`gomah_0`) | 9 | Sí | 1 | — | — |
| Merus · Base (`merus_0`) | 10 | Sí | 1 | — | — |
| Majin Kuu · Base (`majinkuu_0`) | 12 | Sí | 1 | — | — |
| Metal Cooler · Base (`metalcooler_0`) | 10 | Sí | 1 | — | — |
| Androide 14 · Base (`a14_0`) | 12 | Sí | 1 | — | — |
| Androide 13 · Base (`a13_0`) | 11 | Sí | 1 | — | — |
| Bulma · Base (`bulma_0`) | 0 | No | 1 | Idle, Walk, Attack, Kick, Cast, Pow, Hurt | — |
| Magetta · Base (`magetta_0`) | 12 | Sí | 1 | — | — |
| Majin Duu · Base (`majinduu_0`) | 13 | Sí | 1 | — | — |
| Gran Sacerdote · Base (`daishinkan_0`) | 12 | Sí | 1 | — | — |
| Paragus · Base (`paragus_0`) | 11 | Sí | 1 | — | — |
| Granola · Base (`granola_0`) | 13 | Sí | 1 | — | — |
| Gas · Base (`gas_0`) | 13 | No | 1 | — | — |
| Omega Shenron · Base (`omega_0`) | 12 | Sí | 1 | — | — |
| Super 17 · Base (`super17_0`) | 13 | Sí | 1 | — | — |
| Pan GT · Base (`pangt_0`) | 11 | Sí | 1 | — | — |
| Lord Slug · Base (`slug_0`) | 13 | No | 1 | — | — |
| Tarble · Super Saiyan (`tarble_0`) | 0 | No | 1 | Idle, Walk, Attack, Kick, Cast, Pow, Hurt | — |
| Rey Cold · Base (`reycold_0`) | 11 | Sí | 1 | — | Attack2 |
| Cui · Base (`cui_0`) | 13 | Sí | 1 | — | — |
| Kibitoshin · Base (`kibitoshin_0`) | 0 | No | 1 | Idle, Walk, Attack, Kick, Cast, Pow, Hurt | — |
| Supremo Kaioshin · Base (`shin_0`) | 10 | Sí | 1 | — | — |
| Videl · Base (`videl_0`) | 13 | No | 1 | — | — |
| Goku Niño · Base (`gokunino_0`) | 12 | No | 1 | — | — |
| Trunks Niño · Base (`trunksnino_0`) | 12 | Sí | 1 | — | — |
| Trunks Niño · Super Saiyan (`trunksnino_1`) | 10 | Sí | 1 | — | — |
| Tenshinhan · Base (`tenshinhan_0`) | 16 | Sí | 1 | — | — |
| Tao Pai Pai · Base (`taopaipai_0`) | 10 | Sí | 1 | — | — |
| Goku Rey Mono · SSJ Rey Mono (`gokureymono_0`) | 10 | Sí | 1 | — | — |
| Vegeta UI Dominado · UI Dominado (`vegetamui_0`) | 13 | Sí | 1 | — | — |
| Vegetto Blue · SSJ Blue (`vegitoblue254_0`) | 13 | Sí | 1 | — | — |
| Bra Majin SSJ · SSJ Majin (`bramajin_0`) | 12 | Sí | 1 | — | — |
| Zamasu Fusionado (Deshaciéndose) · Fusión (`zamasufusion_0`) | 13 | Sí | 1 | — | — |
| Goku SSJ4 (Daima) · SSJ4 (`gokussj4daima_0`) | 12 | Sí | 1 | — | — |
| Goku SSJ Legendario · SSJ Legendario (`gokussjlegend_0`) | 13 | Sí | 1 | — | — |
| Goku Dios Berserker · Dios Berserker (`gokudiosberserk_0`) | 0 | No | 1 | Idle, Walk, Attack, Kick, Cast, Pow, Hurt, Faint, Attack2, Beam, Dash | — |
| Goku SSJ4 Dios · SSJ4 Dios (`gokussj4dios_0`) | 0 | No | 1 | Idle, Walk, Attack, Kick, Cast, Pow, Hurt, Faint, Attack2, Attack3, Kick2, Beam, Dash | — |
| Goku SSJ Supremo · SSJ Supremo (`gokussjsupremo_0`) | 11 | Sí | 1 | — | — |
| Goku Ultra SSJ Dios · Ultra SSJ Dios (`gokuultradios_0`) | 13 | Sí | 1 | — | — |
| Goku UI Dios · UI Dios (`gokumuidios_0`) | 13 | Sí | 1 | — | — |
| Goku UI Blue · UI Blue (`gokumuiblue_0`) | 11 | Sí | 1 | — | — |
| Goku UI Blue Evolution · UI Blue Evolution (`gokumuiblueevo_0`) | 10 | Sí | 1 | — | — |
| Goku Maligno SSJ2 · SSJ2 Maligno (`gokuevilssj2_0`) | 12 | Sí | 1 | — | — |
| Goku SSJ Kaioken · SSJ Kaioken (`gokussjkaioken_0`) | 14 | Sí | 1 | — | — |
| Goku UI Verdadero · UI Verdadero (`gokuuiverdadero_0`) | 13 | Sí | 1 | — | — |
| Goku SSJ Chaqueta · SSJ (`gokussjchaqueta_0`) | 14 | Sí | 1 | — | — |
| Goku Patrullero · Base (`gokupatrulla_0`) | 13 | Sí | 1 | — | — |
| Goku UI Señal · UI Señal (`gokuuisign_0`) | 0 | No | 1 | Idle, Walk, Attack, Kick, Cast, Pow, Hurt, Faint, Attack2, Attack3, Kick2, Beam, Up, Dash | — |
| Vegeta Blue Maligno · Blue Maligno (`vegetabluemal_0`) | 12 | Sí | 1 | — | — |
| Vegeta Xeno · Base (`vegetaxeno_0`) | 12 | Sí | 1 | — | — |
| Vegeta Yardrat · Base (`vegetayardrat_0`) | 13 | Sí | 1 | — | — |
| Goku Yardrat SSJ · Super Saiyan (`gokuyardratssj_0`) | 0 | No | 1 | Idle, Walk, Attack, Kick, Cast, Pow, Hurt, Attack2, Attack3, Kick2, Beam, Dash | — |
| Goku Yardrat · Base (`gokuyardrat_0`) | 0 | No | 1 | Idle, Walk, Attack, Kick, Cast, Pow, Hurt, Faint, Attack2, Attack3, Kick2, Beam, Dash | — |
| Majin Black Dios · SSJ Dios (`blackmajin_0`) | 9 | Sí | 1 | — | — |
| Black Rosé Evolution · Rosé Evolution (`blackrosen_0`) | 8 | Sí | 1 | — | — |
| Goku Black SSJ Falso · SSJ Falso (`blackfalso_0`) | 0 | No | 1 | Idle, Walk, Attack, Kick, Cast, Pow, Hurt | — |
| Goku Black Kaioshin · Base (`blackkaioshin_0`) | 10 | Sí | 1 | — | — |
| Jiren (Torneo) · Base (`jirengray_0`) | 13 | Sí | 1 | — | — |
| Vegetto SSJ Falso · SSJ Falso (`vegettofalso_0`) | 12 | Sí | 1 | — | — |
| Trunks Armadura · Base (`trunksarmor_0`) | 13 | Sí | 1 | — | — |
