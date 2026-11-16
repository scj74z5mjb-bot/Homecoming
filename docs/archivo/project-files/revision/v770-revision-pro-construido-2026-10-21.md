# Revisión de la matemática · PRO v7.70 construido (8c7d826) · 21 oct 2026

**Control.** `get_session` a las 02:49:23Z y otra vez a las 03:57Z: `claude-opus-5-5[1m]`, esfuerzo **xhigh**, último modelo servido `claude-opus-5-5`. Rama `origin/proto/v770` en `8c7d826` (17 commits sobre la v7.66 `ab39654`). `app/index.html` md5 `6d27d66254678f7dafaeb3ba22a932fc`, caché `homecoming-v7.70`. Solo leí: sin commits, sin push. Sin subagentes.

## Respuesta corta

**Nada bloquea subir el PRO a beta-prueba.** La cuenta del PRO calza con el spec 6q en todo lo que medí. B1/P8 y P6 quedaron bien. Lo de la v7.66 no se movió. Las pruebas de App pasan, pero dejan pasar 6 de mis 69 mutantes: el código está bien en esos puntos, pero las pruebas no lo cuidarían si mañana cambia. Hay tres cosas que «conviene arreglar» y ninguna es de plata mal calculada en el PRO.

## 1. Qué corrí

| Qué | Con qué | Resultado |
|---|---|---|
| Las cuentas del PRO (R1, R3–R5, R7–R10b, R13, R15, R16; N2–N10) | Mi modelo `modelo70.py`, escrito desde 6q.2 y 6q.3, contra la app en 1500 estados al azar (semilla 7070): colones y dólares, días de pago 1 a 31, horas 00:05 a 23:55, deudas con y sin saldo, pagos a medias, de más, de deudas quitadas y de la bienvenida, ahorro con entradas y salidas, gastos buenos y rotos | **0 estados distintos**, 0 errores de consola. Se compara cada número (cajita, barras, «Esta semana», las dos cajitas de la quincena, la frase) y cada texto de Tu plata y de las hojas «Por semana» y «Por quincena» |
| Los ejemplos del spec | `r70_fijos.py`: 48 casos con los números escritos en 6q.3 y en C2, C3, C5 y C7 del borrador (N2 ₡430,000 y «Hasta el 30 · ₡615,000»; ₡2,859 → ₡0 y ₡2,860 → ₡1,000; por día ₡999 → ₡6,000; N9 «Pasá ₡100,000»; N10 «no alcanza por ₡20,000»; P3 casos 1 y 2; M29 y sus controles; d = 1, 6, 7, 8, 30, 31; 15:00 y 23:55; día de pago 31 en noviembre y febrero) | **48 de 48** |
| C6: pagar no mueve la quincena | En cada estado con la quincena y una fila sin pagar, «Ya pagué» con la hoja sin tocar (130 pagos) | 129 sin cambio. 1 se mueve ₡1 (nota N1, viene de la v7.66) |
| R6 y R17 | `r70_r6.py`: 386 estados con gastos, PRO prendido y apagado | Hoy, Deudas, Progreso, lo que te queda, el plan, la fecha y la cajita de los días **iguales en los 386** |
| R2 y 70-Q16 (pegar) | `sonda_parse70.py`: mi lector, escrito desde la letra de R2 y 70-Q16, contra `proParse`, 42 avisos fijos y 4000 al azar | **0 distintos** en 4042. Dos huecos del spec (notas N2 y N3) |
| B1 / P8 y 70-Q22 | `sonda_b1.py` en `8c7d826` y en `ab39654`, 17 saldos en los bordes | Ver sección 3, punto 2 |
| P6 | `sonda_p6.py` en las dos versiones, colones y dólares | Ver sección 3, punto 1 |
| Lo de la v7.66 | Funciones de `ab39654` y `8c7d826` comparadas una por una; `r_union.py` de la ronda de la v7.66 (300 + 300 estados, PRO apagado); `mathcheck.py` | Ver sección 3, punto 4 |
| Las pruebas de App | `v770test.py` entero en `8c7d826` | **16 de 16 pasan** (1 min 59 s) |
| Mis mutantes | 69 mutantes (C1–C9 del borrador y otros míos) contra mis pruebas y contra las de App | Ver sección 4 |

## 2. Hallazgos

### Bloquea

Ninguno.

### Conviene arreglar

