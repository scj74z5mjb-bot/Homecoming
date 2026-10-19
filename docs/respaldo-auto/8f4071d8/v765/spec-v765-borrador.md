# Borrador · spec de la v7.65 «Textos»

**Estado:** borrador para que Wilmer lo apruebe. No se construyó nada. No hay commit ni push. Escrito el 19 oct de 2026.

**Base:** la rama `proto/v764` (spec `docs/HOMECOMING-v7-SPEC.md` y `app/index.html` de esa rama, leídos en una copia del scratchpad). Lo que dice «hoy» es la v7.64.

**Dónde se pega:** el bloque «Texto para pegar» va después de la v7.64 (después de «Decidido por Wilmer el 17 oct (tarde)», P1 a P3) y antes de «## 7. Proceso».

**Por qué «6n» y no «6m».** La v7.63 usó 6m.1 a 6m.15 (con huecos en 6m.12 y 6m.14) y la v7.64 volvió a usar 6m.1, 6m.2, 6m.4, 6m.5, 6m.6 y 6m.13 con otro contenido. Para no chocar otra vez, la v7.65 abre su propio bloque: **6n.1 a 6n.14**.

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
- **[aparte]**: cambia algo que Wilmer ya había aprobado antes.
- **[sin fuente]**: lo propongo yo; no hay palabra de Wilmer ni del plan.

## Fuentes

Leídas, por peso:
1. **Spec vigente** (`proto/v764`): la fila v7.65 del «Orden de construcción» (l. 2169), «Decidido el 17 oct» 8f 10 a 14 (l. 1369–1383), y lo que la v7.64 dejó «para la v7.65»: 6m.2 c y Q18 (hojas con cajitas, l. 2264 y 2416), L32 4b-a y Q12 (O1a, l. 2305 y 2410), L32 5c-c (`rem_hint`, l. 2314), L32 12b-a y 13b-c (tarrito y stickers, l. 2320 y 2323), `mn_paid_nm` en Tu mes (l. 2361), Q10 (l. 2409) y Q20 (l. 2418). También U2 regla 8 (l. 1599), 6l F (l. 815 y 1189), D10 (l. 1076), 8e.4, 8e 11 B y la tasa «No la sé» (l. 1594–1597 y 2195).
2. **Diseño** (rama `origin/claude/investigacion-finerd`): `plan-maquetas-a-app.md` (P25 a P33, choques C1–C32, §1.4), `LENGUAJE.md` (puntos 18, 19, 21, 24, 29, 32, 33 y 34), `DECISIONES.md` (PF6, O10, W2–W5, W13, W36, O1, O4, O6, N58-5, T10, ING), `Q/NOTAS.md` (nota del 13 oct, 11:27 p. m.) y los parches de las maquetas O y Q (`px_` de las dos).
3. **Código** `app/index.html` de la v7.64, sin la línea `const WEBP=`: el diccionario (918 claves por idioma), `shPay()`, `payInt()`, `insLeft()`, `monthPayments()`, `moneyTop()`, `savNext()`, `shFund()`, `vProgress()`, `jarState()`, `achProgText()`, `shBudget()`, `shHist()`, `debtsBlock()`, `shWhatIf()`, `capRate()`.
4. **La tanda de la v7.64** (`/mnt/project-files/app/tanda764/index.html`), preguntas 10 a 14 y su recuadro «SABER».
5. **Dos fotos de la tanda:** p10-B (la hoja «Ya pagué» de un préstamo con póliza) y p13-A (la cajita a 320).
6. **Medidas mías** en Chromium (v7.64, ejemplo «base»): `Esta deuda ya está en cero.` a 320, 360, 390 y 440 px, español e inglés, con Inter y con la letra angosta.

**No leídas (no invento lo que dicen):**
- Las otras fotos de la tanda (solo miré p10-B y p13-A) y sus guiones (`fotos765.py`).
- `N/NOTAS.md`, `M/NOTAS.md` y `O/NOTAS.md` (las cito solo como las cita el plan; por ejemplo, «el inglés de las 131 no lo revisó una persona», M §7).
- La carpeta de tarjetas de O10.
- Las maquetas publicadas en vivo (leí sus parches, no las páginas).
- `docs/ESTADO.md` y `docs/BITACORA.md` de la rama de la app.
- C18 y C19 no tienen fila propia en el libro de Diseño; solo existen en el plan (§4) y en la fila de PM6.

**Lo que no comprobé:** nada en iPhone (SF Pro no está aquí) ni en el visor de claude.ai. Todo lo que diga «cabe» o «un renglón» es Chromium con Inter y Liberation Sans.

## Qué entra y qué no, en corto

**Entra:** P25 (menos texto: 59 claves, anexo A), P26 (estado en cada salida de Tu mes), P27 (cajita «Siguiente paso» del ahorro), P28 (lo que falta en Progreso), P29 («Qué podés mover ›»), P30 («Lo de más, a tus deudas»), P31 («36%» sin espacio), P33 (hoja «Ya pagué» yp-3), tres textos que cambiaron después de la maqueta (`rem_hint`, `wi_extra_how`, `apr_note`) y, si Wilmer dice que sí [65-P4], las cajitas de ¿Y si…?.

**Ya está hecho en la v7.64 (no se construye):** P32 («Esta deuda ya está en cero.» ya va en un renglón), 8f 12 A (la barra del carrusel ya mide 4 px) y la parte de 8f 14 A que es de Deudas y de Pagos (`f2_list`, `f2_one`, `e3_pct`, `mp_to_pay`, `mn_paid_nm` ya están en el diccionario).

**No entra:** la bienvenida de las maquetas, Ajustes aj-2 y el respaldo, la hoja del camino con cajitas, «Por día» y «Por semana» (v7.66), la franja grande de «Ya pagué» (Q20), «Pagado ✓» (Q10), el panel W6. Lista completa al final.

---

## Texto para pegar: «## 6n, v7.65 · Textos»

> Aprobado por Wilmer el ___ (hora CR), en ___: «___».
>
> Base: el plan de Diseño `docs/investigacion/2026-10-12/plan-maquetas-a-app.md` (Fase 2, P25 a P33), `LENGUAJE.md` (las palabras de Wilmer), `DECISIONES.md` y lo que la v7.64 dejó para la v7.65. Sin cambio de diseño: solo textos y la hoja «Ya pagué». La matemática no cambia; lo que muestra la hoja «Ya pagué» se revisa en xhigh aparte (R1 a R7).

### 6n.1 · Cómo entra un texto de las maquetas (plan §1.4; regla 7)

