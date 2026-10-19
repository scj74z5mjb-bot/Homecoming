# Borrador · spec de la v7.65 «Textos»

**Estado:** borrador para que Wilmer lo apruebe. No se construyó nada. La versión 1 está en el commit 84d6e50, la 2 en 2665af8 y la 3 en f9da18d (rama de la app). Esta es la versión 4, con los arreglos de las revisiones independientes 1, 2 y 3 (19 oct; notas al final). Falta otra revisión antes de mostrársela a Wilmer.

**Base:** la rama `proto/v764` (spec `docs/HOMECOMING-v7-SPEC.md` y `app/index.html` de esa rama). Lo que dice «hoy» es la v7.64.

**Dónde se pega:** el bloque «Texto para pegar» va después de la v7.64 (después de «Decidido por Wilmer el 17 oct (tarde)», P1 a P3) y antes de «## 7. Proceso».

**Por qué «6n» y no «6m».** La v7.63 usó 6m.1 a 6m.15 (con huecos en 6m.12 y 6m.14) y la v7.64 volvió a usar 6m.1, 6m.2, 6m.4, 6m.5, 6m.6 y 6m.13 con otro contenido. Para no chocar otra vez, la v7.65 abre su propio bloque: **6n.1 a 6n.15**.

**Códigos de este borrador.** Los códigos de los otros documentos chocan entre sí: las W del libro de Diseño no son las W1–W11 de U7 en el spec, las P del plan (P1–P43) no son las P1–P3 de la v7.64, y las Q del spec no son la maqueta Q. Aquí:
- **[65-P n]**: pregunta para Wilmer (al final, una sola tanda).
- **[65-Q n]**: decisión del que construye, sin pregunta; Wilmer la puede cambiar.
- **X n**: choque.
- **R n**: punto para la revisión de la matemática en xhigh.

**Marcas en las reglas y en los textos:**
- `clave`: clave del diccionario I18N.
- **[aprobado: fuente]**: Wilmer ya lo dijo; se cita la fecha y sus palabras.
- **[nuevo · sin aprobar]**: texto nuevo que necesita el sí de Wilmer.
- **[Revisión]**: toca la matemática o lo que se muestra de ella; va a la revisión en xhigh, aparte.
- **[aparte]**: se aparta de algo que Wilmer ya había aprobado; se dice de qué.
- **[sin fuente]**: lo propongo yo; no hay palabra de Wilmer ni del plan.
- **EN para ver**: el inglés no está aprobado. En la tanda del 17 oct: «aquí se aprueba el español, y el inglés va para que lo veas»; lo revisa Marco «una vez, al final» (T004).

## Fuentes

Leídas, por peso:
1. **Spec vigente** (`proto/v764`): la fila v7.65 del «Orden de construcción» (l. 2169), «Decidido el 17 oct» 8f 10 a 14 (l. 1369–1383), 17b (l. 1267) y lo que la v7.64 dejó «para la v7.65»: 6m.2 c y Q18 (hojas con cajitas, l. 2264 y 2416), L32 4b-a y Q12 (O1a, l. 2305 y 2410), L32 5c-c (`rem_hint`, l. 2314), L32 12b-a y 13b-c (tarrito y stickers, l. 2320 y 2323), `mn_paid_nm` en Tu mes (l. 2361), Q10 (l. 2409) y Q20 (l. 2418). También U2 reglas 6 a 8 (l. 1594–1599), 6l F (l. 815 y 1189), 6l R (R5, l. 974 y 997), D10 (l. 1076), 8e.4, 8e 11 B y la tasa «No la sé».
2. **Diseño** (rama `origin/claude/investigacion-finerd`): `plan-maquetas-a-app.md` (P25 a P33, choques C1–C32, §1.4), `LENGUAJE.md` (puntos 18, 19, 21, 24, 29, 31, 32, 33 y 34), `DECISIONES.md` (PF6, O10, W2–W5, W13, W36, O1, O4, O6, N58-5, T10, NOMBRE, ING), `Q/NOTAS.md` (nota del 13 oct, 11:27 p. m.) y los parches de las maquetas O y Q (`O/index.html.patch`, `Q/index.html.patch`).
3. **Código** `app/index.html` de la v7.64, sin la línea `const WEBP=`: el diccionario (918 claves por idioma), `shPay()`, `payInt()`, `insLeft()`, `monthPayments()`, `moneyTop()`, `savNext()`, `shFund()`, `vProgress()`, `jarState()`, `achProgText()`, `shBudget()`, `shHist()`, `debtsBlock()`, `shWhatIf()`, `capRate()`.
4. **Pruebas de la v7.64** que leen lo que cambia: `invariantes.py`, `mathcheck.py`, `modelo_ind_u2.py`, `v759test.py`, `v729test.py`, `rtest.py`, `v758test.py`, `v725test.py`, `campostest.py`.
5. **La tanda de la v7.64** (`/mnt/project-files/app/tanda764/index.html`), preguntas 10 a 14, sus pies de foto y su recuadro «SABER».
6. **Tres fotos de la tanda:** p10-A y p10-B (la hoja «Ya pagué» de un préstamo con póliza; las dos son «copia de la maqueta Q con la frase puesta a mano») y p13-A y p13-440 (la cajita «Siguiente paso» a 320 y a 440).
7. **Medidas mías** en Chromium (v7.64, ejemplo «base»): `Esta deuda ya está en cero.` a 320, 360, 390 y 440 px, español e inglés, con Inter y con la letra angosta.

**No leídas (no invento lo que dicen):**
- Las otras fotos de la tanda (miré p10-A, p10-B, p13-A y p13-440) y sus guiones (`fotos765.py`).
- `N/NOTAS.md`, `M/NOTAS.md` y `O/NOTAS.md` (las cito solo como las citan el plan y la tanda).
- La carpeta de tarjetas de O10.
- Las maquetas publicadas en vivo (leí sus parches, no las páginas).
- `docs/ESTADO.md` y `docs/BITACORA.md` de la rama de la app.
- C18 y C19 no tienen fila propia en el libro de Diseño; solo existen en el plan (§4) y en la fila de PM6.

**Lo que no comprobé:** nada en iPhone (SF Pro no está aquí) ni en el visor de claude.ai. Todo lo que diga «cabe» o «un renglón» es Chromium con Inter y Liberation Sans.

## Qué entra y qué no, en corto

**Entra:** P25 (menos texto: 59 claves del anexo A y 7 del paso 4), P26 (estado en cada salida de Tu mes, como la maqueta O), P27 («faltan» debajo del monto de «Siguiente paso»), P28 (lo que falta en el tarrito y en la tira de stickers), P29 («Qué podés mover ›»), P30 («Lo de más, a tus deudas»), P31 («36%» sin espacio), P33 (hoja «Ya pagué» yp-3), las cajitas de ¿Y si…? (ya decididas: 6m.2 c, Q18 y 17b) tres textos que cambiaron después de la maqueta (`rem_hint`, `wi_extra_how`, `apr_note`) y la salida de la tarjeta del nombre de Hoy (pedido de Wilmer, 14 oct).

**Ya está hecho en la v7.64 (no se construye):** P32 («Esta deuda ya está en cero.» ya va en un renglón), 8f 12 A (la barra del carrusel ya mide 4 px) y la parte de 8f 14 A que es de Deudas y de Pagos (`f2_list`, `f2_one`, `e3_pct`, `mp_to_pay`, `mn_paid_nm` ya están en el diccionario).

**No entra:** la bienvenida de las maquetas, Ajustes aj-2 y el respaldo, la hoja del camino con cajitas, «Por día» y «Por semana» (v7.66), la franja grande de «Ya pagué» (Q20), «Pagado ✓» (Q10), el panel W6. Lista completa al final.

---

## Texto para pegar: «## 6n, v7.65 · Textos»

> Aprobado por Wilmer el ___ (hora CR), en ___: «___».
>
> Base: el plan de Diseño `docs/investigacion/2026-10-12/plan-maquetas-a-app.md` (Fase 2, P25 a P33), `LENGUAJE.md` (las palabras de Wilmer), `DECISIONES.md`, las maquetas O y Q y lo que la v7.64 dejó para la v7.65. Cambian textos, la hoja «Ya pagué» y las cajitas de ¿Y si…?. La matemática no cambia; lo que muestran «Ya pagué», ¿Y si…?, Tu mes, el ahorro y los stickers se revisa en xhigh aparte (R1 a R7).

### 6n.1 · Cómo entra un texto de las maquetas (plan §1.4; regla 7)

- **a.** Ninguna clave `px_` entra al diccionario. El texto aprobado reemplaza al de la clave de la app que ya existe.
- **b.** Si una clave vieja ya no se usa en ningún lado, se borra en el mismo commit (en los dos idiomas). Antes de borrar, una búsqueda en el código.
- **c.** Ninguna clave vacía. Si la maqueta deja un texto vacío (`px_dh_left`), la línea se quita del código [65-Q7].
- **d.** Español e inglés en el mismo commit, 1:1 (la prueba de paridad lo mira).
- **e.** Nada de frases armadas con pedazos. Donde la maqueta pega dos frases (`px_wi_paid1` + «␠» + `px_wi_spill`), la app usa una clave con la frase entera (6n.11 c).
- **f.** Los nombres de deudas que van dentro de un texto (`{name}`, `{names}`, `{next}`) pasan por `esc()` (regla 6).
- **g.** El inglés entra como lo dejó la maqueta (EN para ver). Marco lo revisa al final (T004).

### 6n.2 · «36%» sin espacio (P31; N58-5 «b»; O10 A)

- **a.** En español, el porcentaje va pegado al número: «36%», «20% al año», «36,48%». [aprobado: N58-5, Wilmer: «b — 36% es lo que habíamos decidido, no sé por que el porcentaje tiene ese espacio»; O10 A, 13 oct, tarjeta `dis-o10-36`: «sin espacio en todos».]
- **b.** Son **13 claves** en la v7.64 (el plan dice 19; medí 13, porque algunas cambiaron después): `apr_note`, `demo_cards_b`, `demo_cuotas_b`, `demo_house_b`, `ob_reveal_hint`, `pay_int_est_assumed`, `pay_int_est_card`, `pay_int_est_guess`, `pay_int_est_loan`, `st_rate_b`, `tip05`, `tip23`, `wz_rate_unknown_h`. En inglés ya no hay ninguna.
- **c.** Cuenta cualquier espacio antes del «%»: el normal, U+00A0 y U+202F.
- **d.** `f_apr` («Tasa anual %») es un rótulo sin número: se queda.
- **e.** `tip23` lleva «₡100 000» y «₡3 000» con espacios. Pasan a «₡100,000» y «₡3,000». [aprobado: T024, Wilmer 12 oct: «los números siempre con comas»; T024 pide además que App avise a Tablero si ve un lugar sin comas: aviso pendiente, lo manda el chat de App.]
- **f.** Cuatro de esas claves son de U2 (6 oct) y una es de 6l A F1: cambia solo el espacio, nada más de la frase.

### 6n.3 · «Lo de más, a tus deudas» (P30; O6 «c»; 8f 11 B)

- **a.** `f_budget`, en la hoja «Cuánto pago al mes» (`shBudget()`): «Lo de más, al mes» pasa a **«Lo de más, a tus deudas»**. [aprobado: O6 «c», 9 oct.]
- **b.** En inglés, **«Extra, toward your debts»**. [aprobado: 8f 11 B, 17 oct: excepción a 6l F solo para este rótulo.] En el resto de la app el inglés sigue diciendo «what you add on top» [65-Q12].

### 6n.4 · Tu mes: el estado de cada salida (P26; L32 2c; O4 «c»; maqueta O, l. 873–874)

En «Cuando te pagan, en este orden» (`moneyTop()`), cada fila tiene un nombre arriba, una línea chica abajo y el monto a la derecha. Como en la maqueta O, **el estado va en la línea chica**, en lugar de lo que dice hoy. El monto no cambia.

- **a. Fila de deudas.** La línea chica dice:
  - **«Pagadas este mes ✓»** (`mn_o_debts_done`) cuando `debtsDone` es verdadero, como hoy;
  - si no, con pagos del mes en la lista: **«Pagadas {n} de {m}»** (`mn_paid_nm`) cuando al menos una fila está pagada, y **«Por pagar»** (`mp_to_pay`) cuando ninguna;
  - sin pagos del mes en la lista, «Al mes, en total» (`wz5_row_total`), como hoy;
  - sin ninguna deuda con saldo (`!live`: en `monthParts()`, `live = S.debts.some(d => d.balance > .005)`; 6l R, R6 a), «Tus pagos de este mes» (`mn_o_debts_s`) o «Pagadas este mes ✓», como hoy. Ahí no hay «Por pagar» ni «Pagadas {n} de {m}».
- **b. Qué cuenta.** {m} son las filas de `monthPayments()`. {n} son las que tienen pago (`x.paid`): la parte del mes cubierta entera. Una fila con un pago a medias no cuenta. Las deudas quitadas que tuvieron un pago este mes entran en {n} y en {m}, como ya entran en la lista. Con solo pagos a medias, la línea dice «Por pagar». **[Revisión R2]**
- **c. `debtsDone` no cambia.** Hoy es: todas las filas pagadas **y** lo pagado suma al menos el pago al mes (`S.budget`). Cada fila ya lleva su parte del pago al mes entero, lo de más incluido, así que casi siempre «todas pagadas» trae el ✓. Puede salir «Pagadas 3 de 3» sin ✓ en dos casos raros: una deuda que quedó en ₡0 con menos de su parte (la fila queda pagada y pide 0), o cuando un pago de antes ya cubrió el mes y las demás piden solo lo que se cobra (`D1`, modo «covered»). La maqueta lo deja así. X29.
- **d. Fila del ahorro.** El nombre (`mn_o_fund`) pasa de «Apartá tu ahorro de emergencia» a **«Ahorro de emergencia»**. [aprobado: L32 2c: «cambiemos el texto de aparta y mejor que sea solo Ahorro de emergencia»; EN para ver (LENGUAJE 32: «falta su inglés»).] La línea chica dice **«Apartado ✓»** (`mn_o_fund_done`, ya existe) cuando se apartó lo del mes desde el último pago, y **«Por apartar»** (clave nueva `mn_o_fund_to`) [aprobado: O4 «c»] mientras no. Con un apartado a medias, «Por apartar» [65-Q8]. Con ahorro al mes 0, como hoy: «Apartado ✓» con cualquier monto apartado; el monto dice «lo que puedas».
- **e. [aparte] de 6l R (R5, «sí», 3 oct).** «Al mes, en total» deja de verse en cuanto hay pagos del mes en la lista. La fila sigue abriendo «Pagos de este mes». Lo miden `rtest.py` r07 y r20. X30.
- **f. [aparte] de 6l R (R4).** «En otra cuenta o en un bolsillo de tu banco» (`mn_o_fund_s`) deja de verse en la fila del ahorro, y se borra si no queda otro uso. X30.

