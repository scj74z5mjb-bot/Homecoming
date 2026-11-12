## 6o, v7.66 · Tu mes

**Decidido por Wilmer el 20 oct de 2026, 01:56:57Z (19 oct, 7:56 p. m. en Costa Rica), en el hilo de Diseño: «v7.66: 1A 2A 3aB 3bA»** (la misma respuesta de 6n: «Tu respuesta: 1A 2A 3A 4A 5A · v7.66: 1A 2A 3aB 3bA»; preguntas y fotos en `docs/investigacion/2026-10-19/v765/tanda/index.html`, sección `id="v766"`, de la rama `claude/dreamy-faraday-wt46rh`).

- **1 · A (C6).** «Por día» es para todas las personas, cada una con el período de su día de pago. No hay forma de esconderla a quien gana por día (U5 salió de la beta, T059).
- **2 · A (C14).** La hoja «Lo que te llega al mes» lleva **tres** cajitas: «Cada mes» y «Día de pago» arriba, «Aguinaldo» ancha abajo. Sin «Salario escolar» (PM9 y P35 salieron de la beta) y sin «Horas a la semana» (las horas se cambian solo en Ajustes).
- **3a · B (C17, C18).** «¿Ya pagaste?» pregunta por los pagos del mes que **empieza**. Eso es cuenta nueva: **«¿Ya pagaste?» sale de la v7.66 y va en su propia versión, la v7.67**, con su revisión de la matemática. Con eso salen de la v7.66, enteros: N5, C16–C24, K3 y K4. La pregunta 4 (qué hace «Sí») se pregunta con la v7.67.
- **3b · A (C24).** El campo «Día de pago» de la bienvenida va **junto con «¿Ya pagaste?»**: con la 3a en B, en la v7.67. **No entra en la v7.66**: la bienvenida sigue guardando `payday:30`.

**Las de 24 horas.** Las convenciones marcadas [24 h] del borrador (C4, C5, C8, C10, C13, C15, C29, C30, C31, C32 y C33) se toman con la recomendada (A). Iban en «Para que sepás · sin pregunta» de la misma página; Wilmer contestó la tanda sin cambiar ninguna (20 oct, 01:56:57Z) y la coordinación lo dio por aceptado. C19, C21, C22 y C23 son de «¿Ya pagaste?» y van con la v7.67. **C28 queda fuera de la v7.66 y como hoy:** cambiar las horas en Ajustes recalcula las horas de todos los pagos viejos, como ya pasa con el salario (W43b sigue abierta).

> Base: el borrador de convenciones, versión 5 (`docs/investigacion/2026-10-19/v766/convenciones-v766-borrador.md`, commit `275765a` de `claude/dreamy-faraday-wt46rh`), con sus N1–N6, C1–C33, K1–K6 y conflictos. Las líneas `index.html:N` del borrador son de la v7.64 (`f4a47a6`); aquí no se repiten. Las maquetas: O (`maquetas/O/NOTAS.md`, S1b) y la hoja del ingreso A (`docs/investigacion/2026-10-12/hoja-ingreso/NOTAS.md` §1, §5 y §10), de `claude/investigacion-finerd`. U6 (arriba, en 6l U) es el spec de las horas; aquí solo va lo que cambia de U6.

**Lo que no cambia** (borrador §0): el motor (`simulate`, `plan`, `monthSplit`, `targetDebt`) y `pruebas/mathcheck.py`; la cuenta del mes (`monthParts`, `freeCash`: cada parte redondeada como `money()`, 6l R «La cuenta cuadra siempre»); el período (`paydays`: del último día de pago, incluido, al siguiente; un día que el mes no tiene pasa al último del mes; `days` de 28 a 31); la cajita de los días (`daysToPayday`, N3); `SH_KEYS` (no hay claves nuevas en `S`).

### 6o.1 · «Por día» (N1, N2; C1–C7, C10)

