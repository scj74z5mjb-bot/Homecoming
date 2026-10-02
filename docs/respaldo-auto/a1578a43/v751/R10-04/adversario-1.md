# R10-04 · adversario 1 · APROBADO

Parche: `scratchpad/v751/R10-04/parche.diff`. Rama base: `claude/dreamy-faraday-wt46rh` en `7e2ce8c`.

## Aplica limpio
- Mi worktree venía en `f4146a1` (viejo); lo puse en `7e2ce8c` (punta de la rama hoy). `git apply --check`: limpio. `git apply`: 2 archivos (`app/index.html` 6 líneas, `pruebas/v751/r10-04.py` nuevo).
- Las tres cadenas que reemplaza aparecen UNA vez cada una (grep -c = 1 antes de aplicar): `#confirm`, `#tour`, `function openSheet(html,re,fo){`. `sheetT` no existía (0).
- Copia del parche que verifiqué: `scratchpad/v751/R10-04/adversario-1.diff` (es el mismo diff, sin cambios míos).

## (1) ¿Arregla el hallazgo?
Reproduje con CDP (`Accessibility.getPartialAXTree`, `fetchRelatives:false`):
- Prueba del arreglador `pruebas/v751/r10-04.py`: rc 0, 19 hojas × es/en con `name` = texto del h3, confirmación con `desc` = pregunta y foco en `confirmNo`, recorrido con `name` = título y `desc` = texto, `errores_consola: []`. Salida en `adv-r1004.json`.
- La prueba del arreglador no cubre `shSyncKey` ni los 26 stickers uno por uno. Los probé yo (`adv-borde.py`, `adv-borde2.py`): `shSyncKey` → «Tu clave de rescate»; los 26 `shStk` tienen h3 y `aria-labelledby="sheetT"` (filtro de los que no → `[]`); `shFund('take')`, `shMethod('snowball')`, `shHist(id,0)`, `shSettings('salary')`, `shDebt(id,'apr')`, `shPay`: todos con nombre.
- Las 20 llamadas a `openSheet` del código traen `<h3>` (las revisé con grep); la rama «sin h3 → quita el atributo» solo la ejercité a mano (`openSheet('<p>…</p>')` → `aria-labelledby` null, name ''). Un h3 con id propio no se pisa (`miId`). Con dos h3 solo el primero recibe `sheetT` (1 id, no duplicados).

## (2) ¿Rompe algo alrededor?
- `invariantes.py`: 8 invariantes `true`, i18n 779/779 ok, undo ok, confirm cancel `open: True, still: 3`, tour ok, `errors: []`.
- `v727test.py` (hojas, atrás con historial, 320 px): los 88 valores `true`, los 10 `errors_*: []`.
- Nada de CSS cambió; el diff en `index.html` son solo atributos ARIA y el bloque en `openSheet`.

## (3) Reglas
- `grep -c '(?<' app/*.html` → 0 en los 4 html.
- I18N antes/después: `es 779 / en 779` y el diccionario completo es idéntico (`JSON.stringify` igual: true). Ni una frase nueva ni cambiada. Sin cambio visible.
- esc(): el nombre de la deuda con `<b>Visa</b> & "x"` sale escapado en el h3 (`&lt;b&gt;…`) y el lector lo lee como texto literal; el parche no mete texto de usuario nuevo en HTML.
- Matemática: el parche no toca números (no corrí mathcheck; no aplica).
- Caché `app/sw.js` sigue en `homecoming-v7.50`: el arreglador lo dice y lo deja para el cierre de v7.51. Correcto para no chocar entre parches, pero hay que subirlo al cerrar.

## (4) Casos borde
- Noche + 320 px: hojas con nombre, sin errores de consola.
- Sin deudas y sin datos de ejemplo (recién después de la bienvenida, 360 px): 13 hojas con nombre (`shDebt()` → «Nueva deuda», `shUntil` → «No alcanza por ₡908,708», etc.).
- Cambiar idioma con la hoja abierta: sigue abierta y el nombre se vuelve a poner (render pasa por `openSheet`).
- Recargar con una hoja abierta: la hoja no vuelve (como siempre), `aria-labelledby` null, no sale de donde estaba (onb false, tour oculto); abrir otra hoja después → nombre correcto.
- Confirmación «Borrar todo»: foco en `confirmNo`, `desc` = la pregunta. El `alertdialog` sigue sin `name`; es lo que pide el hallazgo y un nombre necesitaría texto nuevo (decisión de Wilmer, como anota el arreglador).
- Recorrido de consejos por pestaña (Deudas): nombre «Your plan» + descripción, `aria-live="polite"` intacto.
- Armá tu plan abierto + «¿Qué es?» del paso 4 (`shMethod` con `wiz`): nombre «La más cara primero».
- El otro teléfono: `shSyncJoin`, `shSyncConf`, `shSyncKey` y la hoja del código (`sy_pair_btn`, tiene h3) con nombre. No levanté el servidor: el parche no toca la sincronización.

## Veredicto
Aprobado. Sin evidencia en contra. Dos notas para quien junte: subir el caché al cerrar v7.51; la prueba nueva no incluye `shSyncKey` (yo lo verifiqué a mano, pasa).

## Cómo llegué aquí
Supuse que el árbol de accesibilidad de Chromium es un proxy razonable de VoiceOver (igual que el hallazgo). Pesé más buscar hojas fuera de la lista del arreglador (shSyncKey, los 26 stickers, hojas sin datos) que repetir lo que su prueba ya cubre. Dudas: no probé en iPhone real; la rama «sin h3» no la usa ninguna hoja hoy, así que es código defensivo sin uso. Mi worktree arrancó en un commit viejo y el `apply --check` falló por eso, no por el parche; lo resolví moviéndome a la punta de la rama. Sesgo posible: tres de mis primeras llamadas fallaron por argumentos míos mal puestos (`'#salary'` en vez de `'salary'`, `STK` no existe), no por el parche; las repetí bien antes de opinar.
