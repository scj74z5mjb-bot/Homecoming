# Adversario · «Compra a cuotas» (reintento del paso)

Revisé el paso en el worktree `/home/user/Homecoming/.claude/worktrees/carril-2` (rama `proto/carril-2`, HEAD `c2559a3`). Solo probé y escribí: no toqué código ni hice commits, y `git status` sigue vacío.

**Qué entra en el paso:**
- primera corrida: `dc272ce`, `afaf6f3`, `1618642`, `0eed6bf`, `6a091e0` y `d7be5a5`;
- reintento: `2e2491a` y `c2559a3`;
- también miré `25db7f1`, `2afd72d` y `5cbb4da`, que son del paso F4 pero cambian textos de cuotas.

Todo lo que corrí está en `adv3/`:
- `oracle7.js` + `oracle7.py` → `oracle7-all.json` y `oracle7-all.txt`: un oráculo propio de Tu plan que simula aparte;
- `probe.py` y `probe2.py` → `probe.json` y `probe2.json`: casos reproducidos con los botones de la app;
- `caps.py` → `caps.json`: capturas, desbordes, letra y números entre pantallas;
- `t-*.txt`: salidas de las pruebas.

Las capturas son `adv-r2-*.png` (57, a 2×). Los `adv-*.png` sin `r2` son del adversario anterior (04:58).

## Veredicto

**No pasa: hay 4 bloqueantes.**

Lo que el reintento vino a arreglar sí quedó arreglado. B8 y M17 ya no aparecen, el motor coincide con `mathcheck`, y el oráculo no encontró nada malo en `plan_snow_cuo`, `plan_cuo_one`, `cmp_cuo_none`, `cmp_equal_cuo` ni en el «libera … para {next}» de `cuoNext`: revisó 7.800 pantallas de Tu plan en español y 1.600 en inglés. Ninguna prueba quedó debilitada y las 10 pruebas que corrí pasan.

Pero quedan cuatro cosas que rompen el paso:
- **B1.** M18 sigue abierto en una variante: la frase «tus compras a cuotas se terminan solas» sale aunque una compra reciba lo de más.
- **B2.** Hoy dice «Este mes terminás una» de una compra que termina el mes que viene, y el `.ics` no avisa la última cuota.
- **B3.** La hoja de deuda no revisa los datos de una compra a cuotas. Eso deja un respaldo que no se puede restaurar, o una deuda de ₡4.9 millones en cero con sticker incluido.
- **B4.** En Armá tu plan, tocar una compra a cuotas y guardarla sin cambiar nada le sube el saldo.

## 1. El spec 6l y el encargo, punto por punto

