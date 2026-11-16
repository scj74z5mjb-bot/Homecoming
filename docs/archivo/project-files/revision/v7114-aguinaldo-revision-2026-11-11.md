# Revisión · el aguinaldo de la v7.114 (spec 6bn), después del código

- **Qué revisé:**
  - Primera parte: `proto/v7114` @ `48424533` (`app/index.html` md5 `c6bdaa5c…`): 6bn.1, 6bn.2 y 6bn.3, con sus pruebas `pruebas/v7114/aguinaldo.py`, `c33_centimos.py` y `agui_paso.py`.
  - Arreglos de la primera parte: `c9643d7c` (md5 `33792208…`): G1 (`1b32780c`, prueba `a_tu_ahorro.py`), P1 y P2.
  - Segunda parte: `71b0bb94` (md5 `02f9b919…`): 6bn.7 «restando», 6bn.8 el paso primero y 6bn.9 «Lo que sobra». Y `2cad764c` (md5 `81585816…`, spec `f0af570d`): los arreglos de 6bn.9 que App subió mientras yo revisaba.
- **Contra qué:** la v7.113 de `proto/v7113` @ `8d9642f6` (md5 `44d9ab65…`, la de beta-prueba `eb7fd82d`) para la primera parte; `c9643d7c` para la segunda.
- **Cuándo:** primera versión 11 nov 2026, 01:24Z. Esta versión: 11 nov 2026, 04:25Z (10 nov, 10:25 p. m. en Costa Rica). Ya con todas las pruebas viejas.
- **Quién:** hilo de Revisión, Opus 5.5, sin subagentes.
- Las pruebas viejas de la primera parte corrieron sobre `346f4e39`: solo cambia el spec; la app es la de `48424533` (md5 `c6bdaa5c…`).

## En corto

**Primera parte (6bn.1 a 6bn.3): cerrada.** G1, P1 y P2 están arreglados en `c9643d7c`, cada uno con una prueba que falla antes del arreglo. G2 lo cierra 6bn.7: con «restando», la hoja ya no le sugiere plata a una deuda que el plan del mes termina.

**Segunda parte (6bn.7 a 6bn.9):**
- El ejemplo de App da exacto en la hoja: «Para vos» ₡300,000 / ₡94,500 / ₡205,500 y «A tu ahorro» ₡415,500 / ₡94,500 / ₡90,000. Queda igual al recargar.
- Mi referencia aparte (fracciones, desde el texto del spec) cuadra con la hoja en **1,452 de 1,452 estados**, sin elegir y después de tocar «A tu ahorro». 0 errores de consola. Los 5 mutantes caen (5 de 5).
- **Sin deudas:** en `71b0bb94` no salía «Lo que sobra», y al anotar el pago de la última deuda la elección se perdía (el ahorro bajaba de ₡510,000 a ₡300,000). `2cad764c` ya lo arregla; lo medí por la pantalla.
- **Tope de 3 meses:** el ahorro con «A tu ahorro» nunca pasa de 3 meses de lo básico. Pero el monto que muestra «Lo que sobra» no es lo que se mueve cuando manda el tope (J1).
- **Lo que falta antes de subir:** J1 (Media); tres pruebas de App en rojo porque esperan la regla de antes de «restando», y `v7113/igual7112` que no conoce 6bn (P3); y las pruebas de 6bn.7 a 6bn.9, que no existen (P4). Y contarle a Wil tres cambios hechos después de su «Ok perfecto» (W1).

## Lo que se pidió y lo que salió

| Pedido | Resultado |
|---|---|
| Las pruebas nuevas de 6bn.1 a 6bn.3 fallan con la v7.113 y pasan con la v7.114 | Sí, 3 de 3 |
| 6bn.2 no cambia nada fuera del spec, sobre todo ¿Y si…? y H6 | Sí, en 1,032 de 1,032 estados |
| Mutantes de vuelta atrás (primera parte) | 3 de 4 los atrapa una prueba nueva; el de H6 (m2b) no (P1, ya arreglado) |
| G1, P1 y P2 en `c9643d7c`, cada prueba falla de verdad | Sí, 3 de 3 |
| 6bn.7 y 6bn.9 con referencia aparte, con el caso sin deudas y el tope de 3 meses | Cuadra en 1,452 de 1,452 estados y en 21 de 21 casos a mano, con 120 estados sin deudas y 90 donde manda el tope. Hallazgos: J1, P3, P4, W1, N3 y N4 |
| Pruebas viejas en «X de Y» | Con la app de la primera parte: 62 de 62 terminadas, 59 en verde y 3 en rojo; ninguna roja es una falla de la v7.114. Con `2cad764c`, las que leen el aguinaldo: 10 de 14 en verde; las 4 rojas esperan la regla de antes (P3) |

## Hallazgos

| # | Severidad | Qué | Estado |
|---|---|---|---|
| G1 | Media | «A tu ahorro» redondeaba mal el ,5 exacto | **Cerrado** en `1b32780c`; prueba `a_tu_ahorro.py` (falla con `48424533` y la v7.113; 4 de 4 con `c9643d7c`) |
| G2 | Media | Con todas las deudas terminadas por el plan del mes, «A {deuda}» igual | **Cerrado** por 6bn.7: la fila no sale (medido en la segunda parte) |
| P1 | Media (prueba) | `c33_centimos.py` no probaba H6 | **Cerrado** en `c9643d7c`: el caso `h6_sinfila` falla con m2b; 20 de 20 con la app |
| P2 | Media (prueba) | `v751/r2-08.py` seguía la regla de antes de 6bn.3 | **Cerrado** en `ab2f0096`: 0 de 1 con la v7.113, 1 de 1 con `c9643d7c` |
| N1, N2 | Nota | ¿Y si…? cambia ₡1; el umbral vale $1 | **Cerrado:** 6bn.2 ya lo dice |
| J1 | **Media** | El monto de «Lo que sobra» no es lo que se mueve cuando manda el tope de 3 meses | Abierto (`2cad764c`) |
| P3 | **Alta** (prueba; bloquea subir) | `v7114/aguinaldo.py`, `v764/q18` y `v766/t66-sug` quedan en rojo con «restando», y `v7113/igual7112` no conoce 6bn; la app está bien | Abierto |
| P4 | **Alta** (prueba; bloquea subir) | No hay prueba escrita de 6bn.7, 6bn.8 ni 6bn.9 | Abierto |
| W1 | Para Wil | Tres cambios a la forma que aprobó: sin deudas, el monto, «The rest» | Contárselo |
| N3 | Baja | Al elegir, la hoja se redibuja y el foco se pierde | Abierto |
| — | Media | Sin deudas, la elección se perdía al pagar la última deuda (`71b0bb94`) | **Cerrado** en `2cad764c` |

