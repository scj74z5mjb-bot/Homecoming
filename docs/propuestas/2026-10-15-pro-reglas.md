# v7.70 · Reglas exactas de la cuenta del PRO (BORRADOR, 15 oct; nada aprobado)

Para pegar en el spec **solo con el sí de Wilmer** (regla 1). Imita el formato de «v7.61 · Reglas exactas de la fecha quieta» (C1–C7, F1–F7): reglas numeradas, fórmula, redondeo, bordes y cómo se prueba. Cada regla dice si está **decidida** (con cita) o si es **propuesta, falta el sí de Wilmer**. Lo que no está aquí sigue como en el spec (`monthParts`, `freeCash` y la regla 10 de 6l R; `paydays`; «Pagos de este mes» de 6l S; F1–F6).

---

## 0. Respuestas de Wilmer (tarjetas del hilo de App)
- P1: **A · Tu plata (la Q)** (15 oct, 06:53Z = 12:53 a. m. CR).
- P2: **A · Como la Q** (15 oct, 06:57Z = 12:57 a. m. CR).
- P3: **A · Solo lo que pase** (15 oct, 06:57Z = 12:57 a. m. CR): un gasto de Comida, Pasajes o Recibos sale de lo básico; solo cuenta lo que pase de lo básico (R5). Reemplaza la regla 1 de la página de S2a del 10 oct.
- P4: **A, con un cambio** (15 oct, 07:00Z = 1:00 a. m. CR, en el hilo: «si pero que esté abajo mejor, arriba está muy atravesado»): se puede anotar a mano, como salida; la fila «Anotar a mano» va abajo, no arriba junto a «Pegar lo del banco». El lugar exacto se muestra con foto antes del código.
- P5: **A · El día que pegás** (15 oct, 07:00Z = 1:00 a. m. CR).
- P6: **B · Sí, restan** (15 oct, 07:01Z = 1:01 a. m. CR): las dos cajitas de quincena restan lo anotado en cada quincena. Cambia R10: ver **R10b** (propuesta de quien construye para cumplir P6 B; falta revisión y el sí de Wilmer a la cuenta).

## 1. Qué es el PRO de la beta (lo decidido)

- **Entra en la beta:** BETA-PRO, 12 oct, tarde, chat Tablero. Primero dijo «el pro y el presupuesto creo que es algo bueno de medir, quisiera aunque sea meter el presupuesto que quede listo para testers, ya el modo pro creo que puede pasar a flexibles, opiniones?». Después, ante «fuera y se mide / flexible / entra», contestó «Entra». Se mantiene el 14 oct, 6:02 p. m. CR (T057): «si quiero que puedan verlo». **Qué es «el presupuesto» en sus palabras no está claro:** ver la sección 2.
- **Una versión, en fila, con lo justo:** T058, 14 oct, 6:08 p. m.: «ok sigamos entonces y veámos como nos da». Es el sí a la recomendación de Tablero de las 6:05 p. m.: «anotar un gasto y ver cuánto te queda». Después, T060 (6:21 p. m.): «que sea un intento siguiendo el diseño de cajitas». T062 (6:26 p. m.): si no queda bien, una versión más; si tampoco, sale de la beta (así lo leyó Tablero de su «si»).
- **Dónde está:** una fila al final de Tu plata, nada en Ajustes. PF1 C, 12 oct, 11:31 p. m. El sello es una etiqueta hecha en código: Q5 opción 1, 13 oct, 8:43 p. m.
- **Cómo llega un gasto:** se pega el aviso del banco (PF2c A, 12 oct, 11:29–11:30 p. m.). Cuenta apenas se pega (PF2a A). Cada gasto guarda de dónde vino: pegado, buzón o app (pf2c-b A, 13 oct, 1:01 a. m.).
- **Cómo se ve:** una línea, «Esta semana anotaste…», sin barra (PF2b A). Lo del PRO va dentro de «Tu mes» y el consejo sale de Tu plata (PF4 B, 12 oct, 11:27 p. m.). La página que vio decía que lo gastado y la quincena pasan a «Tu mes», «junto a las barras». La quincena va en dos cajitas (PF3 A, 11:28 p. m.), dentro de «Tu mes» (Q2 A, 13 oct, 10:43 a. m.).
- **Por semana, con lo gastado:** S2, 10 oct: «S2a · 2 con lo gastado». Los textos del PRO están aprobados: PF-TXT A, 12 oct, 11:26 p. m., «Sí, todos» (32 `pf_` y 14 de la P). Entre ellos: «Anotá lo que gastás y mirá cuánto te queda por semana.», «Tu mes en barras, grupo por grupo.» y «Si te pagan por quincena, lo de cada una.». El nombre de la fila sigue siendo «Anotá lo que gastás» (Q3 B, 13 oct).
- **No se cobra nada** en la beta ni antes del abogado (CLAUDE.md). «Activar el PRO» solo lo prende.

---

## 2. El choque: ¿la página aparte del presupuesto o anotar gastos en Tu plata?

**Lo que apunta a la página aparte (`app/presupuesto.html`, spec 6k: 6 grupos, pareja, quincenas, 6 meses):**
- **BETA-PRO, 12 oct, tarde** (`DECISIONES.md`, fila 48; en `para-el-libro.md`, tanda 3 de la tarde): «el pro y el presupuesto creo que es algo bueno de medir, quisiera aunque sea meter el presupuesto que quede listo para testers, ya el modo pro creo que puede pasar a flexibles, opiniones?». Ahí separa «el presupuesto» (lo quiere listo para testers) de «el modo pro» (que podía ir a flexibles). Después contestó «Entra», sin decir cuál de los dos.
- **14 oct, 6:02 p. m. CR** (`para-el-libro.md` de `claude/tablero`, cerca de la línea 299): «el pro incluye el presupuesto? es que si quiero que puedan verlo, o sea es algo que si me atrae para terminar de shippear el beta pero no sé si lo ponemos con agentes para que cada uno de ellos puedan dividirse la carga y así unir todo? eso podría ser la pomada canaria».
- **14 oct, 6:05 p. m. CR (00:05Z).** Tablero recomendó que el PRO entre «en fila y en una sola versión, con lo que la gente necesita ver (anotar un gasto y ver cuánto te queda), sobre el borrador `app/presupuesto.html` y su prueba de matemática». A las 6:08 p. m., Wilmer: «ok sigamos entonces y veámos como nos da» (T058).
- **14 oct, 6:21 p. m.** (cerca de la línea 308): «si pero si quiero que intentemos lo del presupuesto en una fila como dijiste, o sea, que sea un intento siguiendo el diseño de cajitas». Mi lectura: lo más probable es que «como dijiste» remita a la recomendación de las 6:05, que nombra `app/presupuesto.html`; «en fila» es la palabra de esa recomendación. A las 6:15 p. m. (00:15Z) Tablero le hizo una pregunta en 7 puntos, a la que él contesta aquí («3. si pero…»). El texto de esa pregunta no está en ningún archivo, así que no sé a qué respondía exactamente el punto 3.
- Ese mismo día, la pregunta de pago 1 de la beta pasó a «¿Pagarías algo por el presupuesto? Sí / No / Depende de cuánto» (T060).
- De ahí sale la fila v7.70 del spec: «sobre el borrador `app/presupuesto.html` y su prueba… siguiendo el diseño de cajitas (maqueta Q)… PF1 a PF4 y la matemática del presupuesto (6k)».

