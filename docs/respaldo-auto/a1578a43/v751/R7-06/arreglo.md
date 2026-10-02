# R7-06 · La confirmación no bloqueaba la hoja de abajo — arreglo v7.51

**Estado:** listo (sin texto nuevo; un efecto visible que hay que conocer, abajo).
**Rama base:** `claude/dreamy-faraday-wt46rh` en `6ed1d74`. El parche aplica limpio (verificado con `git apply --check` sobre un índice temporal de esa rama).
**Parche:** `parche.diff` (junto a este informe). **Prueba:** `pruebas/v751/r7-06.py`.

## Qué pasaba
Con una hoja abierta (por ejemplo la de una deuda, «Cambiar»), tocar «Quitar» abre la confirmación. El fondo oscuro (`.shade`, z 20) quedaba **debajo** de la hoja (`.sheet`, z 21), así que la hoja seguía viva: `elementFromPoint` sobre «Nombre» daba `dName`, se podía escribir, arrastrar la hoja hacia abajo (la cerraba y dejaba la confirmación sola) y tocar sus botones.

Reproducido en Chromium 1194, 390×844 y 320×568, reloj fijo 30/9/2026:
- sin parche, `elementFromPoint` en el centro de «Nombre» → `dName` (la prueba falla ahí, código 1);
- sin parche, arrastrar la hoja 240 px con la confirmación abierta → la hoja se cierra y «Quitar» ya no está visible; la confirmación queda sola.

## Qué cambia (3 líneas en `app/index.html`)
1. CSS (después de `.confirm:not(.open)…`, línea 298): `body.asking .shade{z-index:22}` con el comentario `/* v7.51 · R7-06 · … */`.
2. `ask()`: agrega `document.body.classList.add('asking')` al abrir.
3. `answer()`: agrega `document.body.classList.remove('asking')` al responder.

Mientras hay una confirmación, el fondo sube por encima de la hoja (22 > 21) y por debajo de la confirmación (26). Tocar el fondo ya respondía «no» (`case 'close'` → `answer(false)`); eso no cambió. Al responder, el fondo vuelve a 20 y, si no hay hoja, se cierra como antes.

Es el arreglo mínimo que propone R7.md. Sin texto nuevo, sin cambios en I18N, sin matemática (mathcheck: 0 diferencias). Sin lookbehind. `sw.js` no se tocó: el caché (`homecoming-v7.50`) lo sube quien cierre v7.51.

## Efecto visible (para que Wilmer lo sepa)
La hoja queda **oscurecida** mientras la confirmación está abierta, igual que hoy se oscurece la pantalla cuando la confirmación sale sin hoja. Capturas: `despues_light.png`, `despues_dark.png`. No es texto ni diseño nuevo: es el fondo que ya existe haciendo lo mismo en un caso más. Si Wilmer prefiere que la hoja no se oscurezca, la alternativa es `body.asking .sheet{pointer-events:none}` (bloquea toques y arrastre, no oscurece; el toque pasa al fondo y responde «no»), pero deja la hoja «viva» para el teclado y la pantalla sigue diciendo dos cosas a la vez.

## Prueba nueva: `pruebas/v751/r7-06.py`
Mismas convenciones que `campostest.py` (APP desde la ruta del archivo, CHROME del entorno, `assert`, reloj fijo, JSON al final; contexto con toque para mandar toques por CDP).
- **b1** el punto de «Nombre» con la confirmación abierta es `shade`, no `dName`.
- **b2** tocar ahí y teclear «XX»: el nombre no cambia; el toque responde «no»; la hoja y la deuda siguen; el foco no está en el campo.
- **b3** arrastrar la hoja 240 px (toques CDP) con la confirmación abierta: la hoja no se cierra y la confirmación sigue.
- **b4** tocar el fondo arriba de la hoja: la confirmación se cierra, la hoja queda (lo que ya hacía).
- **b5** control: «Quitar» en la confirmación sigue quitando la deuda y cierra todo; el fondo vuelve a z 20 y `body` queda sin clase.
- **b6** control sin hoja: la confirmación sola tapa la pantalla y, al responder, el fondo se va.
- **b7** lo mismo que b2 a 320×568.
- Sin errores de consola.

Sin parche: falla en b1 (`'elemento': 'dName'`, código 1). Con parche: pasa, código 0 (`r7-06_con_parche.json`).

## Pruebas existentes de la zona (leídas, no solo el código de salida)
- `invariantes.py`: 8 invariantes true; i18n es 779 / en 779 ok; deshacer ok; `confirm cancel {'open': True, 'still': 3}`; errors [].
- `journey.py`: todo true; `toggle_failures` []; errors [].
- `v727test.py` (atrás con historial, confirmación, hojas): todo true, listas de errores vacías.
- `v729test.py` (hojas, recorrido, arte): todo true, listas de errores vacías.
- `mathcheck.py`: 240 escenarios, 0 diferencias; 400 nuevos, 0 diferencias; `split_sum_bad` 0.
- `campostest.py` (usa assert): código 0; `errores_consola` []; a11_control, a12 y a14 con los valores esperados.
- `botonestest.py` (usa assert): código 0; ningún botón fuera ni cortado; las únicas «columnas» que reporta son las dos que la prueba ya permite (`term|card>hint methods-line` y `on|>seg`), iguales antes del cambio.
- `v725test.py` (usa assert, reloj fijo; confirmaciones desde hojas y deshacer): código 0; inv1 `sum == budget` (520000) en los 7 escenarios; listas de errores vacías.
- `nametest.py` (usa assert; «Borrar todo» con confirmación): código 0; todo `true`; errores [].

Registros completos en `logs/` junto a este informe. No corrí el resto de la suite (synctest, syncfix, seguridadtest levantan servidor; no tocan capas de la confirmación); eso queda para el cierre de v7.51.

## Cómo llegué aquí
- **Supuse** que la propuesta de R7.md (subir el fondo con una clase en `body`) es la que Wilmer espera, porque el hallazgo la nombra como arreglo mínimo y porque el fondo ya oscurece la pantalla en el caso sin hoja: aquí solo se vuelve consistente.
- **Pesé más** el comportamiento (nada de la hoja recibe toques mientras se pregunta) que la pureza de «sin cambio visible»: el oscurecido es un efecto del mismo fondo, no un diseño nuevo, pero lo dejo dicho y con capturas por si Wilmer lo ve distinto.
- **Dudas:** el teclado externo y los lectores de pantalla siguen pudiendo llegar a la hoja con Tab (eso es R7-08, no este hallazgo). Los toques por CDP simulan el dedo en Chromium; en Safari real el orden de capas es el mismo, pero no lo probé en iPhone.
- **Sesgos posibles:** probé el camino del hallazgo (deuda → Quitar) y dos controles; otras confirmaciones que salen sobre hojas (Borrar todo, Datos de ejemplo, restaurar) usan el mismo `ask()`/`answer()`, así que las cubre el mismo cambio, pero no las recorrí una por una con el dedo.