### 6n.5 · La cajita «Siguiente paso» del ahorro (P27; L32 4b; O1 «a»; W3 «a»; 8f 13 A; maqueta O, l. 913–922)

- **a.** El rótulo («Siguiente paso») y el **monto grande no cambian**: es el monto del paso, `money(Math.ceil(paso))`, como hoy (en la foto p13, «₡2,400,000»). [aprobado: 8f 13 A, 17 oct, sobre la foto p13.]
- **b.** Debajo del monto va lo que falta y el mes: **«faltan {amount} · {month}»** (`sav_miss_when`) [aprobado: 8f 13 A]. Cuando no cabe en una línea, va en dos renglones y sin «·»: arriba «faltan {amount}», abajo el mes (la misma clave, partida en el «␠·␠», como la maqueta). Se decide al pintar y al cambiar el ancho [65-Q13].
- **c.** Ojo con los anchos: debajo de 360 px las cajitas van en columna y son más anchas. Por eso **a 320 cabe en una línea y a 440 va en dos** (pie de la foto p13-A: «a 320 px (ahí cabe, así que va en una línea; a 440, dos renglones)»).
- **d.** Sin mes (ahorro al mes en 0, o más de 50 años: la rama `sav_goal_nomo`), la línea dice solo **«faltan {amount}»** (`sav_miss`) [aprobado: 8f 14 A].
- **e.** {amount} es `Math.ceil(paso − ahorro)` y {month} es el mes de `{when}` de `sav_goal`, en el formato corto de la app (6n.5 f). **[Revisión R3]**
- **f.** El mes corto es el de `months_abbr`: «ago. 2027», «sept. 2027» [65-Q15]. **[aparte] de O1a** (9 oct, para esta cajita: «sin punto», «ago 2027»). X13.
- **g.** La frase larga (`sav_goal`) se queda en la hoja que abre la cajita.
- **h.** Con el ahorro en el último paso, la cajita sigue como hoy, sin «faltan».
- **i.** La hoja «Agregué» (`shFund('add')`) lleva debajo del título **«Cualquier monto cuenta.»** (clave nueva `sh_fund_add_sub`) [aprobado: W3 «a», 10 oct; EN para ver]. La de «Usé» se acorta a «Para eso está.» (anexo A, `sh_fund_use_sub`).

### 6n.6 · Lo que falta, en Progreso (P28; L32 12b y 13b; W13 «a»; 8f 14 A; maqueta O, l. 1205–1221)

- **a. El tarrito** dice **«Faltan {n} h para {name}.»** y, con 1, **«Falta 1 h para {name}.»** (claves nuevas `jar_left` y `jar_left_one`) [aprobado: 8f 14 A; L32 12b: «una frase con lo que falta y la barra en la fila»]. Reemplazan a `jar_l` + `jar_sub` / `jar_sub_one`, que se borran. {n} es el `left` de `jarState()`.
- **b. La tira de stickers** de Progreso (`stkCardHTML()`, solo ahí) lleva debajo del nombre de cada sticker que sigue lo que falta, en minúscula [aprobado: L32 13b: «lo que falta, en minúscula»; 8f 14 A; meses: W13 «a»]. Una clave por caso:
  - al día (meses seguidos): «falta 1 mes» / «faltan {n} meses» (`ach_miss_mo_one`, `ach_miss_mo`);
  - ahorro (1, 2 y 3 meses de lo básico): «faltan {amount}» (`ach_miss_amt`);
  - horas: «falta 1 h» / «faltan {n} h» (`ach_miss_h_one`, `ach_miss_h`);
  - los demás con avance (pagos extra): «falta 1 pago» / «faltan {n} pagos» (`ach_miss_pay_one`, `ach_miss_pay`).
- **c. Cómo se cuenta.** Para meses, horas y pagos: lo que falta = meta − lo que llevás, de `prog()`, hacia arriba (`Math.ceil`); el singular sale solo con 1, y con 0 o menos no hay línea. **[Revisión R4]**
- **d. El ahorro es una cuenta nueva.** El sticker de ahorro cuenta meses (`fundMonths()`), pero su línea dice plata: `Math.ceil(N × lo básico − ahorro)`, con N = 1, 2 o 3, como la maqueta. Sin lo básico anotado, no hay línea. Cuando el siguiente paso de 6n.5 es el mismo mes, los dos montos tienen que dar lo mismo. **[Revisión R3]**
- **e. Sin línea:** los grupos sin avance (arranque, libre, sorpresa), los stickers secretos (la maqueta no les pone) y el sticker que es la misma meta del tarrito (ya lo dice el tarrito; plan P28).
- **f. No cambian:** el álbum, la hoja de cada sticker y Hoy siguen diciendo lo que llevás («{have} de {need} h», `ach_prog_h`) [65-Q10; plan C8]. La maqueta solo cambia la tira.

### 6n.7 · «Qué podés mover ›» (P29; L32 6b; 8f 14 A; maqueta O, l. 878 y 893)

- **a.** Cuando no alcanza («No alcanza por», `mn_short`), debajo de ese total, en Tu mes, va una fila-puerta **«Qué podés mover ›»** (`mv_h`) [aprobado: 8f 14 A].
- **b.** Abre una hoja con tres puertas [aprobado: L32 6b: «6b tres puertas»; textos: 8f 14 A]:
  - **«Bajar el ahorro al mes»** (`mv_fund`): abre **Ajustes en el campo del ahorro al mes** (`sFund`), como la maqueta;
  - **«Bajar lo de más»** (`mv_budget`): abre «Cuánto pago al mes»;
  - **«Revisar lo básico»** (`mv_ess`): abre lo básico.
  Siempre las tres, aunque el ahorro o lo de más estén en 0 [65-Q9]. X16.
- **c.** La hoja termina con **«Si ni así alcanza, hablá con quien te prestó antes de atrasarte.»** (`mv_talk`). Es la segunda frase de `r_short_b` (6l T6), entera; la tanda dice que ya está aprobada («que ya está en la app»).
- **d. [aparte] de 6l T6.** Se va el consejo corto de arriba: `r_short_b` deja de mostrarse en `#mnShortTip` y se borra. Lo quita la maqueta O (la 6b que eligió Wilmer), pero L32 6b solo dice «tres puertas».
- **e.** «No alcanza por» y el monto no cambian. Sin cuenta nueva.

### 6n.8 · «Esta deuda ya está en cero.» (P32; W2 «b»)

- **a.** Ya se cumple en la v7.64: un renglón en la lista y en el carrusel a 320, 360, 390 y 440 px, español e inglés, con las dos letras (medido en Chromium; no comprobado en iPhone). No se construye nada. X23.
- **b.** Queda una prueba de regresión, que no puede fallar con la v7.64 (se dice así).

### 6n.9 · Menos texto (P25; LENGUAJE 19)

- **a.** Las hojas, la bienvenida de hoy y Armá tu plan llevan los textos reducidos de las maquetas. [aprobado: LENGUAJE 19: «los textos reducidos todos queda super».] Son **59 claves** (anexo A) y **7 del paso 4** (6n.9 g).
- **b.** «¿Cuál me conviene?» se queda igual. [aprobado: LENGUAJE 19: «la de cual me conviene no necesita cambios».]
- **c.** La bienvenida es «la de hoy» (LENGUAJE 29). El nombre se sigue preguntando ahí con el texto de siempre, «¿Cómo te gustaría que te llame?» y `ob_name_hint` [aprobado: NOMBRE, Wilmer 13 oct, 11:27 p. m.: «correcto, quiero probar en bienvenida»]. `px_ob_name_q` y `px_ob_name_hint` no entran. La tarjeta del nombre sale de Hoy (6n.15).
- **d.** Se quitan dos líneas que la maqueta deja vacías [65-Q7]: en la hoja de la deuda, «Hoy todavía debés {balance}.» (`dh_left`; el saldo sigue en «Sus datos», `dv_balance`) y el rótulo de arriba, «Tu deuda» (`dv_eb`).
- **e.** `st_ess_b` la usan los próximos pasos y la hoja de lo básico. Solo la hoja cambia: clave nueva `ess_sheet_b` («Casa, comida, pasajes, recibos, salud, estudio y cuido. Con eso sabemos cuánto te queda.»). Los próximos pasos siguen con `st_ess_b` [65-Q6].
- **f. El paso 2 de Armá tu plan** [65-P4]. Hoy dice primero `wz2_fact` («Tus pagos suman **{mins}** al mes. Eso ya está contado.»; con una deuda, `wz2_fact_one_card` «Tu mínimo es…» o `wz2_fact_one_loan` «Tu cuota es…») y después `wz2_h` con el {mins} otra vez. La maqueta O cambia la frase por una cajita con los mínimos: rótulo «Tus pagos» (`wz5_row_mins`, o el de la deuda cuando hay una sola), el monto y, debajo, **«al mes, ya está contado»** (clave nueva `wz2_counted`; EN «a month, already counted», para ver). La pregunta pierde el «{mins}»: «¿Cuánto más podés pagar cada mes?». Es diseño nuevo (una cajita) y **[aparte] de 6e9 A** (28 sep), que aprobó «además de esos {mins}». Con la A de 65-P4 se borran `wz2_fact`, `wz2_fact_one_card` y `wz2_fact_one_loan` (solo se usan ahí, `index.html` l. 2809); la cajita usa los rótulos que ya existen (`row_mins` «Tus pagos», `row_mins_card` «Tu mínimo», `row_mins_loan` «Tu cuota»). Con la C, se quedan las tres frases y solo `wz2_h` pierde el {mins}. Con la B, nada cambia.
- **g. El paso 4** (`wz4_why_*`). La maqueta acorta 8 de las 47 frases; una ya es igual a la de hoy (`wz4_why_equal`). Entran las otras 7 (tabla T1b). Las 40 que la maqueta no tocó (las de la v7.58, «de las que anotaste», W4–W6 y «solo el ahorro» de la v7.60) siguen como hoy: no hay texto reducido aprobado para ellas. **Ojo:** de esas 40, 21 son el mismo caso que una de las 7 en otra situación (`_onb`, con deudas «de las que anotaste»; `_cuo` y `_cuo_onb`, con compras a cuotas). Por ejemplo, `wz4_why_aval` se acorta y `wz4_why_aval_onb` («Es la que cobra más intereses de las que anotaste…») no. La misma pantalla dice el mismo caso corto o largo según los datos. Va como nota con foto en la tanda.
- **h.** `wz5_change` («Podés cambiarlo en Deudas.») se queda como hoy [65-Q11].
- **i.** Ningún texto de 6n.9 toca números, salvo `f_total` y `sh_pay_sub`, que son de la hoja «Ya pagué» (6n.10).

### 6n.10 · La hoja «Ya pagué» yp-3 (P33; LENGUAJE 21 y 24; W4 «c»; PF6; 8f 10 B; maqueta Q, l. 385–406)

[aprobado: LENGUAJE 24: «yp-3 es la que me gusta».] De arriba abajo:

- **a. Arriba:** el nombre de la deuda, el rótulo **«Total pagado»** (`f_total`) y el monto grande (`pTotal`).
- **b. Debajo del monto, los avisos:** `pay_bad` («Los intereses y las pólizas no pueden ser más que el pago.») y el aviso de «debe» (`overMsg`, «Zapatos debe ₡100,000.»). La maqueta Q tiene el lugar (`pWarn`) pero no el aviso de «debe»; aquí van los dos [65-Q4]. X6.
- **c. Dos cajitas:** **«Bajó la deuda»** (`dh_principal`) y **«Horas a casa»** (`dh_hours`). En columna debajo de 360 (foto p13-A, 6m.3). Reemplazan la línea `pay_preview` (`#pPrev`).
- **d. Los números de las cajitas:** lo que baja = el mínimo entre (total − intereses − pólizas) y el saldo; las horas = `hoursAdd()` de eso. Con pólizas, las del campo, que arranca con `insLeft()` (8e.4), no con `d.ins` como la maqueta [65-Q2]. **[Revisión R1]** X4.
- **e. Cuando intereses más pólizas pasan del pago** (lo que baja daría negativo): las dos cajitas dicen «—», sale `pay_bad` debajo del monto, y «Anotar el pago» no anota (como hoy, `invariantes.py` i8).
- **f. «Este pago no alcanza…»** (`pay_int_over`) va a la vista, en su propia línea debajo de las cajitas (`pOver`), solo cuando el pago no cubre los intereses del mes. [aprobado: PF6, T024: «aprobada, con la frase «Este pago no alcanza…» a la vista, no dentro de «Cambiar intereses o fecha»».]
- **g. La frase F3** (`pay_hint`): **«Lo que pagás por encima de los intereses baja tu deuda y trae horas a casa.»** [aprobado: W4 «c», 10 oct; 8f 10 B, 17 oct: «queda como está… Sin texto nuevo. Se sabe que no es exacta con póliza o comisión (₡126,833 dicho contra ₡108,833 real)»]. **Dónde va: [65-P1].** Ojo: hoy `#pHint` muestra F3 solo cuando `payInt()` no calcula interés (tasa 0, o un pago que no pasa de las pólizas; `index.html` l. 2457 y 2473): en una deuda con tasa, la línea es siempre la de U2. X2 y X3.
- **h. «Cambiar intereses o fecha»** (`yp_more`; en compras a cuotas, **«Cambiar la fecha»**, `yp_more_cuo`), cerrado al abrir la hoja. Cerrado, dice el resumen: **«Intereses {interes} · {date}»** (`yp_sum`), **«Intereses y pólizas {interes} · {date}»** (`yp_sum_ins`) o **«Fecha: {date}»** (`yp_sum_cuo`). {interes} es intereses + pólizas de los campos; {date}, la fecha larga. **[Revisión R1]** Adentro: los campos, la línea de U2 (`#pHint`) y la fecha.
- **i. Los campos se llenan solos** con el interés calculado de U2, y las cajitas tienen número desde que se abre la hoja. [aprobado: PF6, 12 oct: «Se llenan solas (Recommended)».] W5 «a» («—» en los campos) era para la maqueta y no entra [65-Q1 ya no es decisión: es PF6]. X5.
- **j. Compras a cuotas:** sin campos de intereses; la frase es `pay_hint_cuo` reducida (anexo A): «Sin intereses: todo lo que pagás baja la deuda.»; dónde va, igual que F3 [65-P1].
- **k. Abajo:** el botón **«Anotar el pago»** (`confirm_pay`) en albaricoque (6m.10) y **«Homecoming nunca mueve plata, solo anota.»** (`sh_pay_sub`, anexo A).
- **l. No cambian** los ids ni las acciones: `pTotal`, `pInt`, `pIns`, `pDate`, `pHint` y `data-action="pay-confirm"` [65-Q3]. `#pHint` sigue siendo la línea de U2 (la leen `mathcheck.py`, l. 288–289, y `modelo_ind_u2.py`, l. 80).
- **m. Lo que se guarda al anotar** es lo mismo que en la v7.64 (mismos campos y el mismo saldo después). Solo cambia lo que se ve. **[Revisión R1]**
- **n. No entran:** «Pagado ✓» (Q10), la franja grande de arriba (Q20, su propio spec) ni el panel W6.

### 6n.11 · ¿Y si…? con cajitas (6m.2 c; Q18; 17b; LENGUAJE 18)

- **a.** Ya está decidido que entra. [aprobado: Wilmer, 12 oct, 5:15–5:17 p. m. (spec 17b): «prefiero que diga lo que hace pero explicado sencillo en cajas»; LENGUAJE 18: «me encanta como se ve»; 6m.2 c y Q18: lo que necesite rótulo nuevo espera a la v7.65.]
- **b.** Lo que falta decidir es qué cajita lleva cada caso, y el rótulo nuevo «Más intereses» para cuando la plata extra sube los intereses (8e.8; la maqueta no tiene ese caso). Va en la tabla T5 y en [65-P2].
- **c.** Donde la maqueta pega dos frases, la app usa una clave entera (6n.1 e). Son tres: `wi_c_paid1_next`, `wi_c_paidn_next` y `wi_c_all_fund` (tabla T2).
- **d.** Los números salen de lo mismo que hoy: `dm`, `di`, `amt`, `half`, `f − v` y los meses de `shWhatIf()`, con 17c y 8e.8 (la maqueta usa la cuenta de la v7.57). Ninguna cuenta nueva. **[Revisión R5]**
- **e.** Sin cambios: el caso sin «Pongo un pago extra» (8d.5), «Primero hay que cubrir tus pagos…» (`wi_short`), «Con tu pago de ahora el plan no termina…» (`wi_no_plan`), «Sin ingreso y sin ahorro…» (`wi_job_zero`), la falta de lo básico (`until_need_ess`) y la instrucción de cómo anotarlo (`wi_extra_how`, 6n.12 b).
- **f.** Las frases largas que las cajitas reemplazan se borran (unas 24 claves: `wi_extra_paid1`, `wi_extra_paidn`, `wi_extra_gain*`, `wi_extra_all*`, `wi_extra_spill*`, `wi_extra_r*`, `wi_extra_none*`, `wi_raise_r`, `wi_surprise_cover`, `wi_surprise_part`, `wi_surprise_same`, `wi_job_r`), cada una solo si ya nadie la usa.
- **g.** Commit propio, después de todo lo demás.

### 6n.12 · Tres textos que cambiaron después de la maqueta (plan P25, «medido»)

- **a.** `rem_hint`, debajo del botón de recordatorios en la hoja «Pagos de este mes» (`shMonth()`, `index.html` l. 1864; no está en Ajustes). La maqueta dice «el día que te pagan»; la app dice «el día de pago» (D3). Hoy dice «Agrega a tu calendario…», que describe el botón en tercera persona (el inglés dice «Adds a reminder…»). Texto nuevo, la maqueta reducida con «el día de pago» [nuevo · sin aprobar]. X9.
- **b.** `wi_extra_how` (¿Y si…?). La maqueta reducida manda a «¿Te cayó plata extra?», que ya no existe (D10: «Anotar un pago extra»). El de hoy ya nombra bien el botón, pero es el largo. Texto nuevo: la maqueta reducida con el botón de hoy [nuevo · sin aprobar]. Si Wilmer dice que no, queda el de hoy. X8.
- **c.** `apr_note`. La maqueta dice «tocá «Cambiar»»; la nota sale en Hoy, donde no hay botón «Cambiar», y en la hoja de la deuda, donde sí. Dos claves: `apr_note` (Hoy; la reducida con «cambiala en Deudas», como dice la de hoy) [nuevo · sin aprobar] y `apr_note_sh` (hoja de la deuda; el texto de la maqueta con el «%» pegado) [aprobado: LENGUAJE 19]. X10.

### 6n.13 · Lo de 8f que ya está hecho

- **a.** 8f 12 A: la barra del carrusel de Deudas sigue en 4 px. Ya es así en la v7.64 (`.dcar-bar{height:4px}`). X24.
- **b.** 8f 14 A: de los 19 textos, los de Deudas y Pagos ya están (`f2_list`, `f2_one`, `e3_pct`, `mp_to_pay`, `mn_paid_nm`). Entran en la v7.65 los de 13b, el tarrito, «Siguiente paso ›» (el rótulo ya existe), «Qué podés mover ›» y sus tres puertas. Los de «Por día» quedan aprobados para la v7.66 y no entran.

### 6n.14 · La tasa de «No la sé» y el tope (T10) — [65-P5]

- **a.** Tres textos dicen «el máximo legal»: `st_rate_b` (próximos pasos de Hoy: «Tarjeta usa 36.48%, el máximo legal, porque no sabías la tasa…»; la tasa sale de `esc(unk.apr)`, `index.html` l. 2597, con punto), `dv_apr_guess` (hoja de la deuda: «36.48% (el máximo legal)») y `tot_row_guess` (tabla de «Debés en total»: «… · tasa 36.48% al año (el máximo legal)», l. 1977). Es cierto hasta el 31 dic de 2026 (`RATE_CAP_HASTA`). En enero el BCCR publica otro tope, y una deuda guardada con 36,48% ya no tendría «el máximo». La tasa guardada no cambia sola (U2 regla 7). Wilmer, T10: «pensemos en como se lo explicamos a la gente no? luego la mate no se ve bien. pensemos.». X21.
- **b.** También `tip05` («El tope legal de intereses, de julio a diciembre de 2026, es 36,48% en colones y 30,11% en dólares.») queda vieja en enero: es uno de los consejos que rotan.
- **c.** Lo que haga la v7.65 depende de [65-P5]. En cualquier caso, quita el espacio del % (6n.2).

### 6n.15 · La tarjeta del nombre sale de Hoy (NOMBRE; T044)

- **a.** Hoy deja de mostrar la tarjeta «¿Cómo te gustaría que te llame?» (`#nameCard`). En la v7.64 sale cuando no hay nombre y nunca se preguntó (`!S.name && !S.nameAsked`, `index.html` l. 1821), por ejemplo con los datos de ejemplo. [aprobado: Wilmer, 14 oct, 06:03Z (12:03 a. m. CR), fila NOMBRE del libro: «me estorba ver el como te gustaría que te llame en hoy, actualízalo con lo que te dije».]
- **b.** **[aparte] de Q3 de la v7.64** (l. 2404: «Quitar la tarjeta del nombre de Hoy (NOMBRE, choque 25) no es de esta versión»). Entra ahora porque es pedido de Wilmer; no hace falta pregunta.
- **c.** El nombre se sigue preguntando en la bienvenida, paso 1, con el texto de siempre: «¿Cómo te gustaría que te llame?» y `ob_name_hint` (T044; 6n.9 c).
- **d.** Quien no lo puso en la bienvenida lo pone en **Ajustes, fila «Cómo te llamo»** (`f_myname`, campo `sName`; ya existe en la v7.64: `SET_F.name`, `index.html` l. 3122 y 3139). Al guardar, Hoy saluda «Hola, {nombre}», como hoy.
- **e.** Se quitan las acciones `name-save` y `name-later` y la clave `name_ok` si ya no se usan (`name_later` se usa en otro lado: se queda). Sin texto nuevo.
- **f.** Con la tarjeta fuera, el pago y «Ya pagué» de Hoy suben con los datos de ejemplo; a 320 × 568 se mide de nuevo 6m.1 c (que hoy se baja por esa tarjeta).

### Decisiones del que construye [65-Q] (sin pregunta; Wilmer las puede cambiar)

- **65-Q1.** Ya no es decisión: los campos que se llenan solos son PF6 (6n.10 i).
- **65-Q2.** Con pólizas, `insLeft()` (8e.4), no `d.ins`.
- **65-Q3.** Los ids `pTotal`, `pInt`, `pIns`, `pDate`, `pHint` y `data-action="pay-confirm"` no cambian.
- **65-Q4.** `pay_bad` y el aviso de «debe» van debajo del monto grande, a la vista.
- **65-Q5.** «Pagado ✓» no entra (Q10).
- **65-Q6.** `ess_sheet_b` para la hoja de lo básico; `st_ess_b` sigue en los próximos pasos.
- **65-Q7.** Un texto que la maqueta deja vacío se quita del código; no se deja una clave vacía.
- **65-Q8.** «Por apartar» hasta que lo apartado llega a lo del mes.
- **65-Q9.** Siempre las tres puertas.
- **65-Q10.** El álbum, la hoja del sticker y Hoy siguen con «{have} de {need}».
- **65-Q11.** `wz5_change` se queda como hoy.
- **65-Q12.** «Extra, toward your debts» solo en `f_budget`.
- **65-Q13.** Una línea o dos (6n.5 b) se decide al pintar y al cambiar el ancho, midiendo, como la maqueta.
- **65-Q14.** El orden de los commits (abajo).
- **65-Q15.** **[aparte] de O1a.** El mes corto es el de la app desde 8e 11 B («ago.», «sept.»), no el de la maqueta («ago», sin punto). Va con foto en las notas de la tanda. Lo posterior y lo que se decidió sobre eso manda: 8e 11 B (17 oct) decidió justo el mes corto; O1a (9 oct) y la foto de 8f 13 A decidían cuántas líneas. Si Wilmer prefiere sin punto, cambia en toda la app, no solo aquí.

- **65-Q16 · El resumen cerrado de «Ya pagué» puede ir en dos renglones.** «Intereses y pólizas ₡106,167 · 17 de octubre de 2026» no cabe en uno a 440 ni a 320 (fotos p10). Se acepta en dos renglones, sin cortar con «…»; «Cambiar intereses o fecha» va en uno y el «›» queda arriba a la derecha (6m.9). Prueba: en `t65-p33`, a 320, 390 y 440, con las dos letras, el resumen ocupa uno o dos renglones, nunca tres, y no tiene texto escondido (`scrollWidth` ≤ `clientWidth`); falla con un mutante que lo corta en uno con `text-overflow: ellipsis`.
- **65-Q17 · Tres cajitas en ¿Y si…?** (salen con «Gasto sorpresa» a medias; el pago extra lleva dos como mucho). Como la maqueta (`pxDuo`, la grilla de dos columnas de 6m.2): dos arriba y la tercera abajo a la izquierda, del mismo ancho, sin estirarse; debajo de 360 px, las tres en columna. Con cuatro («Me entra más»), 2 × 2. Prueba: en `t65-wi`, a 320, 390 y 440, con las dos letras, las cajitas de una misma hoja miden lo mismo de ancho, ninguna se sale de la pantalla y los números no se cortan; falla con un mutante que estira la tercera a todo el ancho.

### Orden de los commits [65-Q14]

Un commit por punto, cada uno con su prueba vista fallar con la v7.64:
6n.2 → 6n.3 → 6n.15 → 6n.4 → 6n.5 → 6n.6 → 6n.7 → 6n.8 (solo la prueba) → 6n.9 → 6n.12 → 6n.10 → 6n.11 → caché `homecoming-v7.65`.
Lo más riesgoso («Ya pagué» y ¿Y si…?) va al final, para que la revisión en xhigh lo mire sobre lo demás ya quieto.

---

## Pruebas

Cada prueba nueva tiene que fallar con la v7.64 (salvo la de 6n.8, que se dice), y cada una trae **un mutante por regla**: una copia de la app nueva con un error a propósito, que la prueba tiene que agarrar. Las escribe otro agente que no construye, con este spec y sin ver el código nuevo. **Los números esperados salen de un modelo escrito aparte desde este spec (o del motor), nunca de lo que mostraba la pantalla de la v7.64** (lección del 12 oct). Reloj fijo en todas.

