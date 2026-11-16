# Revisión de matemática · v7.114 · K-2 a («Faltan de anotar»)

11–12 nov 2026 · Revisión (matemática) · solo leí la app; no la toqué ni hice commits.

**Qué revisé.** La versión final `5cb675c4` (proto/v7114-onb, `index.html` md5 `8410ea02…`, copia en `A3snap/`) y el spec `993ce6a6` (K-2 a: `L = o0 − p0`). La regla cambió dos veces mientras revisaba:

| Versión | Regla | En este informe |
|---|---|---|
| `67c168a5` (= v7.113) | `m0 × saldo ÷ (o0 − todo lo pagado)` | vieja |
| `6053024f` | `L = o0` | A1 |
| `98e321b6` | `L = o0 − lo pagado con pre:1` | A2 |
| **`5cb675c4`** | **`L = o0 − p0`** (`p0` = lo pagado al anotar la primera deuda propia; sin `p0`, lo de `pre:1`) | **nueva** |

Todo lo que digo de la nueva está medido con la nueva. Lo de A2 lo dejo solo donde explica algo.

## Veredicto (5cb675c4): no sube tal cual · con f8 (5027bde7): sube, ver «Vuelta f8»

Sube con **un arreglo de tres líneas en `dropOnb`** (f8, abajo). Si hoy solo cabe lo mínimo: las líneas 1 y 3. Esa combinación sola no la probé; las tres juntas, sí.

Lo que la nueva sí arregla, medido:
- Con el plan armado, pagar la fila de «Faltan de anotar» no mueve otras filas. El caso del adversario da Visa ₡35,000 y filas ₡78,529.
- `iniciotest` c2 y `qtest` q08 pasan (con A2 fallaban).
- Antes de armar el plan, con las deudas anotadas desde Deudas: su pago se queda en ₡311 y las filas suman ₡75,311 (con A2 y la vieja: ₡293 y ₡75,329).
- «Me cayó plata extra» antes de anotar las deudas da ₡311, igual que «Ya pagué» (con A2 daba ₡3,529).
- `p0` viaja en `onbGone` y vuelve con el error de dedo.

Lo que bloquea:
1. **H1 · «La cola»** (Alta): en los últimos meses de «Faltan de anotar» las filas no suman el pago del mes (₡80,504 y ₡80,057 contra ₡78,529). El spec dice «Con la nueva, las filas suman el pago del mes»: no es cierto ahí.
2. **H2 · Deshacer un pago de antes de anotar las deudas** (Media, nuevo): «Faltan de anotar» queda con ₡50,000 de saldo y un pago de ₡311 al mes. Lo correcto es ₡3,529, y así lo daban la vieja y A2.

## Vuelta f8 (12 nov): `5027bde7` · veredicto: sube

**El código es f8.** El `index.html` de `5027bde7` es igual byte a byte a mi `mut3/m_f8` (`cmp`). El worktree (`852957eb`, solo pruebas encima) tiene el mismo `index.html`.

**Barridos sobre `5027bde7`** (copia `F8snap/`, referencia `A3_inicio`, semillas nuevas):

| Barrido | Estados (pagos) | C1 | C2 | C3 | M | U | Errores |
|---|---|---|---|---|---|---|---|
| `P0=1` normal | 80 (151) | 0 | 0 | 0 | 0 | 0 | 0 |
| `P0=1 COLA=1` | 80 (163) | 0 | 0 | 0 | 0 | 0 | 0 |
| `P0=1 SINPRE=1` | 60 (112) | 0 | 0 | 0 | 0 | 0 | 0 |

Los de antes con m_f8 (60 + 60) también dan 0.

**Las pruebas nuevas pueden fallar de verdad.** Las corrí contra f8 y contra f8 con una línea menos. Cada una falla justo sin la línea que cuida y pasa con f8:

