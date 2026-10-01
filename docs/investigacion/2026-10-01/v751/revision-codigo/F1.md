# F1 · «NaN de undefined de» en Progreso → Historial

Veredicto: **confirmado**. Es regresión de v7.51 en el historial de Progreso. Gravedad **baja**. El parche no cambia nada visible con fechas buenas.

## Qué dice el hallazgo
En `app/index.html:1444` (commit 67d7f8b), el historial de Progreso pasó de `esc(p.date)` a `fmtLong(p.date)`. `fmtLong` supone AAAA-MM-DD. Una fecha vacía o con otro formato da «NaN de undefined de …».

## Código
- `fmtLong` (línea 1354): `const [y,m,d]=iso.split('-')`, sin revisar el formato. Con `''`, d y m quedan en undefined: `+d` es NaN y `monthName(NaN)` es undefined.
- Lo introdujo 7120610 (R2-09, «el historial dice 15 de septiembre de 2026»). En 9666926 (v7.50) la fila decía `<small>${esc(p.date)}</small>`.
- La hoja de la deuda (`shHist`, línea 1586) ya usaba `fmtLong(p.date)` en v7.50. Ahí el defecto ya existía.

## ¿El dato malo existe de verdad?
Sí. Puede llegar por tres caminos:
1. **Guardado por versiones viejas.** De v7.16 a v7.25 (26 y 27 de setiembre de 2026), los pagos se guardaban con `date:$('pDate').value`, sin `okDate`. b67e7dd (v7.26) agregó `okDate`. Si se borraba el campo, quedaba `''`. Eso pasa en Chrome de Android con «Borrar» o en Chrome de escritorio borrando las partes. En iPhone no lo comprobé. En un navegador sin selector de fecha quedaba, por ejemplo, «29/09/2026». Lo documenta `docs/investigacion/2026-09-29/v745-verificacion.md` (R2 y T3; T3 ya anotaba «fecha '' → NaN…»).
2. **Ninguna migración lo limpia.** `load()` solo pasa por `cleanPays` y `normPlan`, y ninguna toca fechas. La reproducción lo muestra: después de recargar, las fechas siguen `''`, `2026/9/15`, `29/09/2026` y `15.9.2026`.
3. **Las validaciones lo aceptan a propósito.** Desde v7.46 (04a43e2, «fechas viejas a mano»), `okShared` acepta `''` (`D=/^(\d{4,6}-\d\d-\d\d)?$/`) y fechas con `/ . -` (`/^\d{1,4}[\/.-]\d{1,2}[\/.-]\d{1,6}$/`). Eso vale para el otro teléfono, la clave de rescate y el archivo, porque `okFile` usa `okShared`. `seguridadtest` lo confirma: `13_validador.fecha_a_mano: true`.

Pasa poco: hacen falta datos de dos días de setiembre con el campo borrado, un archivo viejo o uno editado a mano. Pero el escenario es posible.

## Reproducción (`repro.py`)
`python repro.py RUTA/index.html`, con reloj fijo el 2026-09-30, en es y en.

- **v7.51** (`out_v751.json`), historial de Progreso:
  - es: «NaN de undefined de 29/09/2026», «NaN de undefined de 2026/9/15», «NaN de undefined de 15.9.2026», «NaN de undefined de ».
  - en: «undefined NaN, 29/09/2026», y así con las demás.
  - 4 de 4 filas con NaN, también después de restaurar el archivo.
  - `okFile` lo acepta y `okShared` acepta las cuatro fechas.
- **v7.50** (`out_v750.json`):
  - El historial muestra la fecha tal cual («29/09/2026», «2026/9/15», «15.9.2026», «»), con 0 NaN.
  - La hoja de la deuda ya decía «NaN de undefined de 29/09/2026» (defecto anterior).
- Con «15-09-2026», que `dt` acepta, v7.51 dice «2026 de septiembre de 15».

## Arreglo (`parche.diff`, una línea)
`fmtLong` solo da formato si la fecha es año-mes-día con mes 1–12 y día 1–31 (`/^\d{1,6}-\d{1,2}-\d{1,2}$/`, sin lookbehind). Si no, devuelve `esc(s)`: la fecha tal cual, como hacía el historial en v7.50. Con `undefined` ya no se cae.

- Con fechas buenas no cambia nada: «15 de septiembre de 2026» y «September 15, 2026». «2026-9-15» también sigue con formato.
- Arregla de paso la hoja de la deuda, las entradas y salidas del ahorro y la hoja del gasto del año. Las cuatro usan `fmtLong` y ahora dicen lo mismo que el historial.
- No hay texto nuevo, así que no toca I18N. El caché ya está en `homecoming-v7.51` (sin publicar).

¿Cambia algo visible? Con datos normales, no. Con una fecha rota, el historial vuelve a lo de v7.50. En las hojas, «NaN de undefined de 29/09/2026» pasa a «29/09/2026». Lo marco como sin cambio visible, igual que los arreglos «sin NaN» de v7.50.

Queda para Wilmer: con fecha vacía la fila sigue sin fecha, como en v7.50. Mostrar algo como «Sin fecha» requiere un texto nuevo en ES y EN, y su aprobación.

## Prueba (`prueba.py`)
`python prueba.py RUTA/index.html` (desde la raíz del repo, sin argumento, usa `app/index.html`).

| Contra | EXIT | Resultado |
|---|---|---|
| HEAD (67d7f8b) | 1 | AssertionError: «NaN de undefined de » |
| v7.50 | 1 | El historial pasa; falla en la hoja de la deuda («NaN de undefined de 2026/9/15»), que es el defecto anterior |
| Con el parche | 0 | Historial y hoja con la fecha tal cual en es y en; fechas buenas con formato; `fmtLong(undefined)` da `''`; sin errores de consola |

## Pruebas del repo con el parche (`suite/`)
- invariantes: EXIT 0. Todo true, i18n 784/784, `errors: []`.
- v751test: los primeros 36 casos dieron «ok» (incluido R2-09). Lo corté a los 900 s con `timeout`, por lento con otros agentes en paralelo. Corrí aparte los dos que faltaban: v750-8 y v750-9 dieron EXIT 0, `errores_consola: []`.
- v725test, v727test, v729test: EXIT 0, 0 `false`, sin NaN ni undefined, todas las listas de errores vacías.
- seguridadtest: EXIT 0. Los `false` son los datos malos rechazados; `13_validador_ok: true` y `errores_de_pagina: []`.
- campostest: EXIT 0. Los `false` son los rechazos de `okShared`, «malo: false» y a11 sin pagos; coinciden con CIERRE.md. `errores_consola: []`.
- Ninguna lista de errores con contenido en ninguna salida.

## Archivos
- `repro.py`, `out_v750.json`, `out_v751.json`
- `prueba.py`, `prueba_head.txt`, `prueba_v750.txt`, `prueba_parche.txt`
- `parche.diff` (worktree `/home/user/Homecoming/.claude/worktrees/wf_9fce0d22-9d9-1`, sin commit)
- `suite/` con cada salida
