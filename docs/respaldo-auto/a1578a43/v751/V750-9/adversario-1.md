# V750-9 · «Todas mis deudas» de v7.49 ya no se borra: adversario 1

**Veredicto: aprobado.** El parche arregla el hallazgo H2 en sus dos caminos, (b) archivo y (c) el mismo teléfono que se actualiza. No rompe nada de lo que corrí y cumple las reglas. Dejo dos notas que no lo bloquean.

Base: `claude/dreamy-faraday-wt46rh` (9666926). Mi worktree venía de f4146a1, 222 commits atrás. Lo moví a la rama antes de aplicar.
- `git apply --check`: limpio. `git apply`: limpio.
- Mi parche, `adversario-1.diff`, es igual a `parche.diff`. No cambié nada.

Lo que corrí está en `adv1/`:
- `con-tree/` (con el parche) y `sin-tree/` (base v7.50), las dos con puertos al azar en las pruebas de servidor;
- `real749.py`, `bordes.py` y `borrador.py`;
- las salidas, en `out/`.

## 1. ¿Arregla el hallazgo? Sí, con la v7.49 real
La prueba del arreglador simula la v7.49 quitando `onb` con la app nueva. Para no fiarme de esa simulación, repetí el caso con la **v7.49 real** (`git show 249e61a:app/index.html`, en `adv1/real749.py`).

Pasos: bienvenida, y después Armá tu plan con «Todas mis deudas» (620 000) y «Tarjeta» (300 000). Le anoté un pago a «Todas mis deudas». La v7.49 guarda `planDone:true` y las dos deudas sin `onb`.

| caso | base v7.50 | con parche |
|---|---|---|
| c · mismo teléfono: al abrir, `isOnbDebt` | «Todas mis deudas» **true** | false |
| c · después de terminar Armá tu plan | `[["Tarjeta",false]]` | las dos, `onb:false` |
| c · pago al mes (`S.budget`) | **40 000 → 20 000** | 40 000 |
| c · el pago anotado sigue con su deuda | **false** (huérfano) | true |
| b · archivo restaurado y Armá tu plan terminado | `[["Tarjeta",false]]`, pago al mes 20 000 | las dos, 40 000 |

Hay un daño que el hallazgo no contaba: sin el parche, además de borrar la deuda, **el pago al mes baja a la mitad**. El parche también lo evita.

La prueba nueva `pruebas/v751/v750-9.py`:
- con el parche da exit 0 en los 4 casos, con `errores_consola: []`;
- contra la base falla en b (`en_arma_tu_plan: ['Tarjeta']`), y con `SOLO=c` falla con `tras_terminar: [['Tarjeta', False]]`;
- los controles a y d dan lo esperado: `al_restaurar [true, [["Todas mis deudas", true]]]`, el reemplazo queda en «Tarjeta BCR», y d da `[false, true, [[..., true]]]` con la lista vacía.

## 2. ¿Rompe algo alrededor? No
Corrí 13 scripts con el parche (los 12 de la tabla más la prueba nueva), y wiztest y campostest también contra la base. Leí los valores, no solo el código de salida.

| prueba | con parche | contra la base |
|---|---|---|
| campostest | exit 0. a1: `primero` y `despues` = «Todas mis deudas», «All my debts»; a1_control «Tarjeta BCR». Los `false` son los rechazos esperados de a3_malos y a5 | **idéntico** |
| wiztest | exit 0, errores [] a 390/360/320, layout_problems [] | **idéntico** |
| invariantes | i1–i8 true, i18n 779 = 779 ok, errors [] | — |
| onbtest | todo true, errors_es y errors_en [] | — |
| journey | toggle_failures [], .ics bien, errors [] | — |
| hoytest | todo true, todas las listas de errores [] | — |
| v710 | next_step_honest true (usa `sample()` con una «Todas mis deudas» sin marca), errores [] a 390/360/320, layout_problems []. Los `*_insurance_shown false` son tarjetas, esperados | — |
| v725test | 106 claves, ninguna false. `rev_one_debt` true (también usa `sample()` con una «Todas mis deudas» sin marca). Las 16 listas de errores [] | — |
| synctest (puerto 57420) | 41 claves, todas true, errors [] | — |
| syncfix (puerto 25293) | todas true, incluidas `syn05_arma_tu_plan` y `syn09_borrada_no_vuelve`, errores [] | — |
| seguridadtest (puerto 38362) | todos los `*_hits` []. Los `false` son rechazos esperados (`1_cur_joined`, `5_clave_joined`, `13_validador` malos). errores_de_pagina [] | — |
| mathcheck | 240 escenarios con 0 diferencias; 400 nuevos sin diferencias; split_sum_bad 0 | — |

Los servidores quedaron apagados. Comprobé que no quedara ningún `local.mjs` mío corriendo.

