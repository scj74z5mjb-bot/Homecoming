# Orden hasta la beta (después de v7.57)

Propuesta. Cada paso espera las respuestas de Wilmer que se nombran. Sin horas ni fechas: no hay base para estimarlas (regla del 3 oct). Preguntas 1–8 y H1–H5 = `para-wilmer.md` y `spec-borrador.md`.

**Cada versión cierra igual:**
- spec antes que código (6l U);
- un commit por cambio;
- pruebas escritas por otro agente, vistas fallar;
- caché arriba;
- la suite completa leída valor por valor;
- `revisor-iphone` si algo se ve distinto;
- `revisor-entrega`;
- el respaldo de v7.16 (`beta5/p13/prueba.py`) restaurado otra vez en esa versión.

Después va a `beta-prueba` (`https://beta-prueba--nacatamal.netlify.app`) y pasa a `beta` cuando Wilmer dice que sí.

| Paso | Qué entra | Necesita |
|---|---|---|
| **0 · Vos, hoy** | Las **3 pruebas del iPhone** en `deploy-preview-1--nacatamal.netlify.app`, sin tocar el respaldo. Después, Netlify (pasos 2–6 de `para-wilmer.md`; Deploy Previews en None **después** de las pruebas). El cuadro 5508 del BCCR. Preguntas 1–8. Las 4 preguntas al barbero. Las «a» de W1–W11 (o lo que elijás); W3, W8 y W10 con las capturas de `beta5/capturas/` | Tus respuestas |
| **0 · Yo** | Copiar `beta5/` (informes, escépticos, `critica.md`, `revisor.md`, `comprobado.md`, `p13/`) y `capturas/` (W3, W8, W10) a `docs/investigacion/2026-10-06/beta5/`. Pegar 6l U en el spec. Con el resultado de la prueba 1, agregar a BITÁCORA la fuente de la lección 14 (webkit.org/tracking-prevention, 2020) y si sigue valiendo en iOS 26/27. Pasada en Chromium con agente de Android (U3, prueba 10) | Nada |
| **1 · `beta-prueba`, solo para vos** | v7.57 tal cual, con dos cosas: `sync.mjs` que elige la bóveda por `context.deploy.context` y pone `x-hc-boveda` (U1), y sin `presupuesto.html` (H2). **GET a `beta--` y `beta-prueba--`** antes de usar el respaldo: los dos tienen que decir `boveda-beta`; si no, no se usa. Producción y la vista previa no se pueden comprobar con GET hasta tener el código nuevo (producción no tiene función; la vista previa corre v7.51 y se apaga en el paso 0): eso lo cubre la prueba 1 de U1. Ahí se corre el guion de servidor contra `boveda-beta`, sin personas. En tu iPhone: lo de v7.57 (6, 7, 10, la tira de 4, el candado T4c, Ajustes a pantalla completa T4d), instalar, sin internet, subir de versión, atrás, 4G. W3 y W10 no se ven en tu teléfono (440 px de ancho, más alto que 740): se deciden con las capturas en el paso 0; si T6 A quitó el recibo, W10 sobra. Con tu sí pasa a `beta`, todavía solo para vos | Netlify listo, tu permiso para las ramas |
| **v7.58 · Textos** | Lo de 6l S planeado para esta versión (1 hoja, 9, D10, D3, D8, D7 frase, D6, 11/T7, D5). **W4, W5, W6** (textos). **W8** (la píldora esquiva el título). En el spec: **W3** y **W7** (solo cambia la frase) | Tus respuestas T y P, W3–W8 |
| **v7.59 · Matemática** | Lo de 6l S (8, pago a medias, D1, D7 fila), **W1 y W2**, y **U2** con su párrafo «Con 6l S» (dos pagos a medias, D1 con interés), `RATE_CAP_HASTA` y el caso nuevo de `mathcheck.py` | Pregunta 2, W1, W2, la fila del BCCR |
| **v7.60 · M** | Montos con separador de miles mientras se escriben (6l M, ya decidido). Va antes de la beta para que nadie la vea cambiar a la mitad | — |
| **v7.61 · No perder datos** | U3 (pantalla de la bienvenida en sus tres versiones, prefijo `inst_`, tarjetas, `bkAt` y `nudge`, `okFile`, «Tengo una copia guardada»). Además, U1: el respaldo escondido con `SW_RESPALDO` (se va también `sy_install`) | Preguntas 1 y 3, y tus 3 pruebas (pasos y nombres de botones) |
| **v7.62 · Ingreso sin día fijo** | U5 en **una** variante (D por día o S por semana, según el barbero): modo `free`, la puerta en la bienvenida, Ajustes, textos `_nf`, regla `NEW_KEYS` (excepción a syn-09), .ics que cancela | Preguntas 7 y 8 y las respuestas del barbero |
| **v7.63 · Lista para la beta** | U4: «Contanos», `APP_V`, la guía y la encuesta al día, el plan de pruebas al día (incluida la l. 279 y «5 a 8 personas, 1 con Android»). Va de último porque la guía y la encuesta describen la app terminada | Preguntas 4–6 |
| **Ensayo** | Vos, en tu iPhone, con la URL final de `beta`: el recorrido completo como persona nueva; `whatsapp://` y `wa.me` desde la app instalada. **Un Android prestado:** abrir desde WhatsApp, instalar y «Contanos» | Tu tiempo y un Android |
| **Beta** | 5 a 8 personas (plan de pruebas). Desde aquí, todo arreglo pasa por `beta-prueba` antes de `beta` | Tu sí |

