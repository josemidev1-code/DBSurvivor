# Piskel local: fotogramas de borrador sin créditos

La herramienta `borrador_piskel.py` es un pequeño animador rígido 2D offline. No es IA: conserva los píxeles de piezas separadas y crea los fotogramas intermedios entre poses clave. Piskel sirve para revisar, dibujar correcciones y hacer el acabado. Sirve para recursos originales propios o con autorización de adaptación; no recrea material de juegos existentes ni proporciona una licencia.

## Prueba inmediata (no usa ningún sprite del juego)

Desde la raíz del repositorio, con Python y Pillow instalados:

```bash
python herramientas/borrador_piskel.py --demo --salida "04 - Piskel/_borradores/demo"
```

La demo genera un maniquí geométrico de prueba con 8 fotogramas. No se convierte en un personaje del juego ni se integra. Abre `borrador.piskel` en Piskel con su opción de importar un archivo Piskel. Alternativamente, revisa `vista.gif` o `hoja.png` y edita los PNG exportados. La hoja se importa con celdas del tamaño indicado en `borrador.json`.

## Crear un ataque de un sprite propio o con permiso

1. Parte de un sprite pixel art que tengas derecho a usar y modificar. Si ya tiene la secuencia buscada, usa la herramienta de selección existente en vez de inventar nuevos fotogramas.
2. En Piskel, separa las piezas que quieras mover (por ejemplo, torso, brazo, pierna) y guárdalas como PNG transparentes separados. Una imagen plana no revela los píxeles que se ocultan detrás del brazo. Si al moverlo se descubre un hueco, hay que dibujarlo a mano; la herramienta no lo inventa.
3. Prepara un JSON en la misma carpeta que las piezas. Cada capa se compone de atrás hacia delante. Usa un mismo lienzo y punto de apoyo, con las piezas en la resolución y la paleta originales. `pivote` es el punto de rotación dentro de la pieza (hombro, cadera...), `origen` es la posición de ese punto en el lienzo, y `dx/dy` es el desplazamiento relativo en píxeles; `ang` es el giro horario en grados. Las claves omitidas son cero; entre claves se interpola. El primer fotograma es la pose inicial. Ejemplo genérico:

```json
{
  "nombre": "golpe corto",
  "ancho": 48,
  "alto": 48,
  "fotogramas": 8,
  "fps": 12,
  "capas": [
    {"nombre": "Cuerpo", "archivo": "cuerpo.png", "pivote": [6, 19], "origen": [20, 38]},
    {"nombre": "Brazo", "archivo": "brazo.png", "pivote": [1, 2], "origen": [24, 21],
     "claves": [
       {"f": 0, "ang": 50},
       {"f": 2, "dx": -2, "ang": 110},
       {"f": 3, "dx": 3, "ang": 0},
       {"f": 4, "dx": 3, "ang": 0},
       {"f": 7, "ang": 50}
     ]}
  ]
}
```

4. Genera los borradores en una carpeta nueva fuera de los packs activos:

```bash
python herramientas/borrador_piskel.py --rig "ruta/rig.json" --salida "04 - Piskel/_borradores/golpe" --confirmar-derechos
```

5. Abre el `.piskel` en el editor. La capa única contiene el resultado compuesto, y la carpeta `capas/` conserva las tiras por pieza como ayuda. Corrige silueta, anatomía, píxeles aislados y fotogramas clave. Revisa en movimiento, a escala nativa y ampliada con vecino más próximo.

### Qué produce

- `borrador.piskel`: proyecto editable de una capa.
- `hoja.png`: tira de fotogramas RGBA del mismo tamaño.
- `vista.gif`: referencia animada (la fuente de verdad es el PNG).
- `fotogramas/` y `capas/`: PNG individuales y tiras de piezas.
- `borrador.json`: origen y huellas de las piezas, poses, alertas de recorte.

No crea una nueva animación por sí sola a partir de cualquier imagen plana, no deduce una pose compleja y no cambia el motor ni los archivos de `sprites/`. Las rotaciones pueden deformar líneas a tamaño pequeño: los resultados son borradores, no calidad final.

## Relación con la Dex y Sprite Fusion

- Marca «Encontrada en pack» si ya hay fotogramas válidos.
- Marca «Borrador Piskel» con la ruta y revisión si hay una solución local viable. No reserva créditos.
- Marca «Correcta» solo cuando se haya integrado y comprobado visualmente la secuencia.
- Si no hay fotogramas originales ni una solución local razonable, documenta la búsqueda, el motivo y los derechos antes de reservar una generación en la cola.

Los 765 créditos siguen distribuidos en 5 pruebas, 36 intentos de producción y 10 reintentos. Cero créditos para los borradores locales. No se debe generar automáticamente ni hacer un lote masivo antes de comprobar una prueba real.

**Importante:** `importar_piskel.py` sigue siendo un importador de selecciones de imágenes originales y rechaza píxeles nuevos por diseño. No le pases estos borradores ni cambies sus huellas para saltar la validación. Primero hace falta revisar y aprobar los fotogramas originales/autorizados y definir su incorporación segura al pack y al motor; por ahora esta herramienta solo genera materiales en una carpeta aislada.

## Pruebas

```bash
python -m unittest herramientas.pruebas.test_borrador_piskel
node herramientas/pruebas/test_produccion.cjs
```