**Lo que apunta a anotar gastos en Tu plata (la Q):**
- La recomendación que aceptó a las 6:08 dice qué tiene que ver la gente: «anotar un gasto y ver cuánto te queda». Lo comprobé en el código: `app/presupuesto.html` **no tiene cómo anotar un gasto**. Es un plan del mes (`calc`, `quincenas`, `months`). La recomendación misma junta las dos cosas: ahí nace el choque.
- Todas las decisiones con pantalla son sobre Tu plata: PF1 C (fila al final de Tu plata, 12 oct), PF2 (cómo llega un gasto), PF3 A, PF4 B, Q1–Q9 (13 y 14 oct). La P dice: «`app/presupuesto.html` no se usó».
- T060: Tablero leyó «el diseño de cajitas» como «el lenguaje de cajitas del rediseño y la maqueta Q».
- La v7.57 sacó `presupuesto.html` de `beta-prueba` (U1). Lo comprobé: no está en `origin/beta-prueba` y sí en `origin/proto/v761`.
- Las dos quincenas cuentan distinto. En la página aparte, el salario mensual entra entero en la quincena de su día (lo que llega por quincena o por semana se parte en mitades), y el ahorro va según el día de pago. En la Q, la persona escribe lo que le llega del 1 al 15, y el ahorro va siempre en la segunda. Con las dos en la beta, la misma quincena tendría dos «Queda» (regla 10).

**Lo que no dice el libro:** P1 (12 oct) no elige entre las dos. Ahí Wilmer contestó con capturas de la P, y el libro anota: «Ni A tal cual ni B tal cual: rediseño (PF1–PF6)». La B de P1 era rehacer la P como la eligió en L32, no la página aparte.

**Qué hace falta:** que Wilmer diga qué quiso decir. Es la pregunta P1 de la sección 4. **No se resuelve sola con la regla de las 24 horas:** no es elegir una forma, es qué quiso decir él.

**Mi recomendación, débil:** A, anotar gastos en Tu plata (la Q).
- Es lo que eligió viendo pantallas, durante dos días.
- Es lo único de las dos cosas que hace lo que la recomendación aceptada dice que la gente tiene que ver.
- Deja un solo número para cada cosa.

**Lo que pesa contra A:**
- Sus palabras dicen «presupuesto» tres veces, y el 12 oct separó «el presupuesto» del «modo pro».
- La página aparte ya tiene la matemática probada (512 escenarios, 0 diferencias). Eso cabe mejor en una versión que una cuenta nueva.

Si elige A, la fila v7.70 del spec pasa a «sobre la maqueta Q y su prueba», sin «la matemática del presupuesto (6k)». La página aparte sigue fuera de la beta, como en la v7.57. Si elige B o C, las reglas R1–R17 de abajo no se usan tal cual: hay que escribir las de la página aparte en cajitas.

---

## 3. Reglas de la cuenta (R1–R17 y R2b)

**Notación.** Todo sale de lo que la app ya calcula:
- `inc`, `ess`, `debt`, `fund` y `yr` son las cinco partes de `monthParts()`, cada una en colones enteros (6l R, regla 10).
- `free` = inc − ess − debt − fund − yr. Es «Lo que te queda» de hoy (`freeCash()`).
- `L` y `N` son el último y el siguiente día de pago (`paydays()`). `hoy` es la fecha local.
- `d` = máx(1, redondeo((N − medianoche de hoy) ÷ 1 día)), como `daysToPay()` de la maqueta O: son los días que faltan. El día de pago, `d` es el período entero; el día antes, 1.
- `st` = 1000 en colones y 1 en las demás monedas, como `weekAmount()`.
- Las fechas se comparan como texto `AAAA-MM-DD`, en la hora del teléfono.

**R1 · Qué es un gasto.** *En parte decidida.*
Un gasto es `{id, d, a, k, g, m, src}`:
- `d`: la fecha, `AAAA-MM-DD`.
- `a`: el monto, un entero ≥ 1 y < 10¹².
- `k`: el grupo. Puede ser `com` (Comida), `pas` (Pasajes o gasolina), `rec` (Recibos), `gus` (Gustitos) o `''` (Sin grupo).
- `g`: de dónde sale, `b` o `q`. **Se guarda**, como en la Q (`pfTake` guarda `g: pfGB(k)`), y se escribe de nuevo cada vez que cambia `k`. Manda `k`: si al leer un gasto (de un archivo, por ejemplo) su `g` no es el que da R3 para su `k`, la cuenta usa el de R3.
- `m`: el comercio, de 0 a 60 caracteres.
- `src`: de dónde vino. Puede ser `pegado`, `buzon`, `app` o `ejemplo` (más `mano` si P4 = A).

Se guardan en `S.pro.g`. Lo decidido: `src` (pf2c-b A, 13 oct) y los nombres de los grupos (PF-TXT A). Lo demás es **propuesta, falta el sí de Wilmer**.

**R2 · Cómo entra un gasto pegado.** *En parte decidida.*
- **Cuenta apenas se pega** (PF2a A). El grupo viene marcado. La página que vio decía: «Lo abierto es el grupo: viene marcado el último de ese comercio; si no tocás, «Sin grupo»». Ese es el grupo del último gasto con el mismo comercio; si no hay ninguno, va Sin grupo.
- **El monto.** *Propuesta, falta el sí de Wilmer.* Corrige la Q: con «₡3 200», la Q anota ₡3 (lo comprobé con su expresión y con `numS` de la v7.61).
  - **Marcas de colones:** «₡», «¢», «CRC», «colon», «colón» y «colones», sin importar mayúsculas ni tilde. «¢» porque así escribe el colón mucha gente (v7.50). «Colon» y «colón» en singular solo cuentan como marca si van justo después de un número: Paseo Colón y Ciudad Colón son lugares.
  - **El número**, pegado a la marca, con espacios en medio o sin ellos. No puede empezar ni terminar pegado a otra cifra o letra, ni terminar pegado a «/», «:» o «-». Así una fecha («CRC 05/10/2026») o una hora («CRC 14:32») no se leen como monto. Puede ser de dos formas:
    - (a) de 1 a 3 cifras y después uno o más grupos de exactamente 3 cifras, separados con punto, coma, espacio o espacio duro (U+00A0);
    - (b) cifras seguidas.
    - En las dos, al final puede ir una parte decimal: punto o coma y 1 o 2 cifras.
  - **Lo que no es parte del número:** un punto o una coma que no van seguidos de una cifra (el punto final de una frase).
  - **Qué número se toma:** se recorren las marcas en el orden del texto.
    - Para cada marca, **primero el número que va después de ella**.
    - Si no tiene número después, el que va justo antes («3 200 colones»).
    - Vale el de la primera marca que tenga alguno de los dos. Así, el número de la tarjeta o la fecha que van antes de «₡» no se toman si «₡» tiene su monto después.
  - **Cómo se lee:** se quitan los espacios del número y se lee con el lector de los campos de la app (`numS`: miles y decimales como 6l M y v7.50). Después se redondea a colones enteros (`Math.round`; el .5 sube). Vale si 1 ≤ a < 10¹².
  - Sin lookbehind (regla 5): la marca y el número se buscan hacia adelante, en las dos formas.
  - **Resultados que se esperan** (casos fijos de la sección 5):

    | Texto pegado | Monto | La Q da |
    |---|---|---|
    | «Compra por ₡3 200 en SODA» | 3200 | 3 |
    | «CRC 12 500,00 en X» | 12500 | 12 |
    | «3 200 colones en X» | 3200 | nada |
    | «6450 colón en X» | 6450 | nada |
    | «Pagó ₡6.450.» | 6450 | nada (`numS("6.450.")` da 0) |
    | «¢4.500 en X» | 4500 | nada |
    | «₡6,450.00» / «₡6.450,00» | 6450 | 6450 |
    | «CRC 12500» | 12500 | 12500 |
    | «₡6,45» | 6 | 6 |
    | «Compra aprobada el 05/10/2026 CRC 6,450.00 en SODA X» | 6450 | 6450 |
    | «Tarjeta 4321 ₡6,450 en X» | 6450 | 6450 |
    | «Compra 6,450.00 CRC 05/10/2026 SODA X» | 6450 (el de después es una fecha: va el de antes) | 5 |
    | «Compra 6,450.00 CRC 14:32 en X» | 6450 (el de después es una hora) | 14 |
    | «Compra en AUTOMERCADO PASEO COLON 2 por CRC 6,450.00» | 6450 («COLON» sin número antes no es marca) | 2 |
    | «₡0» / sin marca de colones | no se anota | no se anota |

  - Si no hay un monto que valga, no se anota nada. Lo que ve la persona depende de P4.