| App | `onb_k2a` (9 casos) | `mathcheck` K-2 a (480 estados) |
|---|---|---|
| **f8 `5027bde7`** | 9 PASA | código 0, todo en 0 |
| `5cb675c4` | fallan e_cola, f_deshacer, g_o0_sin_p0 | 147 pagos cambian, 145 filas, 72 deshacer |
| f8 sin la línea 1 (tope) | falla solo e_cola | 107 pagos, 107 filas, 107 sumas |
| f8 sin la línea 2 (`p0` de datos de antes) | falla solo g_o0_sin_p0 | 66 pagos, 64 filas |
| f8 sin la línea 3 (Deshacer; es f7) | falla solo f_deshacer | 72 deshacer |
| f6 (solo la línea 1) | fallan f_deshacer y g_o0_sin_p0 | 66 pagos, 72 deshacer |

Los esperados no salen de la app:
- `onb_k2a` f_deshacer espera ₡50,000 y ₡3,529, lo mismo que mi K2.
- `mathcheck` compara contra su `k2a_ref`, escrito desde el spec.

`t10-deshacer` (v7703) falla igual, con las mismas claves, en la vieja (`67c168a5`), en `5cb675c4` y en f8: no lo trae K-2 a. `v7109test` punto 5 no lo corrí.

**La frase del spec** (`bfc23b37` + `201fba2e`) dice lo que hace el código:
- El tope suma «los pagos normales a ella de este mes, adelanto incluido; la plata extra no». En el código, `monthRegular` filtra `!p.extra` del mes y `advP` suma lo de meses que vienen, también sin extra.
- Con `minFix`, igual.
- Los detalles (2) y (3) son las líneas 2 y 3.

Dos detalles de texto, sin efecto en la cuenta:
- «Lo pagado después ya no le baja el pago» está dos veces.
- «Con la nueva, las filas suman el pago del mes» tiene una excepción por diseño, la nota de H8: si anotás una deuda después de pagarle su fila ese mes, las filas dan ₡80,529 con un pago del mes de ₡79,118.

**Sigue pendiente (Baja, no bloquea):**
- H5: dos teléfonos, con el respaldo apagado en la beta.
- H7: céntimos.
- H8: pagos sin `pre` de antes de la v7.59 con el plan ya armado.
- No comprobado en el iPhone.

## Arreglo propuesto: f8 (tres líneas en `dropOnb`, probado en `mut3/m_f8`)

1. **El tope es el saldo con que empezó el mes** (H1 y H6). Es la misma base de todo el reparto del mes (6l U2 regla 2):
   ```js
   const ini=cents(rem+monthRegular(o).reduce((t,p)=>t+principalOf(p),advP(o,localISO().slice(0,7)))),mn=o.minFix?Math.min(o.min,ini):Math.min(ini, …lo mismo de 5cb675c4…)
   ```
2. **Datos de antes (con `o0` y sin `p0`): fijar `p0` una vez** con lo pagado con `pre:1` en ese momento (H3). Va justo después de la captura de `o0`:
   ```js
   if(!(num0(o.p0)&&o.p0>=0&&o.p0<o.o0)){const q=cents((S.payments||[]).filter(p=>p&&p.debt===o.id&&p.pre).reduce((a,p)=>a+principalOf(p),0));if(q>=0&&q<o.o0){o.p0=q;ch=true;}}
   ```
   El día que se actualiza da el mismo número que hoy. Desde ahí, lo que le pagues ya no le baja el pago, como dice el spec.
3. **Si lo pagado a ella baja de `p0` (Deshacer), `p0` baja y se queda ahí** (H2). Deshacer va siempre del último pago al primero (`undo-pay`), así que alcanza:
   ```js
   if(num0(o.p0)&&o.p0>cents(paid)+.005){o.p0=cents(Math.max(0,paid));ch=true;}
   ```

Resultados con f8:
- barridos normal y cola: C1, C2, C3, M y U en 0;
- cola: noviembre, diciembre y enero suman ₡78,529, y las tres pantallas dicen ₡78,529;
- K1 a K5 como el spec (₡311; Deshacer ₡3,529; ₡12,364). K6, dos teléfonos, no (H5);
- `pre_casos` P3: ₡3,529 se queda;
- `minFix` en la cola: ₡3,000 se queda y Deshacer lo devuelve;
- `mathcheck` en 0, `onb_k2a` 6 PASA, `iniciotest` 23 PASA, `ntest` 10 PASA, `qtest` 52 PASA.

