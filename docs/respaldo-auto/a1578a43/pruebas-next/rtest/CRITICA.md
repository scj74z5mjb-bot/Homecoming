# Crítica de `rtest.py` (6l R, «Tu plata» con «Tu mes»)

Crítico que no escribió las pruebas ni construye. Fuente: `docs/HOMECOMING-v7-SPEC.md`, 6l R (y 6e9 B, 6e7 y 6l Q donde 6l R los nombra).
Todo medido en Chromium 1194 de Linux. **No comprobado en iPhone ni en Safari.**

Mis archivos están en `scratchpad/critica-r/`. No toqué `/home/user/Homecoming` ni la carpeta del autor, salvo este archivo.
- `app/`: mi copia de 475c08b, sacada con `git archive`. Es idéntica a `app475/app` (`diff -rq` sin diferencias).
- `corrida1.txt`: `rtest.py` sin cambios contra mi copia.
- `rtest_x.py`: `rtest.py` igual, más 5 casos propuestos (`x_*`). Solo corren con `SOLO=x_…`.
- `mut.py`, `mut-salida.txt` y `mut-salida2.txt`: 10 implementaciones equivocadas nuevas, más una correcta con otra forma. Todas son la maqueta «buena» del autor (`mock.js` v3, con R7 y el paso 3) con un cambio encima.
- `carga.txt`: la maqueta buena con la máquina cargada.
- `medir_tour.py`: mide dónde queda el total dentro del marco del recorrido.

## Lista corta

1. **r01 no atrapa lo que el spec prohíbe con nombre.** Probé una puerta «Ver tu mes ›» en la tarjeta de arriba que abre una hoja «Tu mes» (`x1`): r01 y r02 pasan. Hay dos causas. La cuenta distingue mayúsculas (`Tu mes`, y la puerta dice «tu mes»). Y la prueba no abre las puertas de la tarjeta de arriba ni las de Hoy.
2. **R6 a tiene dos huecos.**
   - Si R6 se activa con una sola deuda en ₡0 (`x4`), pasan rc3, r08–r11 y r13. Ningún caso mezcla deudas en ₡0 con deudas con saldo.
   - Si el ✓ sale al llegar a la suma de los mínimos y no al pago al mes (`x3`), pasan r09–r11. Ningún caso paga más que los mínimos y menos que el plan.
3. **«Cambia ₡1 en … «por semana»» no se prueba.** Si «por semana» usa la cuenta exacta (`x8`), r13 pasa: en los 10 escenarios la semana da igual de las dos formas.
4. **r12 rechaza una implementación correcta.** Si la raya gruesa está en el contenedor del total y no en el total (`x7`), falla `ok_raya_mas_gruesa_arriba`.
5. **«No entra: signos «−»» no se prueba.** Con «−₡» en «Tus deudas» y «Gastos del año» (`x5b`), r03, r12 y r13 pasan. `leer_lista` resta valores absolutos. Si el signo va en «Lo básico», r03 lo atrapa, pero de casualidad.
6. **R2 con otro nombre pasa.** Una puerta «Ver el detalle ›» que abre el mismo recibo (`x1b`) pasa r02. La prueba solo busca `data-action=until` y el texto «Ver de dónde sale».
7. **r17 da por buena cualquier caja que contenga la lista.** Probé iluminando las dos tarjetas juntas (`x6`).
   - `ok_*_ilumina_la_lista_entera` pasa en los 5 tamaños.
   - Solo falla a 320 × 568, y por otra clave.
   - Además, a 390 × 844 no exige que el total quede dentro del marco. En la maqueta sí queda dentro: total 475–516, marco 5–581.
8. **Hay cosas en las pruebas que no están en 6l R.** r19 («emergencia» no se parte, ninguna palabra partida) y la frase «al mes nunca se separa del monto» vienen de «Va incluido» en `para-wilmer.md`. Wilmer lo aceptó con «todas las recomendaciones», pero por la regla 1 va al spec antes que el código. El spec dice además «`rtest.py`, r01–r15», y aquí hay r01–r19 más rc1–rc9: también hay que actualizarlo.
9. **Menores:**
   - r06 atrapa una fila del ahorro que no hace nada (`x2`), pero solo por el alto de la pantalla. La prueba centra la fila antes de tocarla y por eso no ve si la página se movió.
   - Las claves de preparación llevan `ok_`, así que un cambio de M o de v7.56 en la bienvenida se lee como falla de 6l R: `ok_datos_cargados`, `ok_bienvenida_con_centimos`, `ok_lo_basico_300000`, `ok_boton_ejemplo`.
   - «la fila no tiene más renglones que hoy» casi no se mide.
   - r11 exige «ninguna hoja dice ₡0», y eso no lo dice el spec.

