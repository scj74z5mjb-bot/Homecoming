# Adversario · verificación 6 (el encargo la llama «verificación 3») · Camino C («Te sugiero… ¿dale?») + D3-A sin apodos

Worktree `/home/user/Homecoming/.claude/worktrees/carril-2`, rama `proto/carril-2`, HEAD `5cbb4da`. Revisé los dos commits nuevos sobre `30ab004`, donde terminó mi verificación anterior: `2afd72d` y `5cbb4da`. Solo probé y escribí. No toqué código ni hice commits, y `git status` queda vacío.

**Sobre los nombres de archivo.** El encargo dice que mi informe anterior es `adversario.md`, pero ese es la verificación 4. El último es `adversario-2.md` (verificación 5, 08:56), con B7. Revisé los dos. El `adversario-3.md` viejo (verificación 3, 04:29) quedó copiado en `adv6/adversario-3-anterior-0429.md`.

Guiones y salidas, todo en `adv6/`:
- `oracle6.js` + `oracle6.py` → `oracle6.json` y `oracle6-full.txt`. Es un oráculo propio que simula aparte. Ahora también revisa Tu plan en Deudas.
- `flow6.py` → `flow6.json`. Casos anotados con los botones de verdad desde el paso 1.
- `b8.py`. El caso B8 contra `d7be5a5`, `30ab004` y HEAD. Las copias del `index.html` viejo están en `antes/`.
- `caps6.py` → `caps6.json`. Capturas y los siete ejemplos.
- `nick.py`. Busca apodos que hayan quedado en las pestañas.
- Pruebas: `t-*.txt`.

## Veredicto
**B7 quedó arreglado, y también el caso vecino (`5cbb4da`).** Con el préstamo de la mamá al 0 %, el paso 4 y Deudas ya dicen «sin contar las compras a cuotas». El monto y los meses son los del motor. El oráculo revisó:
- 12.329 pantallas del paso 4 en español y 2.168 en inglés, con nueve generadores. Tres son nuevos: préstamos de familia al 0 % con compras a cuotas, deudas que su propio pago deja en cero este mes, y todas al 0 %;
- 7.300 pantallas de Tu plan.

En el paso 4 no hay ninguna frase falsa. Ninguna prueba quedó debilitada.

**Queda un bloqueante, angosto: B8.** El arreglo de B7 no cubre un caso de Deudas que ya existía. Con un préstamo en su última cuota y compras a cuotas, Tu plan dice «Primero Zapatos, la más pequeña sin contar las compras a cuotas: esas van solas…» de una compra a cuotas. En la misma tarjeta, la fila de Zapatos dice «cuota ₡15,000 + ₡20,000». Se arregla con una condición.

## 1. Lo que marqué antes
| Hallazgo | Estado |
|---|---|
| **B7** · «de las que cobran intereses» de un préstamo al 0 % | **Arreglado** (`2afd72d`). Lo comprobé con el mismo caso: Mamá ₡200,000 al 0 % (cuota ₡6,549), Tarjeta ₡1,200,000 al 32 % (mínimo ₡81,366), Zapatos ₡40,000 × 6, ₡3,890 de más. **Paso 4:** «Te sugiero empezar por Mamá · Es la más pequeña, sin contar las compras a cuotas: la ves en cero en 9 meses. Empezar por la más cara te ahorraría ₡28,753 de intereses, menos de una semana de tu trabajo.» · «Mejor empezar por Tarjeta ›». **Al tocar la fila:** «Tu plan empieza por Tarjeta · Es la que cobra más intereses (32 % al año). Te ahorra ₡28,753…» · «Seguir con Tarjeta». **Deudas:** «Primero Mamá, la más pequeña sin contar las compras a cuotas: esas van solas…», con el mismo ₡28,753 en la comparación. **En inglés:** «It is the smallest, not counting installment purchases». En el generador `zerocuo` del oráculo (500 juegos de deudas, 1.884 pantallas del paso 4, 1.000 de Tu plan) no hay ninguna falla, y en 612 de esas pantallas la sugerida está al 0 %. **Pero ver B8**: en Deudas falta un caso. |
| Caso vecino del constructor (`cmp_cuo_one` con el préstamo al 0 %) | **Arreglado** (`5cbb4da`). Revisé `d_cmp_none_*` en todos los generadores: «Tus compras a cuotas no cobran intereses: los dos órdenes dan lo mismo…» nunca sale con una deuda que cobre intereses, y lo de más sí va a la más pequeña. |
| M15 (nadie cobra intereses) | Mejoró: ya no dice «de las que cobran intereses» de una compra a cuotas. Sigue diciendo «la que cobra más intereses» de una deuda al 0 % cuando todas están al 0 % (abajo). |
| M1, M2, M3, M4, M7, M10, M11, M13, M14, M16 | Sin cambio. Esperan a Wilmer o a la unión. |

