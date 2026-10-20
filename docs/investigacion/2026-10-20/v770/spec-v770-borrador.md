# v7.70 «PRO» · Borrador del bloque de spec (versión 6, 20 oct)

**Versión 6 (20 oct):** arreglos de la revisión de la matemática de la versión 5 (commit 370930f; informe `/mnt/project-files/revision/v770-revision-pro-v5-2026-10-20.md`). Cambió: sin deudas con saldo, una deuda ya pagada pesa con lo que le pagaste, no con su parte del plan; el campo de K5 vale solo con deudas con saldo. «Pagar no mueve las cajitas» lleva su condición: vale si lo pagado desde el día de pago es igual al pago al mes. C6 y `m29.py` suman S4 y S5 de la revisión y la mutación M53. T10 A con el texto nuevo y «desde el día de pago» en su «Ojo». Detalle al final, en «Cambios de la versión 6».

**Versión 5 (20 oct):** arreglos de la revisión de la matemática de la versión 4 (commit 38b771e; informe `/mnt/project-files/revision/v770-revision-pro-v4-2026-10-20.md`). Cambió: `dA` sale de las filas siempre, también sin deudas con saldo. La excepción «sin deudas con saldo, `dA` = 0» de la versión 4 hacía que pagar la última deuda moviera las cajitas; ahora es la mutación M50. T10 A lo dice en palabras y avisa que se aparta de la letra de R10; T10 B dice qué pasa sin deudas con saldo. C6 suma pagar la última por la hoja de pago (S1 y S3), y `m29.py` lo corre. Precisiones de M7 y M26; K17 en la l. 412. Detalle al final, en «Cambios de la versión 5».

**Versión 4 (20 oct):** arreglos de la revisión de la matemática de la versión 3 (commit f3cc49b; informe `/mnt/project-files/revision/v770-revision-pro-2026-10-20.md`). Cambió: sin deudas con saldo, la primera quincena no lleva deudas (la letra de R10; la versión 5 lo deshace) y la barra de deudas va llena; T10 con el ejemplo bien (a la Tarjeta le faltan ₡20,000), «el primero que anotaste», la deuda cubierta y una opción B nueva; K5 corregido; P3 ya no dice «exactamente»; la línea del total sale solo con lo que te queda mayor que 0 y sin «Gastaste ₡0»; M17 y el borde del millar de C3 corregidos; casos fijos para M7, M9, M10, M12, M24–M27; `m29.py` con la deuda cubierta y el control nuevo. Detalle al final, en «Cambios de la versión 4».

**Versión 3 (20 oct):** arreglos de una segunda revisión independiente de la versión 2 (commit a68ecdb). Cambió: P3 lleva un renglón aparte para «Esta quincena no alcanza por…» y su A ahora es la letra de 12 A (sin nada anotado, la frase del plan), con una foto nueva del caso 2 con un gasto chico; M29 dice que el caso necesita la Tarjeta activa y T10 avisa lo que eso hace; la lista de pro-reglas l. 346–349 pasa a la tarjeta (T21–T23, 23 renglones); marcas «sin fuente» que faltaban; T2, T6, T8, T20, P4, P5 y M17 corregidas; `m29.py` toma la app de `APP_HTML` y comprueba que la mutación falla. Detalle al final, en «Cambios de la versión 3». La versión 2 está en «Cambios de la versión 2».

**Qué es:** el texto para el spec de la v7.70. No toca la app, las pruebas ni el spec. Regla 1: entra al spec solo con el sí de Wilmer.
**Base de código leída:** worktree `proto/v764` @ `f4a47a6`, caché `homecoming-v7.64` (`app/sw.js:2`). Toda cita `index.html:N` es de esa copia, sin la línea `const WEBP=` (que es la 665 y no se leyó). **La v7.65 ya tiene código** en la rama `proto/v765` (local; la construye otro agente, solo la leí; último commit leído `2e5def0`), con su borrador `docs/investigacion/2026-10-19/v765/spec-v765-borrador.md`. **La v7.66 no tiene rama todavía**; su borrador es `docs/investigacion/2026-10-19/v766/convenciones-v766-borrador.md`. Cuando entren, las líneas se corren.
**Reglas de la cuenta:** `docs/propuestas/2026-10-15-pro-reglas.md` (aquí «pro-reglas»), R1–R17, R2b y R10b.
**Maqueta Q:** `docs/investigacion/2026-10-13/Q/` en la rama `claude/investigacion-finerd` (`NOTAS.md`, `guiones/ed_q.py`, que se arma sobre `2026-10-12/pro-opciones/guiones/ed_pf.py` y `2026-10-05/finerd/maquetas/P/pub/guiones/ed_p.py`). Enlace de prueba que vio Wilmer: https://claude.ai/artifact/RaXNTdqQM1QcUjbaZwVcGT (`Q/NOTAS.md` l. 60). No lo abrí: leí los guiones.
**Libro de decisiones:** `docs/DECISIONES.md` de `origin/claude/investigacion-finerd` (aquí «libro»).

**Marcas:**
- **[aprobado]**: con las palabras de Wilmer, la fecha y dónde.
- **[la vio, no la dijo]**: estaba en una página, foto u opción que Wilmer vio y eligió, pero no son palabras suyas.
- **[pregunta a Wilmer] Pn**: va en la tanda única de la sección 4, con foto.
- **[tarjeta Tn]**: va en la tarjeta única «Esto va con mi recomendada si no decís nada en 24 h» (sección 4b), en el renglón Tn. **La regla de las 24 horas vale solo para una tarjeta que pasó 24 horas sin respuesta** (Wilmer, 14 oct: «La regla de las 24 horas: sí», `docs/tablero/llegar-al-30.md` l. 13 de `origin/claude/tablero`; la regla, l. 50: «si una tarjeta pasa 24 horas sin respuesta, va la recomendada y se te avisa»). Nada de este borrador está decidido por esa regla todavía: primero hay que mandarle la tarjeta.
- **[dicha sin pregunta]**: ya no se usa. pro-reglas l. 346–349 dejó tres cosas como «si no dice nada, van como están» (el lunes de R8, qué pinta cada barra de R9 y quitar sin Deshacer de R11). No hay prueba de que esa lista le llegara a Wilmer en una tarjeta: desde la versión 3 van a la tarjeta, como T21, T22 y T23.
- **sin fuente**: lo propongo yo. No sale de ninguna regla de pro-reglas, página, foto ni palabra de Wilmer. Va a la tarjeta dicho así, o como pregunta con foto si es una pantalla nueva (regla 1).
- **inferido**: lo deduzco de leer código o documentos. No lo corrí ni lo dijo nadie.

---

## 1. Qué entra en la v7.70 y qué no

### 1a. Lo que entra

| # | Qué | Marca y fuente |
|---|---|---|
| E1 | El PRO entra en la beta, dentro de Tu plata, como la maqueta Q. La página aparte (`app/presupuesto.html`, 6k) no entra | **[aprobado]** PRO-1 «A · Tu plata (la Q)» (15 oct, 06:53Z, tarjeta del hilo de App; spec l. 2174). T057, 14 oct, 6:02 p. m. CR: «si quiero que puedan verlo» |
| E2 | Un intento en una sola versión, con lo justo: anotar un gasto y ver cuánto te queda, «siguiendo el diseño de cajitas». Si no queda bien, una versión más; si tampoco, sale de la beta | **[aprobado]** T058 (14 oct, 6:08 p. m.: «ok sigamos entonces y veámos como nos da») y T060 (6:21 p. m.: «que sea un intento siguiendo el diseño de cajitas»). Lo de «una versión más» es **lectura de Tablero** de su «si» (T062) |
| E3 | La entrada: una fila al final de Tu plata, arriba de «¿Cómo funciona esta pantalla?». Ajustes sin fila | **[aprobado]** PF1 C (12 oct, 11:31 p. m., kanban; libro fila PF1). 6m.11 (spec l. 2229) |
| E4 | El sello «PRO» es una etiqueta hecha en código: sin relleno, letra y aro de 2 px en `--accent`. 44 × 44 en la fila (solo con el PRO apagado) y 72 × 72 arriba de la hoja del PRO. Sin dorado | **[aprobado]** Q5, 13 oct, 8:43 p. m. CR: «Si intenta la opción 1»; Q9, 14 oct, 08:02:41Z: «D contorno»; Q8 A, 14 oct, 07:57Z (con el PRO prendido la fila no lleva etiqueta); Q4 A, 13 oct, 10:44 a. m. (libro filas Q4, Q5, Q8 y Q9). De noche el aro casi no se veía (Q9, nota de Wilmer): va en las fotos de P1 |
| E5 | La hoja del PRO: «Presupuesto PRO», tres líneas, «Precio en colones: por definir», «Activar el PRO» / «Apagar el PRO» y «Ahora no». «Activar» solo lo prende: no se cobra nada | **[aprobado]** los textos: PF-TXT A (12 oct, 11:26 p. m., «Sí, todos»). Que no se cobra: CLAUDE.md («En la beta no se cobra») |
| E6 | Cómo llega un gasto: se pega el aviso del banco con «Pegar lo del banco». Cuenta apenas se pega | **[aprobado]** PF2c A y PF2a A (12 oct, 11:29–11:30 p. m., kanban). Texto de PF2a A: «Cuenta de una: al pegar, el gasto ya cuenta; lo abierto es el grupo («Sin grupo» si no tocás)». Qué pasa si el teléfono no deja leer lo copiado: **[pregunta a Wilmer] P5** |
| E7 | Cada gasto guarda de dónde vino (`src`) | **[aprobado]** pf2c-b A (13 oct, 1:01 a. m., kanban). El libro anota que la eligió «sin nota» (palabras del libro, no de Wilmer) |
| E8 | Se puede anotar a mano, como salida. La fila «Anotar a mano» va **abajo**, no junto a «Pegar lo del banco» | **[aprobado]** PRO-4 A con un cambio (15 oct, 07:00Z, texto en el hilo): «si pero que esté abajo mejor, arriba está muy atravesado». **El lugar exacto: [pregunta a Wilmer] P2**, con foto (spec l. 2174, «Necesita») |
| E9 | La fecha de un gasto pegado es el día en que se pega | **[aprobado]** PRO-5 A (15 oct, 07:00Z) |
| E10 | Grupos: Comida, Pasajes o gasolina, Recibos, Gustitos y Sin grupo. Los tres primeros salen de lo básico; Gustitos y Sin grupo, de lo que te queda | **[aprobado]** los nombres: PF-TXT A. De dónde sale cada uno: PRO-3 A (15 oct, 06:57Z, «Solo lo que pase») |
| E11 | De lo básico solo cuenta lo que te pasés (G = Q + máx(0, B − ess)) | **[aprobado]** PRO-3 A |
| E12 | «Lo que te queda», el total de «Tu mes» y Hoy no cambian al anotar | **[aprobado]** PRO-2 A (15 oct, 06:57Z, «Como la Q»). La pregunta decía: «Hoy siguen siendo lo del mes» |
| E13 | Con el PRO, la cajita de la izquierda de Tu plata dice «Por semana · unos {semana} · con lo anotado», en lugar de «Por día». Divide entre los días que faltan, con tope de 7 días | **[aprobado]** la forma: S2, 10 oct: «S2a · 2 con lo gastado» (libro fila S2); la cajita en lugar de «Por día»: PRO-2 A |
| E14 | Lo del PRO va dentro de «Tu mes»: las barras, la línea «Esta semana anotaste…» y las dos cajitas de la quincena. «¿Sabías que…?» no está en Tu plata | **[aprobado]** PF4 B (12 oct, 11:27 p. m.), PF2b A (11:29 p. m.), Q2 A (13 oct, 10:43 a. m.), Q1 A (13 oct, 10:42 a. m.). El consejo ya salió de Tu plata en la v7.64 (6m.1 j, spec l. 2256) |
| E15 | Las barras de «Tu mes»: 12 px, con los colores del carrusel de Deudas (`--ring-N`). Van en lo básico, las deudas, el ahorro y el total; los gastos del año, sin barra | **[aprobado]** L32 10b (9 oct): «El mes con una barra por grupo pero tal vez con menos px para las barras y que los colores matcheen los colores que tienen en el carrusel no?» (`LENGUAJE.md` l. 97, `docs/investigacion/2026-10-05/finerd/maquetas/` de `origin/claude/investigacion-finerd`). Los 12 px: respuesta a la duda de 10b del 9 oct, anotada en `LENGUAJE.md` l. 102 sin comillas (barras de 12 px para empezar, con los colores del carrusel): **[la vio, no la dijo]**. Gastos del año sin barra (R9, pro-reglas l. 180 y l. 348): **[tarjeta T22]** |
| E16 | Por quincena: dos cajitas «Del 1 al 15» y «Del 16 al fin de mes», sin rojo; las dos abren la misma hoja (Entra, Sale, Queda) | **[aprobado]** PF3 A (12 oct, 11:28 p. m.), Q2 A, L32 9b («quincena en el PRO, sin rojo») |
| E17 | Esas dos cajitas, dentro de la tarjeta, van en color papel con borde `--hair` | **[aprobado]** 8e 10 A (17 oct, 16:46:52Z, tanda única: «10A»; spec l. 1393 y 6m.2 l. 2222). De noche, en las fotos de P1 |
| E18 | La cajita de la quincena de hoy resta lo anotado desde el 1 o desde el 16 (R10b): Gh = Qh + máx(0, Bh − eh) y qh' = qh − Gh | **[aprobado]** PRO-6 B (15 oct, 07:01Z) y la cuenta: «Aprobar» (15 oct, 07:26Z, tarjeta del hilo de App; spec l. 2174) |
| E19 | «Pasá {x} de la otra quincena.»: con gastos anotados en la quincena de hoy, hasta el 15, con q1' y q2, y solo si q1' alcanza; desde el 16, con el plan | **[aprobado]** 8e 12 A (17 oct, 16:46:52Z: «12A»; spec l. 1387). La pregunta era «Cuando ya anotaste gastos en la quincena de hoy, ¿cuándo sale «Pasá…»?» (`/mnt/project-files/app/tanda/preguntas.md` l. 37). Sin gastos manda la regla del plan (R10; pro-reglas l. 463–466). Lo que 12 A no dice: qué sale cuando la quincena de hoy queda en negativo. **[pregunta a Wilmer] P3** |
| E20 | La hoja de la quincena dice desde cuándo cuenta: fila «Lo gastado» con «desde el 1» o «desde el 16». Sin cuenta nueva | **[aprobado]** 8e 13 A (17 oct: «13A»; spec l. 1388), con sus textos en español y en inglés |
| E21 | «Esta quincena no alcanza por {amount}.» cuando lo anotado vuelve negativa una quincena que en el plan no lo era | **[pregunta a Wilmer] P3**, en un renglón aparte. **[la vio, no la dijo]**: la vio escrita en la pregunta N2 de la tanda única: «Sale «Esta quincena no alcanza por ₡20,000.» en las dos opciones» (`/mnt/project-files/app/tanda/preguntas.md` l. 56), pero contestó sobre «Pasá…». No la decide 12 A ni 13 A (spec l. 1387–1388). pro-reglas la deja como «lectura de quien construye» (l. 214–219) y pide el sí de Wilmer «punto por punto» para R10b (l. 351 y l. 598). La fila v7.70 del spec todavía la pide (l. 2174) |
| E22 | La quincena se pide en la hoja del ingreso, al «Cambiar», solo con el PRO: «¿Cada cuánto te pagan?» y «Lo que te llega del 1 al 15» | **[la vio, no la dijo]** así está en la Q (`ed_q.py`, bloque 8). La hoja del ingreso nueva (H1 A) es de la v7.66. Textos en 4b |
| E23 | Hoy no cambia con el PRO | **[aprobado]** PRO-2 A |
| E24 | La puerta de «Lo básico» (11b) abre la hoja del PRO | **[aprobado]** L32 11b (9 oct, «11b puerta en contexto»). La tarjeta PF1 decía que sigue: «la puerta de «Lo básico» (11b, la que elegiste el 9 oct) sigue y abre esta misma hoja» **[la vio, no la dijo]**. Su texto: **[tarjeta T18]** |

### 1b. Lo que no entra

| Qué | Marca y fuente |
|---|---|
| La página aparte del presupuesto (6 grupos, pareja, 6 meses) | **[aprobado]** PRO-1 A. Queda para después de la beta |
| El buzón con servidor y la app nativa | **[aprobado]** PF2c A; nota «hagamos A pero hay que pensar en B para que luego caiga en C no?». Solo se guarda `src` (E7) |
| «Por confirmar», la barra de la semana y el «Cuadre de la semana» | **[aprobado]** PF2a A y PF2b A no eligieron B ni C. Sus textos (`pf_b_hint`, `pf_later`, `pf_pend_*`, `pf_wk_left`, `pf_wk_over`, `pf_k_*`) no se cargan en el diccionario: no se ven en ningún lado (regla 7 pide paridad, no que estén). **inferido**, sin cambio visible |
| La quincena con su propio día de pago; que «Por semana» cuente por quincena | **[aprobado]** spec l. 2193 («Queda para después de la primera tanda») y 8e 13 A (la opción 3 «no entra en la beta») |
| Leer avisos en dólares, euros o libras | **[aprobado]** los dólares salieron (T059). Cómo se porta el PRO con la app en otra moneda: **[tarjeta T4]** |
| `S.pro` en el respaldo cifrado | **[aprobado]** el respaldo está apagado en la beta (T056). `S.pro` no está en `SH_KEYS` (`index.html:3175`) |
| Cobrar | **[aprobado]** CLAUDE.md |
| Deshacer al quitar un gasto | **[tarjeta T23]** (R11, pro-reglas l. 349). Quitar pregunta antes: **[tarjeta T11]** |
| Cambiar el monto o la fecha de un gasto | **[tarjeta T11]**: se quita y se pega otra vez |
| Los gastos en el CSV | **sin fuente** · **[tarjeta T19]** (H7): el CSV queda como hoy (`csv()`, `index.html:2153`) |
| Un «Ejemplo del PRO» en los datos de ejemplo | **[tarjeta T15]** (H6): el panel de la Q lo tenía, la app no |