**C1 · Las pruebas de App no agarran 6 mutantes de la cuenta.** El código de hoy está bien en los 6. Pero si alguien lo cambia mañana, ninguna de las 16 pruebas falla. Cada uno con el caso que lo agarra (los 6 están en mi `r70_fijos.py`, listos para copiar):

| Mutante | Qué cambia | Por qué App no lo ve | Caso que lo agarra |
|---|---|---|---|
| M17 | `d` desde la hora de ahora, sin la medianoche | Todas las pruebas de App ponen el reloj a las 10:00 (`reloj_de`, `v766/_v766.py:196`). C3 pedía 15:00 | 20 oct a las 15:00, día de pago 30: `d` 10 y «Por semana» ₡430,000 (con M17: `d` 9 y ₡478,000) |
| M18b | «Hasta el» al millar más cercano | En los casos de App, `r` siempre es ₡615,000, un millar justo | 25 oct con ₡35,400 gastados: `r` ₡614,600 → «Hasta el 30 · ₡614,000» (con M18b: ₡615,000) |
| M52 | La barra de deudas usa las filas también sin deudas con saldo | Falta el caso de C5 «0 filas: la barra va llena» | Día de pago 25, hoy 3 nov, la última deuda pagada el 28 oct: barra llena (con M52: vacía) |
| M28c | `y1 = ⌈yr ÷ 2⌉` | Ningún caso con gastos del año impares | Gastos del año de ₡1,001 al mes: `y1` ₡500 y `y2` ₡501 |
| M41 | La frase de la hoja de la quincena sale del plan | Nada compara la frase de la hoja con la de debajo de las cajitas (H9) | N9, el 10 con ₡450,000: ni debajo ni en la hoja hay frase (con M41, la hoja dice «Pasá ₡100,000…») |
| M42 | «desde el 16» en la primera quincena | La fila «Lo gastado» de la hoja no se lee con su renglón chico (70-Q21) | Cualquier día del 1 al 15 con la hoja abierta |

Van en `t70-r07`, `t70-r09`, `t70-r10` y `t70-r10b` (o `t70-c03`). No bloquea: hoy la cuenta da bien.

**C2 · 70-Q22: «Tres meses: listo · ₡30,322» con ₡30,321 de ahorro.** Con ₡30,321.12 y lo básico ₡10,107.04, la cajita y la hoja de «Siguiente paso» muestran `Math.ceil` de la meta. El ahorro, con `money()`, se ve como ₡30,321. Es de la v7.64 (en `ab39654` sale igual). Mientras no está listo, `Math.ceil` está bien: calza con «faltan» (₡30,321 + ₡1 = ₡30,322). Cuando está listo, propongo mostrar `Math.floor(meta + 0,005)`: así nunca pasa del ahorro que se ve, porque «listo» quiere decir ahorro ≥ meta − 0,005. Con el caso de B1 daría ₡30,321. Es un cambio visible: va al spec y lo decide Wil. No bloquea.

**C3 · 70-Q23 (Y25): el PRO lo empeora, y hay un tramo más que App no cuenta.** Está en la sección 3. Ya está abierto para Wil en la tanda de la v7.67 v6: solo agrego que del 24 al 29 la cajita dice «Hasta el 30» con toda la plata. No bloquea beta-prueba. Conviene decidirlo antes de abrir el PRO en `beta` a otra gente.

### Notas

