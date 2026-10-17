# v7.70 · Reglas exactas de la cuenta del PRO (BORRADOR, 15 oct; PRO-1 a PRO-6 contestadas, las reglas esperan su sí)

Para pegar en el spec **solo con el sí de Wilmer** (regla 1). Imita el formato de «v7.61 · Reglas exactas de la fecha quieta» (C1–C7, F1–F7): reglas numeradas, fórmula, redondeo, bordes y cómo se prueba. Cada regla dice si está **decidida** (con cita) o si es **propuesta, falta el sí de Wilmer**. Lo que no está aquí sigue como en el spec (`monthParts`, `freeCash` y la regla 10 de 6l R; `paydays`; «Pagos de este mes» de 6l S; F1–F6).

---

## 0. Respuestas de Wilmer (tarjetas del hilo de App, 15 oct)
Las preguntas de la sección 4 se llaman aquí PRO-1 a PRO-6, para no confundirlas con «P6» del spec (pago a medias) ni con «P1» del libro (la maqueta P).
- PRO-1: **A · Tu plata (la Q)** (15 oct, 06:53Z = 12:53 a. m. CR).
- PRO-2: **A · Como la Q** (15 oct, 06:57Z = 12:57 a. m. CR).
- PRO-3: **A · Solo lo que pase** (15 oct, 06:57Z = 12:57 a. m. CR). Un gasto de Comida, Pasajes o Recibos sale de lo básico, y solo cuenta lo que pase de lo básico (R5). Reemplaza la regla 1 de la página de S2a del 10 oct.
- PRO-4: **A, con un cambio** (15 oct, 07:00Z = 1:00 a. m. CR), en texto en el hilo, no en la tarjeta: «si pero que esté abajo mejor, arriba está muy atravesado». Se puede anotar a mano, como salida. La fila «Anotar a mano» va abajo, no arriba junto a «Pegar lo del banco». El lugar exacto se muestra con foto antes del código.
- PRO-5: **A · El día que pegás** (15 oct, 07:00Z = 1:00 a. m. CR).
- PRO-6: **B** (15 oct, 07:01Z = 1:01 a. m. CR): «Sí: la quincena de hoy resta lo gastado desde el 1 o desde el 16. Es más real, pero es una cuenta nueva, y va con la quincena con su propio día de pago, que quedó para después de la primera tanda.». La cuenta está en **R10b**; Wilmer la aprobó (15 oct, 07:26Z, tarjeta: «Aprobar»). Las frases van con foto.

## 1. Qué es el PRO de la beta (lo decidido)

- **Entra en la beta:** BETA-PRO, 12 oct, tarde, chat Tablero. Primero dijo «el pro y el presupuesto creo que es algo bueno de medir, quisiera aunque sea meter el presupuesto que quede listo para testers, ya el modo pro creo que puede pasar a flexibles, opiniones?». Después, ante «fuera y se mide / flexible / entra», contestó «Entra». Se mantiene el 14 oct, 6:02 p. m. CR (T057): «si quiero que puedan verlo». **Qué era «el presupuesto» en sus palabras no estaba claro:** ver la sección 2; lo contestó con PRO-1 A.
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

**Contestado: PRO-1 A** (15 oct, 06:53Z): anotar gastos en Tu plata, como la Q. Lo de abajo es lo que se le presentó.

**Mi recomendación era débil:** A, anotar gastos en Tu plata (la Q).
- Es lo que eligió viendo pantallas, durante dos días.
- Es lo único de las dos cosas que hace lo que la recomendación aceptada dice que la gente tiene que ver.
- Deja un solo número para cada cosa.

**Lo que pesa contra A:**
- Sus palabras dicen «presupuesto» tres veces, y el 12 oct separó «el presupuesto» del «modo pro».
- La página aparte ya tiene la matemática probada (512 escenarios, 0 diferencias). Eso cabe mejor en una versión que una cuenta nueva.

Como eligió A, la fila v7.70 del spec pasa a «sobre la maqueta Q y su prueba», sin «la matemática del presupuesto (6k)». Es un cambio de spec, que entra con su sí a este documento. La página aparte sigue fuera de la beta, como en la v7.57.

---

## 3. Reglas de la cuenta (R1–R17, R2b y R10b)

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
- `src`: de dónde vino. Puede ser `pegado`, `buzon`, `app`, `ejemplo` o `mano` (PRO-4 A).

Se guardan en `S.pro.g`. Lo decidido: `src` (pf2c-b A, 13 oct; `mano` por PRO-4 A, 15 oct) y los nombres de los grupos (PF-TXT A). Lo demás es **propuesta, falta el sí de Wilmer**.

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

  - Si no hay un monto que valga, no se anota nada: sale «No encontramos el monto en lo que pegaste.» (`pf_noread`) y se abre el campo «Anotar a mano» (PRO-4 A).
- **El comercio.** *Propuesta, falta el sí de Wilmer.* Es lo que sigue a « en », hasta « el » con un número, hasta un signo de puntuación con espacio o hasta el final. Se juntan los espacios, va en mayúsculas y se corta a 60. Va a pantalla siempre con `esc()` (regla 6).
- **La fecha** es el día en que se pega. *Decidido (PRO-5 A, 15 oct).*
- Nada de esto se probó con un aviso real de un banco.

**R2b · La moneda del aviso.** *Propuesta, falta el sí de Wilmer. Lo que se ve sigue a PRO-4 A.* La app deja elegir ₡, $, €, £ o MX$, y un aviso pegado se lee siempre como colones (R2). Por eso **pegar solo anota si la app está en colones**: `S.cur` vacío o «₡», la misma condición de `money()`, que usa `S.cur||'₡'`. Con otra moneda, ningún aviso se anota. La persona ve «Con la app en otra moneda, por ahora no leemos avisos.» y se abre el campo a mano (PRO-4 A). Así un aviso de ₡6,450 nunca se anota como $6,450. Los dólares están fuera de la beta (T059); leer avisos en $, € o £ queda para cuando vuelvan. Caso de prueba en la sección 5.