| Pide | Estado |
|---|---|
| Tipo `type:'cuotas'` con tres cajas (cuánto pagás, cuántas faltan, qué día) en el paso 1 y en la hoja de agregar deuda | **Está.** Capturas `adv-r2-paso1-cuotas-*` y `adv-r2-hoja-agregar-cuotas-*`. **Pero la hoja no revisa las cajas** (B3). |
| La app deriva saldo = cuota × cuotas, tasa 0 y mínimo = cuota | **Está** (`wizRead`, `debtSave`). **Distinto** al editar una compra cuyo saldo no es múltiplo de la cuota (B4). |
| Ayuda del tipo: «tasa cero, minicuotas, Credix, crédito de tienda; si cobra interés, es Préstamo» | **Está en el paso 1** (`wz_type_cuo_h`). **Falta en la hoja de Deudas** (M5). |
| Línea «Si esta cuota ya viene dentro del pago mínimo de tu tarjeta, no la anotés aparte» | **Está**, igual en el paso 1 y en la hoja. |
| D1 = no en `rank`, en los dos órdenes; con solo compras a cuotas, la más chica; `mathcheck` en el mismo commit con ≥ 40 escenarios | **Está** (`dc272ce`): 44 escenarios × 2 órdenes, 0 diferencias. |
| D2: cuentan en el total de horas y en el tarrito, no en la frase grande de Hoy | **Está.** Hoy marca 234 h sin las compras a cuotas. Deudas, «Debés en total» y Progreso marcan 418 h con ellas. La tarjeta Credix da 234 h en la tabla y en Hoy. Ver también M2. |
| Deudas agrupa «Tus cuotas · {al mes}» con una fila por compra | **Está:** «Tus cuotas · ₡115,000 al mes», «Zapatos · ₡15,000 al mes · falta 1 · día 28». |
| Hoy avisa cuando una termina este mes, en una clave, con la frase (i) | **Está la frase** (`cuo_end_one`). **Avisa de más** (B2). Ver M1 sobre lo que la frase promete. |
| `okShared`/`okFile` aceptan el tipo y rechazan compras a cuotas con tasa ≠ 0 o sin cuota; un plan viejo sigue válido | **Está.** Pero la propia app crea compras a cuotas sin cuota (B3), y la fusión puede armar una con tasa (M4). |
| La fusión y el respaldo pasan el tipo | **Está** (`mergeList`; `synctest` 39/39). |
| CSV y `.ics` lo incluyen | **Está.** El `.ics` lleva `COUNT`, pero cuenta mal cuando la cuota del mes ya se pagó (B2). |
| Pagar una cuota baja el saldo exactamente una cuota; «Ya pagué» no habla de intereses | **Está:** `pay [75000,0,25000,3]`, y la hoja solo dice «Una compra a cuotas no cobra intereses…». |
| Ejemplo «Compras a cuotas» (una tarjeta al 36 % y cuatro compras) | **Está** (`0eed6bf`). |
| Lo que dice Tu plan con compras a cuotas es lo que hace el motor (B8, M17, M18 de F4) | B8 y M17 **arreglados**. M18 **a medias** (B1). |

## 2. Pruebas que corrí (CHROME=chromium-1194, HEAD `c2559a3`), leídas valor por valor

| Prueba | Leído |
|---|---|
| `mathcheck.py` | `cuotas_scenarios 88`, `cuotas_mismatches 0`, `extra_to_cuota_with_interest_debt 0`, `only_cuotas_not_smallest 0`, `scenarios 240`, `mismatches 0`, `paid_off 239`, `max_interest_diff 0`, `new_scenarios 400`, `new_mismatches {}`, `split_sum_bad 0`, `seq_mismatches 0`, `seq_changes_numbers 0`, `hits_mismatches 0`, `hits_months 6473`. Exit 0. |
| `wiztest.py` | `method_screen`: `shows_diff`, `shows_target`, `says_sugiero`, `other_door` y `no_nicknames` en `true`; `recommended snowball`.<br>`result_rows_sum 260000 = result_budget 260000`, `layout_problems []`, `errors_390/360/320 []`.<br>Los `false` son esperados: las banderas «no sé la tasa» y `after.banner`. Exit 0. |
| `v725test.py` | 89 `true`, 0 `false`.<br>`inv1`: 520000 = 520000 en los 7 casos.<br>`hours`: 132 en `floor`, `payHours`, `hoy`, `jar` y `rows`.<br>Todos los `errors_*` vacíos. Exit 0. |
| `seguridadtest.py` | Los rechazos dan `true`: `1_cur_rechazado`, `2_id`, `3_fecha`, `4_method`, `8_proto_no_entra`, `9_fecha_no_tumba`, `9_bueno_vuelve`, `11_monto_infinito`, `13_validador_ok`.<br>Los `false` son lo que se espera: `tipo_con_html`, `id_constructor`, `id_tostring`, `moneda_html`, `1_cur_joined` y `5_clave_joined`.<br>`errores_de_pagina []`. Exit 0. |
| `synctest.py` | 39 `true`, `server_unit_detail []`, `errors []`. Exit 0. |
| `campostest.py` | Asserts a1–a14 pasan. `a3_buenos.demo_cuotas [true,true]`. Los `okShared false` de `a3_malos` son esperados. `errores_consola []`. Exit 0. |
| `invariantes.py` | i1–i6 e i8 en `true`, `i6_leaks []`, i18n **824/824** con `ok true`. Undo ok, `confirm cancel open True`, tour ok, `errors []`. Exit 0. |
| `hoytest.py` | Todo `true`, `orden` como antes, `errors_*` vacíos. Exit 0. |
| Extra: `cuotastest.py` | Todos los asserts pasan, incluido el bloque 6b (B8 y M18). `errs_*` vacíos. Exit 0. Ojo: su `ics_count` da por buena la cuenta que está mal (B2). |
| Extra: `v727test.py` | 98 `true`, 0 `false`. `method_sheet_words 70`. Exit 0. |

