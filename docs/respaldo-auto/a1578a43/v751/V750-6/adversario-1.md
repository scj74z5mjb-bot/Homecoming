# V750-6 · adversario 1

**Veredicto: aprobado.** No encontré cómo romperlo.

## Cómo apliqué el parche
- Puse mi worktree (`wf_781f4aea-675-89`) en `claude/dreamy-faraday-wt46rh` (9666926). Venía de otra rama.
- `git apply --check` dio bien. Después `git apply`.
- `git add -A && git diff --cached` da `adversario-1.diff`. Es idéntico byte por byte a `parche.diff` (cmp). No cambié nada del parche.
- V750-7 también aplica encima de este (`git apply --check`).

## 1) ¿Arregla el hallazgo? (rc-05)
Corrí la prueba nueva por partes contra el `index.html` sin parche (una copia en `adv1/sin/`):
- **archivo, otro y recargar** fallan con «Marchamo undefined ₡210,000 ₡17,500 al mes» y «Se paga en undefined: faltan 4 meses.».
- **conectar** falla con Hoy en 20261015 y el calendario en 20261016 (payday 15.5).
- **control** pasa.

Con el parche, la prueba entera pasa **dos veces**, sin errores de consola:
- Mes 13 da «Marchamo diciembre».
- Payday 15,5 da 16 en Hoy y en el calendario.
- Los dos teléfonos terminan iguales, quietos en la versión 4.

Revisé los 642 valores de la segunda corrida. Los únicos `false` son los `*_undefined` y `*_decimales`, y en esos `false` es lo correcto.

## 2) ¿Rompe algo alrededor? (leí cada valor)
| Prueba | Resultado |
|---|---|
| `mathcheck.py` | 240 + 400 escenarios, 0 diferencias, `split_sum_bad` 0 |
| `invariantes.py` | i1–i6 e i8 en true, i18n 779/779, `errors: []` |
| `campostest.py` | `a14` [16, 16, true], `a3_bueno_se_aplica` true. Los `false` son los rechazos esperados de `a3_malos`, `malo:false` de a5 y `dice_ya_anotaste:false` de a11. Es lo mismo que en la corrida del arreglador. |
| `seguridadtest.py` (puerto al azar) | Los `false` son los rechazos esperados (`1_cur_joined`, `5_clave_joined`, los malos de `13_validador`). `9_bueno_vuelve_a_entrar` true, 0 ejecuciones de HTML, `errores_de_pagina: []` |
| `synctest.py` (puerto al azar) | 39 valores, ningún false |
| `syncfix.py` (puerto al azar) | 98 valores, ningún false, sin errores |
| `journey.py`, `v734test.py`, `hoytest.py`, `v729test.py`, `v725test.py` | ningún false, ninguna lista de errores con algo |

## 3) Reglas
- `grep -c '(?<'` da 0 en los cuatro `app/*.html`.
- El bloque I18N es idéntico antes y después (comparado entero). Paridad 779/779. **No hay texto visible nuevo ni cambiado.**
- No hay HTML nuevo, así que `esc()` no aplica.
- Regla 4: cada línea que reemplaza el parche aparecía 1 vez en el original; cada línea nueva aparece 1 vez.
- Regla 10: `mathcheck` igual. El motor solo cambia con datos rotos: `due` 8,5 pasa a 9, igual que en el calendario.

## 4) Casos borde que probé yo (`adv1/romper.py`, `adv1/wiz.py`)
- **Dos versiones a la vez.** C corre v7.50 sin parche y sube payday 15,5, due 8,5 y mes 13. A, con el parche, se conecta con código.
  - 4 vueltas sin cambios: versiones quietas (2, 2).
  - C pasa a 16/9/12 cuando le llega lo de A.
  - C anota un pago y A lo recibe: 6 pagos, saldo 580 000.
  - A pone el día de pago 20 en Ajustes y C recibe 20.
  - C cambia el mes a marzo y A recibe 3.
  - Vueltas finales quietas (5, 5), los dos iguales y sin errores. **No hay ciclo de subidas entre versiones.**
