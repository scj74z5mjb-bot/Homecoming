# Unión del prototipo «simplificar» (spec 6l)

- Worktree: `/home/user/Homecoming/.claude/worktrees/union`
- Rama: `proto/union`. Sale de `proto/carril-1` (`c64aaac`), con `git merge proto/carril-2` (`86f0b8a`). Base común: `7e2ce8c`.
- HEAD final: `bdb94fb`. `git status` queda limpio. Sin push.
- Versión y caché (`app/sw.js`): no los subí. El spec 6l E los pone después de la unión, junto con la suite completa y `/code-review`.

## 1. Cómo resolví cada conflicto

Git marcó 4 archivos: `app/index.html`, `pruebas/botonestest.py`, `pruebas/v727test.py` y `pruebas/v729test.py`. Usé el estilo diff3 (con la base a la vista) y resolví cada bloque a mano. El resto se unió solo: `CLAUDE.md`, `campostest`, `hoytest`, `journey`, `margenestest`, `mathcheck`, `nametest`, `onbtest`, `seguridadtest`, `synctest`, `v725test`, `v734test` y `wiztest`, más los archivos nuevos `cuotastest.py` y `primerusotest.py`. Después revisé a mano los que tenían selectores o textos viejos.

### `app/index.html`: diccionario I18N (20 bloques en conflicto)

No resolví línea por línea. Hice una fusión de tres vías **clave por clave**, en `es` y en `en`, entre la base, el carril 1 y el carril 2. El guion está en `scratchpad/union/i18n3.js` y `i18n_apply.py`. Luego comprobé que el diccionario final coincide con esa fusión: 0 diferencias, salvo las 12 decididas a mano que siguen.

- **Las agrega el carril 2:** 50 claves por idioma. Son las del paso 4 de Camino C (`wz4_*`), la hoja única (`why_*`), `demo_cuotas*`, `plan_first_eb`, `set_sync_door`, `set_more` y `set_more_sub`. Las de compra a cuotas y primer uso ya habían entrado solas.
- **Las quita el carril 2:** 24 por idioma. Son el paso 4 y las hojas viejas con apodos: `wz_snow_*`, `wz_aval_*`, `wz_rec_*`, `sheet_*`, `plan_order`, `plan_methods`, `set_sync_h` y otras.
- **Las cambia el carril 2:** 6 por idioma, y el carril 1 no las había tocado: `set_demo_hint`, `demo_split`, `demo_split_b`, `tot_open`, `mn_see` y `cmp_first_same`. Se van «camino/caminos» y la «›» escrita en el texto, porque la flecha la pone la puerta.
- **Conflictos de verdad (decididos a mano):**
  - `wz4_b`, `wz4_b_zero`, `wz_int`, `sheet_snow_b` y `sheet_aval_b`: el carril 1 las había pasado a G0 y el carril 2 las quitó con Camino C. **Se quitan.** Ninguna línea de código las usa después de la unión.
  - `cmp_same`: el carril 1 quitó las horas (D2-A) y el carril 2 quitó «caminos» (D3-A). Junté las dos: ES «Con tus deudas, los dos órdenes cuestan casi lo mismo en intereses.» y EN «With your debts, both orders cost about the same in interest.».
- **Resultado:** 851 claves en `es` y 851 en `en`. Desde la base hay 118 agregadas y 46 quitadas. Ninguna clave que el código usa falta en el diccionario (revisado con `keycheck.js`: `t('…')` literales, ternarios y prefijos de `payKey`).

### `app/index.html`: CSS y código (24 bloques)