- **El comercio.** *Propuesta, falta el sí de Wilmer.* Es lo que sigue a « en », hasta « el » con un número, hasta un signo de puntuación con espacio o hasta el final. Se juntan los espacios, va en mayúsculas y se corta a 60. Va a pantalla siempre con `esc()` (regla 6).
- **La fecha** depende de P5. Con la recomendada, es el día en que se pega.
- Nada de esto se probó con un aviso real de un banco.

**R2b · La moneda del aviso.** *Propuesta, falta el sí de Wilmer (va con P4).* La app deja elegir ₡, $, €, £ o MX$, y un aviso pegado se lee siempre como colones (R2). Por eso **pegar solo anota si la app está en colones**: `S.cur` vacío o «₡», la misma condición de `money()`, que usa `S.cur||'₡'`. Con otra moneda, ningún aviso se anota. La persona ve «Con la app en otra moneda, por ahora no leemos avisos.» y, si P4 = A, se abre el campo a mano. Así un aviso de ₡6,450 nunca se anota como $6,450. Los dólares están fuera de la beta (T059); leer avisos en $, € o £ queda para cuando vuelvan. Caso de prueba en la sección 5.

**R3 · De dónde sale cada grupo.** *Propuesta, falta el sí de Wilmer (P3).*
- Comida, Pasajes o gasolina y Recibos salen de **lo básico** (`g = b`).
- Gustitos y Sin grupo salen de **lo que te queda** (`g = q`).
- Sin grupo resta de lo que te queda para que «por semana» nunca prometa plata que ya no está.
- Esto lo puso el que armó las opciones (PF, duda 2: «decisión mía»).

**R4 · Cuándo cuenta un gasto (el período).** *Propuesta, falta el sí de Wilmer.*
- Cuenta en este período si `L ≤ d ≤ hoy`. Es el mismo corte de «Lo que te queda»: un gasto del día de pago cuenta para el período que empieza ese día.
- Un gasto de antes de `L` no entra en ninguna cuenta, pero se queda guardado.
- Un gasto con fecha futura no cuenta hasta su día. Pegando no puede pasar; puede llegar de un archivo.

**R5 · Lo gastado del período.**
- B = Σ a de los gastos del período con `g = b`.
- Q = Σ a de los gastos del período con `g = q`.
- **G = Q + máx(0, B − ess).**
- Todo es entero, así que no hay redondeo.
- Lo básico ya está restado en `free`: si se contara entero, se restaría dos veces. De lo básico solo cuenta lo que se pasa.

*Propuesta, falta el sí de Wilmer (P3).* Choca con la regla 1 de la página de S2a que él eligió el 10 oct: ««Lo gastado» es solo lo que se gastó fuera de lo básico, las deudas, el ahorro y los gastos del año». La P lo cambió («decisión mía», P/NOTAS §4). Ojo: el texto que lo explica, «Lo básico ya está restado: de ahí solo cuenta lo que te pasés.» (`pp_s2a_n`), **no** está entre los 14 de la P aprobados.

**R6 · «Lo que te queda» no cambia al anotar.** *Propuesta, falta el sí de Wilmer (P2).*
- El número grande de Tu plata, el total de «Tu mes», Hoy y el paso 3 de Armá tu plan siguen siendo `free`.
- La regla 10 sigue entera: «Te llega al mes» menos las filas es el total.
- Lo gastado se ve en R7, R8 y R9. Así está en la Q.

**R7 · «Por semana, con lo anotado» (S2a).** *Decidida la forma de la cuenta (S2, 10 oct): dividir entre los días que faltan, el tope de 7 días, «No alcanza» sin rojo y «con lo anotado». Qué entra en «lo gastado» (G) **no** está decidido: depende de P3. La página que eligió decía ««Lo gastado» es solo lo que se gastó fuera de lo básico, las deudas, el ahorro y los gastos del año», y R5 propone otra cosa. La cajita en lugar de «Por día»: propuesta (P2).*
Con el PRO prendido, la cajita de la izquierda de Tu plata dice «Por semana · unos {semana} · con lo anotado». Va en lugar de «Por día» (S1b, v7.66). A la derecha sigue «Hasta que te paguen». La cuenta:
1. Si ess ≤ 0 o free ≤ 0, no hay cajita. Es lo mismo que «Por día».
2. r = free − G. Es «Te queda hoy» en la hoja.
3. Si r < 0, la cajita dice «No alcanza por {−r}», sin rojo (`mn_short`, la frase que ya existe).
4. Si d < 7, la cajita dice «Hasta el {día de pago}» y unos ⌊r ÷ st⌋ × st.
5. Si no, por día = ⌊r ÷ d⌋ y **semana = ⌊7 × por día ÷ st⌋ × st**.
6. Si el monto da 0 con r > 0 (por ejemplo, r = ₡5,000 y d = 20), dice ₡0, como la P. *Propuesta.*

La hoja muestra, una cajita por paso: Lo que te queda (free) · Lo gastado (−G, «de lo que te queda») · Te queda hoy (r) · Por día (⌊r ÷ d⌋, «entre d días») · Por semana (semana, «por 7, redondeado»). La cajita y la hoja dicen el mismo número.

Bordes:
- Divide entre los días que **faltan**, no entre los días del período. La gratis (S1b) nunca lo hace, porque promete plata ya gastada. Esta sí puede, porque resta lo anotado.
- Con G = 0, la cuenta no da lo mismo que «Por día» × 7: los divisores son distintos. Al prender el PRO, el número cambia.
- Solo es exacta si la persona anota todo (S2a, regla 4). Por eso dice «con lo anotado».

**R8 · «Esta semana anotaste {W}».** *Decidida la línea (PF2b A, dentro de Tu mes por PF4 B). Que la semana empiece el lunes: propuesta, falta el sí de Wilmer.*
- lunes = hoy − ((día de la semana + 6) mód 7).
- W = Σ a de **todos** los gastos, de los dos grupos, con `lunes ≤ d ≤ hoy`. No se corta en el día de pago.
- Debajo, «1 sin grupo» o «{n} sin grupo», si hay gastos con k = ''.
- La línea sale solo si hay al menos un gasto esta semana. Toca y abre la lista de la semana.
- Ojo: W cuenta lo básico entero y G no. Son dos cifras de lo gastado, con períodos distintos (PF, duda 9). La línea dice «anotaste», no «gastaste de lo que te queda».
- La propuesta del lunes sale de PF, duda 3. La revisión de PF notó que la regla del lunes solo estaba escrita en las notas de PF, no en la página que vio Wilmer.