### 1c. Las 19 reglas, una por una

| Regla | Qué queda | Marca |
|---|---|---|
| R1 · qué es un gasto | `src` y los grupos: aprobados (E7, E10; `mano` por PRO-4 A). Lo demás (`id`, `d`, `a` entre 1 y 10¹², `g` guardado, `m` de 60) | aprobada en parte · resto **[tarjeta T5]** |
| R2 · cómo entra un gasto pegado | Pegar, cuenta de una, la fecha (E6, E9) y que sin monto se abre el campo a mano (PRO-4 A): aprobados. El grupo del último gasto del mismo comercio: **[la vio, no la dijo]** (contexto de la tarjeta PF2a); la frase que lo acompaña miente con un grupo marcado: **[pregunta a Wilmer] P4**. La lectura del monto: **[tarjeta T2]**. El comercio: **[tarjeta T3]** | aprobada en parte |
| R2b · la moneda | Que se abra el campo a mano con otra moneda venía en la pregunta PRO-4 («o la app en otra moneda: R2b») y eligió A | aprobada en parte · la regla **[tarjeta T4]** |
| R3 · de dónde sale cada grupo | Entera | **[aprobado]** PRO-3 A |
| R4 · el período | `L ≤ d ≤ hoy` | **[tarjeta T1]** |
| R5 · lo gastado | Entera (su período sale de R4) | **[aprobado]** PRO-3 A |
| R6 · «Lo que te queda» no cambia | Entera | **[aprobado]** PRO-2 A |
| R7 · «Por semana, con lo anotado» | La forma (S2), G (PRO-3 A) y la cajita (PRO-2 A): aprobadas. Paso 6 (₡0), con el ejemplo corregido (K4) y su choque con la C5 de la v7.66 | aprobada en parte · paso 6 **[tarjeta T6]** |
| R8 · «Esta semana anotaste» | La línea (PF2b A, PF4 B): aprobada. La semana empieza el lunes: **[la vio, no la dijo]** (contexto de la tarjeta PF2b: «Lo decidió quien armó la maqueta: «esta semana» va del lunes a hoy») | aprobada en parte · lunes **[tarjeta T21]** |
| R9 · las barras | El lugar y la forma (L32 10b, PF4 B): aprobados. Qué pinta cada barra: **[la vio, no la dijo]** (capturas de la P y la Q). La corrección con `part` (pagos a medias) | aprobada en parte · qué pinta cada barra **[tarjeta T22]** · `part` **[tarjeta T7]** |
| R10 · la quincena del plan | La forma (PF3 A, Q2 A, 9b): aprobada. Las cuentas: **[la vio, no la dijo]** (la tarjeta PF3 traía montos de la P; la pregunta N2 escribía «La cuenta» paso por paso). La parte del plan en vez de `x.amount`: corrección | aprobada en parte · cuentas **[tarjeta T9 y T10]** |
| R10b · la quincena de hoy | La cuenta (07:26Z), «Pasá…» hasta el 15 con q1' y q2 (12 A) y la hoja (13 A): aprobadas. Qué sale con la quincena de hoy en negativo («no alcanza» y «Pasá…» en ese caso) | aprobada en parte · lo demás **[pregunta a Wilmer] P3** |
| R11 · quitar o cambiar | Sin Deshacer. Lo demás (pregunta antes, cambiar el grupo, no cambiar monto ni fecha) | sin Deshacer **[tarjeta T23]** · lo demás **[tarjeta T11]** |
| R12 · cambio de día de pago | Entera | **[tarjeta T12]** |
| R13 · sin salario, sin lo básico, sin gastos | Entera | **[tarjeta T13]** |
| R14 · PRO apagado, ejemplos, borrar todo, archivos | Con dos cambios (H1, **sin fuente**, y H4) | **[tarjeta T14, T15 y T16]** |
| R15 · redondeo y moneda | Entera | **[tarjeta T5]** |
| R16 · montos que no valen | Entera | **[tarjeta T5]** |
| R17 · Hoy | Entera | **[aprobado]** PRO-2 A |

**Cuenta:** 19 reglas. 4 aprobadas enteras (R3, R5, R6, R17). 8 aprobadas en parte (R1, R2, R2b, R7, R8, R9, R10, R10b); lo que les falta va a la tarjeta, a P3 o a P4. 7 enteras en la tarjeta (R4, R11, R12–R16; R11 en dos renglones, T11 y T23). Ninguna regla está decidida por la regla de 24 horas: la tarjeta todavía no se mandó.

### 1d. Huecos: lo que las reglas no dicen y la app necesita

No son reglas nuevas de la cuenta. Son decisiones de construcción que faltan. Cada una está en la sección 6 como conflicto.

| # | Hueco | Recomendada | Marca |
|---|---|---|---|
| H1 | Dónde se guarda si el PRO está prendido. En la Q es una clase en `<body>` (`ed_p.py:83`, `ed_pf.py:126`), no un dato | `S.pro.on === true`. «Borrar todo» lo apaga (`S = sample()`, `index.html:3404`). Cargar datos de ejemplo borra los gastos y la quincena, pero deja `on` como estaba (cambia R14, que decía «borran `S.pro`») | **sin fuente** · **[tarjeta T15]** |
| H2 | Cómo se pega de verdad. La Q pega un aviso inventado (`ed_pf.py`, `PFX`). La app nunca lee lo copiado: solo escribe (`index.html:3414`) | «Pegar lo del banco» lee lo copiado (`navigator.clipboard.readText`). Si el teléfono no deja o no hay nada: es una pantalla nueva | **sin fuente** · **[pregunta a Wilmer] P5**, **no comprobado en iPhone** |
| H3 | La fecha y lo que pasa después de anotar a mano | La fecha es hoy, como PRO-5 A. Al tocar «Anotar», la hoja se cierra y sale «Anotado: {amount}» (`pp_added`, aprobado) | **sin fuente** (la fecha de hoy al anotar a mano y que la hoja se cierre; PRO-5 A habla de pegar) · **[tarjeta T17]** |
| H4 | Un gasto roto en un archivo. `okFile` hoy rechaza el archivo entero cuando algo no vale (`index.html:3214`), y `S.pro` entra sin revisar (`Object.assign(sample(), d)`, `:2154`; inferido) | Se limpia como `cleanNudge` (`:1565`): el gasto roto se descarta y el archivo entra. Es lo que pide R14 | **[tarjeta T16]** |
| H5 | El texto de la puerta 11b. La Q usa `pp_door` («Anotar lo que gastás», `ed_p.py:182`), que no está aprobado ni en la tarjeta 4b | Usar `pf_row` («Anotá lo que gastás»), aprobado en PF-TXT A. Sin texto nuevo | **sin fuente** · **[tarjeta T18]** |
| H6 | Si los datos de ejemplo traen gastos | No traen. Cargar un ejemplo deja la lista vacía (R14) | **[tarjeta T15]** |
| H7 | Si el CSV lleva los gastos | No. Queda como hoy | **sin fuente** · **[tarjeta T19]** |
| H8 | Cargar un ejemplo encima de otro ejemplo no pregunta si anotaste gastos: `dataSig` no mira `S.pro` (`:1560`, `:3381`) | Que también pregunte si hay gastos anotados, como ya pregunta por otros datos (v7.28). Sin meter `S.pro` en `dataSig`: si no, el borrador de Armá tu plan se pierde al anotar un gasto (`wizPause`, `:2609–2610`) | **[tarjeta T15]** |
| H9 | «Pasá…» en la hoja de la quincena. En la Q cada bloque de la hoja calcula su «Pasá…» con el plan (`ed_pf.py`, `shPfQuin`) | La hoja usa la misma regla que debajo de las cajitas (12 A y lo que salga de P3). Si no, la hoja y las cajitas se contradicen (regla 10) | **sin fuente** · **[tarjeta T20]** |
| H10 | Sin lo básico o sin salario, ¿se puede pegar? | No. R13 dice que del PRO solo queda la fila. Sin botón de pegar ni «Anotar a mano»: así no hay gastos que no se ven en ningún lado. Sin salario, lo mismo | **sin fuente** (R13 dice que sin lo básico solo queda la fila, no que no se pueda pegar; y sin salario solo dice que no hay quincena ni cajita) · **[tarjeta T13]** |
| H11 | El campo de monto de «Anotar a mano» | El mismo campo de monto de toda la app (`field` con `data-amt`, `:2451`), con comas al escribir (6l M, v7.60) | **sin fuente** · **[tarjeta T17]** · inferido |

---

## 2. Los números nuevos que se ven en pantalla

Notación de pro-reglas §3 (l. 64–70): `inc`, `ess`, `debt`, `fund` y `yr` son las cinco partes de `monthParts()` (`index.html:1755–1757`), en colones enteros. `free = inc − ess − debt − fund − yr` (`freeCash()`, `:1758`). `L` y `N`: último y siguiente día de pago (`paydays()`, `:1949–1950`). `d` = días que faltan = `daysToPayday()` (`:2032`): de la medianoche de hoy a `N`, redondeado, nunca menos de 1; el día de pago es el período entero. `st` = 1000 en colones y 1 en otra moneda (como `weekAmount()`, `:2005`). Todo monto se muestra con `money()` (`:1595`), que redondea a la unidad; un negativo va con «−» (U+2212) delante, pegado al monto (6l T6).

### N1 · El monto de un gasto (R2, R2b, R15, R16)
- **Fórmula:** pegado: el número de la primera marca de colones que tenga número (primero el de después, si no el de antes), leído con `numS` (`:2442`) y redondeado (`Math.round`, el .5 sube). A mano: `Math.round(numS(campo))`.
- **Vale si:** 1 ≤ a < 10¹². Si no, no se anota.
- **Igual a:** el monto de la hoja del gasto = su fila en «Esta semana» = lo que suma en N3, N4, N5 y N7.
- **Casos raros:** la tabla de R2 (pro-reglas l. 100–116 y 430–449). Comprobado en node con el `numS` de la v7.64: «6.450.» da 0; «6,450.00», «6.450,00» y «6.450» dan 6450; «12 500,00» da 12500; «6,45» da 6,45 (→ 6). `numS` ya quita los espacios, también U+00A0. Con la app en otra moneda no se lee ningún aviso (R2b, T4): solo a mano, y «3.75» guarda 4 y «0.40» no se anota (R15, T5). R2 deja que el número de antes de la marca empiece pegado a «/» o «:»: sin monto después, «… 14:32 CRC» anota ₡32 y «… 05/10/2026 colones» anota ₡2,026 (lo vio la revisión de la matemática). Ningún aviso real debería venir así. Para cerrarlo, la regla del final del número vale también para el principio (**sin fuente**; no cambia T2).

### N2 · «Por semana · unos {semana} · con lo anotado» (R7, la cajita)
- **Cuándo sale:** con el PRO, `ess > 0` y `free > 0`. Si no, no hay cajita y la de los días va sola y ancha (como la C5 de la v7.66, inferido).
- **Fórmula:** `G` de R5; `r = free − G`.
  - `r < 0`: rótulo «No alcanza por» (`mn_short`), número `−r`, sin rojo.
  - `d < 7`: rótulo «Hasta el {día de pago}», número `⌊r ÷ st⌋ × st`.
  - Si no: `por día = ⌊r ÷ d⌋` y `semana = ⌊7 × por día ÷ st⌋ × st`.
- **Redondeo:** siempre hacia abajo, al millar en colones y a la unidad en otra moneda.
- **Igual a:** el último número de su hoja (N3). `−r` = el monto de «No alcanza por {amount}» debajo del total de «Tu mes» (N5, total).
- **Casos raros:**
  - Ejemplo (calculado): `free` ₡650,000, `G` ₡35,000, hoy 20 oct, día de pago 30 → `d` = 10, `r` = ₡615,000, por día ₡61,500, semana ₡430,000. Hoy 25 oct → `d` = 5 → «Hasta el 30 · unos ₡615,000».
  - El monto da ₡0 con `r > 0` cuando `7 × por día < 1000`: con `d` = 20, `r` = ₡2,859 da ₡0 y `r` = ₡2,860 da ₡1,000 (calculado). Qué se muestra entonces: **[tarjeta T6]** (R7 paso 6 dice «₡0»; la C5 de la v7.66 esconde «Por día» cuando da 0). **El ejemplo de pro-reglas está mal** (K4).
  - `r = 0` exacto: semana ₡0, no «No alcanza» (también T6).
  - Con `d < 7` y 0 < `r` < ₡1,000 también da ₡0: «Hasta el {día} · unos ₡0» (T6).
  - El día de pago, `d` es el período entero (28 a 31), no 0.
  - Con `G = 0` no da lo mismo que «Por día» × 7 (la v7.66 divide entre el período y redondea a la centena). Al prender el PRO, el número cambia (R7, bordes).

### N3 · La hoja de «Por semana» (R7)
- **Filas:** «Lo que te queda» = `free` · «Lo gastado · de lo que te queda» = `−G` (o ₡0) · «Te queda hoy» = `r` · «Por día · entre {d} días» = `⌊r ÷ d⌋` · «Por semana · por 7, redondeado» = semana.
- Con `d < 7`: después de «Te queda hoy», una sola cajita «Hasta el {día de pago} · unos {⌊r ÷ st⌋ × st} · Redondeado». Con `r < 0`: «No alcanza por {−r}» ancha.
- **Igual a:** «Lo que te queda» = el número grande de Tu plata = el total de «Tu mes» = la cajita «Hasta tu día de pago» de Hoy (6m.1 f 2, spec l. 2250). `{d}` = el número de la cajita de los días de Tu plata (`:2014`). El último número = la cajita N2.

### N4 · «Esta semana anotaste {W}» y «{n} sin grupo» (R8)
- **Fórmula:** `lunes = hoy − ((día de la semana + 6) mód 7)`. `W = Σ a` de **todos** los gastos con `lunes ≤ d ≤ hoy`, de los dos lados. `n` = cuántos de esos tienen `k = ''`.
- **Redondeo:** ninguno: son enteros.
- **Igual a:** la suma de las filas de la hoja «Esta semana»; `n` = las filas «Sin grupo» de esa hoja.
- **Casos raros:** no se corta en el día de pago. Cuenta lo básico entero, `G` no: son dos cifras distintas en la misma tarjeta (PF4 B lo avisaba: **[la vio, no la dijo]**). Sin gastos esta semana, no hay línea. Un gasto de mañana (de un archivo) no cuenta.

### N5 · Las barras de «Tu mes» y sus líneas (R9)
- **Lo básico:** pinta `B ÷ ess`, entre 0 y 100 %. «Gastaste {B}» si `B > 0` (R9). Que vaya **en lugar de** la línea chica «Casa, comida, pasajes y recibos» (`mn_o_ess_s`), como en la P (`ed_p.py:168`), es **sin fuente**: **[tarjeta T8]**. Con la v7.65 encaja con el estado en la línea chica de las otras filas (K16). `B` = Σ de los gastos del período con `g = b` (R4).
- **Tus deudas:** con deudas con saldo, pinta `Σ (paidTotal + part) ÷ debt` de las filas de `monthPayments()` (`:1731–1747`). **Sin deudas con saldo, va llena siempre que la fila sale**, sin contar filas (R9, pro-reglas l. 178: «Sin deudas con saldo, debt es lo pagado y la barra va llena»). Contar filas ahí no sirve: las filas son del mes del calendario y `debt` cuenta desde el último día de pago (`:1755–1757`). Si la última deuda se pagó el día de pago del mes anterior, `monthPayments()` da 0 filas, la fila dice «Pagadas este mes ✓» y la cuenta daría 0 % (corrido por la revisión de la matemática en la v7.64: ₡50,000 pagados el 30 set, día de pago 30, hoy 10 oct, `debt` ₡50,000). La barra no usa `dA`: queda igual con la cuenta de N6 de la versión 5. Lo de `part`: **[tarjeta T7]**.
- **Ahorro de emergencia:** pinta lo agregado desde `L` ÷ el ahorro al mes, solo si es > 0. Es la misma suma del ✓ de esa fila (`fundDone`, `:2020`). Inferido: la barra llena coincide con el ✓, salvo medio colón (el ✓ usa `≥ fm − 0,5`).
- **Gastos del año:** sin barra.
- **Total:** solo si `free > 0`, la barra pinta `G ÷ free` y debajo va una línea: «Gastaste {G}» (`pp_spent_amt`) si `0 < G ≤ free`, o «No alcanza por {G − free}» si `G > free`. Con `G = 0` no hay línea: no sale «Gastaste ₡0», como en lo básico con `B = 0` (**sin fuente**: R9 no lo dice para el total). Con `free ≤ 0` no hay barra ni línea; con `free = 0` y `G > 0`, una línea «No alcanza por {G}» saldría sin la cajita N2 (que pide `free > 0`) y rompería el «Igual a» de abajo. El costo: con `free = 0` y gastos anotados, el PRO no dice que no alcanza; arriba ya dice «Lo que te queda ₡0». Este último usa `r_h_short` («No alcanza por {amount}» / «Short by {amount}»), que ya está en la app (la cajita de Hoy, `:1843`): no hace falta `pp_short_amt`.
- **Igual a:** «No alcanza por {G − free}» sale justo cuando la cajita N2 dice «No alcanza por», con el mismo monto. El número va siempre en texto.
- **Casos raros:** con `free ≤ 0` no hay barra del total ni cajita N2. Con `free < 0`, arriba ya dice «No alcanza por» (`mn_short`, `:2011`; con `free = 0` dice «Lo que te queda» y ₡0), y con la v7.65 debajo del total va «Qué podés mover ›» (K16). Un pago de más llena la barra de deudas, aunque otra deuda siga por pagar; no pasa de 100 %.

