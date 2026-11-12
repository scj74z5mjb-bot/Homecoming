# v7.56 (spec 6l S, sin texto nuevo) · informe del constructor

Worktree `/home/user/Homecoming/.claude/worktrees/v756`, rama `proto/v756`, base `e6f8b37` (v7.55 arreglada). Todo empujado a `origin/proto/v756` después de cada commit. No toqué `main`, `claude/dreamy-faraday-wt46rh` ni el spec. No abrí ningún .xlsx. Caché sin cambiar (`homecoming-v7.55`), como pidió la tarea.

## Resultado corto

- **listatest: pasan los 29** (l01–l29) contra la punta (`V/despues.txt`, con `REPETIR=1`: nada inestable ni inconcluso). Contra `e6f8b37`: fallan 17 por valor, los mismos que dice el LEEME (`V/antes.txt`, `V/antes.err`).
- **Suite completa (CLAUDE.md + tourtest, primerusotest, ntest, iniciotest, cambiartest), valor por valor contra `e6f8b37`:** **sin regresiones.** 34 pruebas corridas contra las dos versiones (`V/suite/base/` y `V/suite/final/`, comparación clave por clave en `V/suite/COMPARACION.txt`). Todo lo que cambia es lo que el spec cambia a propósito o ruido de tiempo (cuadros, milisegundos, segundos, ids y códigos al azar). Las únicas que salieron rojas en la corrida final fueron `v727test` y `v751test` (R2-04): esperaban el 31 en setiembre; las ajusté (abajo) y repetidas pasan. `seguridadtest` cayó en las dos corridas por el puerto fijo 8870 ocupado (no por la app); repetida a mano pasa en las dos. listatest va aparte (29 de 29).
- **Tres pruebas viejas esperaban lo que el spec cambió y las ajusté** (cada una falla con v7.55 y pasa con v7.56, lo comprobé): `achtest` (la frase del primer sticker), `v727test` (la fila de una deuda del 31 en setiembre) y `v751/r2-04` (la fila y la hoja de la deuda del 31 en setiembre). Ninguna aserción de `lista6l/` se tocó.
- **Nada toca `simulate` ni `rank`** (ni `mathcheck.py`). Sin lookbehind (`(?<` = 0). Una clave nueva sin palabras (`pay_more_all`, «{min} + {more}», ES y EN): paridad igual (se quitó `stk_empty` en los dos idiomas).

## Commits (en el orden del plan)

| Commit | Ítem | Qué | Pruebas |
|---|---|---|---|
| e47d0c2 | — | (ya estaba) listatest y lista6l/ copiados sin cambios | — |
| a283e37 | 2 | Filas de Deudas, «Tus cuotas» y la hoja de la deuda con `dueThisMonth` (30 en noviembre, 28 en febrero). El dato sigue en 31: el formulario, el paso 1 y Ajustes lo muestran | l01–l03 |
| 0ff20c5 | 5 | `dueBeforePayday()`: con todo pagado, si una deuda con saldo toca el mes que viene antes del próximo día de pago, la tarjeta queda solo con «Todo lo de este mes está pagado» (y la puerta de la lista) | l04, l05, l27 |
| f25a02e | 11 (sin T7) | `topUnclear()`: empate en la tasa máxima o tasa máxima supuesta. Con los dos órdenes iguales: paso 4 `wz4_why_equal`(`_cuo`), Deudas `cmp_same`, Tu plan con «La más cara primero» la misma línea que con «La más pequeña primero» | l06–l09, l24–l26 |
| 2eaaf30 | 4 (frase) | Se quita `stk_empty` (ES y EN) y su `<p>`; `achtest` ya no la espera | l10, l11 |
| ab6bdd5 | 1 (filas) | La deuda de la bienvenida: fila «₡150,000 al mes · 20% · toca pagar el 15»; con ella sola, plural en Tu plan, «Cambiar mi pago» y Armá tu plan (pasos 2 y 5); en «Cuánto va a cada deuda» y el paso 5, sin palabra (`pay_more_all`) | l12–l15 |
| d6d83ae | D9 | Sin deudas con saldo y tasa > 0, las horas de Hoy cuentan todo y no sale `hours_cuo` | l16, l17 |
| cdcc149 | D7 (la siguiente compra) | Armá tu plan: «Guardar y agregar otra» con una compra a cuotas deja el formulario siguiente en «Compra a cuotas» (`wiz.nextType`). Deudas: «+ Agregar una deuda» igual, en esta sesión (`debtNextCuo`). «Cambiar» y corregir en el paso 1 traen el tipo de la deuda | l18–l20, l28 |
| 2bd3174 | D2 | «Más abajo»: reloj de 6,5 s desde que sale, por pantalla (`cueKey`: pestaña, paso de la bienvenida o de Armá tu plan); se va y no vuelve en esa pantalla; volver a una pantalla cuenta como nueva; esquiva los renglones de `[role=alert]` y `.onb-err` | l21–l23, l29 + sonda propia |
| 604dd7e | 2 (prueba vieja) | `v727test`: con el reloj en setiembre, la fila del 31 dice «30th» / «el 30» | falla con v7.55, pasa con v7.56 |
| ff48a15 | 2 (prueba vieja) | `v751/r2-04`: en setiembre la fila de Deudas y la hoja del 31 dicen 30; el dato sigue en 31 y recargar no lo toca | falla con v7.55, pasa con v7.56 |