- **a. La cuenta (N1).** `dayAmount() = free > 0 ? floor(floor(free ÷ pd.days) ÷ st) × st : 0`, con `free = freeCash()`, `pd = paydays()`, `st = 100` en colones y `st = 1` en otra moneda. Reemplaza a `weekAmount()`, que se borra.
  - **C1 [aprobado]** (Wilmer, 10 oct, «S1b · 1 por día»; 13 oct, 10:48 a. m., `dis-o10-30-19` **A**): se divide entre los días del **período** (de un pago al siguiente), **nunca** entre los días que faltan.
  - **C2 [aprobado]** (13 oct, 10:45 a. m., `dis-o10-pordia-numero` **A**; la palabra «Redondeado», 10 oct): hacia abajo, a la centena en colones (₡1,376 → ₡1,300) y a la unidad en otra moneda ($27.07 → $27).
  - **C10 [24 h, A]:** la regla `dayAmount() × pd.days ≤ freeCash()` se garantiza hasta 9 × 10¹⁵; más arriba es un límite conocido (como W9), sin tope en los campos.
  - Invariantes: `dayAmount() × pd.days ≤ freeCash()`; en colones `dayAmount() % 100 = 0`; `freeCash() − dayAmount() × pd.days ≤ st × pd.days − 1`.
  - Ejemplos del borrador (los esperan las pruebas): ₡41,292 en 30 días → división ₡1,376, cajita «unos ₡1,300»; ₡45,000 en 28, 30 y 31 días → ₡1,600, ₡1,500 y ₡1,400; ₡2,999 en 30 días → 0 (sin cajita); ₡3,000 → ₡100; ₡3,099 en 31 días → 0; ₡3,100 → ₡100. Con salario de ,50 (M5 del borrador): ₡302,999.50 de salario y ₡300,000 de lo básico en 30 días da ₡3,000 que te quedan (el salario se redondea a ₡303,000) y ₡100 por día; ₡344,999.50 da ₡45,000 y ₡1,500.
- **b. La cajita (C3, C5, C6, C7).** En Tu plata, debajo de la tarjeta «Lo que te queda», en la fila de cajitas que hoy tiene sola «Hasta tu día de pago»: **«Por día»** a la izquierda y «Hasta tu día de pago» (sin cambio, N3) a la derecha. La cajita dice «Por día» · «unos {amount}» · «del mes, parejo», con «›»: abre su hoja. Debajo de 360 px van en columna (LENGUAJE 2, como todas las cajitas).
  - **C3 [aprobado]** (misma tarjeta, A): fuera de la hoja hay un solo número, el redondeado.
  - **C5 [24 h, A]:** sin lo básico, con lo que te queda en 0 o menos, o cuando la cuenta da 0 (menos de ₡100 por día), **no sale** la cajita «Por día» y la de los días queda sola y ancha, como hoy.
  - **C6 (pregunta 1, A):** para todas las personas.
  - **C7 [aprobado]** (9 oct L32 «1b»; 10 oct O2; 13 oct `dis-o10-ingles-dia` **A** y `dis-o10-menos-texto` **A**; 17 oct 8f 14 **A**): sale la línea «Por semana: unos {week}…» (`mn_week`, se borra con `weekAmount`); sale la frase de arriba de la hoja (`px_day_sheet` no entra); los dos consejos del recorrido de Tu plata dicen «por día» (`ct_mn1_b`, `ct_mn1n_b`, textos abajo). En ninguna pestaña ni en el recorrido queda «por semana».
- **c. La hoja (N2; C4).** El dibujo de la billetera, el título «Por día» y tres filas: «Lo que te queda» · `money(freeCash())`; «Entre {n} días, de un pago al siguiente» · «{amount} por día», con `{n} = paydays().days` y la división `floor(free ÷ days)`; «Redondeado» · «unos {amount}» (= la cajita). Debajo, el cierre «Es un reparto parejo, no lo que tenés hoy. Si un día gastás más, a los otros les toca menos.».
  - **C4 [24 h, A]:** la división de la hoja va hacia abajo, a la unidad (₡1,376.40 → ₡1,376).
  - Tiene que ser igual: la fila 1 = el total de «Tu mes» = el número grande de arriba = la cajita «Hasta tu día de pago» de Hoy; la fila 3 = la cajita.
  - No es igual, a propósito: `{n}` es el largo del período, no los días que faltan de la cajita de al lado; solo coinciden el día de pago (C1, O10 A).
  - Sin cajita no hay hoja.