El spec necesita dos frases: «saldo» en `min(saldo, …)` es **el saldo con que empezó el mes**, y lo de los datos sin `p0` (línea 2). `mutantes3.py` arma f6 (solo la línea 1), f7 (1 y 2) y f8 (las tres).

## Hallazgos de la nueva (`5cb675c4`) por gravedad

### Alta

**H1 · «La cola»: el tope `min(saldo, …)` usa el saldo después del pago y vuelve a bajar el pago en el mismo mes.**
Pasa cuando a «Faltan de anotar» le quedan menos de dos pagos. Como su pago ya no baja solo, ahora sí llega a esos meses: con la vieja nunca terminaba.

Caso (`pantallas.py`, `cola_meses.py`). Bienvenida ₡850,000 y ₡60,000. Anotadas Visa ₡300,000 y Carro ₡500,000. A «Faltan de anotar» le quedan ₡5,000 y su pago es ₡3,529. Pago del mes ₡78,529. Pagás su fila de ₡3,529 (₡83 de interés):

| | Su pago después | Visa | Filas (Deudas, Hoy «Pagos del mes», Tu plata) | Lo que te queda |
|---|---|---|---|---|
| vieja | ₡373 → ₡351 | ₡38,178 | ₡78,551 (₡22 de más) | — |
| **nueva** | ₡3,529 → **₡1,554** | **₡36,975** | **₡80,504** (₡1,975 de más) | ₡519,496 |
| con la línea 1 | ₡3,529 | ₡35,000 | ₡78,529 | ₡521,471 |

- En diciembre se repite: ₡80,057 contra ₡78,529. En enero se va.
- Las tres pantallas muestran lo mismo: ninguna cifra difiere entre pantallas, pero ninguna suma el pago del mes.
- Con la línea 1: noviembre, diciembre y enero suman ₡78,529, y «Terminás» queda igual (octubre de 2027).
- Alternativa sin tope (`m_f2_sincap`, medida sobre A2): termina un mes antes, pero «Faltan de anotar» diría «₡3,529 al mes» con ₡1,554 de saldo. Es un cambio visible y lo decide Wil.

Ojo, con o sin el arreglo: después de pagar esa fila, la tarjeta «Tu plan» de Deudas dice «Tus pagos ₡76,580 · Lo de más ₡1,949 · Lo de más va a Visa», mientras la fila de Visa de este mes sigue en ₡35,000. La tarjeta calcula con el saldo de hoy de «Faltan de anotar» (₡1,554 más interés). La nueva sin arreglo dice ₡76,554 y ₡1,975. El total («Al mes, en total ₡78,529») cuadra. No lo cuento como hallazgo, pero Wil puede leerlo como dos cifras distintas.

### Media

**H2 · Deshacer un pago hecho antes de anotar tus deudas deja `p0` viejo.** (`casos_p0.py` K2)

Flujo: bienvenida ₡850,000 y ₡60,000; «Ya pagué» ₡60,000; anotás Visa y Carro; Deshacer el pago.

| | «Faltan de anotar» después de Deshacer | `p0` |
|---|---|---|
| vieja y A2 | ₡50,000 y **₡3,529** | — |
| **nueva** | ₡50,000 y **₡311** (sigue así al recargar) | 45,833 |
| f8 | ₡50,000 y ₡3,529 | 0 |

Con ₡311 al mes, una deuda de ₡50,000 se ve como de años. El barrido no lo ve: su Deshacer es de pagos posteriores a la captura.

**H3 · Datos de antes (con `o0` y sin `p0`): antes de armar el plan, pagarle su fila todavía le baja el pago.**
Es el bug del adversario, con datos guardados por la v7.55 a la v7.113 (cualquiera que ya anotó una deuda desde Deudas). El spec lo permite («en datos de antes sin `p0`, lo pagado con `pre:1`»), pero en la misma frase dice «lo pagado después ya no le baja el pago, con el plan armado o sin armar».
- Estado fijo (`pre_casos.py` P3): ₡3,529 → ₡3,350; Visa ₡35,179; filas ₡78,708 contra ₡78,529.
- Barrido: 2 de 162 pagos (normal).
- Con f8 (línea 2): su pago se queda en ₡3,529, Visa en ₡35,000 y las filas suman ₡78,529. Deshacer devuelve ₡50,000 y ₡3,529.