- **N1 · Pagar lo que pide la fila deja ₡1 en la deuda (de la v7.66, no del PRO).** Tarjeta de ₡60,000 al 51.51 %: el interés del mes es ₡2,575.50 justo. La fila pide ₡62,575 (el plan usa `cents`: 2,575.5). «Ya pagué» estima ₡2,576 (`estInterest`, con `Math.round`). Anotado sin tocar la hoja, la deuda baja ₡59,999, queda en ₡1 y la fila pide ₡1 más. En el PRO, las dos cajitas de la quincena se mueven ₡1 (q1 −1, q2 +1). En `ab39654` pasa igual (`c6_528_v766.py`). Solo pasa cuando el interés del mes termina en ,50 justo: 1 de 130 pagos al azar. Toca a la P1 de la v7.67 («la hoja entera»): lo miro en esa ronda.
- **N2 · Un aviso con separadores mezclados (hueco del spec).** R2 deja agrupar con punto, coma o espacio, sin pedir que sea el mismo. Así «₡12,345,67» calza como ₡12,345 con decimales ,67, pero `numS` quita las comas y da **₡1,234,567**. «₡1,234.567» da ₡1,235. La app hace lo que dice la letra. Después de pegar se abre la hoja del gasto con el monto a la vista, así que la persona lo ve y lo puede quitar. Propuesta para el spec: los grupos con un solo separador, y los decimales con el otro.
- **N3 · Dos reglas de la app que el spec no escribe.** (a) Un número que termina justo antes de «.» o «,» seguido de una cifra no vale («₡1.2345» no anota nada). Es la lectura correcta, pero R2 no lo dice. (b) El espacio duro angosto U+202F cuenta como espacio. R2 dice «espacio o espacio duro».
- **N4 · `proOk` pide un `id` de 40 caracteres o menos.** R1 no lo dice. Un gasto de un archivo con un `id` más largo se descarta.
- **N5 · La quincena con un salario con céntimos.** `pfQSave` mira `a < salario` (por ejemplo ₡452,317.48). `proQuin` y `proQA` miran `a < Math.round(salario)` (₡452,317). Con `a` entre los dos, se guarda pero la quincena no sale. Es un borde de medio colón.
- **N6 · El aviso de «una semana» de ahorro** (`fund_week_toast`, en `fund-save`) mira `balance ≥ semana` sin el medio céntimo, y `savNext` lo usa con margen. P8 habla de los escalones de meses, así que queda afuera. La ventana es de ₡0,005.
- **N7 · Dos mutantes que no cambian nada.** M53b (una deuda quitada con `plan` en vez de `paidTotal`: en esas filas los dos valen lo mismo) y B1c (`achMissText` con `fundMonths()`: el `a.ok` de arriba ya lo tapa). No cuentan para nadie.
- **N8 · Lo que subió después de 8c7d826.** `origin/proto/v770` está en `0a2f2ed` (03:39Z), con 3 commits más: 6963184, 6d30f38 y 0a2f2ed. El diff contra 8c7d826 toca solo `pruebas/primerusotest.py`. `git diff --quiet 8c7d826 origin/proto/v770 -- app/` sale igual. 9cde9a7 no está en esta rama; 0a2f2ed dice que trae esa prueba.

## 3. Las cinco preguntas

**1. Las cuentas del PRO contra 6q y C1–C11.** Calzan. Ver la tabla de la sección 1. Por regla:
- R1, R14 (lo que lee la cuenta), R15, R16: gastos rotos al azar (monto −5, 0, 3.5, 10¹², fecha 2026-02-30, grupo «xx», `src` raro, `g` que no calza con `k`). Ninguno cuenta, y `g` sale de `k`. `cleanPro` (al leer un archivo) no lo pasé: ver la sección 5.
- R2, R2b, N1 pegado: 4042 avisos iguales (`sonda_parse70.py`), más M2–M5 y M7 agarrados. R2b solo por el mutante M6 de App.
- R3, R4, R5: al azar, y los bordes de C2 (L − 1, L, hoy, mañana; B < ess, = ess y > ess por ₡1; día de pago 31 en noviembre y febrero; hoy es el día de pago).
- R6, R17: 386 estados, PRO prendido y apagado.
- R7, N2, N3: al azar y los ejemplos de N2. La hoja «Por semana» se lee cajita por cajita en las tres formas (semana, «Hasta el», «No alcanza»).
- R8, N4: al azar (lunes y domingo, semanas que cruzan el día de pago y el mes, gastos de mañana).
- R9, N5: al azar, y fijos con `free` = 0 y gastos, `free` < 0, sin gastos, `G` = `free` y `G` = `free` + 1.
- R10, N6: al azar, y fijos con M29 (₡50,000 / ₡500,000), la bienvenida (₡50,000 / ₡500,000), el control sin la Tarjeta (−₡200,000 / ₡500,000), los días 15, 16 y 31 en un mes de 30, y lo básico y los gastos del año impares. `q1 + q2 = free` en todos. S1–S5: los cubre `t70-r10` de App; yo medí el invariante de C6 al azar (nota N1).
- R10b, N7–N10: al azar (104 con `Gh` > 0, 102 con «Pasá», 16 con «no alcanza») y los casos de N9, N10 y P3 1 y 2. N8: Entra − Sale − Lo gastado = Queda en cada caja.
- R11, R12: R11 no (es pantalla). R12 sale de `paydays()` en cada cuenta: lo leí en el código y lo cubre `t70-r12`.
- R13: al azar con `ess` = 0 e `inc` = 0. Del PRO no sale nada más que la fila.
- P6: `sonda_p6.py`. Con ₡100,000 de saldo, un pago de ₡100,000.51, ₡100,001 o ₡150,000 da «—» en las dos cajitas, sin «Sin intereses…», con el aviso rojo, y no se anota. Con ₡100,000 o ₡100,000.5 sale como siempre y se anota. En dólares, igual con $100.51. En la v7.66 salía «₡100,000 · 19 h» y la frase, con el aviso rojo al lado.

