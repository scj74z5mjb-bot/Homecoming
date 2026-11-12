# R7-06 · adversario 1 · veredicto: APROBADO

Parche: `scratchpad/v751/R7-06/parche.diff` (3 líneas en `app/index.html` + `pruebas/v751/r7-06.py`).
Worktree: `/home/user/Homecoming/.claude/worktrees/wf_781f4aea-675-41`, puesto en `7e2ce8c` (punta de `claude/dreamy-faraday-wt46rh` hoy; el arreglador dijo 6ed1d74, el commit de encima es solo spec).
Copia del parche aplicado: `scratchpad/v751/R7-06/adversario-1.diff`.

## 1. Aplica limpio
`git apply --check` → OK sobre 7e2ce8c. Hunks solo en la línea 297 (CSS) y 1465–1466 (`ask`/`answer`). El diccionario I18N (383–1087) no se toca: cero claves nuevas, cero textos cambiados.

Ojo: el worktree venía parado en `f4146a1` («Add files via upload», rama vieja) y ahí el parche NO aplica (el `ask` de esa versión no tiene `endTour` ni `navSync`). Lo reseteé a la punta de la rama. No es culpa del parche.

## 2. ¿Arregla lo del hallazgo?
Sí. Reproduje el caso original con la prueba nueva contra el `index.html` sin parche: falla en b1 con `elemento: 'dName'` (el campo «Nombre» sigue vivo bajo la confirmación). Con el parche pasan los 7 casos (b1–b7) sin errores de consola: `elementFromPoint` sobre «Nombre» da `shade`, teclear «XX» no escribe, arrastrar la hoja no la cierra ni deja la confirmación sola, tocar el fondo responde «no», «Quitar» sigue quitando y el fondo vuelve a z 20.

## 3. Alrededor
- `pruebas/invariantes.py`: 8 invariantes true, I18N es 779 = en 779, deshacer ok, «confirm cancel» `{'open': True, 'still': 3}`, errors `[]`.
- `pruebas/journey.py`: todo true, `toggle_failures: []`, `errors: []`, exit 0.
- `pruebas/v727test.py` (hojas, confirmación de datos de ejemplo `demo_changed_asks_first`, `demo_confirm_yes_loads`): todo true, `errors_*: []`, exit 0.
Logs en `scratchpad/v751/R7-06/adv1-*.log`.

## 4. Reglas
- `grep -c '(?<' app/*.html` → 0 en los cuatro.
- Sin texto nuevo ni cambiado (hunks fuera del I18N; paridad 779/779).
- `esc()`: el parche no mete texto de usuario en HTML (solo `classList`).
- Edición ambigua: ninguna; `ask`/`answer` son únicas (`^function ask(`, `^function answer(` una vez cada una).
- Matemática: no la toca; no corrí mathcheck.
- `sw.js` sin tocar (correcto para un parche; el caché lo sube quien junte v7.51).

## 5. Casos borde que probé yo (`adv1_bordes.py`, 390 y 320, noche, reloj fijo, assert)
- e1 noche 390: sobre «Nombre» → `shade`; sobre «Cancelar»/«Quitar» → los botones; z 22. Captura `adv1_390_noche.png`: la hoja queda oscurecida y la confirmación encima.
- e2 atrás del navegador con la confirmación abierta: cierra solo la confirmación, `body.asking` se va, la hoja queda, z vuelve a 20.
- e9 después de cancelar la hoja sigue viva: se escribe en «Nombre» («Tarjeta BACZ»).
- e5 dos `ask` seguidos: la primera resuelve «no», la clase sigue mientras la segunda está abierta, y se va al responder.
- e6 teclado (observación): Tab desde «Cancelar» va a «Quitar» y luego al body; no entra a la hoja en Chromium.
- e7 recargar con la confirmación abierta: nada queda pegado (`asking` false, shade cerrado, 3 deudas).
- e3 `ask` desde una hoja (como Ajustes → datos de ejemplo) y responder «sí»: clase fuera, hoja y fondo quedan como antes, z 20.
- e4 confirmación sin hoja (Deshacer en Hoy): z 22 mientras pregunta, fondo se va al responder.
- e12 sin deudas, «Borrar todo» desde una hoja: fondo tapa, hoja queda al cancelar.
- e8 320 noche: arrastrar la hoja 200 px con la confirmación abierta no la cierra; tocar «Cancelar» con el dedo funciona. Captura `adv1_320_noche.png`.
- Otro teléfono: `sy_join_replace` sale desde la bienvenida, que no tiene z-index; el fondo ya la tapaba a 20 y la sigue tapando a 22. No cambia nada. Datos de ejemplo: cubierto por v727test.

Todos los `errores: []`.

## Observaciones (no frenan)
- El efecto visible del arreglo es que la hoja se oscurece bajo el fondo mientras se pregunta. Es justo lo que pide el hallazgo («todo lo demás debería quedar oscurecido e inactivo») y usa el fondo que ya existe; no hay texto ni diseño nuevo.
- Entre 22 y 26 no hay nada más (`.tour-hole` 28, `.tour` 29, `.toast` 30), así que el fondo no tapa nada que no deba.
- R7.md proponía la prueba en `invariantes.py`; el arreglador la puso en `pruebas/v751/r7-06.py`. Da igual mientras entre a la lista de CLAUDE.md al cerrar v7.51.

## Cómo llegué aquí
Supuse que la rama de referencia es la punta actual (7e2ce8c) y no 6ed1d74; la diferencia es un commit de spec. Pesé más reproducir el fallo sin el parche y leer cada valor de las tres pruebas existentes que leer el CSS a ojo. Dudas: el caso e13 (recorrido + ask) no arrancó el recorrido en mi script (`tourI` ya era −1), así que esa rama solo la verifico por código (no cambió). Sesgo posible: el arreglo es exactamente el que propuso R7, y eso me inclina a aprobarlo; traté de compensar con los bordes (atrás, recargar, dos ask, 320 noche, sin deudas).