Mis salidas son iguales a las del constructor (`r2/f-*.txt`), menos el código aleatorio de `seguridadtest`.

### ¿Se debilitaron pruebas?

No. Leí el diff de `pruebas/` commit por commit, en los 8 del paso más los tres de F4 que tocan cuotas:
- ningún `assert` ni caso quitado;
- los cambios de expectativa siguen los textos nuevos (`plan_order`, `cmp`, `b7_mama_0_cuotas_deudas`);
- en `v727test` el número de ejemplos pasa de 6 a 7;
- `mathcheck` suma condiciones a su `assert` y no quita ninguna.

La excepción es `cuotastest.ics_count`, que es nuevo y asegura una conducta equivocada (B2).

### Revisión estática

- `(?<`: 0 en el archivo y 0 en lo agregado.
- `esc()`: todos los nombres nuevos pasan por `esc()` (`tg.name`, `hotD.name`, `nxt.name`, `ce[0].name` y la lista de `names`).
- I18N: 824/824. Hay 27 claves nuevas en ES y EN y ninguna sin par.
- CSS: el paso no lo toca.
  - La letra de 12–13 px en los elementos nuevos viene de las clases que ya existían (`.eyebrow` 12, `.hint`/`small` 13). Con la letra B de F1 (carril 1) pasan a 14. Hay que revisarlo al unir.
  - En ES y EN, a 430 y 320, de día y de noche: `scrollWidth` igual al ancho y ningún elemento fuera de pantalla.
- Palabras que el spec quita: «se te cae una» no aparece. «Bola de nieve», «avalancha» y «orden de ataque» solo quedan en comentarios.
- Números entre pantallas con el ejemplo «Compras a cuotas»:
  - Hoy: 234 h y ₡1,015,920, más ₡795,000 en compras a cuotas.
  - Deudas: ₡1,810,920 y 418 h; «Debés en total» da lo mismo.
  - Progreso: ₡644,080 pagados de ₡2,455,000.
  - «Lo que te queda»: ₡110,000, igual en Hoy y en Tu plata.
  - La lista del mes suma ₡195,000, que es el pago del plan.
  - Todo cuadra con D2.
- `code-review` (skill), nivel bajo, sobre el rango del paso: «(none)». Aplica a medias: lee el diff, pero no ve lo que la pantalla afirma frente al motor ni los datos que cambian al guardar. No encontró ninguno de los cuatro bloqueantes.

## 3. Hallazgos

### BLOQUEA

**B1 · Tu plan dice «tus compras a cuotas se terminan solas, con su cuota» cuando el motor les manda lo de más y las termina antes.** Es M18 otra vez, en el caso que el arreglo no cubrió.

Cómo reproducirlo (`adv3/probe.py`, caso P4, anotado con los botones desde el paso 1; salario ₡700,000):
- **Datos:**
  - Tarjeta «Tarjeta Credix»: ₡800,000 al 30 %, mínimo ₡60,135, día 15.
  - Compras a cuotas: Zapatos ₡15,000 × 7 (día 5), Tele ₡10,000 × 16, Refri ₡10,000 × 14 y Lentes ₡10,000 × 8 (día 20).
  - «¿Cuánto más?» ₡6,822, para un total de ₡111,957.
- **El paso 4 no sale.** El paso 5 dice: «Terminás todo en 13 meses (octubre de 2027).»
- **Deudas, Tu plan:**
  - «Primero Tarjeta Credix, la única que cobra intereses. Queda en cero en unos 13 meses.»
  - «Con tus deudas, los dos órdenes dan lo mismo: lo de más va a Tarjeta Credix hasta que quede en cero, y **tus compras a cuotas se terminan solas, con su cuota**.»
