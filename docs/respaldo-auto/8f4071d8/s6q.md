## 6q. v7.70 · PRO

**Fuente:** el borrador del bloque de spec, versión 6 (`docs/investigacion/2026-10-20/v770/spec-v770-borrador.md` de la rama `claude/dreamy-faraday-wt46rh`), con las reglas de la cuenta de `docs/propuestas/2026-10-15-pro-reglas.md` (R1–R17, R2b y R10b) de la misma rama. Las citas `index.html:N`, las marcas y la historia de cada decisión siguen en el borrador; aquí va lo que se construye. Se construye sobre la v7.66 publicada en `beta-prueba` (`ab39654`). **Las respuestas de Wilmer mandan sobre el resto del borrador** y van con sus palabras:

- **Tanda PRO, 20 oct, 16:28:14Z (10:28 a. m. CR), hilo de App** (página https://claude.ai/artifact/37DNpi1Ag952Uq7qq8w5xv): «P1 A · P2 A · P3: 1 A, 2 B · P4 A · P5 A · P6 A · P7 A · P8 A · T: A». Con la nota: «por ahora aprobado pero necesito que recordés que hay que diseñar todo lo que se haga con el diseño de cajitas y veo cosas que no tienen cajitas y mucho texto. Cuidado al detalle, no quiero sloppyness. Revisa y me avisas». Las reglas y las cuentas quedan aprobadas; la forma de cada pantalla la decidió la tanda de cajitas.
- **Tanda de cajitas, 20 oct, 18:57:34Z (12:57 p. m. CR), hilo de App** (página https://claude.ai/artifact/FK1nbUKd3h1wHQnxPyVxHZ, 25 preguntas; informe `/mnt/project-files/app/v770/cajitas-pro-revision-2026-10-20.md`): «Cajitas: todo lo recomendado, salvo 2 B · 6 B · 8 B». Nota: «20a hay que cambiar el color de esas cajitas». Queda: 1 A, 2 B, 3 A, 4 A, 5 A, 6 B, 7 A, 8 B, 9 A a 24 A, 25 B, y los dos arreglos sin letra (el botón de «Gastos del año» con aire; la «›» con aire). 2 B, 6 B y 8 B quieren decir «dejarlo como está hoy».
- **Color de la 20 A, 20 oct, 21:38:24Z (3:38 p. m. CR)** (página https://claude.ai/artifact/93ceT91qQ1KkAKYzhsD8mq): «Color de las cajas de la quincena: A». Las cajas de la hoja de la quincena van de papel (`--ink`) con borde fino (`--hair`), como las cajitas «Por quincena» de Tu plata. Sin color nuevo.

**Regla de diseño (nota de las 16:28Z):** toda pantalla nueva del PRO va con cajitas (6m.2, 6m P16, 6n.10, 6n.11) y poco texto. Las filas («Anotar a mano ›») y los botones («Pegar lo del banco») son puertas y acciones: siguen la regla de las filas.

### 6q.1 · Qué entra y qué no

**Entra** (E1–E24 del borrador; todas aprobadas o con su A):
- El PRO dentro de Tu plata, como la maqueta Q (PRO-1 A, 15 oct, 06:53Z). La página aparte `app/presupuesto.html` (6k) no entra.
- La entrada: una fila al final de Tu plata, arriba de «¿Cómo funciona esta pantalla?» (PF1 C). Con el PRO apagado: «[PRO] Anotá lo que gastás ›», con la etiqueta de 44 px. Con el PRO prendido, «Presupuesto PRO · Activo ›», sin etiqueta (Q8 A).
- La etiqueta «PRO» hecha en código: sin relleno, letra y aro de 2 px en `--accent`; 44 × 44 en la fila y 72 × 72 arriba de la hoja del PRO; sin dorado (Q5, Q9 «D contorno», Q4 A).
- «Activar el PRO» solo lo prende: no se cobra nada (CLAUDE.md: en la beta no se cobra).
- Pegar el aviso del banco con «Pegar lo del banco»: el gasto cuenta apenas se pega (PF2a A, PF2c A); guarda de dónde vino (`src`, pf2c-b A); la fecha es el día en que se pega (PRO-5 A).
- «Anotar a mano ›» como salida, **al final de Tu plata, justo arriba de «Presupuesto PRO · Activo»** (PRO-4 A «si pero que esté abajo mejor, arriba está muy atravesado»; **P2 A**).
- Los grupos Comida, Pasajes o gasolina, Recibos (salen de lo básico) y Gustitos y Sin grupo (salen de lo que te queda) (PF-TXT A, PRO-3 A). De lo básico solo cuenta lo que te pasés (PRO-3 A).
- «Lo que te queda», el total de «Tu mes» y Hoy no cambian al anotar (PRO-2 A).
- La cajita «Por semana» en lugar de «Por día» (S2 «S2a · 2 con lo gastado», PRO-2 A).
- Dentro de «Tu mes»: las barras, «Esta semana» y las dos cajitas de la quincena (PF4 B, PF2b A, Q2 A, Q1 A).
- La quincena: dos cajitas sin rojo que abren la misma hoja (PF3 A, Q2 A, L32 9b), en color papel con `--hair` (8e 10 A); la de hoy resta lo anotado desde el 1 o el 16 (PRO-6 B y la cuenta, «Aprobar», 15 oct, 07:26Z); «Pasá…» hasta el 15 con lo que de verdad queda (8e 12 A); la hoja dice desde cuándo cuenta (8e 13 A).
- La quincena se pide en la hoja del ingreso, al «Cambiar», solo con el PRO.
- La puerta de «Lo básico» (L32 11b) abre la hoja del PRO.
- **De la tanda PRO, fuera del PRO:** P6 A (6q.9 a), P7 A (ya está: «Tus deudas» con el estado en la línea chica, v7.65.1) y P8 A (6q.9 b, B1).
- **De la tanda de cajitas, fuera del PRO:** 1 A en «Por día», 3 A, 4 A, 5 A, 7 A, 13 A, 22 A, 23 A, 24 A y 25 B (6q.8).

**No entra:** la página aparte del presupuesto; el buzón con servidor y la app nativa (PF2c A); «Por confirmar», la barra de la semana y el «Cuadre de la semana» (PF2a A, PF2b A); la quincena con su propio día de pago y «Por semana» por quincena (8e 13 A, opción 3); leer avisos en dólares, euros o libras (T4 A); `S.pro` en el respaldo cifrado (no está en `SH_KEYS`; el respaldo está apagado en la beta, T056); cobrar; Deshacer al quitar un gasto (T23 A); cambiar el monto o la fecha de un gasto (T11 A); los gastos en el CSV (T19 A); un «Ejemplo del PRO» en los datos de ejemplo (T15 A). Los textos de las maquetas que no se usan (`pf_b_hint`, `pf_later`, `pf_pend_*`, `pf_wk_left`, `pf_wk_over`, `pf_k_*`, `pf_q_two`, `pf_q_left_amt`, `pp_door`, `pp_spent_eb`, `pp_spent_in`, `pp_from`, `pp_g_q`, `pp_none`, `pp_total`, `pp_off_see`, `pf_seal_alt`, `pp_rm`, `pp_short_amt`) no se cargan en el diccionario.

### 6q.2 · Las reglas de la cuenta (R1–R17, R2b y R10b; todas aprobadas: P1 A y «T: A», 16:28:14Z)

Notación: `inc`, `ess`, `debt`, `fund` y `yr` son las cinco partes de `monthParts()`, en colones enteros; `free = inc − ess − debt − fund − yr` (`freeCash()`). `L` y `N`: último y siguiente día de pago (`paydays()`). `d` = `daysToPayday()` (de la medianoche de hoy a `N`, redondeado, nunca menos de 1; el día de pago, el período entero). `st` = 1000 en colones y 1 en otra moneda. Las fechas se comparan como texto `AAAA-MM-DD`, en la hora del teléfono. Todo monto se muestra con `money()`; un negativo lleva «−» (U+2212) pegado (6l T6).

- **R1 · Qué es un gasto** (T5 A). `{id, d, a, k, g, m, src}` en `S.pro.g`: `d` fecha `AAAA-MM-DD` que existe; `a` entero, 1 ≤ a < 10¹²; `k` ∈ `com`, `pas`, `rec`, `gus` o `''` (Sin grupo); `g` = `b` para `com`, `pas` y `rec`, `q` para `gus` y `''`: se guarda y se escribe de nuevo al cambiar `k`; **manda `k`**: si el `g` guardado no calza, la cuenta usa el de R3; `m` el comercio, 0 a 60 caracteres; `src` ∈ `pegado`, `mano` (y `buzon`, `app`, `ejemplo`, que la v7.70 no escribe).
- **R2 · Cómo entra un gasto pegado** (T2 A, T3 A, P4 A).
  - Cuenta apenas se pega; el grupo viene marcado con el del último gasto del mismo comercio, o Sin grupo.
  - Marcas de colones: «₡», «¢», «CRC», «colones», «colon» y «colón», sin importar mayúsculas ni tilde; «colon» y «colón» en singular solo justo después de un número (Paseo Colón es un lugar).
  - El número, pegado a la marca o con espacios: (a) 1 a 3 cifras y uno o más grupos de exactamente 3 cifras separados con punto, coma, espacio o espacio duro, o (b) cifras seguidas; al final, opcional, punto o coma y 1 o 2 cifras. No empieza ni termina pegado a otra cifra o letra, ni pegado a «/», «:» o «-» (por ninguno de los dos lados: lo de N1 del borrador, sin fuente, no cambia T2). Un punto o una coma sin cifra después no es del número.
  - Qué número: las marcas en el orden del texto; para cada una, primero el número de después y si no, el de antes; vale la primera marca que tenga alguno.
  - Se quitan los espacios, se lee con `numS` y se redondea (`Math.round`). Vale si 1 ≤ a < 10¹². Sin lookbehind (regla 5).
  - Sin monto que valga: no se anota; se abre «Anotar a mano» con «No encontramos el monto en lo que pegaste.» (PRO-4 A).
  - El comercio: lo que sigue a « en », hasta « el » con un número, hasta un signo de puntuación con espacio o hasta el final; espacios juntados, en mayúsculas, hasta 60. Siempre con `esc()`.
- **R2b · La moneda** (T4 A). Pegar solo anota con la app en colones (`S.cur` vacío o «₡»). Con otra moneda no se lee nada: se abre «Anotar a mano» con «Con la app en otra moneda, por ahora no leemos avisos.».
- **R3 · De dónde sale cada grupo** (PRO-3 A). Comida, Pasajes o gasolina y Recibos, de lo básico (`g = b`); Gustitos y Sin grupo, de lo que te queda (`g = q`).
- **R4 · El período** (T1 A). Un gasto cuenta si `L ≤ d ≤ hoy`. Los de antes de `L` se quedan guardados y no cuentan; uno con fecha futura (de un archivo) no cuenta hasta su día. Vale para R5, R7 y R9; R8 cuenta desde el lunes y R10b desde el 1 o el 16.
- **R5 · Lo gastado** (PRO-3 A). `B = Σ a` del período con `g = b`; `Q = Σ a` con `g = q`; **`G = Q + máx(0, B − ess)`**. Todo entero.
- **R6 · «Lo que te queda» no cambia** (PRO-2 A): el número grande, el total de «Tu mes», Hoy y el paso 3 de Armá tu plan siguen siendo `free`.
- **R7 · «Por semana»** (S2, PRO-2 A, T6 A): ver N2 y N3.
- **R8 · «Esta semana»** (PF2b A, T21 A): ver N4.
- **R9 · Las barras** (L32 10b, PF4 B, T7 A, T22 A): ver N5.
- **R10 · La quincena del plan** (PF3 A, T9 A, T10 A): ver N6.
- **R10b · La quincena de hoy** (PRO-6 B, «Aprobar» 07:26Z, 12 A, 13 A, P3 «1 A, 2 B» y cajitas 11 A y 12 A): ver N7 a N10.
- **R11 · Quitar o cambiar** (T11 A, T23 A; con cajitas 16 A). «Quitar» pregunta antes («¿Quitar este gasto de {amount}?») y no tiene Deshacer. El grupo se cambia tocándolo; tocar el marcado lo deja Sin grupo; `g` se recalcula. El monto y la fecha no se cambian: se quita y se pega otra vez. Desde la hoja «Esta semana», cada gasto se toca entero y abre su hoja, que tiene «Quitar» y el grupo (16 A).
- **R12 · Cambio de día de pago** (T12 A). `L`, `N` y `d` salen del día nuevo; los gastos no cambian de fecha; cuenta lo que cae en el período nuevo.
- **R13 · Sin lo básico, sin salario o sin gastos** (T13 A). Sin lo básico (`ess = 0`) o sin salario (`inc = 0`), del PRO solo queda la fila (prendido: «Presupuesto PRO · Activo ›»): ni «Pegar», ni «Anotar a mano», ni cajita, ni barras, ni «Esta semana», ni quincena. Sin gastos, `G = 0`: la cajita da su cuenta, las barras de lo básico y del total van vacías y no hay «Esta semana».
- **R14 · PRO apagado, ejemplos, borrar todo y archivos** (T14 A, T15 A, T16 A; H1, H4, H8). `S.pro = {on, g, q}`; prendido es `S.pro.on === true`. Con el PRO apagado, Tu plata es la de la v7.70 sin el PRO (70-Q2) y los gastos se quedan guardados. «Borrar todo» borra los gastos y apaga el PRO. Cargar un ejemplo deja la lista vacía y la quincena sin anotar, deja `on` como estaba, y antes pregunta si hay gastos anotados (sin meter `S.pro` en `dataSig`). La copia en archivo lleva `S.pro`; al leerla, cada gasto roto (`__proto__`, fecha rota, monto que no vale, grupo desconocido, `src` raro) se descarta y lo demás entra; `S.pro.q.a` que no cumple 0 < a < `inc` no cuenta.
- **R15 · Redondeo y moneda** (T5 A). Cada gasto en unidades enteras; sumas enteras; R7 hacia abajo; R10 con la regla de mitades. En otra moneda, a mano: «3.75» guarda 4 y «0.40» no se anota.
- **R16 · Montos que no valen** (T5 A). 0, negativo, vacío, NaN, infinito o 10¹² o más no se anota; si llega de un archivo, no cuenta. Nunca «₡-0».
- **R17 · Hoy** (PRO-2 A). Hoy no cambia con el PRO.

### 6q.3 · Los números (N1–N11)

- **N1 · El monto de un gasto.** Pegado: R2. A mano: `Math.round(numS(campo))`, el mismo campo de monto de toda la app (`data-amt`, con la coma de miles de 6l M; T17 A). Vale si 1 ≤ a < 10¹². Es el mismo en la hoja del gasto, en su fila de «Esta semana» y en lo que suma en N3, N4, N5 y N7.
- **N2 · La cajita «Por semana»** (con el PRO, `ess > 0`, `inc > 0` y `free > 0`; si no, no hay cajita y la de los días va sola y ancha). `r = free − G`.
  - `r < 0`: rótulo «No alcanza por», número `−r`, sin rojo.
  - `d < 7`: rótulo «Hasta el {día de pago}», número `⌊r ÷ st⌋ × st`; ese día, la cajita de los días va sin su línea «hasta el {día}» (cajitas 3 A).
  - Si no: `por día = ⌊r ÷ d⌋` y `semana = ⌊7 × por día ÷ st⌋ × st`, con el rótulo «Por semana».
  - El número va **sin «unos»** (cajitas 1 A) y debajo «con lo anotado». Con un monto de ₡0 con `r ≥ 0`, dice «₡0» (T6 A). El rótulo «Hasta tu día de pago» de la cajita de al lado no cambia (cajitas 2 B).
  - Igual a: el último número de su hoja (N3); `−r` = el «No alcanza por» debajo del total de «Tu mes» (N5).
  - Ejemplos: `free` ₡650,000, `G` ₡35,000, hoy 20 oct, día de pago 30 → `d` 10, `r` ₡615,000, por día ₡61,500, semana ₡430,000; hoy 25 oct → «Hasta el 30 · ₡615,000». Con `d` = 20: `r` ₡2,859 da ₡0 y ₡2,860 da ₡1,000. Por día ₡999 da ₡6,000 y ₡1,000 da ₡7,000.
- **N3 · La hoja «Por semana»** (cajitas 15 A: 2 × 2 y una frase corta). Título «Por semana» y cuatro cajitas celestes: «Lo gastado» · `−G` (o ₡0) y «Te queda hoy» · `r`; «Por día» · `⌊r ÷ d⌋` · «entre {d} días» y «Redondeado» · semana. Con `d < 7`: «Lo gastado», «Te queda hoy» y una ancha «Hasta el {día} · ⌊r ÷ st⌋ × st · Redondeado» (70-Q4). Con `r < 0`: «Lo gastado» y «No alcanza por · −r» (70-Q3). Debajo, una frase: «De lo básico solo cuenta lo que te pasés.». `{d}` = el número de la cajita de los días. El último número = la cajita N2. «Lo que te queda» ya no va en la hoja (cajitas 13 y 6f).
- **N4 · «Esta semana»** (R8; cajitas 9 A). `lunes = hoy − ((día de la semana + 6) mód 7)`. `W = Σ a` de **todos** los gastos con `lunes ≤ d ≤ hoy` (los dos lados, sin cortar en el día de pago); `n` = cuántos tienen `k = ''`. Dentro de «Tu mes», dos cajitas de papel con borde fino: «Esta semana · {W} ›» y, si `n > 0`, «Sin grupo · {n} ›»; con `n = 0`, una sola cajita ancha. Las dos abren la hoja «Esta semana». Sin gastos esta semana, no hay cajitas (70-Q8). Salen `pf_week`, `pf_nog_1` y `pf_nog_n`.
- **N5 · Las barras de «Tu mes» y sus líneas** (barras de 12 px con los colores del carrusel de Deudas, `--ring-N`; solo con el PRO).
  - **Lo básico:** pinta `B ÷ ess` (0 a 100 %); la línea chica dice «Gastaste {B}» si `B > 0` (T8 A); con `B = 0`, sin línea chica (cajitas 23 A).
  - **Tus deudas:** con deudas con saldo, `Σ (paidTotal + part) ÷ debt` de las filas de `monthPayments()`; sin deudas con saldo, llena siempre que la fila sale (T7 A, T22 A). La línea chica, el estado (P7 A).
  - **Ahorro de emergencia:** lo agregado desde `L` ÷ el ahorro al mes, solo si es > 0 (la misma suma del ✓).
  - **Gastos del año:** sin barra.
  - **Total:** solo si `free > 0`: la barra pinta `G ÷ free` y debajo «Gastaste {G}» si `0 < G ≤ free` (se queda: cajitas 8 B) o «No alcanza por {G − free}» si `G > free` (`r_h_short`). Con `G = 0`, sin línea. Con `free ≤ 0`, sin barra ni línea.
  - El número va siempre en texto. Un pago de más llena la barra de deudas; no pasa de 100 %.
- **N6 · Las dos cajitas de la quincena, el plan** (con el PRO, «Por quincena» elegido, `0 < a < inc` guardado y `inc > 0`; T9 A, T10 A).
  - `a1 = mín(redondeo(a), inc)`; `a2 = inc − a1`. `e1 = ⌊ess ÷ 2⌋`, `e2 = ess − e1`; `y1 = ⌊yr ÷ 2⌋`, `y2 = yr − y1`.
  - `dA = mín(debt, redondeo(Σ peso de cada fila de `monthPayments()` que vence el 15 o antes, con `dueThisMonth`))`, haya o no deudas con saldo; `dB = debt − dA`. El peso de una fila: con deudas con saldo, la parte del plan del mes de esa deuda (campo nuevo `plan` de las filas, K5: en una fila sin pagar es `amount + part`; en una pagada, su parte de `monthSplit`), y en una deuda quitada o el pago de la bienvenida que no quedó en ninguna deuda, lo pagado (`paidTotal`), en el día de su fila. Sin deudas con saldo, cada fila pesa lo pagado (`paidTotal`).
  - El ahorro entero en la segunda. `q1 = a1 − (e1 + dA + y1)`; `q2 = a2 − (e2 + dB + y2 + fund)`. **Invariante: `q1 + q2 = free`.**
  - Pagar lo que pide el plan no mueve las cajitas si lo pagado desde el día de pago es igual al pago al mes (S1, S3). Si pagás tu última deuda con más de lo que pedía, lo de más pesa en la quincena en que vence (S4, S5).
  - Casos fijos (₡1,000,000 al mes, ₡300,000 del 1 al 15, lo básico ₡400,000, día de pago 30, pago al mes ₡50,000): S1 ₡50,000 / ₡500,000 antes y después; S3 ₡70,000 / ₡480,000 antes y después; S4 ₡50,000 / ₡500,000 → ₡20,000 / ₡500,000; S5 ₡70,000 / ₡480,000 → ₡60,000 / ₡480,000. Con la Tarjeta activa (₡1,000,000, mínimo ₡20,000, vence el 20) y una deuda quitada después de pagarle ₡300,000 el 5: ₡50,000 / ₡500,000 (sin el `mín`, −₡200,000 / ₡750,000); el pago de la bienvenida de ₡60,000 el 3: ₡50,000 / ₡500,000. Sin la Tarjeta: −₡200,000 / ₡500,000.
- **N7 · La cajita de la quincena de hoy** (R10b). `h = 1` si el día de hoy es 15 o menos; si no, 2. `I` = el 1 o el 16 del mes de hoy. `Bh`, `Qh` = Σ de los gastos con `I ≤ d ≤ hoy` y `g = b` o `q`. `eh = e1` o `e2`. `Gh = Qh + máx(0, Bh − eh)`. `qh' = qh − Gh`. La otra cajita dice su `qk` del plan. Cuenta desde `I` aunque `I < L`.
  - **Lo que se ve** (cajitas 11 A y 25 B): arriba de las dos, el rótulo «Por quincena»; las cajitas dicen **«Primera»** y **«Segunda»**, el número (la de hoy `qh'`, la otra `qk`, con signo, sin rojo) y debajo **«queda»** en las dos, siempre (sale «queda, con lo anotado»). Las dos abren la hoja de la quincena.
- **N8 · La hoja de la quincena** (13 A; cajitas 20 A y color A). Título «Por quincena». Dos cajas de papel (`--ink`) con borde fino (`--hair`), una por quincena, con su rótulo «Del 1 al 15» o «Del 16 al fin de mes» y sus filas adentro: Entra (`a1` / `a2`), Sale (`−s1` / `−s2`) y Queda; en la de hoy, entre Sale y Queda, «Lo gastado · desde el 1» (o «desde el 16») con `−Gh`, y Queda = `qh'`. Debajo de las dos, una sola vez, la misma frase que debajo de las cajitas (T20 A). Entra − Sale − Lo gastado = Queda = la cajita.
- **N9 y N10 · La frase debajo de las cajitas** (P3 1 A y 2 B, 12 A; cajitas 12 A). Una sola frase:
  1. **«Pasá {x} de la otra quincena.»** Con `Gh = 0` (nada que reste hoy), la del plan: si `q1 < 0` y `q2 ≥ −q1`, `x = −q1`; si `q2 < 0` y `q1 ≥ −q2`, `x = −q2`. Con `Gh > 0`: hasta el 15, con `q1'` y `q2` (si `q2 < 0` y `q1' ≥ −q2`, `x = −q2`; si `q1' < 0` y `q2 ≥ −q1'`, `x = −q1'`, P3 2 B); desde el 16, con `q1` y `q2` del plan.
  2. Si no sale «Pasá…»: **«Esta quincena no alcanza por {x}.»** cuando `qh ≥ 0` y `qh' < 0`, con `x = −qh'` (P3 1 A). Cuando sale «Pasá…», no sale «no alcanza» (cajitas 12 A).
  - Casos: el plan de la pregunta N2 (₡1,000,000; ₡700,000 del 1 al 15; lo básico ₡400,000; ahorro ₡200,000; `q1` ₡500,000, `q2` −₡100,000): hoy el 20 sin gastos, «Pasá ₡100,000…»; hoy el 10 con ₡450,000 de Gustitos, cajita ₡50,000 y sin frase; con ₡520,000, cajita −₡20,000 y «Esta quincena no alcanza por ₡20,000.». Caso 1 de P3 (₡300,000 del 1 al 15, sin deudas, plan ₡100,000 / ₡300,000, ₡150,000 de Gustitos): «−₡50,000» y solo «Pasá ₡50,000 de la otra quincena.». Caso 2 con ₡2,500 de Gustitos: «−₡52,500» y «Pasá ₡52,500 de la otra quincena.».
- **N11 · «Anotado: {amount}» y «¿Quitar este gasto de {amount}?»:** el monto de N1 con `money()`.

### 6q.4 · Las pantallas (con las cajitas)

1. **Tu plata con el PRO prendido**, de arriba abajo:
   - El título y la frase de arriba «Lo que te queda y tu ahorro.» (cajitas 4 A, para todos).
   - La tarjeta «Lo que te queda» (igual).
   - La pareja de cajitas blancas: «Por semana» (N2) y «Hasta tu día de pago» (los días). Los dos rótulos ocupan lo mismo (2 renglones si uno los necesita: 25 B con 2 B, como C).
   - El botón ancho «Pegar lo del banco» (si hay lo básico y salario: R13).
   - «Tu mes» (N5): las filas con barras de 12 px; debajo del total, «Qué podés mover ›» si toca (6n.7), las cajitas «Esta semana» y «Sin grupo» (N4) y la pareja de la quincena (N7) con su frase (N9).
   - El ahorro de emergencia y los gastos del año, como en 6q.8.
   - «Anotar a mano ›» (P2 A), «Presupuesto PRO · Activo ›» y «¿Cómo funciona esta pantalla?».
2. **Tu plata con el PRO apagado:** como sin el PRO, más la fila «[PRO] Anotá lo que gastás ›» con la etiqueta de 44, arriba de la ayuda.
3. **La hoja del PRO** (cajitas 14 A): etiqueta de 72, «Presupuesto PRO», **una frase** («Anotá lo que gastás y mirá cuánto te queda por semana.»), el precio en una línea gris chica sin caja («Precio en colones: por definir»), y «Activar el PRO» o «Apagar el PRO» y «Ahora no», del mismo tamaño y sin nada marcado. Salen `pp_off_2` y `pp_off_3`.
4. **La hoja de un gasto** (después de pegar, o al tocar un gasto en «Esta semana»): el comercio (con `esc()`) o el grupo como título, el monto grande, la fecha en palabras (`dateWords`), «Grupo» con los cuatro grupos en 2 × 2, del mismo ancho y alto, con más aire debajo (cajitas 17 A; tocar el marcado lo deja Sin grupo), la frase a 16 px de los botones: con grupo «Ya cuenta.» (P4 A), sin grupo «Ya cuenta, sin grupo.» (cajitas 18 A); «Quitar» y «Listo».
5. **La hoja «Esta semana»** (cajitas 16 A): el total de la semana en grande; si hay gastos sin grupo, una cajita celeste «Sin grupo · {n}»; cada gasto es una fila que se toca entera, con su «›», y abre la hoja del gasto; abajo, «Pegar lo del banco». Sin gastos: «Esta semana no anotaste nada.».
6. **La hoja «Anotar a mano»:** título «Anotar a mano», «¿Cuánto gastaste?», los grupos en 2 × 2 parejo (17 A) y «Anotar». La fecha es hoy; al tocar «Anotar» se cierra y sale «Anotado: {amount}» (T17 A). Cuando no se lee el aviso o la app no está en colones, se abre sola con el aviso arriba.
7. **La hoja «Pegar lo del banco»** (P5 A), cuando el teléfono no deja leer lo copiado: título «Pegar lo del banco», «Mantené apretado el cuadro y tocá «Pegar».», un cuadro y «Anotar» (lo pegado pasa por R2).
8. **La hoja «Por semana»** (N3). 9. **La hoja de la quincena** (N8).
10. **La hoja del ingreso con el PRO** (cajitas 19 A): con «Por quincena» anotado, una cuarta cajita «Del 1 al 15 · {a}», para que queden 2 × 2 («Cada mes» y «Día de pago» arriba, «Del 1 al 15» y «Aguinaldo» abajo), y la línea «Si te pagan por quincena, sumá las dos.» sale de la hoja cerrada. «Cambiar» suma «¿Cada cuánto te pagan?» con «Una vez al mes» y «Por quincena»; con «Por quincena», el campo «Lo que te llega del 1 al 15». Se guarda solo si 0 < monto < lo que te llega al mes.
11. **La hoja «Lo básico»:** la puerta «Anotá lo que gastás ›» (T18 A), que abre la hoja del PRO.
12. **El recorrido de Tu plata:** con el PRO y lo básico, el primer consejo usa `pp_ct_mn1_b` (cajitas 21 A: sin cambios).

Las cajitas de las hojas son celestes y sin «›» (no abren nada, 66-Q6); las de «Tu mes», de papel con `--hair`. Toda pareja de cajitas lado a lado tiene el mismo borde de arriba, el mismo alto y los números a la misma altura (regla de simetría de Wilmer, spec l. 1346; 25 B).

### 6q.5 · Los textos (P1 A: los 28; con los cambios de la tanda de cajitas)

| Clave | Español | English | De dónde |
|---|---|---|---|
| `pf_on` / `pf_off` | Activar el PRO / Apagar el PRO | Turn on PRO / Turn off PRO | PF-TXT A |
| `pf_active` | Activo | On | PF-TXT A |
| `pf_row` | Anotá lo que gastás | Log what you spend | PF-TXT A |
| `pf_tag` | PRO | PRO | PF-TXT A |
| `pf_paste` | Pegar lo del banco | Paste from your bank | PF-TXT A |
| `pf_grp` | Grupo | Group | PF-TXT A |
| `pf_g_com` · `pf_g_pas` · `pf_g_rec` · `pf_g_gus` | Comida · Pasajes o gasolina · Recibos · Gustitos | Food · Bus fares or gas · Bills · Little treats | PF-TXT A |
| `pf_nog` | Sin grupo | No group | PF-TXT A |
| `pf_a_hint` (cambia) | Ya cuenta, sin grupo. | It already counts, without a group. | cajitas 18 A |
| `pf_a_hint_g` | Ya cuenta. | It already counts. | P4 A |
| `pf_wk_h` | Esta semana | This week | PF-TXT A |
| `pf_none_wk` | Esta semana no anotaste nada. | You haven't logged anything this week. | PF-TXT A |
| `pf_q_left` | queda | left | PF-TXT A; 11 A |
| `pp_off_t` | Presupuesto PRO | PRO budget | PF-TXT A |
| `pp_off_1` | Anotá lo que gastás y mirá cuánto te queda por semana. | Log what you spend and see what's left per week. | PF-TXT A; 14 A |
| `pp_off_price` | Precio en colones: por definir | Price in colones: to be decided | PF-TXT A |
| `pp_off_no` | Ahora no | Not now | PF-TXT A |
| `pp_q_eb` | Por quincena | By paycheck | PF-TXT A |
| `pp_q1` / `pp_q2` | Del 1 al 15 / Del 16 al fin de mes | 1st to 15th / 16th to end of month | PF-TXT A (hoja de la quincena y hoja del ingreso) |
| `pp_q1s` / `pp_q2s` | Primera / Segunda | First / Second | cajitas 25 B |
| `pp_in` · `pp_out` · `pp_rest` | Entra · Sale · Queda | Comes in · Goes out · Left | PF-TXT A |
| `pp_move` | Pasá {amount} de la otra quincena. | Move {amount} from your other paycheck. | PF-TXT A |
| `pp_added` | Anotado: {amount} | Logged: {amount} | PF-TXT A |
| `pf_q_since_1` / `pf_q_since_16` | desde el 1 / desde el 16 | since the 1st / since the 16th | 8e 13 A |
| `px_wk_eb` | Por semana | Per week | P1 A |
| `pp_logged` | con lo anotado | with what you logged | P1 A |
| `pp_until` | Hasta el {payday} | Until the {payday} | P1 A |
| `pp_spent_k` | Lo gastado | Spent | P1 A |
| `pp_today` | Te queda hoy | You have left today | P1 A |
| `pp_over` | entre {n} días | over {n} days | P1 A |
| `pp_s2a_n` (cambia) | De lo básico solo cuenta lo que te pasés. | From your essentials, only what goes over counts. | cajitas 15 A |
| `pp_spent_amt` | Gastaste {amount} | You spent {amount} | P1 A; 8 B |
| `pp_rm_q` | ¿Quitar este gasto de {amount}? | Remove this {amount} expense? | P1 A |
| `pp_rm_aria` | Quitar el gasto de {amount} | Remove the {amount} expense | P1 A |
| `pp_q_ask` | ¿Cada cuánto te pagan? | How often are you paid? | P1 A; 19 A |
| `pp_q_m` | Una vez al mes | Once a month | P1 A |
| `pp_q_q` | Por quincena | Twice a month | P1 A |
| `pp_q_first` | Lo que te llega del 1 al 15 | What you get for the 1st to 15th | P1 A |
| `pp_ct_mn1_b` | Es lo que te queda del mes para lo que no está en lo básico, y cuánto es por semana con lo que anotaste. Tu ahorro de emergencia sigue aquí, más abajo. | It is what is left of the month for what is not in your essentials, and how much that is per week with what you logged. Your emergency savings are still here, further down. | P1 A; 21 A |
| `pp_add` | Anotar | Log it | P1 A |
| `pf_hand` | Anotar a mano | Log it by hand | P1 A |
| `pf_hand_q` | ¿Cuánto gastaste? | How much did you spend? | P1 A |
| `pf_noread` | No encontramos el monto en lo que pegaste. | We couldn't find the amount in what you pasted. | P1 A |
| `pf_onlycrc` | Con la app en otra moneda, por ahora no leemos avisos. | With the app in another currency, we can't read notices yet. | P1 A |
| `pf_q_short` | Esta quincena no alcanza por {amount}. | This paycheck is short by {amount}. | P3 1 A; 12 A |
| `pf_paste_hint` | Mantené apretado el cuadro y tocá «Pegar». | Press and hold the box, then tap Paste. | P5 A |

Ya en la app y se reusan: `mn_left_eb`, `mn_short`, `r_change`, `tour_done` («Listo»), `cancel`, `ct_help`, `eb_until`, `remove_short` / `wz_remove` («Quitar»), `r_h_short` («No alcanza por {amount}»), `day_eb` («Por día»), `day_round` («Redondeado»).

**Salen con la tanda de cajitas** (no entran al diccionario): `px_wk_about` (1 A), `pf_q_left_log` (11 A), `pf_week`, `pf_nog_1`, `pf_nog_n` (9 A), `pp_off_2`, `pp_off_3` (14 A), `pp_spent_sub`, `pp_x7`, `pp_s2a_b` (15 A).

### 6q.6 · Lo que se arregla sin letra (tanda de cajitas)

- El botón «+ Agregar un gasto del año» con aire a los lados: a 320 va en 2 renglones; a 390 y 440, en uno.
- La «›» con aire: ningún rótulo la toca (en inglés «16th to end of month» la rozaba).

### 6q.7 · Comprobaciones (C1–C11 del borrador)

Las comprobaciones C1 a C11 del borrador (sección 5) son la lista de la revisión de la matemática en xhigh, que hace otra sesión. Con P3 contestada, C7 suma los casos de P3 de N9 y N10. Las pruebas de quien construye van en `pruebas/v770test.py`, un archivo por regla en `pruebas/v770/`, con un modelo escrito desde este spec (`pruebas/v770/pro_ref.py`), nunca desde el JS de la app; cada una se ve fallar con la v7.66 (`ab39654`) o con un mutante.

### 6q.8 · La tanda de cajitas fuera del PRO (para todos)

- **1 A · Sin «unos».** La cajita «Por día» dice «₡1,300», sin «unos» (la hoja sigue con «Redondeado» · «unos {amount}»).
- **3 A.** Con menos de 7 días al pago y el PRO prendido, la cajita de los días va sin «hasta el {día}» (la de al lado ya lo dice).
- **4 A.** La frase de arriba de Tu plata: «Lo que te queda y tu ahorro.» / «What you have left and your savings.» (`sav_lead`).
- **5 A.** «Gastos del año» vacío: el rótulo, una línea de ejemplos «Marchamo, Riteve, clases, regalos de diciembre.» / «Car tax, inspection, school start, December gifts.» (`yearly_empty`) y el botón; sin el título «Los que llegan una vez al año» cuando está vacío.
- **7 A.** En inglés, la primera fila de «Tu mes» dice «Monthly income» (`brk_income`); el español no cambia.
- **13 A.** La fila del ahorro sin ahorro al mes: «Por apartar, lo que puedas» / «To set aside, what you can» en la línea chica (`mn_o_fund_any_s`), y la columna del monto vacía.
- **22 A.** «Ya pagué» de una compra a cuotas: debajo de «Cambiar la fecha», solo la fecha (`yp_sum_cuo` = «{date}»).
- **23 A.** «Tu mes»: las mismas filas con menos texto. Se quitan «Casa, comida, pasajes y recibos» (debajo de «Lo básico»), «Una parte cada mes» (debajo de «Gastos del año») y «al mes» debajo del monto del ahorro. La frase del ✓ sale de «Tu mes» y pasa al consejo «Tu mes» del recorrido: «Lo que te llega, menos lo que sale, es lo que te queda. El ✓ aparece solo cuando anotás el pago o lo que apartaste.» / «What comes in, minus what goes out, is what you have left. The ✓ appears only when you record the payment or what you set aside.» (`ct_mn2_b`).
- **24 A.** La sugerencia del aguinaldo no lleva la fila «A {name}» cuando da ₡0 (cierra 66-Q9).
- **25 B (con 2 B).** Las parejas de cajitas con un rótulo en 2 renglones y el de al lado en 1: la de la quincena lleva rótulos cortos («Primera», «Segunda»); las que no tienen rótulo corto (los días con «Hasta tu día de pago», «Siguiente paso» con «Entradas y salidas») van como C: los dos rótulos ocupan 2 renglones y los números quedan a la misma altura.
- **6 B.** La cajita del último paso del ahorro sigue con el monto. **2 B.** «Hasta tu día de pago» se queda. **8 B.** «Gastaste {G}» se queda debajo de «Lo que te queda» en «Tu mes».

### 6q.9 · P6 y P8 de la tanda PRO

- **a. P6 A (C1 de la revisión de la v7.65).** En «Ya pagué», con una compra a cuotas y un pago mayor que el saldo (`pr > saldo + 0,5`, cuando «Anotar el pago» no va a anotar), las dos cajitas dicen «—» y se quita «Sin intereses: todo lo que pagás baja la deuda.»; queda el aviso rojo.
- **b. P8 A (B1 de la revisión de la v7.65.1).** El sticker «Tres meses de ahorro» (y los de 1 y 2 meses), la tira de Progreso («faltan …») y «Siguiente paso» usan el mismo margen de medio céntimo: un escalón de N meses está cumplido si `S.fund.balance ≥ N × lo básico − 0,005`. Así, con ₡30,321.12 de ahorro y ₡10,107.04 de lo básico, el sticker se gana, la tira no dice «faltan ₡1» y la hoja de «Siguiente paso» dice su frase. **Cambia cuándo se gana un sticker: va a una ronda corta de Revisión aparte.**

### 6q.10 · Decisiones del que construye [70-Q] (sin pregunta; Wilmer las puede cambiar)

- **70-Q1.** La frase del ✓: con 23 A sale de «Tu mes» y va al consejo del recorrido, con o sin el PRO. La 10 A (debajo de «Lo que te queda», con el PRO) queda sin efecto: la frase ya no está en «Tu mes».
- **70-Q2.** Lo de la tanda de cajitas que no es del PRO (6q.8) y P6 y P8 valen con el PRO prendido o apagado. «PRO apagado = la v7.66 al píxel» (R14, T14) se lee como «PRO apagado = la v7.70 sin el PRO»: prender o apagar solo pone o quita las piezas del PRO.
- **70-Q3.** Hoja «Por semana» con `r < 0`: dos cajitas, «Lo gastado» y «No alcanza por · {−r}».
- **70-Q4.** Hoja «Por semana» con `d < 7`: «Lo gastado», «Te queda hoy» y una cajita ancha «Hasta el {día} · {monto} · Redondeado».
- **70-Q5.** La cuarta cajita de la hoja del ingreso sale solo con el PRO prendido y «Por quincena» anotado; con «Una vez al mes», la hoja de la v7.66.
- **70-Q6.** La puerta «Anotá lo que gastás ›» de «Lo básico» sale siempre y abre la hoja del PRO (prendido, con «Apagar el PRO»).
- **70-Q7.** La simetría de 25 vale para toda pareja de cajitas de la app: al dibujar, los rótulos de una fila de dos toman el alto del más alto. Solo cambia algo donde un rótulo va en 2 renglones y el otro en 1.
- **70-Q8.** Las cajitas «Esta semana» salen solo con algún gasto esta semana (R8); sin ninguno, a «Esta semana» se llega desde la hoja del gasto o no hace falta (se pega desde Tu plata).
- **70-Q9.** «Pegar lo del banco» lee lo copiado con `navigator.clipboard.readText`. Si el teléfono no deja, falla o no hay nada copiado, se abre la hoja de P5. Con otra moneda no se lee lo copiado: se abre «Anotar a mano» con su aviso. Lo pegado en el cuadro de P5 pasa por R2 igual. **No comprobado en iPhone** (si Safari instalada deja leer o pregunta).
- **70-Q10.** Después de pegar se abre la hoja del gasto (pantalla 4); «Listo» la cierra. No sale «Anotado» (eso es de «Anotar a mano», T17 A).
- **70-Q11.** «Lo que te llega del 1 al 15» que no cumple 0 < monto < lo que te llega al mes no se guarda: el campo se sacude y «Cambiar» sigue abierto (como las horas, 66-Q7). Elegir «Una vez al mes» y guardar apaga la quincena (el monto se queda guardado).
- **70-Q12.** «Esta semana»: los gastos del más nuevo al más viejo (el mismo día, el último anotado primero). Cada fila: el comercio o el grupo, y debajo el grupo y la fecha en palabras.
- **70-Q13.** El título de la hoja del gasto es el comercio; sin comercio (a mano), el grupo («Sin grupo» si no tiene).
- **70-Q14.** `S.pro` vive en `S` (`{on:false, g:[], q:{on:false, a:0}}` en `sample()`), no en `SH_KEYS` ni en `dataSig`. Al cargar, un `S.pro` que falta o está roto se vuelve el de `sample()`, y los gastos rotos se descartan (R14).
- **70-Q15.** Las barras de «Tu mes» van debajo del nombre de cada fila, a lo ancho de la fila, en el color de su lugar en el carrusel (`--ring-1` lo básico, `--ring-2` deudas, `--ring-3` ahorro, `--ring-4` el total).
