# Adversario · verificación 5 (este archivo es la «verificación 2» del encargo) · Camino C («Te sugiero… ¿dale?») + D3-A sin apodos

Worktree `/home/user/Homecoming/.claude/worktrees/carril-2`, rama `proto/carril-2`, HEAD `30ab004`. Revisé los cinco commits nuevos sobre `de12e41` (donde terminó mi verificación anterior): `d5db04e`, `25db7f1`, `2229c25`, `1e5a606` y `30ab004`. Solo probé y escribí: no toqué código ni hice commits, y el árbol queda limpio (`git status` vacío). El `adversario-2.md` viejo (verificación 2, 04:03) quedó copiado en `adv5/adversario-2-anterior-0403.md`.

Guiones y salidas en `adv5/`:
- `oracle.js` + `oracle.py` → `oracle.json`: barrido con un oráculo independiente.
- `flow5.py` → `flow5.json`: casos anotados a mano desde el paso 1.
- `caps.py` → `caps.json`: capturas y los siete ejemplos.
- `paso5.js` → `paso5.json`: el paso 5, que está fuera de este paso.
- Pruebas: `t-*.txt`.

## Veredicto
**B4, B5 y B6 quedaron arreglados, y también M12.** Hice un oráculo que simula mes a mes por su cuenta: no usa `opts.hits` ni el `rank` de la app. Primero lo comparé con `simulate` en 2.900 escenarios y no hubo ninguna diferencia (`simcheck_bad 0`). Con él revisé 10.205 pantallas del paso 4 en español y 1.371 en inglés:
- ningún «Después de X» falso;
- ningún «otra queda más pequeña» falso;
- ningún monto distinto del motor;
- la dirección del ahorro nunca sale al revés;
- ningún ahorro escondido;
- título, botón, subtítulo y fila-puerta siempre correctos.

**Queda un bloqueante nuevo, y es angosto: B7.** Lo provoca el arreglo de B5, y el texto de ese arreglo lo propuse yo. Con un préstamo al 0 % (el de la mamá) y una compra a cuotas viva, el paso 4 dice «Es la más pequeña **de las que cobran intereses**» de una deuda que no cobra intereses. Se arregla con una condición y un texto.

Lo demás es menor. Ninguna prueba quedó debilitada.

## 1. Lo que marqué antes
| Hallazgo | Estado |
|---|---|
| **B4** · «Después de {deuda}» con la deuda viva | **Arreglado** (`2229c25` + `30ab004`). Con el mismo caso (Préstamo del carro ₡450,000 al 8 %, cuota ₡27,739; Tarjeta ₡300,000 al 36.48 %; pago ₡45,411): «Te sugiero empezar por Tarjeta · Es la más pequeña y también la que cobra más intereses. Con los meses otra queda más pequeña y te pasás a ella. Seguir siempre por la más cara te ahorraría ₡7,816…» · «Mejor seguir siempre por la más cara ›». Al tocar la fila: «…pero seguir siempre por la más cara te ahorra ₡7,816 de intereses frente a pasarte a la más pequeña» · «Seguir con Tarjeta» · «Mejor pasarme a la que quede más pequeña › / Es el orden que te sugiero». Las dos frases son ciertas según el motor: en el mes 9 el orden por la más pequeña se pasa al préstamo con la Tarjeta viva. En el oráculo hay 1.632 pantallas con «Después de» y 108 con «otra queda más pequeña», y ninguna es falsa. |
| **B5** · «Es la más pequeña» con compras a cuotas más pequeñas | **Arreglado para lo que marqué** (`25db7f1`): «Es la más pequeña de las que cobran intereses…», igual que Deudas. **Pero ver B7:** ese texto es falso si la deuda sugerida cobra 0 %. |
| **B6** · «Con las cuotas de este mes» dicho de dos tarjetas | **Arreglado** (`d5db04e`): «Con los pagos de este mes, …». El inglés ya decía «payments». |
| **M12** · selectores muertos | **Arreglado** (`1e5a606`): el `keydown` ya no busca `.wz-opt`, y `wiztest.LAYOUT` mide `.wz-why`, así que la prueba quedó más estricta. `step4_keyboard_selects` sigue en `true`. |
| M1, M2, M3, M4, M7, M10, M11, M13, M14 | Sin cambio. M10 tiene datos nuevos (abajo). |