- **d. Lo que se borra:** `weekAmount()`, `mn_week` (es y en). `ct_mn1_b` y `ct_mn1n_b` cambian de texto (misma clave).

### 6o.2 · La hoja «Lo que te llega al mes» (N4; C8, C9, C11–C15, C32, C33)

Se abre igual que hoy: la fila «Lo que te llega al mes» de Ajustes, la fila «Te llega al mes» de «Tu mes» y el paso «Tu aguinaldo» de Hoy. **C11 [aprobado]** (12 oct, 12:48 p. m., chat de Diseño: «Hoja del ingreso: A (cajitas y Cambiar) / Textos que salen: salen los dos»; PF5; 17 oct 8f 8 B).

- **a. Lo que se ve, cerrada.** Título «Lo que te llega al mes» con «Cambiar» a la derecha (como «Sus datos ›  Cambiar» del gasto del año, 6m.2 d); tres cajitas (C14, pregunta 2 A): **«Cada mes»** · `money(S.salary)`; **«Día de pago»** · el día escrito; **«Aguinaldo»** ancha abajo · el monto de este año o «—», y debajo «llega en diciembre». Debajo de las cajitas, la línea de la quincena «Si te pagan por quincena, sumá las dos.» (`ing_quin`; C9 [aprobado] solo la suma). Si hay aguinaldo de este año, la sugerencia en filas (c). Abajo, «Atrás».
  - **C12 [aprobado]** (6l R): «Cada mes» es el mismo número que «Te llega al mes» de «Tu mes» y que la fila de Ajustes (con céntimos, ₡452,317.48 dice ₡452,317 en los tres).
  - **C13 [24 h, A]:** «Día de pago» dice el día escrito, como Ajustes: con 31, en noviembre dice 31 (Tu plata sigue diciendo «hasta el 30»).
  - **C32 [24 h, A]:** el aguinaldo cuenta solo si es de este año (`S.aguiYear`); si es de otro año, la cajita dice «—» y no hay sugerencia. El dato no se borra.
  - **C8 [24 h, A]:** el aguinaldo no entra en «Te llega al mes», «Por día» ni las horas, tampoco en diciembre.
  - **Salen de la hoja** (C11, «salen los dos»): «Si lo que te entra cambia, poné lo de un mes flojo. Si tenés negocio, poné lo que sacás para la casa.» (la parte de `sal_hint` que no es la quincena), «Diciembre también es para vivir.» (en `agui_plan`) y, con A, «Llega a más tardar el 20 de diciembre. Poné el monto que ya sabés.» (`agui_sub`). Como ya no se usan en ningún lado, `sal_hint`, `agui_plan`, `agui_sub` y `agui_t` se borran (6n.1 b). En la bienvenida siguen `ob_h3note` y `ob_h3hint` (sin cambio).