**2. B1 / P8.** Arreglado. Con lo básico ₡10,107.04:

| Ahorro | Sticker 3 meses | Tira | «Siguiente paso» | v7.66 |
|---|---|---|---|---|
| ₡30,321.12 (el caso de la v7.65.1) | se gana | sin «faltan» | «Tres meses: listo», con su frase «Ya tenés 3 meses cubiertos…» | no se ganaba, «faltan ₡1», la hoja sin frase |
| 3 × 10,107.04 − 0,005 (el borde justo) | se gana | sin «faltan» | listo | igual que arriba |
| ₡30,321.1149 | no | «faltan ₡1» | «Te faltan ₡1…», tres meses | igual |
| 2 × 10,107.04 − 0,005 | se gana el de 2 meses | sin «faltan» para 2 | sigue tres meses, faltan ₡10,108 | no se ganaba el de 2 |
| 10,107.04 − 0,005 | se gana el de 1 mes | sin «faltan» para 1 | sigue dos meses | no se ganaba el de 1 |

En los 17 casos el sticker, la tira y «Siguiente paso» dicen lo mismo. `fundStep(n)` es `balance ≥ n × lo básico − 0,005`; lo usan los tres stickers, su avance y `achMissText`. `savNext` usa el mismo margen en cada escalón y en «listo». En la unión con la v7.66 (300 estados) lo único que cambió fue esto: 2 estados con lo básico ₡452,317.48 y el ahorro en 3 × lo básico, donde la v7.66 decía «2.9 de 3 meses» y no daba el sticker.

**3. 70-Q22.** Confirmado: con ₡30,321.12, la cajita y la hoja dicen «Tres meses: listo · ₡30,322», y el ahorro se ve como ₡30,321. Es de la v7.64 (en `ab39654` sale igual). Es el punto C2 de «conviene arreglar».

**4. Lo de la v7.66 no se movió.**
- De 384 funciones de la v7.66 cambian 17, y cada cambio es de la v7.70: `monthPayments` solo agrega el campo `plan` (no toca `amount`, `paidTotal` ni `part`); `shPay` solo P6; `savNext` y `achMissText` solo P8; `okFile` llama a `cleanPro`; `ingSave`, `ingDirty`, `ingSug` (24 A), `shIng`, `shEss`, `vSavings`, `loadDemo`, `fitCajitas` son pantallas. Iguales: `simulate`, `monthParts`, `freeCash`, `monthSplit`, `paydays`, `daysToPayday`, `estInterest`, `payInt`, `d1State` y las demás de la cuenta.
- `r_union.py` (la prueba de la unión de la v7.66), PRO apagado: 300 de 300 iguales en `freeCash`, `monthParts`, `monthPayments`, `d1State`, `savNext`, logros, horas, plan, deuda que sigue y las cifras de las cuatro pestañas. Con la cajita «Por día» adentro (otra semilla): 298 de 300; los 2 distintos son el cambio de P8 de arriba.
- `mathcheck.py`: 0 diferencias en todo.
- R6 y R17 con el PRO prendido: ver la tabla.

**5. Las pruebas de App con mis mutantes.** Ver la sección 4.

**70-Q23 (Y25).** No lo pido de nuevo. Sí: **el PRO lo empeora frente a la v7.66.** Lo medí día por día en octubre con el estado de N2 (₡650,000 libres, ₡35,000 el 18), con el 30 guardado y el 15 real:
- del 15 al 23, «Por semana» sale de 2.1 a **3.3 veces** más alto (el 23: ₡614,000 contra ₡187,000);
- **del 24 al 29** la cajita dice «Hasta el 30 · ₡615,000», toda la plata como si el período terminara el 30, cuando de verdad va hasta el 15 de noviembre («Por semana» ₡195,000 a ₡253,000). App no menciona este tramo en 70-Q23;
- del 1 al 14 y el 30 y 31 sale más bajo (0.32 a 0.54 veces), y del 9 al 14 dice «Por semana» en vez de «Hasta el 15».
En la v7.66 el error era de unos 3 % en «Por día» (₡21,600 contra ₡20,900, la cuenta de App, que repetí a mano). No bloquea beta-prueba. Sí conviene decidirlo antes de abrir el PRO en `beta` a otra gente.