## 2. El spec 6l punto por punto
| Pide el spec (6l A: F4 Camino C y F3 D3-A) | Estado |
|---|---|
| «Te sugiero empezar por {name}» | Está. |
| Porqué en plata y comparado | Está. En «Tarjeta cara»: «Es la que cobra más intereses (36 % al año). Te ahorra ₡405,021 de intereses frente a empezar por la más pequeña.», el mismo monto que Deudas. En el oráculo, el monto es siempre el del motor y la dirección del ahorro nunca sale al revés. |
| «Dale, por esa» | Está. |
| Fila-puerta «Mejor empezar por {otra} ›» | Está. Las variantes «Después de X, mejor seguir por Y ›», «Mejor seguir siempre por la más cara ›» y «Mejor pasarme a la que quede más pequeña ›» son SUPUESTOS del constructor y las aprueba Wilmer. |
| Estado «casi igual» | Está, pero **distinto** al literal del spec (M2). |
| La más pequeña también es la más barata, sin inventar ahorro | Está. |
| 6e7 A: al revisar arranca el tuyo, «Seguir con {el tuyo}», la sugerencia en la fila-puerta | Está. «Tarjeta cara» revisando: «Tu plan empieza por Préstamo de la cooperativa · … · Seguir con Préstamo de la cooperativa · Mejor empezar por Tarjeta principal › / Es la que te sugiero». El oráculo revisó cuatro modos (sin armar, revisando por cada orden, tocando la fila): título, botón y subtítulo siempre correctos. |
| Con una deuda no sale (6g) | Está. `wizChoice()` pide más de una deuda que no sea compra a cuotas. Con un préstamo en su última cuota y dos compras a cuotas se pasa del paso 3 al 5. |
| D3-A: fuera «bola de nieve», «avalancha», «camino», «Orden de ataque» (ES y EN) | Está. En el diccionario solo quedan los «camino» de recorrido que el spec conserva: «Cuánto del camino llevás», «8 % del camino», «acorta el camino». Esos son los que marca `caps6.py` en Progreso (`nick.py` los lista). Fuera del diccionario solo hay nombres internos (`'snowball'`/`'avalanche'`) y comentarios. |
| Hoja «¿Cuál me conviene?», dos tamaños, ejemplo exacto, regla en plata | Está: «La más cara primero: menos intereses. Debés ₡90,000 en una tarjeta al 36 % y ₡800,000 en un préstamo al 12 %. Por cada ₡1,000 que debés, la tarjeta te cobra ₡360 al año; el préstamo, ₡120. / La más pequeña primero: la ves en cero antes. / Te sugiero la más cara si te ahorra ₡277,457 o más (una semana de trabajo); si no, la más pequeña. / Con tus deudas, empieza por Tarjeta principal.» |
| Máximo 70 palabras | `method_sheet_words 70`. La forma de contar sigue siendo M1. |
| «¿Por qué este orden? ›» en Deudas | Está y abre la misma hoja. |
| Regla de 40 horas en el motor; nombres internos sin cambio | Está. Esta ronda no tocó `simulate`, `rank` ni `mins`. |
| Medir las palabras del paso 4 | Lo hizo el constructor: B7 pasa de 59 a 60 y C6 de 44 a 46; «Tarjeta cara» y «El de siempre» no cambian. Yo no volví a medir. |