### N6 · Las dos cajitas de la quincena, el plan (R10)
- **Cuándo salen:** con el PRO, «Por quincena» elegido, `0 < a` guardado y `inc > 0`.
- **Fórmula:** `a1 = mín(redondeo(a), inc)`; `a2 = inc − a1`. `e1 = ⌊ess ÷ 2⌋`, `e2 = ess − e1`; `y1 = ⌊yr ÷ 2⌋`, `y2 = yr − y1`. `dA = mín(debt, redondeo(Σ parte del plan del mes de cada deuda que vence el 15 o antes, con dueThisMonth))`, **haya o no deudas con saldo**. Sin deudas con saldo, `debt` es lo pagado y las filas son las de lo pagado: cada pago pesa en la quincena de su fila, con lo pagado y no con la parte del plan (K5; S4 y S5, abajo). Esto se aparta de la letra de R10 («Sin deudas con saldo, dA = 0», pro-reglas l. 191): con esa excepción, pagar la última deuda mueve las cajitas (abajo), y eso choca con «Con la parte del plan, pagar no mueve las cajitas» (pro-reglas l. 195). Las cuentas de R10 no están aprobadas («propuesta, falta el sí de Wilmer», pro-reglas l. 185): va en T10. `dB = debt − dA`. El ahorro, entero en la segunda. `q1 = a1 − (e1 + dA + y1)`; `q2 = a2 − (e2 + dB + y2 + fund)`.
- **Redondeo:** las mitades hacia abajo en la primera; el resto en la segunda. Todo entero.
- **Invariante:** `q1 + q2 = free`.
- **Igual a:** cada cajita = el «Queda» de su bloque en la hoja (cuando no es la de hoy).
- **Casos raros:** `a ≥ inc` desde un archivo: `a2 = 0`. Lo básico impar: ₡400,001 da `e1` = ₡200,000 y `e2` = ₡200,001. `q2 < 0` es común aunque el mes alcance, porque el ahorro va entero en la segunda. Con deudas con saldo, pagar no mueve `dA` (la parte del plan); **la app no expone esa parte en las filas pagadas** (conflicto K5). Al pagar la última, las filas pagadas pasan a pesar con lo pagado. Si lo pagado desde el día de pago es igual al pago al mes, no se mueve ninguna cajita (S1 y S3, abajo). Si pagaste de más, cambia `free`: lo de más cae en la quincena en que vence la deuda que lo recibió, y la otra cajita no se mueve (S4 y S5, abajo; corrido). Eso es cierto porque sin deudas con saldo pesa lo pagado; con la parte del plan, lo de más caería siempre del 16 en adelante (M53). Con una deuda liquidada con menos de su parte (la parte traía el interés del mes y se pagó de contado, `:1742`), `free` sube y la diferencia cae igual en la quincena de esa deuda: inferido por la revisión, no corrido. Con 0 filas (la última deuda pagada el día de pago del mes anterior), `dA` = 0 y lo pagado pesa entero en la segunda: las filas son del mes del calendario (lo vio la revisión; pasa igual con la excepción).
- **El `mín(debt, …)` sí hace falta.** Dos casos corridos en Chromium sobre la v7.64 (`m29.py`; ver M29), los dos con la Tarjeta activa (₡1,000,000, mínimo ₡20,000, vence el 20) y pago al mes de ₡50,000 (`debt` = ₡50,000):
  - Una deuda quitada después de pagarle ₡300,000 el 5 deja una fila de ₡300,000 que vence el 5. Con el `mín`, los ₡50,000 caen enteros en la primera quincena. A la Tarjeta, que vence el 20, le faltan ₡20,000 (su fila pide su mínimo), y esos ₡20,000 no pesan en la segunda: no se cumple «cada deuda en su quincena» (dicho en T10).
  - La deuda cubierta por el pago de la bienvenida (₡60,000 el 3) sale como una fila de deuda quitada que vence el 3, con ₡60,000 (K5). Con el `mín`, `dA` = ₡50,000 y `dB` = 0; sin él, `dB` = −₡10,000.
- **Sin deudas con saldo, también de las filas.** Corrido en Chromium sobre la v7.64, pagando por la hoja de pago de la app (`shPay` y `payConfirm`, `:2455`, `:2477`). Son los casos S1 y S3 de la revisión de la versión 4 y S4 y S5 de la de la versión 5, en `m29.py`. ₡1,000,000 al mes, ₡300,000 del 1 al 15, lo básico ₡400,000, día de pago 30, pago al mes ₡50,000:
  - S1: una sola deuda de ₡50,000 que vence el 10. Hoy el 10, la pagás el 10. Antes y después, ₡50,000 / ₡500,000. Con la excepción, después ₡100,000 / ₡450,000: la cajita de hoy sube ₡50,000 justo al pagar ₡50,000.
  - S3: el Celular (₡30,000, vence el 5) pagado el 5, y la Tarjeta (₡20,000, vence el 20) es la última. Hoy el 20, la pagás el 20. Antes y después, ₡70,000 / ₡480,000. Con la excepción, ₡100,000 / ₡450,000: la cajita de hoy baja ₡30,000 por un pago del 5.
  - En S1 y S3, `debt` sigue en ₡50,000 y `free` en ₡550,000: lo pagado desde el día de pago es igual al pago al mes. Las dos cuentas cumplen `q1 + q2 = free`: el invariante no lo ve; comparar cada cajita antes y después, sí.
  - S4: una sola deuda de ₡80,000 (mínimo ₡50,000, vence el 10). Hoy el 10, la liquidás con ₡80,000. `free` baja de ₡550,000 a ₡520,000. Antes ₡50,000 / ₡500,000; después ₡20,000 / ₡500,000: la cajita de hoy baja los ₡30,000 de más que salieron hoy. Con la parte del plan (M53), ₡50,000 / ₡470,000: la de hoy no baja y baja la del 16. Con la excepción, ₡100,000 / ₡420,000.
  - S5: el Celular (parte ₡30,000, vence el 5) liquidado el 5 con ₡40,000; la Tarjeta (₡20,000, vence el 20) es la última. Hoy el 20, la pagás con ₡20,000, lo que pide su fila. `free` baja de ₡550,000 a ₡540,000. Antes ₡70,000 / ₡480,000; después ₡60,000 / ₡480,000: los ₡10,000 de más del 5 caen del 1 al 15 y la cajita de hoy no se mueve. Con M53, ₡70,000 / ₡470,000: la de hoy baja por un pago del 5. Con la excepción, ₡100,000 / ₡440,000. El costo de lo pagado: al pagar la Tarjeta, el Celular pasa de pesar ₡30,000 a pesar ₡40,000, en su quincena.
  - En `m29.py`, la parte del plan de una deuda con saldo sale como en la revisión: la fila del mismo mes sin pagos, con los saldos de inicio (`:1739–1742`). Es un supuesto: el campo de K5 todavía no existe.
  - El costo: sin la Tarjeta, el primer caso de M29 no tiene deudas con saldo. `debt` es lo pagado (₡300,000) y la fila vence el 5. Cajitas −₡200,000 / ₡500,000, y sale «Pasá ₡200,000 de la otra quincena.». Es lo que pasó: salieron ₡300,000 el 5. Con la excepción daba ₡100,000 / ₡200,000, que dice que del 1 al 15 te quedan ₡100,000 después de pagar ₡300,000 el 5 (M50).
  - La barra de deudas no cambia: sin deudas con saldo va llena siempre que la fila sale (N5, T22).

### N7 · La cajita de la quincena de hoy (R10b)
- **Fórmula:** `h = 1` si el día de hoy es 15 o menos; si no, `h = 2`. `I` = el 1 o el 16 del mes de hoy. `Bh`, `Qh` = Σ de los gastos con `I ≤ d ≤ hoy` y `g = b` o `g = q`. `eh = e1` o `e2`. `Gh = Qh + máx(0, Bh − eh)`. `qh' = qh − Gh`. La otra cajita dice su `qk` del plan.
- **Lo que se ve:** la de hoy, `qh'` con su signo y «queda, con lo anotado»; la otra, `qk` y «queda». Sin rojo.
- **Igual a:** el «Queda» del bloque de hoy en la hoja (N8). La otra, su «Queda» del plan.
- **Casos raros:** cuenta desde `I` aunque `I < L` (excepción a R4). El 16, la primera vuelve al plan. El 1, las dos. Las cajitas suman `free − Gh`, y «Te queda hoy» (N3) es `free − G`: pueden no coincidir (dicho y aceptado, 8e 13 A). Lo básico impar en la segunda: `eh = e2`, no `e1`.

### N8 · La hoja de la quincena (R10, R10b, 13 A)
- Dos bloques: Entra (`a1` / `a2`), Sale (`−s1` / `−s2`), Queda.
- En el bloque de hoy, entre Sale y Queda: «Lo gastado · desde el 1» (o «desde el 16») = `−Gh`, y Queda = `qh'`.
- **Igual a:** Entra − Sale − Lo gastado = Queda = la cajita.

### N9 · «Pasá {x} de la otra quincena.» (12 A y P3)
- **Sin nada que reste en la quincena de hoy** (`Gh = 0`): la frase del plan, como R10, en las dos quincenas (pro-reglas l. 463–466). 12 A no habla de este caso: su pregunta era «Cuando ya anotaste gastos en la quincena de hoy…» (`preguntas.md` l. 37). Que el corte sea `Gh = 0` y no «ningún gasto con fecha en la quincena» es **sin fuente**: con `Gh = 0` la cajita dice lo mismo que el plan, así que la frase del plan no la contradice.
- **Hasta el 15** (`h = 1`), con `Gh > 0`, lo aprobado (12 A): con `q1'` y `q2`. Si `q2 < 0` y `q1' ≥ −q2`, sale con `x = −q2`.
- **Hasta el 15, con `Gh > 0` y `q1' < 0`:** 12 A dice «sale solo si q1' alcanza». Leída al pie, no sale (A de P3). La B de P3 lo saca con `x = −q1'` si `q2 ≥ −q1'`: es una extensión. **[pregunta a Wilmer] P3.**
- **Desde el 16:** con `q1` y `q2` del plan, como R10.
- **Igual a:** la frase debajo de las cajitas = la de la hoja (H9).
- **Casos raros:** el ejemplo de N2 de la tanda: ₡1,000,000, ₡700,000 del 1 al 15, lo básico ₡400,000, ahorro ₡200,000 → `q1` ₡500,000, `q2` −₡100,000. El 10, sin gastos: «Pasá ₡100,000…». Con ₡450,000 de Gustitos: `q1'` ₡50,000, no sale. Con ₡520,000: `q1'` −₡20,000, no sale «Pasá…» con ninguna lectura (la segunda también es negativa) (calculado, `ej.py`). Desde el 16, «Pasá…» puede pedir plata que los gastos de la primera ya se comieron (dicho en N2; aceptado con 12 A).

### N10 · «Esta quincena no alcanza por {x}.» (P3)
- **Fórmula propuesta** (pro-reglas l. 214–219, lectura de quien construye): sale si `qh ≥ 0` y `qh' < 0`, con `x = −qh'`. Va debajo de las cajitas, sin rojo. Si sale o no: **[pregunta a Wilmer] P3**, renglón aparte. **[la vio, no la dijo]** (escrita en N2, `preguntas.md` l. 56).
- **Casos raros:** si el plan ya era negativo (`qh < 0`), no sale: la cajita muestra el negativo. Con la lectura B de P3 puede salir junto con «Pasá…».

### N11 · «Anotado: {amount}» y «¿Quitar este gasto de {amount}?»
- `amount` = el monto del gasto, con `money()`. Igual a N1.

---

## 3. Pantallas y textos nuevos (ES y EN)

### 3a. Las pantallas

1. **Tu plata con el PRO prendido** (de arriba abajo, como la Q con PF4 B; **[la vio, no la dijo]** salvo lo marcado):
   - La tarjeta «Lo que te queda» (igual que la v7.66).
   - Las dos cajitas blancas: «Por semana · unos {semana} · con lo anotado» (N2) y «Hasta tu día de pago» (la de hoy).
   - El botón ancho «Pegar lo del banco».
   - «Tu mes», con una barra de 12 px en lo básico, deudas y ahorro, y otra debajo del total (N5; con la v7.65, ver K16); después, la línea «Esta semana anotaste {W}» con «{n} sin grupo» (N4), que abre la hoja «Esta semana»; después, las dos cajitas de la quincena en papel con `--hair` (N6, N7) y, debajo, «Pasá…» o «Esta quincena no alcanza…» (P3).
   - El ahorro de emergencia y los gastos del año, como hoy.
   - «Anotar a mano»: **lugar por decidir** (P2).
   - La fila «Presupuesto PRO · Activo» (sin etiqueta, Q8 A).
   - «¿Cómo funciona esta pantalla?».
2. **Tu plata con el PRO apagado:** la de la v7.66, igual al píxel (R14, T14), más la fila «[PRO] Anotá lo que gastás ›» con la etiqueta de 44 al final, arriba de la ayuda.
3. **La hoja del PRO:** etiqueta de 72, «Presupuesto PRO», tres líneas, el precio, «Activar el PRO» o «Apagar el PRO» y «Ahora no», del mismo tamaño y sin nada marcado.
4. **La hoja de un gasto** (después de pegar o al tocar «Cambiar»): el comercio (con `esc()`, regla 6) o el grupo, el monto, la fecha en palabras (`dateWords`, `:1615`), «Grupo» con cuatro botones (tocar el marcado lo deja «Sin grupo»), la frase de abajo (`pf_a_hint`, o lo que salga de P4), «Quitar» (`remove_short`) y «Listo».
5. **La hoja «Esta semana»:** filas con comercio, grupo y fecha; «Cambiar» y «Quitar» en cada una; «Pegar lo del banco» abajo. Sin gastos: «Esta semana no anotaste nada.».
6. **La hoja «Anotar a mano»:** título, «¿Cuánto gastaste?», los cuatro grupos, «Anotar». Cuando no se lee el aviso o la app no está en colones, se abre sola con el aviso arriba (`pf_noread` o `pf_onlycrc`).
7. **Cuando el teléfono no deja leer lo copiado** (H2): pantalla nueva o no, según **P5**.
8. **La hoja de «Por semana»** (N3).
9. **La hoja de la quincena** (N8).
10. **La hoja del ingreso** (la de la v7.66), al «Cambiar» y solo con el PRO: «¿Cada cuánto te pagan?» con «Una vez al mes» y «Por quincena»; con «Por quincena», «Lo que te llega del 1 al 15». Se guarda solo si 0 < monto < lo que te llega al mes.
11. **La hoja «Lo básico»:** la puerta 11b, «Anotá lo que gastás ›» (H5, T18), que abre la hoja del PRO.
12. **El recorrido de Tu plata:** con el PRO, el primer consejo usa `pp_ct_mn1_b`.

### 3b. Los textos

**Ya aprobados** (no van en ninguna tarjeta):
- PF-TXT A (12 oct, 11:26 p. m., «Sí, todos», 32 `pf_` y 14 de la P). Los que usa la v7.70:

| Clave | Español | Inglés |
|---|---|---|
| `pf_on` / `pf_off` | Activar el PRO / Apagar el PRO | Turn on PRO / Turn off PRO |
| `pf_active` | Activo | On |
| `pf_row` | Anotá lo que gastás | Log what you spend |
| `pf_tag` | PRO | PRO |
| `pf_paste` | Pegar lo del banco | Paste from your bank |
| `pf_grp` | Grupo | Group |
| `pf_g_com` · `pf_g_pas` · `pf_g_rec` · `pf_g_gus` | Comida · Pasajes o gasolina · Recibos · Gustitos | Food · Bus fares or gas · Bills · Little treats |
| `pf_nog` | Sin grupo | No group |
| `pf_a_hint` | Ya cuenta. Si no elegís un grupo, queda sin grupo. | It already counts. If you don't pick a group, it stays without one. |
| `pf_week` | Esta semana anotaste {amount} | This week you logged {amount} |
| `pf_nog_1` / `pf_nog_n` | 1 sin grupo / {n} sin grupo | 1 without a group / {n} without a group |
| `pf_wk_h` | Esta semana | This week |
| `pf_none_wk` | Esta semana no anotaste nada. | You haven't logged anything this week. |
| `pf_q_left` | queda | left |
| `pp_off_t` | Presupuesto PRO | PRO budget |
| `pp_off_1` · `pp_off_2` · `pp_off_3` | Anotá lo que gastás y mirá cuánto te queda por semana. · Tu mes en barras, grupo por grupo. · Si te pagan por quincena, lo de cada una. | Log what you spend and see what's left per week. · Your month in bars, group by group. · If you're paid twice a month, each paycheck's share. |
| `pp_off_price` | Precio en colones: por definir | Price in colones: to be decided |
| `pp_off_no` | Ahora no | Not now |
| `pp_q_eb` | Por quincena | By paycheck |
| `pp_q1` / `pp_q2` | Del 1 al 15 / Del 16 al fin de mes | 1st to 15th / 16th to end of month |
| `pp_in` · `pp_out` · `pp_rest` | Entra · Sale · Queda | Comes in · Goes out · Left |
| `pp_move` | Pasá {amount} de la otra quincena. | Move {amount} from your other paycheck. |
| `pp_added` | Anotado: {amount} | Logged: {amount} |

- **Ojo con `pf_a_hint`:** es falso cuando el gasto viene con un grupo marcado (R2: el grupo del último gasto del mismo comercio; así lo hace la Q, `pfLast` en `ed_pf.py:140`, y la Q siempre muestra `pf_a_hint`, l. 151). Queda en un grupo, no «sin grupo». **[pregunta a Wilmer] P4.**
- **Ojo con «Por quincena»:** en español es el mismo texto en dos claves, y en inglés son dos: `pp_q_eb` «By paycheck» (aprobado, rótulo de las cajitas) y `pp_q_q` «Twice a month» (4b, opción en la hoja del ingreso). El spec aprobó «twice a month» para la quincena (spec l. 1255, 12 oct: «twice a month en v7.61»). Se le dice en P1.
- 8e 13 A (17 oct): `pf_q_since_1` «desde el 1» / «since the 1st» y `pf_q_since_16` «desde el 16» / «since the 16th».
- Ya en la app: `mn_left_eb`, `mn_short`, `r_change` («Cambiar»), `tour_done` («Listo»), `cancel`, `ct_help`, `eb_until`, y dos que el PRO reusa en lugar de claves nuevas: `remove_short` / `wz_remove` («Quitar» / «Remove», en lugar de `pp_rm`) y `r_h_short` («No alcanza por {amount}» / «Short by {amount}», en lugar de `pp_short_amt`).
- De la v7.66: `px_day_eb` («Por día», 8f 14 A, 17 oct, spec l. 1383). `px_day_round` («Redondeado» / «Rounded»): la página de la tanda v7.64 dice que los cuatro textos de la hoja «Por día» ya se aprobaron con O10 A (13 oct). **Inferido** que «Redondeado» es uno de ellos; si no, va a la tarjeta 4b.
- Fuera de la v7.70 (no se cargan): `pf_b_hint`, `pf_later`, `pf_pend_*`, `pf_wk_left`, `pf_wk_over`, `pf_k_*`, `pf_q_two`, `pf_q_left_amt`, `pp_door` (H5), `pp_spent_eb`, `pp_spent_in`, `pp_from`, `pp_g_q`, `pp_none`, `pp_total`, `pp_off_see`, `pf_seal_alt`, `pp_rm`, `pp_short_amt`.