## 2. El spec 6l punto por punto
| Pide el spec (6l A: F4 Camino C y F3 D3-A) | Estado |
|---|---|
| «Te sugiero empezar por {name}» | Está. |
| Porqué en plata y comparado | Está. En «Tarjeta cara» dice ₡405,021, el mismo monto que Deudas. **Ver B7**: en un caso angosto, el porqué dice algo falso. |
| «Dale, por esa» | Está. |
| Fila-puerta «Mejor empezar por {otra} ›» | Está. Cuando los dos órdenes empiezan por la misma deuda, dice «Después de X, mejor seguir por Y ›» o «Mejor seguir siempre por la más cara ›» / «Mejor pasarme a la que quede más pequeña ›». Esos textos son SUPUESTOS del constructor y los tiene que aprobar Wilmer. |
| Estado «casi igual» | Está, pero **distinto** al literal del spec (M2). |
| La más pequeña también es la más barata, sin inventar ahorro | Está. En el oráculo la dirección del ahorro nunca sale al revés (`dir_pick`/`dir_other` 0). |
| 6e7 A: al revisar arranca el tuyo, «Seguir con…», la sugerida pasa a la fila-puerta | Está. Lo probé en los modos «revisar por la más pequeña», «revisar por la más cara» y «tocar la fila»: título, botón y subtítulo siempre correctos. |
| Con una deuda no sale (6g) | Está: `wizChoice()` pide más de una deuda que no sea compra a cuotas. |
| D3-A: fuera «bola de nieve», «avalancha», «camino», «Orden de ataque» (ES y EN) | Está. Revisé las cuatro pestañas, el paso 4 y las hojas, en ES y EN, a 430 y 320, de día y de noche. Los únicos «camino» que quedan son de recorrido («Cuánto del camino llevás», «8 % del camino», «acorta el camino»), y el spec los conserva. |
| Hoja «¿Cuál me conviene?», dos tamaños, ejemplo exacto, regla en plata | Está: «Te sugiero la más cara si te ahorra ₡277,457 o más (una semana de trabajo); si no, la más pequeña.» |
| Máximo 70 palabras | `method_sheet_words 70`. La forma de contar sigue siendo M1. |
| «¿Por qué este orden? ›» en Deudas | Está y abre la misma hoja. |
| La regla de 40 horas en el motor; nombres internos sin cambio | Está. |

## 3. Pruebas corridas (CHROME=chromium-1194), leídas valor por valor
| Prueba | Leído |
|---|---|
| `mathcheck.py` | `scenarios 240, mismatches 0, paid_off 239, max_interest_diff 0, new_scenarios 400, new_mismatches {}, split_sum_bad 0, cuotas_scenarios 88, cuotas_mismatches 0, extra_to_cuota_with_interest_debt 0, only_cuotas_not_smallest 0, seq_mismatches 0, seq_changes_numbers 0, hits_mismatches 0, hits_months 6473`. Exit 0. |
| `invariantes.py` | i1–i6 e i8 `true`, `i6_leaks []`, i18n **821/821** `ok true`. Undo ok, confirm cancel `open True`, tour ok, `errors []`. Exit 0. |
| `wiztest.py` | `method_screen`: `shows_diff/shows_target/says_sugiero/other_door/no_nicknames` en `true`, `recommended snowball` (₡573,601 contra ₡571,779, 0 h). `result_rows_sum 260000 == result_budget 260000`, `layout_problems []` (ahora mide `.wz-why`), `errors_390/360/320 []`. Los tres `false` son dos banderas de las deudas del ejemplo y `after.banner`, que se espera en `false`. Exit 0. |
| `v727test.py` | 93 `true`, 0 `false`. B1–B6 en `true`, incluidos `cuotas_mix_*`, `cuotas_plain_first_with_interest` y `b4_loan_card_*`. `b3_sweep` n 400, doors 315, same 85, nbad 0; `b4_sweep` n 900, named 75, gen 27, nbad 0; `b4_sweep_mix` n 450, named 36, gen 12, nbad 0. `method_sheet_words 70`, `errors_* []`. Exit 0. |
| `v729test.py` | 88 `true`, 0 `false`; `errors_* []`. Exit 0. |
| `botonestest.py` | 320/360/390 × día/noche, con `wiz:0..5` (incluye el paso 4): sin `fuera` ni `cortado`. La única `columnas` es la permitida de Ajustes (`on|>seg`). `*-errores []`. Exit 0. |