## 3. Pruebas corridas (CHROME=chromium-1194, HEAD `5cbb4da`), leídas valor por valor
| Prueba | Leído |
|---|---|
| `mathcheck.py` | `scenarios 240, mismatches 0, paid_off 239, max_interest_diff 0, new_scenarios 400, new_mismatches {}, split_sum_bad 0, cuotas_scenarios 88, cuotas_mismatches 0, extra_to_cuota_with_interest_debt 0, only_cuotas_not_smallest 0, seq_mismatches 0, seq_changes_numbers 0, hits_mismatches 0, hits_months 6473`. Exit 0. |
| `invariantes.py` | i1–i6 e i8 en `true`, `i6_leaks []`. i18n **821/821**, `ok true`. Undo ok, confirm cancel `open True`, tour ok, `errors []`. Exit 0. |
| `wiztest.py` | `method_screen`: `shows_diff`, `shows_target`, `says_sugiero`, `other_door` y `no_nicknames` en `true`; `recommended snowball` (₡573,601 contra ₡571,779, 0 h). `result_rows_sum 260000 == result_budget 260000`, `layout_problems []`, `errors_390/360/320 []`. Los `false` son las banderas «no sé la tasa» de las deudas y `after.banner`, que se espera en `false`. Exit 0. |
| `v727test.py` | **98 `true`, 0 `false`**. Incluye `b7_mama_0_cuotas_step4/deudas/en` y `cuo_one_loan_at_0`. `b3_sweep`: n 400, nbad 0. `b4_sweep`: n 900, named 75, gen 27, nbad 0. `b4_sweep_mix`: n 450, nbad 0. `b4_sweep_zero`: n 600, z0 40, nbad 0. `method_sheet_words 70`. Todos los `errors_*` vacíos. Exit 0. |
| `v729test.py` | 88 `true`, 0 `false`; todos los `errors_*` vacíos. Exit 0. |
| `botonestest.py` | 320, 360 y 390, de día y de noche, con `wiz:0..5` (incluye el paso 4): sin `fuera` ni `cortado`. La única `columnas` es la permitida de Ajustes (`on|>seg`). `*-errores []`. Exit 0. |
| Extra: `cuotastest.py`, `v725test.py`, `journey.py` | `cuotastest`: los asserts pasan y `plan_order` trae el texto nuevo. Sus `false` son rechazos esperados de `okShared` y banderas de visibilidad. `v725test`: 89 `true`, 0 `false`. `journey`: 12 `true`, 0 `false`, `errors []`, idéntico a la verificación 4. Exit 0 en los tres. |

### ¿Debilitó pruebas?
No. Comparé el paso completo, de `49fab52` a HEAD, archivo por archivo:
- **`assert`:** la cantidad es igual o mayor en todos (`cuotastest` 0→45, `campostest` 23→23, `v727test` 2→2, `mathcheck` 1→1).
- **Claves `R[...]`:** no falta ninguna (`v727test` 61→91; las demás iguales).
- **Lo que cambió esta ronda:**
  - tres expectativas de texto pasan a «sin contar las compras a cuotas», que es la conducta que pide el arreglo;
  - `cuotastest.plan_order` además exige que no diga «cobran intereses»;
  - se agregan cuatro casos y una tanda del barrido;
  - el generador viejo sigue llamando `r()` las mismas veces, así que las tandas viejas no cambian;
  - el chequeo `'pequeña con cuotas'` sigue; solo se movió de línea.

