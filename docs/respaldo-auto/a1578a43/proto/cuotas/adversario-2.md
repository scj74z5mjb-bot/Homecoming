# Adversario · «Compra a cuotas» · verificación 2

Revisé el worktree `/home/user/Homecoming/.claude/worktrees/carril-2` (rama `proto/carril-2`, HEAD `7d4c2c7`).

- **Qué revisé:** los 11 commits de la ronda 1 del constructor, de `692a5b4` a `7d4c2c7`.
- **Qué no hice:** no toqué código ni hice commits. `git status` sigue vacío.
- **Dónde está lo que corrí:** en `adv4/`:
  - las salidas de las pruebas, `t-*.txt`;
  - el oráculo de Tu plan, `oracle7.*`;
  - mis sondas viejas corridas otra vez, `probe-r.py` y `probe2-r.py`, con salida en `probe.json` y `probe2.json`;
  - las sondas nuevas, `probe4.py`, `probe4c3.py` y `probe4h.py`;
  - las capturas y la revisión de números entre pantallas, `caps.py`.
- **Capturas:** son las `adv-v2-*.png`, a 2×. Las `adv-r2-*` son de la verificación anterior.

## Veredicto

**No pasa: queda 1 bloqueante.**

Arreglos confirmados:
- B1, B3 y B4 quedaron arreglados, y también B2 en el caso que marqué.
- De los menores, quedaron arreglados M3, M4, M5, M7 y M9.

Las pruebas:
- Las 15 pruebas que corrí pasan, leídas valor por valor.
- No se debilitó ninguna.
- El oráculo de Tu plan ya no encuentra ninguna frase falsa.

**El bloqueante: B2 sigue abierto en una variante.**
- Cuando ya pasó el día de cobro y la cuota de este mes no está anotada, «Termina en…» (paso 1 y hoja) y el `.ics` la cuentan como pagada.
- Hoy, la lista del mes, el paso 5 y el motor la cuentan como pendiente.
- Resultado: la app dice dos meses distintos para la misma compra. En el mismo recorrido de Armá tu plan, el paso 1 dice «Termina en enero de 2027» y el paso 5 dice «queda en cero en 3 meses (diciembre de 2026)».
- Y en Hoy vuelve a salir «Este mes terminás una: Tele.» de una compra que la hoja acaba de decir que termina en noviembre.

## 1. Lo que marqué la vez pasada

| | Estado en `7d4c2c7` | Evidencia |
|---|---|---|
| **B1** «se terminan solas» con lo de más | **Arreglado** | El oráculo da `cmp_cuo_one` 420 + 192 veces, sin errores; antes eran 134 + 10. `cmp_cuo_one_then` sale 780 + 808 veces y nunca vacío. En inglés tampoco hay errores. P4 (Credix + 4 compras, ₡6,822 de más) dice «…y después a la compra a cuotas más pequeña que te quede.» en los dos órdenes, en español y en inglés. |
| **B2** aviso de más y `.ics` sin la última cuota | **Arreglado en el caso marcado** (la cuota del mes anotada) | P1: Tele pagada el 5 → Hoy sin aviso. El `.ics` da `DTSTART 20261105 COUNT=1`. Lentes da `DTSTART 20261120 COUNT=3`. **Sigue abierto en una variante: B5.** |
| **B3** la hoja no revisaba la compra a cuotas | **Arreglado** | (a) La hoja no guarda y avisa «Falta el pago del mes.»; quedan 5 deudas; `okFile` y `okShared` dan true; el respaldo se restaura. (b) Lentes queda en `[25000, 100000]`. (c) «Tarjeta principal» queda igual: ₡4,890,411, 36 %, 9 logros. |
| **B4** guardar sin cambios subía el saldo | **Arreglado** | Paso 1: ₡35,000 → ₡35,000. Hoja: cambiar solo el día deja ₡35,000; cambiar la cuota da ₡42,000, y la línea lo dice antes de guardar. Probé tres variantes más: cambiar solo el día, el tipo ida y vuelta, y solo el nombre. En las tres queda ₡35,000 (`probe4.py` F). |
| M1, M2 | Para Wilmer | Sin cambio, como corresponde. |
| M3 | **Arreglado** | `solo_cuotas`: «Este mes terminás 2: Zapatos, Lentes…». |
| M4 | **Arreglado** | La fusión deja la tasa en 0 y `okShared` da true. Queda un caso vecino (M15). |
| M5 | **Arreglado** | La ayuda del tipo y «Te faltan… Termina en…» están en la hoja. |
| M6 | Sin hacer | El día sigue solo en su fila. Es diseño: la maqueta también lo tiene solo. |
| M7 | **Arreglado** | «Tus cuotas», sin «₡0 al mes». |
| M8, M10, M11 | Sin cambio | Son del carril 1 o de antes del paso. |
| M9 | **Arreglado** | «Préstamo del celular». |
| M12 (atribución) | Explicado | El aviso de atribución del sistema manda sobre el texto del guion. Lo decide el orquestador. |