## Primera parte (6bn.1 a 6bn.3): el detalle

### G1 · Media · «A tu ahorro» tiene la falla de la mitad que 6bn.1 arregló en «A {name}»

**Estado: cerrado.** `1b32780c` pone `cents()` dentro del `min`. La prueba `a_tu_ahorro.py` (`b95668e6`) falla con `48424533` y con la v7.113 (colones, dólares e inglés) y pasa 4 de 4 con `c9643d7c`. `tofund_app.py` con la app de `fd4adfc9` da los 3 casos de C15.

**Qué pasa.** C15 dice `ahorro = round(min(max(0, 3 × lo básico − ahorro de hoy), round(A × 0,5)))`. El código hace `Math.round(Math.min(Math.max(0,S.essentials*3-S.fund.balance),Math.round(A*.5)))`. Con céntimos, 3 × lo básico − ahorro puede caer justo en ,5. La computadora guarda 159,318.5 como 159,318.49999999997 y `Math.round` da 159,318. Es la misma causa de 6bn.1.

**Lo que se ve** (la hoja «Lo que te llega al mes», leída en la app; solo las líneas de la v7.114):

```
$ python3 tofund_app.py <v7.113>/app <v7.114>/app
{"app": "t48424533", "caso": "colones", "visto": "Con tu aguinaldo, te sugiero A tu ahorro ₡159,318 A Tarjeta ₡168,477 Para vos ₡72,205", "js_3ess_menos_ahorro": 159318.49999999997, "toFund_app": 159318, "spec_C15": [159319, 168477, 72204]}
{"app": "t48424533", "caso": "dolares", "visto": "Con tu aguinaldo, te sugiero A tu ahorro $2,513 A Tarjeta $2,441 Para vos $1,046", "js_3ess_menos_ahorro": 2513.4999999999995, "toFund_app": 2513, "spec_C15": [2514, 2440, 1046]}
{"app": "t48424533", "caso": "control_colones", "visto": "Con tu aguinaldo, te sugiero A tu ahorro ₡159,319 A Tarjeta ₡168,477 Para vos ₡72,204", "js_3ess_menos_ahorro": 159318.50999999998, "toFund_app": 159319, "spec_C15": [159319, 168477, 72204]}
```

- Colones: lo básico ₡95,624.45, ahorro ₡127,554.85, aguinaldo ₡400,000. La app dice «A tu ahorro ₡159,318» y «Para vos ₡72,205». C15 da ₡159,319 y ₡72,204.
- Dólares: lo básico $1,527.80, ahorro $2,069.90, aguinaldo $6,000. Cambian dos filas: «A tu ahorro $2,513» y «A Tarjeta $2,441». C15 da $2,514 y $2,440.
- El control (ahorro ₡127,554.84, sin empate) sale bien. La suma de las tres filas sigue exacta.
- La v7.113 da lo mismo en los 3 casos. No lo trajo la v7.114.

**Cuántas veces.** `tofund2.py` hace la misma cuenta con el doble de JS (Python usa el mismo), montos al azar en colones:

```
$ python3 tofund2.py
casos con 3×básico − ahorro > 0: 1,001,363
de esos, empates exactos en ,5: 10,037
hoy (Math.round del doble) distinto de la cuenta exacta: 1,926 de 1,001,363
con el arreglo Math.round(cents(...)): 0 de 1,001,363
```

- Se llega con la app: los campos aceptan céntimos (`nums.py`: `numS('95624,45')` da 95624.45).
- **Ninguna prueba lo ve.** `aguinaldo.py` l. 277 saca a propósito del azar los «empates de 0,7 o del ahorro». `empate_medio` (l. 563–570) solo prueba el empate de 0,7. En mi control, C15 con fracciones cuadra en 1,032 de 1,032 estados (R6, abajo), pero ninguno cae en este empate.
- **Arreglo propuesto:** `Math.max(0,cents(S.essentials*3-S.fund.balance))` dentro del `min`, o la cuenta en céntimos enteros. Una línea. La prueba: el caso de colones de arriba (₡159,319 / ₡168,477 / ₡72,204), que tiene que fallar con la v7.114.
- **Por qué Media y no Baja:** es ₡1, pero la garantía dice que una diferencia conocida no se sube sin arreglo o sin el sí de Wil. Y 6bn.1 ya llamó error a lo mismo en la fila de al lado.

### G2 · Media (decide Wil) · Con todas las deudas terminadas por el plan del mes, el aguinaldo igual le manda plata a una

**Estado: cerrado por 6bn.7.** Con «restando», «lo que falta» es 0 y la fila «A …» no sale. En el control de la segunda parte hay 64 estados donde el plan termina la deuda nombrada: en ninguno sale la fila.

**Ejemplo con una deuda:** diciembre 2026, «Chica» ₡99,928.03 (mínimo ₡6,798.80), pago al mes ₡200,000, aguinaldo ₡2,000,000. La fila del mes la termina (₡101,594 al 20 %, ₡102,010 al 25 %).

```
$ python3 sola.py <v7.113>/app <v7.114>/app      (solo las líneas de la v7.114)
{"app": "t48424533", "tasa_chica": 20, "pago_al_mes": 200000, "fila": {"amount": 101594, "clears": true}, "wiNeed": 0, "extraTarget": null, "moreNobody": true, "targetDebt": "Chica", "hoja": "Con tu aguinaldo, te sugiero A tu ahorro ₡1,000,000 A Chica ₡99,928 Para vos ₡900,072", "anotar_extra_marca": "Chica", "ysi_botones": ["raise", "surprise", "job"]}
{"app": "t48424533", "tasa_chica": 25, "pago_al_mes": 200000, "fila": {"amount": 102010, "clears": true}, "wiNeed": 0, "extraTarget": null, "moreNobody": true, "targetDebt": "Chica", "hoja": "Con tu aguinaldo, te sugiero A tu ahorro ₡1,000,000 A Chica ₡99,928 Para vos ₡900,072", "anotar_extra_marca": "Chica", "ysi_botones": ["raise", "surprise", "job"]}
{"app": "t48424533", "tasa_chica": 25, "pago_al_mes": 7000, "fila": {"amount": 7000, "clears": false}, "wiNeed": 95011, "extraTarget": "Chica", "moreNobody": false, "targetDebt": "Chica", "hoja": "Con tu aguinaldo, te sugiero A tu ahorro ₡1,000,000 A Chica ₡99,928 Para vos ₡900,072", "anotar_extra_marca": "Chica", "ysi_botones": ["extra", "raise", "surprise", "job"]}
```