### Revisión estática
- `(?<`: 0.
- `esc()`: esta ronda no pinta nombres nuevos. Los textos cambiados usan los mismos `{name}`, que ya pasaban por `esc()`.
- CSS: esta ronda no tocó CSS. En los siete ejemplos, en ES y EN, a 430 y 320, de día y de noche: `over []`, `small []`, `scrollWidth` igual al ancho y ningún error de consola.
- I18N: seis claves cambian en ES y EN, ninguna se agrega ni se quita, y se mantiene 821/821. Las `_cuo` se arman con `K(k)=k+'_cuo'`: se arma el nombre de la clave, no la frase.
- Commits con su trailer y sin identificadores de modelo en el mensaje.
- `code-review` (skill), nivel bajo, sobre `30ab004..5cbb4da` en el worktree: «(none)». Dio por buena la afirmación de que `cuoLast` «es la misma prueba que usa `rank`». No vio que `rank`, dentro de `simulate`, decide el mes 1 con los saldos que quedan después de los pagos del mes. Eso es B8.

## 4. Hallazgos

### BLOQUEA

**B8 · Con un préstamo en su última cuota y compras a cuotas, Tu plan dice que una compra a cuotas es «la más pequeña sin contar las compras a cuotas» y que las compras a cuotas «van solas», mientras la misma tarjeta le pone plata de más.**

Cómo reproducirlo (`adv6/flow6.py`, caso L1, anotado con los botones desde el paso 1; salario ₡700,000):
- **Datos:**
  - Préstamo «Préstamo del carro»: ₡45,000 al 18 %, cuota ₡50,000. Es la última cuota: la cuota cubre el saldo más el interés del mes. El paso 1 lo acepta.
  - Compra a cuotas «Zapatos»: ₡15,000 × 3.
  - Compra a cuotas «Tele»: ₡20,000 × 10.
  - «¿Cuánto más?» ₡20,000.
- **Paso 4:** no sale, porque hay una sola deuda que no es compra a cuotas.
- **Paso 5:** «Préstamo del carro · con esto queda en cero ₡45,675 · Zapatos · cuota ₡15,000 + ₡20,000 ₡35,000 · Tele · cuota ₡20,000».
- **Deudas, Tu plan, después de «Empezar mi plan»:**
  - «Primero **Zapatos, la más pequeña sin contar las compras a cuotas: esas van solas, con su cuota, hasta que terminan**. Queda en cero en unos 2 meses.»
  - «Con tus deudas, los dos órdenes dan lo mismo: Préstamo del carro es la única que cobra intereses y **las compras a cuotas van solas con su cuota**.»
  - Más abajo, en la misma tarjeta: «Zapatos · **cuota ₡15,000 + ₡20,000** · vence el 15».
- **En inglés:** «First Shoes, the smallest not counting installment purchases: those run on their own…».
- **Lo que hace el motor:** en el mes 1 lo de más va a Zapatos (`hits` mes 1: Zapatos), y desde el mes 2 a Tele. Las dos frases dicen lo contrario.
- **Capturas:** `adv-r6-l1-ultima-cuota-deudas-430-light.png`, `-320-dark.png` y `-430-light-en.png`. Miré las dos primeras: la frase y la fila de Zapatos se contradicen a la vista.
- **Con la mamá al 0 % (L2):** pasa lo mismo en Deudas. Ahí sí sale el paso 4, y dice «Te sugiero empezar por Zapatos · Con los pagos de este mes, queda de primera tanto por la más pequeña como por la más cara.» (ver M15). Capturas `adv-r6-l2-*`.

Causa:
- `cuoLast(S.debts)` mira los saldos de hoy: el préstamo está vivo y cobra intereses, así que da `true`.
- `rank`, dentro de `simulate`, decide el mes 1 **después** de los pagos del mes. El préstamo ya quedó en cero con su cuota, nadie más cobra intereses y las compras a cuotas compiten por saldo, como manda 6l D1.
- `targetDebt()` sale de ese mes 1, así que es Zapatos. La frase `plan_snow_cuo` se arma con la condición de hoy y la meta del mes 1.
- El comentario de `2afd72d` dice «siempre cierto: es lo que hace rank». En el mes 1 no lo es.
- `cmp_cuo_one` tiene la misma causa.
- **El paso 4 no tiene el problema.** Si nadie cobra intereses después de los pagos del mes, los dos órdenes son el mismo y sale la frase de «de cualquier forma», sin «sin contar». El oráculo lo confirma: 0 `sin_contar_of_a_cuota` en 12.329 pantallas.

