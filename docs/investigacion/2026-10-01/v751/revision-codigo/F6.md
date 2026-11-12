# F6: el arreglo R4-03 no cubre «Ya lo pagué», «Todavía no lo pagué» ni «Me cayó plata extra»

**Veredicto: confirmado. No es regresión de v7.51 (v7.50 hace lo mismo). Gravedad baja.**
Lo verifiqué en el commit 67d7f8bba6e05e41e0e3d372132d7a991f5ab5bd, en el worktree `wf_9fce0d22-9d9-6`, con el HEAD separado.

## Qué dice el hallazgo
R4-03 cubre cuatro botones: guardar la deuda, «Ya pagué», «Quitar» y guardar un gasto del año. Si el registro ya no está, la hoja se cierra. Quedaron fuera tres botones:
- `yearly-paid` y `yearly-unpaid` (línea 2127): hacen `if(!y)break;` y la hoja queda abierta.
- `extraConfirm` (línea 1580): sale sin decir nada si la deuda ya no está (`!d`).

## Código
- **Línea 2127, HEAD:** `case 'yearly-paid':case 'yearly-unpaid':{const y=S.yearly.find(x=>x.id===id);if(!y)break;…`
  En v7.50 (9666926, línea 2088) la línea es idéntica. v7.51 no la tocó.
- **`extraConfirm`, HEAD línea 1580:** `if(!(v>0)||!d||!isFinite(cents(v)))return;`
  Idéntico en v7.50 (línea 1563).
- **R4-03 (commit 2109ddd)** sí cambió `payConfirm`, `debtSave`, `debtRemove` y `yearly-save`.
  El informe del integrador (`R4-03/arreglo.md`) dice que dejó `extraConfirm` a propósito porque «un aviso pide texto nuevo (decisión de Wilmer, R8-04)».
  No menciona `yearly-paid` ni `yearly-unpaid`.
- **El revisor R4** ya lo había anotado (`docs/investigacion/2026-09-30/revision-codigo/R4.md:42`): «`extraConfirm` (1557) sí revisa `!d`, pero sale sin decir nada».
- **El spec dice** (nota v7.51, línea 967): «guardar o quitar en una hoja de algo que el otro teléfono ya borró cierra la hoja, sin error, sin preguntar y sin devolverlo a los otros teléfonos».
  Estos tres botones no lo cumplen.

## ¿El escenario puede pasar de verdad?
Sí. No hace falta ningún dato malo, solo dos teléfonos conectados.
1. A abre la hoja de un gasto del año, o «Me cayó plata extra».
2. A sale a otra app, por ejemplo a la del banco para pagar el marchamo.
3. Mientras tanto, B quita ese gasto o esa deuda.
4. Al volver, A sincroniza (`visibilitychange` → `syncNow`). `applyShared` borra el registro de `S`.
5. `render(true)` no cierra hojas (v7.43, syn-13). La hoja sigue mostrando el registro que ya no existe.

## Reproducción (`repro.py`)
- Dos teléfonos de verdad con `servidor/local.mjs` en un puerto al azar.
- Reloj fijo en 2026-09-30, Chromium 1194, 390×844.
- Datos de `sample()`. B se une con la clave de rescate.
- B quita con los botones reales de su hoja (`yearly-remove`, `debtRemove` + confirmar).

Salidas: `head.out` (HEAD) y `v750.out` (v7.50). Los valores son idénticos en las dos versiones:

| caso | hoja abierta después de tocar | errores de consola | el registro en A | otros datos |
|---|---|---|---|---|
| «Ya lo pagué» de Marchamo (y1), quitado en B | **true**, sigue diciendo «Marchamo» | [] | no está | tocar fuera (la sombra) sí la cierra |
| «Todavía no lo pagué» de Riteve (y2, pagado), quitado en B | **true**, sigue diciendo «Riteve» | [] | no está | |
| «Me cayó plata extra»: d1 elegida, 10.000 escritos, d1 quitada en B | **true**, también al segundo toque | [] | no está | pagos 5→5; el menú sigue ofreciendo `d1,d2,d3`; la vista previa sigue diciendo «Bajan ₡10,000 de Tarjeta BAC» |
| control: «Ya lo pagué» de y3, que sigue vivo | true (normal: la hoja se vuelve a dibujar como pagada) | [] | `paid` puesto | aviso «Listo: Regalos de diciembre pagado ✓.» |
| control: extra a d2, que sigue viva | false | [] | | pagos 5→6 |

Al final A y B quedan con el mismo plan (`mismo_plan=true`). En los tres casos no se guarda nada ni vuelve nada al otro teléfono.

**Matiz al hallazgo.** Dice «la hoja queda trabada abierta». No se traba: se cierra tocando fuera, arrastrando o con atrás. Lo que sí pasa es que el botón principal no hace nada. Tampoco sale un aviso ni hay error de consola. Es lo mismo que R4-03 arregló para los otros cuatro botones, solo que sin el `TypeError`.

## Arreglo (`parche.diff`, 2 líneas en `app/index.html`)
Es el mismo patrón de R4-03: si el registro ya no está, `closeSheet(true);render(true);` y se sale sin guardar. Cada línea lleva su comentario `/* v7.51 · F6 · … */`.
- **`yearly-paid` y `yearly-unpaid`:** `if(!y){closeSheet(true);render(true);break;}`
- **`extraConfirm`:** `if(!d){closeSheet(true);render(true);return;}` antes de revisar el monto.
  Es el mismo orden que `payConfirm` en R4-03. Si la deuda ya no está, cerrar no depende de lo escrito.
  `!d` solo pasa cuando quitaron la deuda con la hoja abierta: `shExtra` no abre si no hay deudas vivas, y el menú se arma con deudas que existen.