**H4 · `mathcheck.py` no ve la cola ni Deshacer.**
Lo medí con el último `mathcheck` (`5618101e`, que ya trae `p0`: 480 estados en tres clases). Falla, como debe, con:
- `p0_cero` (87 diferencias);
- `p0_ignorado` (162).

Pasa en verde con:
- la nueva, que tiene H1;
- `sin_tope` sobre la nueva: su invariante excluye la cola («mientras el saldo alcance»);
- `p0_sin_guarda`.

Tampoco tiene un caso de Deshacer de antes de la captura (H2). El spec dice «`mathcheck.py` la cubre»: cubre la fórmula, no lo que el spec promete de las filas. Mis guiones hacen la cola (`barrido.py` con `COLA=1`, `cola_meses.py`) y Deshacer (`casos_p0.py` K2).

### Baja

- **H5 · Dos teléfonos (el respaldo está apagado en la beta: `SW_RESPALDO = window.HC_RESPALDO===true`).** `p0` depende de qué pagos conocía el teléfono que anotó la primera deuda. Caso K6: B le paga ₡60,000; A, sin haber recibido ese pago, anota Visa y Carro (`p0` = 0); se juntan. Resultado: ₡4,167 y **₡3,529**. Con un solo teléfono daba ₡311; la vieja y A2 dan ₡311. La fusión es campo por campo (`merge3`): si uno tiene `p0` y el otro no, gana el que lo tiene. Si los dos capturan distinto, cada uno se queda con el suyo hasta la siguiente vuelta, y gana el último que sube. Con f8 pasa lo mismo también cuando A ya tenía `o0` sin `p0` (K6b: la nueva da ₡311, f8 da ₡3,529). Es el precio de la línea 2; con el respaldo apagado lo pagaría.
- **H6 · `minFix` en la cola (viene de antes).** ₡3,000 → ₡2,083, Visa +₡917, filas ₡79,446. Deshacer no lo devuelve. La línea 1 lo arregla.
- **H7 · Céntimos (viene de antes).** Un pago que la deja con menos de ₡1 la pone en 0 (6y.2), pero `dropOnb` le devuelve los ₡0.50 (`paidOf` no suma `cero`). Deudas dice «Faltan de anotar ₡1» y «Debés en total ₡800,001». No lo probé arreglado.
- **H8 · Pagos sin `pre` de antes de la v7.59, con el plan ya armado.** P4: ₡311 → ₡3,529 al actualizar. No hay cómo saber cuándo se armó el plan. Igual en A2 y en f8.
- **Nota.** Si le pagaste su fila y después, el mismo mes, anotás otra deuda, su parte baja por diseño: filas ₡80,529 con pago del mes ₡79,118, igual que en la vieja.

## Lo que preguntó el coordinador sobre `p0`

| Pregunta | Respuesta (medido) |
|---|---|
| `p0` en `onbGone` / `onbBack` | Viaja: `onbGone = {...o}` y `onbBack` la trae con `{...g}`. K5: se va con `p0` ₡10,000 y vuelve con él; pago ₡12,364 (= regla con `p0`; A2 daba ₡11,429). `q08` pasa. |
| Dos teléfonos, uno con `p0` y otro sin | `merge3` campo por campo: gana el que lo tiene. El problema no es la fusión, es qué pagos conocía el que capturó (H5). `okShared` no mira `p0`; la guarda de `dropOnb` aguanta basura: barrido con `p0` = −5, `o0`, `o0`+10, `'x'` y `null` sin diferencias (C1 = 0). |
| Deshacer un pago anterior a la captura | Falla: H2. |
| `p0 < o0` siempre | Al capturar, `p0` = lo pagado y `o0` = saldo + lo pagado: son iguales solo si el saldo es 0, y entonces se va en ese mismo paso (`left` = 0). Por fusión o archivo puede llegar cualquier cosa, y la guarda cae a `pre:1`. Con la línea 3, además, `p0` ≤ lo pagado < `o0`. |

## 1. ¿El código hace lo que dice el spec?

En la fórmula, sí: la referencia (`ref.py`, fórmula `A3`, escrita desde el spec) coincide en todos los estados. Lo que falla es lo que el spec promete alrededor (H1, H2, H3).