- **El motor** (`simulate`, `opts.hits`):
  - en el mes 13 lo de más va a «Refri+Tele»;
  - Tele (16 cuotas) y Refri (14 cuotas) quedan en cero en el mes 13, igual que la tarjeta: Tele 3 meses antes y Refri 1 mes antes, con plata de más.
  - Es justo lo que pide 6l D1 («si solo quedan compras a cuotas, lo de más sí va a la más chica»). La frase dice lo contrario.
- **En inglés:** «…your installment purchases end on their own, with their installment.»
- **Capturas:** `adv-r2-p4-cuotas-solas-430-light-es.png`, `-320-dark-es.png` y `-430-light-en.png`.

Causa: en `vDebts`, `cmp_cuo_one_then` solo sale si alguna compra a cuotas termina **después** que la deuda con intereses (`!(P.payoff[d.id]<=P.payoff[hotD.id])`). En el mes en que la tarjeta queda en cero, lo que sobra pasa a las compras a cuotas (el `for` de `simulate` sigue por el orden). Si con eso terminan ese mismo mes, el `payoff` es igual y la app elige «se terminan solas».

Frecuencia (oráculo `oracle7`): `cmp_cuo_one` sale 554 veces con una deuda con intereses y de 1 a 5 compras a cuotas (generador `cuo1`), y en **134** es falso. En el generador `cuo1small` sale 202 veces y es falso en 10. Es el perfil de la hija de la tester («una Credix con tasa y seis cuotas al 0 %»). El ejemplo «Compras a cuotas» no lo muestra, porque ahí todas terminan antes que la tarjeta.

Por qué bloquea: es la misma clase que B7, B8 y M18, una frase del porqué que el motor desmiente. Además, M18 era uno de los tres hallazgos que este reintento debía cerrar.

Cómo arreglarlo, sin tocar el motor:
- **La regla:** «se terminan solas» solo si ninguna compra a cuotas recibe plata de más en ningún mes (`opts.hits`, que ya existe), o si ninguna termina antes de lo que da su cuota (`P.payoff[d.id] < cuoLeft(d)`). Si no, va `cmp_cuo_one_then`.
- **La prueba:** agregar el caso de arriba a `cuotastest` con el texto exacto.

**B2 · Hoy dice «Este mes terminás una» de una compra a la que todavía le falta una cuota, y el `.ics` no avisa la última.**

Cómo reproducirlo (`adv3/probe.py` P1 y `probe2.py` b):
- **Datos:** reloj del 10 de octubre de 2026; «Tele» compra a cuotas ₡15,000 × 2, día 5.
- **Se paga la cuota de octubre** con «Ya pagué», fecha 5 de octubre.
- **Hoy:** «Tus cuotas · Este mes terminás una: Tele. Desde noviembre te quedan ₡15,000 más al mes.»
  - Tele todavía tiene la cuota del 5 de noviembre.
  - El paso 1, con la misma compra (1 cuota, día 5), dice «Termina en noviembre de 2026».
  - Deudas dice «falta 1».
  - Captura `adv-r2-p1-hoy-falso-aviso-430-light-full.png`. En la misma pantalla, «Pagos de este mes» dice «Tele · pagado el 5 ✓».
- **Pasa igual si se paga antes del día.** Tele con 2 cuotas, día 20, pagada el 10 de octubre: «Este mes terminás 2: Zapatos, Tele. Desde noviembre te quedan ₡30,000 más al mes.»
- **El `.ics` de ese caso:** `DTSTART:20261020` y `COUNT=1`. Solo avisa el 20 de octubre, que ya está pagado, y **no avisa la última cuota, la del 20 de noviembre**.
- **El ejemplo:** Lentes (4 cuotas, día 20) pagada el 1 de octubre queda con `DTSTART:20261020` y `COUNT=3`. Avisa octubre (ya pagado), noviembre y diciembre, y se salta enero, que es la última.
  - `cuotastest.ics_count` da esto por bueno: `'RRULE:FREQ=MONTHLY;BYMONTHDAY=20;COUNT=3'` después de pagar octubre.

