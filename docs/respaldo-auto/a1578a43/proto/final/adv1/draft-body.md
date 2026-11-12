## 2. Cambios del prototipo que la unión pisó

**Método.** Recalculé la unión de tres vías de `app/index.html` con `git merge-file --diff3` (prototipo `2d409ae`, base `7e2ce8c`, v7.51 `bbc864a`): da los mismos 32 bloques en conflicto que dice el informe. Después:
- **Fuera de los conflictos**, comparé lo que git une solo contra HEAD: una sola diferencia, la fila de la lista del mes en `shMonth` (`b02af59`, R2-04 a propósito).
- **En los 32 conflictos**, para cada lado (prototipo y v7.51) saqué, carácter por carácter, lo que agregó sobre la base y busqué cada pedazo en lo que quedó en HEAD (`adv1/cbcheck.py`). Lo mismo por función, con las 19 funciones que cambiaron las dos ramas (`adv1/fcheck.py`).
- **Por función**, con las 295 funciones y constantes de primer nivel del script (`adv1/funcs3.py`): 151 no cambian; 76 que solo tocó el prototipo y 42 que solo tocó v7.51 quedan idénticas a su rama; 19 que tocaron las dos están unidas (cada pedazo de cada lado está); `vProgress` queda la del prototipo (R2-09 se aplicó en `dateWords`) e `isOnbDebt` la de v7.51 (el prototipo solo movió un comentario); 5 del prototipo cambian a propósito (tabla de abajo). Ninguna cambió en HEAD sin que la cambiara una rama.
- **Motor:** `simulate`, `rank`, `wizMins`, `planEndLabel`, `cuoEnding`, `cuoEnd` y `cuoLeft` son las del prototipo, byte por byte; `num`, `freeCash` y `csv` son las de v7.51 (el prototipo no las tocó). No hay mezcla.
- **Acciones:** los 94 `case` del prototipo están en HEAD; los 85 de v7.51 también (los que v7.51 tenía y el prototipo quitó, `onb-skip`, ya no tienen botón). Ningún `data-action` de HEAD queda sin su `case`.
- **I18N:** fusión de tres vías clave por clave, mía (`adv1/i18n.js`): 856 = 856 y **0 diferencias** con HEAD en `es` y en `en`. Ningún texto del prototipo cambió.

Lo que del prototipo no quedó igual:

| Lugar | Qué cambió | ¿Pisado? |
|---|---|---|
| `dateWords` (pagos de Progreso B y «Ver los N pagos») | siempre con el año (`a062ba8`, R2-09) | **Sí. Bloqueante B1** |
| `openSheet` | la condición del `scrollTop=0` se reescribió con `stay`; equivale a la del prototipo | No |
| `openSheet` (`917fad0`) | el foco del primer campo usa `preventScroll` cuando la hoja se queda donde estaba | No lo pisa: arregla un salto del prototipo. Visible, sin spec (menor) |
| `shMonth`, `wizFill`, `shMore` | R2-04, V750-4 y `aria-pressed` encima | No: suman |
| bienvenida | el monto a medio escribir se guarda en el borrador (`e9178b1`) | No lo pisa; comportamiento nuevo, sin spec (menor) |
| `aprAssumed` | solo se movió un comentario de v7.50 a `isOnbDebt` | No |

## 3. Pruebas debilitadas

**Método.** Para cada archivo de `pruebas/` que cambió desde la base, hice la unión automática de los dos padres (`git merge-file`) y la comparé con HEAD. Solo difieren los que tocó la unión: `achtest.py` y 16 de `pruebas/v751/` (los otros 22 quedan como en v7.51). En esos 17 conté `assert` y casos (`quiero('…')`) contra v7.51 y leí cada línea cambiada.

- **Conteo:** el mismo número de `assert` en los 38 archivos de `pruebas/v751/` salvo `v750-4.py`, que pasa de 23 a 26 (caso nuevo `cuotas`). Ningún caso quitado. `achtest.py` suma tres lecturas (`ajustes_redibujada_tarde`, `mas`, `ajustes_tras_mas`).
- **Lo que esperan:** cambian pasos (bienvenida 0–4 sin el nombre), selectores (`.focus-card`, `#untilCard [data-action=until]`, `#sheet [data-action=sync-sheet]`/`more`, el álbum y la lista del mes en su hoja), textos («vence el» → «toca pagar el») y tres tipos en vez de dos. Leído uno por uno: cada uno mide lo mismo en la pantalla nueva.
- **Tres cambios que sí cambian lo que se mide** (ninguno lo afloja, pero hay que saberlo):
  1. `en-03-t1`: antes exigía que la tarjeta del pago se escondiera después de «Ya pagué» (`focus==0`, `extra==0`); ahora exige que se quede (`focus==1`, `extra==1`). Es lo que pide 6l F4 (Hoy A) y B2a. Lo que el arreglo cuida (el consejo se va al volver de otra pestaña, las horas ruedan una vez) sigue con su assert.
  2. `r10-06` c5: antes, `aria-pressed` en «Español / English»; ahora, que la píldora no diga «apretada» y que `html[lang]` y `lang` de la píldora digan el idioma. Con una píldora que dice el otro idioma (6l F2) no hay opción elegida que anunciar.
  3. `r7-04` b3 y b5: el nombre a medio escribir pasa a ser el monto a medio escribir; un nombre de un borrador viejo se ignora. El nombre ya no está en la bienvenida (6l F2).