Desde cuándo pasa (`adv6/b8.py`, el mismo recorrido en tres versiones):
- en `d7be5a5` (el paso de cuotas) y en `30ab004` decía «Primero Zapatos, **la más pequeña de las que cobran intereses**…». Es literalmente el texto de B7, dicho de una deuda que no cobra intereses, y B7 incluía Deudas;
- en HEAD cambió la frase, pero la afirmación sigue siendo falsa.

Frecuencia:
- en el generador `last` del oráculo (siempre hay una deuda con interés que su pago deja en cero este mes, con compras a cuotas), sale en **307 de 600** pantallas con «sin contar» en español y en **127** en inglés;
- `cmp_cuo_one` contradice el mes 1 en 126;
- en los otros ocho generadores, 0.

En la vida real solo pasa el mes en que la última deuda con intereses termina con su propio pago, y hasta que la persona anota ese pago. Después `cuoLast` da `false` y la frase cambia. Es angosto, pero es justo el mes en que alguien abre la app para ver qué sigue.

Por qué bloquea:
- es la misma clase que B7: una afirmación falsa en el porqué, que contradice las filas de la misma tarjeta;
- es la parte de Deudas que B7 marcaba y que el arreglo dice cubrir.

Cómo arreglarlo, sin tocar el motor:
1. **`plan_snow_cuo`:** usarlo solo si además `tg.type!=='cuotas'`. Si no, sale `plan_snow`, que es cierto: «Primero Zapatos, la más pequeña. Queda en cero en unos 2 meses y libera… para Tele».
2. **`cmp_cuo_one`:** usarlo solo si esa deuda no queda en cero este mes con su propio pago (`monthSplit(...).clears`), o si ninguna compra a cuotas recibe plata de más este mes (`sp.amount[i] > dueMin`). Si no, sale `cmp_cuo_none` o `cmp_equal`. Hay que medir cuál dice la verdad.
3. **Si se prefiere una sola regla:** calcular `cuoLast` con los saldos que quedan después de los pagos del mes, que son los que ve `rank`.
4. **Pruebas:**
   - en `v727test`, el caso L1 con su texto exacto en Deudas: que no diga «sin contar» de Zapatos y que no diga «van solas» si Zapatos recibe plata de más este mes;
   - en el barrido, una deuda en su última cuota (tipo `loan`, cuota ≥ saldo × (1 + tasa/1200)) y la condición «si Tu plan dice "sin contar las compras a cuotas", la meta no es compra a cuotas».

### MENOR

- **M18 · «esas van solas, con su cuota, hasta que terminan» es falso cuando las deudas con intereses terminan antes que las compras a cuotas** (fuera de este paso, pero es el más importante de los menores).
  - **Qué pasa:** desde que se acaban las deudas con intereses, lo de más va a la compra a cuotas más chica. Así lo dice la segunda mitad de 6l D1: «si solo quedan compras a cuotas, lo de más sí va a la más chica». La frase dice lo contrario.
  - **Cuánto:** en el oráculo pasa en `zerocuo` 193 de 500 pantallas con ese texto, `mix` 107 de 500, `zero` 55 de 188 y `six` 16 de 124.
  - **Ejemplo** (`mix`/`zerocuo`, `oracle6.json`): Mamá ₡100,000 al 0 % (₡10,000), Tarjeta 2 ₡90,000 al 36.48 % (₡2,951), Compra 3 ₡40,000 × 3, Compra 4 ₡10,000 × 9, pago ₡75,537. La Tarjeta termina en el mes 4, y en el mes 5 lo de más ya va a Compra 4, que todavía tiene cuotas.
  - `cmp_cuo_one` («las compras a cuotas van solas con su cuota») tiene el mismo problema después de la única deuda con intereses.
  - **De dónde viene:** el texto es del paso de compra a cuotas (`d7be5a5`); `2afd72d` solo le cambió el arranque («esas van solas»). En el ejemplo «Compras a cuotas» sí es cierto: la tarjeta termina en el mes 11 y la compra más larga en el 10.
  - **Arreglo propuesto** (lo aprueba Wilmer): «…esas van solas, con su cuota, mientras te quede una deuda con intereses.».
  - **Por qué lo dejo como menor:** no es de este paso y no lo marqué antes. Si el orquestador cuenta el paso de cuotas dentro de esta revisión, es bloqueante: contradice 6l D1.