Causa:
- `cuoEnding()` mira el saldo de hoy (`d.balance <= d.min`) y no si la cuota de este mes ya se anotó (`monthRegular`).
- `remindersICS` cuenta `cuoLeft(d)` desde el próximo día de cobro, aunque la cuota de ese mes ya esté pagada.
- Pasa con **cada** compra en su penúltimo mes, en cuanto la persona anota la cuota. Anotar la cuota es justo lo que la app le pide.

Por qué bloquea:
- 6l pide que Hoy avise «cuando una termina este mes», y aquí avisa un mes antes;
- contradice a la propia app (el paso 1 y Deudas);
- el recordatorio de la última cuota se pierde.

Cómo arreglarlo:
- **En `cuoEnding`:** usar el saldo al empezar el mes (el de hoy más lo que bajaron los pagos regulares de este mes, como hace `monthStart`) y preguntar si es ≤ una cuota.
- **En el `.ics`:** si la cuota de este mes ya está anotada, empezar el mes que viene.
- **En `cuotastest`:** cambiar `ics_count` de Lentes a `DTSTART 20261120` y `COUNT=3`, y agregar el caso de Tele con texto exacto.

**B3 · La hoja de deuda no revisa la compra a cuotas. La app guarda datos que su propio validador rechaza, o deja una deuda en cero sin avisar.**

`wizRead` (paso 1) pide la cuota y las cuotas que faltan (`wz_err_min`, `wz_err_left`). `debtSave` (la hoja de Deudas) no pide nada (`adv3/probe.py`, casos P2 y P3).

- **(a) Compra nueva sin cuota.** En el ejemplo «Compras a cuotas»: Deudas → «+ Agregar una deuda» → «Compra a cuotas» → nombre «Tele nueva» → «Guardar».
  - Se guarda `{type:'cuotas', min:0, balance:0, due:1}`, y Deudas muestra «Tele nueva · ya la terminaste · día 1 · ₡0».
  - Desde ahí, `okFile(S)` y `okShared(shared())` dan `false`.
  - «Descargar respaldo» y después «Restaurar un respaldo» con ese mismo archivo da **«Ese archivo no es un respaldo de Homecoming.»**
  - Otro teléfono conectado rechaza el plan. Al conectar con código, el aviso habla de la clave o del código (`sy_err_key`/`sy_err_code`), y no de la causa. Ya conectado, el respaldo queda en error y no se sincroniza más.
  - Captura `adv-r2-p2-hoja-sin-cuota-430-light.png`.
- **(b) Vaciar la cuota de una compra que ya existe** («Cambiar» → cuota vacía → «Guardar»): Lentes queda con `min 0` y `balance 0`, y `okFile` da `false` otra vez.
- **(c) Tarjeta a compra a cuotas sin decir cuántas faltan.** En «Tarjeta cara»: «Tarjeta principal» ₡4,890,411 al 36 % → «Cambiar» → «Compra a cuotas» → «Guardar» con la caja vacía.
  - El saldo pasa a **₡0**, la tasa a 0 y salta el sticker **«Logro nuevo: Una deuda menos»**.
  - Deudas dice «Tus cuotas · ₡0 al mes · Tarjeta principal · ya la terminaste» y el total baja de ₡8.9 millones a ₡4.0 millones.
  - No hay «Deshacer».
  - Capturas `adv-r2-p3-tarjeta-a-cuotas-430-light.png` (la caja vacía) y `adv-r2-p3-tarjeta-a-cuotas-deudas-430-light.png`.

Por qué bloquea:
- **(a) y (b):** el respaldo deja de servir, y CLAUDE.md dice «nunca borrar ni sobreescribir lo que funciona».
- **(c):** se borra en silencio una deuda de ₡4.9 millones y se da un logro falso.
- Las tres las introduce este paso: antes, una deuda con cajas vacías seguía siendo válida para `okShared`.