- **Mutaciones.** Para ver que las pruebas adaptadas siguen agarrando el defecto, saqué el arreglo de una copia de HEAD y corrí la prueba adaptada (`adv1/mkmut.py`, `adv1/outmut/`). **Las 8 fallan, cada una por el defecto:**

| Arreglo quitado | Prueba | Falla con |
|---|---|---|
| R2-04 en el pago grande de Hoy A | `r2-04` | `focus: 'Toca pagar el 31.'` el 10 de setiembre |
| R2-04 en la lista del mes (`shMonth`) | `r2-04` | `filas: [… 'toca pagar el 31']` |
| EN-03-T1 (`justPaid=false` al cambiar de pestaña) | `en-03-t1` | el consejo sigue al volver de otra pestaña |
| R7-08/F2 (el foco vuelve) | `r7-08` | `foco_al_cerrar: 'BODY'` |
| R7-04 en la bienvenida (monto a medias) | `r7-04` b3 | `campo: ''`, `debt: 0` |
| R10-06 en la moneda de «Más» | `r10-06` c2 | `aria-pressed` en `None` |
| V750-4 en `#wLeft` | `v750-4` cuotas | `wLeft: '1e+21'` |
| F1 (`fmtLong` viejo) | F1 adaptada | «NaN de undefined de 2026/9/15» en la hoja de la deuda |

- **`achtest.py` en HEAD:** exit 0, la misma salida que la corrida final del integrador, clave por clave. Ajustes abajo/redibujada/a los 700 ms/tras «Más» = 575/575/575/575 a 320 × 568 y 463/463/463/463 a 390 × 664. `date_html_escaped.cola` = «19 de septiembre de 2026» (ver B1).

## 4. Paridad ES/EN y claves

- **Fusión:** mía, de tres vías, clave por clave (`adv1/i18n.js`): lo esperado da 856 claves por idioma y coincide con HEAD en todas, valor por valor (0 diferencias en `es`, 0 en `en`). Las 5 de v7.51 (`date_wdm`, `date_my_plain`, `per_mo_amt`, `aria_theme`, `aria_settings`) están con su texto; ninguna del prototipo cambió.
- **Paridad:** mismas claves en `es` y `en` (856 = 856, ninguna sola en un idioma); mismos `{…}` en las 856; mismas etiquetas HTML (`<strong>`, `<b>`…) en las 856.
- **Faltantes:** ningún `t('…')` literal apunta a una clave que no exista (los prefijos dinámicos `tip`, `ms_`, `stk_`, `ach_`, `achh_`, `grp_`, `wi_`, `th_`, `demo_` y los sufijos de `payKey` `_card`/`_loan` sí existen).
- **Sin uso:** la unión no deja ninguna clave nueva sin uso. Quedan sin uso, de antes:
  - del prototipo (ya sin uso en `2d409ae`): `ob_name_hint`, `ob_name_label`, `ob_skip`, `ob_reveal_worth_name`, `until_body`, `until_gap`;
  - de v7.51 (ya sin uso en `bbc864a`, desde R2-10): `per_mo_short`.
  Son 7 por idioma. No las borra nadie; menor.
- `th_light` y `th_dark` vuelven a usarse (R6-01, «Tema: Claro»).

## 5. La matemática

- **`mathcheck.py` en HEAD:** exit 0. `scenarios 240`, `mismatches 0`, `paid_off 239`, `max_interest_diff 0`; `new_scenarios 400`, `new_mismatches {}`; `split_sum_bad 0`; `cuotas_scenarios 88`, `cuotas_mismatches 0`, `extra_to_cuota_with_interest_debt 0`, `only_cuotas_not_smallest 0`; `seq_mismatches 0`, `seq_changes_numbers 0`, `hits_mismatches 0` (`hits_months 6473`); `plan_end_scenarios 288`, `plan_end_mismatches 0`, `plan_end_zero_paid_ends_this_month 54`.
- **El mismo JSON, carácter por carácter, que `mathcheck.py` corrido sobre el prototipo (`2d409ae`) y que la corrida final del integrador.** El motor de HEAD es el del prototipo byte por byte (sección 2).
- **`cuotastest.py` en HEAD:** exit 0 (117 s), todos los `assert` pasan; 139 claves, ningún `false` arriba; 18 `false` adentro, que son datos (qué cajas se ven según el tipo, `ok[2..3]`, `pay_sheet`, la compra terminada); los 23 `errs_*` vacíos. Idéntico, valor por valor, a la corrida final del integrador **y a `cuotastest.py` corrido sobre el prototipo sin la unión (`2d409ae`)**: las 139 claves iguales.
