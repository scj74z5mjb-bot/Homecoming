# v7.70 «PRO» · Borrador del bloque de spec (versión 1, 20 oct)

**Qué es:** el texto para el spec de la v7.70. No toca la app, las pruebas ni el spec. Regla 1: entra al spec solo con el sí de Wilmer.
**Base de código leída:** worktree `proto/v764` @ `f4a47a6`, caché `homecoming-v7.64` (`app/sw.js:2`). Toda cita `index.html:N` es de esa copia, sin la línea `const WEBP=` (que es la 665 y no se leyó). La v7.65 y la v7.66 todavía no existen. Sus borradores: `docs/investigacion/2026-10-19/v765/spec-v765-borrador.md` y `docs/investigacion/2026-10-19/v766/convenciones-v766-borrador.md`. Cuando entren, las líneas se corren.
**Reglas de la cuenta:** `docs/propuestas/2026-10-15-pro-reglas.md` (aquí «pro-reglas»), R1–R17, R2b y R10b.
**Maqueta Q:** `docs/investigacion/2026-10-13/Q/` en la rama `claude/investigacion-finerd` (`NOTAS.md`, `guiones/ed_q.py`, que se arma sobre `2026-10-12/pro-opciones/guiones/ed_pf.py` y `2026-10-05/finerd/maquetas/P/pub/guiones/ed_p.py`). Enlace de prueba que vio Wilmer: https://claude.ai/artifact/RaXNTdqQM1QcUjbaZwVcGT (`Q/NOTAS.md` l. 60). No lo abrí: leí los guiones.
**Libro de decisiones:** `docs/DECISIONES.md` de `origin/claude/investigacion-finerd` (aquí «libro»).

**Marcas:**
- **[aprobado]**: con las palabras de Wilmer, la fecha y dónde.
- **[la vio, no la dijo]**: estaba en una página, foto u opción que Wilmer vio y eligió, pero no son palabras suyas.
- **[24 h]**: no va como pregunta. Se decide con la recomendada, que no se aparta de nada aprobado, y se le avisa (regla de las 24 horas: Wilmer, 14 oct, «La regla de las 24 horas: sí», `docs/tablero/llegar-al-30.md` l. 13 de `origin/claude/tablero`).
- **[pregunta a Wilmer]**: va en la tanda única de la sección 4 (T061: «una sola tanda»).
- **inferido**: lo deduzco de leer código o documentos. No lo corrí ni lo dijo nadie.

---

## 1. Qué entra en la v7.70 y qué no

### 1a. Lo que entra

