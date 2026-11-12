# Adversario de la unión v7.51 + prototipo · ronda 1

- Rama revisada: `proto/union`, HEAD `3ddf8d4` (worktree `/home/user/Homecoming/.claude/worktrees/union`, `git status` limpio). No toqué el worktree: todo corrió sobre copias con `git archive` en `scratchpad/proto/final/adv1/` (`head/` = 3ddf8d4, `v751/` = bbc864a, `proto/` = 2d409ae). Sin commits, sin push.
- Padres de la unión: `2d409ae` (prototipo, cierre) y `ae87402`/`bbc864a` (v7.51). Base común `7e2ce8c` (su `index.html` es idéntico al de v7.50, `9666926`).
- La línea `const WEBP=` nunca se imprimió: comparé copias con esa línea cambiada por un marcador (`adv1/nw/*.html`).

## Veredicto

**Bloquea, por una sola cosa: B1.** Lo demás de la unión está bien hecho y lo comprobé por mi cuenta: los 38 arreglos de v7.51 y los 8 de la revisión de código siguen haciendo lo que hacen, ninguna prueba se debilitó (y las adaptadas siguen agarrando el defecto: 8 de 8 mutaciones), el diccionario es la fusión exacta de tres vías (856 = 856) y la matemática da los mismos números que el prototipo, carácter por carácter.

## Bloqueante

### B1 · R2-09 pisa la fecha de los pagos de Progreso B que el spec 6l F4 decidió

- **Qué dice el spec.** 6l F4, en «A. Decidido: se construye»: Progreso B muestra «los tres últimos pagos con la fecha en palabras («12 de setiembre»)». El prototipo (`2d409ae`) lo hacía así: `dateWords` usa `date_dm` («19 de septiembre») en el año en curso y `date_dmy` («… de 2025») en otro año.
- **Qué hizo la unión.** `a062ba8` cambió `dateWords` para usar siempre `date_dmy`. Ahora Progreso B y «Ver los N pagos» dicen «19 de septiembre de 2026», y `achtest` (`date_html_escaped_ok`) pasó a esperar eso. Es un cambio del prototipo pisado: el criterio de bloqueo.
- **Por qué no hace falta.** R2-09 arreglaba que el historial de v7.51 decía «2026-09-15» (ISO). En Progreso B eso nunca pasó: `dateWords` ya escribía la fecha en palabras. F1 (el «NaN de undefined») tampoco aplica: `dateWords` devuelve la fecha tal cual si no es año-mes-día, y la unión le agregó bien el control del día (1–31). Lo único que trae `a062ba8` es el año, que es justo lo que 6l F4 no pide.
- **Además choca con la regla 1.** R2-09 está en la lista «Se ve, espera el visto bueno de Wilmer» (nota v7.51 del spec y CIERRE). 6l F4 está decidido. La unión puso lo que espera aprobación encima de lo aprobado, y el spec no dice nada de ese cambio.
- **La tarea lo pidió** («la fecha larga del historial en Progreso B») y el integrador lo marcó como decisión de Wilmer (su punto 4.4). Lo bloqueo igual: la misma tarea pide que cada cambio del prototipo siga igual, y el spec manda sobre la tarea.
- **Cómo se arregla (una línea y una prueba):**
  1. En `dateWords`, volver a `t(+m[1]===today().getFullYear()?'date_dm':'date_dmy',…)` y dejar el control del día que agregó la unión (`!(+m[3]>=1&&+m[3]<=31)` → `esc(iso)`, F1).
  2. En `pruebas/achtest.py`, `date_html_escaped_ok` vuelve a esperar `'cola':'19 de septiembre'` (el mismo caso y el mismo assert).
  3. Agregar un caso que hoy no existe: un pago de otro año sale con el año («… de 2025»).
  4. La prueba F1 adaptada (`adv1/F/F1/prueba.py`) espera «15 de septiembre de 2026» para un pago del año en curso: con el arreglo pasa a «15 de septiembre». Eso es lo que esperaba R2-09, no F1. Lo que cuida F1 (sin «NaN» ni «undefined», la fecha rara tal cual) no cambia.
  5. Anotar en el spec, junto a la nota de R2-09: «En el prototipo (6l F4), los pagos de Progreso B dicen el día y el mes, con el año solo si es de otro año; la hoja de la deuda sigue con `fmtLong`».
  - Si Wilmer prefiere el año siempre, primero se cambia 6l F4 en el spec y después el código (regla 1).

