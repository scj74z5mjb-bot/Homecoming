# Plan: pasar la v7.115 y la v7.116 a la v8 (rama claude/v8-port-v7116)

Para la coordinación. Sale de un mapeo con agentes, solo leyendo: 4 lectores, 1 que cruzó todo y 3 revisores adversariales. Los revisores corrigieron 9 filas. Base: v8 en acbce98b, v7.115 en 204a454a, v7.116 en construcción. No empiezo hasta que me des el visto bueno, y no antes de que la v7.116 esté subida.

## Cómo es la v8 y qué quiere decir para el paso
La v8 es la v7.114 con una capa encima: armar_v8.py mete v8/css y v8/js al final de index.html. Los módulos reemplazan pocas funciones de la v7: scrCopy (04), render (06), shMore y openSheet por un momento (12), applyTheme (16), TIPS.savings (05), TIPS.debts (18) y shCuotas (19, envuelta). Ningún arreglo de la v7.115 ni de la v7.116 cambia esas funciones, salvo uno (abajo). Por eso casi todo llega al juntar la parte v7 de index.html y volver a correr armar_v8.py.

## Arreglo por arreglo
| Arreglo | Acción | Módulo v8 |
|---|---|---|
| v7.115: M-2, B-1, logro «una sola vez», B2 (6bs.4 y 6bs.8), B3 (.ics) | llega al juntar | ninguno los reemplaza |
| v7.115: V-1 «pagado el 15 nov.» en las filas | llega al juntar | 18-camino.js copia la small de #splitCard en la parada |
| **v7.115: V-1 en la hoja «Tus cuotas»** | **llevar al módulo** | 19-cuotas-pagado.js arma a mano `t('paid_on',…)` con el día solo; pasa a `paidOn(x.paid.date)`. Hay que agregar a cuotaspagado.cjs el caso del adelanto del mes anterior, que tiene que fallar con el módulo de hoy |
| v7.116: 6bu entero (P038, también toastLift de 6bu.15 p28), K064, K040, N4, P130, K098, K099, logros a–e | llega al juntar | ninguno los reemplaza; ver los riesgos de pantalla abajo |
| v7.116: «toca pagar» con la cuota pagada (la tarjeta tuya) | ya está en la v8 (fila 32) | si Wil lo aprueba para la v7.116, al juntar se queda el módulo de la v8 con paidOn |
| v7.116: K096 (atrás) | decidir | la v8 tiene su atras.cjs. Con PANT de 20 (09-una-hoja-a-la-vez), A5 y A6 caen en hojas que la v8 pasó a pantalla. La condición de k096 («movidos vacío») choca con las filas 26 y 32. Se corre atras.cjs sobre la v8 juntada y lo que cambia por diseño se anota en el spec 6v8 |
| 6bu.7 aviso «Tu pago al mes pasa a…» (`p.hint`) | revisar CSS de la v8 | la v8 pinta `p.hint` en gris de 13 px; quizá necesita la regla de las ayudas con cifras |
| Ya no aplica por el reacomodo | **ninguno** | el revisor buscó pantallas quitadas que toquen estos arreglos y no encontró ninguna |

## Lo que decide Wil (o vos)
**Decidido (Wil, 14 nov 08:21:57Z, por la coordinación):** la rama juntada lleva APP_V '8.0' y caché 'homecoming-v8.0'. En el paso 2 se cambian precarga.py, igual7112.py, igual7113.py e igual_color.py para que acepten v8.N además de v7.N. Cada una sigue fallando si APP_V y el caché no coinciden; eso se comprueba con un mutante. Las 5 pruebas de caché que chocan quedan con el mismo nombre.