| Lugar | Carril 1 | Carril 2 | Unión |
|---|---|---|---|
| CSS `.wz-opt*` / `.wz-badge` | relleno para el círculo a 22 px | quita `.wz-opt` (ya no existe con Camino C) y agrega `.wz-why` y `.wz-sug .doors` | carril 2 |
| `plural()` | «1 more months» en inglés | «faltan 1» → «falta 1» | las dos |
| `onbNext` / `onbFinish` | deuda de la bienvenida con `aprAssumed:true` (F1) | el nombre sale de la bienvenida: pasos 1–3, `name:''` | carril 2 + `aprAssumed:true` |
| `vToday` | Hoy A completo: pago grande, «Ya pagué», lista del mes en hoja, «¿Te cayó plata extra?», tarjeta del nombre, horas y «Te quedan» chicas | horas de Hoy sin compras a cuotas y su línea `hours_cuo`, aviso `cuoCard` «Este mes terminás una», «¿Cómo funciona esta pantalla?» como puerta | Hoy A + las tres cosas del carril 2. El orden queda: nombre, pago, «¿Te cayó plata extra?», aviso de cuotas, horas, «Hasta que te paguen». La puerta a «Debés en total» sale si hay deuda contando las cuotas (`td+cuoT`) |
| Puertas | `.puerta` propia (Hoy A, Progreso B, `puerta()`) | `door()` y `.door` del paso «puerta única» | **una sola puerta: `door()`**. Le agregué un 5.º parámetro `val` («Tu álbum › 9 de 26», «Cuánto del camino llevás › 3 %»). Quité `.puerta` y `puerta()`. El CSS de `.door` quedó con los tokens de la letra B; se le agregaron `.focus-card .door`, `.card.fila .door` (sin raya arriba) y `#jarHero .door` |
| `vDebts`: `splitKey` / orden | `plan_split_sum_one` (una sola fila) | `hot`, `cuoN`, `cuoT` y orden con compras a cuotas (`plan_cuo_one`, `plan_snow_cuo`, `cuoNext`) | `splitKey` del carril 1 + el orden del carril 2 |
| `vDebts`: `cmp` | sin horas (D2-A) | ramas de cuotas, `cmp_equal` | carril 2 sin `hours:` |
| `#totalCard` | sin horas en `debts_hero` | `door('total',…)` en vez de tarjeta tocable | las dos |
| Tu plan | filas «Tus pagos / Lo de más / Al mes, en total», `btnrow col` | «Cuál va primero» (`plan_first_eb`), fila-puerta «¿Por qué este orden?» | las dos. Las filas de la lista del mes usan `payKey` (carril 1), que con compra a cuotas dice «cuota» |
| «Tus deudas» | fila con `payKey('min_mo')`, sin horas, «Esta deuda ya está en cero.» | grupo «Tus cuotas · {al mes}» con filas de compra (con horas) | filas del carril 1 para lo que no es cuota + grupo del carril 2 **sin horas**. Una compra terminada dice solo «ya la terminaste», sin «toca pagar el X» (SUPUESTO 2) |
| `vProgress` | Progreso B | «¿Cómo funciona…?» como puerta | Progreso B con la puerta del carril 2 |
| `TIPS.progress` / `let tour…` | paso 2 en `#stkCard` | `tourHold`, `tourLit`, `tourAfter` | las dos |
| `openSheet` / `closeSheet` | dónde abre cada hoja (arriba si es otra, se queda si es la misma, vuelve a su `y`) | `cueSoon`, `tourBack()` (el recorrido sigue al cerrar) | las dos |
| Hoja de la deuda (`shHist`, datos) | `payKey('dv_min')` + nota del interés supuesto | rama de compra a cuotas (cuota, cuotas que faltan) | las dos |
| Paso 4 (`termBtn`, `wizOption`, `shMethod`) | `wz_int` sin horas | Camino C: `wizTarget`, `wizWhy`, `shWhy` | carril 2 |
| Paso 5, filas | `payKey('pay_more'/'pay_w')` | `debtType!=='card'?'wz5_cuota…'` (esas claves ya no existen) | carril 1 |
| Formulario de deuda (`shDebt`) | etiqueta `payKey('f_min')` | tercer tipo «Compra a cuotas» con tres cajas | carril 2 con la etiqueta `wz_cuo_l` o `payKey('f_min')` |
| `debtSave` | `aprAssumed=false` al cambiar la tasa | revisión de la compra a cuotas y saldo = cuota × cuotas | carril 2 + `aprAssumed=false`, también en la rama de cuotas (SUPUESTO 3) |
| `keydown` / `input` | Enter en `#hName` (tarjeta del nombre) | sin `.wz-opt` ni `onbName`; el aviso `dErr` se va al escribir | carril 2 + Enter en `#hName` |
| acción `tab` | `data-sheet=month` abre la lista del mes | la pestaña del último paso termina el recorrido | las dos |
| acciones | `album`, `pays`, `way` | `currency` → `shMore()` | las dos |
| `settings-save` / `reset` | `S.nameAsked=true` | `reset` sin `onbData.name` | las dos |
| acción `dtype` | etiqueta «Pago mínimo al mes» o «Cuota al mes» | muestra y esconde las cajas de cuotas | carril 2 con la etiqueta `f_min_card`, `f_min_loan` o `wz_cuo_l` |