## 1. Arreglos de v7.51: ¿siguen haciendo lo que hacen?

**Cómo lo comprobé, en tres capas:**
1. **Código.** Por cada commit de v7.51 saqué lo que agrega (carácter por carácter) y lo busqué en HEAD (`adv1/frag.py`). 214 pedazos están tal cual. 18 no aparecen literalmente:
   - 8 los reemplazó la misma v7.51 en un commit posterior: R2-03 por F3/F4, R7-08 (2) por F2, R9-01 por F8, EN-05-T3 (2) por F10, y EN-06-T6 y V750-6 por V750-4;
   - 10 los busqué a mano. R4-02 está igual (el pedazo arrastraba un salto de línea). Los otros 9 están adaptados a la pantalla nueva: `headLabels()` en `renderOnb` y `renderWiz`, `plainIn` en `#onbIn` con la nota de la pregunta 3, `dueThisMonth` en el pago grande de Hoy A, el borrador de la bienvenida con los pasos 0–4, la entrada del nombre (ahora es el monto), el comentario de R2-09 y EN-10-T1 dentro de la regla de `openSheet` del prototipo.
   - Además, cada marca `v7.51 · <id>` del código está en HEAD al menos tantas veces como en v7.51 (`F1` y `V750-4` tienen una más: `dateWords` y `#wLeft`).
   - `sw.js` (R9-02, R9-05) y `manifest.webmanifest` (R6-08) son idénticos a v7.51 salvo el caché `v7.52`.
2. **Las 38 pruebas de `pruebas/v751/`** sobre una copia limpia de HEAD, una sola corrida, nada más corriendo: **38 de 38**, exit 0 (≈ 15 min). Los 434 `false` que imprimen son exactamente los mismos, uno por uno, que en la corrida final del integrador, y todos son datos (rechazos, `pend`, `B_queda_fuera`, «no se desborda»). Ninguna lista de errores con contenido.
3. **Las pruebas de la revisión de código F1–F6, F8 y F10** (`scratchpad/v751/cr/F*/prueba.py`), sobre HEAD. Están escritas para la pantalla de v7.51, así que cinco necesitaron cambiar cómo llegan a la pantalla o el texto que esperan (copias en `adv1/F/`; ninguna condición quitada):

| Prueba | Qué tuve que cambiar | Resultado en HEAD |
|---|---|---|
| F1 | el historial entero vive en «Ver los N pagos» (`shPays`), no en Progreso | **pasa**: 5 fechas raras salen tal cual, sin «NaN» ni «undefined», en la lista y en la hoja de la deuda, ES y EN |
| F2 | «Hasta que te paguen» se abre con su puerta (`#untilCard [data-action=until]`) | **el arreglo pasa** (el foco vuelve al botón en los 7 casos con teclado, sin anillo con mouse ni dedo, Escape devuelve el foco, un render sin hoja no lo mueve). Falla una sola condición, «la página se movió [57, 427]» en «Agregar al ahorro» con mouse y con dedo, **que falla igual en el prototipo sin la unión** (`2d409ae`) y que es de la prueba (Playwright vuelve a bajar la página porque el botón quedó bajo la barra de pestañas), no de la app. Ver M1 |
| F3 | nada | **pasa**: 0 relojes en la bienvenida y en Armá tu plan; uno solo con la hoja abierta; al cerrarla, Hoy dice «jueves 1 de octubre» |
| F4 | nada | **pasa**: 5 casos, el aguinaldo a medio escribir no se borra al cambiar el día |
| F5 | «Ya pagué» desde la tarjeta grande de Hoy A; la tarjeta se queda (6l F4) | **pasa**: Hoy rueda 2 carretes al pagar y 0 con tema, tema, `render(true)` y cambio de día; Progreso rueda una vez; ES y EN |
| F6 | nada | **pasa** (`OK F6`), dos teléfonos con `servidor/local.mjs` |
| F8 | el aviso dice «Pago anotado» (G0, verbo «anotar»), no «Pago registrado» | **pasa**: el aviso del pago se ve 2870 ms y el del ahorro 2833 ms antes de recargar; con Ajustes abierto no recarga |
| F10 | Progreso B dibuja 3 stickers, no el álbum: el `h8` no está dibujado antes de su zoom. Tal cual, falla `ok_zoom_sin_medir` (el primer zoom de `h8` mide: 25 llamadas), que es lo correcto: es la primera vez que se dibuja. Agregué el segundo zoom de `h8` y el zoom de un sticker que Progreso sí dibujó (`adv1/F/F10/prueba_adapt.py`) | **pasa**: segunda vista de Progreso 0 medidas, segundo zoom 0, zoom de un sticker ya dibujado 0, inglés mide una vez; los 216 stickers de código salen **idénticos** a v7.51 (`bbc864a`) |