- **b. «Cambiar».** Abre los campos en la misma hoja: «Lo que te llega al mes» (monto, con la coma de miles de 6l M), la línea de la quincena, y en una fila de dos «Día de pago» y «Monto del aguinaldo» (alineados abajo). «Guardar» guarda solo lo que cambiaste y **vuelve a las cajitas** con los datos nuevos (no cierra la hoja; NOTAS de H1, duda 6). «Atrás» vuelve a las cajitas; si cambiaste algo, antes pregunta «¿Salir sin guardar?» (6l T4b). Guardar usa las mismas reglas de hoy: el salario solo si es mayor que 0; el día redondeado y entre 1 y 31; el aguinaldo con el año de hoy (`S.aguiYear`). Guardar aquí y guardar en Ajustes dejan el mismo `S`.
- **c. La sugerencia del aguinaldo, en filas (N4d; C15, C33).** «Con tu aguinaldo, te sugiero» y tres filas: «A tu ahorro», «A {name}», «Para vos», cada una con su monto.
  - **C15 [24 h, A]:** las filas suman exacto el aguinaldo. Con `A = round(aguinaldo)`: `ahorro = round(min(max(0, 3 × lo básico − ahorro de hoy), round(A × 0,5)))`; `resto = A − ahorro`; `deuda = min(round(saldo de la deuda), round(resto × 0,7))`; «Para vos» = `resto − deuda`. La mitad es la del aguinaldo ya redondeado. Nunca da negativo. Frente a la frase de hoy cambia ₡1 en «A tu ahorro» o «A {name}» en algunos casos con céntimos. Ejemplos: aguinaldo ₡100,000, sin ahorro, lo básico ₡800,000, la meta con saldo ₡10,000.50 → 50,000 + 10,001 + 39,999 (hoy 40,000 y la suma daba 100,001); aguinaldo ₡2,270,446.61, sin ahorro, meta ₡2,805,031.50 → «A tu ahorro» ₡1,135,224 y «A {name}» ₡794,656. **El reparto en sí (hasta la mitad al ahorro, 70 % del resto a la deuda) queda como hoy**, pendiente de W43b (6e5 D, «Aguinaldo»).
  - **C33 [24 h, A]:** «A {name}» es la deuda que sugiere «Me cayó plata extra» (`extraTarget() || targetDebt()`), no `targetDebt()`: si el plan ya termina una deuda este mes, el aguinaldo va a la siguiente. **Excepción:** si las únicas deudas que quedan tienen solo céntimos y `extraTarget() || targetDebt()` no da ninguna, la sugerencia va sin fila «A …».
  - Sin deudas a las que ir (b): sin fila «A …» (hoy decía «₡0 a —»). Sin lo básico, nada al ahorro. Con el ahorro lleno, nada al ahorro. El nombre va con `esc()` (regla 6).
- **d. Lo que no cambia:** dónde se guarda cada dato (`S.salary`, `S.payday`, `S.aguinaldo`, `S.aguiYear`); el paso «Tu aguinaldo» de Hoy sale cuando sale hoy (falta el monto o es de otro año, octubre al 20 de diciembre) y tocarlo con un monto ya anotado lo cuenta como de este año (v7.51 R2-08).

### 6o.3 · Las horas (N6; U6 con C25–C27, C29–C31)

Se construye **U6** (6l U, «Horas: la última pregunta de la bienvenida, para todos»): **C25 [aprobado]** (Wilmer, 6 oct: «quedó bello, la opción recomendada definitivamente»), con la fórmula (**C26**) y la revelación y el aviso con `S.hours` (**C27**), que Wilmer vio en las opciones y no dijo con sus palabras [la vio, no la dijo]. Lo que cambia de U6:

- **a. C29 [24 h, A]: sale lo de U5.** U5 salió de la beta (T059) y su código no existe. No entran `ob_h_note_d1` ni `ob_h_note_dn`; la nota del campo es siempre `ob_h_note`. De las pruebas de U6 sale la 14 y la segunda mitad de la 17. «Borrar todo» reinicia `hw`, `hwSup`, `hwOther` y `onbWarnedH` (los de U5 no existen).
- **b. Contador (conflicto 5).** Con la 3b fuera de la v7.66, la bienvenida tiene los pasos de U6: 0 bienvenida · 1 nombre · 2–4 plata («Paso 1 de 4» a «Paso 3 de 4») · 5 horas («Paso 4 de 4») · 6 revelación.
- **c. C30 [24 h, A]: sin salario, «—».** Cuando `hourly()` es 0 (salario 0 por archivo, o `S.hours` que no es mayor que 0), la cajita de horas de Hoy dice «—» y no «0 h». El historial ya decía «—»; «Debés en total» ya no muestra horas.
- **d. C31 [24 h, A]: horas viejas fuera de rango.** La fila de Ajustes muestra `round(S.hours × 12 ÷ 52)` tal cual, aunque caiga fuera de 1–112 (1000 al mes → «231»; 2 al mes → «0»). Si `S.hours` no es un número mayor que 0, dice «—» (nunca «−1» ni «NaN»). No se cambia ningún dato al abrir la app; la regla 1–112 vale solo para lo que la persona escribe.
- **e. Ajustes (U6, «Ajustes»).** `f_hours_w` («Horas que trabajás a la semana») reemplaza a `f_hours`, que se borra. El campo arranca con `round(S.hours × 12 ÷ 52)`; «Guardar» sin tocar no cambia `S.hours`; lo que `num()` lee como 0 (vacío, «0», «abc») guarda 173; si `round(h)` cae fuera de 1–112 («0,4», «113») no guarda, el campo se sacude y la hoja no se cierra; si no, `S.hours = round(round(h) × 52 ÷ 12)`.
- **f. Los textos de U6** entran tal cual (tabla «Textos» de U6), sin `ob_h_note_d1` ni `ob_h_note_dn`, con el espacio duro en «No sé» / «I don't know». `ob_warn_pay`, `ob_warn_low` y `tip11` cambian de texto (misma clave).
- **g. Lo que no cambia** (U6): las metas 8/40/173 h, la regla de 40 horas de la avalancha, `SH_KEYS`, no hay marca de «horas supuestas», y la bienvenida sigue guardando `payday:30` (3b A, va con la v7.67).

### 6o.4 · Fuera de la v7.66

- **«¿Ya pagaste?» (N5; C16–C24; K3; K4) → v7.67** (3a B). Lo decidido antes (C16, la idea y el día, 6 y 13 oct) se queda decidido para la v7.67. Lo que falta decidir (C20, la pregunta 4) se pregunta con su versión. La v7.67 está congelada: nada de su código entra aquí.
- **El día de pago en la bienvenida (C24) → v7.67** (3b A).
- **C28** queda como hoy (W43b abierta).
- **El reparto del aguinaldo** (los porcentajes) queda como hoy (W43b; 6e5 D).

### 6o.5 · Conflictos del borrador y qué se hizo

1. **El recibo** (6e7 A, 6e9 B) ya no existe desde la v7.57: donde el borrador dice «el recibo», se compara con «Tu mes». Las frases viejas del recibo con «₡1,376 por día» no se tocan en el spec (son historia); no hay código que las use.
2. **«Por día» no estaba en el spec:** queda aquí (6o.1). «Por semana» de 6e9 B (fila 1 e invariante) y L32 1b-b quedan reemplazados por 6o.1; se marcan.
3. **La propuesta 5c** choca con O10 A y 8f 14 A: se sigue lo posterior (la división ₡1,376 dentro de la hoja; «del mes, parejo» en la cajita; «Redondeado» como fila de la hoja; los consejos aprobados el 13 oct).
4. **U6 dependía de U5:** C29 (6o.3 a).
5. **El contador:** «de 4» (6o.3 b).
6. **El día de pago de la bienvenida:** fuera (6o.4).
7. **Mes del calendario contra período:** solo frenaba «¿Ya pagaste?»; fuera.
8. **La sugerencia del aguinaldo no sumaba:** C15 (6o.2 c).
9. **El salario escolar:** fuera (pregunta 2 A).
10. **`ing_quin` en inglés:** «If you are paid twice a month, add both.» (aprobado el 12 oct).
11. **Dos «días de pago»:** C13 (6o.2 a).
12. **Horas viejas fuera de rango:** C31 (6o.3 d).
13. **«0 h» sin salario:** C30 (6o.3 c).
14. **Montos enormes:** C10 (6o.1 a).
15. **Pruebas que esperan «Por semana»** (`rtest.py` r13, `v734test.py`) y las de la bienvenida de 3 pasos (la búsqueda de U6): se ponen al día en el commit que cambia lo que miden.
16. **Horas del historial:** C28, como hoy.
17. **«Deshacer» de «Sí»:** con «¿Ya pagaste?», fuera.
18. **El aguinaldo de otro año:** C32 (6o.2 a). Se corrió con la v7.65: la hoja mostraba el monto de otro año.