## 2. Spec 6l, punto por punto

Comparado con la tabla de la verificación anterior:
- **Lo que cambió:** «Hoy avisa cuando una termina este mes» ahora acierta con la cuota anotada, pero falla en B5.
- **Lo que cambió:** la hoja de agregar ahora revisa la cuota y las cuotas que faltan, y tiene la ayuda del tipo.
- **Igual que antes, y bien:**
  - tipo con tres cajas;
  - saldo = cuota × cuotas, tasa 0 y mínimo = cuota;
  - D1 = no en `rank`, con 88 escenarios en `mathcheck`;
  - D2 en horas y tarrito;
  - el grupo «Tus cuotas · {al mes}»;
  - `okShared`/`okFile`;
  - fusión y respaldo;
  - CSV;
  - «Ya pagué» sin intereses;
  - el ejemplo «Compras a cuotas».
- **El `.ics`:** tiene `COUNT`, pero cuenta mal en B5.

## 3. Pruebas que corrí en `7d4c2c7` (CHROME = chromium-1194), leídas valor por valor

| Prueba | Leído |
|---|---|
| `mathcheck.py` | `cuotas_scenarios 88`, `cuotas_mismatches 0`, `extra_to_cuota_with_interest_debt 0`, `only_cuotas_not_smallest 0`, `scenarios 240`, `mismatches 0`, `paid_off 239`, `max_interest_diff 0`, `new_scenarios 400`, `new_mismatches {}`, `split_sum_bad 0`, `seq_mismatches 0`, `seq_changes_numbers 0`, `hits_mismatches 0`, `hits_months 6473`. Exit 0. |
| `wiztest.py` | `method_screen`: `shows_diff`, `shows_target`, `says_sugiero`, `other_door` y `no_nicknames` en true; `recommended snowball`. `result_rows_sum 260000 = result_budget 260000`. `layout_problems []` y `errors_390/360/320 []`. El único `false` es `after.banner`, que se espera. Exit 0. |
| `v725test.py` | 89 true y 0 false. Exit 0. |
| `seguridadtest.py` | 18 true. Los 6 false son los rechazos que se esperan: `1_cur_joined`, `5_clave_joined`, `tipo_con_html`, `id_constructor`, `id_tostring` y `moneda_html`. `13_validador_ok` true y `errores_de_pagina []`. Exit 0. |
| `synctest.py` | 39 true, `server_unit_detail []`, `errors []`. Exit 0. |
| `campostest.py` | a1–a14 pasan. `a3_buenos.demo_cuotas [true,true]`. Los false son `malo` y `okShared` de los casos malos, más `a11.dice_ya_anotaste`, igual que antes. `errores_consola []`. Exit 0. |
| `invariantes.py` | i1–i6 e i8 en true, `i6_leaks []`, i18n **824/824** `ok true`. Undo ok, `confirm cancel open True`, tour ok, `errors []`. Exit 0. |
| `hoytest.py` | 32 true y 0 false, `errors_* []`. Exit 0. |
| Extra: `cuotastest.py` | Todos los asserts pasan: b1, b2 (a, b), m3, b4, termina, b4h, b3 (a, b, c), m7 y merge_tasa. Todos los `errs_*` vacíos. Exit 0. |
| Extra: `syncfix.py` | 80 true y 0 false. `syn06_hojas_abiertas` todo en true. `errores []`. Exit 0. **El constructor no la corrió**, y cubre justo la regla syn-06 que tocó `7d4c2c7`. |
| Extra: `v727test.py` | 98 true y 0 false. Exit 0. |
| Extra: `v729test.py` | 88 true y 0 false. Exit 0. |
| Extra: `journey.py` | 12 true y 0 false, `ics_balanced true`. Exit 0. |
| Extra: `botonestest.py` | Ningún `fuera` ni `cortado`. La única `columnas` es la permitida de Ajustes. Exit 0. |
| Extra: `margenestest.py` | 200 pantallas sin `fuera`, `anchos` ni `dos`. `*-errores []`. Exit 0. |
| Oráculo `oracle7` | 9 generadores en español y 3 en inglés: `BAD {}` en todos y `simcheck_bad 0`. |