Comprobaciones al terminar:
- 0 marcadores de conflicto;
- `node --check` del script pasa;
- 0 `(?<`;
- un recorrido propio (`smoke.py`) pasa por 5 ejemplos, 4 pestañas, 16 hojas y los pasos 0–5, a 430 y 320, de día y de noche, con 0 excepciones y 0 errores de consola.

### Pruebas en conflicto
- `botonestest.py`: SHEETS junta las dos listas, la del carril 1 (`shMonth`, `shAlbum`, `shPays`, `shWay`) y la del carril 2 (`shSync`, `shMore`).
- `v727test.py` (4 bloques) y `v729test.py` (1 bloque): selectores `#untilCard .door` y `#totalCard .door`. Se conservan lo del carril 1 (`dh`, sin horas en «Debés en total», `replace('\xa0',' ')`) y lo del carril 2.
- Unidos solos pero con selector viejo: `hoytest.py:92` y `v725test.py:75`, de `.puerta` a `.door`. Ningún assert ni caso se quitó.

## 2. Arreglos después de la unión (un commit cada uno)

1. **`82d555d` · Progreso B a 320 × 568.** Con la puerta única, la puerta «Cuánto del camino llevás» quedaba 15 px debajo de las pestañas con «El de siempre» (`achtest tocable_al_abrir`: 503 contra 488). La causa es doble: la puerta trae 6 px de relleno, y «¿Cómo funciona esta pantalla?» ahora es una puerta de 44 px. Solo a menos de 360 px, la puerta del tarrito va sin relleno y el tarrito sube 6 px. Ahora: 485 contra 488, y con «Tarjeta cara», 459.
2. **`b1ff359` · Compra a cuotas en inglés.** «what you add on top» en lugar de «the extra» en `demo_cuotas_b`, `cmp_cuo_one`, `cmp_cuo_one_then` y `cmp_cuo_none`. Así lo dejó el carril 1 (3dbaf5d): «extra» queda solo para «Extra money came in». `cuotastest` (m18_then_en) espera la frase nueva.
3. **`d9008e2` · `cuotastest` a la unión.**
   - Deudas sin horas: el assert sigue verificando ₡1,810,920 y ahora también que no salgan horas.
   - «Día que toca pagar» en la hoja de la deuda.
   - La fila de Tele se lee en `shMonth()`, porque la lista del mes ya no está en Hoy, y dice «toca pagar el 5».
4. **`63cb5b9` · Ajustes, «Lo que te llega al mes».** Antes decía «Salario neto al mes». Era el único «salario neto» que quedaba en la app. El inglés ya decía «Take-home pay a month». Es SUPUESTO 5.
5. **`bdb94fb` · Letra B en lo del primer uso.** La píldora del idioma y «Más abajo» estaban a 16 px (15 px a 320) y pasan a 17 px. A 320, con la píldora en «Español»: nombre de 20 a 158, tema de 166 a 210, píldora de 216 a 300. `scrollWidth` = 320.

## 3. Revisión a mano

**Paridad ES/EN.** 851/851 (`invariantes`). Revisé las 257 claves nuevas o cambiadas desde la base: los mismos `{…}` y la misma cantidad de `<strong>` en los dos idiomas, sin español en EN y sin inglés en ES. Solo salen tres casos esperados: `ob_lang_pill` en inglés dice «Español» (es el otro idioma), y `tot_total` y `way_pct` son iguales en los dos idiomas.

**Palabras que el spec 6l quita.** Las busqué en el diccionario y en la pantalla dibujada: 7 ejemplos, ES y EN, 4 pestañas, 29 hojas y los pasos 0–5 (`domwords.py`, `hrscan.py`):
- 0 apariciones de «bola de nieve», «avalancha», «Orden de ataque», «salario neto», «snowball», «avalanche» y «paths».
- 0 «mínimo» en filas de préstamo o compra a cuotas, y 0 «cuota» en filas de tarjeta.
- 0 horas en Deudas, Tu plata (recibo), «Debés en total», ¿Y si…? y las líneas de Armá tu plan.
- «camino» queda solo en «Cuánto del camino llevás», que el spec conserva, y en el consejo `tip25`.
- **Queda «Pago a deudas»** (`brk_debts`, fila del recibo de «Hasta que te paguen»). No es «Tu pago a deudas», y el paso F3 lo dejó a propósito como decisión de Wilmer. No lo toqué (ver pendientes).