**El barrido** (`barrido.py`, Playwright, reloj fijo 11 nov 2026) arma estados al azar:
- colones (70 %) y dólares con céntimos;
- de 0 a 3 deudas propias, con y sin `b0`, y de 0 a 2 quitadas con pagos (también este mes);
- pagos a la onb del mes pasado y de este mes, con y sin `pre`, y plata extra;
- `o0` y `m0` faltantes (ahí la app captura `p0`), `m0 = 0`, `minFix`, lo anotado > `o0`, y modo corto;
- con `P0=1`, `p0` en el 60 % (a veces raro);
- con `COLA=1`, a la onb le queda de 0.2 a 2.2 veces su pago;
- con `SINPRE=1`, la mitad de los pagos de antes del plan sin `pre`.

Por estado mira:
- **C1**: la onb al abrir y después de cada pago = referencia;
- **C2**: la parte de cada fila = reparto de referencia (6bh.3);
- **C3**: las partes suman el pago del mes;
- **M**: pagar una fila con lo que pide no cambia la parte de las otras;
- **U**: Deshacer deja todo como estaba.

| Versión | Estados (pagos) | C1 | C2 | C3 | M (plan sin armar / armado) | U | Errores |
|---|---|---|---|---|---|---|---|
| vieja, normal | 60 (121) | 0 | 0 | 0 | **17** (0 / 17) | 0 | 0 |
| vieja, cola | 60 (113) | 0 | 0 | 0 | **9** (2 / 7) | 0 | 0 |
| A2 `98e321b6`, normal | 120 (242) | 0 | 0 | 0 | **4** (2 / 2) | 0 | 0 |
| A2, cola | 120 (224) | 0 | 0 | 0 | **9** (5 / 4) | 0 | 0 |
| **nueva, normal (`P0=1`)** | 80 (162) | 0 | 0 | 0 | **3** (2 H3 / 1 H1) | 0 | 0 |
| **nueva, cola** | 80 (161) | 0 | 0 | 0 | **4** (1 / 3) | 0 | 0 |
| nueva, `SINPRE=1` normal / cola | 60 / 60 | 0 / 0 | 0 | 0 | 2 / **7** | 0 | 0 |
| f6 (línea 1), normal / cola | 60 / 60 | 0 / 0 | 0 | 0 | 2 (H3) / **0** | 0 | 0 |
| **f8 (las tres líneas), normal / cola** | 60 (123) / 60 (123) | 0 / 0 | 0 | 0 | **0 / 0** | 0 | 0 |

Los arreglos se miden contra su propia referencia (`A3_inicio` en `ref.py`). Los 2 que le quedan a f6 en el normal son H3 (estados sin `p0`): f8 los quita.

Pantallas (`pantallas.py`): Deudas («Cuánto va a cada deuda»), Hoy (hoja «Pagos del mes») y Tu plata (pagado + por pagar) dan siempre la misma suma. Con la nueva: ₡78,529 en el caso del adversario y ₡80,504 en la cola. Con la línea 1: ₡78,529 en los dos.

## 2. Mutantes

Sobre la nueva, contra la referencia `A3`, 40 estados normales y 40 en la cola (`mutantes3.py`):

| Mutante | Qué cambia | Barrido normal: C1 / M / U | Barrido cola | Flujos (`casos_p0.py`) | `mathcheck` |
|---|---|---|---|---|---|
| `p0_sin_guarda` | usa `p0` aunque sea raro | 8 / 1 / 2 | la app deja el pago en `NaN` (el barrido se cae) | — | pasa |
| `p0_ignorado` | nunca mira `p0` (es A2) | 3 / 1 / 1 | 8 / 4 / 2 | — | falla (162) |
| `p0_cero` | al capturar guarda `p0 = 0` | 0 / 1 / 0 | 0 / 3 / 0 | **muere**: K1 da ₡3,529 (spec ₡311), K5 ₡13,115 (₡12,364) | falla (87) |
| `sin_tope` | sin `min(saldo, …)` | — | — | — | pasa |