### ¿Se debilitaron pruebas?

No. En `git diff c2559a3..7d4c2c7 -- pruebas/` solo cambiaron líneas por versiones más estrictas:
- `ics_count` ahora revisa `DTSTART` además del `RRULE`;
- `sheet_vis` suma `dCuoT` y `dCuoR`;
- el guardado de Sofa ahora pasa por `okFile`;
- `nueva()` acepta un reloj.

Lo demás se agrega: unos 200 renglones nuevos con `assert` y texto exacto. No se quitó ningún `assert` ni ningún caso.

### Revisión estática

- `(?<` aparece 0 veces y «se te cae» 0 veces.
- Lo nuevo que va con `innerHTML` solo lleva `money()` y `monthName()`.
- Los `data-id` y `data-min` van con `esc()`.
- La ronda no toca CSS.
- No hay claves nuevas: 824/824.
- Skill `code-review`, nivel bajo, sobre `c2559a3..7d4c2c7`: «(none)».

### Números entre pantallas («Compras a cuotas», 1 de octubre)

- Total ₡1,810,920.
- Hoy: 234 h, más «₡795,000 en compras a cuotas».
- Deudas y «Debés en total»: 418 h.
- La lista del mes suma ₡195,000, igual al pago del plan.
- Coincide con la verificación anterior.

## 4. Hallazgos nuevos

### BLOQUEA

**B5 · Con el día de cobro ya pasado y sin la cuota anotada, «Termina en…» y el `.ics` cuentan un mes más que Hoy, la lista del mes, el paso 5 y el motor.**

Hoy vuelve a avisar «Este mes terminás una» de una compra que la propia app acaba de decir que termina el mes que viene. Es la variante de B2 que el arreglo no cubrió.

**Caso 1 · Armá tu plan, reloj del 10 de octubre** (`adv4/probe4c3.py`, captura `adv-v2-c3-paso5-430-light.png`). Solo compras a cuotas: Zapatos (₡15,000 × 3, día 5) y Tele (₡20,000 × 6, día 25).

| Pantalla | Zapatos | Tele |
|---|---|---|
| Paso 1, al anotarla | «Termina en **enero de 2027**» | «Termina en **marzo de 2027**» |
| Paso 5, mismo recorrido | «Zapatos queda en cero en 3 meses (**diciembre de 2026**)» | «Terminás todo en 5 meses (**febrero de 2027**)» |
| Lista del mes | «Zapatos · cuota ₡15,000», a pagar este mes | |
| `.ics` | `DTSTART:20261105 COUNT=3`: noviembre, diciembre y enero | |