Los dos últimos van aparte porque la suite completa los encontró después de empujar el ítem 2 (el LEEME decía que ninguna prueba buscaba «toca pagar el 31»; estas dos sí).

## Reglas que salieron al construir (el spec manda; esto es lo más cercano a lo aprobado, para que Wilmer lo vea)

1. **D9 y el préstamo al 0 %.** El spec fijó «en D9, un préstamo al 0 % cuenta como hoy». Lo leí como «cuenta como hoy en el motor»: `rank` ya trata una deuda con tasa 0 como «sin intereses» (`hot`), así que un préstamo al 0 % con compras a cuotas cuenta todo (189 h, ₡820,000). Es lo que exige l16 (c), que la tarea me pide hacer pasar sin tocarla. Si la frase quería decir «como en v7.55» (23 h, ₡100,000 y la línea de cuotas), l16 (c) y el spec se contradicen y hay que decidir cuál cambia. **Duda abierta, para Wilmer.**
2. **11 · «esa tasa»** es la tasa máxima entre las deudas con saldo que no son compras a cuotas (empate con ±0,005). Una tasa supuesta que no es la máxima no cambia nada (l26).
3. **11 · paso 4.** Cambia solo la rama en que los dos órdenes empiezan igual y la deuda es la más pequeña y la más cara a la vista (`same && plain`: antes `wz4_why_first` + `wz4_why_either`). Si solo queda de primera con los pagos de este mes (`wz4_why_first_month`, que no dice «la que cobra más intereses»), queda como en v7.55: `wz4_why_equal` diría «Es la más pequeña» de una que a la vista no lo es. Las ramas con «Después de…» (`nx`/`gen`) esperan T7.
4. **11 · con compras a cuotas** (l25: dos con intereses y una compra): el paso 4 cae en la misma rama y dice «Da casi igual… sin contar las compras a cuotas» (`wz4_why_equal_cuo`). Leí T7 («con 3 o más deudas») como las ramas `nx`/`gen`, no como «contando las compras» (duda D-2 del LEEME).
5. **11 · Tu plan con órdenes distintos y la tasa de arriba supuesta:** queda como hoy (`plan_aval`), como fijó el spec.
6. **1 · sin texto nuevo.** La fila junta claves que ya existen con « · » (`per_mo_amt` · `dv_apr_v` · `due_day`), como la fila de siempre juntaba `min_mo` · `due_day`. Para «₡20,000 + ₡5,000» agregué `pay_more_all: "{min} + {more}"` en ES y EN, sin palabras (como `dv_apr_v: "{apr}%"`), para no armar la frase en el código (regla 7).
7. **1 · paso 5 de Armá tu plan:** la fila de «Faltan de anotar» sin lo de más queda sin línea chica (antes decía «cuota»); con lo de más, «₡15,000 + ₡30,000». Con la de la bienvenida como única deuda viva, el paso 2 y el desglose del paso 5 usan el plural, igual que Tu plan (caso raro).
8. **1 · la hoja y el formulario** de la deuda de la bienvenida siguen con «Cuota del mes» / «Cuota al mes», el tipo «Préstamo» y la póliza (T1 espera; el spec lo dice). Así que en v7.56 la fila no dice «cuota» y su hoja sí.
9. **5 · «vence»** = deuda con saldo; su día del mes que viene se acota al largo de ese mes y tiene que caer **antes** del próximo día de pago (una deuda que toca el mismo día de pago no quita la frase).
10. **D7 · la memoria** de Armá tu plan vive en el borrador (`wiz.nextType`; por el código, viaja con el borrador al recargar y con la pausa del logo, no lo probé) y solo la pone «Guardar y agregar otra» con una deuda nueva, como dice plan-final. «Ya anoté todas» con una compra a cuotas no la pone: si volvés al paso 1, el formulario viene como siempre. La de Deudas es solo de esta sesión (no se guarda ni viaja en el respaldo).
11. **D2 · el reloj** cuenta desde la primera vez que sale en esa pantalla, no se reinicia al bajar y subir. Las hojas no cambian de pantalla: si el reloj se cumple con una hoja abierta, al cerrarla ya no sale. Si un render deja la misma pestaña (tema, idioma, otro teléfono), sigue el mismo reloj.