- **M15 (se amplía) · Nadie cobra intereses después de este mes.**
  - **Los casos:** todas las deudas al 0 %, o la única deuda con intereses termina este mes con su pago (L2).
  - **Lo que dice:**
    - el paso 4 dice «Te sugiero empezar por Zapatos · Con los pagos de este mes, queda de primera tanto por la más pequeña como por la más cara.» de una compra a cuotas al 0 %;
    - con todas al 0 %, dice «Es la más pequeña y también la que cobra más intereses.»;
    - Deudas, con el orden por la más cara, dice «Primero X, la más cara (0% al año)».
  - **Cuánto:** en el oráculo, `allzero`: 618 pantallas del paso 4 con «la que cobra más intereses» de una deuda al 0 %; `last`: 600 con «queda de primera… por la más cara» de una compra a cuotas.
  - **De dónde viene:** ya pasaba en `30ab004`. Hace falta un texto para «ninguna cobra intereses», que es la propuesta del constructor y la aprueba Wilmer.
  - **Captura:** `adv-r6-l2-ultima-cuota-mama-paso4-320-dark.png`.
- **M17 · «la más pequeña» de la única deuda que no es compra a cuotas.**
  - **Dónde:** en el ejemplo «Compras a cuotas», que Wilmer va a ver.
  - **Lo que dice:** Tu plan dice «Primero Tarjeta Credix, la más pequeña sin contar las compras a cuotas…». Es la deuda más grande de la pantalla (₡1,015,920), y justo debajo dice «Tarjeta Credix es la única que cobra intereses». Es cierto, pero se lee raro.
  - **De dónde viene:** ya pasaba en `d7be5a5`, con «la más pequeña de las que cobran intereses».
  - **Arreglo propuesto:** con una sola deuda que no sea compra a cuotas, «Primero {name}: las compras a cuotas van solas…».
  - **Captura:** `adv-r6-demo-cuotas-deudas-plan-320-dark.png`. En esa captura de elemento la barra de pestañas fija sale encima; es de la captura, no de la app.
- **M1, M2, M3, M4, M7, M10, M11, M13, M14, M16:** sin cambio desde la verificación 5.

### Lo que intenté y no se rompió
- **Paso 4, oráculo:** 12.329 pantallas en ES y 2.168 en EN.
  - **Generadores:** solo tarjetas; préstamo y tarjetas; con compras a cuotas; préstamo al 0 %; familia al 0 % con compras a cuotas; última cuota; todas al 0 %; empates al 36.48 %; seis deudas con pólizas.
  - **Variantes:** cuatro modos; salario de ₡450,000 a ₡1,200,000, o sin salario; pago desde los pagos exactos hasta 1,6 veces.
  - **Resultado:** ningún «sin contar» fuera de lugar, ningún «cobran intereses», ningún «Después de» falso, ningún «otra queda más pequeña» falso, ningún monto distinto del motor, ningún ahorro escondido y ningún título, botón o fila-puerta mal. `simcheck_bad 0`: el oráculo y `simulate` coinciden.