**R3 · De dónde sale cada grupo.** *Decidida (PRO-3 A, 15 oct, 06:57Z). La pregunta explicaba que Sin grupo resta de lo que te queda (el caso del comercio nuevo).*
- Comida, Pasajes o gasolina y Recibos salen de **lo básico** (`g = b`).
- Gustitos y Sin grupo salen de **lo que te queda** (`g = q`).
- Sin grupo resta de lo que te queda para que «por semana» nunca prometa plata que ya no está.
- Esto lo puso el que armó las opciones (PF, duda 2: «decisión mía»).

**R4 · Cuándo cuenta un gasto (el período).** *Propuesta, falta el sí de Wilmer.*
- Cuenta en este período si `L ≤ d ≤ hoy`. Es el mismo corte de «Lo que te queda»: un gasto del día de pago cuenta para el período que empieza ese día.
- Un gasto de antes de `L` no entra en ninguna cuenta, pero se queda guardado.
- Un gasto con fecha futura no cuenta hasta su día. Pegando no puede pasar; puede llegar de un archivo.
- **Excepciones:** R8 («Esta semana anotaste») cuenta desde el lunes, y R10b (la cajita de la quincena de hoy) desde el 1 o el 16. Los dos pueden contar gastos de antes de L. R4 vale para R5, R7 y R9.

**R5 · Lo gastado del período.**
- B = Σ a de los gastos del período con `g = b`.
- Q = Σ a de los gastos del período con `g = q`.
- **G = Q + máx(0, B − ess).**
- Todo es entero, así que no hay redondeo.
- Lo básico ya está restado en `free`: si se contara entero, se restaría dos veces. De lo básico solo cuenta lo que se pasa.

*Decidida (PRO-3 A, 15 oct, 06:57Z).* Reemplaza la regla 1 de la página de S2a que él eligió el 10 oct: ««Lo gastado» es solo lo que se gastó fuera de lo básico, las deudas, el ahorro y los gastos del año». La P lo había cambiado («decisión mía», P/NOTAS §4), y PRO-3 A lo confirma. El texto que lo explica, «Lo básico ya está restado: de ahí solo cuenta lo que te pasés.» (`pp_s2a_n`), espera la tarjeta de textos (4b).

**R6 · «Lo que te queda» no cambia al anotar.** *Decidida (PRO-2 A, 15 oct, 06:57Z).*
- El número grande de Tu plata, el total de «Tu mes», Hoy y el paso 3 de Armá tu plan siguen siendo `free`.
- La regla 10 sigue entera: «Te llega al mes» menos las filas es el total.
- Lo gastado se ve en R7, R8 y R9. Así está en la Q.

**R7 · «Por semana, con lo anotado» (S2a).** *Decidida la forma de la cuenta (S2, 10 oct): dividir entre los días que faltan, el tope de 7 días, «No alcanza» sin rojo y «con lo anotado». Qué entra en «lo gastado» (G): decidido con PRO-3 A (R5), que reemplaza ««Lo gastado» es solo lo que se gastó fuera de lo básico, las deudas, el ahorro y los gastos del año» de esa página. La cajita en lugar de «Por día»: decidida (PRO-2 A). Solo el paso 6 sigue como propuesta.*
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
- **La frase:** «Pasá {−q1} de la otra quincena.» sale si q1 < 0 y q2 ≥ −q1. Al revés, lo mismo. Si no alcanza en el mes, no sale («Tu mes» ya dice «No alcanza por»). Es la frase del plan: sale igual en las dos quincenas y no depende de lo anotado (R10b).
- **Cambio frente a la P:** la P sumaba `x.amount` de `monthPayments()`. Desde la v7.59 eso es solo lo que **falta** de una deuda pagada a medias, y la plata pasaba de una quincena a la otra al pagar. Con la parte del plan, pagar no mueve las cajitas.
- **Cambió por PRO-6 B:** la cajita de la quincena de hoy resta lo anotado: ver R10b. *(Antes decía: las cajitas no restan lo anotado.)* Con quincena, R7 sigue contando hasta el día de pago del mes. *Decidido por alcance:* «la quincena y la semana con su propio día de pago» quedan para después de la primera tanda (spec, «Queda para después», al día el 12 oct).

**R10b · La cajita de la quincena de hoy resta lo anotado (PRO-6 B).** *Wilmer eligió B (15 oct, 07:01Z = 1:01 a. m. CR). La letra que tocó: «Sí: la quincena de hoy resta lo gastado desde el 1 o desde el 16. Es más real, pero es una cuenta nueva, y va con la quincena con su propio día de pago, que quedó para después de la primera tanda.». Lo de abajo es la lectura literal de esa letra. **La cuenta de la cajita está aprobada** (Wilmer, 15 oct, 07:26Z = 1:26 a. m. CR, tarjeta del hilo de App: «Aprobar» a «¿Aprobás la cuenta de la cajita de la quincena de hoy en el PRO?»): qué quincena resta, desde qué día cuenta, Gh = Qh + máx(0, Bh − eh) y qh' = qh − Gh. Las frases debajo de las cajitas («Pasá…», `pf_q_short`) siguen abiertas: se deciden con foto en la tanda única.*
- **Las quincenas son del calendario,** no del día de pago. La primera va del 1 al 15 del mes de hoy, y la segunda del 16 al último día. La quincena con su propio día de pago sigue para después de la primera tanda, como dice la letra de B.
- **Cuál es la de hoy:** h = 1 si el día de hoy es 15 o menos; si no, h = 2. El inicio de la quincena de hoy, I, es el 1 del mes de hoy (h = 1) o el 16 (h = 2).
- **Solo la cajita de hoy resta.** La otra queda como el plan de R10: q1 o q2 sin cambios.
- **Lo gastado en la quincena de hoy:** son los gastos con fecha entre I y hoy, inclusive. Las fechas futuras (de un archivo) no cuentan, ni las de antes de I.
  - **Es una excepción a R4:** cuenta desde I aunque I sea antes del último día de pago L. Con día de pago 25 y hoy 28 de octubre, cuentan los gastos del 16 al 28, aunque los del 16 al 24 no entran en «Te queda hoy» (R7).
  - Bh = Σ a con `g = b`; Qh = Σ a con `g = q`.
  - **Gh = Qh + máx(0, Bh − eh).** Es la regla de PRO-3 A (R5), con la mitad de lo básico de esa quincena: eh = e1 o e2 de R10.
  - Todo es entero; no hay redondeo.