**Faltan: la tarjeta 4b, al día** (pregunta P1). Es la de pro-reglas §4b (l. 353–394) sin `pf_q_since_*` (aprobados con 13 A) y sin `pp_rm` ni `pp_short_amt` (ya hay claves en la app). Son 26: 20 de las maquetas O y P, que están en la Q, y 6 nuevos.

| Clave | Dónde | Español | Inglés | Nota |
|---|---|---|---|---|
| `px_wk_eb` | N2, N3 | Por semana | Per week | de la maqueta O |
| `px_wk_about` | N2, N3 | unos {amount} | about {amount} | de la O; puede que ya entrara con O10 A (inferido, no confirmado) |
| `pp_logged` | N2 | con lo anotado | with what you logged | |
| `pp_until` | N2, N3 con menos de 7 días | Hasta el {payday} | Until the {payday} | |
| `pp_spent_k` | N3, N8 | Lo gastado | Spent | Wilmer la vio en la foto n3-A de la tanda única **[la vio, no la dijo]** |
| `pp_spent_sub` | N3 | de lo que te queda | from what's left | |
| `pp_today` | N3 | Te queda hoy | You have left today | la vio en n3-A |
| `pp_over` | N3 | entre {n} días | over {n} days | `n` ≥ 7 siempre: no hace falta «1 día» |
| `pp_x7` | N3 | por 7, redondeado | times 7, rounded | |
| `pp_s2a_b` | N3 | Lo que te queda en el mes, menos lo gastado, repartido hasta que te paguen. | What you have left this month, minus what you spent, spread until payday. | |
| `pp_s2a_n` | N3 | Lo básico ya está restado: de ahí solo cuenta lo que te pasés. | Essentials are already taken out: from those, only what goes over counts. | va por PRO-3 A |
| `pp_spent_amt` | N5 | Gastaste {amount} | You spent {amount} | |
| `pp_rm_q` | R11 | ¿Quitar este gasto de {amount}? | Remove this {amount} expense? | |
| `pp_rm_aria` | lector de pantalla | Quitar el gasto de {amount} | Remove the {amount} expense | |
| `pp_q_ask` | hoja del ingreso | ¿Cada cuánto te pagan? | How often are you paid? | |
| `pp_q_m` | hoja del ingreso | Una vez al mes | Once a month | |
| `pp_q_q` | hoja del ingreso | Por quincena | Twice a month | el rótulo de las cajitas (`pp_q_eb`, aprobado) dice «By paycheck»: dos inglés para «Por quincena» |
| `pp_q_first` | hoja del ingreso | Lo que te llega del 1 al 15 | What you get for the 1st to 15th | |
| `pp_ct_mn1_b` | recorrido de Tu plata, con el PRO | Es lo que te queda del mes para lo que no está en lo básico, y cuánto es por semana con lo que anotaste. Tu ahorro de emergencia sigue aquí, más abajo. | It is what is left of the month for what is not in your essentials, and how much that is per week with what you logged. Your emergency savings are still here, further down. | |
| `pp_add` | hojas 6 y 7 | Anotar | Log it | |
| `pf_hand` | fila y título de la hoja 6 | Anotar a mano | Log it by hand | nueva (PRO-4 A) |
| `pf_hand_q` | hoja 6 | ¿Cuánto gastaste? | How much did you spend? | nueva |
| `pf_noread` | hoja 6 | No encontramos el monto en lo que pegaste. | We couldn't find the amount in what you pasted. | nueva (R2) |
| `pf_onlycrc` | hoja 6 | Con la app en otra moneda, por ahora no leemos avisos. | With the app in another currency, we can't read notices yet. | nueva (R2b) |
| `pf_q_left_log` | N7 | queda, con lo anotado | left, with what you logged | nueva; la vio en n2-A y n3-A **[la vio, no la dijo]** |
| `pf_q_short` | N10 | Esta quincena no alcanza por {amount}. | This paycheck is short by {amount}. | nueva; **[la vio, no la dijo]**: escrita en la pregunta N2 (`preguntas.md` l. 56), no en foto; si entra, lo decide el renglón 1 de P3 |

Si P4 sale con su A o su C, se suma un texto (el de esa opción). Si P5 sale A, se suma `pf_paste_hint` (**sin fuente**). Si el renglón 1 de P3 sale B, se quita `pf_q_short`. Ningún texto se arma con pedazos (regla 7). `{amount}` y `{payday}` los llena la app.

---

## 4. La tanda para Wilmer (una sola)

T061 (14 oct, Tablero, `docs/avisos.md`) pidió «una sola tanda» para lo que quedaba de la v7.64, la v7.65 y el arte de la bienvenida. Aplicarlo a la v7.70 es una lectura mía.

Cinco preguntas con foto (P1–P5) y una tarjeta aparte (4b), en el mismo envío. Las fotos son de una maqueta sobre la v7.66, no de la app, a 390 px salvo que diga otra cosa, con reloj fijo el 20 oct y día de pago 30 salvo que diga otra cosa.

### P1 · Los textos del PRO que faltan (tarjeta de textos)
**La pregunta:** «Son los textos del PRO que nunca aprobaste uno por uno: la cajita «Por semana», su hoja, «Gastaste» en «Tu mes», quitar un gasto, la quincena en la hoja del ingreso, «Anotar a mano», el aviso cuando la app no está en colones, el consejo del recorrido y lo de la cajita de la quincena. Son 26. ¿Los aprobás?»
- **A (recomendada) · Sí, todos.** *Por qué:* 20 vienen de las maquetas O y P y están en la Q; 6 son nuevos, de lo que ya elegiste (anotar a mano, la app en otra moneda y la cajita de la quincena de hoy). *Costo:* aprobás textos que nunca viste en la app: la mayoría solo los ves en estas fotos de maqueta. Si en el iPhone alguno no te gusta, se cambia en otra vuelta.
- **B · Todos menos los que anoto en la nota.** *Costo:* cada uno que no apruebes se reescribe y vuelve con foto. El PRO espera esos textos: sin ellos no se construye la pantalla que los usa.
- **Un detalle que se dice:** «Por quincena» va en inglés de dos formas: «By paycheck» arriba de las cajitas (ya aprobado) y «Twice a month» en la hoja del ingreso (aquí). «Twice a month» es lo que aprobaste el 12 oct para la quincena. Si querés uno solo, decilo en la nota.
- **Un detalle de la cuenta:** el 26 incluye «Esta quincena no alcanza por…», que depende del renglón 1 de P3; si ahí decís B, son 25. P4 y P5 pueden sumar uno cada una.
- **Fotos** (de día, en español y en inglés, salvo las de noche):
  1. Tu plata con el PRO entera: «Por semana · unos ₡430,000 · con lo anotado», las barras con «Gastaste», la línea de la semana y las dos cajitas.
  2. La hoja de «Por semana» con las cinco cajitas.
  3. La misma cajita a 5 días del pago: «Hasta el 30 · unos ₡615,000» (se ve «hasta el 30» dos veces).
  4. La hoja «Anotar a mano» abierta sola, con «No encontramos el monto en lo que pegaste.».
  5. La misma hoja con la app en dólares: «Con la app en otra moneda, por ahora no leemos avisos.».
  6. La hoja del ingreso con «¿Cada cuánto te pagan?».
  7. La confirmación «¿Quitar este gasto de ₡6,450?».
  8. El recorrido de Tu plata con el PRO, en el primer consejo («Es lo que te queda del mes para lo que no está en lo básico…»).
  9. **De noche:** la fila «Anotá lo que gastás» con la etiqueta de 44 y la hoja del PRO con la de 72, para ver el aro (Q9: de noche casi no se veía).
  10. **De noche:** «Tu mes» con las dos cajitas de la quincena en color papel, con su borde fino (10 A).

### P2 · Dónde va «Anotar a mano»
**La pregunta:** «Dijiste «que esté abajo mejor, arriba está muy atravesado». ¿Dónde va la fila «Anotar a mano ›»?»
- La opción que viste el 15 oct decía «Al lado» de «Pegar lo del banco» (primera versión de las reglas del PRO, l. 260, commit 3191669). «Abajo» se puede leer de dos formas: más abajo en la pantalla (A, B, C) o debajo del botón en vez de al lado (D).
- **A (recomendada) · Al final de Tu plata, justo arriba de «Presupuesto PRO · Activo».** *Por qué:* está siempre, aunque no hayas anotado nada esta semana; no se mete entre los números; «Pegar lo del banco» sigue siendo el botón grande de arriba; y deja la parte de arriba como está, que es lo que leo en «arriba está muy atravesado». *Costo:* Tu plata crece una fila (unos 56 px), y queda lejos del botón de pegar.
- **B · Dentro de «Tu mes», debajo de «Esta semana anotaste…».** *Por qué no:* mete una acción dentro de la cuenta del mes. *Costo:* «Tu mes» crece una fila.
- **C · Solo dentro de la hoja «Esta semana», debajo de «Pegar lo del banco».** *Costo:* esa hoja se abre desde la línea de la semana, que solo sale si ya anotaste algo esta semana. El lunes, sin nada anotado, no hay cómo llegar, salvo cuando falla un aviso.
- **D · Justo debajo del botón «Pegar lo del banco».** *Por qué:* las dos formas de anotar quedan juntas, y es el cambio más chico frente a «Al lado». *Costo:* sigue en la parte de arriba, entre las cajitas y «Tu mes»; si «atravesado» era por estar arriba, no lo arregla. Tu plata crece una fila ahí.
- En las cuatro, el mismo campo se abre solo cuando no se lee un aviso o la app no está en colones (PRO-4 A).
- **Fotos:** Tu plata con el PRO, a 390 y a 320 px, de día, una por opción: para A, bajada hasta el final; para B, hasta «Tu mes»; para C, la hoja «Esta semana» abierta; para D, sin bajar, con el botón de pegar y la fila debajo a la vista. Una quinta: la hoja «Anotar a mano» abierta (es la misma en las cuatro).

### P3 · Cuando la quincena de hoy queda en negativo, ¿qué frases salen?
**Lo que ya decidiste (12 A, 17 oct):** la pregunta era «Cuando ya anotaste gastos en la quincena de hoy, ¿cuándo sale «Pasá…»?» (`preguntas.md` l. 37). Elegiste: hasta el 15, «Pasá…» se calcula con lo que de verdad queda en la primera quincena y con la segunda del plan, y sale solo si la primera alcanza; desde el 16, con el plan. La opción decía: «Nunca contradice la cajita de al lado». Sin nada anotado manda la frase del plan (R10; pro-reglas l. 463–466). Falta lo que pasa cuando la cajita de hoy queda en negativo.

La quincena de hoy queda en negativo de dos formas: lo anotado se la come (caso 1), o el plan mismo ya la deja en negativo, sin nada anotado (caso 2: por ejemplo, una deuda que vence el 10 y te llega poco del 1 al 15).

**Son dos renglones.** Contestá los dos (por ejemplo «P3: 1 A, 2 B»).

**Renglón 1 · ¿Va también «Esta quincena no alcanza por…»?** Sale cuando la quincena de hoy alcanzaba en el plan y lo anotado la deja en negativo, con lo que falta. Si en el plan ya era negativa, no sale: la cajita ya muestra el negativo. La viste escrita en la pregunta N2 («Sale «Esta quincena no alcanza por ₡20,000.» en las dos opciones», `preguntas.md` l. 56), pero contestaste sobre «Pasá…», no sobre esta.
- **A (recomendada) · Sí.** *Por qué:* dice en palabras lo que la cajita dice con un «−», sin rojo; y cuando la otra quincena tampoco alcanza, es la única frase debajo. *Costo:* un texto nuevo (uno de los 26 de P1); con la B del renglón 2, en el caso 1 salen dos frases seguidas con el mismo monto.
- **B · No.** Solo el «−» de la cajita. *Costo:* sin texto nuevo (P1 baja a 25); pero cuando lo anotado te deja en negativo y la otra quincena tampoco alcanza, debajo de las cajitas no sale nada.

**Renglón 2 · Con la cajita de hoy en negativo hasta el 15, ¿sale también «Pasá…»?**
- **A · Como la letra de 12 A: sin nada anotado, la frase del plan; con algo anotado, solo si la primera alcanza.** Con la primera en negativo, no sale. *Por qué:* es la letra de 12 A. Una parte la propongo yo: que «algo anotado» sea solo lo que resta en la cajita (ver abajo). *Costo:* en el caso 2, sin nada anotado se ve «Pasá ₡50,000 de la otra quincena.»; al anotar el primer gasto que resta, aunque sea de ₡2,500 de Gustitos, la frase se va y queda solo «−₡52,500» en la cajita, justo cuando falta más. Si quitás ese gasto, vuelve. Desde el 16, vuelve la del plan.
- **B (recomendada) · Sí, cuando la otra quincena alcanza: «Pasá {lo que falta} de la otra quincena.»** Es la regla de siempre de la quincena, con lo que de verdad queda en la primera. *Por qué:* sin nada anotado da lo mismo que A; con algo anotado, la frase se queda y sube con lo que anotás (₡52,500); y no contradice la cajita de al lado, porque la otra muestra que alcanza. *Costo:* va más allá de la letra de 12 A («solo si la primera alcanza»). Con el renglón 1 en A, en el caso 1 salen dos frases con el mismo monto.
- **Por qué sigo recomendando B (lo volví a pensar con la foto 4):** en la versión 2 el costo de A parecía ser «el caso 2 sin frase quince días», y eso estaba mal: sin nada anotado, A también da la frase del plan. El costo real de A es otro: la frase aparece y desaparece por un gasto chico, y se va justo cuando la quincena está más corta. Eso confunde más que dos frases juntas. La duda: B no es la letra de 12 A, y podés preferir la letra.
- **«Algo anotado»** quiere decir algo que ya resta en la cajita de hoy. Un gasto de Comida que no pasa de la mitad de lo básico no resta: la cajita sigue igual al plan y la frase también. **sin fuente**: así la frase nunca cambia sin que cambie la cajita. Leída al pie, 12 A cuenta cualquier gasto anotado: en el caso 2, con ₡2,500 de Comida, la letra sola no saca «Pasá…» y esta A sí (saca la del plan).

**Fotos** («Tu mes» con las dos cajitas y lo de abajo, de día, en español; hoy 10 oct; las del caso 1 con el renglón 1 en A: si sale B, se va la línea «no alcanza»):
  1. **Caso 1 con A.** Te llegan ₡1,000,000 (₡300,000 del 1 al 15), lo básico ₡400,000, ahorro ₡200,000, sin deudas. El plan: ₡100,000 y ₡300,000. Anotaste ₡150,000 de Gustitos. Cajitas: «−₡50,000 · queda, con lo anotado» y «₡300,000 · queda». Debajo, solo «Esta quincena no alcanza por ₡50,000.».
  2. **Caso 1 con B.** Lo mismo, y debajo «Esta quincena no alcanza por ₡50,000.» y «Pasá ₡50,000 de la otra quincena.».
  3. **Caso 2 sin nada anotado (igual con A y con B).** Te llegan ₡1,000,000 (₡300,000 del 1 al 15), lo básico ₡400,000, una deuda de ₡150,000 al mes que vence el 10, sin ahorro. El plan: −₡50,000 y ₡500,000. Cajitas: «−₡50,000 · queda, con lo anotado» y «₡500,000 · queda». Debajo, «Pasá ₡50,000 de la otra quincena.». La cajita de hoy dice «queda, con lo anotado» aunque no hayas anotado nada: es el texto de esa cajita.
  4. **Caso 2 con un gasto chico, con A.** Lo mismo, con ₡2,500 de Gustitos anotados hoy. Cajitas: «−₡52,500 · queda, con lo anotado» y «₡500,000 · queda». Debajo, nada.
  5. **Caso 2 con un gasto chico, con B.** Lo mismo que la 4, con «Pasá ₡52,500 de la otra quincena.» debajo.
  - Números calculados con las fórmulas de `docs/investigacion/2026-10-20/v770/ej.py` (copia las fórmulas de las reglas: solo muestra que la aritmética cuadra). El caso de ₡2,500 lo corrí aparte con las funciones de ese archivo; `ej.py` trae el mismo caso con ₡30,000.

### P4 · La frase de la hoja del gasto cuando el grupo viene marcado
**La pregunta:** «Cuando pegás el aviso de un comercio que ya agrupaste antes, el gasto viene con ese grupo marcado. Debajo, la hoja dice «Ya cuenta. Si no elegís un grupo, queda sin grupo.», y eso no es cierto: se queda en el grupo marcado. ¿Qué hacemos?»
- **A (recomendada) · Con un grupo marcado, la hoja dice solo «Ya cuenta.»** («It already counts.»). Sin grupo marcado, la frase de siempre. *Por qué:* las dos frases dicen la verdad y casi no hay texto nuevo. *Costo:* un texto nuevo de dos palabras.
- **B · Que nunca venga marcado: siempre «Sin grupo» hasta que lo toqués.** *Por qué:* la frase de siempre queda cierta, sin texto nuevo. *Costo:* cada compra en el súper hay que agruparla cada vez, y mientras no, resta entera de lo que te queda (como dijimos en PRO-3).
- **C · Una frase para los dos casos: «Ya cuenta. Podés cambiar el grupo.»** («It already counts. You can change the group.»). *Costo:* cambia un texto que ya aprobaste.
- **Fotos** (a 390 px, de día, en español; cuatro, porque C cambia la frase en los dos casos):
  1. **A, con grupo marcado:** «AUTOMERCADO» con «Comida» marcado y «Ya cuenta.».
  2. **A o B, sin grupo:** un comercio nuevo, «Sin grupo», con la frase de siempre («Ya cuenta. Si no elegís un grupo, queda sin grupo.»). Es la de A sin grupo y la de B siempre.
  3. **C, con grupo marcado:** «AUTOMERCADO» con «Comida» marcado y «Ya cuenta. Podés cambiar el grupo.».
  4. **C, sin grupo:** el comercio nuevo, «Sin grupo», con «Ya cuenta. Podés cambiar el grupo.».

