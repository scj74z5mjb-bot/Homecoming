# MATH-REDONDEO · arreglo (v7.51), ronda 2

Hallazgos: R1-03 (recibo y aguinaldo), 09-T3 (Save sin tocar), 09-T6 («paid of» con ruido de coma flotante).
Parche: `parche.diff`. Aplica sobre `claude/dreamy-faraday-wt46rh` en 9666926: lo generé con el worktree en esa punta. Con enteros no cambia nada visible.

## Qué cambió desde la ronda 1
El adversario tenía razón. Con `if(edited('bAmt'))`, si el pago quedó debajo de los mínimos, la hoja muestra 0 de más. Guardar no hacía nada, y escribir 0 tampoco, porque 0 es lo que ya dice el campo. Antes, Guardar subía el pago a los mínimos.
Ahora dice `if(edited('bAmt')||S.budget<mins())`. Es el mismo guardia que ya usa Armá tu plan al terminar (`if(B&&S.budget<mins())S.budget=mins()`) y la misma condición del aviso de Deudas (`plan_budget_short`). No hay texto nuevo.

## Qué cambia en `app/index.html` (4 líneas, cada una con `/* v7.51 · MATH-REDONDEO · … */`)
1. `freeCash()`: resta las partes ya redondeadas. El recibo, Hoy y Tu plata suman lo mismo.
2. Aguinaldo (`vSavings`): monto, ahorro y deuda enteros. «Para vos» es lo que sobra, así las tres partes suman el monto.
3. `startingDebt()` = `Math.round(totalDebt())+Math.round(principalPaid())`. Ya no sale 5441.4999….
4. `budget-save`: guarda si el campo cambió **o si el pago está debajo de los mínimos**. Con 299.5 sobre los mínimos, Guardar sin tocar ya no lo pasa a 300.

## Prueba: `pruebas/v751/math-redondeo.py` (`SOLO=r1` corre uno)
- r1 recibo, r2 aguinaldo, r3 Progreso en $, r4 Save sin tocar (con un control: si tocás el campo, sí guarda).
- **r5, nuevo:** el recorrido del adversario hecho con la interfaz, con datos de ejemplo. «Ya pagué» la Tarjeta BAC completa, bajo el pago a 0 de más y deshago en Progreso. Quedan ₡380,000 con mínimos de ₡435,500, y Deudas muestra el aviso. Guardar sin tocar da ₡435,500 y el aviso se va. Escribir 0 también da los mínimos. Lo mismo en $: un pago de 186.5 con mínimos de 187 sube a 187.

| Versión de `index.html` | r1 | r2 | r3 | r4 | r5 |
|---|---|---|---|---|---|
| v7.50 (sin parche) | falla | falla | falla | falla | pasa |
| ronda 1 | pasa | pasa | pasa | pasa | **falla** (380,000 y el aviso sigue) |
| ronda 2 (este parche) | pasa | pasa | pasa | pasa | pasa |

r5 cuida que no vuelva la regresión. Por eso pasa con v7.50: ahí Guardar ya subía el pago a los mínimos. Corriendo la prueba completa, los 6 casos pasan y la consola queda limpia (`console_errors: []`).

## Pruebas existentes (con el parche, leí cada valor)
- `invariantes.py`: los 8 en true, i18n es 779 = en 779, deshacer ok, `errors: []`.
- `mathcheck.py`: 240 escenarios con 0 diferencias, 400 nuevos sin diferencias, `split_sum_bad 0`.
- `v725test` (152 valores), `v727test` (86), `v729test` (98) y `v734test` (48): ningún false y todas las listas `errors_*` vacías.
- `campostest.py`: sale con 0 y `errores_consola: []`. Tiene 12 false, todos esperados (7 `okShared` y 4 `malo` de datos rechazados, más `dice_ya_anotaste`). Son los mismos 12 de la ronda 1.
- `seguridadtest.py`: lo corrí con una copia en el puerto 41873, no en el 8870 fijo, y el servidor ya se apagó. Todos los `*_hits` vacíos, `errores_de_pagina: []`, y `6_merge_aguinaldo` da «number». Los 6 false son rechazos esperados.
- Reglas: `grep -c '(?<'` da 0. I18N sin cambios. `esc(tg.name)` se conserva. Antes de cada edición revisé que el texto apareciera una sola vez.

## Lo que no toqué (decide Wilmer: 09-T2 y T5, igual que en la ronda 1)
- **$150 / $151 y $113 / $114:** igualarlos obliga a trabajar en centavos en $ o a cambiar el motor (mathcheck).
- **Essentials $820 / un mes $821:** la meta usa `ceil` a propósito, y pasarla a `round` mueve números que ya están fijados.
- No subí el caché de `app/sw.js` ni agregué la prueba a CLAUDE.md. Lo hace quien junte v7.51.
- Para la nota de v7.51 del spec, la hoja del pago al mes ahora guarda solo lo que cambiaste (syn-06). La excepción: si el pago está debajo de los mínimos, Guardar lo sube a los mínimos, como siempre.

## Cómo llegué aquí
- Supuse que el adversario tenía razón y lo verifiqué yo mismo antes de aceptarlo. r5 falla con la versión de la ronda 1 y pasa con v7.50.
- Usé el arreglo que él sugirió porque ya existe ese mismo guardia en Armá tu plan y coincide con el aviso de Deudas: menos código nuevo.
- Duda: con un pago apenas debajo de los mínimos por centavos (en $), Guardar ahora sube a los mínimos aunque el campo no se toque. Era lo que hacía v7.50, así que no lo cuento como cambio.
- Sesgo posible: quise salvar la ronda 1. Por eso corrí cada caso en las tres versiones en vez de confiar en la prueba completa.
- Skills: no cargué ninguno. Es un parche con informe corto para el orquestador. `code-review` aplicaba a medias, pero la revisión la hace el adversario del flujo.