| Prueba | Qué mira | Falla con la v7.64 porque… | Mutantes que tiene que agarrar |
|---|---|---|---|
| `v765/t65-p31.py` | Ninguna clave ES con espacio (U+0020, U+00A0 o U+202F) antes de «%», salvo rótulos sin número; las 13 claves; `tip23` con comas. | hoy hay 13 con espacio. | una clave con U+00A0 antes del %. |
| `v765/t65-p30.py` | `f_budget` en la hoja «Cuánto pago al mes», ES y EN. | hoy dice «Lo de más, al mes» / «On top, a month». | el inglés de 6l F en vez del de 8f 11 B. |
| `v765/t65-p26.py` | Tu mes: sin pagos; 1 de 3 pagadas; 3 de 3 sin lo de más («Pagadas 3 de 3» sin ✓, con una deuda que quedó en ₡0 con menos de su parte); todo pagado (✓); solo pagos a medias («Por pagar»); una deuda quitada con pago este mes; sin ninguna deuda con saldo (`!live`: todas en ₡0, con pagos desde el último día de pago); ahorro sin apartar, a medias, completo y con ahorro al mes 0; el nombre «Ahorro de emergencia»; el estado en la línea chica y el monto igual. | hoy no hay «Por pagar» ni «Pagadas {n} de {m}» en Tu mes. | pago a medias contado como pagado; deuda quitada fuera de {m}; ✓ sin mirar `S.budget`. |
| `v765/t65-p27.py` | El monto grande sigue siendo el del paso; debajo «faltan {amount} · {mes}»; «una línea si cabe»: en cada ancho (320, 360, 390, 440) y con las dos letras, la prueba mide si «faltan {amount} · {mes}» cabe en el ancho de la línea; si cabe, una línea con «·»; si no, dos renglones sin «·» (con Inter, a 320 cabe y a 440 no, como la foto p13; con la letra angosta puede caber también a 440, y eso no es error); sin mes, solo «faltan {amount}»; {amount} = `ceil(paso − ahorro)` del modelo; «Cualquier monto cuenta.» en «Agregué». | hoy no hay «faltan» en la cajita. | `floor` en vez de `ceil`; el monto grande cambiado por lo que falta; «·» en dos renglones; dos renglones cuando cabía en una. |
| `v765/t65-p28.py` | Tarrito «Faltan {n} h para…» y «Falta 1 h…»; una línea por grupo con avance en la tira; ninguna en secretos, en grupos sin avance ni en el sticker del tarrito; ahorro = `ceil(N × lo básico − ahorro)`; el álbum y la hoja del sticker siguen con «{have} de {need}». | hoy dice «Tu tarrito hacia…» y no hay líneas de «falta». | singular con 0; plural con 1; línea en un secreto; `floor` en el ahorro. |
| `v765/t65-p29.py` | Sin alcanzar: fila «Qué podés mover ›», tres puertas (la del ahorro abre Ajustes en `sFund`), la frase final; `#mnShortTip` ya no está. Alcanzando: no hay fila. | hoy está `r_short_b` y no hay fila. | una puerta que abre otra hoja; la fila con «alcanza». |
| `v765/t65-p25.py` | Las 59 claves del anexo A y las 7 del paso 4 en ES y EN; «Hoy todavía debés…» y «Tu deuda» fuera de la hoja de la deuda; ninguna `px_`; ninguna vacía; «¿Cuál me conviene?» y `ob_name_q` iguales. Si 65-P4 es A: la cajita del paso 2. | hoy están los textos largos. | una clave vacía en vez de quitar la línea. |
| `v765/t65-nuevos.py` | El texto exacto de `rem_hint`, `wi_extra_how` y `apr_note` (Hoy), y `apr_note_sh` en la hoja de la deuda. | los cuatro textos son otros hoy. (Ojo: «nombra «Anotar un pago extra»» y «dice «cambiala en Deudas»» ya se cumplen en la v7.64: por eso se mira el texto entero.) | `apr_note_sh` en Hoy. |
| `v765/t65-p33.py` | Al menos 36 casos (los de `q-pf6-mate`): tarjeta, préstamo con y sin póliza, póliza ya anotada este mes (8e.4), compra a cuotas, ₡ y $, pago bajo los intereses, intereses + pólizas mayores que el pago, pago mayor que el saldo, N2. Las cajitas dan lo del modelo; el resumen cerrado suma intereses + pólizas; «Este pago no alcanza…» se ve con «Cambiar intereses o fecha» cerrado; `pay_bad` y «debe» debajo del monto; ids y acción iguales; 320 en columna; F3 donde diga 65-P1. Lo guardado: con reloj fijo y los ids de pago fijados, el pago guardado tiene los mismos campos y valores que en la v7.64 (campo por campo, no byte por byte). | hoy no hay cajitas ni `yp_more`. | `d.ins` en vez de `insLeft()`; `pay_int_over` adentro del desplegable; las cajitas con «—» con PF6. |
| `v765/t65-wi.py` | Cada fila de la tabla T5: su línea, sus cajitas y sus números (del modelo, no de la pantalla de la v7.64), con «Más intereses» en el caso de 8e.8; las tres frases unidas son una clave. | hoy no hay cajitas. | «Menos intereses» con el número de un caso que sube; «Terminás antes 0 meses»; «1 meses»; «Menos intereses ₡0» con solo compras a cuotas. |
| `v765/t65-nombre.py` | Con los datos de ejemplo, sin nombre y sin haberlo preguntado: Hoy sin `#nameCard`, en ES y EN, a 320, 390 y 440; la bienvenida, paso 1, sigue con «¿Cómo te gustaría que te llame?»; Ajustes «Cómo te llamo» guarda el nombre y Hoy dice «Hola, {nombre}»; a 320 × 568 el pago de Hoy se ve entero. | con la v7.64, Hoy muestra `#nameCard` con los datos de ejemplo. | la tarjeta solo escondida con CSS (sigue en el DOM); la bienvenida sin la pregunta. |
| `v765/t65-p32.py` | «Esta deuda ya está en cero.» en un renglón a 320–440, ES y EN, dos letras. | **no falla**: ya pasa con la v7.64. Es solo de regresión. | — |

**Siempre:** `invariantes.py` (paridad 1:1), una búsqueda de `(?<` (ninguna), `esc()` en los nombres de 6n.11, `botonestest.py` y `margenestest.py` en ES y EN con las dos letras, `letratest.py`, `mathcheck.py` (no cambia: `#pHint` sigue con las líneas `pay_int_est_*`; si cambia, va a xhigh), y la suite completa. Caché `homecoming-v7.65`.

**Pruebas que leen lo que cambia y hay que poner al día (en el mismo commit que el cambio):**
- `invariantes.py` l. 17 (i8): lee `#pPrev` para ver `pay_bad`; pasa a leer el aviso de debajo del monto.
- `mathcheck.py` l. 288–289 **no cambia**: solo espera `pay_int_est_*` en `#pHint`, y esas líneas se quedan ahí en las dos opciones de 65-P1.
- `modelo_ind_u2.py` l. 80–83 **sí cambia**: lee `#pHint` y espera ahí `pay_hint`, `pay_int_done`, `pay_int_eq` y `pay_int_over`. `pay_int_over` se muda a `pOver` (PF6; la maqueta Q deja `#pHint` vacío cuando sale `pOver`), y con la A de 65-P1 también `pay_hint` sale de `#pHint`. **Es una prueba de la matemática: el cambio va a la revisión en xhigh (R1).** También `v759test.py` (`lineas_u2`, casos u2-05, u2-08, u2-17, u2-22).
- `nametest.py` y `v762test.py`: buscan `#nameCard`, `name-save` o `name-later` en Hoy; pasan a mirar la bienvenida y Ajustes.
- `v758test.py` l. 184, 205 y 893 (la 893 espera «Zapatos debe ₡100,000.»), `v725test.py` l. 323 y `campostest.py` l. 195: leen `#pPrev`; pasan a leer las cajitas y el aviso de debajo del monto.
- `v729test.py` l. 45: espera «Tu deuda» en la hoja de la deuda (`dv_eb` se quita). l. 119–124 (el monto de «Siguiente paso») no cambia, porque el monto grande se queda.
- `rtest.py` r07 y r20: esperan «Al mes, en total» en la fila de deudas (6n.4 e); y las que buscan «Apartá tu ahorro».
- `letratest.py`: mide «Apartá tu ahorro de emergencia» en 2 renglones a 320; pasa a medir «Ahorro de emergencia» en uno (X19).
- «Solo el resto» / `pay_hint`: `v759test.py`, `modelo_ind_u2.py`. «Tu tarrito hacia»: `achtest.py`. «Podés bajar el ahorro» / `r_short_b`: `ttxttest.py`. «Supuse un»: `v764/q06.py`, `v764/textos_v763.json`. `ach_prog`: `achtest.py`, `textos_v763.json`. «Agrega a tu calendario»: `textos_v763.json`.
- «36 %»: `v758b.py`, `ysicuotas`, `v760b`, `v761test.py`, `lista6l` (l17), `qtest`, `ttxttest.py`, `cuotastest.py`, `v760test.py`, `v761rev`, `v759test.py`, `fechaquieta_ref`, `v758test.py`, `rev761/*`. «20 %»: `ntest`, `lista6l` (l06, l08, l26), `v764test.py`, `iniciotest`, `ttxttest.py`, `cambiartest.py`, `v759test.py`, `v764/q06.py`, `q01`.
- Las que lean las frases de ¿Y si…? que se borran (6n.11 f): se buscan con `grep` antes del commit.

---

## Textos

### T1 · Aprobados, entran tal cual (el español; el inglés, para ver)

| Clave | ES | EN (para ver) | Fuente |
|---|---|---|---|
| `pay_hint` | Lo que pagás por encima de los intereses baja tu deuda y trae horas a casa. | What you pay above the interest lowers your debt and brings hours home. | W4 «c» (10 oct); 8f 10 B (17 oct): «queda como está». Dónde: [65-P1]. |
| `f_budget` | Lo de más, a tus deudas | Extra, toward your debts | O6 «c» (9 oct); el inglés sí está aprobado: 8f 11 B (17 oct). |
| `mn_o_fund` | Ahorro de emergencia | Emergency savings | L32 2c. LENGUAJE 32: «falta su inglés». |
| `mn_o_fund_to` (nueva) | Por apartar | To set aside | O4 «c». |
| `mp_to_pay`, `mn_paid_nm` (ya existen) | Por pagar · Pagadas {n} de {m} | To pay · Paid {n} of {m} | 8f 14 A (17 oct): «19 textos aprobados tal cual». |
| `sav_miss` (nueva) | faltan {amount} | {amount} to go | 8f 14 A. |
| `sav_miss_when` (nueva) | faltan {amount} · {month} | {amount} to go · {month} | 8f 13 A. |
| `jar_left` / `jar_left_one` (nuevas) | Faltan {n} h para {name}. · Falta 1 h para {name}. | {n} h to go for {name}. · 1 h to go for {name}. | 8f 14 A; L32 12b. |
| `ach_miss_amt` (nueva) | faltan {amount} | {amount} to go | 8f 14 A; L32 13b. |
| `ach_miss_pay_one` / `ach_miss_pay` | falta 1 pago · faltan {n} pagos | 1 payment to go · {n} payments to go | 8f 14 A. |
| `ach_miss_h_one` / `ach_miss_h` | falta 1 h · faltan {n} h | 1 h to go · {n} h to go | 8f 14 A. |
| `ach_miss_mo_one` / `ach_miss_mo` | falta 1 mes · faltan {n} meses | 1 month to go · {n} months to go | W13 «a» (10 oct; la tanda: «los meses de 13b»). |
| `mv_h` (nueva) | Qué podés mover | What you can move | 8f 14 A («Qué podés mover ›»; el «›» es de la fila). |
| `mv_fund` / `mv_budget` / `mv_ess` | Bajar el ahorro al mes · Bajar lo de más · Revisar lo básico | Lower monthly savings · Lower what you add on top · Review your essentials | 8f 14 A. |
| `mv_talk` (nueva) | Si ni así alcanza, hablá con quien te prestó antes de atrasarte. | If it still falls short, talk to whoever lent you the money before you fall behind. | La segunda frase de `r_short_b` (6l T6); la tanda: «ya está en la app». |
| `sh_fund_add_sub` (nueva) | Cualquier monto cuenta. | Any amount counts. | W3 «a» (10 oct). |
| `yp_more` / `yp_more_cuo` (nuevas) | Cambiar intereses o fecha · Cambiar la fecha | Change interest or date · Change the date | Maqueta Q, yp-3; LENGUAJE 24; plan P33. |
| `yp_sum` / `yp_sum_ins` / `yp_sum_cuo` (nuevas) | Intereses {interes} · {date} · Intereses y pólizas {interes} · {date} · Fecha: {date} | Interest {interes} · {date} · Interest and insurance {interes} · {date} · Date: {date} | Maqueta Q; LENGUAJE 24. |
| `apr_note_sh` (nueva) | Supuse {rate}% al año. Si sabés tu tasa, tocá «Cambiar». | I assumed {rate}% a year. If you know your rate, tap “Change”. | Maqueta (LENGUAJE 19), con «%» pegado (N58-5). Solo en la hoja de la deuda. |
| `wz2_counted` (nueva; solo si 65-P4 es A) | al mes, ya está contado | a month, already counted | Maqueta O (LENGUAJE 19); va con la cajita del paso 2. |
| `tip23` | Con 36% de interés al año, cada ₡100,000 de deuda generan cerca de ₡3,000 de intereses al mes. | (igual que hoy) | N58-5; T024 («los números siempre con comas»). |
| 13 claves de 6n.2 | solo «␠%» → «%» | sin cambio | N58-5 «b»; O10 A. |
| 59 claves del anexo A | ver anexo | ver anexo | LENGUAJE 19. Una depende de 65-P4 (`wz2_h`). |
| Rótulos de ¿Y si…? (T5) | ver T5 | ver T5 | Maqueta O; LENGUAJE 18 y 19. |

### T1b · Paso 4 de Armá tu plan: las 7 que acorta la maqueta (LENGUAJE 19)