- **a.** Ninguna clave `px_` entra al diccionario. El texto aprobado reemplaza al de la clave de la app que ya existe.
- **b.** Si una clave vieja ya no se usa en ningún lado, se borra en el mismo commit (en los dos idiomas).
- **c.** Ninguna clave vacía. Si la maqueta deja un texto vacío (`px_dh_left`), la línea se quita del código, no se deja en blanco [65-Q7].
- **d.** Español e inglés en el mismo commit, 1:1 (la prueba de paridad lo mira).
- **e.** Nada de frases armadas con pedazos. Donde la maqueta pega dos frases (`px_wi_paid1` + «␠» + `px_wi_spill`), la app usa una clave con la frase entera (6n.11 d).
- **f.** Los nombres de deudas que van dentro de un texto (`{name}`, `{names}`, `{next}`) pasan por `esc()` (regla 6), aunque la maqueta no lo haga.
- **g.** El inglés entra como lo dejó la maqueta. Nadie lo revisó todavía (M/NOTAS §7, citado por el plan); Marco lo revisa «una vez, al final» (libro, fila ING).

### 6n.2 · «36%» sin espacio (P31; N58-5 «b»; O10 A)

- **a.** En español, el porcentaje va pegado al número: «36%», «20% al año», «36,48%». Wilmer, N58-5: «b — 36% es lo que habíamos decidido, no sé por que el porcentaje tiene ese espacio»; O10 A (13 oct, tarjeta `dis-o10-36`): «sin espacio en todos».
- **b.** Son **13 claves** en la v7.64 (el plan dice 19; medí 13, porque algunas cambiaron después): `apr_note`, `demo_cards_b`, `demo_cuotas_b`, `demo_house_b`, `ob_reveal_hint`, `pay_int_est_assumed`, `pay_int_est_card`, `pay_int_est_guess`, `pay_int_est_loan`, `st_rate_b`, `tip05`, `tip23`, `wz_rate_unknown_h`. En inglés ya no hay ninguna.
- **c.** `f_apr` («Tasa anual %») es un rótulo sin número: se queda.
- **d.** De paso, `tip23` lleva «₡100 000» y «₡3 000» con espacios. Pasan a «₡100,000» y «₡3,000», como el resto de la app (PF6: «los números siempre con comas»). X20.
- **e.** Cuatro de esas claves son de U2 (6 oct) y una es de 6l A F1: cambia solo el espacio, nada más de la frase.

### 6n.3 · «Lo de más, a tus deudas» (P30; O6 «c»; 8f 11 B)

- **a.** `f_budget`, en la hoja «Cuánto pago al mes» (`shBudget()`): «Lo de más, al mes» pasa a **«Lo de más, a tus deudas»**. O6 «c» (9 oct).
- **b.** En inglés, **«Extra, toward your debts»**. 8f 11 B (17 oct): es una excepción a 6l F **solo para este rótulo**; en el resto de la app el inglés sigue diciendo «what you add on top» [65-Q12].

### 6n.4 · Tu mes: el estado de cada salida (P26; L32 2c; O4 «c»; C7)

- **a.** La fila de deudas de «Cuando te pagan, en este orden» (`moneyTop()`) dice su estado a la derecha: **«Por pagar»** (`mp_to_pay`) cuando no hay ningún pago del mes, **«Pagadas {n} de {m}»** (`mn_paid_nm`) cuando hay algunos, y **«Pagadas este mes ✓»** (`mn_o_debts_done`) cuando están todas.
- **b.** Qué cuenta como pagada: una deuda cuenta con el pago del mes completo; con un pago a medias, no. Es la regla que el plan propone (`monthDone`, 6l T, regla 4); hoy `debtsDone` ya cuenta así. {m} son las deudas que tienen pago este mes. **[Revisión R2]**
- **c.** La fila del ahorro dice **«Por apartar»** (clave nueva `mn_o_fund_to`, O4 «c») hasta que lo apartado llega a lo del mes, y **«Apartado ✓»** (`mn_o_fund_done`, ya existe) cuando llega. Con un apartado a medias sigue «Por apartar» [65-Q8].
- **d.** El nombre de la fila, `mn_o_fund`, pasa de «Apartá tu ahorro de emergencia» a **«Ahorro de emergencia»** / «Emergency savings». L32 2c: «cambiemos el texto de aparta y mejor que sea solo Ahorro de emergencia». La línea de abajo (`mn_o_fund_s`) no cambia.

### 6n.5 · La cajita «Siguiente paso» del ahorro (P27; L32 4b; O1 «a»; W3 «a»; 8f 13 A)

- **a.** En Tu plata, la cajita `savNext` ya existe (v7.64, rótulo `sav_next_eb` «Siguiente paso»). Hoy su número es el monto del paso. Pasa a decir lo que falta: **«faltan {amount}»** (`sav_miss`) y el mes en que llegás.
- **b.** Cuando cabe, va en una línea con «·»: **«faltan {amount} · {month}»** (`sav_miss_when`). Cuando no cabe, en dos renglones y sin «·»: arriba «faltan {amount}», abajo el mes. 8f 13 A (17 oct). Se decide al abrir y al girar, como la densidad (6m.3), no al bajar [65-Q13].
- **c.** {amount} y {month} salen de la misma cuenta que `sav_goal`: lo que falta es `Math.ceil(paso − ahorro)` y el mes es el de `{when}`. **[Revisión R3]**
- **d.** El mes corto: ver [65-P2]. La maqueta dice «ago 2027» sin punto; la app, desde 8e 11 B, dice «ago.» y «sept.».
- **e.** La frase larga (`sav_goal`) se queda en la hoja del ahorro, no en la cajita.
- **f.** La hoja «Agregué» (`shFund('add')`) lleva debajo del título **«Cualquier monto cuenta.»** / «Any amount counts.» (clave nueva `sh_fund_add_sub`). W3 «a» (10 oct). La de «Usé» se acorta a «Para eso está.» (anexo A, `sh_fund_use_sub`).
- **g.** Si el ahorro ya llegó al último paso, la cajita sigue como hoy (sin «faltan»).

### 6n.6 · Lo que falta, en Progreso (P28; L32 12b y 13b; W13 «a»; 8f 14 A)

- **a.** El tarrito dice **«Faltan {n} h para {name}.»** y, con 1, **«Falta 1 h para {name}.»** (claves nuevas `jar_left` y `jar_left_one`). Reemplazan a `jar_l` + `jar_sub` / `jar_sub_one`, que se borran. {n} es el mismo «left» de `jarState()`. L32 12b: «una frase con lo que falta y la barra en la fila».
- **b.** Debajo de cada sticker que sigue, en la tira de Progreso y en la hoja del sticker, va lo que falta, en minúscula. L32 13b: «lo que falta, en minúscula». Una clave por caso:
  - al día (racha de meses): «falta 1 mes» / «faltan {n} meses» (`ach_miss_mo_one`, `ach_miss_mo`);
  - ahorro (1, 2 y 3 meses): «faltan {amount}» (`ach_miss_amt`);
  - pagos extra: «falta 1 pago» / «faltan {n} pagos» (`ach_miss_pay_one`, `ach_miss_pay`);
  - horas: «falta 1 h» / «faltan {n} h» (`ach_miss_h_one`, `ach_miss_h`).