**Caso 2 · Hoja de Deudas, 10 de octubre** (`probe4.py` B; en español y en inglés, a 430 y a 320 de noche).
- **Lo que se anota:** «+ Agregar una deuda» → «Compra a cuotas», Tele, ₡15,000, falta 1, día 5.
- **La hoja dice:** «Te faltan ₡15,000. Termina en noviembre de 2026.» (`adv-v2-b-hoja-nueva-tele-320-dark-es.png`).
- **Al guardar, Hoy dice:** «Tus cuotas · Este mes terminás una: Tele. Desde noviembre te quedan ₡15,000 más al mes.» (`adv-v2-b-hoy-tele-320-dark-es.png`).
- **La lista del mes dice:** «Tele › vence el 5 ₡15,000 Ya pagué».
- **El `.ics` dice:** `DTSTART:20261105 COUNT=1`.
- **En inglés:** «It ends in November 2026» frente a «This month you finish one: Tele».

**Caso 3 · El ejemplo «Compras a cuotas», sin tocar nada** (`probe4.py` A y `probe4h.py`). El ejemplo deja a Lentes (día 20) y a Zapatos (día 28) pendientes este mes.
- **29 de octubre, Zapatos (1 cuota):**
  - Hoy: «Este mes terminás una: Zapatos.»
  - lista: «Zapatos › vence el 28 ₡15,000 Ya pagué»
  - hoja y paso 1: «Termina en **noviembre** de 2026» (`adv-v2-a-hoja-zapatos-oct29-430-light.png` y `adv-v2-a-hoy-oct29-430-light.png`)
  - `.ics`: `DTSTART:20261128 COUNT=1`, un recordatorio de una cuota que, según la lista, ya no existe.
- **Del 21 al 31 de octubre, Lentes (4 cuotas con la de octubre pendiente):**
  - el motor dice `payoff 4`, o sea enero de 2027;
  - la hoja dice «Termina en **febrero** de 2027»;
  - el `.ics` arranca en noviembre con `COUNT=4` y avisa en febrero.

Wilmer lo ve si abre el ejemplo cualquier día después del 20.

**Causa:**
- `cuoEnd`: `m=n.getMonth()+(!paid&&due>=n.getDate()?0:1)+…`. Si el día ya pasó, la primera cuota que falta es la del mes que viene.
- `remindersICS`: con `first<today0` arranca el mes que viene, pero `COUNT=cuoLeft(d)` sigue contando la cuota de este mes.
- Mientras tanto, `cuoEnding`, `monthPayments` (la lista del mes) y `simulate` (el paso 5 y Tu plan) cuentan la cuota no anotada como de este mes.
- La regla de `cuoEnd` es de la primera corrida del paso, no de esta ronda, pero el arreglo de B2 no la cubrió.
- Las pruebas no lo ven porque usan el reloj del 1 de octubre, antes de los días 5, 20 y 28, o casos con la cuota ya anotada (`b2_a`).

**Por qué bloquea:**
- Es la misma clase que B2: la app se contradice sobre el mes en que termina una compra.
- El aviso de Hoy es falso según la línea que la app le acaba de mostrar a la persona.
- El `.ics` deja un recordatorio de una cuota que no existe.
- Sale en el ejemplo, sin hacer nada, y dentro de un mismo recorrido de Armá tu plan.

**Cómo arreglarlo:** hay que elegir una sola regla para «ya pasó el día y este mes no hay cuota anotada» y usarla en `cuoEnd`, `cuoEnding` y el `.ics`.
- **(a) La regla del motor y de la lista del mes: la cuota de este mes está pendiente.** Es la que recomiendo.
  - `cuoEnd` suma 1 solo si está anotada (`paid`), sin mirar el día.
  - El `.ics` arranca el mes que viene con `COUNT=cuoLeft−1`, porque la de este mes ya no se puede recordar; con `cuoLeft=1` no lleva evento.
  - **Riesgo:** quien anota una compra nueva después de su día y cuenta «las que faltan» sin la de este mes va a ver un mes menos.
  - Eso pide decirlo en la caja; por ejemplo, «¿Cuántas cuotas faltan, contando la de este mes?». El texto lo aprueba Wilmer.
- **(b) La regla contraria: está pagada.** Obliga a cambiar el mes 1 del motor y la lista del mes para todos los tipos de deuda. No la recomiendo.
- **Prueba nueva:** `cuotastest` con reloj del 10 y del 29 de octubre, con `assert` de que el paso 1, la hoja, el paso 5, Hoy y el `.ics` dicen el mismo mes.

