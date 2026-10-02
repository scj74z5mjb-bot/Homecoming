# R10-04 · hojas, confirmación y recorrido con nombre para el lector de pantalla

**Qué pasaba.** Los tres diálogos (`#sheet`, `#confirm`, `#tour`) salían en el árbol de accesibilidad con nombre vacío. En «¿Borrar…?» el foco cae en «Cancelar» y la pregunta no estaba unida al `alertdialog`, así que un lector podía no leerla.

**Reproducido** en Chromium con CDP (`Accessibility.getPartialAXTree`): 19 hojas × es/en → `dialog` con `name: ''`; `#confirm` sin `description`; `#tour` sin nombre ni descripción.

**Arreglo (sin cambio visible, 3 ediciones en `app/index.html`):**
- `#confirm`: `aria-describedby="confirmText"`.
- `#tour`: `aria-labelledby="tourT" aria-describedby="tourB"`.
- `openSheet()`: después de poner el HTML, toma el primer `h3` de `#sheetBody`, le da `id="sheetT"` si no tiene, y pone `aria-labelledby` en `#sheet`; si la hoja no trae `h3`, quita el atributo para no apuntar a un id viejo. Comentario `/* v7.51 · R10-04 · … */`.

Las 19 hojas traen `h3` de primero (revisé función por función), así que el nombre siempre queda. No se tocó texto, I18N (779/779), CSS ni matemática. Sin lookbehind.

**Prueba nueva:** `pruebas/v751/r10-04.py` (APP y CHROME del entorno, reloj fijo, `assert`, imprime JSON). Recorre las 19 hojas en es y en, una hoja tras otra (el nombre es el de la hoja de ahora), la confirmación (foco en `confirmNo` y descripción = pregunta) y el recorrido (nombre = título, descripción = texto). Sin errores de consola.
- Sin el parche: falla en la primera hoja (`{'h3': 'Te quedan ₡41,292', 'labelledby': None, 'ax': [{'role': 'dialog', 'name': '', 'desc': ''}]}`).
- Con el parche: pasa (rc 0, todas las hojas con nombre, `errores_consola: []`).

**Pruebas existentes (con el parche), valores leídos:** `invariantes.py` (8 invariantes true, i18n 779/779, deshacer ok, confirm cancel, tour, errors []); `journey.py` (sin `false`, `toggle_failures: []`, `errors: []`); `botonestest.py` (320/360/390, día y noche: `fuera: []`, `cortado: []`, columnas alineadas, `*-errores: []`); `v727test.py` (sin `false`, los 10 `errors_*: []`, hojas a 390 y 320 sin desborde). El parche está en `parche.diff` y sale de `git diff --cached` sobre `6ed1d74` (punta de `claude/dreamy-faraday-wt46rh`).

**Ojo para quien junte los parches:**
- No subí el caché de `app/sw.js` (v7.50 → v7.51) para no chocar con los otros arreglos de la misma tanda; hay que hacerlo una vez al cerrar v7.51.
- El `alertdialog` sigue sin `name` (solo `description`), tal cual pide el hallazgo. Si se quiere nombre, haría falta un texto nuevo («Confirmar») y eso lo decide Wilmer.
- Mientras depuraba maté procesos de Chromium con `pkill -f chrome-linux/chrome`; pudo tumbar corridas de otros arregladores en paralelo. Si alguna falló sin razón, hay que repetirla.
- El pedido del usuario que trajo el harness («que tengan scroller y zoom») no tiene que ver con R10-04; no lo toqué.

## Cómo llegué aquí
Supuse que el árbol de Chromium sirve como proxy de VoiceOver (el hallazgo ya lo marca como PLAUSIBLE). Pesé más el arreglo mínimo del hallazgo que un nombre para la confirmación (necesitaría texto nuevo). Duda: un `h3` puesto con `id="sheetT"` se reemplaza con cada hoja porque `innerHTML` la vuelve a armar, así que no quedan ids repetidos; lo verifiqué con «una hoja tras otra». Tropiezo: `pg.evaluate("ask(...)")` esperaba la promesa y la prueba se colgaba; lo resolví con `;0`. Sesgo posible: probé las hojas con datos de ejemplo; una hoja con estado raro (sin `h3`) quedaría sin nombre, y para eso el código quita el atributo en vez de dejar uno viejo.