- **c.** Los grupos sin avance (arranque, libre, sorpresa) no llevan línea, igual que hoy.
- **d.** El sticker que es la misma meta del tarrito no lleva línea: ya lo dice el tarrito (plan P28).
- **e.** El álbum y Hoy siguen diciendo lo que llevás («{have} de {need} h», `ach_prog_h`). C8 del plan. [65-Q10]
- **f.** Los números de cada línea salen de lo que ya calcula `achProgText()`: falta = meta − lo que llevás. El del ahorro es el mismo monto que la cajita de 6n.5 cuando el paso es el mismo. **[Revisión R3 y R4]**

### 6n.7 · «Qué podés mover ›» (P29; L32 6b; 8f 14 A)

- **a.** Cuando no alcanza («No alcanza por», `mn_short`), dentro de Tu mes va una fila-puerta **«Qué podés mover ›»** (`mv_h`).
- **b.** Abre una hoja con tres puertas: **«Bajar el ahorro al mes»** (`mv_fund`, abre la hoja del ahorro), **«Bajar lo de más»** (`mv_budget`, abre «Cuánto pago al mes» en el campo de lo de más) y **«Revisar lo básico»** (`mv_ess`, abre lo básico). Siempre las tres, aunque el ahorro o lo de más estén en 0. L32 6b: «tres puertas» [65-Q9]. X16.
- **c.** La hoja termina con **«Si ni así alcanza, hablá con quien te prestó antes de atrasarte.»** (`mv_talk`). Es la segunda frase de `r_short_b` (6l T6), entera, en su propia clave.
- **d.** Se va el consejo corto de arriba: `r_short_b` deja de mostrarse en `#mnShortTip` y se borra.
- **e.** «No alcanza por» y el monto no cambian. **[Revisión: no]** (no hay cuenta nueva).

### 6n.8 · «Esta deuda ya está en cero.» (P32; W2 «b»)

- **a.** Ya se cumple en la v7.64: un renglón en la lista y en el carrusel a 320, 360, 390 y 440 px, español e inglés, con las dos letras (medido en Chromium; no comprobado en iPhone). No se construye nada. X23.
- **b.** Queda una prueba de regresión (no puede fallar con la v7.64; se dice así).

### 6n.9 · Menos texto (P25; LENGUAJE 19)

- **a.** Las hojas, la bienvenida de hoy y Armá tu plan llevan los textos reducidos de las maquetas. LENGUAJE 19: «los textos reducidos todos queda super». Son **59 claves** (anexo A, con el texto de hoy, el nuevo y el inglés).
- **b.** «¿Cuál me conviene?» se queda igual. LENGUAJE 19: «la de cual me conviene no necesita cambios».
- **c.** La bienvenida es «la de hoy» (LENGUAJE 29). El nombre se sigue preguntando con el texto de siempre, «¿Cómo te gustaría que te llame?» y `ob_name_hint` (Wilmer, Q/NOTAS, 13 oct, 11:27 p. m.). `px_ob_name_q` y `px_ob_name_hint` no entran.
- **d.** Se quitan dos líneas que la maqueta deja vacías: «Te queda…» en la hoja de la deuda (`dh_left`) y el rótulo de arriba de la hoja de la deuda (`dv_eb`) [65-Q7].
- **e.** `st_ess_b` la usan los próximos pasos y la hoja de lo básico. Solo la hoja cambia: clave nueva `ess_sheet_b` («Casa, comida, pasajes, recibos, salud, estudio y cuido. Con eso sabemos cuánto te queda.»). Los próximos pasos siguen con `st_ess_b` [65-Q6].
- **f.** `wz2_h` pierde el «{mins}»: «¿Cuánto más podés pagar cada mes?». Los mínimos pasan a una cajita debajo: «{mins} al mes, ya está contado» (`wz2_counted`, de la maqueta). **[aparte]**: 6e9 A (28 sep) aprobó la pregunta con «además de esos {mins}». X26.
- **g.** El paso 4 (`wz4_why_*`) no cambia hasta [65-P3]: la maqueta cubre 8 de unas 52 ramas.
- **h.** `wz5_change` («Podés cambiarlo en Deudas.») se queda como hoy [65-Q11].
- **i.** Ningún texto de 6n.9 toca números. **[Revisión: no]**, salvo `f_total` y `sh_pay_sub`, que son de la hoja «Ya pagué» (6n.10).

### 6n.10 · La hoja «Ya pagué» yp-3 (P33; LENGUAJE 21 y 24; W4 «c»; PF6; 8f 10 B)

- **a.** Arriba, el nombre de la deuda y el monto grande del pago, con el rótulo **«Total pagado»** (`f_total`). LENGUAJE 24: «yp-3 es la que me gusta».
- **b.** Debajo, dos cajitas: **«Bajó la deuda»** (`dh_principal`) y **«Horas a casa»** (`dh_hours`). En columna a 320 (foto p13-A, 6m.3). Reemplazan la línea `pay_preview` (`#pPrev`).
- **c.** Los números de las cajitas son los mismos que hoy da `pay_preview`: lo que baja = el mínimo entre (total − intereses − pólizas) y el saldo; las horas = `hoursAdd()` de eso. Con pólizas, cuenta `insLeft()` (8e.4), no `d.ins` como la maqueta [65-Q2]. **[Revisión R1]** X4.
- **d.** Los intereses, las pólizas y la fecha van detrás de **«Cambiar intereses o fecha»** (`yp_more`; en compras a cuotas, **«Cambiar la fecha»**, `yp_more_cuo`). Cerrado, dice el resumen: **«Intereses {interes} · {date}»** (`yp_sum`), **«Intereses y pólizas {interes} · {date}»** (`yp_sum_ins`) o **«Fecha: {date}»** (`yp_sum_cuo`). {interes} es intereses + pólizas; {date}, la fecha larga. **[Revisión R1]**
- **e.** Los campos se llenan solos con el interés calculado de U2 (PF6, 12 oct: «Se llenan solas»). Nada de «—» en los campos (W5 «a» era para la maqueta) [65-Q1]. X5.
- **f.** **«Este pago no alcanza…»** (`pay_int_over`) va a la vista, debajo del monto grande, aunque «Cambiar intereses o fecha» esté cerrado. PF6: «aprobada, con la frase «Este pago no alcanza…» a la vista, no dentro de «Cambiar intereses o fecha»». También van ahí, debajo del monto, `pay_bad` y el aviso de «debe» (`overMsg`) [65-Q4]. X6 y X7.
- **g.** La frase F3 (`pay_hint`): **«Lo que pagás por encima de los intereses baja tu deuda y trae horas a casa.»** / «What you pay above the interest lowers your debt and brings hours home.». W4 «c» (10 oct) y 8f 10 B (17 oct): «queda como está… Sin texto nuevo. Se sabe que no es exacta con póliza o comisión (₡126,833 dicho contra ₡108,833 real)». Dónde y cuándo se ve: [65-P1]. X2 y X3.
- **h.** En compras a cuotas, la frase es `pay_hint_cuo` reducida (anexo A): «Sin intereses: todo lo que pagás baja la deuda.».
- **i.** El botón **«Anotar el pago»** (`confirm_pay`) en albaricoque (6m.10) y al pie **«Homecoming nunca mueve plata, solo anota.»** (`sh_pay_sub`, anexo A). Así está en la foto p10-B.
- **j.** No cambian los ids ni las acciones: `pTotal`, `pInt`, `pIns`, `pDate` y `data-action="pay-confirm"` (las pruebas de U2 los usan) [65-Q3].
- **k.** Lo que se guarda al anotar es idéntico a la v7.64 (mismo registro, mismos campos, mismo saldo). Solo cambia lo que se ve. **[Revisión R1]**
- **l.** No entran: «Pagado ✓» (Q10), la franja grande de arriba (Q20, su propio spec) ni el panel W6.