### ¿Debilitó pruebas?
No. Comparé las claves `R[...]` y la cantidad de `assert` de cada archivo de `pruebas/` desde el inicio del paso (`49fab52`) hasta HEAD: no falta ninguna clave y la cantidad de `assert` es la misma o mayor. `v727test` falla con cualquier `False` (`malos=[k for k,v in R.items() if v is False…]`), así que las claves nuevas entran en el assert. Esta ronda solo agregó:
- `b3_sweep` suma la condición `falseAfter`;
- `mathcheck` suma `hits_mismatches` y `hits_months>0` al assert;
- `wiztest` mide `.wz-why` en vez de un selector que ya no existía;
- los dos casos de B6 esperan «pagos» en vez de «cuotas», que es la conducta que el arreglo cambió.

### Revisión estática
- `(?<`: 0.
- `esc()`: en `prev`, `ox` y `nx` (fila y porqué). Los textos `gen` no llevan nombres.
- CSS: esta ronda no tocó CSS. Barrí los siete ejemplos en ES y EN, a 430 y 320, de día y de noche: nada bajo 14 px (salvo el `eyebrow` de toda la app, M7) y nada se sale (`scrollWidth` igual al ancho).
- Las claves `_cuo` se arman con `K(k)=k+'_cuo'`: se arma el nombre de la clave, no la frase, así que no rompe la regla 7. Las cinco existen en ES y EN.
- Commits con su trailer y sin identificadores de modelo. `2229c25` cambia `simulate` y `mathcheck.py` juntos (regla 10).

## 4. Hallazgos

### BLOQUEA

**B7 · Con un préstamo al 0 % y una compra a cuotas viva, el paso 4 dice «Es la más pequeña de las que cobran intereses» de una deuda que no cobra intereses. Deudas dice lo mismo.**

Cómo reproducirlo (`adv5/flow5.py`, anotado a mano desde el paso 1 de Armá tu plan, salario ₡1,200,000):
- Préstamo «Mamá»: ₡200,000, tasa **0**, cuota ₡6,549 (el paso 1 acepta tasa 0).
- Tarjeta: ₡1,200,000 al 32 %, mínimo ₡81,366.
- Compra a cuotas «Zapatos»: ₡40,000 × 6.
- «¿Cuánto más?» ₡3,890.

Resultado:
- **Paso 4**: «Te sugiero empezar por Mamá · Es la más pequeña de las que cobran intereses: la ves en cero en 9 meses. Empezar por la más cara te ahorraría ₡28,753 de intereses, menos de una semana de tu trabajo.» · «Mejor empezar por Tarjeta ›».
- **Deudas**, después de «Empezar mi plan»: «Primero Mamá, la más pequeña de las que cobran intereses. Las compras a cuotas van solas…».
- En inglés: «It is the smallest of the ones that charge interest».
- Capturas: `adv-r5-z1-mama-0-430-light.png`, `-320-dark.png`, `-430-light-en.png` y `adv-r5-z1-mama-0-deudas-430-light.png`.