| Clave | Hoy | Nuevo ES | Nuevo EN (para ver) |
|---|---|---|---|
| `wz4_why_aval` | Es la que cobra más intereses ({apr}% al año). Te ahorra {amount} de intereses frente a empezar por la más pequeña. | Cobra más intereses ({apr}% al año). Ahorrás {amount} de intereses frente a empezar por la más pequeña. | It charges the most interest ({apr}% a year). You save {amount} in interest compared with starting with the smallest. |
| `wz4_why_aval_costs` | Es la que cobra más intereses ({apr}% al año). Aun así, empezar por la más pequeña te ahorraría {amount} de intereses. | Cobra más intereses ({apr}% al año), pero empezar por la más pequeña te ahorraría {amount} de intereses. | It charges the most interest ({apr}% a year), but starting with the smallest would save you {amount} in interest. |
| `wz4_why_aval_tiny` | Es la que cobra más intereses ({apr}% al año). Da casi igual por cuál empecés. | Cobra más intereses ({apr}% al año). Da casi igual por cuál empecés. | It charges the most interest ({apr}% a year). It hardly matters which one you start with. |
| `wz4_why_first` | Es la más pequeña y también la que cobra más intereses. | Es la más pequeña y la que cobra más intereses. | It is the smallest and the one that charges the most interest. |
| `wz4_why_snow` | Es la más pequeña: la ves en cero en {m}. Empezar por la más cara te ahorraría {amount} de intereses, menos de una semana de tu trabajo. | Es la más pequeña: la ves en cero en {m}. La más cara te ahorraría {amount} de intereses, menos de una semana de tu trabajo. | It is the smallest: you see it at zero in {m}. The most expensive would save you {amount} in interest, less than a week of your work. |
| `wz4_why_snow_cheaper` | Es la más pequeña y además te ahorra {amount} de intereses frente a empezar por la más cara. | Es la más pequeña y además te ahorra {amount} de intereses frente a la más cara. | It is the smallest and it also saves you {amount} in interest compared with the most expensive. |
| `wz4_why_snow_costs` | Es la más pequeña: la ves en cero en {m}. Empezar por la más cara te ahorraría {amount} de intereses. | Es la más pequeña: la ves en cero en {m}. La más cara te ahorraría {amount} de intereses. | It is the smallest: you see it at zero in {m}. The most expensive would save you {amount} in interest. |

`wz4_why_equal` ya es igual. Las otras 40 no cambian.

### T2 · Nuevos, necesitan el sí de Wilmer [nuevo · sin aprobar] — [65-P3]

| Clave | ES | EN | Por qué |
|---|---|---|---|
| `rem_hint` | Un recordatorio por deuda (2 días antes y el mismo día) y otro el día de pago. Si cambiás tus deudas, tocalo otra vez. | One reminder per debt (2 days before and on the day) and one on payday. If you change your debts, tap it again. | Hoja «Pagos de este mes» (`shMonth()`), debajo del botón de recordatorios. La maqueta reducida, con «el día de pago» (D3) en vez de «el día que te pagan». |
| `wi_extra_how` | Anotalo en Hoy, en «Anotar un pago extra», una vez por deuda: {parts}. | Log it on Today, in “Log an extra payment”, once per debt: {parts}. | La maqueta reducida, con el botón de hoy (D10). |
| `apr_note` | Supuse {rate}% al año. Si sabés tu tasa, cambiala en Deudas. | I assumed {rate}% a year. If you know your rate, change it in Debts. | La maqueta reducida para Hoy, donde no hay botón «Cambiar». |
| `wi_more_int` | Más intereses | More interest | Rótulo para cuando la plata extra sube los intereses (8e.8). Se aprueba en [65-P2], no en 65-P3. |
| `wi_c_paid1_next` | {name} queda pagada. Los otros {rest} van a {next}. | {name} gets paid off. The other {rest} goes to {next}. | Dos frases de la maqueta en una clave (regla 7). |
| `wi_c_paidn_next` | Quedan pagadas {names}. Los otros {rest} van a {next}. | {names} get paid off. The other {rest} goes to {next}. | Ídem. |
| `wi_c_all_fund` | Quedan pagadas todas tus deudas. Los otros {rest} son tuyos: ponelos en tu ahorro. | All your debts get paid off. The other {rest} is yours: put it in your savings. | Ídem. |

Cada frase de las tres combinaciones ya la vio Wilmer en la maqueta; lo nuevo es pegarlas en una clave. {name}, {names} y {next} van con `esc()` y en `<strong>`, como la maqueta.

### T3 · Rótulos de ¿Y si…? (de la maqueta O; LENGUAJE 18 y 19)

`wi_left` Te quedan / You have left · `wi_lasts` Alcanzan para / Enough for · `wi_of_ess` de lo básico / of essentials · `wi_cover` Tu ahorro cubre / Your savings cover · `wi_cover_t` Tu ahorro lo cubre entero. El plan no se mueve. / Your savings cover it all. The plan does not move. · `wi_rest` Sale de tus pagos / Comes out of your payments · `wi_later` Terminás después / You finish later · `wi_same` El mes en que terminás todo no cambia. / The month you finish everything stays the same. · `wi_more` Más al mes / More a month · `wi_plan` Va al plan / Goes to the plan · `wi_yours` Para vos / For you · `wi_sooner` Terminás antes / You finish sooner · `wi_int` Menos intereses / Less interest · `wi_goes` Va a {name}. / It goes to {name}. · `wi_paid1` {name} queda pagada. / {name} gets paid off. · `wi_paidn` Quedan pagadas {names}. / {names} get paid off. · `wi_all` Quedan pagadas todas tus deudas. / All your debts get paid off. · `wi_job_sub` lo básico y tus pagos / essentials and your payments · `wi_job_t` Pagás solo lo básico y tus pagos, sin nada de más. Hablá con el banco antes de fallar un pago: casi siempre quedan más opciones. / You pay only essentials and your payments, nothing extra. Talk to your bank before you miss a payment: there are almost always more options.

### T4 · Claves que se borran

`jar_l`, `jar_sub`, `jar_sub_one`, `r_short_b`, `name_ok`, `wz2_fact`, `wz2_fact_one_card` y `wz2_fact_one_loan` (solo con la A de 65-P4), `dh_left`, `dv_eb`, `mn_o_fund_s`, `pay_preview` y las frases largas de ¿Y si…? (6n.11 f), cada una solo si ya no se usa en otro lado. Ninguna `px_`.

### T5 · ¿Y si…?: qué lleva cada caso — [65-P2]

Columna «Línea»: la frase de arriba. «Cajitas»: rótulo → número. «Abajo»: lo que va debajo de las cajitas. Lo que hoy sale como frase sola sigue igual (6n.11 e).

**Meses:** «1 mes» con 1 (`month_one`, ya existe) y «{n} meses» (`wi_months`) con 2 o más; nunca «1 meses». Hoy `wi_months` no tiene singular, y la frase de la v7.64 puede decir «1 meses». **Intereses en ₡0:** la cajita de intereses no sale cuando el número redondeado es ₡0 [sin fuente]; si no sale ninguna cajita, queda solo la línea «El mes en que terminás todo no cambia.».

| Caso (rama de `shWhatIf()`) | Línea | Cajitas | Abajo |
|---|---|---|---|
| Pago extra que no termina ninguna deuda | Va a {name}. | Terminás antes → {dm} meses (solo si {dm} > 0) · Menos intereses → {di} (solo si redondeado no es ₡0) | si {dm} = 0: «El mes en que terminás todo no cambia.» |
| Igual, pero los intereses suben (8e.8) | Va a {name}. | Terminás antes → {dm} meses (si > 0) · **Más intereses** → {di} sin signo | igual |
| Solo compras a cuotas (cierre de la v7.60, D1) | (ninguna) | Terminás antes → {dm} meses (solo si > 0). Sin cajita de intereses: con compras sin intereses da ₡0 [sin fuente] | si {dm} = 0: «El mes en que terminás todo no cambia.» |
| Termina una deuda, sin sobrante | {name} queda pagada. | como arriba | igual + la instrucción `wi_extra_how` |
| Termina varias, sin sobrante | Quedan pagadas {names}. | como arriba | igual + `wi_extra_how` |
| Termina una y sobra | {name} queda pagada. Los otros {rest} van a {next}. | como arriba | igual + `wi_extra_how` |
| Termina varias y sobra | Quedan pagadas {names}. Los otros {rest} van a {next}. | como arriba | igual + `wi_extra_how` |
| Termina todas, exacto | Quedan pagadas todas tus deudas. | (ninguna, como la maqueta) | `wi_extra_how` |
| Termina todas y sobra | Quedan pagadas todas tus deudas. Los otros {rest} son tuyos: ponelos en tu ahorro. | (ninguna) | `wi_extra_how` |
| Me entra más | (ninguna) | Más al mes → {amt} · Va al plan → {half} · Para vos → {half} · Terminás antes → {n} meses (solo si > 0) | si son 0 meses: «El mes en que terminás todo no cambia.» [sin fuente: la maqueta muestra «0 meses»] |
| Gasto sorpresa que el ahorro cubre entero | Tu ahorro lo cubre entero. El plan no se mueve. | Te quedan → {f − v} · Alcanzan para → {meses} «de lo básico» | — |
| Gasto sorpresa que el ahorro cubre a medias | (ninguna) | Tu ahorro cubre → {f} · Sale de tus pagos → {v − f} · Terminás después → {dm} meses (solo si > 0) | si {dm} = 0: «El mes en que terminás todo no cambia.» |
| Sin ingreso, con ahorro | (ninguna) | Tu ahorro cubre → {meses} «lo básico y tus pagos» | «Pagás solo lo básico y tus pagos, sin nada de más. Hablá con el banco…» (`wi_job_t`) |

---

## Para la revisión de la matemática (xhigh, aparte)

La v7.65 no cambia `simulate` ni ninguna cuenta del plan. Pero varias pantallas muestran números de otra forma, y dos pruebas de la matemática leen lugares que se mueven. Se revisa en un chat aparte en xhigh (T017 y T019), antes de mostrarle nada a Wilmer:

- **R1 · «Ya pagué».** Las cajitas «Bajó la deuda» y «Horas a casa» = `min(total − intereses − pólizas, saldo)` y `hoursAdd()` de eso, contra un modelo aparte (no contra la pantalla de la v7.64). Con pólizas, el campo arranca con `insLeft()` (8e.4). Casos: N2, compras a cuotas, $, pago bajo los intereses, intereses + pólizas mayores que el pago («—»), pago mayor que el saldo, pólizas ya anotadas este mes. El resumen cerrado suma intereses + pólizas. Lo guardado es igual que en la v7.64. **Y el cambio de `modelo_ind_u2.py` (l. 80–83) y de `v759test.py` por el lugar nuevo de `pay_int_over` (y de F3, si 65-P1 es A). `mathcheck.py` no cambia; si cambia, se explica por qué.**
- **R2 · Tu mes.** {n} y {m} de «Pagadas {n} de {m}»; pagos a medias; deudas quitadas; sin ninguna deuda con saldo (`!live`); «Pagadas 3 de 3» sin ✓ en los dos casos raros de 6n.4 c; «Apartado ✓» con ahorro al mes 0.
- **R3 · El ahorro.** «faltan {amount}» y el mes de la cajita = los de `sav_goal`; el «faltan {amount}» del sticker de ahorro (`ceil(N × lo básico − ahorro)`) es una cuenta nueva, y tiene que dar lo mismo que la cajita cuando el paso es el mismo.
- **R4 · Los stickers y el tarrito.** Lo que falta en horas, meses y pagos extra = meta − lo que llevás, hacia arriba; el tarrito usa el `left` de `jarState()`; el singular sale con 1, nunca con 0.
- **R5 · ¿Y si…?** Cada fila de T5 muestra el mismo número que hoy dice la frase, incluidas las ramas `_more` (8e.8), 17c y 8d.5.
- **R6 · F3.** No es exacta con póliza o comisión (₡126,833 dicho contra ₡108,833 real, fotos p10). Wilmer lo aceptó (8f 10 B). La revisión solo confirma que la cajita «Bajó la deuda» da lo real.
- **R7 · T10.** Solo si [65-P5] es B (no cambia la tasa guardada; se revisa que los textos nuevos y la salida de `tip05` no digan nada falso en enero).

---

## Choques

Cada uno con la opción que recomiendo.