Cómo arreglarlo:
- **En la hoja:** las mismas reglas de `wizRead`. Cuota > 0 y cuotas que faltan ≥ 1 (salvo que ya esté en cero). Si falta algo, mostrar `wz_err_min` o `wz_err_left` en la hoja y no guardar.
- **En `cuotastest`:** los tres casos, y `assert okFile(S)` después de cada guardado desde la hoja.

**B4 · En Armá tu plan, tocar una compra a cuotas y «Guardar cambios» sin cambiar nada le sube el saldo.**

Cómo reproducirlo (`adv3/probe2.py` c):
- **Datos:** «Sillón», compra a cuotas ₡45,000 (3 × ₡15,000).
- **«Me cayó plata extra» de ₡10,000 a Sillón:** el saldo queda en ₡35,000. Bien.
- **«Revisar mi plan paso a paso»** → paso 1 → tocar Sillón. Las cajas dicen ₡15,000 y 3 cuotas, y la línea calculada «Te faltan ₡45,000».
- **«Guardar cambios» sin tocar nada:** `wiz.debts` queda en **₡45,000**, y después de «Empezar mi plan» Sillón queda en ₡45,000.
  - Aparecen ₡10,000 de deuda.
  - El pago extra sigue en el historial, así que el historial, las horas y el saldo ya no cuadran.

Causa: `wizFill` escribe `cuoLeft(d) = ceil(saldo/cuota)` y `wizRead` siempre recalcula cuota × cuotas. Pasa con cualquier saldo que no sea múltiplo de la cuota: un pago extra, un pago parcial o una última cuota más chica.

En la hoja pasa algo parecido, aunque solo si la persona cambia la cuota: ₡35,000 con la cuota de ₡15,000 a ₡14,000 da ₡42,000 (`probe2.py` d). Cambiar solo el día no toca el saldo, gracias a `edited()`.

Por qué bloquea: es la misma clase que g2-A7 de v7.50 («editar solo el nombre corrompía el saldo»), que se arregló justamente para que no pasara.

Cómo arreglarlo: en el paso 1, recalcular el saldo solo si la cuota o las cuotas que faltan cambiaron respecto de lo que escribió `wizFill`. Es la misma idea que `edited()` en la hoja. Si la cuota cambia y el saldo no es múltiplo, conviene decirlo o conservar el saldo; eso lo decide Wilmer.

### MENOR

- **M1 · «Desde noviembre te quedan ₡15,000 más al mes» promete plata que el plan no libera.**
  - El pago del plan sigue en ₡195,000. El paso 5 dice «Ahí los ₡15,000 que le pagabas pasan a Tarjeta Credix», y Tu plata no sube en noviembre.
  - La frase (i) es la que 6l B5 manda usar en el prototipo, así que no es error del constructor.
  - Wilmer debería verlo al elegir entre (i) y (iv): las opciones (ii) a (iv) no prometen plata.
- **M2 · Con solo compras a cuotas, Hoy dice «Tu deuda en horas de tu vida · 0 h · ₡0»,** más «Más ₡795,000 en compras a cuotas…» (`adv-r2-solo-cuotas-today-320-dark.png`).
  - Es D2 al pie de la letra, pero se lee como «no debés nada».
  - Además, «Ya de vuelta en casa» sí cuenta las horas de las cuotas pagadas (P1: 1 h que salió de pagar Tele), justo debajo de «no entran en estas horas».
  - Lo decide Wilmer.
- **M3 · Si el plan termina una compra este mes con lo de más, el aviso de Hoy no la nombra.** Con solo compras a cuotas, «Lentes · con esto queda en cero» sale en la lista del mes, y el aviso dice solo «terminás una: Zapatos».
- **M4 · La fusión puede armar una compra a cuotas con tasa.**
  - Caso: un teléfono cambia «Tienda» de tarjeta a compra a cuotas mientras el otro le cambia la tasa a 30 %. `merge3` devuelve `{type:'cuotas', apr:30}`, y `okShared` del plan fusionado da `false` (`probe.py` P5).
  - El otro teléfono rechaza cada bajada y queda en error de respaldo sin salida, y el respaldo de ese plan no se restaura.
  - Es raro: hacen falta dos ediciones a la vez sobre la misma deuda.
  - Cómo arreglarlo: al aplicar el tipo `cuotas`, forzar `apr 0`.
