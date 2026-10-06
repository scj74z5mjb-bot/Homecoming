# Orden hasta la beta (después de v7.57)

Propuesta. Cada paso espera las respuestas de Wilmer que se nombran. Sin horas ni fechas: no hay base para estimarlas (regla del 3 oct).

**Cada versión cierra igual:**
- spec antes que código (6l U);
- un commit por cambio;
- pruebas escritas por otro agente, vistas fallar;
- caché arriba;
- la suite completa leída valor por valor;
- `revisor-iphone` si algo se ve distinto;
- `revisor-entrega`.

Después va a la rama `beta-prueba` y pasa a `beta` cuando Wilmer dice que sí.

| Paso | Qué entra | Necesita |
|---|---|---|
| **0 · Vos** | La configuración de Netlify (pasos 1–8 de `para-wilmer.md`). Las preguntas 1–12. Las 3 preguntas al barbero. Las «a» de W1–W11 (o lo que elijás) | Tus respuestas |
| **0 · Yo** | Copiar los informes de `beta5/` a `docs/investigacion/2026-10-06/beta5/` y pegar 6l U en el spec | Nada |
| **1 · Rama `beta`, solo para vos** | v7.57 tal cual, con dos cosas: `sync.mjs` con `HC_BOVEDA` y `'boveda-prueba'` por defecto (U1), y sin `presupuesto.html` (si la pregunta 3 es A). Ahí se corre el guion de servidor contra `boveda-beta`, sin personas. En tu iPhone: las **3 pruebas** de `para-wilmer.md`, instalar, sin internet, subir de versión, atrás, 4G. Y **W3**: mirar el paso 2 del recorrido de Tu plata en tu pantalla | Netlify listo, tu permiso para las ramas |
| **v7.58 · Textos** | Lo de 6l S planeado para esta versión (1 hoja, 9, D10, D3, D8, D7 frase, D6, 11/T7, D5). **W4, W5, W6** (textos). **W8** (la píldora «Más abajo» esquiva el título). En el spec: **W3** y **W7** (solo cambia la frase) | Tus respuestas T y P, W3–W8 |
| **v7.59 · Matemática** | Lo de 6l S (8, pago a medias, D1, D7 fila), **W1 y W2**, y **U2: «Ya pagué» con el interés del mes**, con el caso nuevo de `mathcheck.py` | Pregunta 4, W1, W2 |
| **v7.60 · M** | Montos con separador de miles mientras se escriben (6l M, ya decidido). Va antes de la beta para que nadie la vea cambiar a la mitad | — |
| **v7.61 · No perder datos** | U3 (pantalla de la bienvenida con sus dos versiones, tarjetas, `bkAt` y `nudge`, `okFile`, «Tengo una copia guardada»). Además, U1: el respaldo escondido con `SW_RESPALDO` | Preguntas 2 y 5, y tus 3 pruebas (pasos y nombres de botones) |
| **v7.62 · Ingreso sin día fijo** | U5 (modo `free`, la puerta en la bienvenida, Ajustes, textos `_nf`, regla `NEW_KEYS`, .ics que cancela) | Preguntas 10–12 y las respuestas del barbero |
| **v7.63 · Lista para la beta** | U4: «Contanos», `APP_V`, la guía y la encuesta al día, el plan de pruebas al día. Va de último porque la guía y la encuesta describen la app terminada | Preguntas 6–9 |
| **Ensayo** | Vos, en tu iPhone, con la URL final de `beta`: el recorrido completo como persona nueva. Probar `whatsapp://` y `wa.me` desde la app instalada | Tu tiempo |
| **Beta** | 5 personas (plan de pruebas al día). Desde aquí, todo arreglo pasa por `beta-prueba` antes de `beta` | Tu sí |

**W1–W11, dónde queda cada una (recomendadas: las «a» del cierre de v7.56):**
- W1, W2 → v7.59 (cambian números).
- W3 → paso 1 (mirarlo en tu iPhone) y v7.58 (frase del spec).
- W4, W5, W6 → v7.58 (textos).
- W7 → v7.58, solo la frase del spec; el código ya hace lo de la «a».
- W8 → v7.58.
- W9, W10 → nada que construir con la «a» (se aceptan como están).
- W11 → después de la primera tanda.

**Por qué este orden:**
- **La matemática va antes que lo nuevo** (regla 10). El interés y W1/W2 cambian números que la guía y la encuesta van a nombrar.
- **M va antes de la beta:** cambia cómo se escribe cada monto y no puede cambiar a la mitad de la prueba.
- **No perder datos va antes que el ingreso:** le toca a todos, y depende de tus pruebas en el iPhone.
- **El ingreso va casi al final:** toca la fusión del respaldo y espera al barbero.
- **«Contanos», la guía y la encuesta van de últimas:** describen la app terminada.

**Si algo se atrasa:**
- Si el barbero no contesta o U5 no pasa la revisión, la beta sale con v7.61 + U4, y la primera tanda se hace con personas que tienen día de pago. El barbero entra en la segunda.
- Nada más se salta.

**Queda para después de la primera tanda:**
- respaldo con los paquetes 3–4 y el abogado;
- la prueba con 5 parejas;
- quincena y semana con su propio día de pago (salvo que elijás la C de la pregunta 10);
- `payday:30` para todos al salir de la bienvenida;
- W11;
- los stickers que faltan;
- dominó o bolinchas;
- «setiembre» o «septiembre»;
- el presupuesto PRO.

**Fecha que no se mueve:** la tasa «No la sé» se actualiza en enero de 2027. Si la beta sigue en enero, eso bloquea.