Frecuencia. En el generador «zero» del oráculo (siempre hay un préstamo al 0 % y la mitad tiene una compra a cuotas), salió en 50 de 1.362 pantallas: 36 con algo de más y 14 con ₡0 de más. No sale en ningún generador sin préstamo al 0 %. Aun así, es un caso real: dos de los siete ejemplos de la app traen un préstamo de familia al 0 % («Préstamo familiar», «Préstamo de mi hermana»), y un préstamo de familia suele ser la deuda más pequeña.

Causa. `cuo` solo mira si hay compras a cuotas vivas, no si la deuda sugerida cobra intereses. `rank` pone las compras a cuotas al final, pero un préstamo al 0 % compite normal.

Por qué bloquea: es la misma clase que B1–B6, una afirmación falsa en el porqué. Y es de las que más se notan: la persona sabe que su mamá no le cobra intereses.

**Ojo:** el texto «la más pequeña de las que cobran intereses» lo propuse yo en la verificación 4. El constructor hizo lo que le pedí.

Cómo arreglarlo (los textos los aprueba Wilmer):
- Con alguna deuda viva que cobre intereses, decir «**sin contar las compras a cuotas**» en vez de «de las que cobran intereses». Esa frase siempre es cierta, porque es exactamente lo que hace `rank`. Por ejemplo: «Es la más pequeña, sin contar las compras a cuotas: la ves en cero en {m}.» y «Sin contar las compras a cuotas, es la más pequeña y también la que cobra más intereses.»
- Hacer lo mismo con `plan_snow_cuo` de Deudas, que viene del paso de cuotas (`d7be5a5`), para que las dos pantallas digan igual.
- Prueba en `v727test`: este caso con su texto exacto, y en `b4_sweep_mix` la condición «si dice "de las que cobran intereses", la deuda sugerida tiene tasa mayor que 0», con un préstamo al 0 % en el generador.

### MENOR

- **M10 (con datos nuevos) · Con ₡0 de más, la deuda del título nunca recibe plata de más primero.**
  - En el oráculo pasa en 579 de 10.205 pantallas (5,7 %), **todas con ₡0 de más** (el botón `wz2_none` del paso 2). Más o menos la mitad de las pantallas con ₡0 de más.
  - Ahora también lo toca el texto nuevo de `gen`. Ejemplo anotado a mano (`G0`): Préstamo ₡350,000 al 18 % con cuota ₡40,066 (póliza ₡12,000), Tarjeta ₡300,000 al 36.48 %, compra a cuotas Tele ₡10,000 × 7, ₡0 de más.
  - Paso 4: «Te sugiero empezar por Tarjeta · …Con los meses otra queda más pequeña y te pasás a ella.» La Tarjeta nunca recibe nada de más con el orden por la más pequeña: en el mes 8, la primera plata libre va al Préstamo (`g0_hits`). En el oráculo, 24 de las 108 pantallas `gen` son así.
  - El paso 5 de la misma sesión dice «Ahí los ₡10,000 que le pagabas pasan a Tarjeta», que contradice al paso 4 y al motor (ver M16).
  - No es falso en el modelo de la app: la «meta» con ₡0 de más es la misma que muestran Hoy y Deudas desde v7.25. Pero la sugerencia es nominal. Hace falta un texto para «no queda plata de más», y lo decide Wilmer.
  - Captura: `adv-r5-g0-cero-de-mas-320-dark.png`.
