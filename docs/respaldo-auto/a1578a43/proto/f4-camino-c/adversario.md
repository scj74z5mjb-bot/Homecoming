# Adversario · verificación 4 · Camino C («Te sugiero… ¿dale?») + D3-A sin apodos

Worktree `/home/user/Homecoming/.claude/worktrees/carril-2`, rama `proto/carril-2`, HEAD `de12e41`. Commits del paso: `95aaa4c`, `22536ed`, `f4503cd`, `44b06fb`, `4c7f21a`, `de12e41` sobre `49fab52` (los de compra a cuotas, `dc272ce`…`d7be5a5`, están en medio y son de otro paso). Solo probé y escribí: no toqué código ni hice commits; el árbol queda limpio (`git status` vacío). El informe de la verificación 1 que estaba en este archivo quedó copiado en `adversario-1.md`.

Guiones y salidas en `adv4/`: `adv4.py` (los siete ejemplos, nuevo y revisar, ES/EN, 430/320, día/noche, hoja y Deudas → `adv4.json`), `adv4b.py` + `read.js` + `sweep.js` (casos para romper, recorrido real hasta Deudas y barrido de 2.299 pantallas → `adv4b.json`), `sweep2.js`/`sweep3.js` (barridos dirigidos → `sweep2.json`, `sweep3.json`), `loose.py` (B4 → `loose.json`), `extra.py`, `reload.py`, `one.py`, `house.py`, `antes/old.py` (B4 con `f4503cd` y `44b06fb`). Pruebas: `adv4/t-*.txt`.

## Veredicto
**B3 quedó arreglado**: con `opts.seq` y «mismo orden solo si la diferencia es menor de una hora» ya no se esconde ningún ahorro (barrido propio de 2.299 pantallas con cuotas, pólizas, pago = pagos y cuatro salarios: 0 pantallas sin fila-puerta con una hora o más; la mayor escondida, 0,34 h). Los dos casos de la verificación 3 dicen el monto del motor. El motor no cambió ningún número (`mathcheck`: `seq_mismatches 0`, `seq_changes_numbers 0`). Ninguna prueba quedó debilitada en esta ronda.

**Pero hay tres bloqueantes:**
- **B4.** La «red de seguridad» de la ronda 3 (`loose`) sí sale, y dice algo falso. El constructor escribió que «en 17,976 pantallas no salió ninguna vez». Con un préstamo de cuota grande y una tarjeta, el caso más común en Costa Rica, sale en el 4,6 % de las pantallas de dos deudas. Ahí dice «Después de Tarjeta, seguir por la más cara…» aunque la Tarjeta es la última que se paga con los dos órdenes.
- **B5.** Con compras a cuotas, el paso 4 dice «Es la más pequeña» de una deuda que no lo es. En la misma sesión, Deudas dice «la más pequeña de las que cobran intereses».
- **B6.** Un texto nuevo llama «cuotas» a los pagos de dos tarjetas. Eso choca con 6l D1 y 6e9 A, que siguen vigentes. El arreglo es de una palabra.

## 1. Lo que marqué antes
| Hallazgo | Estado |
|---|---|
| B3 · «mismo orden» por orden de caída escondía ahorros | **Arreglado** en `4c7f21a` + `de12e41`. Dos deudas (carro ₡900,000 al 12 %, tarjeta ₡1,500,000 al 30 %, pago ₡67,424): «Te sugiero empezar por Tarjeta · Es la que cobra más intereses (30 % al año). Te ahorra ₡387,918…» + «Mejor empezar por Préstamo del carro ›» (`b3_two_debts_says_saving true`). Empate del mes 1: «…Después de Cuota del cel, seguir por la más cara te ahorraría ₡194,914…» + «Después de Cuota del cel, mejor seguir por Tarjeta 2 ›» (`b3_tie_month1_says_saving true`). |
| M8, M9 | Cubiertos por la regla «same solo si tiny». |
| M1 (70 palabras), M2 (literal de «casi igual»), M3 (horas en Deudas, D2-A), M4 (la página sube al tocar la fila-puerta), M7 (`eyebrow` 12 px) | Sin cambio. Siguen siendo menores o decisión de Wilmer (abajo). |