## 3. Reglas
- **Regla 4:** el texto viejo de `isOnbDebt` aparecía **1** vez en la base. Si se deja fuera la línea del arte (`const WEBP=` igual en las dos), el diff entre base y parche es esa sola línea, la 1581.
- **Regla 5:** `grep -c '(?<'` da 0 en `index.html`, `presupuesto.html`, `guia.html` y `encuesta.html`.
- **Regla 6:** no hay salida nueva a HTML. El cambio es lógico.
- **Regla 7, sin texto visible nuevo:** el diccionario I18N no cambia (el diff no toca 383–1087) y la paridad sigue 779 = 779. El único cambio que se ve es que el paso 2 de Armá tu plan **trae escrito** lo de más (`wBudget` = «20000»), como con cualquier plan terminado. Antes salía vacío solo porque la deuda se tomaba por la de la bienvenida. Es un texto que ya existía, no uno nuevo.
- **Regla 10:** el motor no se toca. mathcheck da 0.
- **Regla 3 (caché):** el parche no sube `sw.js`. Los demás parches de esta tanda tampoco lo hacen: va en el cierre de v7.51.

## 4. Casos borde del arreglo (`adv1/bordes.py`, con y sin el parche)
| caso | base v7.50 | con parche |
|---|---|---|
| **e1 · inglés, noche, 320 px**: «All my debts» de v7.49 | se borra; budget 60 000 → 20 000; el pago queda con nombre suelto | las dos quedan; budget 60 000; el pago sigue con su deuda. En los pasos 0–5, `scrollWidth` = 320 y nada sale de pantalla |
| **e2 · datos de antes de git** (sin `planDone`, bienvenida sin marca) | needsPlan true, Armá tu plan sin ella | **igual**: el nombre sigue contando |
| **e3 · sin deudas**, plan terminado | needsPlan true, wiz vacío, sin errores | igual |
| **e4 · los 6 ejemplos** | `n_onb` 0, Armá tu plan las trae todas | **igual** en los 6, incluido `wiz.more` |
| **e5 · recargar en el paso 2** | queda solo «Tarjeta» | vuelve al paso 2 con las dos, y las dos quedan al terminar |
| **e6 · el otro teléfono**: A trae lo de v7.49 y activa el respaldo; B se conecta con el código, termina Armá tu plan y sincronizan | **se borra en los dos teléfonos**; en A el pago queda huérfano | las dos quedan en A y en B; el pago sigue con su deuda |
| **e7 · plan de v7.50** (`onb:false`) | Armá tu plan con las dos, more 20 000 | igual |

Errores de consola: un `404` del servidor local en el caso e6. Sale **igual con y sin el parche**: es del flujo de conectar, no del arreglo. No hubo `pageerror`.

## 5. Notas que no bloquean
1. **Armá tu plan abierto justo al actualizar** (`adv1/borrador.py`). Si la persona tenía Armá tu plan abierto en la versión vieja, el borrador (`homecoming.v7.proto.wiz`) ya trae la lista sin «Todas mis deudas». La versión nueva lo restaura tal cual, y al terminar la deuda **se sigue borrando**: `nueva_con_borrador.tras = ["Tarjeta"]`, igual que la base. No es regresión. Hacen falta dos cosas raras a la vez: el nombre exacto y el plan abierto en el momento de la actualización. Además, no hay arreglo limpio: el borrador no distingue entre «la quité yo» y «la quitó el nombre». Lo dejo anotado para Wilmer.
2. **Fuera de este hallazgo, como dice el arreglador:** H3 (un teléfono que sigue en v7.49 borra la deuda en el otro). Eso corre en el teléfono viejo.

## Skills
- **Usé `code-review`** en nivel bajo, sobre el diff sin commit (la línea 1581). No encontró nada. Lo dejé fuera del rango ya comprometido contra `main`, que no es de este parche.
- **No aplicaban:** artifact-design, dataviz, docs y docx. El entregable es un .md en una ruta fija y un .diff.

## Cómo llegué aquí
- **Qué supuse:**
  - Que la v7.49 real es `249e61a:app/index.html`. Su `isOnbDebt` (`!!d.onb||nombre`) y su `wizFinish` (`delete x.onb`) coinciden con lo que describe el hallazgo.
  - Que `planDone` solo pasa a `true` en `wizFinish` y en los datos de ejemplo. Lo revisé con `git log -S` desde a5b90f3 y con grep en la base: nada más lo pone en `true`. Unirse con un código **reemplaza** el plan, no lo mezcla (`applyShared`), así que no aparece un `planDone:true` junto a una bienvenida sin marca.
- **Qué pesé más:** reproducir con la v7.49 real y no solo con la simulación, y comparar con la base caso por caso, para separar lo que causa el parche de lo que ya pasaba (el 404, el borrador).
- **Dónde tengo dudas:**
  - No hay forma de ver desde el repo cómo guardaban la deuda las versiones de antes de git (v7.0–v7.10). Si alguna puso `planDone:true` con la bienvenida sin marca, ahora esa deuda saldría en Armá tu plan, en vez de quitarse sola. Se vería, y se puede quitar.
  - Todo es en Chromium, no en un iPhone.
- **Sesgos posibles:** el arreglo venía propuesto en el mismo hallazgo y el arreglador ya lo había probado. Eso empuja a aprobar. Para compensar, busqué caminos fuera de su prueba: inglés, noche, 320 px, recargar, el otro teléfono, ejemplos, sin `planDone` y el borrador. Solo encontré la nota 1, que no es regresión.