## Lo que se ve distinto (capturas propias en `V/capturas/`, 320 de noche y 390 de día; no comprobado en iPhone)

- Deudas: la fila de «Faltan de anotar» y de «Todas mis deudas» dice «₡4,000 al mes · 20% · toca pagar el 15».
- Hoy con todo pagado y una deuda antes del día de pago: la tarjeta es más baja (sin la frase). **A 320 «Más abajo» cae sobre el título «Todo lo de este mes está pagado» durante 6,5 s** (`capturas/hoy-pagado-320-dark.png`). El spec lo permite («El texto de la tarjeta del pago se puede tapar, como dice G (P4, espera)»), pero ahora tapa el título y no la frase: vale mostrárselo a Wilmer.
- Paso 5: la fila de «Faltan de anotar» sin línea chica es un poco más baja que las demás.
- Progreso: la tarjeta de logros sin la frase.

## Lo que no hice o no pude

- **revisor-entrega y revisor-iphone no los corrí:** como subagente no tengo la herramienta para lanzar agentes. Quedan para el orquestador antes de mostrarle nada a Wilmer (regla 12).
- **Caché:** no lo subí (la tarea lo pide así; lo sube quien una v7.56 con 6l R).
- **No comprobado en iPhone:** todo, sobre todo D2 (tiempos de Safari, el reloj con la app en segundo plano).
- No borré el CSS muerto de `.stk-empty` (no hace nada; quitarlo es otro cambio).

## Suite, valor por valor