Los tres mueren, pero `p0_cero` solo en los flujos: en el barrido la captura (estados sin `o0`) casi nunca coincide con pagos previos. El `mathcheck` de `960379f1` no mataba ninguno. El último (`5618101e`) mata `p0_cero` y `p0_ignorado`, y no mata `p0_sin_guarda` ni `sin_tope` (H4).

Sobre A2 (misma línea, misma referencia salvo `p0`) murieron los 12 mutantes de una línea: `L` sin `pre`, la fórmula vieja, `L` con el total en vez del capital, `L` con todo lo pagado, `L` con la plata extra, dividir entre `o0`, sin lo pagado a quitadas, sin tope, sin `minFix`, redondeo a entero en dólares, redondeo hacia abajo y el pago de hoy en vez de `m0`. Detalle en `salidas/outm2/`.

## 3. mathcheck, invariantes y pruebas

| Prueba | nueva | f8 |
|---|---|---|
| `mathcheck.py` (`5618101e`, con `p0`) | código 0, `k2a_mismatches` 0 | código 0, `k2a_mismatches` 0 |
| `v7114/onb_k2a.py` | 6 PASA | 6 PASA |
| `iniciotest.py` | c2 PASA (corrida sola) | 23 PASA, 0 fallan |
| `ntest.py` | — | 10 PASA, 0 fallan |
| `qtest.py` | q08 PASA (corrida sola) | 52 PASA, 0 fallan |

`mathcheck` contra otras versiones: el de `960379f1` falla con la vieja, `sin_paidGone` y `sin_pre`; el de `5618101e`, con `p0_cero` y `p0_ignorado`. Los dos pasan con `sin_tope` (H4). Las pruebas viejas que cambian las mide Fable.

## 4. Cuánto se mueve «Terminás» y la lista (vieja → nueva)

`terminas.py` da **los mismos 188 valores** con A2 y con la nueva: estos casos no pasan por `p0`. Con pagos **antes** de anotar las deudas (casos 2, 2b y 3) no cambia nada respecto de la vieja. Cambia con pagos a «Faltan de anotar» **después**. La línea 1 no toca estos casos, porque ninguno está en la cola.

| Caso | Pago de «Faltan de anotar» | Filas y montos | «Terminás» | Otras pantallas |
|---|---|---|---|---|
| **1 · ₡, le pagaste su fila este mes** | ₡3,350 → ₡3,529 | Visa ₡35,179 → ₡35,000; «Lo que te queda» ₡521,292 → ₡521,471 | igual: noviembre de 2027 («en unos 12 meses») | La tarjeta «Tu plan» de Deudas cambia de «₡179 más que tus pagos… Lo de más va a Visa» a «justo lo necesario. Si algún mes podés pagar más, vas a terminar antes.» Progreso: «Con tu plan te ahorrás» ₡3,931 → ₡3,412. Intereses del plan +₡79. |
| **4 · ₡, tres pagos después del plan** (agosto a octubre; ₡700,000 anotados de ₡1,200,000) | ₡30,167 → ₡33,333 | Préstamo ₡38,166 → ₡35,000 | igual: enero de 2028 | En «Tu lista» (Progreso) el Préstamo pasa de jul. 2027 a ago. 2027 y la Tarjeta de dic. 2027 a ene. 2028: un mes más tarde cada una. Intereses del plan ₡208,737 → ₡212,127 (+₡3,390). «Si pagás primero la más cara… ₡18,237 → ₡18,310». |
| **5 · $, dos pagos después del plan** | $40.81 → $43.75 | Visa $169 → $166 | igual: setiembre de 2027 | «Tu lista» igual. Intereses $256.23 → $256.70. |

¿Cambia algo que Wil ya aprobó?
- No hay texto nuevo, ni orden de tarjetas, ni diseño.
- Cambian montos y, a veces, cuál de los textos ya aprobados sale (caso 1).
- En «Tu lista» se mueven fechas (caso 4).
- Los datos de ejemplo de Ajustes no traen «Faltan de anotar».
- No comprobado en el iPhone.

## 5. Casos borde (nueva)