### 6o.6 · Decisiones del que construye [66-Q] (sin pregunta; Wilmer las puede cambiar)

- **66-Q1.** La hoja de «Por día» lleva solo lo de 6o.1 c (dibujo, título, tres filas y el cierre). La maqueta O tenía además dos cajitas arriba con «Lo que te queda» y «Por día»: repetían las filas 1 y 3, y el borrador no las nombra. Menos texto.
- **66-Q2.** «Por día» va a la izquierda y «Hasta tu día de pago» a la derecha, como la maqueta O.
- **66-Q3.** Las claves nuevas siguen 6n.1 a (sin `px_`): `day_eb`, `day_sub`, `day_about`, `day_days`, `day_per`, `day_round`, `day_close`; los de la hoja del ingreso, `ing_month`, `ing_agui`, `ing_agui_when`, `ing_quin`, `ing_sug_h`, `ing_sug_fund`, `ing_sug_debt`, `ing_sug_you` (sin `ing_esc` ni `ing_esc_when`). «{n} días» y «hasta el {payday}» ya existen (`days_n`, `until_day`).
- **66-Q4.** El paso «Tu aguinaldo» de Hoy abre la hoja del ingreso **con los campos abiertos** y el foco en «Monto del aguinaldo» (hoy abre la hoja con el foco en el aguinaldo; con A, el campo está detrás de «Cambiar»). «Atrás» desde ahí vuelve a las cajitas.
- **66-Q5.** Con «Cambiar» abierto y el aguinaldo de otro año, el campo del aguinaldo sale vacío (C32): guardar sin tocarlo no cambia `S.aguinaldo` ni `S.aguiYear`.
- **66-Q6.** «Cambiar» de 44 px de alto, como el del gasto del año. Las cajitas de la hoja: las de la hoja de siempre (celestes, 6m.2), sin «›» (no abren nada).
- **66-Q7.** El aviso de horas de Ajustes no lleva texto nuevo: el campo se sacude (6l N) y la hoja no se cierra; con «Atrás» y un número cambiado pregunta «¿Salir sin guardar?» como los demás.

### 6o.7 · Textos de la v7.66

| Clave | Español | English | De dónde |
|---|---|---|---|
| `day_eb` | Por día | Per day | S1b; 8f 14 A |
| `day_sub` | del mes, parejo | of the month, evenly | 8f 14 A |
| `day_about` | unos {amount} | about {amount} | O10 A |
| `day_days` | Entre {n} días, de un pago al siguiente | Over {n} days, payday to payday | S1b; inglés `dis-o10-ingles-dia` A (13 oct) |
| `day_per` | {amount} por día | {amount} a day | S1b; ídem |
| `day_round` | Redondeado | Rounded | Wilmer 10 oct; ídem |
| `day_close` | Es un reparto parejo, no lo que tenés hoy. Si un día gastás más, a los otros les toca menos. | This is an even split, not what you have today. If you spend more one day, the others get less. | S1b sin «La app no ve lo que gastás»; ídem |
| `ct_mn1_b` (cambia) | Es lo que te queda del mes para lo que no está en lo básico, y cuánto es por día. Tu ahorro de emergencia sigue aquí, más abajo. | It is what is left of the month for what is not in your essentials, and how much that is per day. Your emergency savings are still here, further down. | `dis-o10-ingles-dia` A |
| `ct_mn1n_b` (cambia) | Anotá lo básico y te decimos cuánto te queda del mes y por día. Tu ahorro de emergencia sigue aquí, más abajo. | Add your essentials and we will tell you what is left of the month and per day. Your emergency savings are still here, further down. | ídem |
| `ing_month` | Cada mes | Each month | H1 §5, 12 oct «1 sí» |
| `ing_agui` | Aguinaldo | Aguinaldo | ídem |
| `ing_agui_when` | llega en diciembre | arrives in December | ídem |
| `ing_quin` | Si te pagan por quincena, sumá las dos. | If you are paid twice a month, add both. | ídem, «twice a month» |
| `ing_sug_h` | Con tu aguinaldo, te sugiero | With your aguinaldo, I suggest | ídem |
| `ing_sug_fund` | A tu ahorro | To your savings | ídem |
| `ing_sug_debt` | A {name} | To {name} | ídem |
| `ing_sug_you` | Para vos | For you | ídem |
| U6 | la tabla «Textos» de U6, sin `ob_h_note_d1` ni `ob_h_note_dn` | | C25 |

