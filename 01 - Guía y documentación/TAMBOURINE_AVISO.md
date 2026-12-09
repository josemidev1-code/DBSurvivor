# Tambourine: capa de las dos líneas de aviso

Candidato privado sobre `7692b802b2fa75824a7e0ca9834f2e05bb7bf4f1`. El ataque, su destello de boca, el rayo y las poses son los de esa revisión. Solo se trasladan los dos bordes discontinuos de la preparación después del dibujo de los personajes; aparecen antes del indicador de Gero, otros efectos y el HUD. La capa no hace la banda más ancha ni la rellena. El arbitraje de los duelos ya admite uno a la vez.

**Verificación reproducible.** Instalar Playwright, Pillow y NumPy en el entorno de pruebas si no están disponibles. Desde la raíz:

```sh
BROWSER_BIN=/ruta/a/chromium python herramientas/pruebas/tambourine_carril_capa.py
```

Con `--out DIRECTORIO_EXISTENTE` guarda una comparación antes/después, sin redimensionar, para cada perfil y postura, y las medidas JSON. La revisión de control debe existir en el historial local.

La escena se **recrea** al tiempo 3:34 de Kame normal: Hit y diez Saibaman/soldados nativos en posiciones de prueba, sin paso de IA de la multitud; no es una partida natural ni pretende reconstruir la causa de los tres impactos de otra prueba. Se usa el cálculo auténtico de Tambourine, su colisión con el torso, el daño y el render del juego. A y B tienen personajes, coordenadas, tiempo, poses y colores idénticos. Control positivo: quieto en el carril recibe una vez a los 0,867 s. Control negativo: a 9 px en la perpendicular no recibe daño. Mismos resultados antes y después.

En Chromium, DPR 1, se compararon **60 pares de fotogramas** a 320×568 y 760×390, normal y con fotosensibilidad reducida, con ambos recorridos y Nam como control. En la muestra móvil quieta a los 0,533 s, eran distinguibles del fondo 99/186 píxeles de los dos núcleos ámbar antes y 186/186 después (101→186 en horizontal). Se compara el valor RGB con un render simultáneo que omite solo esos trazos; no es una medida de percepción humana. El área modificada en esa escena supone el 0,21 % de la pantalla en móvil y el 0,13 % en horizontal. No hubo ningún cambio fuera de la máscara de los dos bordes, en el HUD, en el rayo tras su activación, en Nam ni en el resultado de colisión.