- **X1 · La fila v7.65 del «Orden de construcción» está vieja.** Dice que C19 sigue abierta y que P33 espera; 8f 10 B la cerró el 17 oct. **Recomiendo:** cambiar la fila (propuesta al final).
- **X2 · Dónde va F3.** U2 regla 8 (l. 1599): «una sola línea: cuando hay interés calculado, `pay_int_est_*` reemplaza a `pay_hint`». Las fotos p10 la muestran afuera, debajo de las cajitas, pero **se armaron a mano** para preguntar las palabras, no el lugar. La maqueta Q la pone adentro de «Cambiar intereses o fecha», donde, por U2 regla 8, en una deuda con tasa no sale nunca. **Recomiendo:** [65-P1] A (cambié la recomendación en la versión 4; ver 65-P1).
- **X3 · F3 no es exacta con póliza o comisión.** Aceptado (8f 10 B). **Recomiendo:** dejarlo anotado; la cajita da lo real.
- **X4 · La maqueta usa `d.ins`; la app, `insLeft()` (8e.4).** Con una póliza ya anotada este mes, la maqueta restaría de más. **Recomiendo:** `insLeft()` [65-Q2].
- **X5 · W5 «a» («—» en los campos) contra PF6 («Se llenan solas»).** **Recomiendo:** PF6, que es posterior y es de la app.
- **X6 · `#pPrev` y el aviso de «debe».** La maqueta Q no tiene el aviso de «debe»; tres pruebas leen `#pPrev`. **Recomiendo:** el aviso va debajo del monto y las pruebas leen ahí [65-Q4].
- **X7 · «Este pago no alcanza…»** adentro o a la vista. **Recomiendo:** a la vista (PF6, con sus palabras); la maqueta Q ya lo hace (`pOver`).
- **X8 · `px_wi_extra_how` nombra un botón que ya no existe** («¿Te cayó plata extra?», D10). **Recomiendo:** el texto de T2.
- **X9 · `px_rem_hint` dice «el día que te pagan»; la app, «el día de pago» (D3).** **Recomiendo:** el texto de T2.
- **X10 · `px_apr_note` dice «tocá «Cambiar»»** y en Hoy no hay ese botón. **Recomiendo:** dos claves (6n.12 c).
- **X11 · El paso 4.** La maqueta cubre 8 de 47 frases. **Recomiendo:** entran las 7 que cambian (están aprobadas por LENGUAJE 19); las otras 40 quedan (6n.9 g).
- **X12 · ¿Y si…? con cajitas.** La maqueta no tiene el caso de «más intereses», usa la cuenta de la v7.57 y pega frases. **Recomiendo:** T5 con «Más intereses» y los números de hoy [65-P2].
- **X13 · El mes corto.** La maqueta y el plan: «ago 2027», sin punto; la app desde 8e 11 B: «ago.», «sept.». **Recomiendo:** el de la app [65-Q15].
- **X14 · «Por apartar» con un apartado a medias.** **Recomiendo:** «Por apartar» hasta completar [65-Q8].
- **X15 · Qué cuenta como «pagada».** **Recomiendo:** lo de la maqueta O: {n} son las filas con pago (`x.paid`); R2.
- **X16 · Tres puertas con ahorro o lo de más en 0.** **Recomiendo:** las tres siempre (L32 6b: «tres puertas») [65-Q9].
- **X17 · La tira dice lo que falta; el álbum y la hoja del sticker, lo que llevás.** **Recomiendo:** así, como la maqueta (plan C8) [65-Q10].
- **X18 · `st_ess_b` la usan dos lugares.** **Recomiendo:** clave nueva para la hoja [65-Q6].
- **X19 · `letratest` mide «Apartá tu ahorro de emergencia» en 2 renglones a 320** (spec, puntos 18 a 21). **Recomiendo:** medir que «Ahorro de emergencia» va en uno, y anotarlo en el spec.
- **X20 · `tip23` con espacios de miles.** **Recomiendo:** comas (T024), y el aviso a Tablero que pide T024.
- **X21 · «El máximo legal» después del 31 dic.** **Recomiendo:** [65-P5] A.
- **X22 · Los códigos chocan** (W, P, Q). **Recomiendo:** este borrador usa 65-P, 65-Q, X y R.
- **X23 · P32 ya se cumple.** **Recomiendo:** solo regresión, y decirlo así.
- **X24 · 8f 12 A ya está construido.** **Recomiendo:** nada.
- **X25 · P31: el plan dice 19 claves; la v7.64 tiene 13.** **Recomiendo:** las 13 medidas.
- **X26 · `wz2_h` sin «{mins}» se aparta de 6e9 A (28 sep).** **Recomiendo:** preguntarlo aparte [65-P4], con foto.
- **X27 · «Por día» está aprobado (8f 14 A) pero su pantalla es de la v7.66.** **Recomiendo:** los textos esperan a la v7.66.
- **X28 · El inglés no lo aprobó nadie.** **Recomiendo:** entra el de la maqueta; Marco lo revisa al final (T004).
- **X29 · «Pagadas 3 de 3» sin ✓.** Solo en dos casos raros (6n.4 c). La maqueta lo deja así. **Recomiendo:** así, sin pregunta: un mal cálculo aquí casi nunca cambia lo que Wilmer ve, porque la fila lleva el pago al mes entero. Queda en R2 y va como nota con foto en la tanda.
- **X30 · Tu mes pierde dos líneas aprobadas antes:** «Al mes, en total» con pagos del mes (6l R5) y «En otra cuenta o en un bolsillo de tu banco» (6l R4). **Recomiendo:** seguir la maqueta O, que es lo que eligió Wilmer en L32 2c, marcado [aparte].
- **X32 · La tasa con punto o con coma.** La app muestra la tasa guardada con punto («36.48%», `esc(d.apr)`), y algunos textos fijos la escriben con coma («36,48 %» en `tip05`, «51,5 %» en `demo_house_b`); O10 A citó «36,48%». 6n.2 solo quita el espacio. **Recomiendo:** no tocar el separador en la v7.65; va con el formato de montos, que está abierto en el libro de Diseño.
- **X31 · «Me entra más» con 0 meses.** La maqueta muestra «Terminás antes · 0 meses». **Recomiendo:** quitar esa cajita y poner «El mes en que terminás todo no cambia.», como en el pago extra [sin fuente; va en T5 y en 65-P2].

---

## Preguntas para Wilmer (una sola tanda)

Contestá con una letra. La recomendada va marcada y dice por qué. Cada opción lleva su foto (lista al final, «Fotos que hacen falta»).

**65-P1 · En la hoja «Ya pagué», ¿dónde va la frase «Lo que pagás por encima de los intereses baja tu deuda y trae horas a casa»?**
La hoja nueva tiene arriba el monto, debajo dos cajitas («Bajó la deuda» y «Horas a casa») y después «Cambiar intereses o fecha», que se abre para ver los intereses y la fecha. Las fotos que viste el 17 oct se armaron a mano: ahí se preguntaban las palabras, no el lugar. Hoy, debajo de los intereses sale una sola línea de ayuda (regla de la v7.59). En una deuda con tasa, esa línea **siempre** es otra: «Calculado con tu tasa (36%). Si tu estado de cuenta dice otro número, cambialo.», o «Los intereses de este mes ya están en tu pago del 2 de octubre.», o «…la deuda no baja.». La frase de arriba sale solo cuando la app no calcula intereses: con tasa 0, o con un pago que no pasa de las pólizas.
- **A (recomendada).** Afuera, siempre, debajo de las cajitas, como en las fotos del 17 oct. La línea de los intereses va adentro de «Cambiar intereses o fecha»; con eso abierto se ven las dos (se aparta de la regla de la v7.59). Cuando el pago no alcanza para los intereses, en su lugar sale «Este pago no alcanza…».
- **B.** Adentro de «Cambiar intereses o fecha», como la maqueta Q. Una sola línea, como hoy. Con eso, **en una tarjeta o un préstamo con tasa la frase no sale nunca**: adentro va la línea de los intereses. Solo se ve con tasa 0.
**Por qué A:** la frase la elegiste para explicar las cajitas: por qué «Bajó la deuda» es menos que lo que pagaste. Con B, en casi todas las deudas (las que tienen tasa) esa explicación no aparece nunca, ni abriendo «Cambiar…». A la deja a la vista en todas. Lo que cuesta: no es exacta con pólizas (lo aceptaste el 17 oct, y la cajita sí da lo real), y con «Cambiar…» abierto hay dos líneas de ayuda. Antes recomendaba B porque es la maqueta Q tal cual; al revisar el código vi que con B la frase que aprobaste casi no se vería.
En las dos, «Este pago no alcanza…» va siempre a la vista, y una prueba de la matemática cambia; la mira la revisión de la matemática.

**65-P2 · ¿Y si…? ya va con cajitas (lo pediste el 12 oct). ¿Cómo dice los intereses y los meses?**
A veces una plata extra hace que terminés antes pero pagués más intereses (pasa con bola de nieve y una deuda barata). Hoy la frase lo dice: «…pero pagás ₡N más de intereses». La maqueta solo tiene la cajita «Menos intereses». Y con «Me entra más», si no terminás antes, la maqueta mostraría «Terminás antes · 0 meses».
- **A (recomendada).** Una cajita nueva, «Más intereses», cuando suben; «El mes en que terminás todo no cambia.» en vez de «0 meses»; y sin cajita de intereses cuando dan ₡0 (por ejemplo, con solo compras a cuotas).
- **B.** Sin «Más intereses»: en ese caso ¿Y si…? sigue con la frase de hoy; todo lo demás, en cajitas.
B también lleva «El mes en que terminás todo no cambia.» en vez de «0 meses» y tampoco muestra cajitas en ₡0: solo cambia el caso en que los intereses suben.
**Por qué A:** dice lo mismo que la frase de hoy, pero en cajas como pediste, y sin cajitas que digan «₡0» o «0 meses», que no le dicen nada a nadie.

**65-P3 · ¿Aprobás estos seis textos nuevos?** (en español; el inglés lo revisa Marco al final)
1. Hoja «Pagos de este mes», debajo del botón de recordatorios: «Un recordatorio por deuda (2 días antes y el mismo día) y otro el día de pago. Si cambiás tus deudas, tocalo otra vez.»
2. ¿Y si…?: «Anotalo en Hoy, en «Anotar un pago extra», una vez por deuda: ₡X a Tarjeta y ₡Y a Préstamo.»
3. Hoy, deuda con tasa supuesta: «Supuse 20% al año. Si sabés tu tasa, cambiala en Deudas.»
4. ¿Y si…?: «Tarjeta queda pagada. Los otros ₡X van a Préstamo.»
5. ¿Y si…?: «Quedan pagadas Tarjeta y Préstamo. Los otros ₡X van a Carro.»
6. ¿Y si…?: «Quedan pagadas todas tus deudas. Los otros ₡X son tuyos: ponelos en tu ahorro.»
- **A (recomendada).** Las apruebo todas.
- **B.** Ninguna. Del 1 al 3 quedan los textos de hoy. En ¿Y si…?, que ya va con cajitas (17b), la línea de arriba dice solo la primera frase, que es de la maqueta: «Tarjeta queda pagada.», «Quedan pagadas Tarjeta y Préstamo.» o «Quedan pagadas todas tus deudas.», con las mismas cajitas. Lo que sobra y a qué deuda va se sigue leyendo en la instrucción de abajo (texto 2, el de hoy); con todas pagadas, «son tuyos: ponelos en tu ahorro» no sale.
**Por qué A:** del 1 al 3 son los textos cortos de la maqueta que ya aprobaste («los textos reducidos todos queda super»), con un solo arreglo cada uno para que nombren lo que de verdad hay en la app: el botón «Anotar un pago extra», «el día de pago» y «cambiala en Deudas» (en Hoy no hay botón «Cambiar»). Del 4 al 6 son frases de la maqueta que ya viste, juntas en una.

**65-P4 · El paso 2 de Armá tu plan.**
Hoy el paso 2 dice primero una frase con el monto en negrita, «Tus pagos suman **₡35,000** al mes. Eso ya está contado.» (con una sola deuda: «Tu mínimo es…» o «Tu cuota es…»), y después pregunta «¿Cuánto más podés pagar cada mes, además de esos ₡35,000?» (lo aprobaste así el 28 sep). El monto sale dos veces. La maqueta cambia la frase por una cajita «Tus pagos · ₡35,000 · al mes, ya está contado» y deja la pregunta corta: «¿Cuánto más podés pagar cada mes?».
- **A (recomendada).** Como la maqueta: la cajita y la pregunta corta.
- **B.** Como hoy: la frase y la pregunta con el monto.
- **C.** La frase de hoy y la pregunta corta, sin cajita.
**Por qué A:** el monto sale una sola vez, en una cajita como las del resto de la app, y es el texto corto de la maqueta que ya aprobaste («los textos reducidos todos»). C también deja el monto una sola vez y cambia menos; la diferencia es solo cómo se ve: frase o cajita.

**65-P5 · «El máximo legal» en la tasa de «No la sé».**
Cuando alguien no sabe la tasa, la app usa el tope del BCCR de ese día y lo dice en tres lugares: en Hoy, «Tarjeta usa 36.48%, el máximo legal, porque no sabías la tasa. Con la real, tu plan es más exacto.»; en la hoja de la deuda, «36.48% (el máximo legal)»; y en la tabla de «Debés en total», «tasa 36.48% al año (el máximo legal)». El tope cambia en enero, y la tasa guardada no cambia sola: desde enero esos textos podrían decir «el máximo legal» con un número que ya no lo es. También queda viejo un consejo que rota: «El tope legal de intereses, de julio a diciembre de 2026, es 36,48%…». Vos dijiste: «pensemos en como se lo explicamos a la gente».
- **A (recomendada).** No se toca ahora. En diciembre te traigo una propuesta con el tope nuevo del BCCR y fotos, antes de que cambie.
- **B.** Ahora, en los tres lugares, «el máximo legal cuando la anotaste»: «Tarjeta usa 36.48%, el máximo legal cuando la anotaste, porque no sabías la tasa. Con la real, tu plan es más exacto.», «36.48% (el máximo legal cuando la anotaste)» y «tasa 36.48% al año (el máximo legal cuando la anotaste)». Y el consejo del tope deja de salir desde el 1 de enero hasta que se actualice.
**Por qué A, aunque B es barata:** B arregla solo las palabras. La pregunta de fondo es qué pasa con la tasa guardada cuando cambia el tope: si se queda, el plan sigue con la vieja; si se actualiza, cambian el plan, las fechas y las horas. Eso es matemática, y es lo que querías pensar («luego la mate no se ve bien»). Si en diciembre se decide actualizarla, B se rehace. Y antes del 1 de enero nadie ve una frase falsa.

## Lo que no entra en la v7.65

- **La bienvenida de las maquetas** (`b2_*`, `b3_*`, `priv`, `rev_hour`): LENGUAJE 29, «Bienvenida: la de hoy». `px_ob_name_q` y `px_ob_name_hint` tampoco. Ojo: cuando entre U6 (v7.69), «3 preguntas» deja de ser cierto.
- **Ajustes aj-2 y el respaldo** (`px_set_*`, `sync_more`, `sy_*`): 8f 9 C y U1.
- **La hoja del camino con cajitas** (`way_paid`, `way_of`): Q18 dijo que el camino no.
- **«Por día» y «Por semana»** (`day_*`, `wk_*`): v7.66; O2c en pausa.
- **`px_pay_hint`**: lo reemplaza F3. **`px_paid_state`** («Pagado ✓»): Q10.
- **`wz5_change` de la maqueta**: queda el de hoy, que es más corto.
- **PF1, PF2, PF4** (PRO), **la franja grande de «Ya pagué»** (Q20), **el panel W6**.
- **PM9** salió de la beta (recuadro «SABER» de la tanda).