### 6n.11 · ¿Y si…? con cajitas (6m.2 c y Q18; LENGUAJE 18) — solo si [65-P4] es A

- **a.** La v7.64 no le puso cajitas a ¿Y si…? (`shWhatIf()`). LENGUAJE 18: «me encanta como se ve».
- **b.** Cada escenario lleva sus cajitas con los rótulos de la maqueta («Te quedan», «Alcanzan para», «Tu ahorro cubre», «Sale de tus pagos», «Terminás después», «Más al mes», «Va al plan», «Para vos», «Terminás antes», «Menos intereses»; lista en Textos, tabla T3).
- **c.** La maqueta no tiene la rama en que los intereses **suben** (las ramas `_more` de la app, por ejemplo `wi_extra_gain_more`). Esa rama lleva **«Más intereses»** / «More interest» [nuevo · sin aprobar].
- **d.** Las frases que la maqueta pega van en una clave entera cada una (6n.1 e): cinco combinaciones (tabla T4).
- **e.** Los números salen de la misma `simulate` de hoy, no de la maqueta (la maqueta usa la de la v7.57). Ninguna rama nueva de la cuenta. **[Revisión R5]**
- **f.** Commit propio, después de todo lo demás. Si la revisión encuentra una rama que no calza, ¿Y si…? se queda con frases y se dice.

### 6n.12 · Tres textos que cambiaron después de la maqueta (plan P25, «medido»)

- **a.** `rem_hint` (Ajustes, recordatorios): hoy dice «Agrega a tu calendario…» (sin voseo). La maqueta dice «el día que te pagan»; la app dice «el día de pago» (D3). Texto nuevo, con voseo y con «el día de pago» [nuevo · sin aprobar]. X9.
- **b.** `wi_extra_how` (¿Y si…?): la maqueta manda a «¿Te cayó plata extra?», pero desde D10 el botón dice «Anotar un pago extra». Texto nuevo con el nombre del botón de hoy [nuevo · sin aprobar]. X8.
- **c.** `apr_note`: la maqueta dice «tocá «Cambiar»», pero esa nota sale en Hoy, donde no hay botón «Cambiar», y en la hoja de la deuda, donde sí. Dos claves: `apr_note` (Hoy, «cambiala en Deudas») [nuevo · sin aprobar] y `apr_note_sh` (hoja de la deuda, el texto de la maqueta con «36%» pegado). X10.

### 6n.13 · Lo de 8f que ya está hecho

- **a.** 8f 12 A: la barra del carrusel de Deudas sigue en 4 px. Ya es así en la v7.64 (`.dcar-bar{height:4px}`). Nada que hacer. X24.
- **b.** 8f 14 A: de los 19 textos, los de Deudas y Pagos ya están (`f2_list`, `f2_one`, `e3_pct`, `mp_to_pay`, `mn_paid_nm`). Entran en la v7.65 los de 13b, el tarrito, «Siguiente paso ›», «Qué podés mover ›» y sus tres puertas. Los de «Por día» («Por día», «del mes, parejo», «{n} días · 1 día», «hasta el {payday}») quedan aprobados para la v7.66 y no entran.

### 6n.14 · La tasa de «No la sé» y el tope (T10) — no entra

- **a.** `st_rate_b` y `dv_apr_guess` dicen «el máximo legal». Es cierto hasta el 31 dic de 2026 (`RATE_CAP_HASTA`). En enero el BCCR publica otro tope y una deuda guardada con 36,48% ya no sería «el máximo». Wilmer, T10: «pensemos en como se lo explicamos a la gente no? luego la mate no se ve bien. pensemos.». Ver [65-P6]. X21.
- **b.** La v7.65 solo quita el espacio del % (6n.2). No cambia la frase.

### Orden de los commits [65-Q14]

Un commit por punto, cada uno con su prueba vista fallar con la v7.64:
6n.2 → 6n.3 → 6n.4 → 6n.5 → 6n.6 → 6n.7 → 6n.8 (solo la prueba) → 6n.9 → 6n.12 → 6n.10 → 6n.11 (si entra) → caché `homecoming-v7.65`.
Lo más riesgoso (la hoja «Ya pagué» y ¿Y si…?) va al final, para que la revisión en xhigh lo mire sobre lo demás ya quieto.

---

## Pruebas

Cada prueba nueva tiene que fallar con la v7.64 (salvo la de 6n.8, que se dice). Las escribe otro agente que no construye, con este spec y sin ver el código nuevo.

| Prueba | Qué mira | Falla con la v7.64 porque… |
|---|---|---|
| `v765/t65-p31.py` | Ninguna clave ES con «␠%» salvo rótulos sin número; las 13 claves dicen «36%», «20%», «36,48%»; `tip23` con comas. | hoy hay 13 con espacio. |
| `v765/t65-p30.py` | `f_budget` en la hoja «Cuánto pago al mes», ES y EN. | hoy dice «Lo de más, al mes» / «On top, a month». |
| `v765/t65-p26.py` | Tu mes con 0, 1 de 3, 3 de 3 deudas pagadas; un pago a medias no cuenta; ahorro sin apartar, a medias y completo; la fila dice «Ahorro de emergencia». Reloj fijo. | hoy no hay «Por pagar» ni «Pagadas {n} de {m}» en Tu mes. |
| `v765/t65-p27.py` | La cajita dice «faltan {amount}» y el mes; a 390 en una línea con «·»; a 320 en dos sin «·» (las dos letras); el monto es igual al de `sav_goal`; «Cualquier monto cuenta.» en «Agregué». | hoy la cajita dice el monto del paso. |
| `v765/t65-p28.py` | Tarrito «Faltan {n} h para…» y «Falta 1 h…»; una línea por grupo con avance; ninguna en el sticker del tarrito; el álbum sigue con «{have} de {need}». | hoy dice «Tu tarrito hacia…» y no hay líneas de «falta». |
| `v765/t65-p29.py` | Sin alcanzar: fila «Qué podés mover ›», tres puertas, cada una abre su hoja, la frase final; `#mnShortTip` ya no está. Alcanzando: no hay fila. | hoy está `r_short_b` y no hay fila. |
| `v765/t65-p25.py` | Las 59 claves del anexo A en ES y EN; `dh_left` y `dv_eb` fuera; ninguna `px_`; ninguna vacía; «¿Cuál me conviene?» y `ob_name_q` iguales. | hoy están los textos largos. |
| `v765/t65-nuevos.py` | `rem_hint` con voseo y «el día de pago»; `wi_extra_how` nombra «Anotar un pago extra»; `apr_note` en Hoy sin «tocá «Cambiar»» y `apr_note_sh` en la hoja. | hoy dicen otra cosa. |
| `v765/t65-p33.py` | Al menos 36 casos (los de `q-pf6-mate`): tarjeta, préstamo con y sin póliza, compra a cuotas, ₡ y $, pago bajo los intereses, pago mayor que el saldo, N2. Las cajitas dan los mismos números que el `pay_preview` de la v7.64; el registro guardado es idéntico byte a byte; «Este pago no alcanza…» se ve con «Cambiar intereses o fecha» cerrado; ids y acción iguales; 320 en columna. | hoy no hay cajitas ni `yp_more`. |
| `v765/t65-wi.py` (si [65-P4] A) | Cada rama de ¿Y si…? muestra su cajita, la de «Más intereses» incluida; las frases unidas son una clave; los números son los de hoy. | hoy no hay cajitas. |
| `v765/t65-p32.py` | «Esta deuda ya está en cero.» en un renglón a 320–440, ES y EN, dos letras. | **no falla**: ya pasa con la v7.64. Es solo de regresión. |