**Letra.** Ningún texto visible baja de 14 px en ninguna pantalla, a 390 ni a 320 (`fonts.py`). Fuera de 14, 17 y 22 quedan:
- el h1, el número grande y la marca, que están fuera de la regla;
- `.ring-total` y `.brk-note` de «Cambiar mi pago», a 16 px, que vienen del carril 1 (son iguales en `proto/carril-1`).

## 4. Pruebas corridas (CHROME=chromium-1194, HEAD `bdb94fb`), leídas valor por valor

Las salidas están en `scratchpad/union/t2/` (HEAD en `head.txt`, `status.txt` vacío). La primera corrida, sobre el commit de la unión, está en `t0/`: ahí falló `achtest` (arreglo 1) y `cuotastest` (arreglo 3).

| Prueba | Resultado |
|---|---|
| `invariantes.py` | i1–i6 e i8 `true`, `i6_leaks []`, i18n 851/851 `ok true`; undo `ok`; confirm cancel `open True`; tour `hidden False`; `errors []`. Exit 0 |
| `journey.py` | 28 claves, 0 `false`. Tema y recarga en la bienvenida, `no_name_screen_q1_first true`, `wiz_form_kept`, `.ics` con 3 eventos, 5 alarmas y líneas de 73 octetos o menos, reset vuelve a la bienvenida, `toggle_failures []`, `errors []`. Exit 0 |
| `onbtest.py` | 19 claves, 0 `false`. `no_name_screen`, `q3_text`, `reveal_ok` 1,432 h, `en_pill_switches`, `errors_es/en []`. Exit 0 |
| `wiztest.py` | 27 claves, 0 `false`. `method_screen`: `shows_diff`, `shows_target`, `says_sugiero`, `other_door` y `no_nicknames` en `true`, `recommended snowball`. Filas 260000 = presupuesto 260000. `errors_390/360/320 []`, `layout_problems []`. Exit 0 |
| `hoytest.py` | 53 claves, 0 `false`. Orden de Hoy: H1, lead, puerta, pago, «¿Te cayó plata extra?», horas, «Hasta que te paguen». `month_list_in_sheet`, `after_pay_focus_shows_next`, `until_no_ess_ok`, tarjeta del nombre, recorrido; todos los `errors_* []`. Exit 0 |
| `v734test.py` | 48 claves, 0 `false`, `errors_* []`. Exit 0 |
| `achtest.py` | 22 `*_ok true`, 0 `false`. `tocable_al_abrir`: 320 × 568 `ve true` en los 4 casos (459/485/459/459 contra 488, tarrito 104); 390 × 844 y 430 × 932 `ve true`, tarrito 190. `tira_cortes_ok true`, `layout []`. Exit 0 |
| `botonestest.py` | 320/360/390, día y noche, 20 hojas: sin `fuera` ni `cortado`. La única `columnas` es la permitida de Ajustes (`on\|>seg`, idioma y tema). `*-errores []`. Exit 0 |
| `mathcheck.py` | `scenarios 240`, `mismatches 0`, `paid_off 239`, `max_interest_diff 0`, `new_scenarios 400`, `new_mismatches {}`, `split_sum_bad 0`, `cuotas_scenarios 88`, `cuotas_mismatches 0`, `extra_to_cuota_with_interest_debt 0`, `only_cuotas_not_smallest 0`, `seq_mismatches 0`, `seq_changes_numbers 0`, `hits_mismatches 0`. Exit 0 |
| Extra: `cuotastest.py` | Todos los asserts pasan (Deudas sin horas, grupo «Tus cuotas · ₡115,000 al mes», hoja, B5 a–d, B8, M18, EN). Exit 0 |
| Extra: `primerusotest.py` | 88 claves, 0 `false`, `errores` vacíos. Exit 0 |
| Extra: `nametest`, `v725test`, `v727test`, `v729test` | 38/118/120/98 claves, 0 `false`, errores vacíos. Exit 0 |
| Extra: `v710.py` | Los 9 `false` son `*_insurance_shown` donde no hay póliza, que es lo esperado. `layout_problems []`. Exit 0 |
| Extra: `margenestest.py` | 200 claves: 0 con `fuera`, `anchos` o `dos`, una sola altura de campo y márgenes 22/22. Exit 0 |
| Extra: `seguridadtest.py` | Los únicos `false` son `1_cur_joined` y `5_clave_joined`: un plan malo no se conecta, que es lo esperado. Exit 0 |
| Extra: `synctest.py`, `stktest.py` | 0 `false`, errores vacíos. Exit 0 |
| Extra: `campostest.py` | Corrido a la vez con otras tres pruebas, falló en a12. El consejo de Tu plata sale a los 700 ms y tapó un clic que esperaba a los carretes. **Corrido solo pasa:** exit 0, `errores_consola []`, y los `false` son los esperados (`okShared` de `a3_malos`, `malo` de a5, `dice_ya_anotaste`), los mismos que en los informes de los dos carriles |