- **320, 360 y 390 px, de día y de noche.** Mes 13, payday 15,5 y due 8,5 guardados, y después recargar.
  - El scrollWidth es igual al ancho en Tu plata, en la hoja del gasto, en Deudas y en Hoy.
  - La hoja dice «Se paga en diciembre: faltan 3 meses.» y el select queda en 12.
  - Ningún «undefined» ni «NaN».
- **Sin deudas y sin gastos del año,** con payday 15,5: al recargar queda 16, las 4 pestañas salen limpias y no hay errores.
- **Valores raros directo a `normPlan`:** null, '15', true, [], {}, NaN, Infinity, ±1e308, 0,49, 0,5, −0,5, 12,5 y 31,5.
  - No truena.
  - Solo toca números. null y texto quedan igual (eso es rc-06).
  - null, 5 y 'x' vuelven tal cual.
- **Datos de ejemplo** después de cargar crudo: los 6 ejemplos quedan idénticos a `demoData`.
- **`syncJoin` con datos propios.**
  - Con «No», lo propio se queda (normalizado por load: 7,5 da 8 y 3,5 da 4) y no se conecta.
  - Con la clave y «Sí», entra lo del otro normalizado (12,5 da 13).
- **Borrador de Armá tu plan guardado por v7.50** con due 8,5. Al terminar con v7.51 queda en 9; sin el parche quedaba en 8,5. La fusión con `wiz.base` crudo no le gana a lo normalizado.

## Notas (no bloquean)
- `sw.js` no sube el caché. Se sube una vez al juntar v7.51 (regla 3).
- Falta agregar `python v751/v750-6.py` a la lista de pruebas de CLAUDE.md. El arreglador ya lo anotó.
- En la prueba nueva, dentro de la parte **control**, el chequeo `archivo` del bucle usa `Object.assign(sample(),…)` sin `normPlan`. O sea, ese pedazo no prueba `restoreFromFile`. Lo cubre la restauración real que viene después (`control_archivo_igual` true). Es débil, pero no da un resultado falso.
- La bóveda se queda con el valor crudo hasta que el teléfono nuevo suba otro cambio. Mientras tanto, un teléfono con v7.50 lo sigue viendo crudo. Converge en cuanto el nuevo sube algo (lo vi en el caso de dos versiones).
- Quien tenga payday 15,5 guardado va a ver 16 en Hoy (antes 15). Es lo que piden a3 y a14, no un texto nuevo.
- rc-06 (claves que faltan o `null`) sigue abierto. Es otro ticket.

## Skills
- **Usé `code-review`** (nivel bajo) sobre el diff: no devolvió hallazgos. Aplica a medias: no reemplaza la revisión alta que hace el orquestador con todos los parches juntos.
- No aplicaban los de artefactos, documentos y gráficos. Este informe es un archivo interno que pidió el flujo.

## Archivos
- Informe: `scratchpad/v751/V750-6/adversario-1.md`.
- Diff: `scratchpad/v751/V750-6/adversario-1.diff`, idéntico a `parche.diff`.
- Scripts y salidas: `scratchpad/v751/V750-6/adv1/`:
  - `romper.py` y `romper.out`;
  - `wiz.py`;
  - `out/*.out`;
  - `nueva-sin-*.out`.

## Cómo llegué aquí
- **Supuse** que el hallazgo es el de `romper-campos.md` (rc-05) y que «normalizar» es lo que dice el plan a3: redondear y acotar.
- **Lo que más pesé** fue el respaldo con dos versiones distintas a la vez, porque es donde un arreglo así puede armar un ciclo de subidas o perder un cambio. Por eso probé un teléfono con v7.50 real contra uno con el parche, en vez de solo PUTs crudos como la prueba del arreglador.
- **Dónde dudo:**
  - No probé en un iPhone real.
  - No corrí toda la suite: me quedé en las 11 pruebas más cercanas, más la nueva dos veces.
  - Mes 13 da diciembre y no enero. Eso es «acotar» según el plan, pero la decisión es de Wilmer si la quiere distinta.
- **Sesgo posible:** el arreglador ya traía evidencia fuerte y la prueba pasaba. Para no aprobar por inercia, primero reproduje la falla sin el parche y busqué caminos que su prueba no cubre: v7.50 en vivo, el borrador del plan, «No» al conectar y 320 px de noche.