## 2. El spec 6l punto por punto
| Pide el spec (6l A, F4 Camino C y F3 D3-A) | Estado |
|---|---|
| Paso 4: «Te sugiero empezar por {name}» | Está (`wz4_sug_h`). |
| Porqué en plata y comparado («Te ahorra ₡X de intereses frente a empezar por la más pequeña») | Está («Tarjeta cara»: ₡405,021, el mismo monto que Deudas). **Pero ver B4 y B5:** en dos familias de casos el porqué dice algo falso. |
| Botón «Dale, por esa» | Está. |
| Fila-puerta «Mejor empezar por {otra} ›» | Está (puerta única de 44 px). Cuando los dos órdenes empiezan por la misma deuda, la fila es «Después de X, mejor seguir por Y» (SUPUESTO 4). |
| Estado «casi igual» | Está, **distinto** al literal del spec (SUPUESTO 3, M2): «Da casi igual por cuál empecés. Es la más pequeña: la ves en cero en {m}.» |
| Estado «la más pequeña también es la más barata», sin inventar ahorro | Está (`wz4_why_snow_cheaper`). En el barrido, la dirección del ahorro nunca sale al revés (`c4_dir` 0). |
| 6e7 A: al revisar arranca tu orden, «Seguir con {el tuyo}», la sugerencia a la fila-puerta | Está. «Tarjeta cara» revisando: «Tu plan empieza por Préstamo de la cooperativa · … · Seguir con Préstamo de la cooperativa · Mejor empezar por Tarjeta principal › / Es la que te sugiero». Recargar y cambiar el tema mantienen paso y elección (`reload.py`). |
| Con una deuda no sale (6g) | Está: una deuda → paso 5; una con interés y dos compras a cuotas → paso 5. |
| D3-A: «bola de nieve», «avalancha», «camino», «Orden de ataque» fuera de la pantalla, ES y EN | Está. En el diccionario no queda ninguno. Solo quedan los «camino» de recorrido («Cuánto del camino llevás», «acorta el camino», «parte del camino», «% del camino»), y el spec conserva el primero. Los nombres internos (`'snowball'/'avalanche'`, `rank`) no cambian. |
| Una sola hoja «¿Cuál me conviene?», dos tamaños, ejemplo exacto, «Te sugiero…» con la regla en plata | Está: título de 24 px y cuerpo de 15 px (el botón «Entendido» es el de siempre, de 16 px). El ejemplo es el texto exacto del spec, y la regla dice «₡277,457 o más (una semana de trabajo)» = 40 × salario por hora. |
| Máximo 70 palabras en total | **Al límite según cómo se cuente** (M1). Cuerpo: 71 en ES y 70 en EN con «Tarjeta principal»; con un nombre de cuatro palabras, 73. Contando todo (título y botón), 75 en ES y 77 en EN. La prueba descuenta las palabras del nombre. |
| En Deudas, una fila-puerta «¿Por qué este orden? ›» que abre la misma hoja | Está, y la hoja nombra la meta de Tu plan («Con tus deudas, empieza por Préstamo de la cooperativa», igual a `targetDebt()`). |
| La regla de 40 horas sigue en el motor | Está (`recA=hourly()>0&&dh>=40`). En el barrido, `c5_rule` 0. |
| Medir las palabras del paso 4 | Lo hizo el constructor (178 → 52/59/40). Mi medición del texto de la vista coincide en orden: «Tarjeta cara» nuevo 47, revisar 55; «El de siempre» 37. |