- **M15 · Nadie cobra intereses** (todas las deudas al 0 %, por ejemplo dos préstamos de familia).
  - Con dos préstamos al 0 %: «Es la más pequeña y también la que cobra más intereses. Se empieza por ella de cualquier forma.»
  - Si además hay una compra a cuotas más pequeña: «Te sugiero empezar por Zapatos · De las que cobran intereses, es la más pequeña y también la que cobra más.» Zapatos es una compra a cuotas sin intereses. Deudas dice «Primero Zapatos, la más pequeña de las que cobran intereses. Las compras a cuotas van solas, con su cuota…», mientras el paso 5 le pone ₡10,000 de más a Zapatos.
  - El motor sí cumple el spec (D1: si nadie cobra intereses, lo de más va a la más chica). Lo que falla es el texto. Es raro y necesita un texto nuevo («Ninguna cobra intereses: …»).
  - Capturas: `adv-r5-z2-sin-intereses-*.png`, `adv-r5-z3-sin-intereses-cuotas-*.png`.
- **M16 (fuera del paso, para la unión) · El paso 5 nombra a qué deuda «pasan» los pagos de la primera en caer con el orden de hoy, no con el del motor.**
  - Viene de v7.29: `wz5_first` y su `rank(...).find(...)` son iguales en `49fab52` y en HEAD.
  - Barrido `paso5.js`: préstamo de cuota grande con una o dos tarjetas, a veces una compra a cuotas, orden por la más pequeña. En 68 de 795 pantallas (8,6 %) nombra una deuda que sigue viva y que el motor se salta. Ejemplo: Préstamo ₡600,000 al 15 % (cuota ₡42,348), Tarjeta 1 ₡450,000 al 30 %, Tarjeta 2 ₡100,000 al 36.48 %, pago ₡74,647. Dice «Tarjeta 2 queda en cero en 10 meses. Ahí los ₡11,848 que le pagabas pasan a Tarjeta 1.», pero en el mes 11 el motor manda la plata al Préstamo.
  - Es la clase de B4, pero en el paso 5. Con este paso el 4 dice la verdad, y el 5 lo contradice en la misma sesión. «libera ₡X al mes para {next}» de Deudas (`plan_snow`) usa la misma regla.
  - No bloquea este paso porque es código anterior. Sugiero arreglarlo con `opts.hits`, que ya existe.
- **Hallazgo de `code-review`, descartado.** Decía que, si un orden «se queda sin plata» dentro del mes en que se separan, `P[c]` u `O[c]` faltarían y saldría un `gen` falso. Eso no puede pasar:
  - hasta el mes `d` los dos órdenes hacen lo mismo, así que llegan con el mismo estado;
  - dentro del mes, el prefijo común gasta lo mismo en los dos, así que la plata que queda es la misma;
  - si a uno no le queda plata, al otro tampoco, y entonces las dos listas del mes serían iguales, y `d` no sería ese mes;
  - el oráculo independiente no encontró ningún `gen` falso en 10.205 pantallas.
- **M1, M2, M3, M4, M7, M11, M13, M14:** sin cambio. Siguen esperando decisión de Wilmer o la unión.
  - M3 (horas en Deudas) y «más que los mínimos» en Deudas son del carril 1 (D2-A y D1).
  - En el oráculo, M11 (la sugerida no es la más pequeña a la vista, pero sí después de los pagos del mes) sale en 56 pantallas. Deudas dice lo mismo.

### Lo que intenté y no se rompió
- **Oráculo, 10.205 pantallas en ES**, con seis generadores: solo tarjetas; préstamo + tarjetas; con compras a cuotas; con préstamo al 0 %; tarjetas empatadas al 36.48 %; y seis deudas con pólizas. Probé cuatro modos (sin armar, revisando por cada orden, tocando la fila), con salario de ₡450,000 a ₡1,200,000 o sin salario, y con pago desde los pagos exactos hasta 1,6 veces. Solo falla B7. A eso se suman **1.371 pantallas en EN** sin fallas.
- **Los siete ejemplos**, sin armar y revisando, en ES y EN, a 430 y 320, de día y de noche: nada se sale, nada bajo 14 px y sin errores de consola. Tampoco hay apodos en Hoy, Deudas, Tu plata, Progreso, el paso 4 ni las hojas.
- **Montos que cuadran.** El paso 4 y Deudas dicen el mismo monto en «Tarjeta cara» (₡405,021), en Z1 (₡28,753) y en G0 (₡2,355).
- **Un mes.** «la ves en cero en 1 mes» sale en singular, en ES y EN.
- **Sin gastos básicos** (`essentials 0`): las cuatro pestañas y el paso 4 se pintan sin error.
- **Nombres largos, palabras sin espacios y HTML en los nombres:** ya los había probado en la verificación 4. Esta ronda no cambió cómo se pinta el nombre, y `esc()` sigue en todos.