## 5. SUPUESTOS de la unión (decisiones donde el spec no llegaba)

1. **Una sola puerta.** Hoy A y Progreso B dejan su `.puerta` y usan el `door()` del carril 2, que fue el paso «puerta única». Dentro de una tarjeta, la puerta lleva la raya de arriba de `door()`. En «¿Te cayó plata extra?», donde la tarjeta es solo la puerta, va sin raya.
2. **Compra a cuotas terminada en «Tus deudas».** Dice «ya la terminaste» sin «toca pagar el X». Es la misma regla que el carril 1 puso para una deuda en ₡0.
3. **Tasa supuesta.** Una compra a cuotas guardada desde la hoja queda con `aprAssumed=false`: tasa 0, que no es supuesta.
4. **`cmp_same`.** «los dos órdenes cuestan casi lo mismo en intereses» (D2-A + D3-A).
5. **Ajustes.** «Lo que te llega al mes» en lugar de «Salario neto al mes» (F2 lo quitó de la pregunta 3; ahora tampoco queda en Ajustes).
6. **Píldora del idioma** a 17 px también a 320 (8 px de relleno). «Más abajo» a 17 px.
7. **Progreso B a menos de 360 px.** La puerta del tarrito va sin relleno y el tarrito, 6 px más arriba.
8. **Orden en Hoy.** «¿Te cayó plata extra?» va inmediatamente debajo del pago (spec B2a) y el aviso de compras a cuotas, después.
9. **`CLAUDE.md`.** La unión trae la línea de `cuotastest.py` que agregó el carril 2. No la escribí yo, pero queda en esta rama.

## 6. Lo que quedó pendiente (con el paso responsable)

- **compra a cuotas (`cuotas`, ok=false), verificación 3 del adversario.** No lo arreglé: es lógica de fechas del paso, no de la unión.
  - **B6**, regresión de `3ec2537`: si una deuda quedó en cero este mes con un pago anotado y todo lo demás termina este mes, el paso 5 y el paso 2 ponen la fecha final un mes tarde (noviembre en vez de octubre).
  - **B7**: con la última cuota pagada a medias, Hoy dice «Este mes terminás una» y la hoja, el `.ics` y el paso 5 dicen el mes siguiente.
- **Camino C (`f4-camino-c`, ok=false).**
  - **B8** de su verificación 6 («la más pequeña sin contar las compras a cuotas» dicho de una compra a cuotas) lo arregló después el paso de cuotas (`2e2491a`), según su adversario («B8 y M17 ya no aparecen»). `cuotastest` lo cubre con `b8_*`, que pasa.
  - Esperan a Wilmer: **M1** (la hoja «¿Cuál me conviene?» en el límite de 70 palabras: 71 en ES con «Tarjeta principal»), **M2** (el estado «casi igual» no es el literal del spec) y las variantes «Después de X, mejor seguir por Y ›».
- **F3 (`f3-nombres`), decisiones de Wilmer que siguen abiertas:**
  - `brk_debts` «Pago a deudas» en el recibo;
  - las horas por pago en el historial de la hoja de cada deuda y en «Ya pagué» (aviso y vista previa: «Eso son 12 horas a casa»). El spec D2-A no las nombra.
- **Primer uso (`f2-primer-uso`).**
  - `campostest` a12 depende de que el clic llegue antes de los 700 ms del consejo de Tu plata. Bajo carga se cae; solo, pasa. Habría que dar el consejo por visto en la prueba, como hizo `wiztest` en `579a08d`.
  - «Más abajo» tapa una o dos líneas de texto al abrir Hoy y Progreso a 320. Nunca tapa un botón, como pide el spec, pero se ve en las capturas.