- La app dice dos cosas a la vez. ¿Y si…? no ofrece «Pongo un pago extra» (no hay botón `extra`), porque el plan ya la termina. La hoja del aguinaldo dice «A Chica ₡99,928», y «Anotar un pago extra» trae Chica marcada.
- La tercera línea es el control: con ₡7,000 al mes el plan no la termina y ¿Y si…? sí trae `extra`. El lector funciona.
- **En el control de estados:** pasa en 36 de 1,032 estados (29 con una deuda viva, 7 con dos). En los 36, todas las deudas que quedan las termina el plan este mes (`moreNobody`). Un caso al azar (`az25`): «Grande» ₡1,368,341.68, su fila del mes ₡1,376,792 la termina, y la hoja dice «A Grande ₡488,403».
- Por qué pasa: `extraTarget()` no da ninguna, y C33 dice `extraTarget() || targetDebt()`, que vuelve a una deuda que el plan termina. La fórmula de C33 se cumple. Su frase «si el plan ya termina una deuda este mes, el aguinaldo va a la siguiente» no dice qué pasa si no hay siguiente. El commit de 6bn.2 dice que el aguinaldo «ya no nombra una deuda que el plan termina»: en estos casos la sigue nombrando.
- 35 de los 36 dan la misma hoja con la v7.113. El otro (`az8`, dos deudas, las dos terminan) cambia de nombre: la v7.113 decía «A Chica ₡54,015» y la v7.114 dice «A Grande ₡6,367». 6bn.2 arregló ¿Y si…? en estos estados (la v7.113 traía `extra`), pero el aguinaldo sigue igual.

**Para Wil (una sola pregunta):**
- **A · Como hoy.** Si el plan de este mes ya termina todas tus deudas, el aguinaldo igual sugiere pagarle a una.
- **B · Sin fila «A …».** En ese caso la hoja muestra solo «A tu ahorro» y «Para vos», como ya hace cuando la deuda tiene solo céntimos. No hay texto nuevo.

Recomiendo B: es lo que ya hace ¿Y si…? en el mismo estado, y no hay frase nueva. Pero «Para vos» crece, y eso cambia el reparto: por eso lo decide Wil.

### P1 · Media (prueba) · `c33_centimos.py` no prueba H6, y H6 sí se arma

**Estado: cerrado** en `c9643d7c`: el caso `h6_sinfila` de `c33_centimos.py` falla con m2b, y la prueba pasa 20 de 20 con la app (también con `71b0bb94`).

- La nota del caso `control_sigue_nombrada` (l. 107–108) dice: «con la app de hoy toda deuda con saldo tiene su fila de ₡1 o más este mes, así que “resto de céntimos SIN fila” no se arma con estado guardado».
- **No es así.** La hoja «Cambiar» de Deudas guarda un pago del mes de ₡0 en una tarjeta. El paso 1 de Armá tu plan sí pide más de 0; la hoja no. Con avalancha, lo de más va a la de tasa más alta y la de céntimos queda sin fila:

```
$ python3 min0.py <v7.114>/app <m2b>/app
{"app": "t48424533", "antes": {"min": 500, "fila": 1}, "despues_de_guardar_min_0": {"min": 0, "bal": 0.4, "fila": null, "wiNeed": 1, "extraTarget": "Cara", "err": null, "hojaAbierta": false}}
{"app": "mut_m2b_sinx", "antes": {"min": 500, "fila": 1}, "despues_de_guardar_min_0": {"min": 0, "bal": 0.4, "fila": null, "wiNeed": 0, "extraTarget": "Cara", "err": null, "hojaAbierta": false}}
```

  Abrí la hoja con `shDebt('b')`, la misma función del toque; escribí 0 en el campo y toqué «Guardar».
- El mutante **m2b** quita la guarda `x&&` de `wiNeed`: cuenta 0 un resto de céntimos aunque no haya fila. Rompe H6. **Pasa las 3 pruebas nuevas:** `c33_centimos.py` 19 de 19, `agui_paso.py` 2 de 2 y `aguinaldo.py` 6 de 6.
- Mi control sí lo atrapa. En 8 de los 20 estados H6, `wiNeed` pasa de 1 a 0, y ¿Y si…? con ₡2,000,000 deja de decir «₡1 a Centimos» («Los otros ₡1,519,999» pasa a «₡1,520,000»). Con la v7.114 de verdad, los 20 estados dan igual que la v7.113.
- **Arreglo propuesto:** agregar a `c33_centimos.py` el caso H6 (estado `h6_sinfila` de `dif6bn2.py`, l. 134–139): Cara ₡500,000 al 48 %, Centimos ₡0.40 al 10 % con pago del mes 0, avalancha, ₡40,000 al mes. Esperado: ¿Y si…? con ₡2,000,000 dice «₡1 a Centimos». Tiene que fallar con m2b. Y corregir la nota.

### P2 · Media (prueba) · `v751/r2-08.py` sigue la regla de antes de 6bn.3

**Estado: cerrado** en `ab2f0096`: `SOLO=r2-08` da 0 de 1 con la v7.113 y 1 de 1 con `c9643d7c`, y los casos 4 a 8 ya corren. Con `71b0bb94`, `v751test.py` entero (árbol completo, con `servidor/`) pasa 38 de 38.

- 6bn.3 cambia R2-08: tocar el paso ya no cuenta el monto del año pasado. La prueba vieja todavía pide lo de antes (l. 63): que al tocar el paso el campo traiga ₡1,500,000 y el año pase a 2027.

```
$ cd <v7.113>/pruebas && SOLO=r2-08 python3 v751test.py   →  "corridas": 1, "pasaron": 1, "fallaron": []          ##RC=0
$ cd <v7.114>/pruebas && SOLO=r2-08 python3 v751test.py   →  "corridas": 1, "pasaron": 0, "fallaron": ["R2-08"]   ##RC=1
```

- En la corrida entera de `v751test.py` con la v7.114: pasan 37 de 38; solo falla R2-08.
- La app está bien: hace lo que dice 6bn.3, y `agui_paso.py` lo prueba. App tiene que poner al día el caso 3 de `r2-08.py` (campo vacío, año 2025 hasta guardar). Ojo: el `assert` del caso 3 corta la prueba, así que los casos que siguen no corrieron con la v7.114.

### N1 · Nota · ¿Y si…? cambia ₡1 en «Menos intereses»

**Estado:** 6bn.2 ya lo dice.

- 6bn.2 dice que ¿Y si…? «deja de decir “₡1 a Chica”» y que «no cambian … los montos». En 3 de 1,032 estados también cambia «Menos intereses» por ₡1, para arriba o para abajo (las 3 con ₡2,000,000):
  - `spec_g24_c7.5`: «₡396,225» pasa a «₡396,226».
  - `spec_g24_c59.25`: «₡396,426» pasa a «₡396,425».
  - `az244`: «₡217,619» pasa a «₡217,620».