## 4. Mutantes

69 mutantes, cada uno con texto viejo que sale una sola vez (`hacer_mutantes70.py`). Los nombres siguen C1–C9 del borrador (M2–M53) y agregan los míos (M14b, M15b, M18b, M22b, M23b, M28b, M28c, M34b, M35b, M38b, M42b, M48b–e, M53b, B1a–d). Dos no cambian nada (N7).

| Quién | Agarra |
|---|---|
| Las 16 pruebas de App (primero la de la regla con `N=40`, después todas) | **62 de 69**. Se les escapan **M17, M18b, M52, M28c, M41 y M42** (C1) y M53b, que no cambia nada. M36 y M45 los agarra otra prueba de App, no la de su regla |
| Mis pruebas de la cuenta (`r70_cuenta.py` con 600 estados y `r70_fijos.py`) | 55 de 57. No agarran M53b (no cambia nada) ni M47 (`cleanPro`: mis estados no pasan por un archivo) |
| `sonda_parse70.py` | M2, M3, M4, M5 y M7: de 1 a 262 avisos distintos cada uno |
| `sonda_b1.py` | B1a, B1b y B1d. B1c no cambia nada |
| Nadie mío | M6, M8 y M45 (son de pantalla); los agarra App |

Con las 3 cosas que agregué a `r70_fijos.py` al final (15:00, ₡614,600 y la barra sin filas), mis casos fijos agarran solos los 6 que se le escapan a App. En la 8c7d826 dan 48 de 48.

## 5. Lo que no comprobé

- Pegar en un iPhone de verdad y avisos reales de bancos ticos (C10). Nadie lo ha probado.
- «Anotar a mano» (N1 a mano), quitar y reagrupar (R11), la hoja del ingreso con la quincena (70-Q5, 70-Q11) y R12 tocando la pantalla: los cubren las pruebas de App; yo solo leí el código.
- Archivos (R14): mis estados ponen `S.pro` directo, sin pasar por `cleanPro`. Los gastos rotos sí pasan por `proOk` en cada cuenta, y eso sí lo medí.
- Que las 16 pruebas de App fallen con la v7.66, los 52 mutantes de App y la paridad I18N 1011/1011: no los corrí; es lo que dice App.
- Pantallas, fotos y medidas a 320/360/390: no son de esta ronda.

## Cómo llegué aquí

- **Supuse** que el spec 6q, con las respuestas de Wil, dice lo que Wil quiere. Mi modelo sale de la letra del spec. Si App y yo leímos mal la misma frase, los dos calzamos y el error no se ve. Contra eso solo están los casos con números escritos en el spec y en el borrador (48), que no dependen de ninguna lectura.
- **Mi modelo toma de la app** las cinco partes de `monthParts()` y las filas de `monthPayments()`, como pedía el borrador. Un error ahí no lo vería esta prueba. Esas funciones son iguales a las de la v7.66 salvo el campo `plan`, y las cubren `mathcheck.py` y la unión.
- **Pesé más** lo que cambia plata en pantalla. Por eso nada de C1 «bloquea»: el código está bien y el riesgo es para el próximo cambio. Puede que esté siendo blando con las pruebas de App; si la regla es «toda regla con un mutante que falle», C1 pasaría a «bloquea» para `beta`, no para beta-prueba.
- **Dudas.** La propuesta de C2 (`Math.floor(meta + 0,005)`) es mía y no está en el spec. Lo que digo de iPhone es inferido: corrí todo en Chromium. El límite de uso que mando a la directora es la última lectura que tengo, no una nueva.
- **Sesgos.** No vi ninguno de cultura o de idioma que pese aquí. El riesgo más grande es de método: escribí la prueba y la juzgo yo. Por eso cada prueba se vio fallar con mutantes.

## Fuentes

- `docs/HOMECOMING-v7-SPEC.md` en `8c7d826`, secciones 6q.1 a 6q.10. Fuente primaria del producto. Es del mismo equipo que construye: puede tener huecos (dos de ellos están en las notas).
- `pruebas/v770test.py`, `pruebas/v770/*.py` y `pruebas/mathcheck.py` en `8c7d826`. Escritas por quien construye (App): sirven como segunda opinión, no como prueba independiente.
- Mis rondas anteriores: el borrador v6 del PRO (C1–C11, sección 5), `v767-revision-yapagaste-v5-2026-10-21.md`, y `v766-pruebas-codigo/` (de ahí `r_union.py`).
- Sin fuentes externas.