## 3. Pruebas corridas (CHROME=chromium-1194), leídas valor por valor
| Prueba | Leído |
|---|---|
| `mathcheck.py` | `scenarios 240, mismatches 0, paid_off 239, max_interest_diff 0, new_scenarios 400, new_mismatches {}, split_sum_bad 0, cuotas_scenarios 88, cuotas_mismatches 0, extra_to_cuota_with_interest_debt 0, only_cuotas_not_smallest 0, seq_mismatches 0, seq_changes_numbers 0`; exit 0. |
| `invariantes.py` | i1–i6 e i8 `true`, `i6_leaks []`, i18n **813/813** `ok true`; undo ok; confirm cancel `open True`; tour ok; `errors []`; exit 0. |
| `wiztest.py` | `method_screen`: `shows_diff/shows_target/says_sugiero/other_door/no_nicknames true`, `recommended snowball` (diff ₡1,822, 0 h); `result_rows_sum 260000 == result_budget 260000`; `layout_problems []`; `errors_390/360/320 []`. Los `false` son datos de las deudas (bandera «no sé la tasa») y `after.banner` (viene de antes). Exit 0. |
| `v727test.py` | 86 `true`, 0 `false`; los casos de B1, B2 y B3 `true`; `b3_sweep` n 400, doors 316, same 84, nbad 0; `method_sheet_words 70`; todos los `errors_* []`; exit 0. |
| `v729test.py` | 88 `true`, 0 `false`; `errors_* []`; exit 0. |
| `botonestest.py` | 320/360/390 × día/noche (incluye `wiz:0..5`, paso 4): sin `fuera` ni `cortado`; la única `columnas` es la permitida de Ajustes (`on|>seg`); `*-errores []`; exit 0. |
| Extra: `v725test.py`, `journey.py`, `cuotastest.py` | 89 `true` / 0 `false`; 14 `true` / 0 `false`, `errors []`; asserts pasan (sus `false` son banderas de visibilidad que la prueba espera). Exit 0 en los tres. |

### ¿Debilitó pruebas?
Ronda 3 (`git diff d7be5a5 HEAD -- pruebas/`): solo agrega, y `mathcheck` y `v727test` endurecen su `assert`; no quita ninguno. Paso completo (`git diff 49fab52 HEAD -- pruebas/`): ningún assert ni caso borrado. Las expectativas pasan a la conducta nueva. Lo que se cambió:
- `method_screen` ya no busca los dos intereses y los dos plazos (la pantalla ya no los muestra) y verifica diferencia, meta, «Te sugiero» y sin apodos.
- `snow_sheet_domino_*` ahora verifica la calculadora porque el dominó ya no abre en ningún lado. La clave conserva su nombre viejo (M12).
- `pick_highlights_card` **invierte** una verificación de v7.27: antes exigía que tocar no moviera la página (`y==y0`) y ahora exige que suba arriba (`y==0`). Es M4, que ya estaba anotado. No es un assert quitado, pero cambia una conducta aprobada (abajo).
- `botonestest.PERMITIDO` se achica, o sea, la prueba queda más estricta.

### Revisión estática
- `(?<`: 0.
- `esc()` en todos los nombres nuevos: `me`, `ot`, `prev`, `nx` y `sO[k]` en título, porqué, botón y filas, y `{name}` en la hoja. Nombres con `<img onerror>` y `<b id=xss>` salen como texto: `window.__x` 0, `#xss` no existe.
- CSS nuevo: solo `.wz-why` de 17 px. Nada bajo 14 px (el subtítulo de la fila mide 14).
- Commits con su trailer y sin identificadores de modelo. `4c7f21a` cambia `simulate` y `mathcheck.py` juntos (regla 10).
- `code-review` cargado en nivel bajo sobre `44b06fb..de12e41`: no devolvió hallazgos. No mira lo que la pantalla afirma, y B4–B6 salieron de los barridos con Playwright.

## 4. Hallazgos

### BLOQUEA

**B4 · La red de seguridad (`loose`) de la ronda 3 sale en casos comunes y dice algo falso: «Después de {deuda}» cuando los órdenes se separan antes de que esa deuda quede en cero; con dos deudas, «seguir por la más cara» después de la última.**

