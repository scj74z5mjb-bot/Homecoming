# R2-08 · Adversario 1 — RECHAZADO (un callejón sin salida que antes no existía)

Parche: `scratchpad/v751/R2-08/parche.diff`. Worktree `wf_781f4aea-675-44`, puesto en `7e2ce8c` (punta de `claude/dreamy-faraday-wt46rh` hoy; `app/index.html` es idéntico al de `6ed1d74`). `git apply --check` y `git apply`: limpio. Copia del parche aplicado: `adv/parche-adversario-1.diff` (no agregué ni cambié código).

## 1 · ¿Arregla lo que dice? Sí

`pruebas/v751/r2-08.py` pasa (exit 0, `errors: []`): el 15-11-2027 con el monto de 2026 el paso `agui` vuelve; al anotar otro monto se va con `aguiYear=2027`; ventana 1-11 a 20-12 igual; datos viejos sin año cuentan como de este año; `aguiYear` viaja en `shared()` y `okShared`/`okFile` lo aceptan.

## 2 · Lo que lo rompe: si el aguinaldo es el mismo, el paso no se puede cerrar

Caso real y común: el salario no cambió, el aguinaldo tampoco. Guion `adv/borde.py` (reloj fijo, zona CR, blur real sin `dispatch_event`):

| paso | qué hice | `stepsList()` | `S.aguiYear` |
|---|---|---|---|
| 2026-11-15 | anoto 1 500 000 y salgo del campo (Tab) | `[pay]` | 2026 |
| 2027-11-15 recargo | el paso vuelve | `[pay, agui]` | 2026 |
| toco el paso | la hoja abre con el campo ya en `1500000` | | |
| solo miro y salgo (Tab) | | `[pay, agui]` | 2026 |
| escribo el mismo 1 500 000 y salgo | | `[pay, agui]` | 2026 |
| borro el campo, escribo 1 500 000 y salgo | | `[pay, agui]` | 2026 |
| escribo 1 500 001 y salgo | se va | `[pay]` | 2027 |

Causa: el único lugar que pone `S.aguiYear` es el `change` de `#agui`, y el navegador no dispara `change` si el valor al salir del campo es el mismo que al entrar. El paso `agui` no trae `no:true` (no se puede cerrar como el de gastos del año). Resultado: del 1 de noviembre al 20 de diciembre, 50 días, «Tu aguinaldo» en «Próximos pasos» llevando a una hoja donde no hay nada que hacer. En v7.50 el paso no volvía (el hallazgo), pero tampoco fastidiaba sin salida. Esto es una regresión de uso para el caso más probable, y el parche no lo menciona (las «Notas» del arreglador hablan de que la hoja muestra el monto viejo, no de que el paso se queda pegado).

Cómo salir sin texto nuevo: en `data-action="tab"` con `data-scroll="agui"` (o al abrir la sección del aguinaldo) marcar `S.aguiYear` con el año de hoy si `S.aguinaldo>0`, de modo que mirar la hoja cuenta como «ya lo revisé». Es una decisión de comportamiento (mirar = confirmar); si no convence, la otra salida (vaciar el campo cuando el año es viejo, o un botón «Sigue igual») cambia lo que se ve y es de Wilmer, como ya decía el hallazgo («lo decide Wilmer», 6e5 D). El spec no se tocó (regla 1): eso también queda para quien integre.

## 3 · Lo que sí está bien (probado)

- `grep -c '(?<' app/*.html` → 0 en los cuatro.
- Diccionario I18N: el parche no toca ninguna línea `clave:"…"` (0 líneas del diff dentro del diccionario); los textos `st_agui_t`/`st_agui_b` son los mismos. Sin texto ni diseño nuevo.
- Ediciones exactas: 4 líneas, cada una única (load, stepsList, SH_KEYS, change).
- esc(): `aguiYear` nunca va a HTML; con `aguiYear='<b>x</b>'` llegado de otro teléfono el HTML no lo contiene, `okShared` lo acepta, la app sigue (`G_raro`).
- `invariantes.py`: 8 invariantes true, i18n 779/779 ok, undo ok, errors []. `hoytest.py`: 0 false, errores []. `mathcheck.py`: 240 escenarios 0 mismatches, 400 nuevos {}, split_sum_bad 0. `v725test.py`: 0 false, exit 0. Salidas en `adv/*.txt`.
- Bordes del arreglo (`adv/borde.py`): bienvenida nueva (nada guardado) a 320 px de noche: `load()` no toca nada (`aguiYear=null`, sin errores). Sin deudas: `[plan, agui]`. Restaurar un archivo de v7.50 en 2027: cuenta como de este año y al recargar queda 2027 (no fastidia). Plan compartido de un teléfono v7.50 (sin `aguiYear`): `applyShared` borra el año local y cuenta como de este año. `merge3`: el que anotó gana (`{1600000,2027}` y `{1700000,2027}`). `load()` usa `save(true)`: no dispara el respaldo; `load()` corre después de declarar `SY` (línea 2096), sin zona muerta.
- No se subió el caché de `sw.js` (lo hace quien integre v7.51; el arreglador lo dice).

## Veredicto

Rechazado por la sección 2: el arreglo cumple lo pedido pero deja un paso que no se puede cerrar cuando el monto se repite. Hace falta una salida (sin texto: marcar el año al abrir la sección; con texto o vaciando el campo: decisión de Wilmer).

## Cómo llegué aquí

Supuse que «aguinaldo igual al del año pasado» es común (es casi el salario de un mes; si el salario no cambió, el monto es el mismo). Pesé más el callejón sin salida de 50 días que el acierto del arreglo, porque el hallazgo original era «no vuelve» y el parche lo cambia por «vuelve y no se va». Dudas: Wilmer podría preferir que el paso se repita hasta que uno confirme, pero hoy no hay forma de confirmar sin cambiar la cifra; y no sé si «abrir la hoja = confirmar» le parece bien. Sesgo posible: buscar algo que rechazar; lo compensé reproduciendo el caso con blur real (no con `dispatch_event`) y en tres variantes, y dejando claro que lo demás pasa.
