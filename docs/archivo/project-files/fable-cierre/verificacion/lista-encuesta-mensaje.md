# Verificación · «lista-encuesta-mensaje» (P010, P119, P112)

9 nov 2026. Verificador independiente. Solo lectura. Fuentes abiertas una por una.
Versión mirada: v7.112 extraída en el scratchpad (proto/v7112). Nada aquí es palabra de Wil salvo lo citado con fecha.

## Hechos del análisis: qué aguanta

Comprobados (13 de 15):
- `index.html` l. 939: `APP_V='7.112'`, `BETA=true`, `FB_PHONE`. Claves `fb_*` en l. 1336 (ES) y l. 1756 (EN). Fila en l. 4004, `shFb()` en l. 4046.
- `tmp-lem/u4.out`: 61 `ok_*` en verdadero, 0 en falso, `"fallan": {}`. En el contenedor solo hay Chromium 1243.
- `encuesta.html` (616002d5, 7 nov): 24 claves en `LABELS`, los 24 campos del formulario están ahí (el único `name` fuera es el `meta viewport`). Cero «alpha», «2.99», «mandan solas», «Presupuesto», «Explorar». `collect()` solo manda lo que está en `LABELS`: la prueba propuesta sí puede fallar.
- `guia.html`: 7 tarjetas, `href="encuesta.html"`, pie «Ajustes → Contanos», sin las tres frases viejas.
- Plan de pruebas (c5713c49, 1 oct): «v7.50 publicada», «Total al mes» 6, «mínimos y cuotas» 10 (5 con mayúscula), «v7.34» 7, «US$2.99» 2.
- Bloque 6b: el diff contra dreamy-faraday-wt46rh son 10 líneas, y son esas.
- En vivo (curl, 9 nov): beta-prueba `/encuesta.html` 200, 9 257 bytes, con las tres frases viejas; la guía de ahí enlaza a `/encuesta`, que da lo mismo. Producción, 200 con las tres frases. Sin `x-robots-tag`. `beta--nacatamal` da 404. beta-prueba en 49e133fd, `homecoming-v7.111`, cero `fb_door` y `APP_V`.
- `netlify.toml`: `publish = "app"`, sin cabeceras. `sw.js` precarga guía y encuesta.
- P089: «Sí, ok, recomendado el 1, está bien» (3 nov 22:28:00Z) aprueba las dos preguntas del nombre. No encontré texto escrito para ellas en ninguna rama.
- Claves `ct_prog_int_t`, `int_save`, `pay_toast` existen con esos textos.

Refutados o a medias:
1. **«Las frases de P112 viven solo en el chat».** Falso. Están en `docs/tablero/para-el-libro.md` (rama claude/tablero, l. 620 y siguientes: 05:47:44Z y 06:05:40Z), en la fila P112 de PENDIENTES y la de 05:42:18Z en el spec, l. 5260. Lo que sí es cierto: no están en ningún documento de narrativa.
2. **«Ahorrar» = ahorro de emergencia** (informe, P112). Wil, 05:45:52Z (spec l. 5260): «como ahorrar esos intereses». El ahorro del mensaje son los intereses, no el ahorro de emergencia.
3. Menor: la nota «no lo toca esta versión» está en la l. 1881 del spec, no dentro de 1789–1877.

## Lo que el análisis no vio

- **La fuente de P1–P18 y R1–R6 (`p4-contanos.md` §7) no está en proto/v7112.** Solo está en dreamy-faraday-wt46rh. Y está escrita contra la v7.56: R1 pregunta por «por semana», que la v7.112 ya no tiene (0 veces). «Aplicar P1–P18» tal cual mete texto viejo en el plan.
- **¿Qué enlace reciben las personas?** U4: «Contanos» solo con `BETA=true`, y `BETA=false` antes de `main`. Wil, 4 nov 06:06:02Z: «a main pensaba, beta o beta prueba solo lo he usado para probar y reportar bugs». Si la beta usa `main`, «Contanos» desaparece. `beta--` da 404. Y a beta-prueba se sube sin esperar su prueba (salvaguarda 5 suspendida, 4 nov 06:04:09Z). Toca K062.
- **P011 y K028 están unidas a P010.** La bienvenida viva ya está en beta-prueba desde la v7.98; VIVA-17 dice que lo que queda «se le pregunta cuando esté en beta-prueba». El análisis no lo nombra.
- La prueba 9 del spec también pide que `pago` siga. La prueba propuesta no lo revisa.
- Fila vecina: la narrativa (l. 145) propone preguntar en la encuesta si se puede citar a la persona. No es palabra de Wil; no entra sin él.
- Las dos preguntas nuevas no caben en «subir con v7.112»: tocan `encuesta.html`, que `sw.js` precarga. Hace falta una versión nueva con el caché arriba (regla 3).

## Veredictos

**P010 · en desacuerdo (a medias).** El reparto es correcto: cuatro de cinco partes están hechas y la que falta es el plan de pruebas. Le faltan tres cosas. Las personas reciben beta-prueba, que se congela durante las sesiones, y nada sube sin la revisión de entrega; eso respeta «Contanos» solo en beta y las palabras de Wil del 4 nov. El plan se pone al día releyendo P1–P18 contra la v7.112, sin copiarlos. Y las preguntas de VIVA-17 (P011) van a Wil junto con las pruebas 11 y 12.

**P119 · de acuerdo.** La vieja sigue publicada y la v7.112 la reemplaza al subir. Lo único nuevo es el texto de las dos preguntas, y eso va a Wil. Las opciones son razonables. Además: versión nueva con el caché arriba, y la casilla «¿Te alcanza?» (E6) ya espera a Wil en el spec.

**P112 · en desacuerdo.** Las frases ya están guardadas en el libro. El entregable más simple es otro: una sección corta en el documento de narrativa (`/mnt/project-files/narrativa/` y la rama claude/narrativa) con las cuatro frases tal cual (05:42:18Z, 05:47:44Z, 06:05:40Z, 06:07:54Z), cada una con su id. Las «promesas» no se mapean con lectura propia, y «ahorrar» se lee como intereses. No necesita a Wil. No bloquea.

## Cómo llegué aquí

- Abrí cada fuente: el código, la salida guardada, curl en vivo y git de cuatro ramas.
- No volví a correr la prueba: conté los resultados de la salida guardada.
- Pesé más lo que las personas reciben de verdad (el enlace y BETA) que el inventario de partes.
- Duda: si «beta» en P010 es un sitio aparte que Wil quiere. No lo encontré escrito.