Causa (`renderWiz`, paso 4, y `wizWhy`). El orden pequeño vuelve a ordenar por saldo cada mes. Cuando un préstamo de cuota grande queda por debajo de la tarjeta, el orden pequeño le pasa lo de más al préstamo, aunque la tarjeta siga debiendo. El orden caro sigue con la tarjeta. Mientras tanto, el préstamo se paga solo con su cuota y nunca recibe plata de más en el orden caro. Por eso `sA` es más corta que `sS`: `k=1`, `sO[k]` no existe, `sameFirst` es falso y, como la diferencia pasa de una hora, entra `loose` con `prev=me`. Los textos `wz4_why_then_*` y `wz4_door_then_aval/_snow` suponen que la separación pasa después de que `prev` queda en cero, y aquí no pasa.

Cómo reproducirlo (`adv4/loose.py`): Préstamo del carro ₡450,000 al 8 %, cuota ₡27,739 (préstamo); Tarjeta ₡300,000 al 36.48 %, mínimo ₡9,266; «¿Cuánto más?» ₡8,406 (pago ₡45,411). Armá tu plan con los botones de verdad, plan sin armar:
- Paso 4: «Te sugiero empezar por Tarjeta · Es la más pequeña y también la que cobra más intereses. **Después de Tarjeta, seguir por la más cara** te ahorraría ₡7,816 de intereses, menos de una semana de tu trabajo.» · «Dale, por esa» · «**Después de Tarjeta, mejor seguir por la más cara ›**».
- Al tocar la fila: «Tu plan empieza por Tarjeta · …Después de Tarjeta, seguir por la más cara te ahorra ₡7,816 de intereses frente a seguir por la más pequeña.» · «Seguir con Tarjeta» · «Después de Tarjeta, mejor seguir por la más pequeña › / Es el orden que te sugiero». En EN dice lo mismo («After Tarjeta, continuing with the most expensive…»).
- Lo que hace el motor (rastreo de `rank` mes a mes): los dos órdenes atacan la Tarjeta los meses 1–8. En el mes 9 el pequeño se pasa al préstamo (221,318 < 221,384) y lo termina en el mes 16. El caro sigue con la Tarjeta. `payoff` pequeño `{carro 16, tarjeta 20}`, caro `{carro 18, tarjeta 20}`. **La Tarjeta es la última con los dos órdenes: no hay ningún «después de Tarjeta».** La diferencia está en el mes 9, con la Tarjeta todavía viva, y «la más cara» después de la Tarjeta no existe: solo queda el préstamo al 8 %.
- Deudas, en la misma sesión: «Primero Tarjeta, la más pequeña. Queda en cero en unos 20 meses.» · «Si pagás primero la más cara, pagás ₡7,816 menos de intereses en total (1 hora).» El monto cuadra; lo que no es cierto es el «después».
- Antes de la ronda 3 (`f4503cd` y `44b06fb`, `antes/old.py`): «…Se empieza por ella de cualquier forma.» sin fila-puerta. Escondía ₡7,816 (B3). Ahora lo dice, pero con una historia falsa.

Frecuencia (`adv4/sweep3.js` → `sweep3.json`). 2.997 pantallas «préstamo con cuota de 2,5–8,5 % + una o dos tarjetas al 30–48 %», pago entre 1 y 1,6 veces los pagos, tres salarios:
- `loose` sale en **95** (3,2 %); **84** son de **dos deudas** (4,6 % de las 1.817 pantallas de dos deudas).
- En **84 de 95**, la separación pasa antes de que esa deuda quede en cero, así que «Después de {deuda}» es falso. La mayor es de 37,5 h.
- La forma con nombre («Después de X, mejor seguir por Y») tiene el mismo error en 46 de 238 pantallas; en 10 dice un monto (hasta 1,8 h).
- El barrido de `v727test` (`b3_sweep`) no lo ve: sus deudas son todas `card` con mínimos de 2–8 % y no verifica que el «después» sea cierto.

Capturas: `adv-r4-dos-deudas-cambio-{nuevo,swap}-{430-light,320-dark,430-light-en}.png` (miré `nuevo-430-light` y `swap-320-dark`: el texto falso tal cual, nada cortado).

Por qué bloquea: es una afirmación falsa en el porqué y en la fila-puerta, la misma clase que B1 y B2. La fila ofrece una elección que, como está escrita, no existe. Y sale en el caso más común (carro o préstamo más tarjeta).