**Siempre:** `invariantes.py` (paridad 1:1), una búsqueda de `(?<` (ninguna), `esc()` en los nombres de 6n.11, `botonestest.py` y `margenestest.py` en ES y EN con las dos letras, `letratest.py`, `mathcheck.py` sin cambios (la cuenta no se toca), y la suite completa. Caché `homecoming-v7.65`.

**Pruebas que buscan textos que cambian y hay que poner al día (en el mismo commit que el texto):**
- «Apartá tu ahorro»: `rtest.py`, `letratest.py` (la regla de «2 renglones a 320» deja de aplicar: el nombre nuevo cabe en uno; X19).
- «Solo el resto» / `pay_hint`: `v759test.py`, `modelo_ind_u2.py`.
- «Tu tarrito hacia»: `achtest.py`.
- «Podés bajar el ahorro» / `r_short_b`: `ttxttest.py`.
- «Supuse un»: `v764/q06.py`, `v764/textos_v763.json`.
- `ach_prog`: `achtest.py`, `textos_v763.json`. «Agrega a tu calendario»: `textos_v763.json`.
- «36 %»: `v758b.py`, `ysicuotas`, `v760b`, `v761test.py`, `lista6l` (l17), `qtest`, `ttxttest.py`, `cuotastest.py`, `v760test.py`, `v761rev`, `v759test.py`, `fechaquieta_ref`, `v758test.py`, `rev761/*`.
- «20 %»: `ntest`, `lista6l` (l06, l08, l26), `v764test.py`, `iniciotest`, `ttxttest.py`, `cambiartest.py`, `v759test.py`, `v764/q06.py`, `q01`.
- `#pPrev`: `v758test.py` (l. 184, 205 y 893; la 893 espera «Zapatos debe ₡100,000.»), `v725test.py` (l. 323), `campostest.py` (l. 195). Pasan a leer las cajitas y el aviso de debajo del monto.

---

## Textos

### T1 · Aprobados, entran tal cual

| Clave | ES | EN | Por qué / fuente |
|---|---|---|---|
| `pay_hint` | Lo que pagás por encima de los intereses baja tu deuda y trae horas a casa. | What you pay above the interest lowers your debt and brings hours home. | W4 «c» (10 oct); 8f 10 B (17 oct): «queda como está… Sin texto nuevo». Dónde: [65-P1]. |
| `f_budget` | Lo de más, a tus deudas | Extra, toward your debts | O6 «c» (9 oct); 8f 11 B (17 oct), excepción a 6l F solo aquí. |
| `mn_o_fund` | Ahorro de emergencia | Emergency savings | L32 2c: «mejor que sea solo Ahorro de emergencia». |
| `mn_o_fund_to` (nueva) | Por apartar | To set aside | O4 «c». |
| `mp_to_pay`, `mn_paid_nm` (ya existen) | Por pagar · Pagadas {n} de {m} | To pay · Paid {n} of {m} | 8f 14 A (17 oct): «19 textos aprobados tal cual». Se usan también en Tu mes. |
| `sav_miss` (nueva) | faltan {amount} | {amount} to go | 8f 14 A. |
| `sav_miss_when` (nueva) | faltan {amount} · {month} | {amount} to go · {month} | 8f 13 A: «una línea con «·» cuando cabe». |
| `jar_left` / `jar_left_one` (nuevas) | Faltan {n} h para {name}. · Falta 1 h para {name}. | {n} h to go for {name}. · 1 h to go for {name}. | 8f 14 A; L32 12b. |
| `ach_miss_amt` (nueva) | faltan {amount} | {amount} to go | 8f 14 A; L32 13b. |
| `ach_miss_pay_one` / `ach_miss_pay` | falta 1 pago · faltan {n} pagos | 1 payment to go · {n} payments to go | 8f 14 A. |
| `ach_miss_h_one` / `ach_miss_h` | falta 1 h · faltan {n} h | 1 h to go · {n} h to go | 8f 14 A. |
| `ach_miss_mo_one` / `ach_miss_mo` | falta 1 mes · faltan {n} meses | 1 month to go · {n} months to go | W13 «a» (ES). El inglés viene de la maqueta O, sin revisar por una persona. |
| `mv_h` (nueva) | Qué podés mover | What you can move | 8f 14 A («Qué podés mover ›»; el «›» es de la fila, no del texto). |
| `mv_fund` / `mv_budget` / `mv_ess` | Bajar el ahorro al mes · Bajar lo de más · Revisar lo básico | Lower monthly savings · Lower what you add on top · Review your essentials | 8f 14 A. |
| `mv_talk` (nueva) | Si ni así alcanza, hablá con quien te prestó antes de atrasarte. | If it still falls short, talk to whoever lent you the money before you fall behind. | Es la segunda frase de `r_short_b` (6l T6), entera. |
| `sh_fund_add_sub` (nueva) | Cualquier monto cuenta. | Any amount counts. | W3 «a» (10 oct). El inglés es de la maqueta O. |
| `yp_more` / `yp_more_cuo` (nuevas) | Cambiar intereses o fecha · Cambiar la fecha | Change interest or date · Change the date | Maqueta Q, yp-3; LENGUAJE 24 «yp-3 es la que me gusta»; plan P33. |
| `yp_sum` / `yp_sum_ins` / `yp_sum_cuo` (nuevas) | Intereses {interes} · {date} · Intereses y pólizas {interes} · {date} · Fecha: {date} | Interest {interes} · {date} · Interest and insurance {interes} · {date} · Date: {date} | Maqueta Q; LENGUAJE 24; foto p10-B. |
| `apr_note_sh` (nueva) | Supuse {rate}% al año. Si sabés tu tasa, tocá «Cambiar». | I assumed {rate}% a year. If you know your rate, tap “Change”. | Maqueta (LENGUAJE 19) con «%» pegado (N58-5). Solo en la hoja de la deuda, que sí tiene «Cambiar». |
| `tip23` | Con 36% de interés al año, cada ₡100,000 de deuda generan cerca de ₡3,000 de intereses al mes. | (igual que hoy) | N58-5 y PF6 («los números siempre con comas»). |
| 13 claves de 6n.2 | solo «␠%» → «%» | sin cambio | N58-5 «b»; O10 A. |
| 59 claves del anexo A | ver anexo | ver anexo | LENGUAJE 19: «los textos reducidos todos queda super». Una es [aparte] (`wz2_h`, X26). |