**Por arreglo** (los 39 de CIERRE más sus alias R6-06 y R10-05, y F1–F6, F8, F10 con C1):

| Id | En el código de HEAD | Prueba |
|---|---|---|
| R4-03 | `payConfirm`, `debtSave`, yearly y quitar: cierra sin guardar | `r4-03` pasa |
| R4-01 | deshacer del ahorro por id | `r4-01` pasa |
| R4-02 | `syncConfirm` trae la bóveda vieja (`o.r===p.old`) | `r4-02` pasa (llega a «Sacar a los otros teléfonos» por «Tu respaldo ›») |
| R1-02 (R3-04, R5-03) | `okShared`/`okFile` con lo del prototipo (tipo `cuotas`) | `r1-02` pasa |
| R7-04 (R3-06) | borrador `KEY.onb` con los pasos 0–4 del prototipo | `r7-04` pasa (adaptada: b3 es el monto, no el nombre) |
| R7-01 (R3-05) | `wizFill` al arrancar si `wiz.edit` | `r7-01` pasa |
| R7-03 | atrás cierra «Ya uso Homecoming…» | `r7-03` pasa |
| R7-06 | `body.asking .shade{z-index:22}` | `r7-06` pasa |
| R2-04 | `dueThisMonth` en Hoy A, `shMonth` y Tu plan | `r2-04` pasa; mutación: ver sección 3 |
| R2-03 | `dayCheck`/`dayTimer` (con F3/F4) | `r2-03` pasa |
| R2-08 | `aguiYear` en `load`, pasos y acción `tab` | `r2-08` pasa |
| R2-09 | `dateWords` siempre con año (Progreso B) | `r2-09` pasa. **Pisa 6l F4: B1** |
| R2-10 (R6-06) | `date_wdm`, `date_my_plain`, `per_mo_amt` | `r2-10` pasa |
| R6-01 (R10-05) | `headLabels()` en `render`, `renderOnb`, `renderWiz` | `r6-01` pasa |
| R10-03 | `#toast role=status aria-live` | `r10-03` pasa |
| R10-04 | `aria-labelledby` en hoja, confirmación y recorrido | `r10-04` pasa, ahora con las 6 hojas nuevas del prototipo |
| R10-06 | `aria-current` y `aria-pressed` (también en cuotas y en la moneda de «Más») | `r10-06` pasa (c5 adaptado a la píldora) |
| R10-08 | `prefers-reduced-motion` en la acción `tab` | `r10-08` pasa |
| R7-08 | foco atrapado, Escape, `focKey`/`focTwin` | `r7-08` pasa (puerta de «Hasta que te paguen») |
| R6-09 | `csv` igual a v7.51 | `r6-09` pasa |
| R6-08 | manifiesto igual a v7.51 | `r6-08` pasa |
| R9-01 | `swPend`/`swFresh`/`swGo` igual a v7.51 | `r9-01` pasa |
| R9-02 | `sw.js` igual | `r9-02` pasa |
| R9-05 | `sw.js` igual | `r9-05` pasa |
| EN-03-T1 | `justPaid=false` al cambiar de pestaña; `rolled` se vacía al pagar | `en-03-t1` pasa (la tarjeta se queda, 6l F4) |
| EN-10-T1 | una hoja distinta abre arriba (`stay`) | `en-10-t1` pasa |
| EN-01-T4 | el tema guarda el aviso | `en-01-t4` pasa |
| EN-05-T3 | `stkPoly`, `stkTextW`, `stkWide` | `en-05-t3` pasa (álbum en su hoja) |
| EN-06-T6 | `field()` respeta `inputmode` | `en-06-t6` pasa; los campos nuevos (`wLeft`, `dLeft`, `dDue`) son `numeric` |
| V750-1 | `cleanName`/`icsEsc` dejan U+200D; también en el nombre de Hoy (`#hName`) | `v750-1` pasa |
| V750-2 | salario 0 entra | `v750-2` pasa |
| V750-3 | `num` igual a v7.51 | `v750-3` pasa |
| V750-4 | `plainIn` en `field()`, bienvenida, pasos 2 y 3, `dMin` y `#wLeft` | `v750-4` pasa, con el caso nuevo `cuotas` |
| V750-5 | 20 dígitos en `payConfirm` | `v750-5` pasa |
| V750-6 | `normPlan` igual | `v750-6` pasa |
| V750-7 | `rq` en `okShared`/`okFile` | `v750-7` pasa (Camino C) |
| V750-8 | `cleanPays` igual | `v750-8` pasa |
| V750-9 | `isOnbDebt` de v7.51 | `v750-9` pasa (Camino C) |
| A5b | `docs/investigacion/PLAN-PRUEBAS-BETA.md` idéntico a v7.51 | documento |
| F1 | `fmtLong` de v7.51 y la misma regla en `dateWords` | F1 pasa |
| F2 | `focKey`/`focTwin`/`SHRET` | F2: el arreglo pasa (ver M1) |
| F3, F4 | `dayWait`, `lastDay`, campo de `#view` | F3 y F4 pasan |
| F5 | `rolled` sin `||justPaid` | F5 pasa |
| F6 | `extraConfirm` y yearly con algo quitado | F6 pasa |
| F8 (y C1) | `swBusy`/`swGo` esperan el aviso | F8 pasa |
| F10 | `STK_FIT` igual a v7.51 | F10 pasa (adaptada) |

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

