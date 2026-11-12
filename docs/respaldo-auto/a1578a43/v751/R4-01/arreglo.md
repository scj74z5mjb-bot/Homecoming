# R4-01 · «Deshacer» del ahorro borraba el depósito que llegó del otro teléfono

**Estado: listo.** Parche en `parche.diff` (aplica limpio sobre `claude/dreamy-faraday-wt46rh` en 6ed1d74; verificado con `git apply --cached --check` contra un índice temporal de esa rama). Sin cambio visible, sin texto nuevo, sin tocar la matemática. Un solo lugar de `app/index.html` y una prueba nueva.

## Qué pasaba (reproducido con dos teléfonos y `servidor/local.mjs`)
1. A y B conectados. A agrega 100.000 al ahorro; los dos sincronizan (saldo 1.900.000, log de 5).
2. A toca «Deshacer» en «Entradas y salidas». La pregunta queda abierta (se va a WhatsApp).
3. B agrega 70.000 y respalda.
4. A vuelve: sincroniza y le llegan los 70.000 (saldo 1.970.000, log de 6, la pregunta sigue abierta).
5. A confirma.

Resultado con v7.50 (`sin_parche.out`): saldo 1.870.000 en los dos (bien), pero el log queda `[60000, 60000, -35000, 60000]`. **Los 70.000 de B desaparecen de «Entradas y salidas» en los dos teléfonos** y «Lo que ya tenías» sube de 1.655.000 a 1.725.000. La causa: `const L=fundLog(),x=L[L.length-1]` se toma antes de `ask()`, y al confirmar se hace `S.fund.log=L.slice(0,-1)` con la copia vieja; como lo borrado gana en la fusión (v7.43), el depósito de B se borra en todos.

## Arreglo (app/index.html, `case 'fund-undo'`, una línea)
Dentro del `then`, se vuelve a leer el log y se quita solo el movimiento que se eligió:
```js
const C=fundLog(),i=C.findIndex(e=>e===x||(x.id!==undefined&&e.id===x.id));if(i<0)return; /* v7.51 · R4-01 · … */
S.fund.balance=cents(Math.max(0,S.fund.balance-x.amount));S.fund.log=C.filter((e,j)=>j!==i);
```
- Busca `x` por identidad (no hubo sincronización: es el mismo objeto) o por `id` (la sincronización reemplazó `S.fund`). Si `x` no tuviera `id` (un archivo hecho a mano: `okShared` no lo exige) no se filtra por `undefined`, que habría borrado todos los movimientos sin id de un golpe; con `C.some(e=>e.id===x.id)` tal cual lo proponía R4 sí pasaba.
- Si el movimiento ya no está (el otro teléfono lo deshizo mientras la pregunta estaba abierta), no se descuenta nada: antes se restaba dos veces.
- El saldo, los stickers (`x.gave`), `save()`, `render(true)` y `shFundLog()` siguen igual.

## Prueba nueva: `pruebas/v751/r4-01.py`
Dos teléfonos de verdad con `servidor/local.mjs` en un puerto al azar 20000–59999 (se apaga al terminar), reloj fijo 2026-09-30 10:00, `APP` y `CHROME` del entorno, `assert`, JSON. Toca el botón real «Deshacer» de la hoja y confirma con `answer(true)`; «volver a la app» es `syncNow()` directo.
- Los pasos de arriba: en A y B el saldo es 1.870.000, el log `[…, 70000]`, «Lo que ya tenías» sigue en 1.655.000, la hoja de «Entradas y salidas» muestra los 70.000 al confirmar, mismo plan en los dos.
- Control: sin nadie en medio, «Deshacer» sigue quitando el último movimiento.
- El movimiento elegido ya no está al confirmar (B lo deshizo): A no descuenta nada; los dos quedan en 1.800.000 con el log de ejemplo.
- **Sin el parche**: EXIT 1 (`sin_parche.out`, con HEAD limpio antes de tocar nada; y `sin_parche_copia.out`, con `APP=` a una copia de v7.50 después del parche): `('A', 'los 70.000 de B se perdieron…', {'saldo': 1870000, 'log': [60000, 60000, -35000, 60000], 'ya_tenias': 1725000})`. El caso «ya no estaba» también fallaba (1.750.000, log de 3: descontado dos veces).
- **Con el parche**: EXIT 0 (`con_parche.out`), `errores: []`, todo como se espera.