- No es error. Es lo que pide 17c (spec l. 1274): ¿Y si…? calcula el plan después de anotar cada parte; el ₡1 que ya no va a la deuda terminada va a la siguiente, y el interés se mueve ₡1. Pero el spec debería decirlo, para que nadie lo tome por regresión.

### N2 · Nota · El umbral también vale $1

**Estado:** 6bn.2 ya lo dice.

- `DEUDA_EN_CERO = 1` (l. 2081) sirve para colones y dólares. Con 6bn.2, un resto menor que **$1** después de la fila del mes cuenta 0. El spec dice «menor que ₡1». La constante ya era una sola para las dos monedas antes de la v7.114 (no revisé cada uso: inferido). Sugiero escribir «menor que 1 (₡1 o $1)» en 6bn.2.

### Pruebas nuevas: v7.113 contra v7.114

Corrí cada una con `corre.sh` (Chromium; el reloj fijo de cada prueba). «Falla» = sale con código 1 y nombra los casos.

| Prueba | v7.113 (`8d9642f6`) | v7.114 (`48424533`) |
|---|---|---|
| `aguinaldo.py` | Falla `empate_medio`; pasan 5 de 6 casos | Pasan 6 de 6 (azar 168; `info_empates_aparte` 0) |
| `c33_centimos.py` | Fallan 8 de 19: g0 y g24 con Chica al 25, 36, 40 y 42,52 % | Pasan 19 de 19 |
| `agui_paso.py` | Falla `paso`: el campo trae «500,000» y el año pasa a 2026 | Pasan 2 de 2 |

```
c33_113:  {"resumen": "c33_centimos v7.114", "fallan": ["g0_c25", "g0_c36", "g0_c40", "g0_c42.52", "g24_c25", "g24_c36", "g24_c40", "g24_c42.52"]}  ##RC=1
c33_114:  {"resumen": "c33_centimos v7.114", "fallan": []}  ##RC=0
agui_113: {"resumen": "aguinaldo v7.114", "fallan": ["empate_medio"]}  ##RC=1
agui_114: {"resumen": "aguinaldo v7.114", "fallan": []}  ##RC=0
paso_113: {"resumen": "agui_paso v7.114", "fallan": ["paso"]}  ##RC=1
paso_114: {"resumen": "agui_paso v7.114", "fallan": []}  ##RC=0
```

(«v7.114» en el resumen es el nombre fijo de la prueba, no la versión de la app.)

### Mutantes

Cada mutante es la v7.114 con **un** arreglo de vuelta atrás.

| Mutante | Qué deshace | Resultado |
|---|---|---|
| m1 | 6bn.1: `rest*7/10` vuelve a `rest*.7` | `aguinaldo.py` falla en `empate_medio` |
| m2 | 6bn.2: el `wiNeed` de la v7.113 | `c33_centimos.py` falla en 4 de los 6 casos que corrí (g0_c25, g0_c36, g24_c40, g24_c42.52) |
| m2b | 6bn.2 sin la guarda `x&&` (rompe H6) | **Ninguna falla:** 19 de 19, 2 de 2 y 6 de 6. Lo atrapa mi control (P1) |
| m3 | 6bn.3: tocar el paso vuelve a marcar el año | `agui_paso.py` falla en `paso` |

Con m1, m2 y m3 corrí las 3 pruebas nuevas; `c33_centimos.py` con 6 de sus 19 casos (g0_c20, g0_c25, g0_c36, g24_c40, g24_c42.52 y el control). Con cada uno falla solo la prueba de su arreglo. Con m2b corrí las 3 enteras.

### El control de 6bn.2 con estados reales

`dif6bn2.py` abre la v7.113 y la v7.114 con el mismo estado guardado y el mismo reloj (5 dic 2026). En las dos lee: `wiNeed` y el resto `r` de cada deuda, `extraTarget`, `moreNobody`, `targetDebt`, el orden del mes, las filas, la hoja del aguinaldo, la deuda marcada en «Anotar un pago extra», los botones de ¿Y si…?, su texto con 6 montos (₡1, ₡999, ₡50,000, ₡300,000, ₡2,000,000 y ₡30,000,000) y el texto entero de las 4 pestañas. `analiza.py` aplica estas reglas:

- **R1:** `wiNeed` cambia solo donde hay fila del mes sin pagar y 0.005 < r < 1, y siempre de 1 a 0.
- **R2:** en un estado sin esa deuda, todo lo leído es igual.
- **R3:** en un estado con esa deuda, solo pueden cambiar `extraTarget`, `moreNobody`, la hoja del aguinaldo, la deuda marcada y ¿Y si…?. Las filas, el orden, `targetDebt` y las 4 pestañas no.
- **R4:** la v7.114 no nombra en esos lugares una deuda que el plan termina.
- **R5:** cuenta aparte, con fracciones y sin la app: la deuda que deja de recibir de verdad termina con su fila (saldo + interés al céntimo + póliza − fila ≤ ₡1).
- **R6:** cuenta aparte, con fracciones: «A tu ahorro» y «A {name}» de la v7.114 son los de C15.

Estados (semilla 6202): 532 fijos y 500 al azar. Los fijos: el caso del spec (Grande y Chica: Chica de 0 a 60 % cada 0,25 más 5 tasas sueltas, 13,37, 27,77, 33,33, 42,52 y 51,51 %; Grande al 0 y al 24 %; 492 estados); el mismo con el pago de Grande anotado, con un pago a medias de Chica, con un pago a una deuda borrada, con un pago de la bienvenida asignado con `to`, y en dólares (20 estados); y 20 estados H6 (céntimos sin fila y céntimos sola).

```
$ python3 dif6bn2.py <v7.113>/app <v7.114>/app dif.jsonl 500 6202   →  casos 1032  ##RC=0
$ python3 analiza.py dif.jsonl
 "estados": 1032,  "R6_medidas": 1032,  "no_afectados": 771,  "afectados": 261,
 "afectado_cambia_agui": 249,  "afectado_cambia_extraMarcada": 249,  "afectado_cambia_extraTarget": 250,
 "afectado_cambia_hojaAgui": 249,  "afectado_cambia_ysi": 258,  "afectado_cambia_moreNobody": 2,  "afectado_cambia_ysiChips": 2,
 "ysi_solo_texto_cambia": 1498,  "ysi_cifras_cambian": 3,  "R5_medidas": 254,
 "deudas_vivas_sin_fila": 47,  "H6_centimos_sin_fila": 18,
 "R2_cambio_de_6bn1_empate_0_7": 5,
 "R4_v114_nombra_terminada_agui": 2,  "R4_v114_nombra_terminada_extraMarcada": 2,
 "G2_v114_agui_nombra_una_que_el_plan_termina_moreNobody_hoja_la_muestra": 36,
 "G2_v114_agui_nombra_una_que_el_plan_termina_moreNobody_hoja_sin_fila": 6,  "G2_igual_en_v113": 41
```