## Propuesta para la fila v7.65 del «Orden de construcción»

| v7.65 · Textos | Fase 2 del plan (P25 a P31 y P33; P32 ya está), las cajitas de ¿Y si…? (6m.2 c, Q18), 8f 10 B, 11 B, 13 A y 14 A, lo que la v7.64 dejó (tarrito, stickers, Tu mes, `rem_hint`) y la tarjeta del nombre fuera de Hoy (NOMBRE, 14 oct). C18 contestada con PF6 (12 oct); C19 contestada con 8f 10 B (17 oct). | Spec 6n. Revisión de la matemática en xhigh: R1 a R6 (R7 si 65-P5 es B). |

---

## Anexo A · Las 59 claves de P25 (LENGUAJE 19)

Columnas: número, clave, texto de hoy (v7.64), texto nuevo en español, texto nuevo en inglés (para ver), nota. El «%» ya va pegado (6n.2).

| n | clave | hoy ES | nuevo ES | nuevo EN | nota |
|---|---|---|---|---|---|
| 1 | `demo_base_b` | El de siempre: la más pequeña también es la más cara. | La más pequeña es también la más cara. | The smallest is also the most expensive. |  |
| 2 | `demo_cards_b` | Una tarjeta grande al 36 % y un préstamo familiar sin intereses: la más cara primero ahorra mucho. | Una tarjeta al 36% y un préstamo sin intereses: primero la más cara. | A card at 36% and an interest-free loan: most expensive first. | «36%» (6n.2) |
| 3 | `demo_cuotas_b` | Una tarjeta al 36 % y cuatro compras a cuotas sin intereses: lo de más va a la tarjeta y una compra termina este mes. | Una tarjeta al 36% y cuatro compras a cuotas sin intereses. | A card at 36% and four interest-free installment purchases. | «36%» (6n.2) |
| 4 | `demo_house_b` | Deudas grandes con pólizas y un microcrédito al 51,5 %. | Con pólizas y un microcrédito al 51,5%. | With insurance and a microloan at 51.5%. | «51,5%» (6n.2) |
| 5 | `demo_small_b` | Cinco deudas pequeñas, una sin intereses: la más pequeña primero da victorias rápidas. | Cinco deudas pequeñas: la más pequeña primero da victorias rápidas. | Five small debts: smallest first gives quick wins. |  |
| 6 | `demo_split_b` | La primera deuda en caer cambia según el orden. Miralo en «Revisar mi plan». | El orden cambia cuál cae primero. Miralo en «Revisar mi plan». | The order changes which one falls first. See it in “Review my plan”. |  |
| 7 | `demo_tight_b` | Apenas alcanza para los pagos de las deudas y el salario no da. | Apenas alcanza para los pagos. | It barely covers the payments. |  |
| 8 | `set_demo_hint` | Estás viendo datos de ejemplo. Elegí otro caso para ver cómo cambia el plan y por qué se sugiere cada orden. Lo que hayás cambiado en el ejemplo se reemplaza. | Estás viendo datos de ejemplo. Elegí otro caso para ver cómo cambia el plan. Lo que cambiaste en el ejemplo se reemplaza. | You are looking at sample data. Pick another case to see how the plan changes. Whatever you changed in the sample is replaced. | la de «Más», no la de aj-2 (8f 9) |
| 9 | `set_demo_hint_own` | Para probar la app con otros casos. Cargar un ejemplo reemplaza tus datos: antes tocá «Descargar respaldo», más abajo, y con «Restaurar un respaldo» volvés a lo tuyo. | Cargar un ejemplo reemplaza tus datos: antes tocá «Descargar respaldo», más abajo. Con «Restaurar un respaldo» volvés a lo tuyo. | Loading a sample replaces your data: first tap “Download backup”, below. With “Restore a backup” you get yours back. | «más abajo»: sigue en «Más» (8f 9) |
| 10 | `dh_row` | A la deuda {principal} · intereses {cost} | Bajó {principal} · intereses {cost} | Lowered {principal} · interest {cost} |  |
| 11 | `dh_row_ins` | A la deuda {principal} · intereses y pólizas {cost} | Bajó {principal} · intereses y pólizas {cost} | Lowered {principal} · interest and insurance {cost} |  |
| 12 | `dh_row_extra` | Pago extra: todo fue a la deuda | Pago extra: todo a la deuda | Extra payment: all to the debt |  |
| 13 | `ess_help` | Por ejemplo: comida de la casa (súper, pulpería, feria), casa (alquiler), pasajes y gasolina, recibos (luz, agua, internet, celular), salud, estudio y cuido. Si la casa o algún préstamo ya están en Deudas, no los sumés aquí. | Lo que ya está en Deudas, no lo sumés aquí. | Whatever is already in Debts, do not add it here. |  |
| 14 | `ess_help2` | ¿Y lo de vez en cuando? Si querés, sumalo a lo básico, o anotá los regalos de diciembre en los gastos del año. | Lo de vez en cuando va en los gastos del año. | Once-in-a-while costs go in your yearly costs. |  |
| 15 | `ess_sheet_b` | (no existe) | Casa, comida, pasajes, recibos, salud, estudio y cuido. Con eso sabemos cuánto te queda. | Home, food, transport, bills, health, school and childcare. With that we know what you have left. | clave nueva solo para la hoja: `st_ess_b` sigue en los próximos pasos [65-Q6] |
| 16 | `extra_tip` | Tu plan sugiere {name}: con esa terminás antes. | Te sugiero {name}: terminás antes. | I suggest {name}: you finish sooner. |  |
| 17 | `f_total` | Monto total pagado | Total pagado | Total paid | rótulo del monto grande de yp-3 (6n.10) |
| 18 | `fl_empty` | Todavía no anotaste entradas ni salidas. | Nada anotado todavía. | Nothing logged yet. |  |
| 19 | `fl_start_sub` | Antes de empezar a anotar | Antes de anotar | Before logging |  |
| 20 | `ob_h1hint` | Sumá tarjetas, préstamos, todo. Un número aproximado sirve; después lo podés separar por deuda. | Tarjetas, préstamos, todo junto. Aproximado sirve. | Cards, loans, everything together. A rough number works. |  |
| 21 | `ob_h2hint` | Sumá lo que pagás de tarjetas y préstamos en un mes normal. | Todas juntas, en un mes normal. | All together, in a normal month. |  |
| 22 | `ob_h3hint` | Lo que te llega al mes: salario, pensión, alquileres o lo que sacás de tu negocio. | Salario, pensión, alquileres o tu negocio. | Salary, pension, rent or your business. |  |
| 23 | `ob_h3note` | Si te pagan por quincena, sumá las dos. Si cambia, poné lo de un mes flojo. | Quincena: sumá las dos. Si cambia, poné un mes flojo. | Paid twice a month: add both. If it changes, use a slow month. | el inglés ya es el de la v7.61 (punto 13) |
| 24 | `ob_q2` | ¿Cuánto pagás al mes, en total, a tus deudas? | ¿Cuánto pagás al mes a tus deudas? | How much do you pay toward your debts each month? |  |
| 25 | `ob_reveal_hint` | Arrancamos con un solo total y una tasa de 20 % al año. En Deudas podés separar cada deuda con su tasa real, y en Ajustes, lo básico. | Empezamos con un solo total y una tasa de 20% al año. Después lo separás en Deudas. | We start with one total and a 20% yearly rate. You can split it later in Debts. | «20%» (6n.2) |
| 26 | `ob_reveal_worth` | Tu saldo es información. No dice nada de tu valor. Cada pago que anotés trae horas de vuelta a casa. | Tu saldo es información, no tu valor. Cada pago trae horas de vuelta a casa. | Your balance is information, not your worth. Every payment brings hours back home. |  |
| 27 | `ob_reveal_worth_name` | {name}, tu saldo es información. No dice nada de tu valor. Cada pago que anotés trae horas de vuelta a casa. | {name}, tu saldo es información, no tu valor. Cada pago trae horas de vuelta a casa. | {name}, your balance is information, not your worth. Every payment brings hours back home. |  |
| 28 | `pay_hint_cuo` | Una compra a cuotas no cobra intereses: todo lo que pagás baja lo que debés. | Sin intereses: todo lo que pagás baja la deuda. | No interest: everything you pay lowers the debt. |  |
| 29 | `pay_preview` | Bajan **{principal}** de {name}. Eso son **{hours} horas** a casa. | Bajan **{principal}** de {name}: **{hours} h** a casa. | **{principal}** comes off {name}: **{hours} h** home. | queda en «Me cayó plata extra»; en «Ya pagué» lo reemplazan las cajitas (6n.10) |
| 30 | `prog_sub` | Cada colón que baja tu saldo trae horas a casa. Los intereses y las pólizas no cuentan. | Solo cuenta lo que baja tu saldo, sin intereses ni pólizas. | Only what lowers your balance counts, not interest or insurance. | solo el texto: la hoja del camino no cambia de forma (Q18) |
| 31 | `sh_extra_sub` | Para un pago extra que ya hiciste. Guardar plata para lo básico también es una decisión válida. | Pago extra que ya hiciste. Guardar para lo básico también vale. | Extra payment you already made. Keeping it for essentials is fine too. |  |
| 32 | `sh_pay_sub` | Anotá lo que ya pagaste. Homecoming nunca mueve plata. | Homecoming nunca mueve plata, solo anota. | Homecoming never moves money, it only records. | va al pie de yp-3 (6n.10) |
| 33 | `sh_whatif_sub` | Nada se guarda. Solo mirás qué pasaría. | Nada se guarda. | Nothing is saved. |  |
| 34 | `sh_fund_use_sub` | Para eso está. No es un retroceso. | Para eso está. | That is what it is for. |  |
| 35 | `sh_budget_freed` | Incluye los {freed} de {name}, que ya está en cero. Si lo bajás, terminás más tarde. | Incluye {freed} de {name}, que ya está en cero. Bajarlo alarga el plan. | It includes {freed} from {name}, now at zero. Lowering it makes the plan longer. |  |
| 36 | `sh_budget_freed_many` | Incluye {freed} de deudas que ya están en cero. Si lo bajás, terminás más tarde. | Incluye {freed} de deudas que ya están en cero. Bajarlo alarga el plan. | It includes {freed} from debts now at zero. Lowering it makes the plan longer. |  |
| 37 | `sh_budget_sub` | Tus pagos suman {mins} al mes. ¿Cuánto más podés pagar cada mes, además? | Tus pagos suman {mins} al mes. ¿Cuánto más podés pagar? | Your payments add up to {mins} a month. How much more can you pay? |  |
| 38 | `sh_budget_sub_one_card` | Tu mínimo es {mins} al mes. ¿Cuánto más podés pagar cada mes, además? | Tu mínimo es {mins} al mes. ¿Cuánto más podés pagar? | Your minimum payment is {mins} a month. How much more can you pay? |  |
| 39 | `sh_budget_sub_one_loan` | Tu cuota es {mins} al mes. ¿Cuánto más podés pagar cada mes, además? | Tu cuota es {mins} al mes. ¿Cuánto más podés pagar? | Your installment is {mins} a month. How much more can you pay? |  |
| 40 | `wz0_b` | Anotamos tus deudas una por una y vemos la mejor forma de pagarlas. Son 4 pasos, unos 5 minutos. | 4 pasos, unos 5 minutos. | 4 steps, about 5 minutes. |  |
| 41 | `wz0_need` | Tené a mano la app o los estados de cuenta de tu banco. | Tené a mano tu estado de cuenta. | Keep your statement at hand. |  |
| 42 | `wz0_safe` | Si salís antes de terminar, no se cambia nada. | Si salís antes, no se cambia nada. | If you leave early, nothing changes. |  |
| 43 | `wz1_sub` | Una por una. Números redondos están bien. | Una por una. Redondeado sirve. | One at a time. Rounded is fine. |  |
| 44 | `wz2_h` | ¿Cuánto más podés pagar cada mes, además de esos {mins}? | ¿Cuánto más podés pagar cada mes? | How much more can you pay each month? | sin {mins}: los mínimos van en la cajita del paso 2 (6n.9 f) [aparte de 6e9 A; solo si 65-P4 es A] |
| 45 | `wz2_b` | Lo que pongás de más va a una sola deuda a la vez, y así terminás antes. Si ahora no podés, poné 0: está bien para empezar. | Va a una sola deuda a la vez y terminás antes. Si ahora no podés, poné 0. | It goes to one debt at a time, so you finish sooner. If you can't right now, enter 0. |  |
| 46 | `wz2_b_nz` | Lo que pongás de más va a una sola deuda a la vez, y así terminás antes. | Va a una sola deuda a la vez y terminás antes. | It goes to one debt at a time, so you finish sooner. |  |
| 47 | `wz2_b_one` | Lo que pongás de más baja tu deuda más rápido. Si ahora no podés, poné 0: está bien para empezar. | Baja tu deuda más rápido. Si ahora no podés, poné 0. | It pays your debt down faster. If you can't right now, enter 0. |  |
| 48 | `wz2_b_one_nz` | Lo que pongás de más baja tu deuda más rápido. | Baja tu deuda más rápido. | It pays your debt down faster. |  |
| 49 | `wz3_b` | Es plata guardada para un imprevisto, para que no se vuelva deuda nueva. Empezá con poco: una semana de lo básico, después un mes. Cero también vale por ahora. | Plata guardada para un imprevisto, para que no se vuelva deuda nueva. Empezá con poco; cero también vale. | Money kept for a surprise, so it does not turn into new debt. Start small; zero is fine too. |  |
| 50 | `wz_bal_h` | En la app o el estado de cuenta aparece como «saldo actual» o «saldo total». | Aparece como «saldo actual» o «saldo total». | It shows as “current balance” or “total balance”. |  |
| 51 | `wz_cuo_note` | **Anotala acá solo si no viene en el pago de tu tarjeta.** | **Anotala solo si no viene en el pago de tu tarjeta.** | **Add it only if it's not in your card payment.** |  |
| 52 | `wz_list_edit_h` | Tocá una deuda para editarla. | Tocá una para editarla. | Tap one to edit it. |  |
| 53 | `wz_min_card_h` | Lo menos que el banco te pide pagar este mes. | El mínimo que te piden este mes. | The minimum they ask this month. |  |
| 54 | `wz_min_loan_h` | Lo que pagás cada mes por este préstamo. | Tu cuota de cada mes. | Your installment each month. |  |
| 55 | `wz_type_cuo_h` | Pagás lo mismo cada mes hasta que se acaba. Si cobra intereses, es Préstamo. | Pagás lo mismo cada mes hasta que se acaba. Con intereses, es Préstamo. | You pay the same each month until it ends. With interest, it's a Loan. |  |
| 56 | `wz_type_h` | Tarjeta: el banco te pide un pago mínimo cada mes. Préstamo: pagás una cuota fija. Compra a cuotas: tasa cero o crédito de tienda, sin intereses. | Tarjeta: pago mínimo. Préstamo: cuota fija. Compra a cuotas: sin intereses. | Card: minimum payment. Loan: fixed installment. Installment purchase: no interest. |  |
| 57 | `yv_paid_once` | Pagado ✓ el {date}. Ya no hace falta apartar para este gasto. | Pagado ✓ el {date}. Ya no hay que apartar. | Paid ✓ on {date}. Nothing more to set aside. |  |
| 58 | `yv_paid_year` | Pagado ✓ el {date}. Desde {month} se empieza a apartar para el próximo. | Pagado ✓ el {date}. Volvés a apartar desde {month}. | Paid ✓ on {date}. You start setting aside again from {month}. |  |
| 59 | `yv_start` | Si empezás hoy de cero, necesitás {amount} al mes hasta {month}. | Si empezás hoy de cero: {amount} al mes hasta {month}. | If you start from zero today: {amount} a month until {month}. |  |