Cómo arreglar (sugerencia, sin tocar el motor):
1. Decir «Después de {prev}» solo si `prev` queda en cero, con los dos órdenes, en o antes del primer mes en que los órdenes mandan lo de más a deudas distintas. Ese mes sale del mismo `simulate`: `opts.seq` por mes, o un `opts.seqMonth` que guarde el mes del primer ataque.
2. Si no se cumple (incluido `loose`), no hablar de «después»: los dos empiezan por la misma y la diferencia es de orden, así que el texto debería ser algo como «Los dos órdenes empiezan por {me}. Aun así, pagar primero la más cara te ahorra {amount} de intereses.» y la fila «Mejor pagar primero la más cara ›» / «Mejor pagar primero la más pequeña ›». Son las palabras de los chips de Deudas («La más cara primero»), en ES y EN. Los textos son para que Wilmer los apruebe.
3. Prueba: este caso con texto exacto en `v727test` (que no diga «Después de Tarjeta» y que diga ₡7,816), y en `b3_sweep` agregar préstamos de cuota grande (tipo `loan`, 2,5–8,5 %) y la condición «si dice "Después de X", X queda en cero en o antes del mes en que se separan». `sweep3.js` trae el rastreo.

**B5 · Con compras a cuotas, el paso 4 dice «Es la más pequeña» de una deuda que no es la más pequeña; Deudas dice «la más pequeña de las que cobran intereses».**

Reproducir (`adv4/extra.py`): Tarjeta ₡500,000 al 36 % (mín. ₡25,000), Préstamo ₡300,000 al 18 % (cuota ₡20,000), compras a cuotas Zapatos ₡30,000 y Tele ₡120,000, pago ₡100,000. Recorrido real:
- Paso 4: «Te sugiero empezar por Préstamo · **Es la más pequeña**: la ves en cero en 7 meses. Empezar por la más cara te ahorraría ₡19,781…» · «Mejor empezar por Tarjeta ›».
- Después de «Empezar mi plan», Deudas: «Primero Préstamo, **la más pequeña de las que cobran intereses**. Las compras a cuotas van solas, con su cuota, hasta que terminan.»

Zapatos (₡30,000) y Tele (₡120,000) se ven en «Tus cuotas», más pequeñas que el Préstamo. El paso de cuotas (`d7be5a5`) arregló Tu plan y el caso de una sola deuda con interés, pero no el paso 4 con dos o más deudas con interés y compras a cuotas. Pasa también con `wz4_why_first` («Es la más pequeña y también la que cobra más intereses»), `wz4_why_equal` y `wz4_why_snow*`. Barrido (`sweep.js`, `c6_not_smallest_all_cuotas`): 266 de las 1.588 pantallas que dicen «Es la más pequeña». Mi generador pone compras a cuotas en el 15 % de las deudas, así que la proporción real depende de cuántas personas las tengan. Capturas: `adv-r4-cuotas-mezcla-320-dark.png` (paso 4) y `adv-r4-cuotas-mezcla-deudas-430-light.png`.

Por qué bloquea: es una afirmación falsa en pantalla que contradice a Deudas en la misma sesión. Y es el público de la hija (Credix más minicuotas) en cuanto tenga dos deudas con interés.

Arreglo: cuando hay compras a cuotas vivas, usar «la más pequeña de las que cobran intereses» en los porqués del paso 4 (claves nuevas ES/EN, como `plan_snow_cuo`), y un caso en `v727test`.

**B6 · «Con las cuotas de este mes, …» (`wz4_why_first_month`) se dice de tarjetas: contradice 6l F3 D1 y 6e9 A (6l D: «préstamo cuota, tarjeta mínimo», y para varias deudas, «pagos»).**

