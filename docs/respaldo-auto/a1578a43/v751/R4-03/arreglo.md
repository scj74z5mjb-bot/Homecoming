# R4-03 · Guardar una hoja de algo que el otro teléfono ya borró (ronda 2)

**Estado: listo.** Parche en `parche.diff`. Aplica limpio sobre `claude/dreamy-faraday-wt46rh` tal como está hoy: **9666926** (la rama avanzó desde 7e2ce8c; mi worktree venía de f4146a1 y lo puse en 9666926 antes de tocar nada). Verificado con `patch --dry-run -p1` sobre una copia limpia de la rama: aplica sin desfase. Sin cambio visible, sin texto nuevo, sin tocar la matemática.

## Qué cambió desde la ronda 1
El adversario tenía razón: en la misma hoja de la deuda, con el mismo escenario, «Quitar» (`debtRemove`) tiraba `pageerror: Cannot read properties of undefined (reading 'name')` y la hoja quedaba abierta con el botón muerto. Agregué la línea que faltaba, con el mismo patrón:
`if(!d){closeSheet(true);render(true);return;}` al inicio de `debtRemove`, antes de la pregunta. No pregunta nada: no hay qué quitar.

## Arreglo completo (app/index.html, 4 líneas, todas fuera del I18N)
Si el registro ya no está en `S`: `closeSheet(true);render(true);` y salir sin guardar. Comentario `/* v7.51 · R4-03 · … */` en cada uno.
- `payConfirm`: `d` se busca antes de revisar el monto (si no, con el total vacío la hoja seguía muerta por el `return` de R8-07).
- `debtSave`: `if(!o){…return;}` antes de escribir `o.name`.
- `debtRemove`: la línea nueva de esta ronda.
- `case 'yearly-save'`: igual, con `break`.

`yearly-remove` no necesita nada: filtrar algo que ya no está no falla y la hoja se cierra. Los otros botones de esas hojas (tipo de deuda) no tocan el registro.

## Prueba: `pruebas/v751/r4-03.py`
Dos teléfonos con `servidor/local.mjs` en un puerto al azar (20000–59999, se apaga al final), reloj fijo, `APP` y `CHROME` del entorno, `assert`, JSON. Cuatro casos (pago, deuda, gasto y **quitar**, nuevo) y tres controles. El caso nuevo: A abre la hoja de d3, B quita d3, A sincroniza y toca «Quitar»; revisa `errores==[]`, hoja cerrada, `pregunta=false`, pagos iguales, A y B con el mismo plan y B sin deudas.

| versión | EXIT | qué sale |
|---|---|---|
| sin parche (HEAD 9666926) | 1 | `pago.hoja_abierta=true`; `deuda` y `gasto` con `setting 'name'`; `quitar` con `reading 'name'`; las cuatro abiertas |
| parche de la ronda 1 (sin la línea nueva) | 1 | solo `quitar` falla: `reading 'name'`, `hoja_abierta=true` |
| con el parche | 0 | `errores=[]` en todo; las cuatro hojas cerradas; `quitar`: `pagos 6=6`, `mismo_plan=true`, `B_deudas=[]`; controles: `baja=22000` (40.000 − 18.000 de póliza), pagos 5→6, nombres guardados |

Salidas en `r2/` (`sin_parche.out`, `ronda1.out`, `con_parche.out`).

## Pruebas de la zona, con el parche (valores leídos; salidas en `r2/`)
- `syncfix.py`: EXIT 0, 80 `true`, 0 `false`, `errores: []`.
- `synctest.py`: EXIT 0, 39 `true`, 0 `false`, `errors: []`.
- `seguridadtest.py`: EXIT 0, `errores_de_pagina: []`; los 6 `false` son los rechazos esperados, idénticos a la ronda 1.
- `campostest.py`: EXIT 0, `errores_consola: []`; los 12 `false` (`okShared`, `malo`, `dice_ya_anotaste`) son los esperados, idénticos a la ronda 1.
- `v729test.py` (hoja de deuda y de gasto): EXIT 0, 0 `false`, 10 listas `errors_*` vacías.
- `v725test.py`: EXIT 0, 0 `false`, 16 listas `errors_*` vacías.
- `invariantes.py`: EXIT 0, i1–i8 `true`, i18n es=779 en=779 ok, deshacer y confirmación bien, `errors: []`.
- `mathcheck.py`: 240 escenarios, 0 desajustes; 400 nuevos, 0; `split_sum_bad: 0`.

Reglas: `grep -c '(?<'` = 0; el diff toca las líneas 1546, 1812, 1817 y 2089 (el I18N va de 383 a 1087): ningún texto nuevo; no mete texto de usuario en HTML.

## Lo que no toqué
- `app/sw.js` sigue en `homecoming-v7.50`: el salto a v7.51 lo da quien arme la versión.
- Nota v7.51 del spec: igual, la arma quien junte los parches.
- `extraConfirm` sale sin aviso si la deuda elegida ya no está; un aviso pide texto nuevo (decisión de Wilmer, R8-04).
- La vista previa de «Ya pagué» sigue mostrando el nombre viejo mientras escribís; se cierra al tocar el botón.

## Cómo llegué aquí
- Supuse que «la hoja de la deuda» incluye todos sus botones, como dijo el adversario; por eso sumé «Quitar» y también revisé `yearly-remove` (no falla).
- Pesé más que la prueba distinga las tres versiones (sin parche, ronda 1, ronda 2) que solo pasar con el parche.
- Duda: «volver a la app» se simula con `syncNow()`, no con un `visibilitychange` real; todo en Chromium de escritorio.
- Sesgo: no busqué más allá de las tres hojas del hallazgo (historial de pagos, «Deshacer»); si fallan con algo borrado, es otro hallazgo.
