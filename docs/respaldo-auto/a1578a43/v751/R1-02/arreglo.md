# R1-02 · archivo o teléfono sin `fund.monthly`: nunca NaN (v7.51)

Cubre R1-02 y lo que se cita de R3-04 (montos que faltan) y R5-03 (`name`, `theme`, `onboarded` al restaurar). Sin cambio visible: ningún texto nuevo; se usan «Ese archivo no es un respaldo de Homecoming.» y «No se pudo respaldar. Se intenta de nuevo solo.», que ya existen.

## Reproducido (v7.50, Playwright)
- Un archivo igual al estado pero sin `fund.monthly` pasa `okFile`, se pregunta «¿Restaurar?», sale «Respaldo restaurado.» y `freeCash()` queda en NaN. Desde v7.50 (a6) `money()` convierte NaN en 0, así que hoy no se lee «₡NaN» sino **«No alcanza por ₡0»** en Hoy y Tu plata: número falso igual.
- `name:{a:1}`, `name` de 31 letras, `name:7`, `theme:'x'`, `onboarded:'no'` y `onboarded:null` también se aceptaban.

## Qué cambió (`app/index.html`, 5 ediciones, cada una única; comentarios `/* v7.51 · R1-02 · … */`)
1. `okShared`: nuevo `rq=(e,ks)=>ks.every(k=>e[k]!==undefined)`; se exige que **vengan** `salary`, `essentials`, `budget`, `fund.balance` y `fund.monthly`. Vale para el archivo (`okFile`) y para lo que llega del otro teléfono (la fusión borraba la clave que faltaba y `applyShared` la sacaba de `S`, misma NaN).
2. `okFile`: `name` vacío o texto de 30 o menos (el mismo tope de `slice(0,30)` y `maxlength`), `theme` ausente o `auto`/`light`/`dark`, `onboarded` ausente o booleano.
3. `freeCash`: `(S.fund.monthly||0)`, como ya hacen el recibo (`shUntil`) y Tu plata (`moneyTop`). Cubre el dato malo que ya esté adentro por una versión anterior.

**`null` sigue entrando y cuenta como 0.** El spec (v7.45) lo dice explícito («Un monto vacío (`null`) se acepta»; «cuenta como 0, como cualquier monto que no se puede leer») y no es teoría: en el corpus de v7.45 hay 20 estados reales (`montos_grandes`, en 20 versiones) con `budget:null`, porque un monto de 309+ dígitos daba `Infinity` y `JSON.stringify` lo guarda como `null`. Mi primera versión exigía número y rechazaba esos 20; la corregí. `null` no da NaN (`null` resta como 0); lo que daba NaN era `undefined`, y ninguna versión guardó esos campos ausentes.

## Prueba nueva: `pruebas/v751/r1-02.py`
Convenciones de `campostest.py` (APP y CHROME del entorno, reloj fijo 2026-09-30, `assert`, JSON). Cuatro partes:
1. **Rechazados** (sin pregunta, toast «Ese archivo no es un respaldo…», `S` igual, `okFile` false): sin `fund.monthly`, sin `fund.balance`, `fund:{}`, nombre objeto/31 letras/número, tema `x`/objeto, onboarded texto/null.
2. **Aceptados** (control): nombre de 30, nombre null, archivo viejo sin `name`/`theme`/`onboarded`/`tips`/`toured`, tema dark y light, onboarded true, ahorro en 0; y los `null` (`fund.monthly`, `fund.balance`, `budget`, `salary`, `essentials`): entran, `freeCash()` finito y con el valor exacto (101,292 y 561,292 en el ejemplo), sin NaN/undefined/Infinity en Hoy ni Tu plata.
3. **Ya adentro**: `delete S.fund.monthly` y `S.fund.monthly=null` → Hoy y Tu plata muestran ₡101,292 (el monto correcto), no NaN.
4. **`okShared`** (camino del otro teléfono): sin cualquiera de los cinco montos → false; en null → true.

- Con parche: pasa, `errores_consola: []`.
- Sin parche (misma prueba contra `index.html` de HEAD vía `APP=`; no usé `git stash` porque el stash es compartido entre worktrees): falla en `sin_fund_monthly` (`pregunta: True`, «Respaldo restaurado.», `freeCash_finito: False`).

## Corpus: el parche no rechaza nada real
`okFile` y `okShared` reales, página original contra parchada, sobre 4,632 estados de 278 archivos (censo de 60 versiones de v7.42 y los estados de borde de v7.45): 200 rechazos en las dos (los mismos: infinitos y «settings_raros», ya rechazados antes). Diferencia: 0. (Script en `scratchpad/v751/R1-02/corpus.py`.)

## Pruebas existentes (valores leídos, no solo el código de salida)
- `mathcheck.py`: 240 + 400 escenarios, 0 diferencias (regla 10).
- `seguridadtest.py`: 39 claves, todos los `*_hits` vacíos, `errores_de_pagina: []`; los dos `False` (`1_cur_joined`, `5_clave_joined`) son lo esperado (el plan malo no conecta).
- `synctest.py`: 41 claves, `errors: []`, ningún `False`.
- `campostest.py`: 23 claves, `errores_consola: []`, a3 (restaurar malos/bueno) ok.
- `v734test.py`: 48 claves, las 7 listas de errores vacías.
- `invariantes.py`: `errors: []`, `ok` en todo.
Corrí seguridadtest, synctest y campostest dos veces: con la primera versión (estricta) y con la definitiva.

## Fuera de este parche (a propósito)
- **`app/sw.js` no sube de versión** (regla 3): lo hace una sola vez quien junte los cinco parches de v7.51, si no chocan entre sí.
- Los demás campos de R3-04 (`debts.balance/min`, `payments.total`, `yearly.amount`, `month` 1–12) y el `Object.assign(sample(),d)` que rellena con el ejemplo lo que el archivo no trae: fuera de R1-02, y R3 mismo pide decisión de Wilmer.
- Un `null` en `salary` o `essentials` se acepta como antes (v7.45/v7.50): la app lo trata como 0 (Hoy pide agregar lo básico). Si Wilmer prefiere rechazarlo, hay que aceptar rechazar esos 20 estados viejos.

## Cómo llegué aquí
- **Supuse** que «rellenar con 0 donde el spec lo diga» apunta a la frase de v7.45 («cuenta como 0») y que la decisión de la síntesis («rechaza montos vacíos… como en v7.45») no pretendía contradecir el spec en `null`. Elegí: ausente → rechazar; `null` → 0.
- **Pesé más** el corpus real que la sugerencia literal de R1 («exigir número»): rechazar `null` rompía 20 estados que la verificación de v7.45 contó como legítimos.
- **Dudas:** `onboarded:null` lo rechazo aunque `onb()` lo trataría como «ya pasó la bienvenida»; ninguna versión lo produce. `S.hours` sigue nullable a propósito (no estaba en el hallazgo).
- **Sesgo posible:** buscar que la prueba falle sin parche me llevó primero a la versión estricta; el corpus la corrigió. No probé en iPhone real.