### T2 · Nuevos, necesitan el sí de Wilmer [nuevo · sin aprobar]

| Clave | ES | EN | Por qué |
|---|---|---|---|
| `rem_hint` | Un recordatorio por deuda (2 días antes y el mismo día) y otro el día de pago. Si cambiás tus deudas, tocalo otra vez. | One reminder per debt (2 days before and on the day) and one on payday. If you change your debts, tap it again. | Es la maqueta con «el día de pago» (D3) en vez de «el día que te pagan». Hoy dice «Agrega» sin voseo. |
| `wi_extra_how` | Anotalo en Hoy, en «Anotar un pago extra», una vez por deuda: {parts}. | Log it on Today, in “Log an extra payment”, once per debt: {parts}. | La maqueta nombra «¿Te cayó plata extra?», que ya no existe (D10). |
| `apr_note` | Supuse {rate}% al año. Si sabés tu tasa, cambiala en Deudas. | I assumed {rate}% a year. If you know your rate, change it in Debts. | Sale en Hoy, sin botón «Cambiar». |
| `wi_more_int` | Más intereses | More interest | La rama en que los intereses suben; la maqueta no la tiene (solo si [65-P4] A). |
| `wi_c_paid1_fund` | {name} queda pagada. Los otros {rest} son tuyos: ponelos en tu ahorro. | {name} gets paid off. The other {rest} is yours: put it in your savings. | Regla 7: una clave por combinación (solo si [65-P4] A). |
| `wi_c_paid1_next` | {name} queda pagada. Los otros {rest} van a {next}. | {name} gets paid off. The other {rest} goes to {next}. | Ídem. |
| `wi_c_paidn_fund` | Quedan pagadas {names}. Los otros {rest} son tuyos: ponelos en tu ahorro. | {names} get paid off. The other {rest} is yours: put it in your savings. | Ídem. |
| `wi_c_paidn_next` | Quedan pagadas {names}. Los otros {rest} van a {next}. | {names} get paid off. The other {rest} goes to {next}. | Ídem. |
| `wi_c_all_fund` | Quedan pagadas todas tus deudas. Los otros {rest} son tuyos: ponelos en tu ahorro. | All your debts get paid off. The other {rest} is yours: put it in your savings. | Ídem. |

Cada frase de las combinaciones ya la vio Wilmer en la maqueta; lo nuevo es pegarlas en una sola clave. En la app, {name}, {names} y {next} van con `esc()` y en `<strong>` como la maqueta.

### T3 · Rótulos de ¿Y si…? (de la maqueta; LENGUAJE 18 y 19) — solo si [65-P4] A

`wi_left` Te quedan / You have left · `wi_lasts` Alcanzan para / Enough for · `wi_of_ess` de lo básico / of essentials · `wi_cover` Tu ahorro cubre / Your savings cover · `wi_cover_t` Tu ahorro lo cubre entero. El plan no se mueve. / Your savings cover it all. The plan does not move. · `wi_rest` Sale de tus pagos / Comes out of your payments · `wi_later` Terminás después / You finish later · `wi_same` El mes en que terminás todo no cambia. / The month you finish everything stays the same. · `wi_more` Más al mes / More a month · `wi_plan` Va al plan / Goes to the plan · `wi_yours` Para vos / For you · `wi_sooner` Terminás antes / You finish sooner · `wi_int` Menos intereses / Less interest · `wi_goes` Va a {name}. / It goes to {name}. · `wi_paid1` {name} queda pagada. / {name} gets paid off. · `wi_paidn` Quedan pagadas {names}. / {names} get paid off. · `wi_all` Quedan pagadas todas tus deudas. / All your debts get paid off. · `wi_job_sub` lo básico y tus pagos / essentials and your payments · `wi_job_t` Pagás solo lo básico y tus pagos, sin nada de más. Hablá con el banco antes de fallar un pago: casi siempre quedan más opciones. / You pay only essentials and your payments, nothing extra. Talk to your bank before you miss a payment: there are almost always more options.

(Si una de estas ya existe con otro nombre en la app, se reusa la clave de la app con el texto nuevo; 6n.1 a.)

### T4 · Claves que se borran

`jar_l`, `jar_sub`, `jar_sub_one`, `r_short_b`, `dh_left` y `dv_eb` (si no se usan en otro lado; se mira con una búsqueda antes de borrar), y `pay_preview` si las cajitas la reemplazan del todo. Ninguna `px_`.

---

## Para la revisión de la matemática (xhigh, aparte)

La v7.65 no cambia `simulate` ni ninguna cuenta. Pero la hoja «Ya pagué» y ¿Y si…? muestran números de otra forma, y eso se revisa en un chat aparte en xhigh (regla de Wilmer, T017 y T019), antes de mostrarle nada:

- **R1 · yp-3.** Las cajitas «Bajó la deuda» y «Horas a casa» dan lo mismo que el `pay_preview` de la v7.64: `k = min(total − intereses − pólizas, saldo)` y `hoursAdd(k)`. Con pólizas, `insLeft()` (8e.4). Casos: N2, compras a cuotas, $, pago bajo los intereses, pago mayor que el saldo, pólizas que se acaban. El resumen cerrado suma intereses + pólizas. El registro guardado es igual al de la v7.64.
- **R2 · Tu mes.** «Pagadas {n} de {m}» y «Pagadas este mes ✓» cuentan igual que `debtsDone`; un pago a medias no cuenta; {m} son las deudas con pago este mes (y qué pasa con una deuda en cero o una compra a cuotas que termina este mes).
- **R3 · El ahorro.** «faltan {amount}» y el mes son los de `sav_goal` (`Math.ceil(paso − ahorro)`, `{when}`); el «faltan {amount}» del sticker de ahorro (`ceil(N × lo básico − ahorro)`) da lo mismo cuando el paso es el mismo mes.
- **R4 · Los stickers y el tarrito.** Lo que falta en horas, meses y pagos extra = meta − lo que `achProgText()` dice que llevás; el tarrito usa el «left» de `jarState()`; el singular sale con 1, nunca con 0.
- **R5 · ¿Y si…?** (si entra). Cada rama de `shWhatIf()` (incluidas las `_more`, 17c y 8d.5) muestra la cajita que le toca y el mismo número que hoy.
- **R6 · F3.** La frase no es exacta con póliza o comisión (₡126,833 dicho contra ₡108,833 real, foto p10-B). Wilmer lo aceptó (8f 10 B). La revisión solo confirma que la cajita «Bajó la deuda» sí da lo real.
- **R7 · T10.** Solo si [65-P6] es B.