### MENOR

- **M14 · El aviso de error de la hoja no se borra al escribir.**
  - **Cómo verlo:**
    1. Hoja nueva → «Compra a cuotas» → «Guardar» sin cuota: sale «Falta el pago del mes.».
    2. Llenar la cuota, las cuotas y el día.
  - **Qué pasa:** la hoja muestra a la vez «Te faltan ₡600,000. Termina en septiembre de 2028.» y, debajo, el error en rojo (`adv-v2-e-hoja-linea-320-dark-es.png`).
  - En el paso 1, escribir borra `wErr`: es el escuchador de `input` de la línea 2179. `#dErr` solo se esconde al cambiar el tipo.
  - **Arreglo:** esconder `#dErr` en ese mismo escuchador.
- **M15 · Un caso vecino de M4: la fusión puede armar una compra a cuotas con cuota 0.**
  - **Cómo pasa:** un teléfono pasa «Tienda» a compra a cuotas (cuota ₡25,000) mientras el otro le pone mínimo 0 a la tarjeta desde la hoja, que lo permite.
  - **Qué da:** `{type:'cuotas', min:0}` y `okShared` false (`probe4.py` G).
  - Es tan raro como M4: hacen falta dos ediciones a la vez sobre la misma deuda.
  - **Arreglo:** al fusionar, si queda compra a cuotas y `min` no es mayor que 0, gana el `min` del lado que la pasó a cuotas.
- **M16 · El informe dice «Pruebas en el HEAD final `7d4c2c7`», y no es cierto.**
  - `r3/head.txt` dice `1720775`.
  - Los `r3/f-*.txt` son de las 10:56–11:08, y el commit `7d4c2c7` es de las 11:15. Con ese cambio solo corrió `cuotastest` (`t-cr`, 11:14).
  - Tampoco se corrió `syncfix.py`, que es la que cubre syn-06.
  - Las corrí yo en `7d4c2c7` y pasan todas, así que no cambia el resultado. Pero el informe tiene que decirlo bien.
- **M17 · Letra de 13 px en las dos ayudas nuevas de la hoja** (`dCuoT` y `dCuoH`, clase `.hint`) y en la línea de Hoy. El «Tus cuotas» de Hoy queda en 12 px (`.eyebrow`).
  - La ronda no toca CSS: son clases que ya existían.
  - F1 (carril 1) las sube a 14. Hay que revisarlo al unir.
- **M18 · Pasar una compra a cuotas a «Préstamo» deja la tasa en 0 sin pedirla.**
  - La ayuda nueva dice «Si te cobra interés, anotala como Préstamo». Al tocar Préstamo, la caja de la tasa muestra «0», y la hoja no revisa la tasa (`probe4.py` F: `a_tarjeta_campos ["35000","0","15000"]`).
  - Venía de antes: la hoja nunca pidió tasa. Pero la ayuda nueva lleva justo a ese camino.
  - Conviene vaciar la tasa al cambiar de compra a cuotas a préstamo o tarjeta, y pedirla como en el paso 1.
- **M19 · «Termina en septiembre de 2028».** `monthName` dice «septiembre». «setiembre» o «septiembre» es una decisión pendiente de Wilmer (CLAUDE.md). Lo anoto porque la línea es nueva de este paso.
- **Siguen abiertos:** M6 (diseño), M1 y M2 (Wilmer), y M8, M10 y M11 (fuera del paso).

### Lo que intenté y no se rompió

- **El oráculo de Tu plan:** 7.800 pantallas en español y 1.600 en inglés, sin errores, y `simcheck_bad 0`.
- **Las sondas viejas (P1–P5 y a–d), corridas otra vez en `7d4c2c7`:** los cuatro bloqueantes y M4 quedan arreglados.
- **Fin de año** (10 de diciembre; Tele, 1 cuota, día 20): Hoy dice «Desde enero…», la hoja dice «Termina en diciembre de 2026» y el `.ics` da `DTSTART 20261220 COUNT=1`. Coinciden, porque el día todavía no pasó.
- **La fusión con un pago del otro lado:** queda una compra a cuotas de ₡220,000, con `okShared` true.
- **Hoja y Deudas en todas las combinaciones:** a 320 y 430, de día y de noche, en español y en inglés, con un nombre de 50 letras.
  - Ningún elemento queda fuera de pantalla y `scrollWidth` es igual al ancho.
  - El error se ve con 14 px y con buen contraste: #F08A82 de noche y #B3261E de día.
