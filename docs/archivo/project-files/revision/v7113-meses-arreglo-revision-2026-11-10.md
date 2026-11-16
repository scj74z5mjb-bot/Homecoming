# v7.113, 6bl.3, arreglo de F1 y F2 · Revisión xhigh, 10 nov 2026

**Pedido.** App, por la coordinación (06:39Z): revisar el arreglo de F1 y F2 en proto/v7113 (spec en 71d94053, código en 15124102) y comprobar pruebas/v7113/meses.py, que según App falla con 90ccdb87 y pasa ahora. Las pruebas viejas quedan para cuando App avise. Solo leí y corrí copias.

Corrí sobre 4d4357b5, la punta de la rama (app de 15124102, md5 46295c92…). El informe anterior: `v7113-meses-revision-2026-11-10.md`.

## Respuesta corta

- **F1 y F2 quedan arreglados.** Mi lector da lo que dijo App: en p4_pagada_grande, el paso 4, el paso 5 y Tu lista dicen 18; en huerfano, «Tus intereses» dice 1 año y 8 meses en las dos filas.
- **meses.py hace lo que dice App, con una salvedad.** Pasa con la app nueva (25 casos). Falla con 90ccdb87 en p4_pagada_grande y huerfano, en español y en inglés. El tercer estado (plan de 1 mes igual al mínimo) pasa con 90ccdb87: era un hueco de la prueba, no un error de la app.
- **Mutantes:** los 5 que probé mueren.
- **Queda un caso raro (F2b), en un número que ninguna otra pantalla repite.** Con un pago a una deuda borrada que se asignó a otra deuda, «Solo el mínimo» puede decir un mes de más. En los 384 estados de igual7112 pasa 1 vez; antes del arreglo había 5 de ese tipo. Detalle en la sección 3.
- **igual7112 queda en rojo con la app nueva:** 14 de 384 estados dan distinto de su v7.112 parcheada. Los 12 que muestra el registro son los cambios de F1 (paso 4) y de F2 («Solo el mínimo»): sus parches todavía tienen la cuenta vieja. Uno de ellos es F2b. App tiene que ponerlos al día (sección 5).

## 1. El arreglo

- **F1, paso 4** (`wizWhy`): el mes de «la ves en cero» sale ahora de `planEndQ`, desde la base del mes, la misma cuenta que el paso 5. En el camino viejo usa lo mismo que el paso 5: el plan desde los saldos de hoy, más 1 si el mes de esa deuda ya se pagó.
- **F2, «Tus intereses»:** `mB = calN(M, Q.sh)`, con el mismo corrimiento que `mA`. En el camino nuevo `Q.sh` es siempre 0: ahí no cambia nada.
- **El spec** (71d94053) dice lo mismo que el código, en los puntos 3 y 5 de «Dónde cambia». La frase vieja del paso 4 («el plan empieza este mes») ya no está.

## 2. Lo que leí en pantalla

Mi lector de la vuelta anterior, más 6 estados nuevos, con la app nueva y la de 90ccdb87:

| Estado | Paso 4 | Paso 5: queda en cero | Tu lista | Intereses: plan / mínimo |
|---|---|---|---|---|
| p4_pagada_grande | 18 (antes 17) | mayo de 2028 (18) | 18 | 37 / 54 |
| huerfano | — | — | 20 | 20 / 20 (antes 20 / 19) |
| f1_viejo: F1 con un pago a una deuda borrada | 18 (antes 17) | mayo de 2028 (18) | 18 | 38 / 55 (antes 38 / 54) |
| f1_medias: el pago de la del paso 4 a medias | 18 (igual) | mayo de 2028 (18) | 18 | 37 / 54 |
| f2b_A_pagada y f2b_B_pagada: dos deudas, camino viejo «covered» | 3 (antes 2) | febrero de 2027 (3) | 3 | 8 / 29 (antes 8 / 28) |
| **att_A**: dos deudas, camino viejo por asignación | — | — | 2 y 8 | **8 / 29** (antes 8 / 28) |

- Los 8 estados de la vuelta anterior y los 4 de borde dan lo mismo que antes, menos las dos filas arregladas.
- En el camino viejo «covered», la app cuenta todas las deudas como pagadas este mes. Por eso usar el corrimiento del plan para «Solo el mínimo» da bien ahí (29 es lo correcto en f2b).

## 3. F2b · «Solo el mínimo» con un pago asignado

- **El caso** (att_A, 20 nov 2026): Tarjeta de ₡300,000 (mínimo ₡30,000) y Chica de ₡50,000 (mínimo ₡2,000). Un pago de noviembre a una deuda borrada, asignado a Tarjeta. Chica no tiene pago este mes.
- **Lo que pasa:** con la asignación, `planEndQ` va por el camino viejo. Tarjeta cuenta como pagada este mes y Chica no. El plan termina con Tarjeta, así que `Q.sh` = 1. Pero con solo el mínimo la más larga es Chica: 29 meses desde este mes, o sea marzo de 2029, N = 28. La app dice «2 años y 5 meses» (29). Antes del arreglo decía 28.
- **Lo que no pasa:** ninguna otra pantalla muestra ese número, así que no hay dos pantallas que se contradigan. Es un mes de más contra la regla.
- **Qué tan raro es:** hace falta un pago de este mes a una deuda borrada, asignado a otra deuda, dos deudas o más, y que la más larga con solo el mínimo tenga otro estado de pago que la última del plan.
- **Lo medí en los 384 estados de igual7112** (misma semilla), contra la regla por deuda. 11 van por el camino viejo. Con la app nueva, 1 rompe la regla (azar227: dice 5, la regla da 4). Con la de 90ccdb87 rompían 5 (azar13, azar23, azar99, azar118 y azar268). El arreglo mejora mucho, pero no cierra todo.
- **Arreglo posible (inferido, no lo probé):** en el camino viejo, darle a cada deuda su propio corrimiento: el mayor de (meses con solo el mínimo − 1 + 1 si esa deuda ya pagó este mes). Con eso huerfano y f2b siguen igual, y att_A da 28.
- Según la regla de Wil, una diferencia conocida no se sube sin arreglo o sin su sí.