Reglas:
- Sin texto nuevo: no toca el I18N, y la paridad sigue en 784 = 784.
- No pone texto del usuario en HTML.
- `grep -c '(?<'` da 0.
- Las dos ediciones se hicieron con texto único (1 aparición cada uno).

## Prueba (`prueba.py`, usa assert)
Es `repro.py` con asserts:
- Las tres hojas se cierran, sin errores.
- No se guarda ningún pago y nada vuelve.
- Los dos controles funcionan igual que antes.
- `mismo_plan=true`, y B termina con `gastos==['y3']` y sin d1.

| versión | EXIT | por qué |
|---|---|---|
| HEAD 67d7f8b sin el parche (`head.html`) | 1 | AssertionError en `ya_lo_pague`: `hoja_abierta: True` (`prueba_head.out`) |
| v7.50 9666926 (`v750.html`) | 1 | la misma AssertionError (`prueba_v750.out`) |
| HEAD con el parche | 0 | «OK F6»; las tres hojas cerradas, `errores: []`, pagos 5=5, controles bien (`prueba_parche.out`) |

## Pruebas de la zona con el parche (leí cada valor)
| prueba | EXIT | qué dice |
|---|---|---|
| `invariantes.py` | 0 | i1–i8 true, `i6_leaks: []`, i18n 784 = 784, deshacer ok, `errors: []` |
| `v729test.py` (hoja de gasto del año y de deuda) | 0 | 88 true, 0 false, sin errores |
| `v725test.py` | 0 | 89 true, 0 false, sin errores |
| `v710.py` («Me cayó plata extra» y hojas) | 0 | `extra_lowers_balance`, `extra_flag` y `done_state_extra` true. Los 9 false son `*_insurance_shown` donde no va póliza (esperado). Errores a 390/360/320: [] |
| `syncfix.py` | 0 | 80 true, 0 false |
| `synctest.py` | 0 | 39 true, 0 false, `errors: []` |
| `campostest.py` | 0 | 20 true y 11 false (6 `okShared`, 4 `malo`, 1 `dice_ya_anotaste`: rechazos esperados), `errores_consola: []`. Corrí también contra HEAD sin el parche (`campostest_head.out`): salida idéntica (`diff` vacío) |
| `pruebas/v751/r4-03.py` | 0 | los 4 casos y los 3 controles igual que en el informe de R4-03 (`baja=22000`, `pagos 6=6`, `B_deudas=[]`) |
| `pruebas/v751/v750-7.py` | 0 | `errores_consola: []` |

## ¿Cambia algo que la persona ve?
Marco que **no**, igual que se clasificó R4-03 en CIERRE.md («¿Se ve? No»):
- No hay texto nuevo ni cambio de diseño.
- La conducta es la que la nota v7.51 del spec ya describe para guardar en una hoja de algo borrado.

Hay que decirlo claro igual: antes el botón no hacía nada, y ahora la hoja se cierra. Si Wilmer prefiere otra cosa, hay dos opciones:
- **(a) Avisar** «Ese gasto / esa deuda ya no está». Pide texto nuevo en ES y EN y su decisión; es lo que R8-04 dejó abierto.
- **(b) En «Me cayó plata extra», volver a dibujar la hoja sin la deuda quitada y conservar el monto.** Lo descarto: el menú pasaría a otra deuda sin que la persona lo note, y podría anotar el pago donde no era.

## No toqué
- `app/sw.js`: el caché ya está en v7.51.
- La vista previa vieja de «Me cayó plata extra» mientras la hoja sigue abierta. Pasa lo mismo con «Ya pagué» en R4-03.
- No busqué otros botones con el mismo patrón, como «Cambiar» o el historial dentro de la hoja de una deuda quitada.

## Archivos
Todos en `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/v751/cr/F6/`:
- `repro.py`, `head.out`, `v750.out`
- `prueba.py`, `prueba_head.out`, `prueba_v750.out`, `prueba_parche.out`
- `parche.diff`
- `invariantes.out`, `v729test.out`, `v725test.out`, `v710.out`, `syncfix.out`, `synctest.out`, `campostest.out`, `campostest_head.out`, `r4-03.out`, `v750-7.out`
- `head.html` y `v750.html`: las dos versiones sin el parche.

## Cómo llegué aquí
- **Supuse** que «volver a la app» se puede simular con `syncNow()`, como en la prueba de R4-03. No disparé un `visibilitychange` real.
- **Pesé más:**
  - que el código de v7.50 y el de HEAD sean idénticos en esas dos líneas, comprobado leyendo y corriendo;
  - que la prueba distinga sin parche y con parche.
- **Dudas:**
  - Clasificar como «no se ve» que la hoja se cierre es discutible. Sigo el criterio que el proyecto ya usó para R4-03.
  - Corrí todo en Chromium de escritorio, no en iPhone.
- **Sesgo posible:** tomé el patrón de R4-03 como el correcto porque ya está en el spec. Wilmer todavía no ha dicho si prefiere un aviso.