Reproducir: Tarjeta A ₡100,000 al 20 % (mín. ₡5,000), Tarjeta B ₡105,000 al 30 % (mín. ₡20,000), pago ₡60,000 (es el caso C4 de `v727test`). Paso 4: «Te sugiero empezar por Tarjeta B · **Con las cuotas de este mes**, queda de primera tanto por la más pequeña como por la más cara. Se empieza por ella de cualquier forma.» Las dos son tarjetas. En el barrido salió en 16 pantallas donde todas las deudas con interés son tarjetas. EN dice «After this month's **payments**», que es lo correcto. Captura `adv-r4-dos-tarjetas-cuotas-430-light.png`.

Arreglo de una palabra: «Con los pagos de este mes, …». Actualizar el texto esperado en `last_cuota_no_door_no_saving` y `big_min_no_door_no_saving` sin quitar nada.

### MENOR
- **M1 · 70 palabras de la hoja** (sigue): el cuerpo da 71 en ES / 70 en EN con «Tarjeta principal», y 73 con un nombre de cuatro palabras; con título y botón, 75/77. La prueba descuenta el nombre. Decide Wilmer cómo se cuenta «en total»; si cuenta todo, la candidata a salir es «Con tus deudas, empieza por {deuda}».
- **M2** (literal de «casi igual»), **M3** (horas en Deudas, D2-A del carril 1) y **M7** (`eyebrow` de 12 px, de toda la app): siguen igual.
- **M4 · Tocar la fila-puerta sube la página, y la prueba ahora lo exige** (`pick_highlights_card`: `y==0`, antes `y==y0` desde v7.27). Tiene sentido porque cambia el título, pero invierte una conducta aprobada en 6e7 («tocar selecciona» sin salto). Que Wilmer lo vea.
- **M10 · Fila-puerta que no cambia nada con «pago = pagos».** Tarjeta A ₡400,000 al 45 %, Préstamo B ₡250,000 al 15 % (cuota ₡30,000), Tarjeta C ₡900,000 al 30 %, «¿Cuánto más?» ₡0: «Te sugiero empezar por Préstamo B · Da casi igual por cuál empecés. Es la más pequeña: la ves en cero en 9 meses.» + «Mejor empezar por Tarjeta A ›». Con ₡0 de más, el Préstamo B no recibe nada extra y los dos órdenes son idénticos (diferencia ₡0; los dos atacan Tarjeta A y después Tarjeta C). Es honesto («da casi igual»), pero la elección es de mentira. Captura `adv-r4-pago-justo-320-dark.png`.
- **M11 · «Es la más pequeña» medido después de los pagos del mes.** Una deuda con cuota grande pasa a ser «la más pequeña» aunque en Deudas se vea más grande (por ejemplo, ₡100,000 con cuota ₡50,000 frente a ₡90,000). Es la misma semántica de `plan_snow` en Deudas (viene de v7.25), así que las dos pantallas coinciden. El barrido lo encuentra en 228 de 1.588, con un generador que exagera las cuotas grandes.
- **M12 · Selectores muertos.** El `keydown` de `index.html` todavía busca `.wz-opt` (la fila-puerta es `<button>`, así que el teclado funciona igual). `wiztest.LAYOUT` mide `#view .wz-opt`, que ya no existe: el párrafo del porqué no se mide (los botones sí). `v729test.snow_sheet_domino_*` verifica la calculadora con un nombre viejo.
- **M13 · Con una deuda, Deudas sigue mostrando «Cuál va primero», los dos chips y «¿Por qué este orden? ›».** Viene de antes con «Orden de ataque». ABANICO (fila v7.56) pedía que con una deuda no saliera, y el spec 6l no lo dice. Captura `adv-r4-una-deuda-deudas-320-dark.png`.
- **M14 · Sin salario** (solo llega por archivo o por otro teléfono: la bienvenida y Ajustes exigen salario > 0): el paso 4 siempre sugiere la más pequeña y la hoja dice «si te ahorra una semana de trabajo» sin poder medirla. Casi no se alcanza.