- **La cajita de hoy:** qh' = qh − Gh.
- **Qué se ve en las cajitas:**
  - La cajita de hoy: rótulo («Del 1 al 15» o «Del 16 al fin de mes»), el monto qh' con signo (como R10: «−₡X» si es negativo) y debajo «queda, con lo anotado» (`pf_q_left_log`, texto nuevo, 4b).
  - La otra cajita: como R10, con «queda» (`pf_q_left`, aprobado).
  - Sin rojo en ninguna (9b).
- **Decidido (Wilmer, 17 oct, 16:46:52Z, tanda única, pregunta 12: «12A»): la propuesta recomendada de abajo.** Pasa por Revisión como punto propio al construir el PRO. Texto de antes: **Abierto para la tanda única, con foto (ronda 6):** cómo hablan las frases cuando hay gastos anotados. La revisión de la ronda 5 mostró que «Pasá…» del plan puede contradecir la cajita de al lado: con ₡450,000 anotados el 10, la cajita dice que quedan ₡50,000 y la frase pide pasar ₡100,000 de ahí; con ₡520,000, las dos cajitas quedan negativas y la frase sigue. **Propuesta recomendada:** hasta el 15, «Pasá…» se calcula con lo que de verdad queda en la primera (q1') y la de la segunda del plan (q2), y sale solo si q1' alcanza; desde el 16, con el plan (q1, q2), como abajo. Casos que siguen raros con esa propuesta (desde el 16): la segunda quincena negativa en el plan que los gastos bajan más no trae aviso fuera de la cajita, y «Pasá…» puede pedir plata que los gastos de la primera ya se comieron. **Lo que Wilmer aprueba ahora es la cuenta de la cajita (qh' = qh − Gh); las frases se deciden viéndolas.**
- **«Pasá {x} de la otra quincena.»** (`pp_move`, aprobado) *(lectura de quien construye, ronda 5)*: sale igual que en R10, con q1 y q2 del plan, en las dos quincenas. No depende de lo anotado.
- **«Esta quincena no alcanza por {amount}.»** (`pf_q_short`, texto nuevo, 4b) *(lectura de quien construye, ronda 5)*:
  - Sale solo cuando lo anotado vuelve negativa una quincena que en el plan no lo era: qh ≥ 0 y qh' < 0, con {amount} = −qh'. Va debajo de las cajitas, sin rojo.
  - Si en el plan la quincena de hoy ya era negativa (qh < 0), la cajita muestra qh' como R10 muestra un negativo, y `pf_q_short` no sale. Lo que el plan ya decía lo dice «Pasá…», si la otra alcanza.
  - Por qué: el ahorro va entero en la segunda, así que q2 < 0 es común aunque el mes alcance. Con la regla de la ronda 4, la segunda quincena sin ningún gasto decía «no alcanza».
  - Ejemplo: llegan ₡1,000,000 (₡700,000 del 1 al 15), lo básico es ₡400,000 y el ahorro ₡200,000. Entonces q1 = ₡500,000, q2 = −₡100,000 y free = ₡400,000. Del 16 en adelante, sin gastos, se ve «Pasá ₡100,000 de la otra quincena.» y no «no alcanza».
  - Pueden salir las dos frases a la vez. Con ese plan, el 10 del mes y ₡520,000 de Gustitos anotados, q1' = −₡20,000: sale «Esta quincena no alcanza por ₡20,000.» y sigue «Pasá ₡100,000…», que es del plan.
  - «No alcanza por» (`mn_short`) es un rótulo sin monto; no sirve aquí.
- **La hoja de la quincena** (Entra / Sale / Queda, la de R10): en el bloque de la quincena de hoy va una fila más, entre Sale y Queda: «Lo gastado» (`pp_spent_k`, ya en 4b) con −Gh, y Queda dice qh'. El otro bloque, como R10.
- **Cuándo cambia la cajita de hoy:**
  - Al pegar, anotar a mano, quitar o reagrupar un gasto de la quincena de hoy (cambian Bh y Qh).
  - Al cambiar lo básico (cambia eh) o lo que te llega del 1 al 15 (cambia qh).
  - **El 16 del mes:** la cajita «Del 1 al 15» deja de ser la de hoy y vuelve a mostrar el plan (q1), sin lo gastado. Lo gastado en la primera quincena deja de verse en las cajitas; sigue en «Te queda hoy» (R7) si cae en el período. El día 1 pasa lo mismo con la segunda: empieza un mes nuevo y las dos vuelven al plan.
- **Lo que deja de cuadrar** (dicho para que Wilmer lo sepa; los números son de un ejemplo calculado a mano):
  - Las dos cajitas suman free − Gh: la de hoy resta Gh y la otra no resta nada. «Te queda hoy» (R7) es free − G. Son iguales solo si Gh = G, y eso pasa poco: cada número responde una pregunta distinta y cuenta desde otro día.
  - **Ejemplo 1** (la ventana), con día de pago 30:
    - Datos: le llegan ₡1,450,000 (₡700,000 del 1 al 15), lo básico es ₡800,000 (e1 = e2 = ₡400,000), y no hay deudas, ahorro ni gastos del año. free = ₡650,000, q1 = ₡300,000 y q2 = ₡350,000.
    - Gastos: el 2 oct, Gustitos ₡20,000; el 5 oct, Comida ₡380,000; el 17 oct, Comida ₡60,000; el 18 oct, Gustitos ₡15,000.
    - Hoy es el 20 oct: h = 2, I = 16 oct y L = 30 set.
    - R7: B = ₡440,000 y Q = ₡35,000, así que G = ₡35,000 y «Te queda hoy» = ₡615,000.
    - R10b: Bh = ₡60,000 y Qh = ₡15,000, así que Gh = ₡15,000 y q2' = ₡335,000. La cajita «Del 1 al 15» dice ₡300,000, el plan.
    - Las cajitas suman ₡635,000 y «Te queda hoy» dice ₡615,000. La diferencia, ₡20,000, son los Gustitos del 2 oct: ya no están en ninguna cajita.
  - **Ejemplo 2** (lo básico por mitades), con los mismos datos:
    - Hoy es el 10 oct, y hay un solo gasto: Comida ₡450,000 el 3 oct.
    - R10b: Bh = ₡450,000 > e1, así que Gh = ₡50,000 y q1' = ₡250,000 («te pasaste de la mitad de lo básico»).
    - R7: B = ₡450,000 < ess, así que G = 0 y «Te queda hoy» = ₡650,000.
    - Las cajitas suman ₡600,000; «Te queda hoy» dice ₡650,000.
  - **Ejemplo 3** (el día de pago a mitad de quincena), con día de pago 15 y hoy 20 oct:
    - L = 15 oct e I = 16 oct.
    - Un gasto de Gustitos del 15 oct cuenta en R7 y no en la cajita de hoy.
  - **Decidido (Wilmer, 17 oct, 16:46:52Z, tanda única, pregunta 13: «13A»): la opción 1**, con «desde el 1» / «desde el 16» («since the 1st» / «since the 16th») en la fila «Lo gastado» de la hoja. Texto de antes:
  - **Opciones para la tanda única** (Wilmer elige; mi recomendación es la primera, porque no agrega cuentas):
    1. Dejarlo así. Cada número responde lo suyo. La hoja de la quincena dice desde cuándo cuenta (la fila «Lo gastado» con «desde el 1» o «desde el 16»: texto nuevo si se elige, `pf_q_since_1` y `pf_q_since_16`).
    2. Lo básico contra lo acumulado del mes. En la segunda quincena, la parte de lo básico de Gh pasa a ser máx(0, B(1..hoy) − ess): lo que el mes entero se pasó de lo básico, con B del 1 a hoy. Como la cajita de la primera ya volvió al plan, nada se cuenta dos veces. En la primera quincena no cambia nada (el ejemplo 2 queda igual). Con el ejemplo 2 y otra Comida de ₡380,000 el 18 oct (hoy 20 oct):
       - con la regla de arriba, la cajita de hoy no resta nada de lo básico (Bh = ₡380,000 < e2);
       - con esta opción, resta ₡30,000 (₡830,000 − ₡800,000).
       Es una cuenta más.
    3. Que «Por semana» (R7) también cuente por quincena. Es la quincena con su propio día de pago, que quedó para después de la primera tanda: no entra en la v7.70.
- **Cómo se prueba** (en la sección 5): el modelo aparte calcula h, I, Bh, Qh, Gh, qh', la otra cajita, la frase «Pasá…» y la de «no alcanza» desde esta regla. La prueba compara con lo que dice la pantalla: las dos cajitas, la hoja y la frase.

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
- Los dólares salieron de la beta (T059). Pegar solo anota con la app en colones (R2b). Con la app en otra moneda no se anota ningún aviso, ni en colones ni en dólares, y se abre el campo a mano (PRO-4 A).

**R16 · Montos que no valen.** *Propuesta, falta el sí de Wilmer.*
- Un monto de 0, negativo, vacío, NaN, infinito o de 10¹² o más no se anota.
- Si llega así de un archivo, no cuenta.
- Nunca sale «₡-0» (v7.50).

**R17 · Hoy.** *Decidida (PRO-2 A, 15 oct: «Hoy siguen siendo lo del mes»).*
- Con el PRO, Hoy no cambia: «Hasta que te paguen» sigue siendo `free`.
- La P (duda 8) recomendaba lo contrario.

**Cuenta:**
- **19 reglas** (R1–R17, R2b y R10b).
- **4 decididas enteras:**
  - R3 (PRO-3 A).
  - R5, decidida por PRO-3 A; su período sale de R4, que es propuesta.
  - R6 y R17 (PRO-2 A).
- **8 en parte decididas:**
  - R1: `src` y los grupos.
  - R2: pegar, cuenta de una y la fecha (PRO-5 A); lo que se ve sin monto, por PRO-4 A.
  - R2b: lo que se ve, por PRO-4 A.
  - R7: la forma, G y la cajita; queda propuesta el paso 6.
  - R8: la línea.
  - R9: las barras en «Tu mes».
  - R10: la forma.
  - R10b: B elegida; la cuenta es lectura de quien construye.
- **7 solo propuesta:** R4 y R11 a R16.

---

## 4. Lo que decidió Wilmer (contestadas el 15 oct, tarjetas del hilo de App)

Las preguntas de esta propuesta se llaman PRO-1 a PRO-6, para no confundirlas con otras P del spec (P6, «Pago a medias») ni del libro (P1, la maqueta P).

**PRO-1 · Cuando decís «el presupuesto», ¿es la página aparte (6 grupos, pareja, 6 meses) o anotar gastos en Tu plata?**
- **Contestada: A · Anotar gastos en Tu plata, como la Q** (06:53Z = 12:53 a. m. CR).
- Así queda: la página aparte sigue fuera de la beta y queda para después.
- No elegidas: B (la página aparte en cajitas) y C (la página aparte con anotar gastos).

**PRO-2 · Después de anotar, ¿dónde ves cuánto te queda?**
- **Contestada: A · Como la Q** (06:57Z = 12:57 a. m. CR).
- «Lo que te queda», el total de «Tu mes» y Hoy siguen siendo lo del mes.
- La cajita de la izquierda pasa a «Por semana, con lo anotado»; su hoja dice «Te queda hoy», y debajo del total dice «Gastaste ₡X».
- No elegidas: B (Hoy dice «Te queda hoy») y C (el número grande pasa a «Te queda hoy»).

**PRO-3 · Un gasto de Comida, Pasajes o Recibos, ¿de qué sale?**
- **Contestada: A · De lo básico, y solo cuenta lo que te pasés** (06:57Z = 12:57 a. m. CR).
- Reemplaza la regla 1 de la página de S2a del 10 oct (era la B).
- El caso del comercio nuevo va con la pregunta: un súper que se pega por primera vez viene «Sin grupo» y resta entero de lo que te queda. Hasta que se agrupe como Comida, cuenta dos veces.

**PRO-4 · ¿Se puede anotar a mano?** (efectivo, SINPE sin aviso, un aviso que la app no lee, o la app en otra moneda: R2b)
- **Contestada: A, con un cambio** (07:00Z = 1:00 a. m. CR, en texto en el hilo, no en la tarjeta): «si pero que esté abajo mejor, arriba está muy atravesado».
- Se puede, como salida y no como camino diario. «Pegar lo del banco» sigue siendo el botón grande.
- **Abajo** va una fila chica, «Anotar a mano», que abre un campo de monto con los mismos grupos. El lugar exacto se muestra con foto antes del código.
- El mismo campo se abre solo cuando no se lee el monto o cuando la app no está en colones. Lleva `src: 'mano'`.
- Contexto que se le mostró: su objeción del 12 oct (PF2: «eso de gasto de hoy se complica, por que nadie va a tener el hábito de estarlo metiendo a diario») y la opción de pegar que eligió («El efectivo y lo que el banco no avisa, a mano.»).
- No elegida: B (solo pegar).

**PRO-5 · Un gasto pegado, ¿qué fecha lleva?**
- **Contestada: A · El día en que lo pegás** (07:00Z = 1:00 a. m. CR).
- Un aviso de antes del día de pago, pegado después, resta del período nuevo.
- No elegida: B (la fecha del aviso).

**PRO-6 · Si te pagan por quincena, ¿las cajitas restan lo anotado?**
- **Contestada: B** (07:01Z = 1:01 a. m. CR): «Sí: la quincena de hoy resta lo gastado desde el 1 o desde el 16. Es más real, pero es una cuenta nueva, y va con la quincena con su propio día de pago, que quedó para después de la primera tanda.».
- La cuenta está en R10b. Wilmer la aprobó (15 oct, 07:26Z, tarjeta: «Aprobar»); las frases siguen abiertas, con foto.
- Queda una tarjeta para la tanda única: qué hacer con lo que deja de cuadrar (R10b, tres opciones).
- No elegida: A (las cajitas son el plan).

**Propuestas sin pregunta propia:** si no dice nada, van como están.
- La semana empieza el lunes (R8).
- Qué pinta cada barra (R9).
- Quitar sin Deshacer (R11).

R10b **no** va en esa lista: es matemática nueva y necesita el sí de Wilmer, punto por punto.

### 4b. Tarjeta aparte: textos que usan estas reglas y no están aprobados

Va aparte de PRO-1 a PRO-6. PF-TXT A aprobó los 32 `pf_` y 14 de la P (tarjetas `dis-pro-textos` y `dis-pro-textos-p`). Estos no estaban en esas tarjetas, y hay que aprobarlos en español y en inglés (regla 7). Los de la P los copié de `P/NOTAS.md` §2. Los de PRO-4 y R10b son nuevos, míos.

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
| `pp_s2a_n` | R7, hoja (va: PRO-3 A) | Lo básico ya está restado: de ahí solo cuenta lo que te pasés. | Essentials are already taken out: from those, only what goes over counts. |
| `pp_spent_amt` | R9, debajo de lo básico y del total | Gastaste {amount} | You spent {amount} |
| `pp_short_amt` | R9, debajo del total | No alcanza por {amount} | Short by {amount} |
| `pp_rm` | R11 | Quitar | Remove |
| `pp_rm_q` | R11 | ¿Quitar este gasto de {amount}? | Remove this {amount} expense? |
| `pp_rm_aria` | R11, lector de pantalla | Quitar el gasto de {amount} | Remove the {amount} expense |
| `pp_q_ask` | R10, hoja del ingreso | ¿Cada cuánto te pagan? | How often are you paid? |
| `pp_q_m` | R10, hoja del ingreso | Una vez al mes | Once a month |
| `pp_q_q` | R10, hoja del ingreso | Por quincena | Twice a month |
| `pp_q_first` | R10, hoja del ingreso | Lo que te llega del 1 al 15 | What you get for the 1st to 15th |
| `pp_ct_mn1_b` | recorrido de Tu plata, primer consejo, con el PRO (va: PRO-2 A) | Es lo que te queda del mes para lo que no está en lo básico, y cuánto es por semana con lo que anotaste. Tu ahorro de emergencia sigue aquí, más abajo. | It is what is left of the month for what is not in your essentials, and how much that is per week with what you logged. Your emergency savings are still here, further down. |
| `pf_hand` (nueva) | PRO-4 A, fila de abajo | Anotar a mano | Log it by hand |
| `pf_hand_q` (nueva) | PRO-4 A, rótulo del campo | ¿Cuánto gastaste? | How much did you spend? |
| `pp_add` | PRO-4 A, botón | Anotar | Log it |
| `pf_noread` (nueva) | R2 y PRO-4 A, monto que no se lee | No encontramos el monto en lo que pegaste. | We couldn't find the amount in what you pasted. |
| `pf_onlycrc` (nueva) | R2b, app en otra moneda | Con la app en otra moneda, por ahora no leemos avisos. | With the app in another currency, we can't read notices yet. |
| `pf_q_left_log` (nueva) | R10b, cajita de la quincena de hoy | queda, con lo anotado | left, with what you logged |
| `pf_q_short` (nueva) | R10b, debajo de las cajitas | Esta quincena no alcanza por {amount}. | This paycheck is short by {amount}. |
| `pf_q_since_1` / `pf_q_since_16` (nuevas, solo si se elige la opción 1 de R10b con el «desde») | R10b, hoja, debajo de «Lo gastado» | desde el 1 / desde el 16 | since the 1st / since the 16th |

- `px_wk_eb` y `px_wk_about` vienen de la maqueta O. No están en la app (v7.61), y no encontré que se hayan aprobado.
- `pp_q_*` están en la P y siguen en la Q (`ppQField`). En la Q, `ed_q.py` solo cambia cómo se muestra el monto de `pp_q_first` (con coma de miles). No estaban en la tarjeta `dis-pro-textos-p`.
- `pp_ct_mn1_b` es de la P y sigue en la Q (`ed_p.py` reemplaza `ct_mn1_b` cuando el PRO está prendido). Va, porque PRO-2 A puso la cajita «Por semana».
- R10b usa además `pp_spent_k` («Lo gastado», arriba), `pp_move` y `pf_q_left` (aprobados).
- La hoja de R7 también usa «Lo que te queda» (`mn_left_eb`) y «No alcanza por» (`mn_short`), que ya están en la app. Usa además «Por día» (`px_day_eb`) y «Redondeado» / «Rounded» (`px_day_round`, de la maqueta O), que se aprueban con S1b en la v7.66.
- **Pregunta de la tarjeta:** «¿Aprobás estos textos?» A · Sí, todos. B · Todos menos los que anoto en la nota.

---

## 5. Cómo se prueba

- **Un modelo aparte, `pruebas/procheck.py`, con `pruebas/pro_ref.py`,** como `presupuestocheck.py` y `fechaquieta_ref.py`.
  - Lo escribe otro agente, **solo desde la sección 3 ya aprobada**, sin ver el JS (regla 12).
  - Python puro, con enteros. Reloj fijo y semilla fija; 500 escenarios al azar y unos 20 fijos sacados a mano.
- **Lo que el modelo calcula y lo que lee de la app:**
  - Calcula él mismo L, N, d, el lunes, B, Q, G, r, semana, W, las barras, a1, a2, q1 y q2 (el plan, R10), y h, I, Bh, Qh, Gh y qh' (R10b), la frase «Pasá…» y la de «no alcanza».
  - Toma de la app solo lo que ya prueban otras pruebas: las cinco partes de `monthParts()` y la parte del plan del mes de cada deuda («Cuánto va a cada deuda», que prueban `mathcheck.py` y `fechaquieta_ref.py`).
  - Compara con lo que se ve en pantalla, con tolerancia 0: la cajita de R7, su hoja, la línea, el texto de cada barra, las dos cajitas de la quincena (la de hoy contra qh', la otra contra su qk) y la hoja de la quincena.
- **Casos que tiene que cubrir:**
  - Períodos de 28, 29, 30 y 31 días; día de pago 31 en meses cortos.
  - Hoy = día de pago, el día antes, y d = 1, 6, 7 y 8.
  - Gastos el día L − 1, el día L, hoy, y hoy + 1 (este último desde un archivo).
  - B < ess, B = ess y B > ess.
  - G = free exacto (r = 0), G > free, y r justo en el borde del millar (7 × por día = 7,000 y 6,999).
  - r chico (semana 0), free ≤ 0, ess = 0 e inc = 0. Colones y otra moneda (st).
  - Semana: hoy lunes, hoy domingo, y una semana que cruza el día de pago y el cambio de mes.
  - Quincena (R10): a = 1 y a = inc − 1. Deudas que vencen el 15, el 16 y el 31 en un mes de 30. Un pago a medias que **no** mueve dA. Sin deudas con saldo. Lo básico impar (e1 ≠ e2).
  - Quincena de hoy (R10b):
    - Hoy el 1, el 15, el 16 y el último día del mes.
    - Gastos el 15 y el 16, el 1, el último día del mes anterior, mañana (desde un archivo) y antes de L con I < L (día de pago 25 y hoy 28).
    - Bh < eh, Bh = eh y Bh > eh.
    - **El plan con q2 < 0 y sin gastos** (el ejemplo de R10b: ₡1,000,000, ₡700,000, lo básico ₡400,000, ahorro ₡200,000), hoy el 20. Se espera «Pasá ₡100,000 de la otra quincena.» y **ningún** «no alcanza». Falla con la regla de la ronda 4, que decía «Esta quincena no alcanza por ₡100,000» y no decía «Pasá…».
    - **Ese plan, hoy el 10, con ₡450,000 de Gustitos** (q1' = ₡50,000). La cajita, ₡50,000. La frase depende de lo que Wilmer elija con la foto (ronda 6): con la propuesta recomendada, ningún «Pasá…» (q1' no alcanza para ₡100,000) y ningún «no alcanza».
    - **Ese plan, hoy el 10, con ₡520,000 de Gustitos** (q1' = −₡20,000). Se espera «Esta quincena no alcanza por ₡20,000.»; «Pasá…», según lo que elija Wilmer (con la recomendada, no sale).
    - **qh < 0 en el plan y gastos que lo bajan más:** la cajita dice qh' con su «−», y `pf_q_short` no sale.
    - **Lo básico impar en la segunda quincena:** lo básico ₡400,001 (e1 = ₡200,000, e2 = ₡200,001), hoy el 20, Comida ₡200,001 del 16 en adelante. Se espera Gh = 0. Con e1 en la segunda, sale Gh = 1.
    - Quitar y reagrupar un gasto de hoy, y cambiar lo básico.
    - El 16, la cajita «Del 1 al 15» vuelve al plan.
    - Los tres ejemplos de R10b, con sus números.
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
  - **Moneda (R2b):** con la app en $, €, £ o MX$, pegar «Compra por ₡6,450.00 en X» no anota nada. No aparece ningún $6,450, ni en la lista ni en R7, R8 o R9, y se abre el campo a mano (PRO-4 A) con `pf_onlycrc`. Con la app en ₡, el mismo texto anota 6450.
  - Quitar; cambiar el grupo (pasa de B a Q); cambiar el día de pago.
  - PRO apagado: Tu plata igual a la v7.66.
  - Un archivo con gastos rotos (`__proto__`, fecha mala, negativo, NaN, grupo desconocido).
- **Invariantes:**
  - q1 + q2 = free (el plan, R10); G ≥ 0 y Gh ≥ 0.
  - En pantalla, la cajita que no es la de hoy dice exactamente su qk (no cambia al pegar un gasto), y la de hoy dice qh − Gh.
  - semana × d ≤ 7 × r cuando d ≥ 7; «Hasta el» ≤ r cuando d < 7.
  - La cajita y su hoja dicen lo mismo.
  - La línea debajo del total (R9, `pp_short_amt`: «No alcanza por {G − free}») sale justo cuando la cajita de R7 dice «No alcanza por», con el mismo monto.
  - El rótulo del total, «No alcanza por» (`mn_short` en `moneyTop`), sale solo cuando free < 0. Entonces no hay ni cajita R7 ni barra del total.
  - Sin gastos en el período ni en la quincena de hoy (G = 0 y Gh = 0), nada depende de los gastos:
    - la cajita de R7 da lo mismo que con la lista vacía;
    - las dos cajitas de la quincena dicen q1 y q2 del plan, y `pf_q_short` no sale;
    - «Pasá…» es el de R10.
    Ojo: G = 0 sola no alcanza. Con lo básico por mitades puede haber G = 0 y Gh > 0 (ejemplo 2 de R10b).
  - Prender y apagar el PRO no cambia free.
- **Tiene que fallar** con cada error puesto a propósito, y se lo ve fallar antes de usarlo:
  - contar lo básico entero (la revisión de la P vio 98 de 200 distintos);
  - dividir entre los días del período en vez de los que faltan;
  - redondear al más cercano;
  - quitar el tope de 7 días;
  - empezar la semana con «los últimos 7 días» en vez del lunes;
  - la quincena con `x.amount` y un pago a medias;
  - en R7, contar un gasto de antes de L;
  - la lectura del monto de la Q (con «₡3 200» da 3);
  - anotar un aviso en colones con la app en dólares;
  - en R10b (cada uno por separado):
    - restar Bh entero;
    - usar ess en vez de eh;
    - usar G en vez de Gh;
    - cortar las quincenas en el 14 o en el 16 en vez de 15/16;
    - contar gastos futuros o del mes anterior;
    - restar también la otra quincena;
    - calcular «Pasá…» con q1' en vez de q1, o no mostrarlo en la segunda quincena (fallan los casos del plan con q2 < 0);
    - sacar `pf_q_short` con qh' < 0 aunque qh < 0 (falla el caso sin gastos);
    - usar eh = e1 también en la segunda quincena (falla el caso de lo básico impar).
- **Se suma a lo de siempre:** `seguridadtest.py` (gastos en un archivo), `campostest.py` (montos raros al pegar), y las medidas de la Q (`q-desbordes`, `q-func`) a 320, 360 y 390, de día y de noche, con las dos letras.

---

## 6. Lo que no pude comprobar, y fuentes

**No comprobado:**
- Ningún aviso real de un banco tico. La lectura del monto, el comercio y la fecha sale de dos avisos inventados de la maqueta.
- Nada en iPhone, en Safari de iOS ni en el visor de claude.ai: no corrí nada. Esto es texto.
- Si `monthPayments()` expone la parte del plan de una deuda **ya pagada** (en filas pagadas da `amount = paidR`, lo pagado). Para R10 puede hacer falta sacar la parte de `monthSplit` desde la base del mes. Eso es del código y no lo probé.
- Que la Q publicada sea igual a lo que leí en `ed_p.py`, `ed_pf.py` y `ed_q.py`. Leí los guiones, no corrí la maqueta.
- La v7.66 («Por día» y la hoja del ingreso) todavía no existe. R7 y R14 suponen que existe tal como la propone `plan-maquetas-a-app.md` 5c.
- La cajita S2a en lugar de «Por día» quedó decidida con PRO-2 A (15 oct). Antes no había tarjeta que la preguntara.
- R10b no se ha visto en pantalla: no hay maqueta de la cajita que resta ni de la frase nueva.
- Pasó por revisiones independientes en las rondas 1 a 4. La R10b nueva (ronda 4) no volvió a revisarse: falta pasarla por `revisor-entrega` (regla 12) antes de mostrársela a Wilmer. Los ejemplos de R10b los calculé a mano.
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
- **Supuse** que la Q es la referencia (PRO-1 A lo confirmó), y dejé R1–R17 lo más cerca posible de su código. Así Wilmer aprueba lo que ya vio. Donde la Q tiene un error que encontré (R9 y R10 con los pagos a medias de la v7.59), propuse corregirlo y lo dije.
- **Lo que más pesó:** la regla 10 (un solo número por cosa) y que la v7.70 es «un intento» en una versión. Por eso las recomendadas son las que menos cuentas nuevas traen.
- **Dudas:** cuántos de los «sí» de Wilmer cubren la matemática y no solo la forma. PF3 A eligió cómo se ve la quincena, no sus cuentas. Lo marqué como propuesta.
- **R10b:** leí la letra de PRO-6 B al pie: «la quincena de hoy», «desde el 1 o desde el 16». Por eso solo resta una cajita y la otra vuelve al plan, aunque así se pierde de vista lo gastado en la quincena que pasó. No elegí la lectura «las dos restan»: la versión anterior de R10b la usaba y la revisión mostró que traía una afirmación falsa (G1 + G2 ≥ G no vale con un día de pago que no es el 1). Lo que deja de cuadrar va con números y tres opciones.
- **Sesgo posible:** me incliné por lo ya construido en la Q, que ahorra trabajo; puede no ser lo que mejor le sirve a la persona (PRO-2 C se veía de una).

## Cambios por la revisión (15 oct)

1. **Grave · Sección 2 y P1.** Puse las citas enteras que apuntan a la página aparte: BETA-PRO, 12 oct (fila 48), el 14 oct a las 6:02 p. m. y a las 6:21 p. m. («como dijiste» lo leo como la recomendación de Tablero de las 6:05 p. m., que nombra `app/presupuesto.html`; Wilmer la aceptó a las 6:08). Agregué la pregunta de pago de T060. Quité «Él no habló de `presupuesto.html`» y lo de P1: el libro dice «Ni A tal cual ni B tal cual: rediseño», y su B era la P de L32. La pregunta (hoy PRO-1) ahora pregunta en sus palabras y dice que no se resuelve sola a las 24 horas. A sigue como recomendada, marcada como débil y con lo que pesa en contra.
2. **Grave · Moneda.** Regla nueva R2b: pegar solo anota con la app en colones; con otra moneda va lo de PRO-4. Su caso está en la sección 5, y como error puesto a propósito. R15 remite a R2b.
3. **Alta · Lectura del monto.** R2 define las marcas («¢» incluida, «colón» con tilde), el número antes o después, el espacio como separador de miles y el punto final. Tiene una tabla con el resultado esperado de cada caso y lo que da hoy la Q (con «₡3 200» la Q da 3: lo comprobé en node). Los casos fijos están en la sección 5.
4. **Media · Textos.** Sección 4b: tarjeta aparte con los 21 textos sin aprobar (16 de la P y de la O, 4 nuevos de PRO-4, más `pp_add`), en español y en inglés. Agregué `pp_rm` («Quitar»), que tampoco estaba entre los 14 aprobados.
5. **Media · R7.** Ahora dice que el 10 oct se decidió la forma (días que faltan, tope de 7 días, «No alcanza», «con lo anotado»), y que qué entra en lo gastado depende de PRO-3. Cita textual de la regla 1 de esa página.
6. **Media · PRO-3 y PRO-4.** En PRO-3, la B dice «lo que elegiste el 10 oct», y se agregó el caso del comercio nuevo «Sin grupo» con cómo lo trata cada opción. En PRO-4, su objeción del 12 oct va junto a la cita de PF2c. La A queda como salida, no como camino diario.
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
2. **Media · 4b.** Agregué `pp_q_ask`, `pp_q_m`, `pp_q_q` y `pp_q_first` (verificados en `ed_p.py` l. 29 y 41, y en `ppQField`; `ed_q.py` l. 58 solo cambia el formato del monto). También `pp_ct_mn1_b`, con su texto: va solo con PRO-2 A. `px_day_round` («Redondeado» / «Rounded») se aprueba con la v7.66. La tarjeta pasa a 26 textos.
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

### Ronda 4 (15 oct)

1. **R10b rehecha** con la lectura literal de la B que tocó Wilmer:
   - Solo la cajita de la quincena de hoy resta (h, I); la otra queda como el plan.
   - Lo gastado va desde el 1 o el 16 hasta hoy. Es una excepción a R4, dicha así.
   - Gh = Qh + máx(0, Bh − eh), y la cajita de hoy dice qh' = qh − Gh. Las quincenas son del calendario, no del día de pago.
   - «Pasá…» sale solo en la primera quincena. Si la de hoy queda en negativo, va la frase nueva `pf_q_short`.
   - La cajita dice «queda, con lo anotado» (`pf_q_short` y `pf_q_left_log` van a 4b), y la hoja suma la fila «Lo gastado».
   - Cuándo cambia, incluido el 16, cuando la primera vuelve al plan.
   - «Lo que deja de cuadrar» con tres ejemplos calculados (días de pago 30 y 15) y tres opciones. Se quitó la afirmación falsa G1 + G2 ≥ G.
2. **Todo lo que dependía de las respuestas, al día:**
   - R1, R2, R2b, R3, R5, R6, R7, R15 y R17, y la cuenta de reglas (19: 4 enteras, 8 en parte, 7 propuesta).
   - La sección 2 y la sección 4 entera, como contestadas con su letra; PRO-4 A con la fila **abajo**.
   - La tarjeta 4b (tres textos nuevos de R10b) y la sección 6.
   - En la sección 0, PRO-4 lleva «en texto en el hilo, no en la tarjeta».
3. **Nombres:** P1–P6 de esta propuesta pasan a PRO-1…PRO-6 (sección 0, 2, 3, 4, 4b y «Cómo llegué aquí»). Las P del libro y de la maqueta P no cambian.
4. **Sección 5:** el modelo calcula Gh y qh' desde la regla y la prueba compara con la pantalla. La cajita que no es de hoy, contra su qk. Hay casos nuevos y siete errores puestos a propósito para R10b, que la prueba tiene que ver fallar.
5. **«Cómo llegué aquí»:** una línea sobre la lectura de R10b.

### Ronda 6 (15 oct, quien construye)
- La revisión de la ronda 5 halló que «Pasá…» del plan contradice la cajita con gastos en la primera quincena. Quedó abierto para la tanda única con foto, con la propuesta de la revisión como recomendada; lo que se aprueba ahora es la cuenta de la cajita. Los casos de la sección 5 que dependen de la frase lo dicen.

### Ronda 5 (15 oct)

1. **Grave · R10b.** «Pasá…» vuelve a ser la frase del plan de R10 (q1 y q2), en las dos quincenas. `pf_q_short` sale solo si qh ≥ 0 y qh' < 0. Si el plan ya era negativo, solo se ve el negativo. Lo marqué como lectura de quien construye, con el ejemplo de ₡1,000,000 y ahorro ₡200,000.
   - Sección 5: cuatro casos nuevos, dos de ellos fallan con la regla de la ronda 4. La mutación «Pasá en la segunda» pasa a «Pasá con q1' o sin la segunda».
   - Mutaciones nuevas: `pf_q_short` con qh < 0, y eh = e1 en la segunda, con un caso de lo básico impar (₡400,001; Bh = ₡200,001 da Gh 0 contra 1).
   - El invariante ahora pide G = 0 **y** Gh = 0, porque G = 0 sola no implica Gh = 0 (ejemplo 2).
2. **R4** remite a sus excepciones: R8, desde el lunes, y R10b, desde el 1 o el 16. La mutación del gasto de antes de L dice que es para R7.
3. **«Van como están».** R10b salió de esa lista: necesita el sí de Wilmer.
4. **R10.** La frase remite a R10b: es del plan y no depende de lo anotado.
5. **Detalles.** La coma de `src` en R1. R5 dice «decidida por PRO-3 A; su período sale de R4, que es propuesta».