**Agregado (Revisión, por la coordinación, 14 nov 10:56Z):** son 5 las pruebas de la v7.116 que pasan al acomodo de la v8: precarga.py, igual7112.py, igual7113.py, igual_color.py y además `v7116/k096_atras.py` (su condición «movidos vacío» choca con PANT de 20: se adapta a las pantallas de la v8, con un mutante que la haga fallar). `v8/sinperdidas.cjs` se corre contra la v7.116 sin la capa, no contra la v7.114 (6v8.5, de acuerdo 08:19Z). Dato de la Revisión: sobre una foto de las 07:17Z, la unión v8 + v7.116 pasa 16 de 18, y las 2 rojas ya eran rojas antes; se vuelve a medir sobre la unión real.

1. El nombre de APP_V y del CACHE de la rama juntada. La v8 trae '8.0-vista1' y 'homecoming-v8.0-vista2' (la vista1 se canceló). No se puede reusar un nombre ya publicado (regla 3). Con un nombre v8, precarga.py, igual7112.py, igual7113.py e igual_color.py fallan porque piden 'homecoming-v7.N': hay que decidir si la regla acepta nombres v8.
2. La referencia de las pruebas de la v8 (6v8.5: sinperdidas, recorrido, atras y ajustes.cjs). Hoy comparan contra la v7.114. Con P130, N4, K040 y K064 adentro, las cifras y los nombres cambian a propósito. Propongo que la referencia sea la v7.116 sin la capa.

## Punto de partida y congelamiento (pedido de la coordinación, 14 nov 08:19Z)
- **De qué commit parte:** de la punta de `claude/project-thread-lni42k` **después** de unirle `claude/v8-paralelo`. Anoto el hash exacto al empezar, y el plan se vuelve a medir contra él: el choque de git y la lista de módulos, porque v8-paralelo puede traer módulos nuevos que reemplacen funciones.
- **Congelamiento:** propongo congelar `claude/project-thread-lni42k` y `claude/v8-paralelo` desde que empieza el paso hasta que la rama del paso se une de vuelta. Si algo urgente tiene que entrar, va en la rama del paso o espera. Si no se congelan, al final del paso hay que medir otra vez y volver a juntar, con el riesgo de que un módulo nuevo tape un arreglo sin que nadie lo vea. Lo decidís vos.
- **6v8.5:** la referencia de las pruebas de la v8 pasa a ser la v7.116 sin la capa (de acuerdo la coordinación, 08:19Z). La razón: P130, N4, K040 y K064 cambian nombres y cifras a propósito, y contra la v7.114 esas diferencias saldrían como pérdidas. Se escribe en 6v8.5 en el paso 1, en la rama del paso, porque la rama de la v8 no es mía.

## Orden
1. Spec primero, en la rama nueva: fila 32 b con paidOn (6bt.1), 6v8.5 con la referencia nueva, 6v8.8 con K098 y el nombre de la versión.
2. claude/v8-port-v7116 desde la punta de lni42k ya unida con v8-paralelo. Juntar la v7.115 (204a454a). Conflictos medidos:
   - APP_V: la línea comparte renglón con FB_PHONE; se edita sin imprimirla.
   - sw.js: se queda el CORE -v3 de la v8 y se pone el CACHE nuevo.
   - 5 pruebas de caché.
3. paidOn en 19-cuotas-pagado.js, con su caso nuevo. Después `armar_v8.py` y `--comprobar`.
4. Juntar la v7.116 ya subida, con el hash fijo. Conflictos medidos: pruebas/v751/v750-4.py (la lógica de la v7.116 más las esperas de .fl-cielo de la v8) y pruebas/v8/atras.cjs (se queda la de la v8). Archivos que git junta sin conflicto pero que tocaron los dos lados: v792/aj.py, v766/t66-u6b.py, v751/v750-7.py, campostest.py y rev761/ronda6/h9pasan.py. Esos se leen a mano.
5. Pruebas: mathcheck e invariantes; pruebas/v7115 y pruebas/v7116; las de la v8 con la referencia nueva. Revisión de la matemática, Fable y la lista completa. Antes de cada push, fetch y la revisión de conflictos (regla de Wil, 14 nov 07:14Z). Con claude/v8-paralelo se coordina con vos antes de juntar.