Lo que intenté y no se rompió:
- Los siete ejemplos, nuevo y revisar, ES y EN, 430 y 320, día y noche: nada se sale (`scrollWidth` igual al ancho), nada bajo 14 px salvo el `eyebrow` (M7), sin errores de consola.
- Nombres largos de 74 caracteres y una palabra de 54 sin espacios a 320 de noche: el título, el botón y la fila parten bien.
- Recargar y cambiar el tema en el paso 4 con la fila ya tocada no sacan de Armá tu plan.
- Lo que dice el paso 4 coincide con lo que después muestran Deudas, la hoja y el paso 5 («Tarjeta cara», nuevo y revisar).
- Hoy, Tu plata y Progreso no usan apodos.
- En el barrido general, sin error: amount = motor (`c3`), dirección del ahorro (`c4`), regla de 40 horas y título (`c5`), meses (`c8`), meta = Deudas (`c9`), tocar la fila (`c10`), «Después de X, … X» (`c11`), «de cualquier forma» con una hora o más (`c13`), hoja (`c14`) y botón (`c15`).

## 5. Capturas (2×, `adv-r4-*.png`)
- Paso 4 de «Tarjeta cara» y «El de siempre», nuevo y revisar, 430 y 320, día y noche: `p4-{cards,base}-{nuevo,revisar}-{430,320}-{light,dark}`, más `p4-cards-{nuevo,revisar}-430-light-en`.
- La hoja desde el paso 4 y desde Deudas: `hoja-paso4-*`, `hoja-deudas-*`, `hoja-paso4-430-light-en`.
- La tarjeta Tu plan: `deudas-plan-*`. En esas capturas de elemento aparece la barra de pestañas encima porque es fija; es de la captura, no de la app.
- B4: `dos-deudas-cambio-*`. B5: `cuotas-mezcla-*`. B6: `dos-tarjetas-cuotas-430-light`.
- Otros: `largos-*`, `sin-espacios-320-dark`, `pago-justo-320-dark`, `una-deuda-deudas-320-dark`.

Miré: `dos-deudas-cambio-nuevo-430-light`, `dos-deudas-cambio-swap-320-dark`, `cuotas-mezcla-320-dark`, `p4-cards-revisar-320-dark`, `p4-cards-nuevo-430-light-en`, `largos-swap-320-dark`, `sin-espacios-320-dark`, `hoja-paso4-320-dark` y `deudas-plan-430-light`.

## 6. Nota de limpieza
Un primer intento mío de correr las pruebas en paralelo dejó dos archivos sueltos en la raíz del contenedor: `/t-invariantes.txt` (107 bytes) y `/t-wiztest.txt` (103 bytes). Son solo el error «can't open file», no están en el repo ni en el worktree y no afectan nada. Intenté borrarlos y el control de seguridad lo bloqueó: hay que borrarlos a mano.

## Cómo llegué aquí
- **Supuse** que «la verdad» del paso 4 es lo que hace el motor mes a mes. Por eso rastreé `rank` dentro de `simulate` (sin cambiarlo) para saber cuándo se separan los órdenes y cuándo queda cada deuda en cero.
- **Pesé más** las afirmaciones falsas que los números: los montos cuadran en todos lados. Lo que falla es el relato («después de», «la más pequeña», «cuotas»).
- **Dudas:** la frecuencia real de B4 y B5 depende de cuántas personas tienen un préstamo de cuota grande junto a una tarjeta, o compras a cuotas con dos deudas con interés. Mis generadores lo suponen común, no lo medí con datos reales. Para B6 me apoyo en la letra de 6l D1, y es una palabra.
- **Sesgos:** soy el mismo modelo que escribió el código y los tres informes anteriores. Busqué a propósito un generador distinto al del constructor (préstamos `loan` con cuota grande, compras a cuotas, pago = pagos) para no repetir sus puntos ciegos. Y quien busca romper tiende a marcar de más. Por eso dejé como MENOR lo que ya pasaba antes del paso o lo que Deudas dice igual (M11, M13).
- **Skills:** cargué `code-review` (nivel bajo, `44b06fb..de12e41`) y no dio hallazgos: aplica solo a medias, porque no mira lo que la pantalla afirma, y esa parte quedó para los barridos con Playwright. No aplicaban los de documentos, gráficos ni artefactos: el informe es Markdown para el orquestador.