**R9 · Las barras de «Tu mes» (10b).** *Decidido que van ahí (L32 10b, 9 oct: «barras de 12 px… con los colores del carrusel de Deudas»; PF4 B). Qué pinta cada barra: propuesta, falta el sí de Wilmer (P, duda 3).*
Cada barra pinta lo que ya salió sobre lo planeado, entre 0 y 100 %:
- **Lo básico:** B ÷ ess. Debajo dice «Gastaste {B}» si B > 0.
- **Tus deudas:** lo pagado ÷ debt. Lo pagado = Σ (`paidTotal` + `part`) de las filas de `monthPayments()`. Es el mes del calendario, el mismo ✓ de «Tus deudas». La P sumaba solo las filas ya pagadas; con los pagos a medias de la v7.59 (`part`), eso deja fuera lo pagado a medias. Corregirlo es propuesta. Sin deudas con saldo, debt es lo pagado y la barra va llena.
- **Ahorro de emergencia:** Σ de lo agregado al ahorro desde L ÷ el ahorro al mes. Solo si el ahorro al mes es > 0.
- **Gastos del año:** sin barra (P, duda 4: la app no anota lo apartado cada mes).
- **Total:** G ÷ free, solo si free > 0. Debajo dice «Gastaste {G}», o «No alcanza por {G − free}» si G > free. Es el mismo caso que el paso 3 de R7.
- El número va siempre en texto: el color no dice nada solo.
- Ojo: «Gastaste {amount}» y «No alcanza por {amount}» (`pp_spent_amt`, `pp_short_amt`) no están entre los textos aprobados.

**R10 · Por quincena (dos cajitas).** *Decidida la forma (PF3 A, Q2 A) y que no hay rojo (9b). Las cuentas: propuesta, falta el sí de Wilmer. La página de PF3 se armó con las mismas cuentas de la P (`ppQuin`); él eligió la forma, no las cuentas.*
- **Cuándo sale:** solo si la persona dijo «Por quincena» y escribió lo que le llega del 1 al 15 (`S.pro.q = {on: true, a}`), y si inc > 0. Se guarda solo si 0 < a < inc.
- **Lo que entra:** a1 = mín(redondeo(a), inc); a2 = inc − a1.
- **Lo que sale, sin decimales** (la regla de mitades de 6k):
  - e1 = ⌊ess ÷ 2⌋ y e2 = ess − e1.
  - y1 = ⌊yr ÷ 2⌋ y y2 = yr − y1.
  - Las deudas, con saldo: dA = mín(debt, redondeo(Σ de la **parte del plan del mes** de cada deuda que vence el 15 o antes, `dueThisMonth`)) y dB = debt − dA. La parte del plan es la de «Cuánto va a cada deuda», desde la base del mes (F1). Sin deudas con saldo, dA = 0.
  - El ahorro va entero en la segunda.
- **Lo que queda:** s1 = e1 + dA + y1 y s2 = e2 + dB + y2 + fund. q1 = a1 − s1 y q2 = a2 − s2. **Invariante: q1 + q2 = free.**
- **La frase:** «Pasá {−q1} de la otra quincena.» sale si q1 < 0 y q2 ≥ −q1. Al revés, lo mismo. Si no alcanza en el mes, no sale («Tu mes» ya dice «No alcanza por»).
- **Cambio frente a la P:** la P sumaba `x.amount` de `monthPayments()`. Desde la v7.59 eso es solo lo que **falta** de una deuda pagada a medias, y la plata pasaba de una quincena a la otra al pagar. Con la parte del plan, pagar no mueve las cajitas.
- **Cambió por P6 B:** las cajitas sí restan lo anotado: ver R10b. *(Antes decía: las cajitas no restan lo anotado.)* Con quincena, R7 sigue contando hasta el día de pago del mes. *Decidido por alcance:* «la quincena y la semana con su propio día de pago» quedan para después de la primera tanda (spec, «Queda para después», al día el 12 oct).

**R10b · Las cajitas de quincena restan lo anotado (P6 B).** *Wilmer eligió B (15 oct, 07:01Z). La cuenta de abajo es propuesta de quien construye; falta revisión independiente y su sí.*
- **Las quincenas son del calendario:** la primera, del 1 al 15 del mes de hoy; la segunda, del 16 al último día. No dependen del día de pago (eso sigue para después de la primera tanda).
- **Lo gastado en cada quincena,** con la misma regla de P3 A (R5), pero con lo básico de esa quincena: para k = 1, 2, con los gastos del mes de hoy cuya fecha cae en la quincena k:
  - Bk = Σ a con `g = b`; Qk = Σ a con `g = q`.
  - **Gk = Qk + máx(0, Bk − ek)**, con e1 y e2 de R10 (las mitades de lo básico).
- **Cada cajita dice lo que queda de su quincena:** **qk' = qk − Gk** (qk de R10). Las dos cajitas usan la misma regla: la quincena que ya pasó muestra cómo terminó; la que viene, lo que queda. Como un gasto pegado lleva la fecha de hoy (P5 A), la quincena que viene no tiene gastos hasta que llega.
- **Negativo:** si qk' < 0, la cajita lo dice como hoy dice un negativo de R10, sin rojo (9b). La frase «Pasá {x} de la otra quincena.» de R10 se calcula con q1' y q2'.
- **Lo que deja de cuadrar (dicho para que Wilmer lo sepa):** q1' + q2' = free − (G1 + G2), y eso **no** es siempre «Te queda hoy» de R7 (free − G), por dos razones:
  - Lo básico se mira por mitades: si en la primera quincena te pasás de su mitad y en la segunda gastás menos, R10b cuenta lo que te pasaste en la primera y R5 no (para el mes no te pasaste). Ejemplo: lo básico ₡200,000 (e1 = e2 = ₡100,000), Comida ₡110,000 del 1 al 15 y nada después: G1 = ₡10,000, G2 = 0, pero G = 0. Siempre G1 + G2 ≥ G.
  - R7 cuenta desde el último día de pago y R10b desde el 1 del mes; con un día de pago que no es el 1 ni el último, los períodos no son los mismos.
  - Entonces las cajitas y «Te queda hoy» pueden decir números distintos en la misma pantalla. Opciones para la tanda única: dejarlo (cada uno dice lo suyo), o que con quincena «Por semana» también cuente por quincena.
- **Pruebas:** el modelo aparte calcula G1, G2, q1' y q2' con gastos al azar en los dos lados del 15 y del 16, con lo básico pasado y sin pasar, y comprueba q1' + q2' = free − G1 − G2 y G1 + G2 ≥ G en todos los casos.

**R11 · Quitar o cambiar un gasto.** *Propuesta, falta el sí de Wilmer (es como la Q).*
- «Quitar» pregunta antes («¿Quitar este gasto de {amount}?») y no tiene Deshacer. La D15 de 6k (deshacer al quitar una fila del presupuesto) sigue abierta; vale aquí por analogía.
- Se puede cambiar el grupo. Tocar el grupo marcado lo deja «Sin grupo». `g` se calcula otra vez y se mueven R5, R7 y R9.
- El monto y la fecha no se cambian: se quita y se pega otra vez.
- Todas las cuentas se hacen de nuevo al instante.