| Prueba | rc base / final | Qué cambió valor por valor | Lectura |
|---|---|---|---|
| invariantes, journey, wiztest, v710, mathcheck, stktest, nametest, hoytest, v725test, v729test, v734test, synctest, v740test, presupuestocheck, presupuestotest, botonestest, margenestest, campostest, cuotastest, etiquetadtest, anillotest, primerusotest, iniciotest | 0 / 0 | nada | igual |
| onbtest | 0 / 0 | `underwater_render_s` 0.67 → 0.09 | tiempo |
| achtest | 0 / 0 (la ajustada contra v7.55: 1, `siguen_a_cero_ok` falso; `suite/base/achtest-ajustada.out`) | `siguen_a_cero_pantalla/frase` «Tu primer sticker…» → «» (arreglo 4); `tocable_al_abrir/*-nueva/abajo` ±1–5 px | la frase: a propósito. Los px: ruido; repetí achtest en las dos (`V/rep/`): la base contra sí misma ya difiere en tres de esas cinco medidas, y las dos repetidas (base contra final) solo difieren en la frase |
| syncfix | 0 / 0 | 16 claves `segundos` | tiempo |
| seguridadtest | 1 / 1 la primera vez (EADDRINUSE en 8870); 0 / 0 repetida | `1_cur_code` (código al azar) | igual |
| qtest | 0 / 0 | 8 textos del paso 5: «Faltan de anotar cuota ₡25,000» → «Faltan de anotar ₡25,000», «cuota ₡15,000 + ₡30,000» → «₡15,000 + ₡30,000» (también en dólares) | arreglo 1, a propósito; todos sus `ok` siguen verdaderos |
| ntest | 0 / 0 | fila «cuota ₡10,000 · 20%» → «₡10,000 al mes · 20%»; reparto «cuota · toca pagar el 15» → «toca pagar el 15» | arreglo 1, a propósito |
| cazatest | 0 / 0 | la ruta del archivo de detalle | igual (80 escenarios, 757 comparaciones, 0 diferencias) |
| cambiartest | 0 / 0 | la carpeta, el puerto y dos ids al azar | igual |
| tourtest | 0 / 0 | 157 claves, todas de animación: `cuadros`, `*_ms`, `max_por_cuadro`, `botones_fuera` (cuadros con la tarjeta fuera durante el desplazamiento), `primer_cuadro_dudoso`, `suelta_al_saltar` | tiempo; ningún `ok`/booleano cambia. El recorrido apaga «Más abajo» y no toca nada de lo demás |
| v727test | 0 / **1** | `debt_rows_ordinal`: la fila del 31 con el reloj en setiembre dice «30th» / «el 30» | arreglo 2, a propósito. Ajustada (604dd7e): pasa con v7.56, falla con v7.55 (`suite/*/v727test-ajustada.out`) |
| v751test | 0 / **1** (R2-04) | R2-04: la fila de Deudas y la hoja del 31 en setiembre dicen 30; R9-05: bytes y etag del index (cambió el archivo) y el orden de «vez» entre 200 y 304; R2-10 `frases_t` ES 85 → 86 (cuenta las llamadas a t() mientras se dibuja; en la misma corrida de la base, EN ya daba 86, así que lo leo como tiempo) | R2-04 ajustada (ff48a15): pasa con v7.56, falla con v7.55 (`suite/*/r2-04-ajustada.out`; `SOLO=r2-04 v751test.py` también pasa). Lo demás: igual, los 37 otros pasan |


## Archivos

- Informe: `V/INFORME.md`. Salidas: `V/antes.txt|err` (listatest contra e6f8b37), `V/despues.txt|err` (contra la punta), `V/suite/base/`, `V/suite/final/` (una `.out` por prueba y `_rc.txt`), `V/rep/` (achtest repetida), `V/capturas/`, `V/sondas/` (d2_volver.py y capturas.py), `V/comparar.py` (comparador valor por valor), `V/suite.sh`.

## Cómo llegué aquí

- **Supuse** que lo de v7.56 es la fila de la tabla y los «Detalles fijados», y usé plan-final como apoyo donde el spec no baja al detalle (claves, ramas del paso 4). Donde plan-final y el spec no decían, elegí lo que menos cambia lo que ya está aprobado y lo anoté arriba.
- **Pesé más** que listatest pase sin tocarla y que la suite no cambie salvo donde el spec cambia algo a propósito. Cada prueba vieja que ajusté la vi fallar con v7.55 y pasar con v7.56.
- **Dudas:** la frase del spec sobre el préstamo al 0 % en D9 (regla 1); el paso 4 con `wz4_why_first_month` (regla 3); que «Más abajo» tape el título de la tarjeta pagada a 320.
- **Sesgos:** soy el mismo tipo de modelo que escribió el plan, las pruebas y la crítica; las pruebas que ajusté las ajusté yo. La revisión independiente (revisor-entrega, otro modelo) falta.
- **Máquina cargada:** corrían a la vez las pruebas de otros agentes (6l R y otra suite). `seguridadtest` usa el puerto fijo 8870 y la primera vez chocó (EADDRINUSE) en las dos corridas; repetida a mano pasa en las dos.
- **Skills:** ninguno aplicaba (código, pruebas y un informe .md para el orquestador; no es una página, un documento compartido ni un gráfico).