Cómo se lee:
- **R1 y R3:** 0 fallas (no sale ninguna clave `R1_falla…` ni `R3_falla…`). 261 estados tienen una deuda que 6bn.2 deja de nombrar.
- **R2:** 5 estados cambian sin esa deuda. Los 5 son empates de 0,7 de 6bn.1 (resto 344,785, 1,335, 1,478,025, 2,855 y 365): la v7.114 sube ₡1 «A {name}», como pide C15. 0 cambios de otro tipo.
- **R4:** 2 estados (`az8` y `az251`). Los 2 son de G2: todas las deudas terminan este mes.
- **R5:** 254 de 254 deudas medidas terminan con su fila.
- **R6:** C15 cuadra en 1,032 de 1,032 (ninguno cae en el empate de G1).
- **H6:** 18 deudas en céntimos sin fila: `wiNeed` da 1 en las dos versiones en 18 de 18. Los 20 estados H6 dan todo igual en las dos versiones (20 de 20).
- **¿Y si…?:** cambia el texto en 258 de 261 estados afectados. Las cifras, solo en 3 (N1).
- **Errores de consola:** 0 en 1,032 estados, en las dos versiones.

## Segunda parte: 6bn.7 «restando», 6bn.8 y 6bn.9 «Lo que sobra»

Pedido (11 nov, 02:13Z): revisar con referencia aparte el reparto «restando» y la elección «Lo que sobra», con el caso sin deudas y el tope de 3 meses. Revisé `71b0bb94` y después `2cad764c`, que App subió mientras yo revisaba (arreglos de 6bn.9 que pidió el revisor de entrega: sin deudas, el monto a la vista, «The rest», botones de 44 px).

### Lo que hace el código (`aguiParts`, l. 2694 de `2cad764c`)

- 6bn.7: `toDebt = min(round(saldo), round(resto×7/10), aguiNeed(tg))`. `aguiNeed` es `wiNeed` con las filas del mes, la misma cuenta de ¿Y si…?.
- 6bn.9: `sobra = round(resto×7/10) − toDebt`; `falta = max(0, round(max(0, cents(3×básico − ahorro))) − toFund)`; el control sale si `sobra > 0` y `falta > 0`; con «A tu ahorro», `pasa = min(sobra, falta)` va del «Para vos» al ahorro.
- En `71b0bb94`, `sobra` era 0 sin deuda (`tg?…:0`). En `2cad764c` ya no.
- Solo `ingSug` usa `aguiParts`: las cifras salen en una sola hoja. No hay otra pantalla que tenga que cuadrar con ellas.

### El ejemplo de App y los casos a mano

`r9casos.py` carga cada estado en la app (5 dic 2026), abre la hoja del ingreso, la lee, **toca** «A tu ahorro», la lee otra vez y recarga. Lista corta (las filas tal como se ven en `2cad764c`):

| Caso | «Para vos» (sin elegir) | Después de tocar «A tu ahorro» | ¿Como el spec? |
|---|---|---|---|
| Ejemplo de App: básico ₡300,000, ahorro ₡0, aguinaldo ₡600,000, a la Tarjeta le faltan ₡94,500 | ₡300,000 / ₡94,500 / ₡205,500 · «Lo que sobra ₡115,500» | ₡415,500 / ₡94,500 / ₡90,000 | Sí, y queda igual al recargar |
| El mismo en dólares (básico $600, aguinaldo $1,200, faltan $189) | $600 / $189 / $411 | $831 / $189 / $180 | Sí |
| El mismo en inglés | «The rest ₡115,500» | igual que en español | Sí |
| Sin deudas | ₡300,000 / ₡300,000 · «Lo que sobra ₡210,000» | ₡510,000 / ₡90,000 | Sí (en `71b0bb94` no salía el control) |
| La última deuda la termina el plan del mes (G2) | ₡300,000 / ₡300,000, sin fila «A Tarjeta» | ₡510,000 / ₡90,000 | Sí |
| Tope: básico ₡110,000 (al ahorro le faltan ₡30,000) | ₡300,000 / ₡94,500 / ₡205,500 · «Lo que sobra ₡115,500» | ₡330,000 / ₡94,500 / ₡175,500 | Las filas sí; el monto del rótulo no (J1) |
| Tope de ₡1: básico ₡100,000.17 | igual · «Lo que sobra ₡115,500» | ₡300,001 / ₡94,500 / ₡205,499 | Las filas sí; el rótulo no (J1) |
| Ahorro lleno, ahorro de más, sin lo básico (con «A tu ahorro» guardado) | sin control; ₡0 / ₡94,500 / ₡505,500 | lo mismo | Sí |
| Sobra 0 (la deuda pide más que el 70 %) | sin control; ₡300,000 / ₡210,000 / ₡90,000 | lo mismo | Sí |
| Sobra ₡1 | «Lo que sobra ₡1» | ₡300,001 / ₡209,999 / ₡90,000 | Sí (el spec lo acepta) |
| Saldo con céntimos y fila del mes pagada (manda el saldo) | ₡300,000 / ₡30,000 / ₡270,000 | ₡480,000 / ₡30,000 / ₡90,000 | Sí |
| Dos deudas: lo que sobra no va a la otra | ₡300,000 / ₡94,500 / ₡205,500 | ₡415,500 / ₡94,500 / ₡90,000 | Sí |
| `aguiSobra` raro («FUND», `true`) | cuenta como «Para vos» | — | Sí |

La hoja sigue abierta después de tocar, `aria-pressed` cambia de botón y `S.aguiSobra` queda guardado en los 16 casos con control.

**Sin deudas, por la pantalla.** Con una sola deuda que el plan del mes termina, elegí «A tu ahorro» (₡510,000 / ₡90,000) y anoté su pago con «Ya pagué» (`shPay` y «Pagar»; la deuda queda en ₡0):

```
71b0bb94:  antes  A tu ahorro ₡510,000 / Para vos ₡90,000
           después A tu ahorro ₡300,000 / Para vos ₡300,000   (sin control; la elección guardada no cuenta)
2cad764c:  después A tu ahorro ₡510,000 / Para vos ₡90,000 | Lo que sobra ₡210,000
```

En `71b0bb94` la sugerencia cambiaba ₡210,000 solo por anotar el pago que el plan ya contaba. `2cad764c` lo arregla (es el hallazgo 1 del revisor de entrega; lo medí aparte).

### Referencia aparte y control