- **M5 · La hoja de Deudas no tiene la ayuda del tipo** («…Si te cobra interés, anotala como Préstamo», D5) ni la línea «Te faltan… Termina en…». Solo tiene la nota del doble conteo.
  - La trampa de las «Minicuotas» de BAC, que cobran 36 % (ABANICO §5.6), es más probable aquí, cuando la persona agrega una compra después, desde Deudas.
- **M6 · La tercera caja queda sola.**
  - En el paso 1 y en la hoja, «¿Qué día te la cobran?» queda sola en la segunda fila, a la izquierda.
  - En el paso 1, la ayuda «La cuota que te cobran cada mes por esta compra» queda debajo del día, lejos de su caja (`adv-r2-paso1-cuotas-320-dark.png`).
  - Las reglas de CLAUDE.md piden filas de dos.
- **M7 · Con todas las compras terminadas, el grupo dice «Tus cuotas · ₡0 al mes»,** con filas «ya la terminaste» (`adv-r2-p3-…-deudas`).
- **M8 · La hoja de una compra a cuotas sigue diciendo «Intereses ₡0»** en el resumen y «intereses ₡0» en cada pago del historial (SUPUESTO 12), y «Día de pago» para la deuda (G0 lo cambia en el carril 1).
- **M9 · Un nombre de los datos de ejemplo choca con el tipo nuevo.** En «Muchas deudas pequeñas» hay un préstamo al 24 % que se llama «Celular a cuotas». Con una compra a cuotas agregada, Tu plan dice «Primero Celular a cuotas, la más pequeña sin contar las compras a cuotas…». Conviene cambiarle el nombre a «Préstamo del celular».
- **M10 · Fuera del paso:** a 320, en «Pagos de este mes», «Zapatos» se parte en «Zapato / s ›» (`adv-r2-cuotas-today-320-dark.png`). El diseño de la lista ya existía y el ejemplo nuevo lo hace visible.
- **M11 · Fuera del paso:** sin compras a cuotas, «libera … para {next}» sigue saliendo del orden de hoy.
  - El oráculo da 28 pantallas donde la siguiente no es la del motor: generadores `zero`, `allzero` y `six`, sin compras a cuotas.
  - Ya pasaba antes. El constructor lo dejó así a propósito (SUPUESTO 16).
- **M12 · Proceso:** los dos commits del reintento (`2e2491a`, `c2559a3`) terminan con «Co-Authored-By: Claude Opus 5.5». Los otros seis del paso dicen «Claude Fable 5.1», que es lo que pide el encargo. El constructor explica por qué; lo decide el orquestador.
- **M13 · Cobertura de mi oráculo:** mis patrones no leían las frases de «en 1 mes» (`ord_other`), así que esas no las revisé.

### Lo que intenté y no se rompió

- **Tu plan, oráculo:** 9 generadores en español y 3 en inglés. Generadores: una deuda con intereses con 1–5 compras; tarjeta chica; solo compras a cuotas; última cuota de un préstamo; familia al 0 %; mezcla; todas al 0 %; seis deudas.
  - `simcheck_bad 0`: el oráculo coincide con `simulate`.
  - `plan_snow_cuo` 1.533 veces, `plan_cuo_one` 1.046, `plan_snow` con compras a cuotas (`cuoNext`) 1.188, `cmp_cuo_none` 1.492, `cmp_equal_cuo` 1.178 y `cmp_cuo_one_then` 1.444: ninguna falla.
  - B8 (la meta es una compra a cuotas, generador `last`): 0 fallas.
- **Los cuatro ejemplos** («Compras a cuotas», «Tarjeta cara», el de siempre y «Muchas deudas pequeñas»), con una compra agregada desde la hoja, a 430 y 320, de día y de noche:
  - en «Compras a cuotas», Hoy, Deudas, Tu plata y Progreso en las cuatro combinaciones;
  - en los otros tres, Hoy y Deudas a 320 de noche;
  - inglés a 320 de noche;
  - un nombre de 50 letras, una sola compra y sin gastos básicos.
  - En todos: nada se sale, cero errores de consola y los números cuadran (sección 2).