- **Tu plan, 7.300 pantallas:** el nombre de la meta es siempre el del motor, salvo en B8. `cmp_cuo_none` es cierto y el monto de la comparación es el del motor.
- **Los siete ejemplos**, sin armar y revisando, en ES y EN, a 430 y 320, de día y de noche: nada se sale, nada bajo 14 px y sin errores de consola. «Muchas deudas pequeñas» sugiere «Celular a cuotas», que es un préstamo al 24 % (`type:'loan'`): coherente con D5.
- **Números entre pantallas:** `v725test` (89/0) y `journey` (12/0) dan lo mismo que antes, y esta ronda no tocó ningún número.
- **Una sola deuda:** no sale el paso 4. Probé solo una deuda con interés y compras a cuotas.

## 5. Capturas (2×, `adv-r6-*.png`, 70 en total)
- **Paso 4:** «Tarjeta cara» y «El de siempre», sin armar, revisando y tocando la fila, a 430 y 320, de día y de noche: `p4-{cards,base}-{nuevo,revisar}-*`, `p4-cards-swap-*` y `p4-cards-{nuevo,revisar}-430-light-en`.
- **Hojas y Tu plan:** la hoja desde el paso 4 y desde Deudas (`hoja-paso4-*`, `hoja-deudas-*`) y la tarjeta Tu plan (`deudas-plan-*`).
- **B7 arreglado:** `b7-mama-0-{nuevo,swap}-*` y `b7-deudas-plan-*`.
- **Estados de la verificación 4:** `gen-*` y `cuotas-nuevo-*`.
- **B8:** `l1-ultima-cuota-deudas-*` y `l2-ultima-cuota-mama-{paso4,deudas}-*`.
- **M17:** `demo-cuotas-deudas-plan-*`.
- **Lo que miré:** `l1-ultima-cuota-deudas-430-light`, `l1-ultima-cuota-deudas-320-dark`, `l2-ultima-cuota-mama-paso4-320-dark`, `b7-mama-0-nuevo-320-dark`, `demo-cuotas-deudas-plan-320-dark` y `p4-cards-revisar-320-dark`. Nada cortado.

## 6. Limpieza
`/t-invariantes.txt` y `/t-wiztest.txt` (de la verificación 4) siguen en la raíz del contenedor. No están en el repo y hay que borrarlos a mano. Esta ronda no dejó nada fuera de mi carpeta, y el worktree está limpio.

## Cómo llegué aquí
- **Supuse** que la verdad es lo que hace `simulate` mes a mes. Por eso el oráculo simula aparte y lo comparo con `simulate` antes de confiar en él.
- **Busqué B8 a propósito.** El arreglo afirmaba «`cuoLast` es lo que hace `rank`», y `rank` corre después de los pagos del mes. Probé la única forma de que esas dos cosas se separen: una deuda con interés que su propio pago deja en cero.
- **Pesé más** las frases falsas que el estilo. B8 bloquea aunque sea angosto, igual que B7. M18 es más frecuente, pero lo dejé como menor porque viene del paso de cuotas y no lo marqué antes. Lo digo para que el orquestador decida con eso a la vista.
- **Dudas:**
  - no sé cuántas personas abren la app justo el mes de la última cuota sin haberla anotado;
  - en mi primera corrida el oráculo marcó fallas falsas por ids repetidos en mi generador («Mamá» y «Papá» con el mismo id) y por pantallas del paso 4 que yo forzaba aunque la app no las muestra. Las corregí antes de contar.
- **Sesgos:**
  - soy el mismo modelo que escribió el código y los informes anteriores, y el texto de B7 salió de mi propia sugerencia;
  - quien busca romper tiende a marcar de más, y por eso dejé como menor lo que viene de antes del paso.
- **Skills:**
  - usé `code-review` en nivel bajo, y aplica a medias: devolvió «(none)» y no vio B8, porque no revisa lo que la pantalla afirma frente al motor. Esa parte quedó para el oráculo con Playwright;
  - no aplicaban los de documentos, gráficos ni artefactos: el informe es Markdown para el orquestador.