`ref9.py` calcula cada fila con fracciones, desde el texto del spec, sin el código de la app. De la app toma solo qué deuda nombra la sugerencia (C33, sin cambio en este diff) y su «lo que falta» (`wiNeed`, que revisé en la primera parte). Compara rótulos y montos de la hoja, cuándo sale el control, su rótulo y su monto, qué botón está marcado, que la hoja siga abierta y lo guardado. Además: la suma es el aguinaldo, nada es negativo y el ahorro con «A tu ahorro» no pasa de 3 meses de lo básico. Y contra `c9643d7c`: la hoja solo cambia donde «restando» muerde, y lo que la deuda deja va entero a «Para vos».

`dif6bn9.py` corre 1,452 estados: los 1,032 del control de la primera parte, 300 más al azar (semilla 9909) y 120 sin deudas.

```
$ PAR=2 python3 dif6bn9.py <c9643d7c>/app <2cad764c>/app dif9.jsonl      →  casos 1452
$ python3 ref9.py dif9.jsonl
estados: 1452        con_lo_que_sobra: 297      sin_deudas: 120    sin_deudas_con_lo_que_sobra: 69
restando_muerde: 385  restando_muerde_quita_la_fila: 55   G2_plan_la_termina: 64   deuda_nombrada_sin_fila: 68
sobra_manda: 207      tope_3_meses_manda: 90
H_rotulo_dice_sobra_pero_se_mueve_menos: 90
(ninguna clave F_…: 0 fallas)
```

- **0 fallas** en 1,452 estados: filas, rótulos, montos, cuándo sale el control, el botón marcado, la hoja abierta y lo guardado, sin elegir y con «A tu ahorro».
- «Restando» muerde en 385 estados y en 55 quita la fila «A …». En todos, lo que la deuda deja va entero a «Para vos», y nada más cambia contra `c9643d7c`.
- El control sale en 297. Manda lo que sobra en 207 y el tope de 3 meses en 90. En los 90, el ahorro queda justo en 3 meses de lo básico, redondeado, y nunca más.
- Sin deudas: 120 estados. El control sale en los 69 donde al ahorro le falta algo.
- G2: en 64 estados el plan del mes termina la deuda nombrada. En los 64 no sale «A …».
- La suma es el aguinaldo y nada es negativo, en los 1,452 y en los dos modos.
- 0 errores de consola. Hubo 3 avisos 404: `favicon.ico` del servidor de prueba (lo comprobé en un caso; la app vieja lo pide).

### Mutantes

Cada mutante es `2cad764c` con una línea cambiada. Los corrí con los 21 casos a mano y `ref9.py`.

| Mutante | Qué cambia | Lo atrapa |
|---|---|---|
| M1 | sin «restando» (sin `aguiNeed(tg)` en el `min`) | Sí: 15 filas de deuda y 15 de «Para vos» |
| M2 | sin el tope de 3 meses (`pasa = sobra`) | Sí: 2 casos; el ahorro pasa de 3 meses |
| M3 | lo que sobra va al ahorro sin elegir | Sí: 14 casos en «Para vos» sin elegir |
| M4 | el control sale con el ahorro lleno | Sí: 4 casos |
| M5 | sin deudas no hay control (la regla de `71b0bb94`) | Sí: 3 casos |

Con `71b0bb94` y su regla, los mutantes M1 a M4 también caen (4 de 4), y la app real da 0 fallas.

### En pantalla

`r9ancho.py`, la hoja del ejemplo a 320, 390 y 440 px, de día y de noche, en español y en inglés (12 combinaciones, letra del contenedor): nada sale de la pantalla y ningún botón queda cortado, antes y después de tocar. Los dos botones miden 44 px de alto. En `71b0bb94`, en inglés a 320 px, «To your savings» iba en dos renglones (71 px); `2cad764c` lo deja en uno. No lo corrí con la letra angosta ni en iPhone.

### 6bn.8 · el paso del aguinaldo primero

`r9paso.py`, 15 casos (31 oct, 1 nov, 15 nov, 20 dic y 21 dic; sin aguinaldo, con el de 2025 y con el de 2026), contra `c9643d7c`: del 1 nov al 20 dic, sin el monto de este año, el paso va primero en la lista y es el que sale en Hoy. Fuera de esas fechas, o con el monto de 2026, no sale. El contador «1 de 4» no cambia. 15 de 15 como el spec. No tiene prueba escrita (P4).

### J1 · Media · El monto de «Lo que sobra» no es lo que se mueve cuando manda el tope

- `2cad764c` pone a la derecha de «Lo que sobra» el monto de `sobra`, «para que se vea cuánto se mueve» (spec 6bn.9, `f0af570d`). Pero al tocar «A tu ahorro» se mueve `pasa = min(sobra, falta)`. Cuando al ahorro le falta menos de lo que sobra, el número no es lo que se mueve.
- Básico ₡110,000: el rótulo dice ₡115,500; «A tu ahorro» sube ₡30,000 y «Para vos» baja ₡30,000.
- Básico ₡100,000.17: el rótulo dice ₡115,500; se mueve ₡1.
- En el control pasa en 90 de los 297 estados con «Lo que sobra»: en todos los que manda el tope
- Las filas están bien. Lo que no cuadra es el número del rótulo con lo que pasa al tocar.
- **Arreglo propuesto:** mostrar `min(sobra, falta)`. Así el número es exactamente lo que «A tu ahorro» sube y «Para vos» baja, y una prueba lo puede medir. La otra salida es dejar `sobra` y cambiar la frase del spec, pero entonces el número no dice cuánto se mueve. Es una cifra en pantalla: va con W1.

### P3 · Alta (prueba; bloquea subir) · Tres pruebas esperan el reparto de antes de «restando», y `igual7112` no conoce 6bn

```
$ cd <71b0bb94>/pruebas && python3 v7114/aguinaldo.py <71b0bb94>/app
{"resumen": "aguinaldo v7.114", "fallan": ["azar", "especiales"]}   ##RC=1   (azar: "info_n_con_diferencia": 80)
Con `2cad764c`: lo mismo (azar 80; especiales).
```

