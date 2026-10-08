# Encargo: las preguntas de la bienvenida viva, con maquetas (8 oct 2026)

## Lo que pidió Wilmer
> «dame las preguntas que necesitas que yo responda con sus maquetas, no puedo entenderlo con solo texto, perdon»

Las preguntas salen del informe `../../2026-10-05/finerd/reports/Bienvenida viva en loop.md`, sección «Preguntas para Wilmer», ya corregido tras la revisión (`revision.md`).

## Qué se construye
**Una página** para el visor de claude.ai (un artefacto nuevo, aparte de los enlaces de Wilmer).
- Cada pregunta lleva sus opciones **una al lado de la otra**, como teléfonos chicos **animados**, con un botón «Repetir».
- Wilmer toca la opción que elige. Abajo, un botón **«Copiar mis respuestas»** arma un texto corto, por ejemplo «1b · 2a · 3a …», para pegarlo en el chat.
- Pocas palabras: la pregunta en una línea, cada opción en una línea y mi recomendación en una línea.

## Las preguntas
Código de opción entre paréntesis.

1. **Tamaño de la casa.** En la pantalla de bienvenida de verdad (título, texto y «Empezar»), con selector de ancho 320 / 360 / 390:
   - (a) como hoy, sin calle;
   - (b) casa al 93 % con una franja de calle abajo;
   - (c) casa al 100 % con una calle angosta, sin acera.

   Se tiene que ver si «Empezar» queda en pantalla. Nota abajo: «Recomiendo achicar la casa aprobada por código y pedirle a ChatGPT solo la calle».
2. **El carrito:**
   - (a) llega y se parquea frente a la casa;
   - (b) pasa de largo.

   Nota: llega solo la primera vez que instalás la app (recomendado).
3. **De noche:**
   - (a) el carrito llega con faros encendidos, los apaga al parquear y se enciende la ventana;
   - (b) sin luces, igual que de día.
4. **Al tocar «Empezar»:**
   - (a) se abre la puerta y aparece el logo;
   - (b) la escena se acerca a la puerta y aparece el logo.

   El acercamiento usa la casa aprobada real; el logo es el SVG real de la app.
5. **El cielo:**
   - (a) transparente, como hoy (se ve el fondo de la app);
   - (b) un cielo de color detrás de la casa.
6. **Cuántas cosas pasan en el loop:**
   - (a) corto, 3 cosas;
   - (b) largo, unas 8, porque la escena también se usaría en la tienda y en redes.

   Se ve la escena corriendo: cosas al azar cada 6–16 s, nunca la misma dos veces seguidas, como dice el informe (sección 2 y guion).
7. **Qué cosas pasan.** Interruptores que encienden o apagan cada cosa en la escena de la pregunta 6:
   - adentro (recomendadas): yigüirro, nube, bici del panadero, zaguate, cortina, luz de ventana;
   - afuera, apagadas, con su razón en una línea: camión del gas, tucán, perezoso, carreta, «Pura Vida».
8. **El carrito en toda la app (E).** Tres cuadros (bienvenida: llega; camino: va por la carretera; deuda pagada: se parquea):
   - (a) solo la bienvenida ahora;
   - (b) también camino y deuda pagada, después.

**Mis recomendaciones** (se marcan con una etiqueta chica, «Recomendada», no preseleccionadas): 1b · 2a · 3a · 4a · 5b · 6b · 7 las seis de adentro · 8a.
- La 4a es la recomendación del autor del informe: menos movimiento.
- La 5b viene del informe: así no se abre la duda de si un color de CSS es «dibujar». Ojo: la convención de los prompts pide fondo transparente.

## Regla 8: lo que no existe se muestra como caja punteada
- El carrito, la calle, el yigüirro, la nube, la bici, el zaguate, la cortina, la luz de la ventana y la puerta abierta **no tienen arte todavía**.
  - Van como **cajas con borde punteado y su nombre adentro** (por ejemplo «carrito · arte pendiente»).
  - Se mueven como se movería la pieza.
  - **Nada de dibujarlas**, ni con formas ni con SVG que imiten la cosa.
  - La página lo dice arriba en una línea: «Las cajas punteadas son lugares para arte que todavía no existe; lo dibuja ChatGPT después».
- **Lo que sí existe se usa de verdad:**
  - la casa aprobada de día y de noche (`arte/aprobadas/1-nuevas-11-dia/house-day.png`, `arte/aprobadas/2-nuevas-11-noche/house-night.png`), achicada para la página;
  - si se puede sin tocar `app/` ni `arte/`, las piezas que se mueven hoy (mecedora, arbusto, agave), con la lógica de `herramientas/casa_v740.py` escribiendo en el scratchpad;
  - el logo SVG y los textos de la bienvenida, sacados de una copia sin la línea WEBP.

## Reglas
- No toqués `app/`, `pruebas/`, `servidor/`, `arte/` ni el spec. No abras ningún `.xlsx`. No hagas commit.
- **Nunca imprimas la línea `const WEBP=`.** Buscá en `grep -v '^const WEBP=' … > copia.sinwebp.html`.
- Colores de la página: los tokens de la interfaz (`:root` de la app, claro y oscuro); nada de colores nuevos. El cielo de 5b usa un color de la paleta del arte (celeste #DBE5F1 de día) y se dice cuál.
- **Contrato del visor:**
  - sin `<html>`, `<head>` ni `<body>`;
  - `<title>` arriba;
  - claro y oscuro con `prefers-color-scheme` y `data-theme`;
  - sin descargas;
  - `localStorage` solo con try/catch;
  - 16 MB o menos (apuntar a menos de 2 MB, con las imágenes achicadas en WebP o JPEG);
  - nada fuera de pantalla a 320, 360 y 390;
  - botones de 44 × 44 o más;
  - «reducir movimiento»: animaciones quietas, con el cuadro final.
- «Copiar mis respuestas»: `navigator.clipboard.writeText` dentro del toque, y si falla, seleccionar el texto.
- Español de Costa Rica con voseo, frases cortas.