### P5 · Si el teléfono no deja leer lo que copiaste
**La pregunta:** «Al tocar «Pegar lo del banco», la app lee lo que copiaste del aviso. Si el teléfono no la deja (no sé si el iPhone deja con la app instalada, o si pregunta), ¿qué pasa?»
- **A (recomendada) · Se abre una hoja con un cuadro para pegar con el dedo** (mantener apretado › Pegar), con el título «Pegar lo del banco» y el botón «Anotar». *Por qué:* pegar sigue sirviendo aunque el teléfono no deje leer. *Costo:* una pantalla nueva, dos toques más **y un texto nuevo**: un cuadro vacío sin ninguna instrucción no dice qué hacer. Propuesta (**sin fuente**): «Mantené apretado el cuadro y tocá «Pegar».» / «Press and hold the box, then tap Paste.». Si sale A, P1 sube a 27 textos (26 si el renglón 1 de P3 sale B).
- **B · Se abre «Anotar a mano».** Sin pantalla nueva. *Costo:* si el iPhone nunca deja leer, pegar no sirve nunca y todo es a mano. Y «No encontramos el monto en lo que pegaste.» sería falso, porque no pegaste nada: haría falta otro texto.
- **Antes de contestar, si podés (2 minutos):** en tu iPhone, con la app **instalada** (agregada a la pantalla de inicio), copiá un aviso de tu banco y tocá «Pegar». Eso dice si A hace falta siempre, a veces o nunca. **Un enlace de claude.ai no sirve para esto:** no es la app instalada, y el permiso para leer lo copiado puede ser otro dentro del visor. Hace falta una copia de prueba en Netlify, aparte del enlace que usás, agregada a la pantalla de inicio. **Ese enlace no existe todavía:** hay que publicarlo antes de mandarte la tanda, o esta prueba queda para después. **No comprobado en iPhone.**
- **Fotos:** a 390 px, de día y de noche, en español: la hoja de A vacía (con la instrucción) y con un aviso pegado; la hoja de B.

### 4b · Tarjeta: «Esto va con mi recomendada si no decís nada en 24 h»
**Lo que dice arriba:** «Son reglas del PRO que propuse y nunca te pregunté una por una. Si en 24 horas no decís nada, va la A de cada renglón y te aviso. Si querés otra, poné el número y la letra (por ejemplo «T6 B»). Las que dicen «sin fuente» las propongo yo, sin nada tuyo detrás.»

Son 23 renglones. A es la recomendada en todos. T10 tiene tres opciones (A, B y C).

| # | Qué | A (recomendada) | B |
|---|---|---|---|
| T1 | Desde cuándo cuenta un gasto (R4) | Desde tu último día de pago hasta hoy, como «Lo que te queda» | Desde el 1 del mes |
| T2 | Leer el monto del aviso (R2) | Se lee «₡», «¢», «CRC», «colones», «colon» y «colón» («colon» y «colón» solo justo después de un número, porque Paseo Colón es un lugar). Se toma el número que va después de la marca; si no hay, el de antes. «₡3 200» y «3 200 colones en X» anotan ₡3,200 | Como la maqueta Q, que con «₡3 200» anota ₡3 y con «3 200 colones en X» no anota nada |
| T3 | El nombre del comercio (R2) | Se guarda lo que sigue a «en», en mayúscula y hasta 60 letras | No se guarda: solo el grupo (y no se puede recordar el grupo de cada comercio) |
| T4 | La app en otra moneda (R2b) | Pegar no anota nada y se abre «Anotar a mano» con su aviso | Se lee igual como colones (un aviso de ₡6,450 quedaría como $6,450) |
| T5 | Montos (R1, R15, R16) | Cada gasto en unidades enteras («₡6,45» guarda ₡6); 0, negativos o de un billón o más no se anotan, y si llegan en un archivo no cuentan | Guardar céntimos, aunque la app no los muestra en ningún lado |
| T6 | La cajita del PRO («Por semana» o «Hasta el…») cuando da menos de ₡1,000 (R7 paso 6) | Con el PRO dice «₡0». Sin el PRO, «Por día» no sale cuando da 0, si la C5 de la v7.66 queda en A. La diferencia: con el PRO el número sale de lo que anotaste, y «₡0» te avisa que ya casi no queda | Una sola regla: tampoco sale con el PRO, y la de los días queda sola y ancha (se pierde el aviso justo cuando se acaba la plata) |
| T7 | La barra de deudas (R9) | Pinta también lo pagado a medias | Pinta solo las deudas pagadas enteras, como la maqueta P |
| T8 | «Gastaste ₡X» en lo básico (sin fuente) | Va en lugar de «Casa, comida, pasajes y recibos», como el estado de las otras filas, si la v7.65 pone el estado en la línea chica | Va debajo de la barra y la línea de siempre se queda |
| T9 | Las cuentas de la quincena (R10) | Lo básico y los gastos del año, mitad y mitad; cada deuda en la quincena en que vence (con lo de T10); el ahorro entero en la segunda | El ahorro también mitad y mitad |
| T10 | Qué pesa de tus deudas en cada quincena, y cuándo pagar lo mueve (R10; sin fuente cómo se saca la cuenta y el caso sin deudas por pagar) | Cada deuda pesa en su quincena lo que le toca del plan, aunque ya la pagaste. Pagar lo que pide el plan no mueve las cajitas. Cuando pagás tu última deuda, si alguna la pagaste con más de lo que pedía el plan, lo de más pesa en la quincena en que vence esa deuda. Una deuda que quitaste pesa con todo lo que le pagaste este mes, en la fecha del primer pago que anotaste: si le hiciste dos pagos, van juntos en esa fecha, aunque no sea la más vieja. El pago de la bienvenida que no quedó en ninguna deuda pesa igual, el día que lo hiciste. Si ya no te queda ninguna deuda por pagar, cada deuda pesa con lo que le pagaste, en la quincena en que vence. Ahí me aparto de la letra de R10, que mandaba todo lo pagado del 16 en adelante, porque con esa, al pagar tu última deuda, la cajita de hoy se movía (pagás ₡50,000 el 10 y sube de ₡50,000 a ₡100,000). **Ojo:** lo que pesa del 1 al 15 nunca pasa de lo que pesan tus deudas (el pago al mes; si ya no te queda ninguna por pagar, lo que les pagaste desde el día de pago). Si lo que le pagaste a una deuda quitada pasa de eso, la otra quincena se queda sin deudas. Ejemplo: el pago al mes es ₡50,000; le pagaste ₡300,000 el 5 a una deuda que quitaste; a la Tarjeta, que vence el 20, le faltan ₡20,000. Los ₡50,000 van del 1 al 15, y esos ₡20,000 no pesan del 16 en adelante. Ahí no se cumple «cada deuda en su quincena». Si esa deuda quitada era la única, del 1 al 15 quedan −₡200,000 y sale «Pasá ₡200,000 de la otra quincena.»: es lo que pasó, salieron ₡300,000 el 5 | **B · Primero las deudas que todavía debés** (sin fuente): cada una pesa en su quincena, y lo que sobre del pago al mes va del 1 al 15 por las deudas quitadas que pagaste en esos días (hasta lo que les pagaste), y el resto, del 16 en adelante. Si ya no te queda ninguna por pagar, igual que A: cada pago en la quincena de su deuda. En el ejemplo: ₡30,000 del 1 al 15 y los ₡20,000 de la Tarjeta del 16 en adelante. En los otros ocho casos que se probaron da lo mismo que A. *Costo:* una regla más que nadie había escrito, y una oración más aquí. **C ·** Como la maqueta P: pesa lo que falta, y al pagar, la plata se pasa de una quincena a la otra |
| T11 | Quitar o cambiar un gasto (R11) | «Quitar» pregunta antes; el grupo se cambia tocándolo; el monto y la fecha no: se quita y se pega otra vez | También se puede cambiar el monto (pantalla y textos nuevos) |
| T12 | Si cambiás el día de pago (R12) | Los gastos no cambian de fecha; los que quedan fuera del período nuevo dejan de contar | Los gastos que ya contaban siguen contando hasta el próximo pago |
| T13 | Sin lo básico o sin salario (R13, H10; en parte sin fuente) | Sin lo básico, del PRO solo queda la fila (R13). Que no se pueda pegar ni anotar, y que sin salario sea igual, lo propongo yo (sin fuente: R13 solo dice «sin lo básico» y, sin salario, que no hay quincena ni cajita) | Se puede anotar, pero no se ve en ningún lado hasta que pongás lo básico |
| T14 | Con el PRO apagado (R14) | Tu plata queda igual que sin el PRO, y los gastos se guardan para cuando lo prendás | Apagar el PRO borra los gastos |
| T15 | Datos de ejemplo y «Borrar todo» (R14, H1 sin fuente, H6, H8) | «Borrar todo» borra los gastos y apaga el PRO. Cargar un ejemplo trae la lista vacía, deja el PRO como estaba y pregunta antes si anotaste algo | Cargar un ejemplo también apaga el PRO, como decía la regla |
| T16 | La copia en archivo (R14, H4) | Lleva los gastos; uno roto se descarta y lo demás entra | Un gasto roto hace rechazar el archivo entero |
| T17 | Anotar a mano (H3, H11; sin fuente) | La fecha es hoy; el campo es el mismo de todos los montos; al tocar «Anotar» se cierra y dice «Anotado: ₡X» | La hoja se queda abierta para anotar otro |
| T18 | La puerta en la hoja «Lo básico» (H5; sin fuente) | Dice «Anotá lo que gastás», el texto que ya aprobaste para la fila | «Anotar lo que gastás», el de la maqueta, sin aprobar |
| T19 | El archivo CSV (H7; sin fuente) | Queda como hoy, sin los gastos | Lleva los gastos |
| T20 | «Pasá…» en la hoja de la quincena (H9; sin fuente) | La misma frase que debajo de las cajitas | Como la maqueta Q: cada bloque con la del plan. Choca con 12 A, que ya aprobaste («Nunca contradice la cajita de al lado»): la hoja diría una cosa y las cajitas otra |
| T21 | Desde cuándo cuenta «Esta semana anotaste» (R8) | Desde el lunes hasta hoy | Los últimos 7 días, contando hoy |
| T22 | Qué llena cada barra de «Tu mes» (R9) | Lo básico: lo que gastaste en lo básico. Deudas: lo que pagaste este mes; si ya no te queda ninguna por pagar, va llena. Ahorro: lo que apartaste desde tu día de pago. Total: lo que gastaste de lo que te queda. Los gastos del año van sin barra, porque la app no anota lo que apartás cada mes para ellos | Los gastos del año también con barra (hace falta anotar lo que apartás cada mes: pantalla y textos nuevos) |
| T23 | Deshacer al quitar un gasto (R11) | No hay Deshacer: «Quitar» ya pregunta antes (T11) | Un botón «Deshacer» para el último gasto quitado, como «Deshacer el último pago» (botón y texto nuevos) |

---

## 5. Comprobaciones independientes para la revisión de la matemática (xhigh)

Todas con reloj fijo, escritas por quien no construye, desde este texto y pro-reglas §3 con lo que Wilmer decida en la tanda (P1–P5) y en la tarjeta 4b. pro-reglas §3 no está aprobada entera: hoy solo R3, R5, R6 y R17, y partes de otras (sección 1c). No se escriben desde el JS (regla 12). Cada caso se ve fallar con su mutación sobre una copia (`APP_HTML=…`, como `mathcheck.py`) y se lee valor por valor.

**Archivos nuevos (nombres propuestos):** `pruebas/pro_ref.py` (el modelo, Python puro con enteros) y `pruebas/procheck.py` (con `assert`; 500 escenarios al azar con semilla fija y unos 25 fijos), como pide pro-reglas §5. Las pantallas, en `pruebas/v770test.py`. El modelo toma de la app solo lo que ya prueban otras pruebas: las cinco partes de `monthParts()` y la parte del plan de cada deuda con saldo (cuando exista, K5). Todo lo demás lo calcula él.

### C1 · Leer el monto (N1; R2, R2b, R15, R16)
- **Casos:** las 18 filas de pro-reglas l. 432–449, más «₡6,50» (→ 7), «₡ 6 450» con U+00A0, «colones 3 200» (el número va después de la marca → 3200), «Pagó en colones.» (marca sin número antes ni después → no se anota), un texto de 5,000 caracteres, un comercio con `<img onerror>` (se ve como texto, regla 6), «₡1,000,000,000,000» justo (no se anota), y «Compra por ₡6,450.00 en X» con la app en ₡, $, €, £ y MX$.
- **Se lee:** el monto de la hoja del gasto y si se anotó; con otra moneda, que no hay gasto y que se abre «Anotar a mano» con `pf_onlycrc`.
- **Mutaciones que tienen que fallar:** M1 la expresión de la Q (`ed_pf.py`, `pfParse`: «₡3 200» da 3); M2 tomar primero el número de antes de la marca (falla con «Tarjeta 4321 ₡6,450»); M3 aceptar «colon» sin número antes (falla con «PASEO COLON 2»); M4 dejar que el número termine pegado a «/» o «:» (falla con la fecha y la hora); M5 `Math.floor` en vez de `Math.round` (falla con «₡6,50»); M6 anotar con la app en $ (falla con R2b); M7 tope 10¹³ (falla con cualquier monto desde 10¹² hasta menos de 10¹³, por ejemplo ₡1,000,000,000,000 justo o ₡5,000,000,000,000; con 10¹³ o más no se ve. El caso fijo es 10¹² justo: el `numS` de la app lee «1,000,000,000,000» como 1,000,000,000,000 y «999,999,999,999» como 999,999,999,999, corrido por la revisión en Chromium); M8 sin `esc()` en el comercio (falla con `<img>`).

### C2 · El período y lo gastado (R4, R5)
- **Casos:** gastos de Gustitos el día `L − 1`, `L`, hoy y hoy + 1 (este de un archivo); `B < ess`, `B = ess`, `B > ess`; día de pago 31 en noviembre y febrero; día de pago hoy.
- **Se lee:** la cajita N2 y «Gastaste {B}». Los gastos del borde van en Gustitos: en Comida, con `B < ess`, la cajita no cambia y M9, M10 y M12 solo se ven en «Gastaste {B}».
- **Mutaciones:** M9 contar un gasto de antes de `L`; M10 contar el de mañana; M11 restar lo básico entero (`G = Q + B`; la revisión de la P vio 98 de 200 distintos); M12 `d > L` en vez de `d ≥ L`.

### C3 · «Por semana» (N2, N3; R7)
- **Casos:** `d` = 1, 6, 7, 8, 28, 31; hoy = día de pago y el día antes; `G = free` (r = 0); `G > free`; `r` = ₡2,859 y ₡2,860 con `d` = 20 (₡0 y ₡1,000, o sin cajita, según T6); por día ₡999 (7 × 999 = 6,993 → ₡6,000) y ₡1,000 (7,000 → ₡7,000): el borde del millar (pro-reglas pide «6,999», que no existe: K17); `free ≤ 0`; `ess = 0`; moneda $ (`st` = 1); reloj a las 15:00 con `d` ≥ 7, también `d` = 7 justo (ahí M17 cambia la forma: «Por semana» pasa a «Hasta el»).
- **Invariantes:** cajita = último número de la hoja; con `d ≥ 7`, `semana × d ≤ 7 × r`; con `d < 7`, el monto ≤ `r`; en colones, `semana % 1000 = 0`; «{n} días» de la hoja = la cajita de los días.
- **Mutaciones:** M13 dividir entre `paydays().days` (el período) en vez de los días que faltan; M14 redondear al más cercano; M15 quitar el tope de 7 días; M16 `st` = 100 (como «Por día»); M17 `d` con `Math.round` sin la medianoche, desde la hora de ahora. Después de las 12:00 da un día menos, pero en la cajita se ve solo con `d` ≥ 7 (el caso va a las 15:00). Con `d` de 2 a 6 la cajita y la hoja dicen «Hasta el {día} · unos ⌊r ÷ st⌋ × st», que no usa `d`: ahí M17 solo se ve si la prueba compara la cajita de los días con el `d` del modelo (y eso, solo si el PRO usa `daysToPayday()`). A las 12:00 en punto no cambia (la mitad justa redondea hacia arriba); el día antes del pago, `máx(1, …)` lo tapa. La revisión de la matemática lo midió minuto a minuto en octubre (día de pago 30): `d` cambia en 21,570 de 44,640 minutos, todos desde las 12:01. Con `Math.ceil` sin la medianoche no falla: 0 diferencias en esos minutos (y en 192,000 momentos de una revisión anterior); M18 `r = free` sin restar `G`.

### C4 · «Esta semana anotaste» (N4; R8)
- **Casos:** hoy lunes y hoy domingo; una semana que cruza el día de pago y el cambio de mes; gastos sin grupo; un gasto de mañana.
- **Mutaciones:** M19 los últimos 7 días en vez del lunes; M20 la semana desde el domingo; M21 contar solo lo de lo que te queda; M22 cortar en el día de pago.