## Menores (no bloquean)

- **M1 · La única condición de F2 que falla es de la prueba, no de la app.** «La página se movió [57, 427]» en «Agregar al ahorro», con mouse y con dedo:
  - falla igual en el prototipo sin la unión (`2d409ae`);
  - en v7.51 no pasaba porque ahí el botón está arriba (scroll 0);
  - lo medí (`adv1/probe/salto.py`, `tapa.py`). Después de `scroll_into_view_if_needed`, el botón queda en 741–844 y la barra de pestañas empieza en 764. En el centro del botón está `nav`. La app no llama ningún `scrollBy`, `scrollTo` ni `scrollIntoView`: es Playwright el que vuelve a bajar la página para poder hacer clic, antes de abrir la hoja.
  Si F2 pasa a `pruebas/`, el caso tiene que llevar el botón al centro antes de medir.
- **M2 · Lo que la unión decidió y el spec no dice (regla 1).** El spec no tiene una nota de v7.52 (la unión). Sin escribir quedan:
  - el monto a medio escribir de la bienvenida que vuelve al recargar (`e9178b1`; antes, en v7.51, volvía el nombre);
  - la hoja que se redibuja o a la que se vuelve ya no salta al primer campo (`917fad0`);
  - la tarjeta del pago de Hoy A que se queda después de «Ya pagué» (EN-03-T1 adaptado);
  - la píldora del idioma sin `aria-pressed` (R10-06 adaptado).
  Ninguno pisa al prototipo ni a v7.51, pero son cambios que se ven o se oyen.
- **M3 · F7 de v7.51 ya está construido por el prototipo.** v7.51 dejó F7 («al volver a una hoja madre, abre arriba y no donde estabas») esperando a Wilmer porque cambia lo que se ve. El prototipo (`SHCUR.y` en `closeSheet`) ya vuelve a donde estabas, y la unión lo conserva. El spec 6l no lo nombra. Hay que avisarle a Wilmer que esa decisión ya está tomada en el código del prototipo.
- **M4 · 7 claves sin uso por idioma, de antes de la unión:**
  - del prototipo: `ob_name_hint`, `ob_name_label`, `ob_skip`, `ob_reveal_worth_name`, `until_body`, `until_gap`;
  - de v7.51: `per_mo_short`.
  La unión no agregó ninguna.