---

## Choques

Cada uno con la opción que recomiendo.

- **X1 · La fila v7.65 del «Orden de construcción» está vieja.** Dice que C19 sigue abierta y que P33 espera; 8f 10 B la cerró el 17 oct. **Recomiendo:** cambiar la fila (propuesta al final).
- **X2 · Dónde va F3.** U2 regla 8 (l. 1599): «una sola línea: cuando hay interés calculado, `pay_int_est_*` reemplaza a `pay_hint`». La foto p10-B la muestra siempre, debajo de las cajitas. La maqueta Q la pone adentro de «Cambiar intereses o fecha». **Recomiendo:** [65-P1] A.
- **X3 · F3 no es exacta con póliza o comisión.** Aceptado (8f 10 B). **Recomiendo:** dejarlo anotado; la cajita da lo real.
- **X4 · La maqueta usa `d.ins`; la app, `insLeft()` (8e.4).** Con pólizas que ya se acabaron, la maqueta restaría de más. **Recomiendo:** `insLeft()` [65-Q2].
- **X5 · W5 «a» («—» en los campos vacíos) contra PF6 («Se llenan solas»).** **Recomiendo:** PF6, que es posterior y es de la app [65-Q1].
- **X6 · `#pPrev` y el aviso de «debe».** La maqueta no los tiene; tres pruebas los leen. **Recomiendo:** el aviso va debajo del monto grande y las pruebas leen las cajitas [65-Q3, 65-Q4].
- **X7 · «Este pago no alcanza…»** adentro (maqueta) o a la vista (PF6). **Recomiendo:** a la vista (PF6, con sus palabras).
- **X8 · `px_wi_extra_how` nombra un botón que ya no existe** («¿Te cayó plata extra?», D10). **Recomiendo:** texto nuevo de T2.
- **X9 · `px_rem_hint` dice «el día que te pagan»; la app, «el día de pago» (D3).** Y hoy dice «Agrega», sin voseo. **Recomiendo:** texto nuevo de T2.
- **X10 · `px_apr_note` dice «tocá «Cambiar»»** y en Hoy no hay ese botón. **Recomiendo:** dos claves (6n.12 c).
- **X11 · El paso 4.** `px_wz4_why_*` cubre 8 de unas 52 ramas (no las de la v7.58, «de las que anotaste», W4–W6, ni «solo el ahorro» de la v7.60). **Recomiendo:** [65-P3] A, como hoy.
- **X12 · ¿Y si…? con cajitas.** La maqueta no tiene la rama de «más intereses», usa la cuenta de la v7.57 y pega frases. **Recomiendo:** [65-P4] A, con commit propio y revisión.
- **X13 · El mes corto.** La maqueta y el plan: «ago 2027», sin punto, y «sep» (W36 «a»). La app desde 8e 11 B (v7.63): «ago.» y «sept.». La foto p13-A muestra «ago 2027». **Recomiendo:** [65-P2] A, un solo formato en toda la app.
- **X14 · «Por apartar» con un apartado a medias.** No hay estado intermedio. **Recomiendo:** «Por apartar» hasta completar [65-Q8].
- **X15 · Qué cuenta como «pagada».** La regla `monthDone` es una propuesta del plan, no una decisión de Wilmer. **Recomiendo:** la de hoy (`debtsDone`, pago del mes completo), que es la misma; R2.
- **X16 · Tres puertas con ahorro o lo de más en 0.** «Bajar el ahorro al mes» con 0 abre una hoja donde no hay qué bajar. **Recomiendo:** las tres siempre (L32 6b: «tres puertas»); la hoja ya muestra el 0 [65-Q9].
- **X17 · El álbum dice lo que llevás y la tira lo que falta.** **Recomiendo:** así (plan C8: Hoy y el álbum quedan) [65-Q10].
- **X18 · `st_ess_b` la usan dos lugares.** **Recomiendo:** clave nueva para la hoja [65-Q6].
- **X19 · `letratest` mide «Apartá tu ahorro de emergencia» en 2 renglones a 320** (spec, puntos 18 a 21). Con el nombre nuevo, la regla deja de tener sentido. **Recomiendo:** cambiar la prueba para que mida que «Ahorro de emergencia» va en uno, y anotarlo en el spec.
- **X20 · `tip23` con espacios de miles.** **Recomiendo:** comas (PF6).
- **X21 · «El máximo legal» después del 31 dic.** **Recomiendo:** [65-P6] A.
- **X22 · Los códigos chocan** (W, P, Q). **Recomiendo:** este borrador usa 65-P, 65-Q, X y R; el libro de Diseño debería decir lo mismo.
- **X23 · P32 ya se cumple.** Su prueba no puede fallar con la v7.64. **Recomiendo:** solo regresión, y decirlo así.
- **X24 · 8f 12 A ya está construido.** **Recomiendo:** nada.
- **X25 · P31: el plan dice 19 claves; la v7.64 tiene 13.** **Recomiendo:** las 13 medidas (lista en 6n.2 b).
- **X26 · `wz2_h` sin «{mins}» cambia lo que aprobaste en 6e9 A (28 sep).** LENGUAJE 19 aprueba «todos» los textos reducidos, pero 6e9 A fue una decisión tuya puntual. **Recomiendo:** que entre, con los mínimos en la cajita «al mes, ya está contado»; lo marco [aparte] para que lo veás. Está dentro de [65-P5].
- **X27 · «Por día» está aprobado (8f 14 A) pero su pantalla es de la v7.66.** **Recomiendo:** los textos esperan a la v7.66.
- **X28 · El inglés no lo revisó una persona.** **Recomiendo:** entra el de la maqueta; Marco lo revisa al final (fila ING).

---

## Decisiones del que construye [65-Q] (sin pregunta; Wilmer las puede cambiar)

- **65-Q1.** PF6 manda sobre W5: los campos de intereses y pólizas se llenan solos.
- **65-Q2.** Con pólizas, `insLeft()` (8e.4), no `d.ins`.
- **65-Q3.** Los ids `pTotal`, `pInt`, `pIns`, `pDate` y `data-action="pay-confirm"` no cambian.
- **65-Q4.** `pay_int_over`, `pay_bad` y el aviso de «debe» van debajo del monto grande, a la vista.
- **65-Q5.** «Pagado ✓» no entra (Q10).
- **65-Q6.** `ess_sheet_b` para la hoja de lo básico; `st_ess_b` sigue en los próximos pasos.
- **65-Q7.** Un texto que la maqueta deja vacío se quita del código; no se deja una clave vacía.
- **65-Q8.** «Por apartar» hasta que lo apartado llega a lo del mes.
- **65-Q9.** Siempre las tres puertas.
- **65-Q10.** El álbum y Hoy siguen con «{have} de {need}».
- **65-Q11.** `wz5_change` se queda como hoy.
- **65-Q12.** «Extra, toward your debts» solo en `f_budget`.
- **65-Q13.** Una línea o dos (6n.5 b) se decide al abrir y al girar, midiendo.
- **65-Q14.** El orden de los commits de arriba.