Propuse cinco casos que cierran los puntos 1, 2, 3 y el de r06 de los menores. Con cada uno verifiqué tres cosas:
- falla en 475c08b por el valor que busca;
- pasa con la maqueta buena;
- falla con la implementación equivocada que le toca.

Están en `critica-r/rtest_x.py`. El detalle está al final.

---

## (1) Contra 475c08b: ¿fallan por el valor que buscan?

Corrí `rtest.py` tal cual contra mi copia (`corrida1.txt`). El resultado es el mismo que reporta el autor:

- **Los 19 casos de 6l R fallan con `ok_*=false`.** No hay excepciones, tiempos vencidos ni errores de consola en ningún caso.
- **Los 9 controles pasan.**

En cada caso que falla, la clave que cae es la del valor o la del elemento que todavía no existe. Eso es lo que pide el encargo. Algunos detalles:

- **r08:** falla solo `ok_561292_en_todas_partes`. Arriba, Hoy y el recibo dicen 41,292. `ok_sin_fila_de_deudas` ya pasa hoy, porque la punta esconde la fila sin deudas con saldo. Está bien.
- **r10:** cae solo porque falta la fila y falta el total de la lista. Arriba, Hoy y el recibo ya dan 41,292 por casualidad. No es un error, pero r10 no prueba un número distinto al de hoy.
- **r13:** de los 10 escenarios, 7 caen solo porque la lista no tiene fila de ingreso ni total. Por valor caen 3:
  - `decimales_40_60` y `medio_exacto` (41,292 contra 41,291);
  - `por_dia` (41,309 contra 41,310, y 1,376 contra 1,377 por día).

  Eso alcanza, porque son los que importan para la regla 10.
- **r14:** cae por valor. Arriba, Hoy y el recibo dicen 96,817, y la resta del recibo da 96,816. `ok_paso3_96816` ya pasa en la punta: el mínimo 55,500.50 redondeado hacia arriba (`dueMin`) y redondeado como `money()` dan lo mismo. Así que esa parte de r14 funciona como control, no como prueba de «una sola función» (ver 3).

No volví a correr las 15 copias de `mutantes.py`. Leí `contra-maqueta.txt`, y la maqueta buena la corrí yo con r01, r02, r06, r12, r17 y los `x_*`: pasa.

## (2) Cada aserción contra el spec

**Dicen lo mismo que el spec (bien):**
- r01: título, sin bajada, sin el texto viejo.
- r03: el orden de las filas.
- r04: hoja chica de un campo con «Guardar» (6l Q).
- r05: monto arriba y «al mes» abajo.
- r07: «Al mes, en total», «Pagos de este mes» sin ir a Hoy, cerrar y atrás.
- r08–r11: lo pagado desde el día de pago, sin los «extra»; 0 desde el siguiente día de pago; «Historial de pagos»; ✓ al llegar al plan.
- r12: texto plano que no se toca y sin «…por semana».
- r13: «Te llega al mes − filas = total = Hoy = recibo».
- r15: R7 y el 15 de noviembre.
- r16: el consejo debajo del ahorro.
- r17 y r18: los textos exactos.

El modelo `partes()` usa `Math.round` y suma los gastos del año redondeados uno por uno. Así lo hace ya `yearlyMonthly()` de la app (línea 1495), y con esos datos da lo mismo. La duda 2 del autor queda resuelta así: la app ya redondea cada gasto, y redondear la suma después no cambia nada.

**Piden más que el spec:**
- **r19** `ok_lo_que_puedas_emergencia_entera` y `sin_palabras_partidas`, y **r05** `sin_palabras_partidas`.
  - Salen de «Va incluido» (`para-wilmer.md`), no del texto de 6l R.
  - Wilmer lo aceptó: el pedido que llegó dice «estoy de acuerdo con todas las recomendaciones». Pero por la regla 1 tiene que estar escrito en 6l R antes de construir.
  - Lo mismo pasa con «al mes nunca se separa del monto».