**R12 · Cambio de día de pago.** *Propuesta, falta el sí de Wilmer.*
- L, N y d salen del día nuevo. Los gastos no cambian de fecha.
- Cuentan los que caen en el período nuevo (R4). Un gasto puede salir o entrar del período: es lo honesto.

**R13 · Sin salario, sin lo básico o sin gastos.** *Propuesta, falta el sí de Wilmer (es como la Q).*
- **Sin lo básico (ess = 0):** Tu plata pide lo básico como hoy (6l R). Del PRO solo queda su fila al final: ni cajita, ni barras, ni la línea de la semana, ni la quincena.
- **Sin salario (inc = 0):** no hay quincena. free ≤ 0, así que no hay cajita R7.
- **Sin gastos:** G = 0. R7 da su cuenta, las barras de lo básico y del total van vacías y no hay línea de la semana.

**R14 · PRO apagado, datos de ejemplo, borrar todo y archivos.** *Propuesta, falta el sí de Wilmer.*
- **Con el PRO apagado,** Tu plata es la de la v7.66, igual al píxel. Los gastos se quedan guardados y vuelven al prenderlo.
- «Borrar todo» y cargar datos de ejemplo borran `S.pro`.
- **La copia en archivo** (U3, v7.62) lleva `S.pro`. Al leerla, `okFile` revisa cada gasto contra R1. Uno roto no cuenta (`__proto__`, fecha rota, monto negativo, NaN o infinito, grupo desconocido), pero tampoco tumba la restauración (regla 6, `seguridadtest`).
- `S.pro` no va en el respaldo cifrado. Está apagado en la beta (T056).

**R15 · Redondeo y moneda.** *Propuesta, falta el sí de Wilmer.*
- Cada gasto entra en unidades enteras. Las sumas son de enteros. R7 va hacia abajo (`⌊ ⌋`) y R10 usa la regla de mitades.
- **Corrección a lo que me pidieron:** la app **no** muestra céntimos en dólares. `money()` redondea a la unidad (`Math.round(n).toLocaleString('en-US')`). En dólares, un gasto queda en dólares enteros: «3.75» guarda $4 y «0.40» no se anota (P/NOTAS §10).
- Los dólares salieron de la beta (T059). Pegar solo anota con la app en colones (R2b). Con la app en otra moneda no se anota ningún aviso, ni en colones ni en dólares. Qué ve la persona depende de P4.

**R16 · Montos que no valen.** *Propuesta, falta el sí de Wilmer.*
- Un monto de 0, negativo, vacío, NaN, infinito o de 10¹² o más no se anota.
- Si llega así de un archivo, no cuenta.
- Nunca sale «₡-0» (v7.50).

**R17 · Hoy.** *Propuesta, falta el sí de Wilmer (P2).*
- Con el PRO, Hoy no cambia: «Hasta que te paguen» sigue siendo `free`.
- La P (duda 8) recomendaba lo contrario.

**Cuenta:**
- **18 reglas** (R1–R17 y R2b).
- **Decididas enteras: ninguna.**
- **6 en parte decididas:** R1, R2, R7, R8, R9 y R10. En R7 está decidida la forma de la cuenta de S2a; en R10, la forma y, por alcance, que no se cuenta hasta la quincena.
- **12 solo propuesta:** R2b, R3, R4, R5, R6 y R11 a R17.

---

## 4. Lo que falta que decida Wilmer (máximo 6, de más a menos importante)

**La regla de las 24 horas:** si una tarjeta pasa 24 horas sin respuesta, va la recomendada y se le avisa (T059). Vale para P2 a P6, **no para P1**: P1 pregunta qué quiso decir él, y eso no se puede suponer.

**P1 · Cuando decís «el presupuesto», ¿es la página aparte (6 grupos, pareja, 6 meses) o anotar gastos en Tu plata?** (sección 2)
- **A (recomendada, débil) · Anotar gastos en Tu plata, como la Q.** Es lo que elegiste viendo pantallas (PF1–PF4, Q1–Q9), y es lo único que hace «anotar un gasto y ver cuánto te queda». La página aparte sigue fuera de la beta y queda para después. Hay un solo «lo que te queda».
- B · La página aparte del presupuesto, en cajitas. Su matemática ya está probada (512 escenarios). Pero no anota gastos, tiene otra cuenta de quincena (dos «Queda» que no cuadran) y se deja de lado lo que elegiste en la Q.
- C · La página aparte en cajitas, y anotar gastos dentro de ella. Hace las dos cosas, pero no cabe en una versión: es la página entera más toda la cuenta nueva.

**P2 · Después de anotar, ¿dónde ves cuánto te queda?**
- **A (recomendada) · Como la Q.**
  - «Lo que te queda», el total de «Tu mes» y Hoy siguen siendo lo del mes.
  - La cajita de la izquierda pasa a «Por semana, con lo anotado», y su hoja dice «Te queda hoy». Debajo del total, «Gastaste ₡X».
  - Cada cosa tiene un solo número, y «Te llega al mes» menos las filas sigue dando lo que te queda. «Te queda hoy» se ve solo al tocar.
- B · Lo de A, y además Hoy dice «Te queda hoy» con el PRO (la P recomendaba esto). Se ve más rápido, pero Hoy y el total de «Tu mes» dicen números distintos.
- C · El número grande de Tu plata pasa a ser «Te queda hoy». Se ve de una, pero «Te llega al mes» menos las filas ya no da el número de arriba: deja de cuadrar con Hoy y con el total.

**P3 · Un gasto de Comida, Pasajes o Recibos, ¿de qué sale?**
- **A (recomendada) · De lo básico, y solo cuenta lo que te pasés** (R5). Nunca resta dos veces, y si te pasás de lo básico, «por semana» lo muestra.
- B · **Lo que elegiste el 10 oct:** la página de S2a decía «"Lo gastado" es solo lo que se gastó fuera de lo básico, las deudas, el ahorro y los gastos del año». Es más simple. Pero si te pasás de lo básico, «por semana» promete plata que ya no está.
- **El caso del comercio nuevo, igual en A y en B.** Un súper que pegás por primera vez viene «Sin grupo», y Sin grupo resta entero de lo que te queda (R3). Hasta que lo agrupes como Comida, ese gasto cuenta dos veces: ya está dentro de lo básico y además en lo gastado. «Por semana» baja de más; no promete de más.
  - Al agruparlo, con A deja de contar, salvo lo que pase de lo básico. Con B deja de contar del todo.
  - La otra salida, que Sin grupo no cuente hasta agruparlo, choca con lo aprobado: PF2a A y el texto «Ya cuenta. Si no elegís un grupo, queda sin grupo.». Por eso no va como opción.

**P4 · ¿Se puede anotar a mano? (efectivo, SINPE sin aviso, un aviso que la app no lee, o la app en otra moneda: R2b)**
- **Lo que dijiste:**
  - El 12 oct (PF2): «eso de gasto de hoy se complica, por que nadie va a tener el hábito de estarlo metiendo a diario».
  - En la misma tanda elegiste pegar (PF2c A). La opción decía «El efectivo y lo que el banco no avisa, a mano.».
  - La Q quitó el campo en todas las variantes («Gasto de hoy» sale).