| Caso | Resultado |
|---|---|
| `o0` faltante o 0 | Se captura `o0 = saldo + lo pagado`, `m0`, `p0 = lo pagado`. Si el saldo es 0, se va en el mismo paso. |
| `L ≤ 0` | No puede pasar: con `p0` válido, `L = o0 − p0 > 0`; sin él, `L ≥ left > 0`. |
| `p0` raro (−5, ≥ `o0`, texto, `null`) | La guarda cae a `pre:1`: C1 = 0 en el barrido. |
| Se va sola al pagarle todo y Deshacer | Vuelve igual: ₡50,000 y ₡3,529. |
| Error de dedo (Carro ₡550,000 → ₡500,000, con ₡20,000 pagados) | Vuelve con ₡30,000, «Volvió «Faltan de anotar»: ₡30,000.», ₡3,529. Filas ₡78,529. |
| Dos teléfonos (uno paga la fila, otro anota BAC ₡20,000) | ₡27,304 y ₡2,118 (= referencia) apenas se juntan. |
| Deshacer en general | U = 0 en todos los barridos; H2 es el caso que el barrido no ve. |

## Guiones

En `revision/v7114-onbA-guiones/`:

| Archivo | Qué hace |
|---|---|
| `ref.py` | la referencia (vieja, A, A2, A3 y las de los arreglos) |
| `barrido.py`, `resumir.py`, `corre2.sh`, `corre3.sh`, `corre4.sh` | el barrido y cómo lo corrí |
| `mutantes3.py` | f6, f7, f8, los mutantes de `p0` y `sin_tope` sobre la nueva. `mutantes2.py` y `arreglos_f.py` son lo mismo sobre A2, y `mutantes.py` sobre A1 |
| `casos_p0.py` | lo que pidió el coordinador: K1 a K6 |
| `caso_adv.py`, `caso_cola.py`, `cola_meses.py`, `pantallas.py` | H1 |
| `pre_casos.py`, `armar.py` | H3, H8 (y lo de A2) |
| `bordes.py`, `terminas.py`, `cero_onb.py` | punto 5, punto 4, H7 |
| `h.py` | el arnés (`nueva` = `A3snap/` = `5cb675c4`) |

Las salidas están en `salidas/`. Las rutas son las de esta máquina. Las copias de la app y los mutantes no se copiaron (16 MB cada uno): se arman con `git show` y los `mutantes*.py`.

## Cómo llegué aquí

- **Supuestos.** Escribí la referencia desde el spec, no desde `dropOnb`. Si leo mal «lo anotado» (`b0`) o «lo pagado a quitadas», la referencia y la app podrían coincidir en el mismo error. El reparto del mes de referencia usa el `split` de `mathcheck.py`. Para Deshacer supuse lo que dice el spec: que es como si ese pago no hubiera existido.
- **Qué pesé más.** «Pagar una fila no mueve las otras», porque esa prueba no necesita referencia y puede fallar sola. La vi fallar con la vieja, A1, A2 y la nueva, y quedar en 0 con la línea 1. Después pesé los flujos completos (K1 a K6), porque el barrido no ve Deshacer de antes de la captura ni dos teléfonos.
- **Dudas.**
  - La línea 2 cambia datos guardados y empeora un caso de dos teléfonos (H5). La recomiendo porque el respaldo está apagado, pero es una decisión.
  - Si Wil prefiere «sin tope» en la cola.
  - La regla cambió tres veces en una noche. Medí todo otra vez con `5cb675c4`, pero algo pudo quedar medido solo con A2: lo marqué donde pasa.
- **No comprobado.** iPhone, Safari y letra SF Pro; cuántos teléfonos de la beta tienen `o0` sin `p0` (H3) o pagos sin `pre` (H8); las suites completas (eso es de Fable); f8 con dos teléfonos de versiones distintas a la vez.
- **Sesgos.** Busqué donde podía fallar, no donde acierta. El coordinador me dijo dos veces que c2 y q08 quedaban arregladas; la primera no era cierto (A2), la segunda sí (las corrí).
- **Skills (regla 11).** Usé `backend-design:testing-with-discernment`: me hizo exigir que cada prueba falle con el código roto (mutantes, vieja, A1 y A2). No aplicaban los de diseño, datos, documentos ni seguridad: no hay página ni gráfico. `code-review` no lo usé: arranca subagentes y esta revisión ya es la independiente.