- **r11** `ok_3oct_ninguna_hoja_dice_0`: el spec da el porqué («cuentan por mes del calendario»), no esa regla. El riesgo es bajo, porque hoy `payRow` muestra monto y horas, no intereses. Pero si el historial algún día muestra «intereses ₡0», la prueba falla con algo correcto: los pagos de la prueba tienen `interest: 0`.
- **r09 y r11**, «con ese pago primero»: el spec no lo dice. Es el orden que ya existe (`paysSorted`). Lo acepto como «no cambia».
- **r02** cuenta cualquier `data-action=until` en Tu plata. Es más estricto que el texto de R2, pero coherente con su intención.
- **r03** `ok_lo_basico_igual` exige el subtítulo exacto «Casa, comida, pasajes y recibos». «Igual que hoy» habla de adónde lleva la fila. D3/14 (v7.58, «palabras que sirven sin salario», P3 espera) podría tocar textos. El riesgo es bajo.
- **r13** `sin_salario`: exige que «Te llega al mes» diga ₡0. El spec no dice qué muestra sin salario («—», como «Lo básico» en 0, rompería la cuenta). «Cuadra siempre» lo sostiene.
- **Claves de preparación con `ok_`:** `ok_datos_cargados` (r01), `ok_bienvenida_con_centimos` y `ok_lo_basico_300000` (r14), `ok_boton_ejemplo` (r15).
  - Si M (coma de miles) cambia el campo de la bienvenida, r14 reporta una falla de 6l R que no lo es.
  - Propuesta: prefijo `pre_`, y que el caso diga «no se pudo preparar» aparte.

**Piden menos que el spec:** van en (4).

## (3) Implementaciones equivocadas: ¿las atrapa?

Hay dos o más por grupo. «Corrido» quiere decir que es una copia de 475c08b con la maqueta buena y ese cambio encima (`mut.py`). «Razonado» quiere decir que lo leí en el código de la prueba y no lo corrí.

**Títulos y filas (r01–r03)**

| Implementación equivocada | ¿La atrapa? | Cómo lo sé |
|---|---|---|
| `x1`: puerta «Ver tu mes ›» en la tarjeta de arriba y hoja «Tu mes» (el spec: «ni hoja, ni enlace «Ver tu mes ›»») | **No**: r01 y r02 PASAN | Corrido |
| `x1b`: el recibo sigue a un toque desde Tu plata, con «Ver el detalle ›» | **No**: r02 PASA | Corrido |
| `x5b`: «−₡» en «Tus deudas» y «Gastos del año» («No entra: signos «−»») | **No**: r03, r12 y r13 PASAN | Corrido |
| `x5`: lo mismo, con «−» también en «Lo básico» | Sí, de casualidad: falla `ok_lo_basico_igual` porque el monto da negativo | Corrido |
| R1 (b) o la bajada vieja | Sí (r01) | `contra-maqueta.txt` |

**Lo que hace cada fila (r04–r07)**

| Implementación equivocada | ¿La atrapa? | Cómo lo sé |
|---|---|---|
| `x2`: la fila del ahorro no hace nada | Sí, `ok_tarjeta_del_ahorro_a_la_vista`, pero por el alto de la pantalla (ver la tabla siguiente) | Corrido |
| «Te llega al mes» abre Ajustes entero | Sí: `campos == 1` falla (Ajustes 16a no tiene campos) | Razonado |
| «Tus deudas» abre «Cuánto pago al mes» | Sí: el h3 falla | Razonado |
| La fila del ahorro crece a 3 renglones a 390 con ₡1,234,567 | **No**: los renglones solo se miden a 320 en español con ₡60,000 | Razonado |

Por qué r06 depende del alto de la pantalla:

| Paso | Lo que pasa |
|---|---|
| Antes de tocar | `tocar()` centra la fila |
| Con BASE a 390 × 844 | El monto del ahorro queda bajo la barra de pestañas |
| Con una lista más corta (sin gastos del año, o en una pantalla más alta) | Una fila que no hace nada pasaría |

`x_fila_ahorro_mueve` deja la fila abajo y exige que la página se mueva. Con `x2` falla, con la maqueta buena pasa (scrollY 90 → 858) y en 475c08b falla.

**R6 a (r08–r11)**

| Implementación equivocada | ¿La atrapa? | Cómo lo sé |
|---|---|---|
| `x4`: R6 apenas una deuda queda en ₡0 | **No**: rc3, r08, r09, r10, r11 y r13 PASAN | Corrido |
| `x3`: ✓ cuando lo pagado llega a la suma de los mínimos | **No**: r09, r10 y r11 PASAN | Corrido |
| Mes del calendario en vez del período | Sí. En r10, octubre suma 355,000 y el período 520,000. En r11, el 3 de octubre: 0 contra 50,000 | Razonado |
| Cuenta los pagos «extra» | Sí (r11, `ok_extra_no_cuenta`) | Razonado |
| Un pago cualquiera pone ✓ con el plan entero | Sí (r09 y r11) | `contra-maqueta.txt`, `term_a0` |