- Imprime 14 diferencias (8 de azar y 6 de especiales). Las 14 son de «restando»: el ahorro igual, «A {deuda}» baja a lo que le falta, «Para vos» sube lo mismo y la suma no cambia. Ejemplo: la app dice «A Meta ₡5,251 · Para vos ₡44,749»; la prueba espera ₡10,001 y ₡39,999.
- La app hace lo que dice 6bn.7 (mi referencia cuadra). La prueba sigue C15 sin el tope de «lo que falta». App tiene que ponerla al día. Mientras tanto, la lista no está en verde.
- Las otras 3 pruebas de `pruebas/v7114/` pasan con `71b0bb94` y con `2cad764c`: `a_tu_ahorro.py` 4 de 4, `agui_paso.py` 2 de 2 y `c33_centimos.py` 20 de 20.
- **Dos pruebas viejas caen por lo mismo con `2cad764c`** (con `48424533` pasaban):
  - `v764test.py`, caso q18: espera «A Visa ₡150,000 / Para vos ₡100,000» (lo de la v7.63). La hoja dice «A Visa ₡110,000 / Para vos ₡140,000 / Lo que sobra ₡65,000»: a Visa le faltan ₡110,000 después de su fila del mes. Falla en 390, 320, 375 y 440 px.
  - `v766test.py`, caso t66-sug: los mismos estados que «especiales» de `aguinaldo.py` («A Meta ₡5,251» contra ₡10,001 esperados; «A Tarjeta ₡247,500» contra ₡300,000).
- **`v7113/igual7112.py`** compara la app contra la v7.112 y solo permite lo de 6bl. No conoce 6bn:
  - Con `48424533`: 5 estados distintos, los 5 con céntimos y en ¿Y si…? o «Anotar un pago extra». Son los cambios de 6bn.2 (leído en cada diferencia; no lo medí con otra cuenta).
  - Con `2cad764c`: 125 estados distintos. Los 12 que imprime son del paso del aguinaldo primero (6bn.8). Y el diccionario tiene una clave nueva, `ing_sug_left` (6bn.9). Los otros 113 no los imprime.
  - No corre en un árbol sin git (usa `git show 86723f82`); la corrí desde mi copia del repositorio con `APP=` la app de `2cad764c`.
- App tiene que poner al día las cuatro (o escribir una `igual7113`). Cada una tiene que seguir fallando con su mutante.

### P4 · Alta (prueba; bloquea subir) · No hay prueba escrita de 6bn.7, 6bn.8 ni 6bn.9

- El spec pide una para cada uno («Prueba escrita aparte: falla con…»). En `2cad764c`, `pruebas/v7114/` tiene los mismos 4 archivos que en `c9643d7c`.
- Mis guiones no la reemplazan: son de Revisión y no están en el repo. App puede usar como base los 21 casos de `r9casos.py`, la referencia de `ref9.py` y los 5 mutantes. Cada prueba tiene que fallar con `c9643d7c` (6bn.7 y 6bn.8) o con la app sin 6bn.9.

### W1 · Para Wil · Tres cambios después de su «Ok perfecto» (02:11:46Z)

`2cad764c` cambió la forma que Wil aprobó:
1. «Lo que sobra» también sale sin deudas. Lo apoyo: arregla la falla de arriba (la elección se perdía al pagar la última deuda).
2. El rótulo lleva un monto. Tiene el problema de J1.
3. En inglés dice «The rest». El spec de `71b0bb94` daba «What's left» por aprobado.

La regla de velocidad dice que los cambios a lo aprobado y los textos nuevos se le cuentan a Wil. No es una falla del código; falta contárselo.

### N3 · Baja · El foco se pierde al elegir

Con el teclado, el foco está en «A tu ahorro»; al tocar Enter, la hoja se redibuja (`outerHTML`) y el foco queda en `BODY` (`r9foco.py`). Con VoiceOver, la persona pierde dónde estaba. Arreglo: después de redibujar, poner el foco en el botón con el mismo `data-v`. No comprobado en iPhone.

### N4 · Nota (viene de C15; decide App o Wil) · Cuando manda el saldo, «A {deuda}» no la deja en cero

- 6bn.7 deja `round(saldo)` dentro del `min`. Cuando el saldo es lo más chico y la deuda todavía tiene intereses o póliza del mes por pagar, «A {deuda}» es menos de lo que ¿Y si…? pide para dejarla en cero.
- En el control: 21 de 1,330 estados con una deuda nombrada (18 por más de ₡1, hasta ₡6,972; 3 por ₡1). Ejemplo `az4`: saldo ₡116,120.64; la hoja dice «A {deuda} ₡116,121»; ¿Y si…? necesita ₡118,047.
- Cuando «restando» muerde, las dos pantallas cuadran: con el monto de «A Tarjeta», ¿Y si…? dice que queda pagada, y con ₡1 menos, no (`r9ysi.py`, 15 de 15 casos a mano donde muerde; en el caso de «manda el saldo» con céntimos, ¿Y si…? pide ₡30,001 y la hoja dice ₡30,000).
- Con «lo que falta» en el `min`, `round(saldo)` ya no hace falta para no pasarse. Sin él, la hoja daría justo lo de ¿Y si…?. Es un cambio de cifra: no lo propongo como arreglo sin el sí de Wil.

## Pruebas viejas

### Con la app de la primera parte (`48424533`, md5 `c6bdaa5c…`)

La lista de CLAUDE.md (`j114.json`, 45 corridas) y 17 pruebas de versión que leen lo que cambió (`j114b.json`): 62 corridas con `run.py`. Leí cada salida, no solo el código de salida.

**62 de 62 terminadas: 59 en verde y 3 en rojo. Ninguna roja es una falla de la v7.114.**

- Rojas:
  - `v751test`: 37 de 38; falla R2-08, que es P2 y ya está arreglada (38 de 38 con `71b0bb94` y con `2cad764c`).
  - `v7113/igual7112`: 5 estados distintos de la v7.112, los 5 de 6bn.2 (ver P3).
  - `v796/as.py`: abajo.
- En verde, de la lista de CLAUDE.md (43): `invariantes`, `v710`, `nametest`, `hoytest`, `v729test`, `v725test`, `v734test`, `presupuestotest`, `presupuestocheck`, `seguridadtest`, `botonestest`, `margenestest`, `cuotastest`, `cazatest`, `rtest`, `ttxttest`, `iniciotest`, `v758test`, `v759test`, `v759fix`, `v760test`, `v760fix`, `v760b`, `v760c`, `v760d`, `v761fecha`, `v761monto`, `v761rev`, `ysicuotas`, `v7601test`, `v7602test`, `v7821/k002`, `v763test`, `v764test`, `v765test`, `v766test`, `v7661test`, `v7662test`, `v770test`, `v7702test`, `v780test`, `v7106test` y `v7109test`.
- En verde, de versión (16): `k063test`, `v7101test`, `v7104centimos`, `v7104hipoteca`, `v7104igual`, `v7105test`, `v7107igual`, `v7112/igual7111`, `v7112/ingreso_hoja`, `v781test`, `v7831/aviso_pago`, `v7831/destello`, `v784/pago_extra`, `v786/sin_dibujo`, `v798/pct` y `v799/aw-a`.