- **A (recomendada) · Sí, como salida, no como camino diario.** «Pegar lo del banco» sigue siendo el botón grande. Al lado, una fila chica, «Anotar a mano», abre un campo de monto con los mismos grupos. El mismo campo se abre solo cuando no se lee el monto o la app no está en colones. Lleva `src: 'mano'`. Lo de efectivo también cuenta.
- B · No, solo pegar. Cuando no se lee, la app lo dice (texto nuevo) y no anota nada. El efectivo y el SINPE sin aviso no están, y «por semana» da de más.

**P5 · Un gasto pegado, ¿qué fecha lleva?**
- **A (recomendada para la beta) · El día en que lo pegás** (como la Q). Simple, y no depende del formato de cada banco. Un aviso de antes del día de pago, pegado después, resta del período nuevo.
- B · La fecha del aviso, si se lee bien y no es futura; si no, hoy. Es más exacta cerca del día de pago. Pero nadie probó avisos reales: uno que no se lea bien puede caer en otro período.

**P6 · Si te pagan por quincena, ¿las dos cajitas restan lo anotado?**
- **A (recomendada) · No, son el plan** («Si te pagan por quincena, lo de cada una.», como la Q). Cuadran con «Tu mes»: q1 + q2 = lo que te queda. Lo gastado se ve en «Por semana».
- B · Sí: la quincena de hoy resta lo gastado desde el 1 o desde el 16. Es más real, pero es una cuenta nueva, y va con la quincena con su propio día de pago, que quedó para después de la primera tanda.

**Propuestas sin pregunta propia:** si no dice nada, van como están.
- La semana empieza el lunes (R8).
- Qué pinta cada barra (R9).
- Quitar sin Deshacer (R11).
- Con el PRO, la cajita «Por semana» va en lugar de «Por día» (R7; está dentro de P2 A).

### 4b. Tarjeta aparte: textos que usan estas reglas y no están aprobados

No cuenta dentro de las 6. PF-TXT A aprobó los 32 `pf_` y 14 de la P (tarjetas `dis-pro-textos` y `dis-pro-textos-p`). Estos no estaban en esas tarjetas, y hay que aprobarlos en español y en inglés (regla 7). Los de la P los copié de `P/NOTAS.md` §2. Los de P4 son nuevos, míos.

| Clave | Dónde | Español | Inglés |
|---|---|---|---|
| `px_wk_eb` | R7, cajita | Por semana | Per week |
| `px_wk_about` | R7, cajita | unos {amount} | about {amount} |
| `pp_logged` | R7, cajita | con lo anotado | with what you logged |
| `pp_until` | R7, cajita con menos de 7 días | Hasta el {payday} | Until the {payday} |
| `pp_spent_k` | R7, hoja | Lo gastado | Spent |
| `pp_spent_sub` | R7, hoja | de lo que te queda | from what's left |
| `pp_today` | R7, hoja | Te queda hoy | You have left today |
| `pp_over` | R7, hoja | entre {n} días | over {n} days |
| `pp_x7` | R7, hoja | por 7, redondeado | times 7, rounded |
| `pp_s2a_b` | R7, hoja | Lo que te queda en el mes, menos lo gastado, repartido hasta que te paguen. | What you have left this month, minus what you spent, spread until payday. |
| `pp_s2a_n` | R7, hoja (solo con P3 A) | Lo básico ya está restado: de ahí solo cuenta lo que te pasés. | Essentials are already taken out: from those, only what goes over counts. |
| `pp_spent_amt` | R9, debajo de lo básico y del total | Gastaste {amount} | You spent {amount} |
| `pp_short_amt` | R9, debajo del total | No alcanza por {amount} | Short by {amount} |
| `pp_rm` | R11 | Quitar | Remove |
| `pp_rm_q` | R11 | ¿Quitar este gasto de {amount}? | Remove this {amount} expense? |
| `pp_rm_aria` | R11, lector de pantalla | Quitar el gasto de {amount} | Remove the {amount} expense |
| `pp_q_ask` | R10, hoja del ingreso | ¿Cada cuánto te pagan? | How often are you paid? |
| `pp_q_m` | R10, hoja del ingreso | Una vez al mes | Once a month |
| `pp_q_q` | R10, hoja del ingreso | Por quincena | Twice a month |
| `pp_q_first` | R10, hoja del ingreso | Lo que te llega del 1 al 15 | What you get for the 1st to 15th |
| `pp_ct_mn1_b` | recorrido de Tu plata, primer consejo, con el PRO (va solo con P2 A, porque nombra «por semana») | Es lo que te queda del mes para lo que no está en lo básico, y cuánto es por semana con lo que anotaste. Tu ahorro de emergencia sigue aquí, más abajo. | It is what is left of the month for what is not in your essentials, and how much that is per week with what you logged. Your emergency savings are still here, further down. |
| `pf_hand` (nueva) | P4 A | Anotar a mano | Log it by hand |
| `pf_hand_q` (nueva) | P4 A, rótulo del campo | ¿Cuánto gastaste? | How much did you spend? |
| `pp_add` | P4 A, botón | Anotar | Log it |
| `pf_noread` (nueva) | P4 A y B, monto que no se lee | No encontramos el monto en lo que pegaste. | We couldn't find the amount in what you pasted. |
| `pf_onlycrc` (nueva) | R2b, app en otra moneda | Con la app en otra moneda, por ahora no leemos avisos. | With the app in another currency, we can't read notices yet. |

- `px_wk_eb` y `px_wk_about` vienen de la maqueta O. No están en la app (v7.61), y no encontré que se hayan aprobado.
- `pp_q_*` están en la P y siguen en la Q (`ppQField`). En la Q, `ed_q.py` solo cambia cómo se muestra el monto de `pp_q_first` (con coma de miles). No estaban en la tarjeta `dis-pro-textos-p`.
- `pp_ct_mn1_b` es de la P y sigue en la Q (`ed_p.py` reemplaza `ct_mn1_b` cuando el PRO está prendido). Va si P2 sale A. Si la cajita sigue diciendo «Por día» (P2 B o C sin el cambio de cajita), no va.
- La hoja de R7 también usa «Lo que te queda» (`mn_left_eb`) y «No alcanza por» (`mn_short`), que ya están en la app. Usa además «Por día» (`px_day_eb`) y «Redondeado» / «Rounded» (`px_day_round`, de la maqueta O), que se aprueban con S1b en la v7.66.
- Con P4 B, en vez de `pf_hand`, `pf_hand_q` y `pp_add`, solo hace falta `pf_noread` (y `pf_onlycrc`).
- **Pregunta de la tarjeta:** «¿Aprobás estos textos?» A · Sí, todos. B · Todos menos los que anoto en la nota.

---

## 5. Cómo se prueba

- **Un modelo aparte, `pruebas/procheck.py`, con `pruebas/pro_ref.py`,** como `presupuestocheck.py` y `fechaquieta_ref.py`.
  - Lo escribe otro agente, **solo desde la sección 3 ya aprobada**, sin ver el JS (regla 12).
  - Python puro, con enteros. Reloj fijo y semilla fija; 500 escenarios al azar y unos 20 fijos sacados a mano.
- **Lo que el modelo calcula y lo que lee de la app:**
  - Calcula él mismo L, N, d, el lunes, B, Q, G, r, semana, W, las barras, a1, a2, q1, q2 y la frase de la quincena.
  - Toma de la app solo lo que ya prueban otras pruebas: las cinco partes de `monthParts()` y la parte del plan del mes de cada deuda («Cuánto va a cada deuda», que prueban `mathcheck.py` y `fechaquieta_ref.py`).
  - Compara con lo que se ve en pantalla (la cajita, su hoja, la línea, el texto de cada barra y las dos cajitas de la quincena), con tolerancia 0.