**Total y cuenta (r12–r14)**

| Implementación | ¿La atrapa? | Cómo lo sé |
|---|---|---|
| `x8`: «por semana» con la cuenta exacta | **No**: r13 PASA | Corrido |
| Partes redondeadas hacia abajo o al par | Sí (`medio_exacto` y `decimales_40_60`) | Razonado con los números del modelo |
| El total es un botón, o lleva ✓ | Sí (r12) | Razonado |
| **`x7`, CORRECTA:** raya gruesa en el contenedor del total | **r12 FALLA** `ok_raya_mas_gruesa_arriba`: rechaza algo bien hecho | Corrido |

`x7` falla porque r12 solo mira el borde del elemento, su `::before` o un `<hr>` justo antes.

**Lo demás (r15–r19)**

| Implementación equivocada | ¿La atrapa? | Cómo lo sé |
|---|---|---|
| `x6`: el recorrido ilumina las dos tarjetas juntas | Solo a 320 × 568, por `tu_mes_y_te_llega_dentro_del_marco`. `ok_*_ilumina_la_lista_entera` pasa en los 5 tamaños | Corrido |
| Ejemplos con el campo en blanco, pero `S.aguinaldo` guardado | Sí: el 15 de noviembre, Hoy no pide el aguinaldo | Razonado |
| El consejo al final de todo, después del aguinaldo | No, y está bien: el spec solo dice «debajo del ahorro». La maqueta lo pone antes de «Gastos del año» (pregunta 3 abajo) | Razonado |

## (4) Lo que el spec pide y ninguna prueba cubre

1. «ni hoja, ni enlace «Ver tu mes ›»». Es el punto 1 de la lista corta.
2. R2 con otro nombre. Es el punto 6.
3. «No entra: signos «−»». Es el punto 5.
4. «No entra: nombres nuevos en el recibo». Solo se ve de rebote: r09 busca «Pago a deudas», y r18 mira la primera fila en inglés. Tampoco hay prueba de «barra y puntos de color» ni de la «línea que explique «Al mes, en total»» (riesgo bajo).
5. «la fila no tiene más renglones que hoy, salvo en inglés a 320 con $50 o ₡500 (uno más)».
   - Solo se mide la etiqueta (≤ 2) a 320 en español con ₡60,000.
   - Falta medir el alto de la fila contra el de 475c08b, con los mismos datos, a 390 y 320, en español e inglés.
6. «Sin deudas con saldo» cuando las deudas están mezcladas: `x4`.
7. «solo si lo pagado llega al pago al mes» con un monto entre los mínimos y el plan: `x3`.
8. «Cambia ₡1 en … «por semana»»: `x8`.
9. «ilumina la lista entera». No se exige que lo iluminado sea la lista y no algo más grande, ni que el total quede en el marco a 390 × 844. Ahí la maqueta sí lo logra.
10. «esos textos salen de la app». En inglés solo se mira que el título sea «Your month». No se busca «When you get paid» en el resto (riesgo bajo).
11. «la cuenta cuadra siempre» sin lo básico. Hoy no muestra número («Agregá tus gastos básicos…»). El spec no dice si la lista lleva total. Es pregunta, no prueba.

## (5) Fragilidad

- **Esperas fijas:** 24 `esperar()` y ninguna espera por condición. Las más largas: r06 (1,6 s), r17 (1,5 + 1,6 s) y rc1 (1,5 s).
  - Medí con 6 bucles ocupados en 4 núcleos (`carga.txt`): r04, r06, r07, r12, r17, rc1 y rc2 pasan con la maqueta buena.
  - O sea, no se cayó en esta máquina, pero sigue siendo un riesgo en una más lenta. Propuesta: `wait_for_function` para «la página dejó de moverse» y «el marco del recorrido llegó».
- **Reloj:** `pg.clock.install` con el tiempo corriendo desde las 10:00, en zona Costa Rica. La corrida no cruza la medianoche. El consejo del día depende de la fecha fija, así que es estable. Bien.
- **Orden:** cada caso abre su propio contexto, `SOLO=` funciona y no hay estado compartido. Bien.
- **Selectores de la app que el spec no garantiza:**
  - r05 lee los renglones de la etiqueta desde `.name`; sin esa clase, la clave da `false`.
  - r07 lee el subtítulo desde `<small>` y el monto de «Tu plan» desde `#planHead .big`.
  - r12 mide la raya solo en el elemento (lo probó `x7`).
  - r15 usa `#stepsCard` y los nombres internos de `loadDemo`.
  - r17 usa el interior del recorrido: `#tourNext`, `#tourT`, `#tourB`, `.tour-c0`, `#tourHole` y `tourEl()`.
  - r14 usa los id de la bienvenida y de Armá tu plan, como dijo el autor.
  - `cerrar_hoja` toca `#shade` en (150, 8).