## Pruebas existentes de la zona (con el parche; salidas en esta carpeta, leídas valor por valor)
- `mathcheck.py`: EXIT 0; `scenarios: 240, mismatches: 0, new_scenarios: 400, new_mismatches: {}, split_sum_bad: 0` (regla 10, nada cambió).
- `syncfix.py`: EXIT 0; los 16 casos con todo en `true`, `errores: []`.
- `synctest.py`: EXIT 0; todo `true`, `errors: []`.
- `seguridadtest.py`: EXIT 0; `errores_de_pagina: []`; los seis `false` (`1_cur_joined`, `5_clave_joined`, `tipo_con_html`, `id_constructor`, `id_tostring`, `moneda_html`) son los rechazos esperados, idénticos a la corrida de referencia de R4 y de R4-03.
- `v725test.py`: EXIT 0; `fund_undo: true`, `fund_log_adds_up: true`, `fund_log_sheet: {n: 6, sum: 1750000, now: 1750000}`, `rev2_undo_gave: true`; ningún `false`, todos los `errors_*: []`.
- `v729test.py`: EXIT 0; `fund_first_step_week`, `fund_next_step_month`, `fund_focuses_fund` en `true`; ningún `false`, todos los `errors_*: []`.
- `campostest.py`: EXIT 0; `errores_consola: []`; `a12` («Deshacer» del ahorro quita los stickers que dio): `con_ahorro: [ess, fund0, fund1, fund2, fund3]` → `deshacer: ["ess"]` → `recargar: ["ess"]`. Los `false` que quedan (`okShared: false` ×7, `malo: false` ×4, `a11.dice_ya_anotaste: false`) son idénticos a la corrida de referencia de R4-03 (rechazos y controles esperados).
- `achtest.py`: EXIT 0; ningún `false`, `errors_rm/390/360/320: []`, `layout: []`.

Nota para juntar parches: el hunk de R4-01 está en la línea 2083 y el de R4-03 en 2089 (`yearly-save`); comparten solo líneas de contexto sin cambios, así que `git apply` de los dos en cualquier orden no choca. `pruebas/v751/r4-01.py` y `r4-03.py` no se tocan entre sí.

## Lo que no toqué (para el orquestador / Wilmer)
- `app/sw.js` sigue en `homecoming-v7.50`: el salto a v7.51 lo hace quien arme la versión (varios parches a la vez; si cada uno lo sube, chocan). Lo mismo con la nota v7.51 del spec.
- El «Deshacer» de pagos (`undo-pay`) ya trabaja con ids, pero si el pago se deshizo en los dos teléfonos a la vez sigue restando dos veces al saldo: está anotado en 6j como pendiente y no es parte de R4-01.
- Si el movimiento ya no está al confirmar, la app no dice nada (la hoja queda como estaba). Un aviso necesitaría texto nuevo en ES y EN: decisión de Wilmer.

## Cómo llegué aquí
- Supuse que «solo el último movimiento propio de este teléfono» quiere decir el movimiento que la persona eligió al tocar «Deshacer» (el que decía la pregunta), no un rastro de qué teléfono lo anotó: el log no guarda de qué teléfono vino cada movimiento y agregarlo cambiaría el formato compartido.
- Pesé más que nada se pierda en los dos teléfonos y que el saldo cuadre con el log («Lo que ya tenías»), por encima de qué se ve en la hoja después.
- Me aparté un poco del arreglo que proponía R4 (`C.some(e=>e.id===x.id)` y `C.filter(e=>e.id!==x.id)`) por el caso sin `id`; el efecto en el caso real es el mismo.
- Duda: todo corrió en Chromium de escritorio con el servidor local; «volver a la app» se simula con `syncNow()`, no con un `visibilitychange` real.
- Sesgo posible: seguí la forma de la prueba de R4-03 (agente hermano) para que las dos se lean igual; no busqué otras carreras del ahorro fuera de esta.