- **Casos que tiene que cubrir:**
  - Períodos de 28, 29, 30 y 31 días; día de pago 31 en meses cortos.
  - Hoy = día de pago, el día antes, y d = 1, 6, 7 y 8.
  - Gastos el día L − 1, el día L, hoy, y hoy + 1 (este último desde un archivo).
  - B < ess, B = ess y B > ess.
  - G = free exacto (r = 0), G > free, y r justo en el borde del millar (7 × por día = 7,000 y 6,999).
  - r chico (semana 0), free ≤ 0, ess = 0 e inc = 0. Colones y otra moneda (st).
  - Semana: hoy lunes, hoy domingo, y una semana que cruza el día de pago y el cambio de mes.
  - Quincena: a = 1 y a = inc − 1. Deudas que vencen el 15, el 16 y el 31 en un mes de 30. Un pago a medias que **no** mueve dA. Sin deudas con saldo. q1 < 0 con la otra quincena que alcanza y que no alcanza.
  - **Pegar (R2), con el monto que tiene que salir:**

    | Texto pegado | Monto |
    |---|---|
    | «Compra por ₡3 200 en SODA» | 3200 |
    | «CRC 12 500,00 en X» | 12500 |
    | «3 200 colones en X» | 3200 |
    | «6450 colón en X» | 6450 |
    | «Pagó ₡6.450.» | 6450 |
    | «¢4.500 en X» | 4500 |
    | «₡6,450.00» y «₡6.450,00» | 6450 |
    | «CRC 12500» | 12500 |
    | «₡6,45» | 6 |
    | «₡1,500 en A, saldo ₡90,000» | 1500 (el primero) |
    | «Compra aprobada el 05/10/2026 CRC 6,450.00 en SODA X» | 6450 |
    | «Tarjeta 4321 ₡6,450 en X» | 6450 (no 4321) |
    | «Compra 6,450.00 CRC 05/10/2026 SODA X» | 6450 |
    | «Compra 6,450.00 CRC 14:32 en X» | 6450 |
    | «Compra en AUTOMERCADO PASEO COLON 2 por CRC 6,450.00» | 6450 |
    | «Pagó 3 200 colones, saldo ₡90,000» | 3200 (la primera marca no tiene número después: toma el de antes) |
    | «₡0», sin marca de colones, «$12.50» | no se anota |
    | un monto de 10¹² o más | no se anota |

    Además: un comercio con HTML (`esc`) y el grupo que se recuerda por comercio.
  - **Moneda (R2b):** con la app en $, €, £ o MX$, pegar «Compra por ₡6,450.00 en X» no anota nada. No aparece ningún $6,450, ni en la lista ni en R7, R8 o R9, y sale lo de P4. Con la app en ₡, el mismo texto anota 6450.
  - Quitar; cambiar el grupo (pasa de B a Q); cambiar el día de pago.
  - PRO apagado: Tu plata igual a la v7.66.
  - Un archivo con gastos rotos (`__proto__`, fecha mala, negativo, NaN, grupo desconocido).
- **Invariantes:**
  - q1 + q2 = free; G ≥ 0.
  - semana × d ≤ 7 × r cuando d ≥ 7; «Hasta el» ≤ r cuando d < 7.
  - La cajita y su hoja dicen lo mismo.
  - La línea debajo del total (R9, `pp_short_amt`: «No alcanza por {G − free}») sale justo cuando la cajita de R7 dice «No alcanza por», con el mismo monto.
  - El rótulo del total, «No alcanza por» (`mn_short` en `moneyTop`), sale solo cuando free < 0. Entonces no hay ni cajita R7 ni barra del total.
  - Con G = 0, nada depende de los gastos.
  - Prender y apagar el PRO no cambia free.
- **Tiene que fallar** con cada error puesto a propósito, y se lo ve fallar antes de usarlo:
  - contar lo básico entero (la revisión de la P vio 98 de 200 distintos);
  - dividir entre los días del período en vez de los que faltan;
  - redondear al más cercano;
  - quitar el tope de 7 días;
  - empezar la semana con «los últimos 7 días» en vez del lunes;
  - la quincena con `x.amount` y un pago a medias;
  - contar un gasto de antes de L;
  - la lectura del monto de la Q (con «₡3 200» da 3);
  - anotar un aviso en colones con la app en dólares.
- **Se suma a lo de siempre:** `seguridadtest.py` (gastos en un archivo), `campostest.py` (montos raros al pegar), y las medidas de la Q (`q-desbordes`, `q-func`) a 320, 360 y 390, de día y de noche, con las dos letras.

---

## 6. Lo que no pude comprobar, y fuentes

**No comprobado:**
- Ningún aviso real de un banco tico. La lectura del monto, el comercio y la fecha sale de dos avisos inventados de la maqueta.
- Nada en iPhone, en Safari de iOS ni en el visor de claude.ai: no corrí nada. Esto es texto.
- Si `monthPayments()` expone la parte del plan de una deuda **ya pagada** (en filas pagadas da `amount = paidR`, lo pagado). Para R10 puede hacer falta sacar la parte de `monthSplit` desde la base del mes. Eso es del código y no lo probé.
- Que la Q publicada sea igual a lo que leí en `ed_p.py`, `ed_pf.py` y `ed_q.py`. Leí los guiones, no corrí la maqueta.
- La v7.66 («Por día» y la hoja del ingreso) todavía no existe. R7 y R14 suponen que existe tal como la propone `plan-maquetas-a-app.md` 5c.
- Que Wilmer haya visto la cajita S2a de la Q y no haya objetado no es un sí: no hay tarjeta que la pregunte.
- La primera versión pasó por una revisión independiente, que pidió el coordinador. Esta versión, con sus arreglos, no volvió a revisarse: falta pasarla por `revisor-entrega` (regla 12) antes de mostrársela a Wilmer.
- Los resultados de la tabla de R2 los saqué a mano desde la regla. Lo que da la Q sí lo comprobé, corriendo su expresión y el `numS` de la v7.61 en node.

**Fuentes leídas** (todas del repo, rama y ruta):
- `docs/HOMECOMING-v7-SPEC.md` (esta rama): 6k; 6e9 B; 6l R y «La cuenta cuadra siempre»; «v7.61 · Reglas exactas de la fecha quieta»; «Orden de construcción», fila v7.70; «Queda para después de la primera tanda».
- `origin/claude/investigacion-finerd`:
  - `docs/DECISIONES.md`: BETA, BETA-PRO, P1, PF1–PF6, PF-TXT, Q1–Q9, S1, S2, O2, O10, L32.
  - `maquetas/P/NOTAS.md` y `P/pub/guiones/ed_p.py`: las funciones `pp*`.
  - `2026-10-12/pro-opciones/NOTAS.md`, `brief.md`, `build.py`, `REVISION.md`, `tarjetas.json` y `guiones/ed_pf.py`: las funciones `pf*`.
  - `2026-10-13/Q/NOTAS.md`, `Q-brief.md`, `REVISION.md` y `guiones/ed_q.py`.
  - `2026-10-09/por-semana/build.py`: las cuatro reglas de S2a.
  - `2026-10-12/plan-maquetas-a-app.md` §5c: S1b.
  - `maquetas/O/index.html.patch`: `daysToPay` y `dayAmount`.