### C5 · Las barras (N5; R9)
- **Casos:** sin gastos; `B` = 0, < `ess`, = `ess`, > `ess`; una deuda pagada a medias (v7.59) y otra pagada de más; sin deudas con saldo y con pagos en el período; la última deuda pagada el día de pago del mes anterior (0 filas: la barra va llena); ahorro al mes 0 y > 0, con una entrada entre el 1 y `L` (día de pago 15, hoy 20, entrada el 10) y otra justo en `L` cuando `L` es del mes anterior (día de pago 30, hoy 10 oct, entrada el 30 set); `G = 0`; `G > free`; `free ≤ 0`; `free = 0` con gastos.
- **Invariantes:** «No alcanza por {G − free}» debajo del total ⇔ la cajita N2 en «No alcanza por», con el mismo monto; sin barra ni línea del total con `free ≤ 0`; nunca «Gastaste ₡0».
- **Mutaciones:** M23 sumar solo las filas pagadas (lo de la P, sin `part`): falla con el pago a medias (si T7 queda en A); M24 el ahorro desde el 1 del mes en vez de `L` (falla con la entrada del 10 o la de `L`; «antes y después de `L`» no alcanza); M25 la barra del total con `free ≤ 0` (falla con `free ≤ 0`); M51 la línea del total con `free ≥ 0` (falla con `free = 0` y gastos); M52 la barra de deudas con las filas también sin deudas con saldo (falla con 0 filas).

### C6 · La quincena del plan (N6; R10)
- **Casos:** `a` = 1 y `a = inc − 1`; deudas que vencen el 15, el 16 y el 31 en un mes de 30, una vez sin ahorro y otra con ₡200,000 de ahorro al mes (sin ahorro, M27 no se ve); un pago a medias y uno de más, los dos a una deuda que vence el 15 o antes, que **no** mueven `dA` (si vence después, `dA` no cambia y M26 no se ve; el de más espera al campo de K5, ver M26); sin deudas con saldo (`dA` de las filas, igual que con saldo); lo básico impar; gastos del año impares; una deuda quitada con pagos este mes (8d.1); **una deuda quitada después de pagarle ₡300,000 el 5, con la Tarjeta activa (₡1,000,000, mínimo ₡20,000, vence el 20) y pago al mes de ₡50,000** (hoy el 10, ₡1,000,000 con ₡300,000 del 1 al 15, lo básico ₡400,000); el mismo caso sin la Tarjeta, como control (ahí M29 no se nota y M50 sí); la deuda cubierta por el pago de la bienvenida (₡60,000 el 3, con la Tarjeta y pago al mes de ₡50,000; K5); **pagar la última deuda por la hoja de pago de la app** (`shPay` y `payConfirm`), con los casos fijos S1 y S3 de N6: S1 ₡50,000 / ₡500,000 antes y después; S3 ₡70,000 / ₡480,000 antes y después; **y con lo pagado desde el día de pago distinto del pago al mes**, S4 ₡50,000 / ₡500,000 antes y ₡20,000 / ₡500,000 después, y S5 ₡70,000 / ₡480,000 antes y ₡60,000 / ₡480,000 después.
- **Invariantes:** `q1 + q2 = free`, siempre. Anotar por la hoja de pago lo que pide el plan no cambia ninguna cajita **si lo pagado desde el día de pago es igual al pago al mes**: con deudas con saldo y al pagar la última (S1, S3). Si al pagar la última es distinto (S4, S5), `free` cambia y la diferencia cae entera en la quincena en que vence la deuda que recibió de más; la otra cajita no cambia. Se compara cada cajita antes y después (el invariante de la suma no lo ve).
- **Mutaciones:** M26 `x.amount` de `monthPayments()` (con la app de hoy falla con el pago a medias a una deuda que vence el 15 o antes: M26 da ₡70,000 y la cuenta buena, ₡80,000. Con el pago de más no se ve hasta que exista el campo de K5: una fila pagada trae `amount` = `paidTotal`, y las dos dan ₡100,000; con el campo, la cuenta buena da ₡80,000 y M26, ₡100,000. Ese caso espera al campo); M27 el ahorro por mitades (falla solo con ahorro al mes); M28 `e1 = ⌈ess ÷ 2⌉`; M29 `dA` sin `mín(debt, …)`: falla en dos casos con la Tarjeta activa (₡1,000,000, mínimo ₡20,000, vence el 20) y pago al mes de ₡50,000. (1) La deuda quitada de ₡300,000 el 5: con `mín`, cajitas ₡50,000 / ₡500,000; sin `mín`, −₡200,000 / ₡750,000. (2) La deuda cubierta por el pago de la bienvenida (₡60,000 el 3): ₡50,000 / ₡500,000 contra ₡40,000 / ₡510,000. Control: el caso (1) sin la Tarjeta no tiene deudas con saldo; `debt` es lo pagado (₡300,000), igual a la fila, y las cajitas dan −₡200,000 / ₡500,000 con o sin `mín`: la mutación no se nota. Corrido en Chromium sobre la v7.64 (`APP_HTML=… python docs/investigacion/2026-10-20/v770/m29.py`, con `assert`): `debt` = ₡50,000 y `free` = ₡550,000 en (1) y (2); la fila de la deuda quitada pide ₡300,000 con vencimiento el 5, y la de la cubierta, ₡60,000 con vencimiento el 3. La suma da `free` siempre: el invariante no lo agarra, la comparación de cada cajita sí. `q1` y `q2` salen de la cuenta de N6 con las filas de la app (la cajita no existe todavía). Depende de T10 (que la deuda quitada pese con lo pagado), y con el `mín` los ₡20,000 de la Tarjeta no pesan en la segunda (ver T10); M30 `< 15` en vez de `≤ 15` (falla con una deuda que vence el 15); M50 la excepción «sin deudas con saldo, `dA` = 0» (la letra de R10, que era la cuenta de la versión 4): falla con el control de M29 (₡100,000 / ₡200,000 contra −₡200,000 / ₡500,000) y al pagar la última deuda (después de pagar, S1 da ₡100,000 / ₡450,000 contra ₡50,000 / ₡500,000, y S3, ₡100,000 / ₡450,000 contra ₡70,000 / ₡480,000; también S4 y S5). S1 y S3 fallan también solos, sin el control; M53 la parte del plan también sin deudas con saldo (en vez de lo pagado): falla con S4 (₡50,000 / ₡470,000 contra ₡20,000 / ₡500,000) y con S5 (₡70,000 / ₡470,000 contra ₡60,000 / ₡480,000); con S1 y S3 no se ve, porque ahí lo pagado es la parte. S5 falla también solo, sin S4. M29, M50 y M53 en `m29.py`. *(La M30 de la versión 1, «sin `dueThisMonth`», no podía fallar: el 31 de un mes de 30 cae el 30, del lado de la segunda igual.)*

### C7 · La quincena de hoy y sus frases (N7–N10; R10b, 12 A, 13 A, P3)
- **Casos:** hoy el 1, el 15, el 16 y el último día; gastos el 15, el 16, el 1, el último del mes anterior, mañana (de un archivo) y antes de `L` con `I < L` (día de pago 25, hoy 28); `Bh` <, = y > `eh`; quitar y reagrupar un gasto de hoy; cambiar lo básico.
- **Casos fijos con número:**
  - Los tres ejemplos de R10b (pro-reglas l. 228–242).
  - El plan de la pregunta N2 (₡1,000,000; ₡700,000; lo básico ₡400,000; ahorro ₡200,000). Hoy el 20, sin gastos: «Pasá ₡100,000…» y ningún «no alcanza». Hoy el 10, ₡450,000 de Gustitos: cajita ₡50,000, ni «Pasá…» ni «no alcanza». Hoy el 10, ₡520,000: cajita −₡20,000 y sin «Pasá…» (con las dos lecturas de P3); «Esta quincena no alcanza por ₡20,000.» solo si el renglón de «no alcanza» de P3 sale A.
  - Lo básico ₡400,001, hoy el 20, Comida ₡200,001 desde el 16: `Gh` = 0.
  - **Los dos casos de P3 entran cuando Wilmer conteste** (no antes): sus números esperados dependen de A o B.
- **Invariantes:** la cajita que no es de hoy = su `qk` y no cambia al pegar; la de hoy = `qh − Gh`; cajita = Queda de la hoja; «Pasá…» de la hoja = el de debajo de las cajitas (H9); con `G = 0` **y** `Gh = 0`, todo es el plan, también «Pasá…» (vale con A y con B de P3).
- **Mutaciones:** M31 restar `Bh` entero; M32 `ess` en vez de `eh`; M33 `G` en vez de `Gh`; M34 cortar en el 14 o en el 16 en vez del 15; M35 contar gastos de mañana o del mes anterior; M36 restar también la otra quincena; M37 «Pasá…» con el plan hasta el 15 (falla con ₡450,000: saldría «Pasá ₡100,000»); M38 «Pasá…» con `q1'` desde el 16; M39 `pf_q_short` con `qh < 0` (falla con el plan sin gastos el 20); M40 `eh = e1` en la segunda quincena; M41 la hoja con «Pasá…» del plan (H9); M42 «desde el 16» cuando `h = 1`. La mutación que separa A de B en P3 se escribe al contestar; el caso que las separa es el 2 de P3 con ₡2,500 de Gustitos (con A no sale nada; con B, «Pasá ₡52,500…»). Para el renglón de «no alcanza», el caso 1 de P3.

### C8 · Lo que no tiene que cambiar (R6, R14, R17)
- Prender y apagar el PRO no cambia `free`, Hoy, el total de «Tu mes» ni el paso 3 de Armá tu plan.
- Con el PRO apagado, Tu plata = la de la v7.66 al píxel, en los 7 ejemplos, ES y EN, día y noche, a 320, 360 y 390 (como `q-igual` de la Q), salvo la fila del PRO.
- Apagar y prender no borra gastos. «Borrar todo» los borra y apaga el PRO. Cargar un ejemplo los borra y deja el PRO como estaba (H1, si T15 queda en A).
- **Mutaciones:** M43 `freeCash` que resta `G`; M44 Hoy con `r`; M45 apagar el PRO borra los gastos; M46 «Borrar todo» sin borrar `S.pro`.

### C9 · Archivos y datos rotos (R14, R16; H4)
- **Casos:** un archivo con un gasto `__proto__`, fecha «2026-02-30», monto −5, `NaN`, `Infinity`, 10¹², grupo «xx», `g` que no calza con `k`, `src` raro, `S.pro.q.a` mayor que el ingreso, y uno bueno.
- **Se espera:** el archivo entra; los rotos no cuentan en ninguna pantalla; el bueno sí; `g` se toma de `k` (R1); nunca «₡-0», «NaN» ni «undefined».
- **Mutaciones:** M47 rechazar el archivo entero; M48 contar el gasto de monto negativo; M49 usar el `g` guardado aunque no calce con `k`.

### C10 · Lo que no se puede comprobar aquí
- Pegar en iPhone (H2, P5): cómo se ve la burbuja «Pegar» de Safari, si la app instalada deja leer lo copiado y qué pasa si se niega. **No comprobado en iPhone.** Lo prueba Wilmer, en 2 minutos, con un aviso real de su banco, en un enlace de prueba aparte.
- Ningún aviso real de un banco tico se ha probado (pro-reglas l. 121 y 496).

### C11 · Lo que se suma a lo de siempre
`seguridadtest.py` (gastos en un archivo), `campostest.py` (montos raros en «Anotar a mano»), las medidas de la Q (`q-desbordes`, `q-func`) llevadas a la app a 320, 360 y 390, de día y de noche, con las dos letras; `botonestest.py` y `margenestest.py` con las hojas nuevas; `presupuestocheck.py` no cambia (la página aparte no está en la beta).

---

## 6. Conflictos con el código o el spec