- **«Tarjeta cara», el de siempre y «Muchas deudas pequeñas»:** cada uno con una compra agregada, con solo compras a cuotas, y con una sola compra y sin gastos básicos.
  - Nada fuera de pantalla y 0 errores de consola.
  - Los números cuadran (sección 3).

## Capturas (`adv-v2-*.png`, 2×)

- **B5:**
  - `c3-paso5-430-light`;
  - `b-hoja-nueva-tele-{430-light-es,320-dark-es,430-light-en}`;
  - `b-hoy-tele-*`;
  - `a-hoja-zapatos-oct29-430-light` y `a-hoy-oct29-430-light`.
- **M14:**
  - `e-hoja-error-{320-dark-es,320-dark-en,430-light-es,430-dark-en,320-light-es}`;
  - `e-hoja-linea-*`;
  - `e-deudas-*`.
- **Pantallas del paso, 49 capturas:** `caps-*`, en 430 y 320, de día y de noche.
  - Hoy, Deudas, Tu plata, Progreso, «Debés en total», la hoja de agregar, el paso 1, la hoja de Zapatos y «Ya pagué»;
  - en inglés;
  - con nombre largo;
  - en «Tarjeta cara», el de siempre y «Muchas deudas pequeñas», cada uno con una compra agregada;
  - con solo compras a cuotas;
  - con una sola compra y sin gastos básicos.
- **Las que miré:**
  - las de B5 (`c3-paso5`, `b-hoja-nueva-tele-320-dark-es`, `b-hoy-tele-320-dark-es`, `a-hoja-zapatos-oct29`, `a-hoy-oct29`);
  - `e-hoja-error-320-dark-es`;
  - `e-hoja-linea-320-dark-es`;
  - el grupo «Tus cuotas» de `caps-cuotas-debts-320-dark` y de `caps-cuotas-nombre-largo-deudas-320-light`, recortados.
  - Nada cortado ni fuera de pantalla.
  - El aviso de logro que se asoma en algunas capturas de hoja es de la captura, no de la app.

## Cómo llegué aquí

- **Supuse** que lo que manda es la coherencia entre pantallas, igual que en B2: si dos partes de la app dicen meses distintos para la misma compra, al menos una miente. Para B5 no hace falta decidir cuál regla es la correcta para ver el error; elegir la regla sí le toca a Wilmer o al orquestador.
- **Pesé más** dos cosas:
  - probar con otras fechas: las pruebas del paso casi siempre usan el 1 de octubre, que está antes de todos los días de cobro, y por eso nadie lo vio;
  - repetir lo que hace una persona: anotar una compra días después de que se la cobraron.
- **Dudas:**
  - en el caso de la compra nueva, la lectura de la persona puede ser la de `cuoEnd` (la de este mes ya la pagó), y ahí el que se equivoca es el resto de la app. Por eso B5 trae dos arreglos posibles y no uno solo;
  - M18 viene de antes del paso; lo dejo menor.
- **Sesgos:**
  - soy el mismo modelo que escribió el paso y los informes anteriores;
  - quien busca romper tiende a marcar de más. Por eso dejé como menores M14–M19, aunque M14 se ve feo en pantalla;
  - B5 lo marco como bloqueante porque B2, que es de la misma clase, se trató así y el constructor lo aceptó.
- **Skills:**
  - usé `code-review` en nivel bajo sobre el rango de la ronda, y dio «(none)»; aplica a medias, porque lee el diff pero no compara fechas entre pantallas;
  - los de documentos, gráficos y artefactos no aplicaban: este informe es Markdown para el orquestador.