- **r06 depende del alto de la pantalla:** ver (3).

## Casos propuestos (en `critica-r/rtest_x.py`, `SOLO=x_`)

| Caso | Qué exige (cita) | 475c08b | Maqueta buena | Implementación equivocada |
|---|---|---|---|---|
| `x_tu_mes_sin_mayusculas` | «ni … enlace «Ver tu mes ›»»: en Hoy y Tu plata, «tu mes» sale una vez, sin distinguir mayúsculas | FALLA (0) | PASA (1) | `x1`: FALLA |
| `x_mixtas` | «Sin deudas con saldo»: con la Tarjeta en ₡0 y las otras dos con saldo, la fila dice «Al mes, en total» ₡520,000 y queda 41,292 en todas partes | FALLA | PASA | `x4`: FALLA |
| `x_check_entre` | «solo si lo pagado llega al pago al mes»: con ₡470,000 pagados desde el 24 (más que los mínimos, menos que 520,000), la fila no lleva ✓ y queda 91,292 | FALLA | PASA | `x3`: FALLA |
| `x_semana` | «Cambia ₡1 en … «por semana»»: con lo básico ₡837,002.40, las partes dan 4,290, «por día» 143 y «por semana» ₡1,000. La cuenta exacta da 4,289.60, 142 y ninguna línea de semana | FALLA | PASA | `x8`: FALLA |
| `x_fila_ahorro_mueve` | R4 a «baja a la tarjeta del ahorro»: tocada con la fila abajo, la página se mueve y el monto queda a la vista | FALLA (abre «Agregué») | PASA | `x2`: FALLA |

Sin caso nuevo, pero con el arreglo dicho:
- **r12:** que la raya también cuente si está en el contenedor que solo envuelve al total, o en el borde de abajo de lo anterior.
- **r17:** que lo iluminado sea la tarjeta de la lista (`tourEl() === lista`) y que a 390 × 844 las 5 filas y el total queden dentro del marco.
- **Signos:** que ninguna fila de la lista tenga «−».
- **r02:** tocar cada puerta de Tu plata y ver que ninguna abra «Hasta que te paguen».

## Para el spec y para Wilmer

1. Agregar a 6l R lo de «Va incluido»: «emergencia» no se parte a 320, y «al mes» nunca se separa del monto.
2. Cambiar «`rtest.py`, r01–r15» por lo que hay (r01–r19 y rc1–rc9).
3. Preguntas:
   - ¿Un pago hecho el mismo día de pago cuenta para ese período?
   - Sin lo básico, ¿la lista lleva total?
   - El consejo «debajo del ahorro», ¿justo debajo o en cualquier lugar más abajo?
   - «Ilumina la lista entera»: a 360 y 320 no cabe. ¿Vale cortarla entre filas (6l G), con el total afuera?

## No comprobado

- No comprobé nada en iPhone ni en Safari. Los renglones a 320 (r05 y r19) pueden partir distinto con la letra del iPhone.
- Las implementaciones equivocadas son cambios sobre la maqueta del diseñador, no sobre el código real de 6l R. El constructor puede fallar de maneras que no pensé.
- No volví a correr las 15 copias de `mutantes.py` del autor.
- El `revisor-entrega` no lo corrí. Le toca al orquestador.

## Cómo llegué aquí

- **Supuse** que el spec manda y que `para-wilmer.md` solo cuenta lo que el spec cita. Por eso marco r19 como «más que el spec» aunque Wilmer lo haya aceptado.
- **Pesé más** lo que el spec prohíbe con nombre («Ver tu mes ›», signos «−») y la regla 10 (R6 y por semana). Ahí una prueba floja deja pasar plata mal contada.
- **Dudas:**
  - «Ver el detalle ›» (`x1b`) puede no violar R2 si se lee al pie de la letra.
  - `x6` es una forma posible de equivocarse con el recorrido, no la única.
- **Sesgo:** leí parte del código de 475c08b y la maqueta para entender cómo fallarían las pruebas. Eso puede haberme llevado a buscar equivocaciones parecidas a la maqueta y no otras.