Además se quitan dos líneas: `dh_left` y `dv_eb` (6n.9 d).

---

## Notas sobre la revisión independiente 1 (19 oct)

Revisé cada hallazgo contra la fuente antes de cambiar. Los arreglé todos. Dos matices:
- **Hallazgo 4, «con A, la línea de U2 sale de #pHint».** No tiene que ser así: en las dos opciones de 65-P1, `#pHint` puede seguir con la línea de U2 (6n.10 l), y F3 iría en otro elemento. Lo que sí cambia en las dos es `pay_int_over`, que sale afuera por PF6; por eso `modelo_ind_u2.py` va a R1 en cualquier caso (`mathcheck.py` no cambia: revisión 2, C). Y «el aviso de interés calculado queda escondido» pasa también con B (la maqueta Q lo pone adentro del desplegable), no solo con A.
- **Hallazgo 7.** Es cierto que «nombra el botón» y «dice cambiala en Deudas» ya pasan con la v7.64. Pero los textos nuevos de `wi_extra_how` y `apr_note` sí son distintos de los de hoy; la prueba ahora mira el texto entero y así sí falla con la v7.64.
- **Anotar, 65-P2 (mes corto).** Lo resolví sin pregunta (65-Q15), con «lo posterior y lo que se decidió sobre eso manda».
- **Anotar, tip23 y T024.** No puedo mandar avisos (no hago commit): queda dicho en 6n.2 e para el chat de App.

## Notas sobre la revisión independiente 2 (19 oct)

Revisé cada punto contra la fuente. Todos se confirmaron:
- **A.** La v7.64 sí pinta `#nameCard` en Hoy (`index.html` l. 1821). Ahora es 6n.15, con prueba que falla con la v7.64. El coordinador lo decidió sin pregunta: es pedido de Wilmer.
- **B.** `!live` es «ninguna deuda con saldo» (`monthParts()`, `index.html` l. 1755). Arreglado en 6n.4 a, R2 y `t65-p26`. Al releer `monthPayments()` vi además que mi explicación de «Pagadas 3 de 3» sin ✓ («falta lo de más») estaba mal: cada fila ya lleva lo de más. Corregida en 6n.4 c y X29.
- **C.** `mathcheck.py` no cambia; `modelo_ind_u2.py` sí. La pregunta ya no nombra archivos.
- **D.** Cada recomendada dice por qué; la de 65-P5 dice por qué gana a una B concreta.
- **E.** La lista de fotos está al final, con 440 en cada juego (el teléfono de Wilmer es 440 × 956).
- **F.** «Más intereses» se aprueba solo en 65-P2; 65-P3 quedó con seis textos.
- **G, H, I, J, L, M.** Arreglados en 65-Q15 y 6n.5 f (O1a), 6n.9 g (paso 4 mezclado), T5 (singular y ₡0), `t65-p27` («una línea si cabe») y 6n.14 b (`tip05`).
- **K.** 65-P1 dice qué líneas se esconden con B.
- **N.** Queda como nota con foto, sin pregunta: con la fila llevando el pago al mes entero, «Pagadas 3 de 3» sin ✓ es raro, y un mal cálculo casi nunca cambia lo que Wilmer ve.
- **O.** Las B de 65-P2 y 65-P3 ahora son una opción cerrada; todo se contesta con una letra.

## Notas sobre la revisión independiente 3 (19 oct)

Revisé los seis puntos contra `index.html` de la v7.64 (el archivo entero, no la copia sin la línea `const WEBP=`). Todos se confirmaron:
- **1.** `#pHint` muestra F3 solo sin interés calculado (l. 2457 y 2473). Cambié la recomendación de 65-P1 a A y dije por qué.
- **2.** `rem_hint` está en `shMonth()` (l. 1864), la hoja «Pagos de este mes». Corregido en 6n.12 a, 65-P3 y T2.
- **3.** La B de 65-P3 ahora dice qué se ve en ¿Y si…? con las cajitas.
- **4.** El paso 2 ya muestra `wz2_fact`. Rehice 65-P4 con tres opciones (A cajita, B hoy, C frase sin el monto repetido) y el porqué verdadero; T4 dice cuándo se borran las tres claves.
- **5.** La app muestra «36.48%», con punto. 6n.14 a y 65-P5 nombran los tres lugares, `tot_row_guess` incluido. Sumé X32 (punto o coma).
- **6.** La B de 65-P2 dice que también lleva «El mes… no cambia» y que no muestra ₡0.
- **Anotar.** Sumé 65-Q16 (resumen en dos renglones) y 65-Q17 (tres cajitas), cada una con su prueba. Las líneas de código citadas antes venían de la copia sin `const WEBP=` y estaban una menos: las corregí (1821, 1755, 3122, 3139).

## Cómo llegué aquí

- **Supuse** que la base es `proto/v764` tal como está, y que la v7.64 se publica así. Si cambia antes, hay que volver a medir 6n.2 (las 13 claves) y 6n.8.
- **Pesé más** las palabras de Wilmer con fecha (17b, 8f del 17 oct, PF6, LENGUAJE) y lo que él eligió mirando una maqueta (O para Tu mes, el ahorro y los stickers; Q para «Ya pagué») que el plan de Diseño. Donde una maqueta contradice una decisión posterior de la app (D3, D10, 8e.4, 8e 11 B, PF6), va lo de la app.
- **Dudas:**
  - 65-P1: en la versión 3 recomendaba B. La revisión 3 mostró, y lo comprobé en el código, que con B la frase no sale nunca en una deuda con tasa. Ahora recomiendo A. Puede que Wilmer prefiera la maqueta Q tal cual (B).
  - X29 («Pagadas 3 de 3» sin ✓) puede confundir; sigo a la maqueta, pero no lo vio nadie en una foto.
  - T5 la armé leyendo el código de hoy y el de la maqueta; «Me entra más con 0 meses» y «sin cajita de intereses con ₡0» son míos [sin fuente].
  - 6n.15: no medí todavía si, sin la tarjeta del nombre, el pago de Hoy entra entero a 320 × 568 con los datos de ejemplo; lo mide `t65-nombre`.
  - Las 59 claves vienen de cruzar los parches de O y Q con el diccionario; un texto de O que Q cambió se puede haber colado (ya corregí uno, `ob_h3note`).
  - No leí las otras fotos de la tanda ni las NOTAS de N, M y O.
  - No comprobado en iPhone ni en el visor de claude.ai. «Cabe en una línea» es Chromium con Inter y Liberation Sans.
- **Sesgos posibles:** en la versión 1 cambié el número de «Siguiente paso» y puse el estado de Tu mes donde no iba, por leer el plan en vez de la maqueta. Ahora fui a la maqueta en cada punto, pero puede quedar otro así. También tiendo a recomendar lo que menos pruebas rompe.
- **Skills:** revisé la lista. Usé `design:ux-copy` para los textos nuevos (los seis de 65-P3 y «Más intereses») (mismo nombre para lo mismo, el botón con su nombre exacto, verbo al inicio); solo a medias: no generé alternativas, porque casi todos salen de textos que Wilmer ya vio. No aplicaban: `artifact-design` (no es una página), `design-skills:ux-writing` (el mismo trabajo que `ux-copy`), `snagly:i18n-audit` (la paridad la mira `invariantes.py`). No pasé el borrador por `revisor-entrega`: lo hace el chat que me lo pidió (regla 12).

## Fotos que hacen falta

Solo las que hay que hacer o rehacer después de la versión 4; las otras 18 ya están hechas. Una línea por foto. Cada foto lleva adentro la pregunta y la letra (o «nota»). Se arman sobre una copia de la app con el cambio, con el reloj fijo en el 17 oct, en español y de día. El teléfono de Wilmer mide 440 × 956: cada juego lleva 440. Formato: pregunta y opción · pantalla · ancho · tema · datos · estado. Donde solo cambia una parte, el pie dice «lo demás es la v7.64».

**65-P1**
- P1 A-2 · hoja «Ya pagué» · 440 · día · Carro, préstamo con póliza, pago ₡215,000 (los de la pregunta 10 del 17 oct) · «Cambiar intereses o fecha» abierto: F3 afuera, debajo de las cajitas, y adentro la línea «Calculado con tu tasa…».
- P1 B-2 · hoja «Ya pagué» · 440 · día · el mismo Carro · abierto: adentro solo «Calculado con tu tasa…», sin F3 (pie: «con B, en una deuda con tasa, la frase no sale»).

**65-P2**
- P2 A-5 · ¿Y si…? «Pongo un pago extra» · 440 · día · solo compras a cuotas, ₡300,000 · intereses en ₡0: solo «Terminás antes», sin cajita de intereses (o solo «El mes en que terminás todo no cambia.» si no adelanta).
- P2 A-5 · el mismo · 320 · día · igual.

**65-P3 (las B, con las cajitas de ¿Y si…?)**
- P3 B-1 · hoja «Pagos de este mes» · 440 · día · ejemplo «base» · debajo del botón de recordatorios, el texto de hoy («Agrega a tu calendario…»); pie: «lo demás es la v7.64».
- P3 A-1 · la misma hoja · 440 · día · el mismo · el texto 1 nuevo (rehacer: la foto anterior lo ponía en Ajustes).
- P3 B-2 · ¿Y si…? «Pongo un pago extra» · 440 · día · un monto que termina una deuda y sobra · arriba solo «Tarjeta queda pagada.», las cajitas, y abajo la instrucción de hoy («Si te cae esa plata, anotala en Hoy…»).
- P3 B-4 · ¿Y si…? · 440 · día · un monto que termina dos deudas y sobra · arriba solo «Quedan pagadas Tarjeta y Préstamo.», las cajitas y la instrucción de hoy.
- P3 B-5 · ¿Y si…? · 440 · día · un monto que termina todas y sobra · solo «Quedan pagadas todas tus deudas.» y la instrucción de hoy, sin «son tuyos…».
- P3 B-6 · ¿Y si…? · 320 · día · el de B-2 · igual a 320.

**65-P4 (la pregunta cambió)**
- P4 A-1 · Armá tu plan, paso 2 · 440 · día · tres deudas, mínimos ₡35,000 · la cajita «Tus pagos · ₡35,000 · al mes, ya está contado» y «¿Cuánto más podés pagar cada mes?»; pie: «lo demás (la pista `wz2_b` y el campo) es la v7.64».
- P4 A-2 · el mismo · 320 · día · igual.
- P4 B-1 · el mismo · 440 · día · como hoy: «Tus pagos suman **₡35,000** al mes. Eso ya está contado.» y «¿Cuánto más podés pagar cada mes, además de esos ₡35,000?».
- P4 B-2 · el mismo · 320 · día · como hoy.
- P4 C-1 · el mismo · 440 · día · la frase de hoy y la pregunta corta, sin cajita.
- P4 C-2 · el mismo · 320 · día · igual.

**65-P5 (la tasa como se ve: «36.48%»)**
- P5 B-3 · «Debés en total», la tabla · 440 · día · una tarjeta con «No la sé» · «tasa 36.48% al año (el máximo legal cuando la anotaste)»; pie: «lo demás es la v7.64».
- P5 A-3 · la misma tabla · 440 · día · la misma · como hoy, «(el máximo legal)».
- Las fotos de P5 ya hechas, si escriben «36,48%»: rehacerlas con «36.48%», como lo muestra la app; en la hoja de la deuda, pie «lo demás es la v7.64» (el rótulo «TU DEUDA» se quita en la v7.65, 6n.9 d).

**Notas sin pregunta**
- Nota 6n.9 g · Armá tu plan, paso 4 · 440 · día · avalancha, todas las deudas anotadas · la frase corta (`wz4_why_aval`).
- Nota 6n.9 g · el mismo · 440 · día · avalancha con «Faltan de anotar» · la frase larga (`wz4_why_aval_onb`), para ver la diferencia.
- Nota 6n.15 · Ajustes · 440 · día · datos de ejemplo, sin nombre · la fila «Cómo te llamo» y su campo abierto.
- Nota X29 (si la foto ya hecha muestra «Apartá tu ahorro de emergencia»): pie «la fila del ahorro es la de la v7.64; en la v7.65 dice «Ahorro de emergencia»».