- **Ya venía de antes (base):** en inglés, `due_day` usa el número sin ordinal, «due on the 5», mientras la lista del mes dice «due on the 5th».
- **Sin hacer en esta tarea:** versión y caché (`homecoming-v7.N`), suite completa de `CLAUDE.md` (corrí 18 de las 26 pruebas), `/code-review` y publicación. El spec 6l E los pone después de la unión.

## 7. Capturas

Están en `scratchpad/proto/union-caps/`, 112 PNG a 2×, 430 × 932 y 320 × 568, día y noche, con «Tarjeta cara» y «El de siempre»:
- `{hoy,deudas,tu-plata,progreso}-…-al-abrir.png`: lo que se ve al abrir, con pestañas y «Más abajo»;
- `…-entera.png`: la pantalla entera, sin las capas fijas;
- `ajustes-…`, `ajustes-abajo-…` y `ajustes-mas-…`: Ajustes B arriba, abajo y la hoja «Más»;
- `paso4-…`: Camino C nuevo y revisando un plan, con «Seguir con…»;
- `bienvenida-…` y `bienvenida-pregunta3-…`.

Las miré antes de darlas por buenas: Hoy y Progreso a 430 y 320, Deudas, Tu plata, Ajustes arriba y abajo, «Más», el paso 4 a 430 y 320 y la bienvenida a 320 de noche. Lo único raro fue un consejo de Tu plata encima de Progreso en la primera tanda. Era culpa de mi guion, que marcaba `savings` en vez de `money` (`tipKey`); lo corregí y volví a sacar todo. Las 12 corridas de captura tienen 0 errores de consola.

## 8. Commits (rama `proto/union`)

- `10f023c` Unión del prototipo (spec 6l): carril 2 (puerta única, Ajustes B, bolsa, Camino C, compra a cuotas, primer uso) sobre carril 1 (letra B, nombres, Hoy A, Progreso B)
- `82d555d` Progreso B a 320 × 568 con la puerta única: la puerta «Cuánto del camino llevás» va sin relleno arriba y abajo y el tarrito sube 6 px…
- `b1ff359` Compra a cuotas en inglés: «what you add on top», no «the extra»…
- `d9008e2` cuotastest a la unión con el carril 1: Deudas sin horas (D2-A), «Día que toca pagar» en la hoja de la deuda (G0) y la lista del mes en su hoja…
- `63cb5b9` Ajustes: el campo del ingreso se llama «Lo que te llega al mes», no «Salario neto al mes»…
- `bdb94fb` Letra B en lo que trajo el primer uso: la píldora del idioma y «Más abajo» van a 17 px…

## 9. Skills

Revisé la lista. No usé ninguno:
- `code-review` es el paso que sigue a la unión según el spec 6l E, y lo corre el orquestador;
- `artifact-design` y los de documentos no aplican, porque esto es un informe de trabajo en Markdown, sin página que publicar;
- `dataviz` no aplica, porque no hay gráficos.

## Cómo llegué aquí

- **Qué supuse:** que la unión tenía que dejar **una** puerta (la del paso «puerta única» del carril 2) y no dos parecidas, porque el spec F4 pide que toda puerta se vea igual. También supuse que lo que borró Camino C gana sobre los textos G0 del paso 4 viejo, porque esa pantalla ya no existe.
- **Qué pesé más:**
  - el diccionario, fusionado clave por clave y verificado contra la fusión de tres vías, para no perder ni duplicar textos;
  - leer cada prueba valor por valor;
  - los 15 px que la unión le quitó a Progreso a 320, que no se ven si uno solo mira que la prueba salga con 0.
- **Dónde tengo dudas:**
  - Cambiar «Salario neto al mes» en Ajustes es un texto visible. Lo hice porque el encargo pide que no quede «salario neto», pero el spec solo lo nombra en la pregunta 3: Wilmer lo puede revertir.
  - La raya que `door()` pone sobre las puertas dentro de las tarjetas de Hoy y Progreso cambia un poco el aspecto que el adversario del carril 1 aprobó.
  - El margen de Progreso a 320 × 568 con «El de siempre» es de 3 px.
- **Sesgos posibles:** soy el mismo modelo que escribió los dos carriles y las pruebas. Que todo pase no prueba que la unión se lea bien en un iPhone: falta el ojo de Wilmer y del revisor visual.