- `origin/claude/tablero`: `docs/avisos.md` (T056–T062) y `docs/tablero/para-el-libro.md` (líneas 298–311: 14 oct, 6:02, 6:08 y 6:21 p. m.).
- `/mnt/project-files/tablero/llegar-al-30-2026-10-14.md`: fila 3.
- Código:
  - `origin/proto/v761:app/index.html` (sin la línea `WEBP`): `monthParts`, `freeCash`, `paydays`, `weekAmount`, `monthPayments`, `money`, `numS`, `SH_KEYS`, `okFile`.
  - `app/presupuesto.html`: `fromApp`, `calc`, `quincenas`, `months`, `halves`.
  - `origin/proto/v761:pruebas/fechaquieta_ref.py` y `pruebas/presupuestocheck.py`, como molde.

**Skills (regla 11):** no usé ninguno. Es texto del spec en Markdown, no una página, un gráfico ni un documento de Docs. `artifact-design` y `dataviz` no aplicaban. Ningún otro de la lista habla de reglas de producto ni de matemática.

## Cómo llegué aquí
- **Supuse** que la Q es la referencia (si P1 sale B o C, esto cambia), y dejé R1–R17 lo más cerca posible de su código. Así Wilmer aprueba lo que ya vio. Donde la Q tiene un error que encontré (R9 y R10 con los pagos a medias de la v7.59), propuse corregirlo y lo dije.
- **Lo que más pesó:** la regla 10 (un solo número por cosa) y que la v7.70 es «un intento» en una versión. Por eso las recomendadas son las que menos cuentas nuevas traen.
- **Dudas:** cuántos de los «sí» de Wilmer cubren la matemática y no solo la forma. PF3 A eligió cómo se ve la quincena, no sus cuentas. Lo marqué como propuesta.
- **Sesgo posible:** me incliné por lo ya construido en la Q, que ahorra trabajo; puede no ser lo que mejor le sirve a la persona (P2 C se ve de una).

## Cambios por la revisión (15 oct)

1. **Grave · Sección 2 y P1.** Puse las citas enteras que apuntan a la página aparte: BETA-PRO, 12 oct (fila 48), el 14 oct a las 6:02 p. m. y a las 6:21 p. m. («como dijiste» lo leo como la recomendación de Tablero de las 6:05 p. m., que nombra `app/presupuesto.html`; Wilmer la aceptó a las 6:08). Agregué la pregunta de pago de T060. Quité «Él no habló de `presupuesto.html`» y lo de P1: el libro dice «Ni A tal cual ni B tal cual: rediseño», y su B era la P de L32. P1 ahora pregunta en sus palabras y dice que no se resuelve sola a las 24 horas. A sigue como recomendada, marcada como débil y con lo que pesa en contra.
2. **Grave · Moneda.** Regla nueva R2b: pegar solo anota con la app en colones; con otra moneda va lo de P4. Su caso está en la sección 5, y como error puesto a propósito. R15 remite a R2b.
3. **Alta · Lectura del monto.** R2 define las marcas («¢» incluida, «colón» con tilde), el número antes o después, el espacio como separador de miles y el punto final. Tiene una tabla con el resultado esperado de cada caso y lo que da hoy la Q (con «₡3 200» la Q da 3: lo comprobé en node). Los casos fijos están en la sección 5.
4. **Media · Textos.** Sección 4b: tarjeta aparte con los 21 textos sin aprobar (16 de la P y de la O, 4 nuevos de P4, más `pp_add`), en español y en inglés. Agregué `pp_rm` («Quitar»), que tampoco estaba entre los 14 aprobados.
5. **Media · R7.** Ahora dice que el 10 oct se decidió la forma (días que faltan, tope de 7 días, «No alcanza», «con lo anotado»), y que qué entra en lo gastado depende de P3. Cita textual de la regla 1 de esa página.
6. **Media · P3 y P4.** En P3, la B dice «lo que elegiste el 10 oct», y se agregó el caso del comercio nuevo «Sin grupo» con cómo lo trata cada opción. En P4, su objeción del 12 oct va junto a la cita de PF2c. La A queda como salida, no como camino diario.
7. **Invariante.** Separé la línea debajo del total (R9, `pp_short_amt`), que va con la cajita de R7, del rótulo del total (`mn_short`), que sale solo con free < 0.
8. **R1 · `g`.** Se guarda, como la Q (`pfTake`). Manda `k`: si no coinciden, la cuenta usa el de R3. Ya no hay contradicción.
9. **Citas.** PF2a y PF4 B ahora citan la página que vio Wilmer (`build.py`: «Lo abierto es el grupo: viene marcado el último de ese comercio…» y «junto a las barras»). PF3 y la nota del lunes quedan sin comillas, porque no eran palabras exactas. La regla 1 de S2a va entera.
10. **Varios.**
    - `d` ahora es «desde la medianoche de hoy, redondeado», como `daysToPay()`.
    - La D15 de 6k vale «por analogía».
    - P1 y P2 van sin jerga.
    - Agregué la línea de skills.
    - La cuenta de reglas pasa a 18 (R2b), con 12 solo propuesta.

### Ronda 2 (15 oct)

1. **Alta · R2.** Primero va el número que sigue a la marca; el de antes, solo si esa marca no tiene número después, recorriendo las marcas en orden. Agregué «Compra aprobada el 05/10/2026 CRC 6,450.00 en SODA X» → 6450, «Tarjeta 4321 ₡6,450 en X» → 6450 y «Pagó 3 200 colones, saldo ₡90,000» → 3200, en R2 y en la sección 5.
2. **Media · 4b.** Agregué `pp_q_ask`, `pp_q_m`, `pp_q_q` y `pp_q_first` (verificados en `ed_p.py` l. 29 y 41, y en `ppQField`; `ed_q.py` l. 58 solo cambia el formato del monto). También `pp_ct_mn1_b`, con su texto: va solo con P2 A. `px_day_round` («Redondeado» / «Rounded») se aprueba con la v7.66. La tarjeta pasa a 26 textos.
3. **R2b.** La condición es `S.cur` vacío o «₡», como `money()`. Texto: «Con la app en otra moneda, por ahora no leemos avisos.» / «With the app in another currency, we can't read notices yet.».
4. **Sección 2.** La recomendación de Tablero fue a las 6:05 p. m. CR (00:05Z), y Wilmer contestó a las 6:08. «Como dijiste» queda como lectura mía. Dice que hubo una pregunta de Tablero a las 00:15Z cuyo texto no está en ningún archivo.
5. **Cuenta de reglas.** «la forma de la cuenta de S2a».
6. **Sección 2.** La página aparte pone el salario mensual entero en la quincena de su día (lo de quincena o semana, en mitades). BETA-PRO lleva «12 oct, tarde» (`para-el-libro.md`, tanda 3).

### Ronda 3 (15 oct)

1. **R2 (a).** El número no puede terminar pegado a «/», «:» ni «-». Así «CRC 05/10/2026» y «CRC 14:32» no son montos.
2. **R2 (b).** «Colon» y «colón» en singular solo son marca si van justo después de un número (Paseo Colón y Ciudad Colón son lugares).
3. **Casos nuevos,** en la tabla de R2 y en la sección 5, todos con 6450:
   - «Compra 6,450.00 CRC 05/10/2026 SODA X»
   - «Compra 6,450.00 CRC 14:32 en X»
   - «Compra en AUTOMERCADO PASEO COLON 2 por CRC 6,450.00»
4. **Registro de la ronda 1.** «6:08» corregido: la recomendación fue a las 6:05, y Wilmer la aceptó a las 6:08.