**W1–W11, dónde queda cada una (recomendadas: las «a» del cierre de v7.56):**
- W1, W2 → v7.59 (cambian números).
- W3 → paso 0 con la captura de Chromium a 375×667 (en tu teléfono no pasa) y v7.58 (frase del spec).
- W4, W5, W6 → v7.58 (textos).
- W7 → v7.58, solo la frase del spec; el código ya hace lo de la «a».
- W8 → v7.58.
- W9 → nada que construir con la «a».
- W10 → paso 0 con la captura de Chromium a 320 (en tu teléfono no pasa); nada que construir.
- W11 → después de la primera tanda.

**Por qué este orden:**
- **Las pruebas del iPhone van hoy:** no dependen de Netlify ni de la rama `beta`, y deciden la pregunta 3. Tienen que ir antes de apagar las vistas previas.
- **La matemática va antes que lo nuevo** (regla 10). El interés y W1/W2 cambian números que la guía y la encuesta van a nombrar.
- **M va antes de la beta:** cambia cómo se escribe cada monto.
- **No perder datos va antes que el ingreso:** le toca a todos.
- **El ingreso va casi al final:** toca la fusión del respaldo y espera al barbero.
- **«Contanos», la guía y la encuesta van de últimas:** describen la app terminada.

**Si algo se atrasa:**
- Si el barbero no contesta o U5 no pasa la revisión, la beta sale con v7.61 + U4, y la primera tanda se hace con personas que tienen día de pago. El barbero entra en la segunda.
- Nada más se salta.

**Antes de pasar cualquier cosa a `main`:** `BETA=false` (U4, prueba 2 sobre lo que va a `main`), y mirar Usage en Netlify.

**Queda para después de la primera tanda:**
- respaldo con los paquetes 3–4 y el abogado;
- la prueba con 5 parejas;
- quincena y semana con su propio día de pago (salvo que elijás la C de la pregunta 7);
- `payday:30` para todos al salir de la bienvenida;
- W11;
- los stickers que faltan;
- dominó o bolinchas;
- «setiembre» o «septiembre»;
- el presupuesto PRO.

**Fecha que no se mueve:** la tasa «No la sé» se actualiza en enero de 2027. Desde v7.59, una prueba falla sola si pasa la fecha (`RATE_CAP_HASTA`). Si la beta sigue en enero, eso bloquea.

**Skills (regla 11):** no se usó ninguno. Los de la lista son para páginas, documentos con conector, hojas, presentaciones, gráficos o código; estos tres archivos son propuestas en markdown para pegar en el spec.

---

## Lo que no apliqué y por qué