- **M5 · Las pruebas F de la revisión de código no están en `pruebas/`.** Viven en el scratchpad y están escritas para la pantalla de v7.51: cuatro no corren tal cual sobre la unión (F1, F2, F5, F10) y una espera el texto viejo (F8). Las copias adaptadas están en `adv1/F/`. Si se quieren como red para lo que sigue (spec 6l G toca `openSheet`, el recorrido y el scroll), conviene pasarlas a `pruebas/`.
- **M6 · `CLAUDE.md`.** El «Estado» sigue en v7.51 y no nombra la unión (v7.52) ni el prototipo; `primerusotest.py` no está en la lista de pruebas. Ya lo dijo el integrador.
- **M7 · Dos pruebas fijan pasos viejos.** `r7-04` b4 y `v750-2` ponen `onbStep=5` para el resultado de la bienvenida (ahora es el 4). Funciona porque `renderOnb` muestra el resultado con cualquier paso de 4 en adelante, pero `en-01-t4` sí se cambió a 4. Conviene dejarlo igual en las tres.

## Lo que no revisé

- No corrí la suite entera de `CLAUDE.md`. Corrí lo que pide este encargo (`v751test`, las F, `mathcheck`, `cuotastest`) y `achtest`, que es la prueba vieja que tocó la unión. Las demás las corrió el integrador sobre `3ddf8d4` o `e1bc9ed`.
- Archivos de esta revisión: `scratchpad/proto/final/adv1/` (copias, guiones y salidas: `v751test.out`, `out/`, `out4/`, `outmut/`, `F/`, `probe/`).
- No probé en un iPhone ni miré capturas.
- El recorrido que salta al bajar (lo que Wilmer pidió hoy con los dos videos) sigue sin código: el spec 6l G está en la rama, pero nadie lo construyó todavía. No es parte de la unión, pero es lo siguiente que Wilmer va a mirar.

## Skills

- **`code-review`**, en nivel bajo, sobre los commits a mano de la unión (`7b5485b..3ddf8d4`). Devolvió «(none)», sin defectos de ejecución. Aplica a medias: no ve la resolución de los conflictos dentro del merge, no corre la app y no cruza con el spec. Esa parte la cubrí con la fusión de tres vías recalculada, las pruebas y las mutaciones. Su única nota (que `date_dm` quedara sin uso) no se sostiene: `r_lead` la sigue usando.
- **No aplicaban:** `artifact-design`, `dataviz` y los de documentos. El encargo pide un Markdown de trabajo en el scratchpad, sin página ni gráficos.

## Cómo llegué aquí

- **Qué supuse:**
  - que «pisado» se mide contra el texto del spec 6l, no contra lo que pidió la tarea; por eso B1 bloquea aunque la tarea pidiera esa fecha;
  - que una prueba F escrita para la pantalla de v7.51 se puede adaptar en cómo llega a la pantalla (selector, hoja, texto del aviso), si no se toca lo que mide.
- **Qué pesé más:**
  - recalcular la unión yo mismo (fusión de tres vías del archivo, por función, por pedazo y por clave del diccionario), en vez de confiar en `resolve.py` y en los mensajes de commit;
  - que cada prueba adaptada siga fallando con el defecto (8 mutaciones);
  - correr F2 también sobre el prototipo y sobre v7.51, para separar lo que trajo la unión de lo que ya venía.
- **Dónde tengo dudas:**
  - B1 es una decisión de producto disfrazada de defecto de unión. Si el orquestador o Wilmer prefieren el año siempre, deja de bloquear, pero primero tiene que cambiar 6l F4 (regla 1).
  - El salto de M1 lo atribuyo a la prueba, por el registro de llamadas y porque falla igual sin la unión. No lo miré en un iPhone, donde no hay Playwright: ahí no debería pasar.
  - Las mutaciones son ocho, no todas las posibles. Los otros 30 arreglos los cubro con la prueba que pasa y con su código presente, no con una mutación.
- **Sesgos posibles:**
  - soy el mismo modelo que escribió los dos carriles, v7.51 y la unión, y puedo leer las intenciones con la misma lente;
  - tiendo a creerle a una prueba que pasa. Por eso las mutaciones y la comparación con los dos padres.