**Se borran** (es y en, con búsqueda antes): `mn_week`, `sal_hint`, `agui_plan`, `agui_sub`, `agui_t`, `f_hours`.

### 6o.8 · Pruebas (`pruebas/v766test.py`, un archivo por punto en `pruebas/v766/`)

Escritas por quien construye (no había otro agente para escribirlas; se dice en `_v766.py`). Los números esperados salen de este spec y de las fórmulas del borrador, con modelos en Python escritos aparte (K1, K2, K5), nunca de la pantalla. Cada una se vio fallar con la v7.65 (`015aad1`) y con su mutante (K6, `pruebas/v766/mutantes.py`).

| Prueba | Qué mira | Mutantes que la tumban |
|---|---|---|
| `t66-dia` | K1: «Por día» con su modelo, los casos fijos del borrador y escenarios al azar (semilla 766); la hoja; = Tu mes, arriba y Hoy; invariantes | M1 días que faltan, M2 `round`, M3 `st = 1000`, M4 `st = 100` en dólares, M5 salario sin redondear, M6 días del mes del calendario, M7 la hoja con `round` |
| `t66-c5` | C5: sin cajita en los cuatro casos y la de los días sola y ancha | la cajita con «unos ₡0» |
| `t66-semana` | C7: sin «por semana» en Tu plata ni en el recorrido; los dos consejos; los textos de 6o.7 en es y en | `ct_mn1_b` viejo |
| `t66-ing` | K2: las tres cajitas, «Cada mes» = Tu mes = Ajustes en los 7 ejemplos, con céntimos y 8 cifras; C13 con 31 en noviembre y febrero; C32; textos que salen; «Cambiar», «Guardar» y «Atrás» | el aguinaldo sin `aguiYear`; el salario + 1 al guardar; el día sin redondear |
| `t66-sug` | K2: C15 y C33 con los casos del borrador | «Para vos» como hoy; C15 de la versión 3; `targetDebt()` |
| `t66-guardar` | guardar en la hoja = guardar en Ajustes (mismo `S`) con «1.234.567», «₡700,000», «15,5», «31» y 0 | el salario + 1 |
| `t66-u6` | K5: las pruebas 1–13, 15–17 de U6 (sin la 14 ni la mitad de U5 de la 17, C29), la revelación = Hoy = el centro de «Debés en total», `S.hours = 260` en ¿Y si…?, Armá tu plan, CSV e historial | 4,33 o 4 semanas, `floor`, revelación con 173, `onbFinish` con 173, aviso con 173, Ajustes que guarda siempre |
| `t66-u6aj` | C30 y C31 | «0 h»; Ajustes que recorta a 112 |

**Pruebas viejas que se rompen a propósito** (K6): `rtest.py` r13 y `v734test.py` esperan «Por semana»; las de la bienvenida de 3 pasos (búsqueda de U6, «Paso N de 3», `onbStep=5`); se ponen al día en el commit del cambio, y el mensaje dice por qué.

**Orden de los commits:** este spec → las pruebas (vistas fallar con `015aad1`) → 6o.1 → 6o.2 → 6o.3 → caché `homecoming-v7.66`.

**No comprobado:** iPhone (la letra de Apple, Safari) y WebKit, salvo donde una prueba diga lo contrario.

---