## 5. Capturas (2×, `adv-r5-*.png`, 58 en total)
- Paso 4 de «Tarjeta cara» y «El de siempre», sin armar, revisando y tocando la fila, a 430 y 320, de día y de noche: `p4-{cards,base}-{nuevo,revisar}-*`, `p4-cards-swap-*` y `p4-cards-{nuevo,revisar}-430-light-en`.
- Estado `gen` (B4) sin armar y tocando la fila: `gen-{nuevo,swap}-{430,320}-{light,dark}`. Con compras a cuotas (B5): `cuotas-nuevo-*`.
- Hoja desde el paso 4 y desde Deudas: `hoja-paso4-*`, `hoja-deudas-*`. La tarjeta Tu plan: `deudas-plan-*`. En esas capturas de elemento la barra de pestañas fija aparece encima y cortada: es de la captura, no de la app.
- B7: `z1-mama-0-*`. M15: `z2-*`, `z3-*`. M10: `g0-cero-de-mas-*`. Singular: `un-mes-320-dark`.

Miré `z1-mama-0-430-light`, `z1-mama-0-deudas-430-light`, `z3-sin-intereses-cuotas-320-dark`, `g0-cero-de-mas-320-dark`, `gen-swap-320-dark`, `p4-cards-nuevo-320-dark`, `hoja-paso4-320-dark` y `deudas-plan-320-dark`. Nada cortado. El texto falso de B7 y M15 se ve tal cual.

## 6. Limpieza
`/t-invariantes.txt` y `/t-wiztest.txt` (de la verificación 4) siguen en la raíz del contenedor. No están en el repo y hay que borrarlos a mano. Esta ronda no dejó nada fuera de mi carpeta.

## Cómo llegué aquí
- **Supuse** que la verdad del paso 4 es lo que hace el motor mes a mes. Esta vez no lo leí con `opts.hits` ni con `rank` envuelto, como hacen las pruebas del constructor: lo reescribí aparte en `oracle.js` y lo comparé con `simulate` antes de confiar en él.
- **Pesé más** las frases falsas que el largo o el estilo. Por eso B7 bloquea aunque sea angosto. M10 y M16 no bloquean: M10 es la semántica de la «meta» desde v7.25, y M16 es código anterior a este paso.
- **Dudas:**
  - no sé cuántas personas anotan un préstamo de familia al 0 % junto a compras a cuotas: lo infiero de los ejemplos de Wilmer, no lo medí;
  - la primera versión de mi oráculo daba 68 «Después de» falsos, y eran error mío: no tomaba la deuda del título cuando ninguna recibía plata de más antes de separarse. Lo corregí, y las 68 resultaron ciertas.
- **Sesgos:**
  - soy el mismo modelo que escribió el código y los informes anteriores, y el texto de B7 salió de mi propia sugerencia. Por eso lo marco con nombre;
  - el que busca romper tiende a marcar de más. Dejé como menor lo que viene de antes del paso o que el resto de la app dice igual.
- **Skills:**
  - usé `code-review` en nivel bajo sobre `de12e41..30ab004`. Aplica a medias: devolvió un hallazgo que descarté con el razonamiento y el oráculo, y no revisa lo que la pantalla afirma; esa parte quedó para el oráculo con Playwright;
  - no aplicaban los de documentos, gráficos ni artefactos: el informe es Markdown para el orquestador.