- **«Ya pagué» de una compra a cuotas:** baja exactamente una cuota y no muestra el campo de intereses.
- **El paso 4:** no sale con una sola deuda que no sea compra a cuotas.

## Capturas (2×, `adv-r2-*.png`)

- **Pantallas del paso:**
  - ejemplo «Compras a cuotas» en Hoy, Deudas, Tu plata y Progreso: `cuotas-{today,debts,savings,progress}-{430,320}-{light,dark}`;
  - hoja de agregar `hoja-agregar-cuotas-*`, paso 1 `paso1-cuotas-*`, hoja de Zapatos `hoja-zapatos-*` y «Ya pagué» `ya-pague-zapatos-*`;
  - «Debés en total» `cuotas-debes-en-total-430-light`.
- **Inglés:** `cuotas-{today,debts}-320-dark-en`.
- **Otros casos:**
  - nombre largo: `cuotas-nombre-largo-deudas-*`;
  - otros ejemplos con una compra agregada: `{cards,base,small}-mas-cuota-{today,debts}-320-dark`;
  - solo compras a cuotas: `solo-cuotas-*`;
  - una compra y sin gastos básicos: `una-cuota-sin-basicos-*`.
- **Hallazgos:** B1 `p4-cuotas-solas-*`, B2 `p1-hoy-falso-aviso-*` y B3 `p2-hoja-sin-cuota-*` y `p3-tarjeta-a-cuotas-*`.
- **Lo que miré:** `p4-cuotas-solas-320-dark-es`, `p1-hoy-falso-aviso-430-light-full`, `p3-tarjeta-a-cuotas-430-light`, `p3-…-deudas`, `cuotas-today-320-dark`, `cuotas-nombre-largo-deudas-320-dark`, `paso1-cuotas-320-dark`, `hoja-agregar-cuotas-320-dark` y `solo-cuotas-today-320-dark`.
  - Nada cortado ni fuera de pantalla, salvo M10.
  - En las capturas de página entera, la barra de pestañas fija sale a media página, y a veces queda el aviso de un pago o de un logro. Las dos cosas son de la captura, no de la app.

## Cómo llegué aquí

- **Supuse** que la verdad es lo que hace `simulate` mes a mes, y que una frase de la app que el motor desmiente bloquea, como se trató B7 y B8. Por eso el oráculo simula aparte y lo comparo con `simulate` antes de creerle (`simcheck_bad 0`).
- **Pesé más** lo que pasa cuando la persona usa la app como se le pide: anotar la cuota (B2), agregar una compra desde Deudas (B3), revisar el plan (B4). Las pantallas recién cargadas del ejemplo pesaron menos, y ahí todo se veía bien. Los cuatro bloqueantes salen de **datos que ya pasaron por la app**, cosa que ninguna prueba del paso hace.
- **Dudas:**
  - B1 depende de que una compra termine el mismo mes que la tarjeta; en mi generador eso pasa en el 24 % de esas pantallas, pero no sé qué tan seguido en la vida real;
  - B4 necesita un saldo que no sea múltiplo de la cuota;
  - M4 necesita dos ediciones a la vez;
  - B3 (c) lo podría ver alguien como «la persona dejó la caja vacía», pero el paso 1 sí lo frena, y sale un sticker por una deuda que no se pagó;
  - las frases (i)–(iv) de B5 las decide Wilmer: M1 es información para él, no un error.
- **Sesgos:**
  - soy el mismo modelo que escribió el código y los informes anteriores;
  - quien busca romper tiende a marcar de más. Por eso dejé como menor lo que viene de antes del paso (M10, M11) o lo que el spec ya decidió (M1, M2);
  - B1 lo busqué a propósito, porque el arreglo de M18 compara meses de `payoff` y en `simulate` lo que sobra en un mes sigue al siguiente de la fila.
- **Skills:** usé `code-review` en nivel bajo, a medias (sección 2). Los de documentos, gráficos y artefactos no aplicaban: este informe es Markdown para el orquestador.