## 4. meses.py

**Qué prueba.** 18 casos armados con su propio motor (`_motor_propio.py`, escrito desde el spec, sin leer `simulate`): planes de 1, 2, 13, 14, 22 y 33 meses, con y sin el pago del mes, en ES y EN. Más los 3 estados de mi informe, escritos a mano, en ES y EN. En cada caso compara Deudas, los pasos 2, 4 y 5, Tu lista y «Tus intereses» con el mes de su fecha.

| Corrida | Casos que fallan (de 25) |
|---|---|
| app nueva (15124102) | 0 |
| v7.113 de 90ccdb87 | 4: p4_pagada_grande y huerfano, ES y EN |
| v7.112 (86723f82) | 20 |

| Mutante | Resultado |
|---|---|
| F1 al revés: el paso 4 desde los saldos de hoy | muere (p4_pagada_grande ES y EN) |
| F1 solo con «más 1 si ya pagó», sin la base del mes | muere (p4_pagada_grande ES y EN) |
| F2 al revés: `mB = calN(M)` | muere (huerfano ES y EN) |
| «Hoy pagás lo mismo» pide mA > 1 | muere (same_1_mes ES y EN) |
| `calN` sin el − 1 | muere (24 de 25) |

**Huecos (no bloquean):**
- En los 18 casos armados, el pago de este mes va al préstamo, nunca a la deuda del paso 4. F1 solo lo cubre el estado escrito a mano.
- No tiene el caso F2b.
- Solo Chromium, con un reloj fijo por caso.

## 5. igual7112 con la app nueva

- Corrida completa (384 estados, semilla 7113): **roja**, 14 estados distintos. El registro muestra 12; no vi los otros 2.
- **Paso 4** (7 de los 12): la app nueva dice un mes más que la v7.112 parcheada. El parche M3 de igual7112 todavía calcula desde los saldos de hoy, la cuenta de F1.
- **«Tus intereses»** (5 de los 12): «Solo el mínimo» dice un mes más. El parche M5 todavía es `M − 1`, sin el corrimiento. Cuatro de ellos son un plan igual al mínimo, donde ahora las dos filas dicen lo mismo. El quinto es azar227, el caso F2b.
- **¿El paso 4 nuevo es el correcto?** Abrí esos estados con la app nueva y comparé el paso 4 con el paso 5, con el mismo lo de más y el mismo camino. En 13 lecturas el paso 5 nombra la misma deuda, y las 13 dan el mismo mes. En las demás, el paso 5 nombra otra deuda (la primera que llega a cero), así que no se pueden comparar.
- **Lo que hace falta:** poner al día M3 y M5 de igual7112 con las fórmulas nuevas, sin copiar F2b.

## 6. Lo que falta antes de subir

1. F2b: arreglarlo o que Wil diga que se acepta.
2. Poner al día igual7112 (sección 5).
3. Las pruebas viejas que esperan meses del plan (13 en mi informe anterior; App dice unas 17): las reviso cuando App avise.

La subida la decide Wil.

## Archivos

En `/mnt/project-files/revision/v7113-meses-arreglo-revision-2026-11-10-guiones/`:

- `mes_extra.py` y `mes_extra2.py`: los 6 estados nuevos, con un diagnóstico aparte (meses con solo el mínimo y si cada deuda ya pagó; no es lo que se ve). `mes_*_n3.json`: lo que leyó con la app nueva; `mes_extra*_n.json`: con la de 90ccdb87.
- `z.json`, `z.jsonl`, `zig.json` y `zig.jsonl`: las corridas. `registros/`: sus registros.
- `ig_insp.py` e `ig_insp*.json`: el paso 4 contra el paso 5 en los estados de igual7112 que dan distinto. `ig_f2b.py`, `ig_f2b.json` (app nueva) e `ig_f2b_viejo.json` (90ccdb87): F2b en los 384 estados.
- En los archivos, `<trabajo>` es mi carpeta de trabajo.

Llamadas: modelo claude-opus-5-5, esfuerzo xhigh, sin subagentes. Empecé después de las 06:39Z y terminé a las 07:15Z.

## Fuentes

- `app/index.html`, `docs/HOMECOMING-v7-SPEC.md` y `pruebas/v7113/meses.py` de 4d4357b5; la app de 90ccdb87 y la de 86723f82 (git). Son primarias.
- Mis corridas en Playwright con Chromium 1194. Son primarias.
- La nota de la coordinación, que solo usé para saber qué pedía App.

## Cómo llegué aquí

- Lo que más pesé: leer las pantallas yo mismo, con estados que meses.py no tiene (el camino viejo por las dos vías y un pago a medias). Así salió F2b.
- La causa de F2b la saqué del código y del diagnóstico de la página. Que 28 es lo correcto lo saco de la regla del spec (N = mes de la fecha − este mes) aplicada a «solo el mínimo», que no muestra fecha. Es una lectura mía.
- Duda: no sé cuánta gente llega al camino viejo por asignación. Lo supongo muy raro.
