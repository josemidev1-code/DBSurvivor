# Piloto original Aster — golpe directo

**Prueba del flujo local, no contenido del juego.** Aster es un luchador original creado exclusivamente para comprobar si una animación por piezas puede ahorrar créditos. No se copiaron ni modificaron los sprites de ningún personaje de la serie.

- 52 × 48 px por celda, 12 fotogramas a 14 FPS (8 imágenes distintas; se repiten poses de guardia/impacto para dar ritmo).
- Siete piezas: cabeza, torso, dos piernas, brazo trasero, brazo superior delantero y antebrazo con guante.
- No se han consumido créditos ni añadido sprites al juego.
- El resultado es un borrador: la anatomía es rígida, la pierna permanece anclada y las rotaciones requieren retoques a mano en sprites más complejos.

## Abrir el piloto

Importar `Aster_golpe.piskel` en Piskel. El archivo contiene los 12 fotogramas RGBA en el formato monocapa del editor que ya usa el repositorio. La prueba local valida su estructura; falta abrirlo en el Piskel de Josemi.

## Regenerar y ajustar las piezas

Desde la raíz del repositorio:

```bash
python herramientas/piloto_piskel_original.py --salida "04 - Piskel/_borradores/aster"
```

La carpeta de salida contiene el proyecto Piskel, la tira, un GIF, los fotogramas y las capas. `fuentes/` conserva el rig JSON y todos los PNG de las piezas, para modificar la pose y regenerar con:

```bash
python herramientas/borrador_piskel.py --rig "04 - Piskel/_borradores/aster/fuentes/rig.json" --salida "04 - Piskel/_borradores/aster_v2" --confirmar-derechos
```

Este proyecto no debe introducirse en el importador de selecciones de Piskel: ese sistema solo acepta fotogramas originales ya registrados y no permite nuevos píxeles.

## Comprobación

```bash
python -m unittest herramientas.pruebas.test_borrador_piskel herramientas.pruebas.test_piloto_piskel
```

Inspección visual de los 12 fotogramas a escala 4× y comprobación de continuidad y paleta. Para una animación final: valorar silueta en guardia, anticipación, extensión, contacto, recuperación, desplazamiento y coherencia de la técnica. Si el resultado no es satisfactorio, retocar manualmente o reservar Sprite Fusion para los movimientos que no sean viables localmente.