| # | Qué | Marca y fuente |
|---|---|---|
| E1 | El PRO entra en la beta, dentro de Tu plata, como la maqueta Q. La página aparte (`app/presupuesto.html`, 6k) no entra | **[aprobado]** PRO-1 «A · Tu plata (la Q)» (15 oct, 06:53Z, tarjeta del hilo de App; spec l. 2174). T057, 14 oct, 6:02 p. m. CR: «si quiero que puedan verlo» |
| E2 | Un intento en una sola versión, con lo justo: anotar un gasto y ver cuánto te queda, «siguiendo el diseño de cajitas». Si no queda bien, una versión más; si tampoco, sale de la beta | **[aprobado]** T058 (14 oct, 6:08 p. m.: «ok sigamos entonces y veámos como nos da») y T060 (6:21 p. m.: «que sea un intento siguiendo el diseño de cajitas»). Lo de «una versión más» es **lectura de Tablero** de su «si» (T062) |
| E3 | La entrada: una fila al final de Tu plata, arriba de «¿Cómo funciona esta pantalla?». Ajustes sin fila | **[aprobado]** PF1 C (12 oct, 11:31 p. m., kanban; libro fila PF1). 6m.11 (spec l. 2229) |
| E4 | El sello «PRO» es una etiqueta hecha en código: sin relleno, letra y aro de 2 px en `--accent`. 44 × 44 en la fila (solo con el PRO apagado) y 72 × 72 arriba de la hoja del PRO. Sin dorado | **[aprobado]** Q5, 13 oct, 8:43 p. m. CR: «Si intenta la opción 1»; Q9, 14 oct, 08:02:41Z: «D contorno»; Q8 A, 14 oct, 07:57Z (con el PRO prendido la fila no lleva etiqueta); Q4 A, 13 oct, 10:44 a. m. (libro filas Q4, Q5, Q8 y Q9) |
| E5 | La hoja del PRO: «Presupuesto PRO», tres líneas, «Precio en colones: por definir», «Activar el PRO» / «Apagar el PRO» y «Ahora no». «Activar» solo lo prende: no se cobra nada | **[aprobado]** los textos: PF-TXT A (12 oct, 11:26 p. m., «Sí, todos»). Que no se cobra: CLAUDE.md («En la beta no se cobra») |
| E6 | Cómo llega un gasto: se pega el aviso del banco con «Pegar lo del banco». Cuenta apenas se pega | **[aprobado]** PF2c A y PF2a A (12 oct, 11:29–11:30 p. m., kanban). Texto de PF2a A: «Cuenta de una: al pegar, el gasto ya cuenta; lo abierto es el grupo («Sin grupo» si no tocás)» |
| E7 | Cada gasto guarda de dónde vino (`src`) | **[aprobado]** pf2c-b A (13 oct, 1:01 a. m., kanban: «sin nota») |
| E8 | Se puede anotar a mano, como salida. La fila «Anotar a mano» va **abajo**, no junto a «Pegar lo del banco» | **[aprobado]** PRO-4 A con un cambio (15 oct, 07:00Z, texto en el hilo): «si pero que esté abajo mejor, arriba está muy atravesado». **El lugar exacto: [pregunta a Wilmer] P2**, con foto (spec l. 2174, «Necesita») |
| E9 | La fecha de un gasto pegado es el día en que se pega | **[aprobado]** PRO-5 A (15 oct, 07:00Z) |
| E10 | Grupos: Comida, Pasajes o gasolina, Recibos, Gustitos y Sin grupo. Los tres primeros salen de lo básico; Gustitos y Sin grupo, de lo que te queda | **[aprobado]** los nombres: PF-TXT A. De dónde sale cada uno: PRO-3 A (15 oct, 06:57Z, «Solo lo que pase») |
| E11 | De lo básico solo cuenta lo que te pasés (G = Q + máx(0, B − ess)) | **[aprobado]** PRO-3 A |
| E12 | «Lo que te queda», el total de «Tu mes» y Hoy no cambian al anotar | **[aprobado]** PRO-2 A (15 oct, 06:57Z, «Como la Q»). La pregunta decía: «Hoy siguen siendo lo del mes» |
| E13 | Con el PRO, la cajita de la izquierda de Tu plata dice «Por semana · unos {semana} · con lo anotado», en lugar de «Por día». Divide entre los días que faltan, con tope de 7 días | **[aprobado]** la forma: S2, 10 oct: «S2a · 2 con lo gastado» (libro fila S2); la cajita en lugar de «Por día»: PRO-2 A |
| E14 | Lo del PRO va dentro de «Tu mes»: las barras, la línea «Esta semana anotaste…» y las dos cajitas de la quincena. «¿Sabías que…?» no está en Tu plata | **[aprobado]** PF4 B (12 oct, 11:27 p. m.), PF2b A (11:29 p. m.), Q2 A (13 oct, 10:43 a. m.), Q1 A (13 oct, 10:42 a. m.). El consejo ya salió de Tu plata en la v7.64 (6m.1 j, spec l. 2256) |
| E15 | Las barras de «Tu mes»: 12 px, una por grupo, con los colores del carrusel de Deudas (`--ring-N`) | **[aprobado]** L32 10b (9 oct): «El mes con una barra por grupo pero tal vez con menos px para las barras y que los colores matcheen los colores que tienen en el carrusel no?» y «10b: barras de 12 px para empezar» (`LENGUAJE.md` l. 97 y 102, rama Diseño) |
| E16 | Por quincena: dos cajitas «Del 1 al 15» y «Del 16 al fin de mes», sin rojo; las dos abren la misma hoja (Entra, Sale, Queda) | **[aprobado]** PF3 A (12 oct, 11:28 p. m.), Q2 A, L32 9b («quincena en el PRO, sin rojo») |
| E17 | Esas dos cajitas, dentro de la tarjeta, van en color papel con borde `--hair` | **[aprobado]** 8e 10 A (17 oct, 16:46:52Z, tanda única: «10A»; spec l. 1393 y 6m.2 l. 2222) |
| E18 | La cajita de la quincena de hoy resta lo anotado desde el 1 o desde el 16 (R10b): Gh = Qh + máx(0, Bh − eh) y qh' = qh − Gh | **[aprobado]** PRO-6 B (15 oct, 07:01Z) y la cuenta: «Aprobar» (15 oct, 07:26Z, tarjeta del hilo de App; spec l. 2174) |
| E19 | «Pasá {x} de la otra quincena.»: hasta el 15, con q1' y q2, y solo si q1' alcanza; desde el 16, con el plan | **[aprobado]** 8e 12 A (17 oct, 16:46:52Z: «12A»; spec l. 1387). Ver el conflicto K3 (cómo se lee «solo si q1' alcanza») |
| E20 | La hoja de la quincena dice desde cuándo cuenta: fila «Lo gastado» con «desde el 1» o «desde el 16». Sin cuenta nueva | **[aprobado]** 8e 13 A (17 oct: «13A»; spec l. 1388), con sus textos en español y en inglés |
| E21 | «Esta quincena no alcanza por {amount}.» sale solo si la quincena de hoy era ≥ 0 en el plan y lo anotado la vuelve negativa | **[la vio, no la dijo]** la pregunta N2 de la tanda única decía «Sale «Esta quincena no alcanza por ₡20,000.» en las dos opciones» (`/mnt/project-files/app/tanda/preguntas.md` l. 56). Él contestó sobre «Pasá…». La regla es lectura de quien construye (pro-reglas l. 214–219). Va **[24 h]**; el texto, en la tarjeta 4b |
| E22 | La quincena se pide en la hoja del ingreso, al «Cambiar», solo con el PRO: «¿Cada cuánto te pagan?» y «Lo que te llega del 1 al 15» | **[la vio, no la dijo]** así está en la Q (`ed_q.py`, bloque 8). La hoja del ingreso nueva (H1 A) es de la v7.66. Textos en 4b |
| E23 | Hoy no cambia con el PRO | **[aprobado]** PRO-2 A |
| E24 | La puerta de «Lo básico» (11b) abre la hoja del PRO | **[aprobado]** L32 11b (9 oct, «11b puerta en contexto»). La tarjeta PF1 decía que sigue: «la puerta de «Lo básico» (11b, la que elegiste el 9 oct) sigue y abre esta misma hoja» **[la vio, no la dijo]**. Su texto: ver H5 |

### 1b. Lo que no entra

| Qué | Marca y fuente |
|---|---|
| La página aparte del presupuesto (6 grupos, pareja, 6 meses) | **[aprobado]** PRO-1 A. Queda para después de la beta |
| El buzón con servidor y la app nativa | **[aprobado]** PF2c A; nota «hagamos A pero hay que pensar en B para que luego caiga en C no?». Solo se guarda `src` (E7) |
| «Por confirmar», la barra de la semana y el «Cuadre de la semana» | **[aprobado]** PF2a A y PF2b A no eligieron B ni C. Sus textos (`pf_b_hint`, `pf_later`, `pf_pend_*`, `pf_wk_left`, `pf_wk_over`, `pf_k_*`) quedan fuera del diccionario: **[24 h]** (no se usan; regla 7 pide paridad, no que estén) |
| La quincena con su propio día de pago; que «Por semana» cuente por quincena | **[aprobado]** spec l. 2193 («Queda para después de la primera tanda») y 8e 13 A (la opción 3 «no entra en la beta») |
| Leer avisos en dólares, euros o libras | **[aprobado]** los dólares salieron (T059). Cómo se porta el PRO con otra moneda: R2b, **[24 h]** |
| `S.pro` en el respaldo cifrado | **[aprobado]** el respaldo está apagado en la beta (T056). `S.pro` no está en `SH_KEYS` (`index.html:3175`) |
| Cobrar | **[aprobado]** CLAUDE.md |
| Cambiar el monto o la fecha de un gasto; Deshacer al quitar | R11, **[24 h]**: se quita y se pega otra vez; quitar pregunta antes |
| Los gastos en el CSV | **[24 h]** H7: el CSV queda como hoy (`csv()`, `index.html:2153`) |
| Un «Ejemplo del PRO» en los datos de ejemplo | **[24 h]** H6: el panel de la Q lo tenía, la app no. Datos de ejemplo borran los gastos (R14) |

### 1c. Las 19 reglas, una por una

| Regla | Qué queda | Marca |
|---|---|---|
| R1 · qué es un gasto | `src` y los grupos: aprobados (E7, E10; `mano` por PRO-4 A). Lo demás (`id`, `d`, `a` entre 1 y 10¹², `g` guardado, `m` de 60) | aprobada en parte · resto **[24 h]** |
| R2 · cómo entra un gasto pegado | Pegar, cuenta de una, la fecha (E6, E9) y que sin monto se abre el campo a mano (PRO-4 A): aprobados. El grupo del último gasto del mismo comercio: **[la vio, no la dijo]** (contexto de la tarjeta PF2a). La lectura del monto y del comercio | aprobada en parte · resto **[24 h]** |
| R2b · la moneda | Que se abra el campo a mano con otra moneda venía en la pregunta PRO-4 («o la app en otra moneda: R2b») y eligió A | aprobada en parte · la regla **[24 h]** |
| R3 · de dónde sale cada grupo | Entera | **[aprobado]** PRO-3 A |
| R4 · el período | `L ≤ d ≤ hoy` | **[24 h]** |
| R5 · lo gastado | Entera (su período sale de R4) | **[aprobado]** PRO-3 A |
| R6 · «Lo que te queda» no cambia | Entera | **[aprobado]** PRO-2 A |
| R7 · «Por semana, con lo anotado» | La forma (S2), G (PRO-3 A) y la cajita (PRO-2 A): aprobadas. Paso 6 (₡0): **[24 h]**, con el ejemplo corregido (K4) | aprobada en parte |
| R8 · «Esta semana anotaste» | La línea (PF2b A, PF4 B): aprobada. La semana empieza el lunes: **[la vio, no la dijo]** (contexto de la tarjeta PF2b: «Lo decidió quien armó la maqueta: «esta semana» va del lunes a hoy») | aprobada en parte · lunes **[24 h]** |
| R9 · las barras | El lugar y la forma (L32 10b, PF4 B): aprobados. Qué pinta cada barra: **[la vio, no la dijo]** (capturas de la P y la Q). La corrección con `part` (pagos a medias) | aprobada en parte · resto **[24 h]** |
| R10 · la quincena del plan | La forma (PF3 A, Q2 A, 9b): aprobada. Las cuentas: **[la vio, no la dijo]** (la tarjeta PF3 traía montos de la P; la pregunta N2 escribía «La cuenta» paso por paso). La parte del plan en vez de `x.amount`: corrección | aprobada en parte · cuentas **[24 h]** |
| R10b · la quincena de hoy | La cuenta (07:26Z), «Pasá…» (12 A) y la hoja (13 A): aprobadas. Cuándo sale «no alcanza» (E21) | aprobada en parte · E21 **[24 h]** |
| R11 · quitar o cambiar | Entera | **[24 h]** |
| R12 · cambio de día de pago | Entera | **[24 h]** |
| R13 · sin salario, sin lo básico, sin gastos | Entera | **[24 h]** |
| R14 · PRO apagado, ejemplos, borrar todo, archivos | Con dos cambios (H1 y H4) | **[24 h]** |
| R15 · redondeo y moneda | Entera | **[24 h]** |
| R16 · montos que no valen | Entera | **[24 h]** |
| R17 · Hoy | Entera | **[aprobado]** PRO-2 A |

**Cuenta:** 19 reglas. 4 aprobadas enteras (R3, R5, R6, R17). 8 aprobadas en parte, con el resto por la regla de 24 h (R1, R2, R2b, R7, R8, R9, R10, R10b). 7 enteras por la regla de 24 h (R4, R11–R16). Ninguna regla queda como pregunta: lo que queda para Wilmer son textos y un lugar (sección 4).

### 1d. Huecos: lo que las reglas no dicen y la app necesita

No son reglas nuevas de la cuenta. Son decisiones de construcción que faltan. Cada una está en la sección 6 como conflicto.

| # | Hueco | Recomendada | Marca |
|---|---|---|---|
| H1 | Dónde se guarda si el PRO está prendido. En la Q es una clase en `<body>` (`ed_p.py:83`, `ed_pf.py:126`), no un dato | `S.pro.on === true`. «Borrar todo» lo apaga (`S = sample()`, `index.html:3404`). Cargar datos de ejemplo borra los gastos y la quincena, pero deja `on` como estaba (cambia R14, que decía «borran `S.pro`») | **[24 h]** |
| H2 | Cómo se pega de verdad. La Q pega un aviso inventado (`ed_pf.py`, `PFX`). La app nunca lee lo copiado: solo escribe (`index.html:3414`) | «Pegar lo del banco» lee lo copiado (`navigator.clipboard.readText`). Si el teléfono no deja o no hay nada, abre una hoja con un cuadro de texto, rotulado «Pegar lo del banco», y el botón «Anotar». Sin texto nuevo | **[24 h]**, **no comprobado en iPhone** |
| H3 | La fecha y lo que pasa después de anotar a mano | La fecha es hoy, como PRO-5 A. Al tocar «Anotar», la hoja se cierra y sale «Anotado: {amount}» (`pp_added`, aprobado) | **[24 h]** |
| H4 | Un gasto roto en un archivo. `okFile` hoy rechaza el archivo entero cuando algo no vale (`index.html:3214`), y `S.pro` entra sin revisar (`Object.assign(sample(), d)`, `:2154`; inferido) | Se limpia como `cleanNudge` (`:1565`): el gasto roto se descarta y el archivo entra. Es lo que pide R14 | **[24 h]** |
| H5 | El texto de la puerta 11b. La Q usa `pp_door` («Anotar lo que gastás», `ed_p.py:182`), que no está aprobado ni en la tarjeta 4b | Usar `pf_row` («Anotá lo que gastás»), aprobado en PF-TXT A. Sin texto nuevo | **[24 h]** |
| H6 | Si los datos de ejemplo traen gastos | No traen. Cargar un ejemplo deja la lista vacía | **[24 h]** |
| H7 | Si el CSV lleva los gastos | No. Queda como hoy | **[24 h]** |
| H8 | Cargar un ejemplo encima de otro ejemplo no pregunta si anotaste gastos: `dataSig` no mira `S.pro` (`:1560`, `:3381`) | Que también pregunte si hay gastos anotados. Sin meter `S.pro` en `dataSig`: si no, el borrador de Armá tu plan se pierde al anotar un gasto (`wizPause`, `:2609–2610`) | **[24 h]** |
| H9 | «Pasá…» en la hoja de la quincena. En la Q cada bloque de la hoja calcula su «Pasá…» con el plan (`ed_pf.py`, `shPfQuin`) | La hoja usa la misma regla que debajo de las cajitas (12 A). Si no, la hoja y las cajitas se contradicen | **[24 h]** |
| H10 | Sin lo básico, ¿se puede pegar? | No. R13 dice que del PRO solo queda la fila. Sin botón de pegar ni «Anotar a mano»: así no hay gastos que no se ven en ningún lado | **[24 h]** |
| H11 | El campo de monto de «Anotar a mano» | El mismo campo de monto de toda la app (`field` con `data-amt`, `:2451`), con comas al escribir (6l M, v7.60) | **[24 h]** inferido |

---

## 2. Los números nuevos que se ven en pantalla

Notación de pro-reglas §3 (l. 64–70): `inc`, `ess`, `debt`, `fund` y `yr` son las cinco partes de `monthParts()` (`index.html:1755–1757`), en colones enteros. `free = inc − ess − debt − fund − yr` (`freeCash()`, `:1758`). `L` y `N`: último y siguiente día de pago (`paydays()`, `:1949–1950`). `d` = días que faltan = `daysToPayday()` (`:2032`): de la medianoche de hoy a `N`, redondeado, nunca menos de 1; el día de pago es el período entero. `st` = 1000 en colones y 1 en otra moneda (como `weekAmount()`, `:2005`). Todo monto se muestra con `money()` (`:1595`), que redondea a la unidad; un negativo va con «−» (U+2212) delante, pegado al monto (6l T6).

### N1 · El monto de un gasto (R2, R2b, R15, R16)
- **Fórmula:** pegado: el número de la primera marca de colones que tenga número (primero el de después, si no el de antes), leído con `numS` (`:2442`) y redondeado (`Math.round`, el .5 sube). A mano: `Math.round(numS(campo))`.
- **Vale si:** 1 ≤ a < 10¹². Si no, no se anota.
- **Igual a:** el monto de la hoja del gasto = su fila en «Esta semana» = lo que suma en N3, N4, N5 y N7.
- **Casos raros:** la tabla de R2 (pro-reglas l. 100–116 y 430–449). Comprobado en node con el `numS` de la v7.64: «6.450.» da 0; «6,450.00», «6.450,00» y «6.450» dan 6450; «12 500,00» da 12500; «6,45» da 6,45 (→ 6). `numS` ya quita los espacios, también U+00A0. Con la app en otra moneda no se lee ningún aviso (R2b): solo a mano, y «3.75» guarda 4 y «0.40» no se anota (R15).

### N2 · «Por semana · unos {semana} · con lo anotado» (R7, la cajita)
- **Cuándo sale:** con el PRO, `ess > 0` y `free > 0`. Si no, no hay cajita y la de los días va sola y ancha (como la C5 de la v7.66, inferido).
- **Fórmula:** `G` de R5; `r = free − G`.
  - `r < 0`: rótulo «No alcanza por» (`mn_short`), número `−r`, sin rojo.
  - `d < 7`: rótulo «Hasta el {día de pago}», número `⌊r ÷ st⌋ × st`.
  - Si no: `por día = ⌊r ÷ d⌋` y `semana = ⌊7 × por día ÷ st⌋ × st`.
- **Redondeo:** siempre hacia abajo, al millar en colones y a la unidad en otra moneda.
- **Igual a:** el último número de su hoja (N3). `−r` = el monto de «No alcanza por {amount}» debajo del total de «Tu mes» (N6, total).
- **Casos raros:**
  - Ejemplo (calculado): `free` ₡650,000, `G` ₡35,000, hoy 20 oct, día de pago 30 → `d` = 10, `r` = ₡615,000, por día ₡61,500, semana ₡430,000. Hoy 25 oct → `d` = 5 → «Hasta el 30 · unos ₡615,000».
  - El monto da ₡0 con `r > 0` cuando `7 × por día < 1000`: con `d` = 20, `r` = ₡2,859 da ₡0 y `r` = ₡2,860 da ₡1,000 (calculado). Se muestra «₡0» (R7 paso 6, **[24 h]**). **El ejemplo de pro-reglas está mal** (K4).
  - `r = 0` exacto: semana ₡0, no «No alcanza».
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
- **Lo básico:** pinta `B ÷ ess`, entre 0 y 100 %. Debajo, «Gastaste {B}» si `B > 0` (en lugar de «Casa, comida, pasajes y recibos», como la P, `ed_p.py:168`). `B` = Σ de los gastos del período con `g = b` (R4).
- **Tus deudas:** pinta `Σ (paidTotal + part) ÷ debt` de las filas de `monthPayments()` (`:1731–1747`). Sin deudas con saldo, va llena (`debt` ya es lo pagado).
- **Ahorro de emergencia:** pinta lo agregado desde `L` ÷ el ahorro al mes, solo si es > 0. Es la misma suma del ✓ de esa fila (`fundDone`, `:2020`). Inferido: la barra llena coincide con el ✓, salvo medio colón (el ✓ usa `≥ fm − 0,5`).
- **Gastos del año:** sin barra.
- **Total:** pinta `G ÷ free`, solo si `free > 0`. Debajo, «Gastaste {G}», o «No alcanza por {G − free}» si `G > free`.
- **Igual a:** «No alcanza por {G − free}» sale justo cuando la cajita N2 dice «No alcanza por», con el mismo monto. El número va siempre en texto.
- **Casos raros:** con `free ≤ 0` no hay barra del total ni cajita N2; arriba ya dice «No alcanza por» (`mn_short`, `:2011`). Un pago de más llena la barra de deudas; no pasa de 100 %.

### N6 · Las dos cajitas de la quincena, el plan (R10)
- **Cuándo salen:** con el PRO, «Por quincena» elegido, `0 < a` guardado y `inc > 0`.
- **Fórmula:** `a1 = mín(redondeo(a), inc)`; `a2 = inc − a1`. `e1 = ⌊ess ÷ 2⌋`, `e2 = ess − e1`; `y1 = ⌊yr ÷ 2⌋`, `y2 = yr − y1`. `dA = mín(debt, redondeo(Σ parte del plan del mes de cada deuda que vence el 15 o antes, con dueThisMonth))`; `dB = debt − dA`. El ahorro, entero en la segunda. `q1 = a1 − (e1 + dA + y1)`; `q2 = a2 − (e2 + dB + y2 + fund)`.
- **Redondeo:** las mitades hacia abajo en la primera; el resto en la segunda. Todo entero.
- **Invariante:** `q1 + q2 = free`.
- **Igual a:** cada cajita = el «Queda» de su bloque en la hoja (cuando no es la de hoy).
- **Casos raros:** `a ≥ inc` desde un archivo: `a2 = 0`. Lo básico impar: ₡400,001 da `e1` = ₡200,000 y `e2` = ₡200,001. `q2 < 0` es común aunque el mes alcance, porque el ahorro va entero en la segunda. Pagar no mueve `dA` (la parte del plan); **la app no expone esa parte** (conflicto K5).

### N7 · La cajita de la quincena de hoy (R10b)
- **Fórmula:** `h = 1` si el día de hoy es 15 o menos; si no, `h = 2`. `I` = el 1 o el 16 del mes de hoy. `Bh`, `Qh` = Σ de los gastos con `I ≤ d ≤ hoy` y `g = b` o `g = q`. `eh = e1` o `e2`. `Gh = Qh + máx(0, Bh − eh)`. `qh' = qh − Gh`. La otra cajita dice su `qk` del plan.
- **Lo que se ve:** la de hoy, `qh'` con su signo y «queda, con lo anotado»; la otra, `qk` y «queda». Sin rojo.
- **Igual a:** el «Queda» del bloque de hoy en la hoja (N8). La otra, su «Queda» del plan.
- **Casos raros:** cuenta desde `I` aunque `I < L` (excepción a R4). El 16, la primera vuelve al plan. El 1, las dos. Las cajitas suman `free − Gh`, y «Te queda hoy» (N3) es `free − G`: pueden no coincidir (dicho y aceptado, 8e 13 A). Lo básico impar en la segunda: `eh = e2`, no `e1`.

### N8 · La hoja de la quincena (R10, R10b, 13 A)
- Dos bloques: Entra (`a1` / `a2`), Sale (`−s1` / `−s2`), Queda.
- En el bloque de hoy, entre Sale y Queda: «Lo gastado · desde el 1» (o «desde el 16») = `−Gh`, y Queda = `qh'`.
- **Igual a:** Entra − Sale − Lo gastado = Queda = la cajita.

### N9 · «Pasá {x} de la otra quincena.» (12 A)
- **Hasta el 15** (`h = 1`): se usan `q1'` y `q2`. Si `q2 < 0` y `q1' ≥ −q2`, sale con `x = −q2`. Si `q1' < 0` y `q2 ≥ −q1'`, sale con `x = −q1'` (lectura literal, ver K3).
- **Desde el 16:** con `q1` y `q2` del plan, como R10.
- **Igual a:** la frase debajo de las cajitas = la de la hoja (H9).
- **Casos raros:** el ejemplo de N2 de la tanda: ₡1,000,000, ₡700,000 del 1 al 15, lo básico ₡400,000, ahorro ₡200,000 → `q1` ₡500,000, `q2` −₡100,000. El 10, sin gastos: «Pasá ₡100,000…». Con ₡450,000 de Gustitos: `q1'` ₡50,000, no sale. Con ₡520,000: `q1'` −₡20,000, no sale «Pasá…» (calculado). Desde el 16, «Pasá…» puede pedir plata que los gastos de la primera ya se comieron (dicho en N2; aceptado con 12 A).

### N10 · «Esta quincena no alcanza por {x}.» (E21)
- **Fórmula:** sale si `qh ≥ 0` y `qh' < 0`, con `x = −qh'`. Va debajo de las cajitas, sin rojo.
- **Casos raros:** si el plan ya era negativo (`qh < 0`), no sale: la cajita muestra el negativo. Puede salir junto con «Pasá…» (K3).

### N11 · «Anotado: {amount}» y «¿Quitar este gasto de {amount}?»
- `amount` = el monto del gasto, con `money()`. Igual a N1.

---

## 3. Pantallas y textos nuevos (ES y EN)

### 3a. Las pantallas

1. **Tu plata con el PRO prendido** (de arriba abajo, como la Q con PF4 B; **[la vio, no la dijo]** salvo lo marcado):
   - La tarjeta «Lo que te queda» (igual que la v7.66).
   - Las dos cajitas blancas: «Por semana · unos {semana} · con lo anotado» (N2) y «Hasta tu día de pago» (la de hoy).
   - El botón ancho «Pegar lo del banco».
   - «Tu mes», con una barra de 12 px en lo básico, deudas y ahorro, y otra debajo del total (N5); después, la línea «Esta semana anotaste {W}» con «{n} sin grupo» (N4), que abre la hoja «Esta semana»; después, las dos cajitas de la quincena en papel con `--hair` (N6, N7) y «Pasá…» o «Esta quincena no alcanza…» debajo.
   - El ahorro de emergencia y los gastos del año, como hoy.
   - «Anotar a mano»: **lugar por decidir** (P2).
   - La fila «Presupuesto PRO · Activo» (sin etiqueta, Q8 A).
   - «¿Cómo funciona esta pantalla?».
2. **Tu plata con el PRO apagado:** la de la v7.66, igual al píxel (R14), más la fila «[PRO] Anotá lo que gastás ›» con la etiqueta de 44 al final, arriba de la ayuda.
3. **La hoja del PRO:** etiqueta de 72, «Presupuesto PRO», tres líneas, el precio, «Activar el PRO» o «Apagar el PRO» y «Ahora no», del mismo tamaño y sin nada marcado.
4. **La hoja de un gasto** (después de pegar o al tocar «Cambiar»): el comercio (con `esc()`, regla 6) o el grupo, el monto, la fecha en palabras (`dateWords`, `:1615`), «Grupo» con cuatro botones (tocar el marcado lo deja «Sin grupo»), «Ya cuenta. Si no elegís un grupo, queda sin grupo.», «Quitar» y «Listo».
5. **La hoja «Esta semana»:** filas con comercio, grupo y fecha; «Cambiar» y «Quitar» en cada una; «Pegar lo del banco» abajo. Sin gastos: «Esta semana no anotaste nada.».
6. **La hoja «Anotar a mano»:** título, «¿Cuánto gastaste?», los cuatro grupos, «Anotar». Cuando no se lee el aviso o la app no está en colones, se abre sola con el aviso arriba (`pf_noread` o `pf_onlycrc`).
7. **La hoja para pegar con el dedo** (solo si el teléfono no deja leer lo copiado, H2): un cuadro de texto rotulado «Pegar lo del banco» y «Anotar».
8. **La hoja de «Por semana»** (N3).
9. **La hoja de la quincena** (N8).
10. **La hoja del ingreso** (la de la v7.66), al «Cambiar» y solo con el PRO: «¿Cada cuánto te pagan?» con «Una vez al mes» y «Por quincena»; con «Por quincena», «Lo que te llega del 1 al 15». Se guarda solo si 0 < monto < lo que te llega al mes.
11. **La hoja «Lo básico»:** la puerta 11b, «Anotá lo que gastás ›» (H5), que abre la hoja del PRO.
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

- 8e 13 A (17 oct): `pf_q_since_1` «desde el 1» / «since the 1st» y `pf_q_since_16` «desde el 16» / «since the 16th».
- Ya en la app: `mn_left_eb`, `mn_short`, `r_change` («Cambiar»), `tour_done` («Listo»), `cancel`, `ct_help`, `eb_until`.
- De la v7.66: `px_day_eb` («Por día», 8f 14 A, 17 oct, spec l. 1383). `px_day_round` («Redondeado» / «Rounded»): la página de la tanda v7.64 dice que los cuatro textos de la hoja «Por día» ya se aprobaron con O10 A (13 oct). **Inferido** que «Redondeado» es uno de ellos; si no, va a la tarjeta 4b.
- Fuera de la v7.70 (no se cargan): `pf_b_hint`, `pf_later`, `pf_pend_*`, `pf_wk_left`, `pf_wk_over`, `pf_k_*`, `pf_q_two`, `pf_q_left_amt`, `pp_door` (H5), `pp_spent_eb`, `pp_spent_in`, `pp_from`, `pp_g_q`, `pp_none`, `pp_total`, `pp_off_see`, `pf_seal_alt`.

**Faltan: la tarjeta 4b, al día** (pregunta P1). Es la de pro-reglas §4b (l. 353–394) sin `pf_q_since_*` (aprobados con 13 A). Son 28:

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
| `pp_short_amt` | N5 | No alcanza por {amount} | Short by {amount} | |
| `pp_rm` | hojas 4 y 5 | Quitar | Remove | |
| `pp_rm_q` | R11 | ¿Quitar este gasto de {amount}? | Remove this {amount} expense? | |
| `pp_rm_aria` | lector de pantalla | Quitar el gasto de {amount} | Remove the {amount} expense | |
| `pp_q_ask` | hoja del ingreso | ¿Cada cuánto te pagan? | How often are you paid? | |
| `pp_q_m` | hoja del ingreso | Una vez al mes | Once a month | |
| `pp_q_q` | hoja del ingreso | Por quincena | Twice a month | «twice a month» como lo aprobado el 12 oct (spec l. 1255) |
| `pp_q_first` | hoja del ingreso | Lo que te llega del 1 al 15 | What you get for the 1st to 15th | |
| `pp_ct_mn1_b` | recorrido de Tu plata, con el PRO | Es lo que te queda del mes para lo que no está en lo básico, y cuánto es por semana con lo que anotaste. Tu ahorro de emergencia sigue aquí, más abajo. | It is what is left of the month for what is not in your essentials, and how much that is per week with what you logged. Your emergency savings are still here, further down. | |
| `pf_hand` | fila y título de la hoja 6 | Anotar a mano | Log it by hand | nueva (PRO-4 A) |
| `pf_hand_q` | hoja 6 | ¿Cuánto gastaste? | How much did you spend? | nueva |
| `pp_add` | hojas 6 y 7 | Anotar | Log it | |
| `pf_noread` | hoja 6 | No encontramos el monto en lo que pegaste. | We couldn't find the amount in what you pasted. | nueva (R2) |
| `pf_onlycrc` | hoja 6 | Con la app en otra moneda, por ahora no leemos avisos. | With the app in another currency, we can't read notices yet. | nueva (R2b) |
| `pf_q_left_log` | N7 | queda, con lo anotado | left, with what you logged | la vio en n2-A y n3-A **[la vio, no la dijo]** |
| `pf_q_short` | N10 | Esta quincena no alcanza por {amount}. | This paycheck is short by {amount}. | la vio escrita en la pregunta N2, no en foto |

Ningún texto se arma con pedazos (regla 7). `{amount}` y `{payday}` los llena la app.

---

## 4. La tanda para Wilmer (una sola, T061)

Dos preguntas. Todo lo demás de la sección 1 va con la recomendada y se le avisa en la misma tanda, en una lista corta («Se decide así y te aviso»): R4, R7 paso 6, R8 lunes, R9, R10 cuentas, R11–R16, E21 y H1–H11.

### P1 · Los textos del PRO que faltan (tarjeta 4b)
**La pregunta:** «Son los textos del PRO que nunca aprobaste uno por uno: la cajita «Por semana», su hoja, las barras de «Tu mes», quitar un gasto, la quincena en la hoja del ingreso, «Anotar a mano» y lo de la cajita de la quincena. ¿Los aprobás?»
- **A (recomendada) · Sí, todos.** *Por qué:* 22 vienen de las maquetas O y P, que ya viste dentro de la Q; 6 son nuevos, de lo que ya elegiste (PRO-4, R2b y R10b). *Costo:* ninguno.
- **B · Todos menos los que anoto en la nota.** *Costo:* cada uno que no apruebes se reescribe y vuelve con foto. El PRO espera esos textos: sin ellos no se construye la pantalla que los usa.
- **Fotos:** a 390 px, de día, en español y en inglés, de una maqueta sobre la v7.66 (no de la app), con reloj fijo el 20 oct y día de pago 30:
  1. Tu plata con el PRO entera: «Por semana · unos ₡430,000 · con lo anotado», las barras con «Gastaste», la línea de la semana y las dos cajitas.
  2. La hoja de «Por semana» con las cinco cajitas.
  3. La misma cajita con `d` = 5: «Hasta el 30 · unos ₡615,000».
  4. Las cajitas de la quincena el 10 oct con ₡150,000 de Gustitos sobre un plan de ₡100,000 y ₡300,000: «−₡50,000 · queda, con lo anotado», «Esta quincena no alcanza por ₡50,000.» y «Pasá ₡50,000 de la otra quincena.» a la vez (K3).
  5. La hoja «Anotar a mano» abierta sola, con «No encontramos el monto en lo que pegaste.».
  6. La hoja del ingreso con «¿Cada cuánto te pagan?».
  7. La confirmación «¿Quitar este gasto de ₡6,450?».

### P2 · Dónde va «Anotar a mano»
**La pregunta:** «Dijiste «que esté abajo mejor, arriba está muy atravesado». ¿Dónde va la fila «Anotar a mano ›»?»
- **A (recomendada) · Al final de Tu plata, justo arriba de «Presupuesto PRO · Activo».** *Por qué:* está siempre, aunque no hayas anotado nada esta semana; no se mete entre los números; «Pegar lo del banco» sigue siendo el botón grande de arriba. *Costo:* Tu plata crece una fila (unos 56 px).
- **B · Dentro de «Tu mes», debajo de «Esta semana anotaste…».** *Por qué no:* mete una acción dentro de la cuenta del mes. *Costo:* «Tu mes» crece una fila.
- **C · Solo dentro de la hoja «Esta semana», debajo de «Pegar lo del banco».** *Costo:* esa hoja se abre desde la línea de la semana, que solo sale si ya anotaste algo esta semana. El lunes, sin nada anotado, no hay cómo llegar, salvo cuando falla un aviso.
- En las tres, el mismo campo se abre solo cuando no se lee un aviso o la app no está en colones (PRO-4 A).
- **Fotos:** Tu plata con el PRO, a 390 y a 320 px, de día, una por opción, con la pantalla bajada hasta el final para A y hasta «Tu mes» para B; para C, la hoja «Esta semana» abierta. Una cuarta: la hoja «Anotar a mano» abierta (es la misma en las tres).

**Lo que ya no se pregunta** (la fila de la v7.70 en el spec lo pide todavía, conflicto K1): «las frases de R10b con gastos («Pasá…», «no alcanza»), con foto». «Pasá…» quedó con 12 A y la hoja con 13 A (17 oct). De «no alcanza» falta solo su texto (P1) y su regla va por la de 24 h (E21), con la foto 4 de P1.

---

## 5. Comprobaciones independientes para la revisión de la matemática (xhigh)

Todas con reloj fijo, escritas por quien no construye, desde este texto y pro-reglas §3 aprobado, no desde el JS (regla 12). Cada caso se ve fallar con su mutación sobre una copia (`APP_HTML=…`, como `mathcheck.py`) y se lee valor por valor.

**Archivos nuevos (nombres propuestos):** `pruebas/pro_ref.py` (el modelo, Python puro con enteros) y `pruebas/procheck.py` (con `assert`; 500 escenarios al azar con semilla fija y unos 25 fijos), como pide pro-reglas §5. Las pantallas, en `pruebas/v770test.py`. El modelo toma de la app solo lo que ya prueban otras pruebas: las cinco partes de `monthParts()` y la parte del plan de cada deuda (cuando exista, K5). Todo lo demás lo calcula él.

### C1 · Leer el monto (N1; R2, R2b, R15, R16)
- **Casos:** las 19 filas de pro-reglas l. 430–449, más «₡6,50» (→ 7), «₡ 6 450» con U+00A0, «colones 3 200» sin número después, un texto de 5,000 caracteres, un comercio con `<img onerror>` (se ve como texto, regla 6), y «Compra por ₡6,450.00 en X» con la app en ₡, $, €, £ y MX$.
- **Se lee:** el monto de la hoja del gasto y si se anotó; con otra moneda, que no hay gasto y que se abre «Anotar a mano» con `pf_onlycrc`.
- **Mutaciones que tienen que fallar:** M1 la expresión de la Q (`ed_pf.py`, `pfParse`: «₡3 200» da 3); M2 tomar primero el número de antes de la marca (falla con «Tarjeta 4321 ₡6,450»); M3 aceptar «colon» sin número antes (falla con «PASEO COLON 2»); M4 dejar que el número termine pegado a «/» o «:» (falla con la fecha y la hora); M5 `Math.floor` en vez de `Math.round` (falla con «₡6,50»); M6 anotar con la app en $ (falla con R2b); M7 tope 10¹³ (falla con 10¹²); M8 sin `esc()` en el comercio (falla con `<img>`).

### C2 · El período y lo gastado (R4, R5)
- **Casos:** gastos el día `L − 1`, `L`, hoy y hoy + 1 (este de un archivo); `B < ess`, `B = ess`, `B > ess`; día de pago 31 en noviembre y febrero; día de pago hoy.
- **Mutaciones:** M9 contar un gasto de antes de `L`; M10 contar el de mañana; M11 restar lo básico entero (`G = Q + B`; la revisión de la P vio 98 de 200 distintos); M12 `d > L` en vez de `d ≥ L`.

### C3 · «Por semana» (N2, N3; R7)
- **Casos:** `d` = 1, 6, 7, 8, 28, 31; hoy = día de pago y el día antes; `G = free` (r = 0); `G > free`; `r` = ₡2,859 y ₡2,860 con `d` = 20 (₡0 y ₡1,000); 7 × por día = 7,000 y 6,999; `free ≤ 0`; `ess = 0`; moneda $ (`st` = 1).
- **Invariantes:** cajita = último número de la hoja; con `d ≥ 7`, `semana × d ≤ 7 × r`; con `d < 7`, el monto ≤ `r`; en colones, `semana % 1000 = 0`; «{n} días» de la hoja = la cajita de los días.
- **Mutaciones:** M13 dividir entre `paydays().days` (el período) en vez de los días que faltan; M14 redondear al más cercano; M15 quitar el tope de 7 días; M16 `st` = 100 (como «Por día»); M17 `d` con `Math.ceil` sin la medianoche (falla a las 23:00 del día antes); M18 `r = free` sin restar `G`.

### C4 · «Esta semana anotaste» (N4; R8)
- **Casos:** hoy lunes y hoy domingo; una semana que cruza el día de pago y el cambio de mes; gastos sin grupo; un gasto de mañana.
- **Mutaciones:** M19 los últimos 7 días en vez del lunes; M20 la semana desde el domingo; M21 contar solo lo de lo que te queda; M22 cortar en el día de pago.

### C5 · Las barras (N5; R9)
- **Casos:** sin gastos; `B` = 0, < `ess`, = `ess`, > `ess`; una deuda pagada a medias (v7.59) y otra pagada de más; sin deudas con saldo y con pagos en el período; ahorro al mes 0 y > 0 con entradas antes y después de `L`; `G > free`.
- **Invariantes:** «No alcanza por {G − free}» debajo del total ⇔ la cajita N2 en «No alcanza por», con el mismo monto; sin barra del total con `free ≤ 0`.
- **Mutaciones:** M23 sumar solo las filas pagadas (lo de la P, sin `part`): falla con el pago a medias; M24 el ahorro desde el 1 del mes en vez de `L`; M25 la barra del total con `free ≤ 0`.

### C6 · La quincena del plan (N6; R10)
- **Casos:** `a` = 1 y `a = inc − 1`; deudas que vencen el 15, el 16 y el 31 en un mes de 30; un pago a medias que **no** mueve `dA`; un pago de más que tampoco; sin deudas con saldo; lo básico impar; gastos del año impares; una deuda quitada con pagos este mes (8d.1); el plan cubierto por el pago de la bienvenida (K5).
- **Invariante:** `q1 + q2 = free`, siempre.
- **Mutaciones:** M26 `x.amount` de `monthPayments()` (falla con el pago a medias, R10); M27 el ahorro por mitades; M28 `e1 = ⌈ess ÷ 2⌉`; M29 `dA` sin `mín(debt, …)`; M30 el día de vencimiento sin `dueThisMonth` (falla con el 31 en un mes de 30).

### C7 · La quincena de hoy y sus frases (N7–N10; R10b, 12 A, 13 A)
- **Casos:** hoy el 1, el 15, el 16 y el último día; gastos el 15, el 16, el 1, el último del mes anterior, mañana (de un archivo) y antes de `L` con `I < L` (día de pago 25, hoy 28); `Bh` <, = y > `eh`; quitar y reagrupar un gasto de hoy; cambiar lo básico.
- **Casos fijos con número:**
  - Los tres ejemplos de R10b (pro-reglas l. 228–242).
  - El plan de la pregunta N2 (₡1,000,000; ₡700,000; lo básico ₡400,000; ahorro ₡200,000). Hoy el 20, sin gastos: «Pasá ₡100,000…» y ningún «no alcanza». Hoy el 10, ₡450,000 de Gustitos: cajita ₡50,000, ni «Pasá…» ni «no alcanza». Hoy el 10, ₡520,000: cajita −₡20,000 y «Esta quincena no alcanza por ₡20,000.», sin «Pasá…».
  - El caso de K3: plan ₡100,000 y ₡300,000, hoy el 10, ₡150,000 de Gustitos: −₡50,000, «no alcanza por ₡50,000» y «Pasá ₡50,000…».
  - Lo básico ₡400,001, hoy el 20, Comida ₡200,001 desde el 16: `Gh` = 0.
- **Invariantes:** la cajita que no es de hoy = su `qk` y no cambia al pegar; la de hoy = `qh − Gh`; cajita = Queda de la hoja; «Pasá…» de la hoja = el de debajo de las cajitas (H9); con `G = 0` **y** `Gh = 0`, todo es el plan.
- **Mutaciones:** M31 restar `Bh` entero; M32 `ess` en vez de `eh`; M33 `G` en vez de `Gh`; M34 cortar en el 14 o en el 16 en vez del 15; M35 contar gastos de mañana o del mes anterior; M36 restar también la otra quincena; M37 «Pasá…» con el plan hasta el 15 (falla con ₡450,000: saldría «Pasá ₡100,000»); M38 «Pasá…» con `q1'` desde el 16; M39 `pf_q_short` con `qh < 0` (falla con el plan sin gastos el 20); M40 `eh = e1` en la segunda quincena; M41 la hoja con «Pasá…» del plan (H9); M42 «desde el 16» cuando `h = 1`.

### C8 · Lo que no tiene que cambiar (R6, R14, R17)
- Prender y apagar el PRO no cambia `free`, Hoy, el total de «Tu mes» ni el paso 3 de Armá tu plan.
- Con el PRO apagado, Tu plata = la de la v7.66 al píxel, en los 7 ejemplos, ES y EN, día y noche, a 320, 360 y 390 (como `q-igual` de la Q), salvo la fila del PRO.
- Apagar y prender no borra gastos. «Borrar todo» los borra y apaga el PRO. Cargar un ejemplo los borra y deja el PRO como estaba (H1).
- **Mutaciones:** M43 `freeCash` que resta `G`; M44 Hoy con `r`; M45 apagar el PRO borra los gastos; M46 «Borrar todo» sin borrar `S.pro`.

### C9 · Archivos y datos rotos (R14, R16; H4)
- **Casos:** un archivo con un gasto `__proto__`, fecha «2026-02-30», monto −5, `NaN`, `Infinity`, 10¹², grupo «xx», `g` que no calza con `k`, `src` raro, `S.pro.q.a` mayor que el ingreso, y uno bueno.
- **Se espera:** el archivo entra; los rotos no cuentan en ninguna pantalla; el bueno sí; `g` se toma de `k` (R1); nunca «₡-0», «NaN» ni «undefined».
- **Mutaciones:** M47 rechazar el archivo entero; M48 contar el gasto de monto negativo; M49 usar el `g` guardado aunque no calce con `k`.

### C10 · Lo que no se puede comprobar aquí
- Pegar en iPhone (H2): cómo se ve la burbuja «Pegar» de Safari, si la app instalada deja leer lo copiado y qué pasa si se niega. **No comprobado en iPhone.** Lo prueba Wilmer, en 2 minutos, con un aviso real de su banco.
- Ningún aviso real de un banco tico se ha probado (pro-reglas l. 121 y 496).

### C11 · Lo que se suma a lo de siempre
`seguridadtest.py` (gastos en un archivo), `campostest.py` (montos raros en «Anotar a mano»), las medidas de la Q (`q-desbordes`, `q-func`) llevadas a la app a 320, 360 y 390, de día y de noche, con las dos letras; `botonestest.py` y `margenestest.py` con las hojas nuevas; `presupuestocheck.py` no cambia (la página aparte no está en la beta).

---

## 6. Conflictos con el código o el spec

1. **K1 · La fila v7.70 del spec está vieja.** Pide «las frases de R10b con gastos («Pasá…», «no alcanza»), con foto» (spec l. 2174). «Pasá…» y la hoja se decidieron el 17 oct (8e 12 A y 13 A, spec l. 1387–1388). Al pegar este bloque, la fila dice: «Necesita: la tarjeta de textos 4b y el lugar de «Anotar a mano»».
2. **K2 · pro-reglas contradice 12 A.** R10 dice que «Pasá…» «sale igual en las dos quincenas y no depende de lo anotado» (pro-reglas l. 194), y R10b repite eso (l. 213). 12 A dice lo contrario hasta el 15. Manda 12 A. pro-reglas l. 198 dice que las frases «siguen abiertas»: ya no.
3. **K3 · Cómo se lee «sale solo si q1' alcanza» (12 A).** La letra cubre el caso de pasar plata de la primera a la segunda (`q2 < 0`). No dice qué pasa si `q1' < 0` y la segunda alcanza. La lectura literal («se calcula con q1' y q2», la regla de R10 con esos dos) saca «Pasá {−q1'}» junto con «Esta quincena no alcanza por {−q1'}». No se contradicen, pero son dos frases. **[24 h]**: la lectura literal, y se le muestra en la foto 4 de P1. Si no le gusta, lo dice ahí.
4. **K4 · El ejemplo de R7 paso 6 está mal.** pro-reglas l. 158 dice que con `r` = ₡5,000 y `d` = 20 la cajita da ₡0. Da ₡1,000: ⌊5,000 ÷ 20⌋ = 250; 7 × 250 = 1,750; ⌊1,750 ÷ 1,000⌋ × 1,000 = 1,000 (calculado). Da ₡0 con `r` ≤ ₡2,859 y `d` = 20. Se corrige el ejemplo; la regla no cambia.
5. **K5 · La «parte del plan» de cada deuda no existe en el código.** R10 la pide (pro-reglas l. 191) y dice que es la de «Cuánto va a cada deuda».
   - En `monthPayments()` una fila pagada devuelve lo pagado (`amount: paidR`), no su parte (`index.html:1744`). La parte (`sp.amount[k]`) solo vive dentro de la función (`:1741–1742`).
   - «Cuánto va a cada deuda» muestra lo pagado en las filas pagadas (`x.paidTotal`, `:1918`). Con un pago de más, no es la parte del plan.
   - Una deuda «cubierta» por el pago de la bienvenida no tiene fila ni parte (`D1.mode === 'covered'`, `:1739–1741`).
   - Una deuda quitada con pagos este mes tiene fila con lo pagado y el día del pago como vencimiento (`:1738`).
   - **[24 h]:** `monthPayments()` devuelve también la parte del plan de cada fila (sin cambiar nada de lo que hoy devuelve). Una deuda quitada cuenta en la quincena del día en que se pagó, con lo pagado. Una cubierta no entra en `dA` y queda en `dB`. Lo cubre C6. **Inferido**, no corrido.
6. **K6 · El PRO necesita la v7.66, que no existe.** R7 pone «Por semana» «en lugar de «Por día» (S1b, v7.66)». En la v7.64 Tu plata tiene una sola cajita (`cajitas uno`, `:2014`) y sigue `weekAmount()` con la línea `mn_week` (`:2005`, `:2012`; spec l. 2304). La v7.70 se arma sobre la v7.66; la hoja del ingreso (E22) también es de la v7.66 (H1 A).
7. **K7 · Dónde vive «PRO prendido».** En la Q es la clase `pp-on` de `<body>` (`ed_p.py:83`; la prende el panel de la maqueta). R14 habla de «PRO apagado» sin decir dónde se guarda. Ver H1.
8. **K8 · Los archivos.** R14 pide que un gasto roto no tumbe la restauración. `okFile` hoy rechaza todo el archivo si algo no vale (`:3214`), y `S.pro` entra sin revisar por `Object.assign(sample(), d)` (`:2154`; inferido, no corrido). Ver H4.
9. **K9 · Cargar un ejemplo puede borrar gastos sin preguntar.** Sobre datos de ejemplo, la app no pregunta si `S.demoSig === dataSig()` (`:3381`), y `dataSig` no mira `S.pro` (`:1560`). Ver H8.
10. **K10 · La puerta 11b usa un texto sin aprobar.** `pp_door` («Anotar lo que gastás») en la Q (`ed_p.py:182`). No está en PF-TXT ni en la tarjeta 4b. Ver H5.
11. **K11 · Pegar de verdad.** La Q pega avisos inventados (`ed_pf.py`, `PFX`); la app no lee lo copiado en ningún lado (solo `writeText`, `:3414`). Ver H2.
12. **K12 · Barras de 12 px contra 6m.15.** 6m.15 dice 18 px «en el camino, el ahorro de Tu plata y el álbum» (spec l. 2231) y no nombra las del PRO. L32 10b dice 12 px. No chocan, pero 6m.15 tiene que nombrarlas.
13. **K13 · El 4b de pro-reglas está viejo.** Lleva `pf_q_since_*` «solo si se elige la opción 1» (l. 387): ya se aprobaron con 13 A. Y no lleva `pp_door` (K10).
14. **K14 · La cuenta de reglas de pro-reglas está vieja.** l. 302 dice que en R10b «la cuenta es lectura de quien construye»; está aprobada desde las 07:26Z del 15 oct (l. 198 del mismo archivo).
15. **K15 · Dos «hasta el 30» con menos de 7 días.** Con `d < 7`, la cajita N2 dice «Hasta el 30» y la de la derecha dice «hasta el 30» debajo de los días (`until_day`, `:2014`). No es un error de números; se ve repetido. Va en la foto 3 de P1.

---

## 7. Cómo llegué aquí

- **Qué supuse:**
  - Que la v7.70 se arma sobre la v7.66 tal como la describe su borrador. Si la v7.66 cambia «Por día» o la hoja del ingreso, cambian N2, N3 y E22.
  - Que «[aprobado]» solo vale cuando hay palabras o letra de Wilmer sobre esa cosa. Por eso las cuentas de R10, el lunes de R8 y qué pinta cada barra quedan como «la vio, no la dijo», aunque salieron en fotos que eligió.
  - Que todo lo que pro-reglas marcó «propuesta» puede ir por la regla de 24 h, porque no se aparta de nada aprobado. Es una lectura mía de esa regla: la regla de Tablero habla de «una tarjeta que pasa 24 horas sin respuesta». Si Wilmer la entiende solo así, esas propuestas necesitan su tarjeta.
- **Qué pesé más:** que haya pocas preguntas (T061) y que ningún número diga dos cosas (regla 10). Por eso cada número de la sección 2 dice con qué otro tiene que ser igual.
- **Dónde dudo:**
  - K3: la lectura literal de 12 A saca dos frases a la vez. Puede que Wilmer quisiera una sola.
  - K5: no corrí `monthPayments()`. Lo de las deudas cubiertas y quitadas es lectura del código.
  - H2: no sé si la app instalada en iPhone deja leer lo copiado. Si no deja, «Pegar» siempre abre el cuadro de texto y son tres toques.
  - `px_wk_about` y `px_day_round`: no confirmé si ya entraron con O10 A.
  - P2: la recomendada A es mi lectura de «abajo». Él pudo querer decir «debajo del botón de pegar».
- **Lo que comprobé y lo que vale:** el `numS` de la v7.64 en node con los montos de la sección 2 (es una copia de la función: no puede fallar contra el código). Los ejemplos de N2, N9 y K4 con un script de Python mío (`/tmp/claude-0/-home-user-Homecoming/8f4071d8-dc8b-59b7-85e0-6756f5ff21e9/scratchpad/v770/ej.py`, fuera del repo), que copia las fórmulas de las reglas: solo muestra que la aritmética del texto cuadra. Leí las fotos n2-A y n3-A de la tanda única.
- **Lo que no pude comprobar:** nada en iPhone, Safari de iOS ni en el visor de claude.ai. No abrí la maqueta Q publicada. No corrí la app ni ninguna prueba del repo. No hay avisos reales de bancos.
- **Sesgos posibles:** escribí desde la Q y desde lo que el código ya hace; eso empuja a «como la Q». La recomendada de P2 la elegí por alcance (siempre se llega), no por cómo se ve.
- **Regla 11 (skills):** no cargué ninguno. Es un borrador en Markdown para el repo, no una página, un gráfico ni un documento publicado. `artifact-design` y `dataviz` no aplicaban.
- **Regla 12:** este borrador no ha pasado por `revisor-entrega` ni por la revisión de la matemática. Las comprobaciones de la sección 5 no están escritas ni vistas fallar.