## Riesgos que el mapeo encontró
- **Pruebas que leen texto escondido.** v1_pagado_mes, bu_fila y k064_nombres leen nodos que la v8 esconde con `.rc-fuera`, así que pueden pasar sin ver lo que sale en pantalla. Se agrega `checkVisibility` en esas tres, y el caso tiene que fallar.
- **camino.cjs** (18-camino.js usa moreTo, monthEnd y tlData) no tiene estados de K064 ni de N2. Se agregan los de k064_estados.json y los casos N2 de n4_f3.
- **partes.cjs** no reconoce «15 nov.» (paid_on_m). Hace falta un caso con un pago de otro mes.
- **Pruebas de la bienvenida.** Las v7.116 que la usan (bu_fechas, bu_dia, bu_salario, bu_horas) pueden fallar por tiempo con 15-bienvenida-flotando (520 ms) y 17-tus-horas (650 ms). Se agrega la espera de .fl-cielo, como en v750-4.
- **Pruebas que comparan contra la v7.115 congelada** (bu_igual, k098, k099, bu_fila, bu_ysi, bu_pegar, bu_tasa, bu_fechas, bu_uno, bu_salario, bu_stickers, n4_f3, p130 y k096). Contra la v8 fallan por diseño. Se corren con la referencia «v8 + v7.115 armada», y cada una se ve fallar con su mutante para que no quede una que no puede fallar.
- **6bu.2 b** devuelve el valor viejo sin disparar `input`, así que los módulos que achican la letra (01, 07, 10) pueden no reajustar. Hay que probarlo en «Ya pagué» y en la bienvenida.

## Filas nuevas del paso v7.116→v8 (14 nov, 16:40Z; no hay v7.117)
- **116-Q54, «el saldo baja dos veces».** Al terminar Armá tu plan, preguntar «¿Ya pagaste algo de esto este mes?». Si la persona dice que sí, el pago del mes queda anotado y el saldo que escribió no baja (₡440,000 se queda en ₡440,000, no baja a ₡393,376). Wil dijo que sí en la tarjeta del 14 nov a las 16:35:27Z (opción A), como excepción a la matemática congelada. Antes de construir hace falta un spec propio: cómo se elige la deuda y el monto, como en D1. La prueba la escribe otro agente y la matemática pasa por revisión.
- **116-Q50, céntimos de K064 sin more0.** Por ₡0.55 de redondeo, «Lo de más va a» nombra otra deuda. Toca `moreTo`, `targetDebt`, el paso 5 y H3. Es cálculo: hace falta un sí de Wil como excepción antes de construirlo. Todavía no se le preguntó.
- **Juicio de Revisión sobre rev761 P1/P2/P3/D0/PM (14 nov 19:41Z).** Está en /mnt/project-files/revision/2026-11-14-rev761-p123-juicio.md. Nada de esto frena la v7.116.
  - **Pruebas de App:** pasar el modelo de las filas en modo corto a P1/m6bh3v_spec.py y después fix2 (PM, pago a medias). Las dos cosas con revisión aparte y con la prueba nueva escrita por otro agente. No usar m6bh3v tal cual, porque rompe W3.
  - **P3, arreglo de la app de una línea:** con g=0, `bud1` pasa a Math.round. Cambia de ₡1 a ₡5 y algunos nombres en 14 de 6,300 casos. Revisión recomienda llevarlo a la v8. Como cambia cifras que se ven, decirle a Wil.
  - **E2:** `wz5_month_diff` sale después de pagar justo lo pedido. Es un error contra el spec (línea 542). Lo arregla App en la v8.
  - **Para Wil:**
    - P2: qué mínimos usa more0 y qué se nombra cuando F6 no nombra a nadie.
    - E1: 6y.2 no entra en el plan.
    - E3: choque entre 6bh.3 y 6t.7.
    - F5 A, junto con 116-Q50.
    - D0: texto viejo en 8e.7, 1574 y 1605.