---

## Preguntas para Wilmer (una sola tanda)

Contestá con la letra. La recomendada va marcada.

**65-P1 · ¿Dónde va la frase «Lo que pagás por encima de los intereses…» en la hoja «Ya pagué»?**
- **A (recomendada).** Siempre, debajo de las dos cajitas, como en la foto p10-B. Si el pago no alcanza, «Este pago no alcanza…» la reemplaza ahí mismo. La línea del interés calculado (U2) va adentro de «Cambiar intereses o fecha». Cambia U2 regla 8 [aparte].
- **B.** Solo cuando hoy sale `pay_hint` (sin interés calculado); con interés calculado, la línea de U2, como manda U2 regla 8.
- **C.** Adentro de «Cambiar intereses o fecha», como la maqueta Q.

**65-P2 · ¿Cómo se escribe el mes corto?**
- **A (recomendada).** Como ya está en la app desde la v7.63: «ago. 2027», «sept. 2027». Un solo formato en toda la app.
- **B.** Como la maqueta: «ago 2027», «sep 2027», sin punto, en toda la app (cambia 8e 11 B).

**65-P3 · El paso 4 de Armá tu plan («por qué este orden»).**
- **A (recomendada).** Como hoy. La maqueta solo acorta 8 de unas 52 frases; las demás quedarían largas al lado de cortas.
- **B.** Las 8 cortas de la maqueta, y las demás como hoy.
- **C.** Acortar todas, con una foto de cada una para que las veás antes.

**65-P4 · ¿Y si…? con cajitas.**
- **A (recomendada).** Entran en la v7.65, con los rótulos de la maqueta, «Más intereses» para cuando suben, commit propio y revisión de la matemática.
- **B.** Siguen con frases; las cajitas en otra versión.

**65-P5 · Los textos nuevos de la tabla T2 (y `wz2_h` sin «{mins}», X26).**
- **A (recomendada).** Los apruebo todos.
- **B.** Quiero verlos uno por uno, con foto.

**65-P6 · «El máximo legal» en la tasa de «No la sé» (T10).**
- **A (recomendada).** No entra en la v7.65. En diciembre te traigo una propuesta con el cuadro del BCCR y fotos, antes del cambio de tope.
- **B.** Entra ahora una regla y una tarjeta en Hoy que avise una vez, con su propio spec y revisión de la matemática.

---

## Lo que no entra en la v7.65

- **La bienvenida de las maquetas** (`b2_*`, `b3_*`, `priv`, `rev_hour`): LENGUAJE 29, «Bienvenida: la de hoy». `px_ob_name_q` y `px_ob_name_hint` tampoco (Wilmer, 13 oct). Ojo: el día que entre U6 (v7.69), «3 preguntas» deja de ser cierto.
- **Ajustes aj-2 y el respaldo** (`px_set_*`, `sync_more`, `sy_*`): 8f 9 C y U1.
- **La hoja del camino con cajitas** (`way_paid`, `way_of`): Q18 dijo que el camino no.
- **«Por día» y «Por semana»** (`day_*`, `wk_*`): v7.66; O2c en pausa.
- **`px_pay_hint`**: lo reemplaza F3. **`px_paid_state`** («Pagado ✓»): Q10.
- **`wz5_change` de la maqueta**: queda el de hoy, que es más corto.
- **PF1, PF2, PF4** (PRO), **la franja grande de «Ya pagué»** (Q20), **el panel W6**, **NOMBRE**.
- **PM9** salió de la beta (recuadro «SABER» de la tanda).

## Propuesta para la fila v7.65 del «Orden de construcción»

| v7.65 · Textos | Fase 2 del plan (P25 a P31 y P33; P32 ya está), 8f 10 B, 11 B, 13 A y 14 A, y lo que la v7.64 dejó (tarrito, stickers, Tu mes, `rem_hint`, ¿Y si…? según [65-P4]). C18 contestada con PF6 (12 oct); C19 contestada con 8f 10 B (17 oct). | Spec 6n. Revisión de la matemática en xhigh: R1 a R5. |

---

## Anexo A · Las 59 claves de P25 (LENGUAJE 19)

Columnas: número, clave, texto de hoy (v7.64), texto nuevo en español, texto nuevo en inglés, nota. El «%» ya va pegado (6n.2).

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
| 44 | `wz2_h` | ¿Cuánto más podés pagar cada mes, además de esos {mins}? | ¿Cuánto más podés pagar cada mes? | How much more can you pay each month? | sin {mins}: el monto pasa a la cajita `wz2_counted` [aparte de 6e9 A] |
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

## Cómo llegué aquí

- **Supuse** que la base es `proto/v764` tal como está en la copia del scratchpad, y que la v7.64 se publica como está escrita. Si la v7.64 cambia antes, hay que volver a medir 6n.2 (las 13 claves) y 6n.8.
- **Pesé más** las palabras de Wilmer con fecha (8f del 17 oct, PF6, LENGUAJE) que el plan de Diseño, y el plan más que las maquetas. Donde una maqueta contradice una decisión posterior de la app (D3, D10, 8e.4, 8e 11 B, PF6), la recomendación va con la app.
- **Dudas:**
  - F3 (65-P1): la foto p10-B la muestra siempre, pero U2 regla 8 dice otra cosa y no sé si Wilmer miró esa parte de la foto o solo la frase.
  - El mes corto (65-P2): W36 «a» (septiembre), 8e 11 B («sept.») y la maqueta («sep», sin punto) no dicen lo mismo; recomiendo lo que ya está construido, pero es una preferencia mía.
  - Las 59 claves vienen de cruzar los parches de las maquetas O y Q con el diccionario; un texto de O que Q cambió puede haberse colado (ya corregí uno, `ob_h3note`).
  - No leí las otras fotos de la tanda ni las NOTAS de N, M y O: si dicen algo distinto de lo que cita el plan, no lo sé.
  - `ach_miss_mo` y «Any amount counts.» tienen inglés de la maqueta, que nadie revisó.
  - No comprobado en iPhone ni en el visor de claude.ai. «Cabe en una línea» es Chromium con Inter y Liberation Sans.
- **Sesgos posibles:** tiendo a recomendar «como hoy» para no romper pruebas; en 65-P3 y 65-P2 eso puede pesar más de lo que debería. También recomendé que entre ¿Y si…? porque a Wilmer le gustó, aunque es lo más riesgoso de la versión.
- **Skills:** no cargué ninguno. Es un borrador de spec en Markdown para el repo, no una página ni un informe publicado; `artifact-design` no aplica. No pasé el borrador por `revisor-entrega` (soy un subagente; lo tiene que pasar el chat que me lo pidió, regla 12).