- **Crítica 11, solo en parte.** La crítica pedía `boveda-beta` para todo lo que no es producción. Usé lo de `comprobado.md` §1: `production` → `boveda`, `branch-deploy` → `boveda-beta`, todo lo demás → `boveda-prueba`. Motivo: con la versión de la crítica, la vista previa de cualquier PR escribiría en la bóveda de la beta. Lo demás del punto sí: sin `HC_BOVEDA`, sin paso de Wilmer, con un GET antes de usarlo. El valor exacto del contexto en la nube sigue **no comprobado**.
- **Crítica 10, no.** Pedía decir que «Safari e instalada guardan aparte» era de segunda mano y corregir la lección 14 y la l. 279 del plan. La fuente primaria dice lo contrario: webkit.org/tracking-prevention, sección «Home Screen Web Application Domain Exempt From ITP»: «the website data of home screen web applications is kept isolated from Safari» (Apple, 2020; abierta el 6 oct, `revisor-r2.md` 1). Lo único sin comprobar es si sigue en iOS 26/27: lo decide la prueba 1. La lección 14 y la l. 279 se quedan.
- **Crítica 1, con otra base.** Pedía «El 29 de setiembre dijiste que el respaldo iba abierto». No es cita de Wilmer: dijo «sí a la opción B y construyamos inmediato» (spec 6j l. 636, BITÁCORA l. 375); lo de «abierto» lo agregó el spec y habla de no cobrar. La pregunta 1 dice «el spec lo deja abierto» y U1 corrige 6j l. 636 (no 637).
- **Crítica 5, W10 al paso 1, no.** El iPhone de Wilmer es un 17 Pro Max (440 pt, BITÁCORA l. 538): W3 (menos de ~740 px de alto) y W10 (menos de 360 px) no se ven ahí. Se deciden con capturas de Chromium (`beta5/capturas/`).
- **Crítica 14, a medias.** La fuente oficial (cuadro 5508 del BCCR) no abrió desde aquí (`comprobado.md` §3). Se dice «no comprobado» y se le pide a Wilmer que lo mire en su teléfono. La prueba de `RATE_CAP_HASTA` sí entra.
- **Crítica 2, con una elección:** escribí las dos variantes completas (D y S), pero la base es D, por día, porque Wilmer ya dijo «gana diario» (revisor 2). La respuesta del barbero solo confirma.
- **Revisor 9 (`rem_hint_nf`):** apliqué «Agregá», y el inglés pasa a «Add» para que diga lo mismo. Ojo: el `rem_hint` de hoy dice «Agrega…» / «Adds…» porque describe el botón (tercera persona, no tuteo). No es un error del texto actual; la clave nueva queda en imperativo.
- **Revisor 8 (fuentes a un archivo aparte):** no. La tarea pide las fuentes en `para-wilmer.md`; quedaron en una tabla corta de 9 filas.
- **Crítica 15, con otra cifra.** La crítica pedía «con el cargo del 1 %, unos ₡125,000». Esa cifra mezcla dos bases: el interés sobre el saldo del mes (que da los ₡96,314 y es lo que hace el motor) y el 4 % sobre el saldo después del pago (p2-interes-esceptico.md R2). Rehecho con una sola base (3 % + 1 % sobre el saldo del mes, mínimo ₡55,500, 12 meses, redondeo al colón por mes): **₡158,709**. Puse «unos ₡159,000» en `para-wilmer.md` (pregunta 2) y en el spec, y que sobre qué saldo cobra BAC el 1 % no está comprobado. La frase «se queda corto ≈20 %» del spec pasó a «un cuarto» (₡6,200 de ₡24,800 en el primer mes), con la misma base.
- **Revisor r1, 1 (GET):** aplicado. El GET es en dos enlaces (`beta` y `beta-prueba`, los dos `boveda-beta`); producción y vista previa no se comprueban así hasta tener el código nuevo. Lo de producción → `boveda` lo cubre la prueba 1 de U1, con `getStore` falso.
- **`comprobado.md`:** el contexto de Netlify quedó **mitad comprobado** (de dónde sale el valor, sí; qué dice en la nube, no). Igual se quitó el paso de `HC_BOVEDA`: no hace falta, porque el GET en `beta-prueba` lo comprueba antes de usar nada. El archivo de v7.16 entra en v7.56 (Chromium): dicho en `para-wilmer.md` §1.5 y en la prueba 4 de U1. El BCCR no abrió: queda para Wilmer.