- `rtest`, `v764test` y `v765test` traen `"ok": false` o `"ok_boton": false` en su salida: son datos de campos `info_…` o de una fila sin ✓; las tres dicen `"fallan": []`.
- `v796/as.py` compara contra una copia congelada de la v7.95, y su propio control («la hoja se abre») falla. Con la v7.113 falla igual (`es`: las mismas 11 comprobaciones). No viene de la v7.114.
- No corrí los guiones viejos de revisores en `pruebas/rev761/` (no están en la lista). Tres que probé leen «Esa plata va a», que la app ya no dice desde antes de la v7.113.

### Con `71b0bb94` y `2cad764c`

La app cambió después (G1, 6bn.7, 6bn.8 y 6bn.9). Corrí otra vez lo que lee el aguinaldo o la hoja del ingreso:

**Con `2cad764c`, 10 de 14 en verde. Las 4 rojas son P3: esperan la regla de antes.**

| Prueba | `71b0bb94` | `2cad764c` |
|---|---|---|
| `v7114/a_tu_ahorro.py` | 4 de 4 | 4 de 4 |
| `v7114/agui_paso.py` | 2 de 2 | 2 de 2 |
| `v7114/c33_centimos.py` | 20 de 20 | 20 de 20 |
| `v7114/aguinaldo.py` | **Roja** (P3) | **Roja** (P3) |
| `v751test.py` (árbol completo) | 38 de 38 | 38 de 38 |
| `invariantes.py` | — | Verde; el diccionario tiene 1,181 frases en ES y 1,181 en EN |
| `rtest.py`, `v734test.py`, `v770test.py`, `v780test.py`, `v7112/ingreso_hoja.py` | — | Verde |
| `v764test.py` | — | **Roja**: q18 (P3) |
| `v766test.py` | — | **Roja**: t66-sug (P3) |
| `v7113/igual7112.py` | — | **Roja**: 125 estados y la clave `ing_sug_left` (P3) |

**La lista completa con la v7.114 final la tiene que correr App antes de subir, con «X de Y»** (regla de CLAUDE.md desde el 7 nov). Mis corridas no la reemplazan: corrieron con versiones intermedias.

## Lo que no revisé

- WebKit e iPhone: nada. Todo corrió en Chromium. El foco (N3) y la letra de Apple no están comprobados.
- La letra angosta (`letra-angosta.conf`) con «Lo que sobra»: no la corrí.
- `wiNeed` y la deuda que se nombra los tomé de la app: los revisé en la primera parte, no otra vez aquí.
- 6bp (el color de cada deuda): en `71b0bb94` solo está el spec; no hay código. No lo revisé.
- 6bo.7 no está construido; no hay nada que revisar en el código.

## Recomendación

1. **J1:** que el rótulo muestre `min(sobra, falta)`, con su prueba.
2. **P3:** poner al día `v7114/aguinaldo.py`, `v764/q18` y `v766/t66-sug` con «restando», y `v7113/igual7112` con lo de 6bn (o una `igual7113`).
3. **P4:** escribir las pruebas de 6bn.7, 6bn.8 y 6bn.9 que pide el spec, cada una viéndola fallar.
4. **W1:** contarle a Wil los tres cambios (sin deudas, el monto y «The rest»).
5. N3 y N4 pueden esperar; N4 solo con el sí de Wil.
6. Después: la lista completa con la v7.114 final, y una vuelta corta mía sobre J1, P3 y P4.

## Guiones

En `v7114-aguinaldo-revision-2026-11-11-guiones/`. Primera parte: `dif6bn2.py` (control), `analiza.py` (reglas), `tofund_app.py` y `tofund2.py` (G1), `sola.py` (G2), `min0.py` (P1), `nums.py`, `corre.sh`, `run.py`, `j114.json` y `j114b.json`, y sus salidas. Segunda parte: `r9base.py`, `r9casos.py` (casos a mano), `dif6bn9.py` (control), `ref9.py` (referencia), `r9ancho.py`, `r9paso.py`, `r9foco.py`, `r9ysi.py`, `j2cad.json`, y sus salidas (`*.out`, `mano*.jsonl`, `dif9.jsonl.gz`, `r2cad.jsonl`, `r2cad_b.jsonl`). Las pruebas viejas con `2cad764c`: `logs_2cad.txt.gz` (las 14 salidas juntas) e `igual7112_2cad.log`. Los mutantes son la app con una línea cambiada, descrita en sus tablas. En los guiones, `<trabajo>` es mi carpeta de trabajo.

## Fuentes

- Repositorio `scj74z5mjb-bot/Homecoming`: `proto/v7114` @ `48424533`, `346f4e39`, `c9643d7c`, `71b0bb94` y `2cad764c`; `proto/v7113` @ `8d9642f6`. Primaria. La leí con `git` en mi copia.
- Spec `docs/HOMECOMING-v7-SPEC.md`: 6bn (6bn.1 a 6bn.9) de `2cad764c`; C15 y C33. Primaria. La escribe App; puede tener huecos (J1 sale de una frase suya).
- Pruebas de App: `pruebas/v7114/*.py`. Las usé como objeto de revisión, no como verdad.
- Handoff de Revisión (`/mnt/project-files/revision/HANDOFF.md`, 10 nov). Reglas de trabajo.
- Lo que Wil aprobó y a qué hora lo tomé del spec, que cita sus mensajes; no leí sus mensajes.
- No consulté nada fuera del proyecto.

## Cómo llegué aquí

- **Supuse** que «referencia aparte» quiere decir: las cuentas desde el texto del spec, con fracciones, sin copiar el código. Lo único que tomo de la app es qué deuda se nombra y cuánto le falta, que ya había revisado.
- **Pesé más** lo que se ve en la hoja y lo que pasa al tocar, no lo que devuelve `aguiParts`. Por eso J1 sale: la función está bien y el número del rótulo no dice lo que el spec promete.
- **Dudas.** J1 puede ser una decisión de diseño (mostrar cuánto sobra, no cuánto se mueve); lo marco porque el spec dice «para que se vea cuánto se mueve». En N4 no sé qué prefiere Wil. El control usa estados armados y al azar: no cubre todos.
- **Sesgo posible:** el caso sin deudas lo encontró también el revisor de entrega antes que yo lo reportara; no lo cuento como hallazgo mío. Busco errores, así que tiendo a encontrarlos: lo compensé con la app real, que tiene que dar 0 fallas, y con mutantes que tienen que caer.
- Corrí hasta 4 cosas a la vez en 4 CPU. Ninguna corrida terminada se cortó por tiempo. `v7113/igual7112` necesita `git show`; en un árbol sin git no corre, así que la corro desde mi copia del repositorio con la app de `2cad764c`. Bajé la prioridad de las corridas viejas para que el control terminara antes.