1. **K1 · La fila v7.70 del spec está vieja en parte.** Pide «las frases de R10b con gastos («Pasá…», «no alcanza»), con foto» (spec l. 2174). «Pasá…», cuando la primera quincena alcanza, y la hoja se decidieron el 17 oct (8e 12 A y 13 A, spec l. 1387–1388). «No alcanza» y «Pasá…» con la quincena de hoy en negativo siguen abiertas: son P3, con foto, y siguen dentro de lo que pide esa fila. Al pegar este bloque, la fila dice: «Necesita: la tarjeta de textos 4b, el lugar de «Anotar a mano», las frases con la quincena de hoy en negativo («no alcanza» y «Pasá…»), la frase de la hoja del gasto con grupo marcado y qué pasa si el teléfono no deja leer lo copiado, todo con foto; y la tarjeta de 24 horas».
2. **K2 · pro-reglas contradice 12 A.** R10 dice que «Pasá…» «sale igual en las dos quincenas y no depende de lo anotado» (pro-reglas l. 194), y R10b repite eso (l. 213). 12 A dice lo contrario hasta el 15. Manda 12 A. pro-reglas l. 198 dice que las frases «siguen abiertas»: ya no para «Pasá…» con la primera alcanzando; sí para el resto (P3).
3. **K3 · Qué dice 12 A con la quincena de hoy en negativo.** La letra («sale solo si q1' alcanza») cubre el caso de pasar plata de la primera a la segunda (`q2 < 0`). Leída al pie, con `q1' < 0` no sale «Pasá…». La versión 1 de este borrador lo sacaba con `q1'` y `q2` (la regla de R10): es una extensión, no la letra. Y «no alcanza» no lo decide 12 A ni 13 A. Va como **P3**, en dos renglones («no alcanza» sí o no; «Pasá…» con la letra o con la extensión), con sus costos y cinco fotos. 12 A respondía «cuando ya anotaste gastos»: sin nada que reste en la quincena de hoy, manda la frase del plan (R10; pro-reglas l. 463–466), con las dos lecturas. Mientras no conteste, C7 no lleva casos fijos de esto.
4. **K4 · El ejemplo de R7 paso 6 está mal.** pro-reglas l. 158 dice que con `r` = ₡5,000 y `d` = 20 la cajita da ₡0. Da ₡1,000: ⌊5,000 ÷ 20⌋ = 250; 7 × 250 = 1,750; ⌊1,750 ÷ 1,000⌋ × 1,000 = 1,000 (calculado, `ej.py`). Da ₡0 con `r` ≤ ₡2,859 y `d` = 20. Se corrige el ejemplo; la regla va en T6.
5. **K5 · La «parte del plan» de cada deuda no existe en el código en las filas pagadas.** R10 la pide (pro-reglas l. 191) y dice que es la de «Cuánto va a cada deuda».
   - En una fila **sin pagar**, `amount + part` ya es la parte del plan (`:1742`, `:1745`): lo que falta más lo pagado a medias. Corrido por la revisión de la matemática: con un pago a medias, ₡70,000 + ₡10,000 = ₡80,000, lo mismo que sin pago.
   - En una fila **pagada**, `monthPayments()` devuelve lo pagado (`amount: paidR`, `:1744`), no su parte (`sp.amount[k]`, que solo vive dentro de la función, `:1741–1742`). Con un pago de más no es la parte del plan. Corrido (la revisión, estado 3): A vence el 10, su parte es ₡80,000 y se le pagaron ₡120,000; B vence el 25 y pide ₡20,000; `debt` ₡100,000. Sin el campo nuevo, `dA` = mín(₡100,000, ₡120,000) = ₡100,000 y B no pesa en la segunda; con el campo, ₡80,000 / ₡20,000.
   - «Cuánto va a cada deuda» muestra lo pagado en las filas pagadas (`x.paidTotal`, `:1918`).
   - Una deuda **cubierta** por el pago de la bienvenida (`D1.mode === 'covered'`) no tiene fila propia (`:1739–1740`), pero ese pago sale como **una fila de deuda quitada**, con lo pagado y el día del pago como vencimiento. Pasa con todo pago de la bienvenida que no quedó en una deuda, cubra o no el mes (`d1State`, `:1722`; `goneOf`, `:1728`): la revisión lo vio con un reparto de ₡30,000 el 3. Corrido (la revisión y `m29.py`): ₡60,000 el 3, `debt` ₡50,000. Pesa en la quincena de ese día, con el `mín`: `dA` = ₡50,000 y `dB` = 0; sin el `mín`, `dB` = −₡10,000. **La versión 3 decía que una cubierta no entra en `dA` y queda en `dB`: estaba mal.** Es el segundo caso de M29.
   - Una deuda quitada con pagos este mes tiene una fila con todo lo pagado este mes, que vence el día del **primero de sus pagos en la lista** (`L[0]`, `:1738`), no el del más viejo. Los pagos entran con `push` (`:2481`), así que es el primero que se anotó (inferido de ese `push`). Corrido (la revisión, estado 6): ₡10,000 el 20, anotado primero, y ₡30,000 el 5; la fila vence el 20 con ₡40,000.
   - **sin fuente:** `monthPayments()` devuelve también la parte del plan en las filas pagadas que no son de deudas quitadas, sin cambiar nada de lo que hoy devuelve. Ese campo vale solo cuando hay deudas con saldo. Sin deudas con saldo, las filas pagadas pesan con lo pagado (`paidTotal`): lo de más cae en la quincena en que vence la deuda que lo recibió (S4 y S5, N6). Una deuda quitada, y el pago de la bienvenida que no quedó en ninguna deuda, cuentan en la quincena del día de su fila, con lo pagado. Sin deudas con saldo, `dA` sale igual de las filas (se aparta de la letra de R10, pro-reglas l. 191; ver N6). Lo cubre C6. Va a Wilmer en **[tarjeta T10]**, en palabras. Ojo: `m29.py` (versión 6) usa `paidTotal` en las filas de deudas quitadas y del pago de la bienvenida, y en toda fila pagada sin deudas con saldo. Con deudas con saldo, en una fila pagada usa la parte del plan, que saca como la revisión (`sondas_v5.py`): la fila del mismo mes sin pagos, con los saldos de inicio. Que el campo nuevo dé lo mismo que esa fila es un supuesto. Así sale que el Celular de S3 tiene parte ₡30,000 y el de S5 también (pagado con ₡40,000).
6. **K6 · El PRO necesita la v7.66, que todavía no tiene rama.** R7 pone «Por semana» «en lugar de «Por día» (S1b, v7.66)». En la v7.64 Tu plata tiene una sola cajita (`cajitas uno`, `:2014`) y sigue `weekAmount()` con la línea `mn_week` (`:2005`, `:2012`; spec l. 2304). La v7.70 se arma sobre la v7.66 (y esta sobre la v7.65, que ya tiene código en `proto/v765`); la hoja del ingreso (E22) también es de la v7.66 (H1 A).
7. **K7 · Dónde vive «PRO prendido».** En la Q es la clase `pp-on` de `<body>` (`ed_p.py:83`; la prende el panel de la maqueta). R14 habla de «PRO apagado» sin decir dónde se guarda. Ver H1 (**sin fuente**, T15).
8. **K8 · Los archivos.** R14 pide que un gasto roto no tumbe la restauración. `okFile` hoy rechaza todo el archivo si algo no vale (`:3214`), y `S.pro` entra sin revisar por `Object.assign(sample(), d)` (`:2154`; inferido, no corrido). Ver H4 (T16).
9. **K9 · Cargar un ejemplo puede borrar gastos sin preguntar.** Sobre datos de ejemplo, la app no pregunta si `S.demoSig === dataSig()` (`:3381`), y `dataSig` no mira `S.pro` (`:1560`). Ver H8 (T15).
10. **K10 · La puerta 11b usa un texto sin aprobar.** `pp_door` («Anotar lo que gastás») en la Q (`ed_p.py:182`). No está en PF-TXT ni en la tarjeta 4b. Ver H5 (T18).
11. **K11 · Pegar de verdad.** La Q pega avisos inventados (`ed_pf.py`, `PFX`); la app no lee lo copiado en ningún lado (solo `writeText`, `:3414`). Ver H2 (P5).
12. **K12 · Barras de 12 px contra 6m.15.** 6m.15 dice 18 px «en el camino, el ahorro de Tu plata y el álbum» (spec l. 2231) y no nombra las del PRO. Los 12 px vienen de la respuesta a la duda de 10b (`LENGUAJE.md` l. 102, sin comillas). No chocan, pero 6m.15 tiene que nombrarlas.
13. **K13 · El 4b de pro-reglas está viejo.** Lleva `pf_q_since_*` «solo si se elige la opción 1» (l. 387): ya se aprobaron con 13 A. Y no lleva `pp_door` (K10). Lleva `pp_rm` y `pp_short_amt`, que ya existen en la app como `remove_short` / `wz_remove` y `r_h_short`.
14. **K14 · La cuenta de reglas de pro-reglas está vieja.** l. 302 dice que en R10b «la cuenta es lectura de quien construye»; está aprobada desde las 07:26Z del 15 oct (l. 198 del mismo archivo).
15. **K15 · Dos «hasta el 30» con menos de 7 días.** Con `d < 7`, la cajita N2 dice «Hasta el 30» y la de la derecha dice «hasta el 30» debajo de los días (`until_day`, `:2014`). No es un error de números; se ve repetido. Va en la foto 3 de P1.
16. **K16 · «Tu mes» con la v7.65 y con el PRO.** La v7.65 pone el estado en la línea chica de cada salida (borrador 6n.4) y «Qué podés mover ›» debajo del total cuando no alcanza (6n.7). En `proto/v765` ya están el nombre «Ahorro de emergencia» (6n.4 d, commit `adf3b80`) y «Qué podés mover ›» (6n.7, commit `286c43f`, que sale con `e > 0 && free < 0`); el estado de las líneas chicas espera (Revisión R2 de ese borrador). Cómo conviven, fila por fila:
    - **Lo básico:** la v7.65 deja «Casa, comida, pasajes y recibos». Con el PRO, la línea chica dice «Gastaste {B}» si `B > 0` (T8, **sin fuente**): es el estado de esa fila, igual que en las otras. Con `B = 0`, la de siempre.
    - **Tus deudas:** la línea chica dice «Pagadas {n} de {m}» o «Por pagar» (6n.4 a), y la barra pinta lo pagado, con lo pagado a medias (T7). Con solo un pago a medias, la línea dice «Por pagar» y la barra va pintada en parte. Con un pago de más a una deuda, la barra va llena y la línea puede decir «Pagadas 1 de 2» (estado 3 de la revisión). No se contradicen: la línea cuenta deudas enteras y la barra, plata. Se dice en la foto 1 de P1.
    - **Sin deudas con saldo:** la línea dice «Pagadas este mes ✓» y **la barra va llena siempre que la fila sale** (N5). Contar filas daría la barra vacía con la última deuda pagada el día de pago del mes anterior (0 filas; corrido por la revisión, estado 4). La barra no usa `dA`: la cuenta de la quincena de la versión 5 no la cambia.
    - **Ahorro:** «Apartado ✓» o «Por apartar» (6n.4 d) y la barra salen de la misma suma desde `L`. Con un apartado a medias, «Por apartar» y la barra a medias (lo de la línea es 65-Q8 de ese borrador).
    - **El total:** con `free > 0`, el PRO pone «Gastaste {G}» (si `G > 0`) o «No alcanza por {G − free}» debajo; con `free = 0`, nada debajo (ni el PRO ni la v7.65); con `free < 0`, la v7.65 pone «Qué podés mover ›» y el PRO no pone barra ni línea. **Nunca salen las dos.** Con `G > free > 0`, el PRO dice «No alcanza por {G − free}» y no sale «Qué podés mover ›»: 6n.7 lo ata a `free < 0` (`mn_short`), y no lo cambio.
    - **El orden debajo del total:** «Qué podés mover ›» (si toca), «Esta semana anotaste…» y las cajitas de la quincena.
    - **Dos «No alcanza por» distintos:** el rótulo del total (`mn_short`, `free < 0`: el plan no alcanza) y la línea del PRO (`r_h_short`, `G > free > 0`: lo anotado se comió lo que quedaba). Ya estaba en pro-reglas (l. 461–462).

17. **K17 · El borde del millar de pro-reglas no existe.** pro-reglas l. 412 (la revisión de la versión 4 lo confirma) pide «7 × por día = 7,000 y 6,999». 7 × por día siempre es múltiplo de 7: 6,999 no sale. El borde es por día ₡999 (7 × 999 = 6,993 → ₡6,000) y por día ₡1,000 (7,000 → ₡7,000) (calculado, `ej.py`). C3 ya lo usa. pro-reglas no se toca en esta versión; se corrige junto con K4.

---

## 7. Cómo llegué aquí

- **Qué supuse:**
  - Que la v7.70 se arma sobre la v7.66 tal como la describe su borrador, y sobre la v7.65 tal como está en `proto/v765` hoy. Si la v7.66 cambia «Por día» o la hoja del ingreso, cambian N2, N3 y E22. Si la v7.65 cambia 6n.4 o 6n.7, cambia K16.
  - Que «[aprobado]» solo vale cuando hay palabras o letra de Wilmer sobre esa cosa. Por eso las cuentas de R10, el lunes de R8 y qué pinta cada barra quedan como «la vio, no la dijo», aunque salieron en fotos que eligió. El lunes, las barras y quitar sin Deshacer van además a la tarjeta (T21–T23).
  - Que «algo anotado» en la A de P3 es algo que resta en la cajita (`Gh > 0`). Es **sin fuente** y está dicho en P3.
  - Que la regla de 24 horas vale solo para una tarjeta que pasó 24 horas sin respuesta. En la versión 1 la usé como si ya decidiera cosas que nunca se le mandaron: estaba mal. Ahora todo eso va en la tarjeta 4b.
- **Qué pesé más:** que ningún número diga dos cosas (regla 10) y que Wilmer no apruebe algo sin verlo. Por eso cada número de la sección 2 dice con qué otro tiene que ser igual, y lo que se ve va con foto. Lo segundo pesa contra tener pocas preguntas: la tanda pasó de 2 a 5, P3 tiene dos renglones y la tarjeta, 23.
- **Dónde dudo:**
  - P3, renglón 2: sigo recomendando B, que va más allá de la letra de 12 A. En la versión 2 la justifiqué con un costo de A que estaba mal (sin nada anotado, A también da la frase del plan). El costo real de A es que la frase se va con el primer gasto que resta, aunque sea de ₡2,500. Es un costo más chico que el que dije antes; Wilmer puede preferir la letra.
  - P3, renglón 1: recomiendo A (sí a «no alcanza»). Con la B del renglón 2 salen dos frases con el mismo monto en el caso 1; me parece aceptable, pero es un juicio mío.
  - T10 con el `mín`: cuando lo pagado a una deuda quitada pasa del pago al mes, las demás deudas no pesan en su quincena. Lo dije en T10. La revisión de la matemática propuso otra cuenta (primero las deudas que todavía debés), sin fuente: va como B de T10. Dejo A como recomendada porque, con deudas con saldo, es la letra de R10; la ventaja de B es que, en los casos probados, ninguna deuda viva se queda sin pesar en su quincena.
  - Sin deudas con saldo, `dA` sale de las filas (versión 5). La versión 4 tomó la letra de R10 (`dA` = 0), y la revisión mostró que así pagar la última deuda mueve las cajitas (S1 y S3). Me aparto de la letra: las cuentas de R10 no están aprobadas (pro-reglas l. 185), y la misma R10 promete que pagar no las mueve (l. 195). La letra de R10 no va como opción en T10: sería una cuarta opción para un caso raro, y su costo (la cajita de hoy se mueve justo al pagar la última) es lo que la tarjeta promete que no pasa. T10 A lo dice en una frase; si Wilmer quiere la letra, puede pedirla en la nota. El costo de las filas: el control de M29 da −₡200,000 / ₡500,000 y «Pasá ₡200,000 de la otra quincena.»; es lo que pasó (salieron ₡300,000 el 5). Supongo, como la revisión, que la excepción de R10 no tenía una razón que no está escrita.
  - Pagar la última con más de lo que pide el plan: S4 y S5 son de la revisión y los corrí en `m29.py`. No probé una deuda liquidada con menos de su parte. Que sin deudas con saldo pese lo pagado es la recomendación de la revisión; es una preferencia de lectura (la cajita de hoy dice lo que pasó hoy), no una cuenta más correcta: las dos cumplen `q1 + q2 = free`.
  - La barra de deudas sin deudas con saldo: «llena siempre que la fila sale» es lo que dice R9; la otra salida que dio la revisión (contar `monthParts().paid`) da lo mismo en sus estados. No la comparé en otros.
  - T21–T23: no encontré prueba de que la lista de pro-reglas l. 346–349 le llegara a Wilmer; por eso van a la tarjeta. Si sí le llegó, sobran tres renglones.
  - P5: el enlace de prueba en Netlify, instalado en la pantalla de inicio, no existe. Sin él, la prueba de 2 minutos no se puede hacer.
  - K5: en la versión 3, lo de la deuda cubierta era lectura del código y estaba mal. Ahora sale de la corrida de la revisión y de `m29.py`. El campo nuevo (la parte del plan en las filas pagadas) no existe y no lo corrí. «El primero que anotaste» (T10) sale del `push` de `:2481`; no revisé si el respaldo o restaurar un archivo cambian el orden de los pagos.
  - H2 y P5: no sé si la app instalada en iPhone deja leer lo copiado.
  - `px_wk_about` y `px_day_round`: no confirmé si ya entraron con O10 A.
  - P2: la recomendada A es mi lectura de «abajo». D es la otra lectura, y puede ser la suya.
  - T6: recomiendo dos reglas distintas (con el PRO «₡0», sin el PRO no sale). Una sola regla sería más simple; el costo es perder el aviso cuando se acaba la plata.
  - P4: el grupo que se recuerda por comercio es **[la vio, no la dijo]**; si Wilmer no lo quiere, la B de P4 es la salida.
- **Lo que comprobé y lo que vale:**
  - El `numS` de la v7.64 en node con los montos de la sección 2 (es una copia de la función: no puede fallar contra el código).
  - Los ejemplos de N2, N9, K4, P3 y M29 con `docs/investigacion/2026-10-20/v770/ej.py`, que copia las fórmulas de las reglas: solo muestra que la aritmética del texto cuadra. La copia del repo suma los casos de P3 y de M29 al script de la versión 1.
  - M29, M50 y M53 con `docs/investigacion/2026-10-20/v770/m29.py`, versión 6: siete casos, los cinco de la versión 5 y S4 y S5 de la revisión de la versión 5, que pagan la última por la hoja de pago con lo pagado desde el día de pago distinto del pago al mes. Lo corrí con `APP_HTML` en la misma copia de la v7.64 y pasó, sin errores de consola. Con copias mutadas: M53 (la parte del plan también sin deudas con saldo) para en S4 con (50,000, 470,000); sin S4, en S5 con (70,000, 470,000). M50 para en el control con (100,000, 200,000) y M29 con (−200,000, 750,000), como antes. Lo de la versión 5: los tres de antes (la deuda quitada, la cubierta y el control, que ahora espera −₡200,000 / ₡500,000), y S1 y S3 de la revisión, que pagan la última deuda por la hoja de pago de la app (`shPay` y `payConfirm`) y comparan cada cajita antes y después. Lo corrí con `APP_HTML` en una copia de la v7.64 (md5 c9c1d0b9e140d89d579ce63b2492b914, la misma de la revisión) y pasó, sin errores de consola en S1 y S3. Con copias mutadas: la cuenta buena sin `mín` (M29) para con (−200,000, 750,000); sin `mín` solo en la cubierta, con (40,000, 510,000); con la excepción (M50), con (100,000, 200,000) en el control, y sin el control, con S1 (100,000, 450,000), y sin S1, con S3 (100,000, 450,000). Sin `APP_HTML` para con el mensaje claro. `ej.py` suma los mismos números con la fórmula.
  - Lo de la versión 4 (tres casos, la deuda quitada, la cubierta y el control con `dA` = 0; con `assert`; lo corrí con la copia de la v7.64 y pasó; con la cuenta buena cambiada por M29, el `assert` para con (−200,000, 750,000), y solo con la cubierta, con (40,000, 510,000); con la cuenta buena cambiada por la M50 de entonces, sacar `dA` de las filas, para con (−200,000, 500,000)). Lo de la versión 3: corre `monthPayments()` y `monthParts()` de la v7.64 (worktree `proto/v764` @ `f4a47a6`, caché `homecoming-v7.64`) en Chromium con reloj fijo, la ruta de la app sale de `APP_HTML` y para con un error claro si falta (lo vi parar). Con la Tarjeta, la mutación cambia las dos cajitas (₡50,000 / ₡500,000 contra −₡200,000 / ₡750,000) y el invariante no la ve; sin la Tarjeta, como control, la mutación no se nota. Los `assert` pasan; con una copia de `m29.py` sin el `mín` en la cuenta buena, el `assert` falla con (−200,000, 750,000): la comprobación puede fallar. Que `q1` cambie sin `mín` sale de la cuenta, no de la app (la cajita no existe todavía).
  - El caso 2 de P3 con ₡2,500, con las funciones de `ej.py` (fuera del archivo): −₡52,500 y «Pasá ₡52,500» con B; nada con A.
  - Leí el código de `proto/v765` para K16 (sin la línea `const WEBP=`) y la línea 50 de `llegar-al-30.md` para la regla de 24 horas.
  - Leí las fotos n2-A y n3-A de la tanda única (en la versión 1).
- **Lo que no pude comprobar:** nada en iPhone, Safari de iOS ni en el visor de claude.ai. No abrí la maqueta Q publicada. No corrí la app entera ni ninguna prueba del repo. No hay avisos reales de bancos. M17: los números (21,570 de 44,640 minutos; 0 con `Math.ceil`; 192,000 momentos) son de las revisiones; yo no los corrí. Los casos fijos de M7, M9, M10, M12 y M24–M27 salen del informe de la revisión; no los corrí. La opción B de T10 (los ₡70,000 / ₡480,000 y «da lo mismo en los otros ocho casos») es de la revisión (`t10_vivas.py`); no la corrí. Que B sin deudas con saldo dé lo mismo que A es de la revisión (nota 2) y de leer B; no lo corrí. Las precisiones de M7 y M26 son de la revisión (`casos_fijos_v4.py`); no las corrí.
- **Sesgos posibles:** escribí desde la Q y desde lo que el código ya hace; eso empuja a «como la Q». En P3 me incliné por lo que ya tenía escrito en las versiones 1 y 2 (B). En la versión 3 el argumento que la sostenía se cayó y la mantuve con otro: eso puede ser apego a la recomendada de antes. Lo dejo dicho para que la revisión lo mire.
- **Regla 11 (skills):** no cargué ninguno, tampoco en las versiones 4, 5 y 6. Es un borrador en Markdown para el repo, no una página, un gráfico ni un documento publicado. `artifact-design` y `dataviz` no aplicaban; `design:ux-copy` podría servir para los textos de P4 y P5, pero son dos frases cortas que salen de textos ya aprobados.
- **Regla 12:** las versiones 1 y 2 pasaron por una revisión independiente cada una, y la 3 por la revisión de la matemática. La versión 4 pasó por la revisión de la matemática (informe del 20 oct, v4). La versión 5 pasó por la revisión de la matemática (informe del 20 oct, v5). Esta versión 6 no: falta pasarla por `revisor-entrega` antes de mostrársela a Wilmer. Las comprobaciones de la sección 5 no están escritas ni vistas fallar. Las fotos de P1 a P5 no existen todavía.

---

## Cambios de la versión 2 (20 oct)

1. **Bloqueaba · las frases de R10b.** «Esta quincena no alcanza» no la deciden 12 A ni 13 A (spec l. 1387–1388; pro-reglas l. 351 y 598; fila v7.70, spec l. 2174). Con la quincena de hoy en negativo, la letra de 12 A no saca «Pasá…»; la versión 1 lo sacaba (extensión). Pregunta nueva P3 con las dos lecturas, sus costos, la condición de «no alcanza» (qh ≥ 0 y qh' < 0), cuatro fotos descritas y B recomendada con su porqué. K1 deja «no alcanza» dentro de lo que pide la fila. C7 ya no lleva el caso fijo de K3; E19, E21, N9, N10 y K3 al día.
2. **La regla de 24 horas** vale solo para una tarjeta que pasó 24 horas sin respuesta (`llegar-al-30.md` l. 50). Lo que pro-reglas deja sin el sí de Wilmer (R4, R12–R16 y lo demás que no es la lista de l. 346–349) va en una tarjeta única de 20 renglones con A y B (4b). La l. 318 de la versión 1 («pro-reglas §3 aprobado») era falsa: ahora dice qué está aprobado.
3. **Sin fuente** en lugar de «[24 h]»: K5 (T10), H1 (T15) y la línea «Gastaste {B}» de N5 (T8). H2 y la pantalla 7 pasan a pregunta con foto (P5). El choque de R7 paso 6 («₡0») con la C5 de la v7.66 va explicado en T6.
4. **La v7.65:** la línea 4 decía que no existe; tiene código en `proto/v765`. K16 nuevo: cómo conviven el estado en la línea chica (6n.4) y «Qué podés mover ›» (6n.7) con «Gastaste…» y «No alcanza por {G − free}».
5. **Mutaciones:** M17 pasa a `Math.round` sin la medianoche. M30 pasa a «< 15 en vez de ≤ 15». M29 se queda, con un caso corrido en Chromium (la deuda quitada de ₡300,000; `m29.py`).
6. **P2:** opción D, justo debajo de «Pegar lo del banco», con su foto; se dice que la A de PRO-4 decía «Al lado».
7. **P1:** «que están en la Q»; `remove_short` / `wz_remove` y `r_h_short` en lugar de `pp_rm` y `pp_short_amt` (26 textos); fotos de `pf_onlycrc`, `pp_ct_mn1_b`, el aro de noche (Q9) y el papel con `--hair` de noche (10 A); el costo real (aprobar textos que no vio en la app); sin jerga.
8. **`pf_a_hint`** es falso con un grupo marcado: pregunta P4.
9. **«Por quincena»** con dos inglés (`pp_q_eb` «By paycheck» y `pp_q_q` «Twice a month»; spec l. 1255): dicho en 3b y en P1.
10. **Datos:** C1 son 18 filas (l. 432–449). «colones 3 200» lleva el número después (→ 3200); el caso sin número es otro («Pagó en colones.»).
11. **Citas:** E15 sin comillas para los 12 px (`LENGUAJE.md` l. 102) y sin «una por grupo» (los gastos del año no llevan barra); E7, «sin nota» es del libro; T061 era para otras versiones y aplicarlo aquí es una lectura.
12. **Scripts:** `ej.py` copiado a `docs/investigacion/2026-10-20/v770/` (con los casos de P3 y M29) y `m29.py` nuevo ahí; las citas apuntan allí.

---

## Cambios de la versión 3 (20 oct)

Arreglos de una segunda revisión independiente de la versión 2 (commit a68ecdb).

1. **«Esta quincena no alcanza…» se pregunta.** P3 la daba por hecha. Ahora es el renglón 1 de P3: «¿Va también «Esta quincena no alcanza por…»? A sí (recomendada) / B no», con su costo. Marca **[la vio, no la dijo]** (escrita en N2, `preguntas.md` l. 56; la revisión citaba l. 54). E21, N10, la fila de `pf_q_short`, P1 (26 o 25 textos) y C7 al día.
2. **P3 leía 12 A fuera de lo que preguntaba.** N2 preguntaba «Cuando ya anotaste gastos en la quincena de hoy…» (`preguntas.md` l. 37; la revisión citaba l. 36). La A del renglón 2 ahora es «sin nada anotado, la frase del plan; con algo anotado, solo si la primera alcanza». Las fotos del caso 2 sin nada anotado son iguales en A y B; se suman las del caso 2 con ₡2,500 de Gustitos (A: nada; B: «Pasá ₡52,500…»). Sigo recomendando B, con otro porqué (el de la versión 2 estaba mal). Título nuevo: el caso 2 no tiene nada anotado. «Algo anotado» = algo que resta en la cajita (**sin fuente**). E19, N9, K3 y el invariante de C7 al día.
3. **M29 necesita la Tarjeta activa** (₡1,000,000, mínimo ₡20,000, vence el 20): dicho en N6, C6 y M29. T10 avisa que con el `mín` todo cae en la primera quincena y la Tarjeta del 20 no pesa en la segunda. `m29.py` toma la app de `APP_HTML` (error claro si falta), corre el caso con y sin la Tarjeta y comprueba con `assert` que la mutación falla solo con la Tarjeta.
4. **Marcas «sin fuente»** en T13 (en parte), T17, T18, T19 y T20, y en H3, H5, H7, H9, H10 y H11. H10 y T13 dicen también «sin salario».
5. **T2** dice lo que dice R2: también «colon» y «colón» (solo después de un número), y el número de antes si no hay después; «3 200 colones en X» se lee.
6. **T6** dice «si la C5 de la v7.66 queda en A»; **T8**, «si la v7.65 pone el estado en la línea chica».
7. **La lista de pro-reglas l. 346–349** (el lunes, qué llena cada barra, quitar sin Deshacer) pasa a la tarjeta como T21, T22 y T23. La marca «[dicha sin pregunta]» ya no se usa. La tarjeta tiene 23 renglones. E15, 1b, 1c (R8, R9, R11 y la cuenta) al día.
8. **P5:** un enlace de claude.ai no es la app instalada; hace falta una copia de prueba en Netlify en la pantalla de inicio, y ese enlace no existe todavía. La A necesita un texto nuevo de instrucción (`pf_paste_hint`, **sin fuente**).
9. **P4:** cuatro fotos, porque C cambia la frase en los dos casos.
10. **T20 B** dice que choca con 12 A, aprobada («Nunca contradice la cajita de al lado»).
11. **M17:** falla después de las 12:00; a las 12:00 en punto no falla.

---

## Cambios de la versión 4 (20 oct)

Arreglos de la revisión de la matemática de la versión 3 (commit f3cc49b; informe `/mnt/project-files/revision/v770-revision-pro-2026-10-20.md`, pruebas en `v770-pruebas/`).

1. **Sin deudas con saldo, `dA` = 0** (la letra de R10, pro-reglas l. 191). Dicho en N6, en T10 (en palabras) y en el caso de C6. El control de M29 ahora espera ₡100,000 / ₡200,000; sacar `dA` de las filas es la mutación nueva M50 (−₡200,000 / ₡500,000). `m29.py` al día.
2. **La barra de deudas sin deudas con saldo va llena siempre que la fila sale** (R9). Contar filas daba 0 % con la última deuda pagada el día de pago del mes anterior. En N5, K16, T22, C5 y M52.
3. **M17:** se ve en la cajita solo con `d` ≥ 7 (a las 15:00). Con `d` de 2 a 6 la cajita no usa `d`. C3 y M17 al día, con los números de la revisión (21,570 de 44,640 minutos).
4. **El borde del millar:** por día ₡999 (6,993 → ₡6,000) y ₡1,000 (7,000 → ₡7,000), no «6,999». En C3 y en K17 nuevo: pro-reglas l. 412 está mal (el informe decía l. 413); no se toca.
5. **K5 corregido:** la deuda cubierta por el pago de la bienvenida sale como una fila de deuda quitada y pesa en la primera quincena con el `mín`; no «queda en `dB`». Es el segundo caso de M29 (₡50,000 / ₡500,000 contra ₡40,000 / ₡510,000), en C6 y en `m29.py`.
6. **T10 y N6, el ejemplo:** a la Tarjeta le faltan ₡20,000 ese mes (su mínimo); los ₡50,000 son el pago al mes de todas las deudas.
7. **P3, renglón 2 A:** ya no dice «es exactamente lo que elegiste». Dice que es la letra de 12 A y que «algo anotado = algo que resta» lo propongo yo, con el caso de Comida que lo muestra.
8. **El borde `free = 0`:** la línea del total sale con `free > 0`, como la barra y la cajita; con `G = 0` no sale «Gastaste ₡0» (sin fuente). N5, K16, C5 y M51.
9. **Casos fijos de las mutaciones:** M7 (₡1,000,000,000,000 justo), M9, M10 y M12 (gastos del borde en Gustitos y qué se lee, C2), M24 (entrada el 10 con día de pago 15, o en `L`), M25 (`free ≤ 0` en C5), M26 (pago a medias o de más a una deuda que vence el 15 o antes), M27 (con ₡200,000 de ahorro).
10. **T10:** una deuda quitada pesa en la fecha del primer pago que anotaste, no en la del más viejo (nota 14). Opción B nueva, sin fuente: primero las deudas que todavía debés (nota 16). La de la maqueta P pasa a C. A sigue siendo R10.
11. **K5 más preciso** (nota 15): la parte del plan solo falta en las filas pagadas; en las sin pagar, `amount + part` ya la da. Ejemplo del pago de más.
12. **Notas 17 a 19:** el número de antes de la marca pegado a «/» o «:» (N1); «Hasta el {día} · unos ₡0» con `d < 7` (N2); «queda, con lo anotado» sin nada anotado (foto 3 de P3).
13. **Lo que lee Wilmer, sin jerga:** P1 (fotos 3 y 10), P2 (la fuente), P3 (sin la cuenta con letras ni el nombre del texto), P5 (sin el nombre del texto ni «C10»). T9 remite a T10. Encabezado de 4b: T10 tiene tres opciones.
14. **`ej.py`:** el control de M29 con `dA` = 0, la cubierta y el borde del millar.

---

## Cambios de la versión 5 (20 oct)

Arreglos de la revisión de la matemática de la versión 4 (commit 38b771e; informe `/mnt/project-files/revision/v770-revision-pro-v4-2026-10-20.md`, pruebas en `v770-pruebas/v4/`).

1. **Conviene arreglar · sin la excepción «sin deudas con saldo, `dA` = 0».** `dA` sale de las filas, con el `mín`, haya o no deudas con saldo. Con la excepción, pagar la última deuda movía las cajitas: S1 (₡50,000 pagados el 10) pasaba de ₡50,000 / ₡500,000 a ₡100,000 / ₡450,000, y S3 de ₡70,000 / ₡480,000 a ₡100,000 / ₡450,000. Chocaba con T10 («pagar no lo mueve»), con N6 y con R10 (pro-reglas l. 195). Las cuentas de R10 no están aprobadas (l. 185): no se aparta de nada aprobado. En N6, T10 A (una frase dice que se aparta de la letra de R10 y por qué), K5 y la sección 7. La letra de R10 queda fuera de la tarjeta (sección 7 dice por qué y su costo).
2. **M50 es ahora la excepción.** Falla con el control de M29 (₡100,000 / ₡200,000 contra −₡200,000 / ₡500,000) y al pagar la última en S1 y S3. El control de M29 espera −₡200,000 / ₡500,000 (M29 sigue sin notarse ahí).
3. **C6: pagar la última por la hoja de pago.** Casos fijos S1 y S3, que salen de `sondas_v4.py` de la revisión, y un invariante nuevo: pagar lo que pide el plan no cambia ninguna cajita (antes y después).
4. **La barra de deudas sin deudas con saldo sigue llena** siempre que la fila sale: no usa `dA`. Dicho en N5 y K16; T22 no cambia.
5. **T10 B** dice qué pasa sin deudas con saldo: igual que A. **T10 A** dice «el pago de la bienvenida que no quedó en ninguna deuda» (también en K5, con el reparto de ₡30,000 el 3), y su «Ojo» ya no dice «el pago al mes» a secas: sin deudas por pagar, el tope es lo que les pagaste. T10 A suma el costo del control (−₡200,000 y «Pasá ₡200,000…»).
6. **K17:** la línea es la 412 (confirmada por la revisión).
7. **M7:** falla con cualquier monto desde 10¹² hasta menos de 10¹³, no solo con 10¹² justo; el caso fijo de 10¹² justo sirve.
8. **M26:** con la app de hoy solo el pago a medias lo separa (₡70,000 contra ₡80,000); el de más espera al campo de K5.
9. **N6, casos raros:** pagar la última con más de lo que pide el plan, y la última pagada el día de pago del mes anterior (0 filas).
10. **`m29.py`:** cinco casos (S1 y S3 por la hoja de pago real) y M50 invertida. **`ej.py`:** los números de la versión 5.

---

## Cambios de la versión 6 (20 oct)

Arreglos de la revisión de la matemática de la versión 5 (commit 370930f; informe `/mnt/project-files/revision/v770-revision-pro-v5-2026-10-20.md`, pruebas en `v770-pruebas/v5/`).

1. **Conviene arreglar · sin deudas con saldo, una deuda ya pagada pesa con lo que le pagaste**, no con su parte del plan. Es lo que ya decían N6 y T10 A y lo que calculaba `m29.py`; K5 decía otra cosa. K5: el campo de la parte del plan vale solo con deudas con saldo. N6: la fórmula lo dice y «casos raros» ya no dice «inferido, no corrido» para lo de más: está corrido con S4 y S5. La deuda liquidada con menos de su parte sigue inferida.
2. **Conviene arreglar · «pagar no mueve las cajitas» con su condición:** vale si lo pagado desde el día de pago es igual al pago al mes. Si no, la diferencia cae en la quincena en que vence la deuda que recibió de más. En el invariante de C6, en N6 y en T10 A, con el texto «Pagar lo que pide el plan no mueve las cajitas. Si pagás tu última deuda con más de lo que pedía, lo de más pesa en la quincena en que vence.». El título de T10 dice «cuándo pagar lo mueve».
3. **C6 y `m29.py`:** S4 (₡50,000 / ₡500,000 antes, ₡20,000 / ₡500,000 después) y S5 (₡70,000 / ₡480,000 antes, ₡60,000 / ₡480,000 después), y la mutación M53 (la parte del plan también sin deudas con saldo), que falla en S4 y, sin S4, en S5. `m29.py` saca la parte del plan de una deuda con saldo como la revisión (la fila del mismo mes sin pagos) y comprueba el invariante con su condición. Siete casos.
4. **T10 A, «Ojo»:** lo que les pagaste **desde el día de pago**, no en el mes. Y sin deudas por pagar, «cada deuda pesa con lo que le pagaste, en la quincena en que vence», en vez de «es lo mismo».
5. **`ej.py`:** la etiqueta vieja «con filas (M50)» dice que esa era la M50 de la versión 4 y que desde la versión 5 es la cuenta buena; suma los números de S4 y S5.


## Respuestas de Wilmer a la tanda (20 oct, 16:28:14Z = 10:28 a. m. CR)

Página: https://claude.ai/artifact/37DNpi1Ag952Uq7qq8w5xv (8 preguntas y la tarjeta T1–T23). Wilmer, en el hilo de App, con sus palabras:

> P1 A · P2 A · P3: 1 A, 2 B · P4 A · P5 A · P6 A · P7 A · P8 A · T: A
> Nota: por ahora aprobado pero necesito que recordés que hay que diseñar todo lo que se haga con el diseño de cajitas y veo cosas que no tienen cajitas y mucho texto. Cuidado al detalle, no quiero sloppyness. Revisa y me avisas

Todas las recomendadas. Lo que entra:
- P1 A: los 28 textos de la lista (26, más «Ya cuenta.» de P4 A y «Mantené apretado el cuadro y tocá «Pegar».» de P5 A).
- P2 A: «Anotar a mano ›» al final de Tu plata, justo arriba de «Presupuesto PRO · Activo».
- P3: renglón 1 A («Esta quincena no alcanza por {monto}.»), renglón 2 B («Pasá…» se queda cuando la otra quincena alcanza, con lo que de verdad queda en la primera).
- P4 A: con un grupo marcado, la hoja dice solo «Ya cuenta.».
- P5 A: hoja con un cuadro para pegar con el dedo cuando el teléfono no deja leer lo copiado.
- P6 A (C1 de la revisión de la v7.65): en «Ya pagué», con una compra a cuotas y un pago mayor que el saldo, las dos cajitas dicen «—» y se quita «Sin intereses: todo lo que pagás baja la deuda.»; queda el aviso rojo.
- P7 A: «Tus deudas» en «Tu mes» con el estado en la línea chica, como está en la v7.65.1.
- P8 A (B1 de la revisión de la v7.65.1): el sticker, la tira y «Siguiente paso» usan el mismo margen de medio céntimo.
- T: A en los 23 renglones.

**La nota es una condición de diseño, no solo un comentario:** todo lo del PRO se diseña con cajitas, con poco texto y cuidado al detalle. Antes de construir, cada pantalla y hoja del PRO pasa por una revisión «cajitas y texto» (informe en /mnt/project-files/app/v770/cajitas-pro-revision-2026-10-20.md). Lo que esa revisión cambie de lo aprobado hoy (textos o formas) vuelve a Wilmer con foto antes de construir. «Por ahora aprobado» se lee así: las reglas y las cuentas quedan aprobadas; la forma de cada pantalla todavía no.


## Respuestas de Wilmer a la tanda de cajitas (20 oct, 18:57:34Z = 12:57 p. m. CR)

Página: https://claude.ai/artifact/FK1nbUKd3h1wHQnxPyVxHZ (25 preguntas). Informe: /mnt/project-files/app/v770/cajitas-pro-revision-2026-10-20.md. Wilmer, en el hilo de App:

> Cajitas: todo lo recomendado, salvo 2 B · 6 B · 8 B
> Nota: 20a hay que cambiar el color de esas cajitas

Queda: 1 A, 2 B, 3 A, 4 A, 5 A, 6 B, 7 A, 8 B, 9 A a 24 A, 25 B, y los dos arreglos sin letra (el botón de «Gastos del año» con aire; la «›» con aire).
- 2 B: la cajita de los días sigue con «Hasta tu día de pago».
- 6 B: en el último paso del ahorro la cajita sigue con el monto (₡30,322 junto a ₡30,321).
- 8 B: «Gastaste {G}» se queda debajo de «Lo que te queda» en «Tu mes».
- 25 B con 2 B: la pareja de los días no tiene rótulo corto, así que va como C (los dos rótulos a 2 renglones), igual que «Entradas y salidas» (lo que dice 25 B: la pareja sin rótulo corto va como C). Lectura de App, a confirmar con foto.
- 20 A con la nota: las cajas de la hoja de la quincena van, pero con otro color que el celeste. Falta proponer el color con foto (pregunta aparte).

## Respuesta de Wilmer al color de la 20 A (20 oct, 21:38:24Z = 3:38 p. m. CR)

Página https://claude.ai/artifact/93ceT91qQ1KkAKYzhsD8mq. Sus palabras: «Color de las cajas de la quincena: A». Las cajas de la hoja de la quincena van de papel (`--ink`) con borde fino (`--hair`), como las cajitas «Por quincena» de Tu plata. No hay color nuevo. Era la recomendada.
