# Crítica de las pruebas de v7.56 (`listatest.py`, `lista6l/l01…l23`)

Crítico que no escribió ni las pruebas ni el arreglo. Leí el spec 6l S (y A, F, G, N, O, P, Q para el contexto), el LEEME, `_comun.py`, los 23 casos, el corredor, `parche.py` y `parche-mal.py`. No toqué `/home/user/Homecoming` ni el worktree `l-cambiar`: todo corrió en copias propias (`git archive`) dentro de `scratchpad/critica6l/`. No abrí ningún .xlsx.

## Veredicto corto

- **Las 23 hacen lo que dicen.** Corridas por mí: contra 475c08b fallan 15, todas por valor; ninguna por excepción, tiempo, selector ni consola. Los 8 controles pasan.
- **Contra la punta de `proto/l-cambiar` (cff7e5c, con los arreglos de la revisión de v7.55) da lo mismo.** Lo único distinto: en l14, la clave del paso 5 deja de pasar sin mirar nada. La fila ya existe, dice «Faltan de anotar cuota ₡4,000» y falla por valor, que es lo correcto.
- **No alcanzan para atrapar implementaciones equivocadas en tres grupos (11, 5 y D2) y en una parte de D7.** Armé 8 mutantes, cada uno una forma de hacerlo mal que un constructor podría escribir. Los 8 pasan todas las pruebas de su grupo. Propongo 8 casos (c01–c08), escritos desde el spec: 3 fallan con 475c08b por valor, 5 son controles que pasan, y los 8 pasan con el parche de verificación. Cada uno atrapa su mutante (sección 3).
- **Una duda del spec bloquea a medias el arreglo 11** (sección 4, D-1). Hay que preguntarla antes de construir, no después.

## 1. Corrida propia: ¿cada caso falla por el valor que busca?

Corrí `CHROME=… python listatest.py <app>` dos veces: con 475c08b (`critica6l/corrida1.json`) y con cff7e5c (`critica6l/corrida-cff.json`).

| Caso | 475c08b | Lo que leyó (valor) | cff7e5c |
|---|---|---|---|
| l01 | falla por valor | filas «toca pagar el 31» (tarjeta, préstamo y la compra a cuotas) y las tres hojas «Día que toca pagar 31». Hoy y la lista del mes ya dicen 30 | igual |
| l02 | falla por valor | EN «due on the 31st»; febrero: filas 31/30 y hojas 31/30 («Cuánto va a cada deuda» y Hoy ya dicen 28) | igual |
| l03 | pasa (control) | campo 31, «Día de pago 31», hoja chica 31, diciembre «toca pagar el 31» | pasa |
| l04 | falla por valor | «₡520,000 en total. Nada más que hacer hasta que te paguen el 24.» (ES y EN) | igual |
| l05 | pasa (control) | frase completa con «…el 30.» | pasa |
| l06 | falla por valor | paso 4 «Es la más pequeña y también la que cobra más intereses.» (y EN); Deudas `cmp_equal`; «Primero Tarjeta Popular, la más cara (36.48% al año): la que cobra más intereses…» | igual |
| l07 | falla por valor | las mismas dos frases | igual |
| l08 | falla por valor | `cmp_equal` y «Primero Faltan de anotar, la más cara (20% al año)…» | igual |
| l09 | pasa (control) | | pasa |
| l10 | falla por valor | «Tu primer sticker llega con tu primer pago.» / «Your first sticker arrives…» | igual |
| l11 | pasa (control) | | pasa |
| l12 | falla por valor | «cuota ₡150,000 · 20% · toca pagar el 15», «Tu cuota», «Tu cuota es ₡150,000 al mes.», «₡20,000 más que tu cuota» | igual |
| l13 | falla por valor | lo mismo en inglés («installment…») | igual |
| l14 | falla por valor | «cuota ₡4,000 · 20%…» y «cuota ₡4,000 + ₡11,000…»; el paso 5 todavía sin fila (`info_paso5_fila_faltan` = null) | ídem, **más** `ok_paso5_fila_faltan_sin_palabra` falsa: la fila dice «Faltan de anotar cuota ₡4,000» |
| l15 | pasa (control) | | pasa |
| l16 | falla por valor | «0 h ₡0» con la línea de compras a cuotas; con el préstamo al 0 %, «23 h ₡100,000» | igual |
| l17 | pasa (control) | | pasa |
| l18 | falla por valor | el formulario siguiente vuelve a «Tarjeta» | igual |
| l19 | falla por valor | ídem en Deudas | igual |
| l20 | pasa (control) | | pasa |
| l21 | falla por valor | píldora en [526, 570] a los 7,6 s, y vuelve al subir, con el tema y con el tamaño | igual |
| l22 | pasa (control) | se esconde al bajar y vuelve al subir (0,7 s) | pasa |
| l23 | falla por valor | píldora 510–554 sobre los renglones 506–525 y 531–550 del aviso | igual |

Coincide con `contra-475c08b.txt`. Los ganchos de los que dependen (`header [data-action=theme]`, la fila «Día de pago» de Ajustes 16a, `#planCard`, `.wz-row` del paso 5) siguen existiendo en cff7e5c.

## 2. ¿Cada aserción dice lo que dice el spec, ni más ni menos?

Citas de 6l S salvo que diga otra cosa.

**2 · día 31** («En un mes de 30, una deuda del 31 dice 30 en toda la app. Donde se escribe el día (el campo y la fila «Día de pago» de Ajustes) se ve el dato, 31 (P9, espera).»)
- l01, l02 y l03 dicen exactamente eso. El regex de l01 deja fuera montos, años («2031») y «31 de octubre». Lo verifiqué con las capturas de texto.
- **Más que el spec, sin daño:** l01 exige también que el día de pago de la persona (31) diga 30 fuera de Ajustes. Se apoya en que el spec nombra «Día de pago» como el único lugar con 31, y 475c08b ya lo hace.
- **Menos:** el campo del día en el paso 1 de Armá tu plan (editar una deuda anotada; `wizFill` pone `d.due`) no se prueba. Es «donde se escribe el día» igual que el de Deudas. Es poco riesgo.

**5 · «Nada más que hacer»** («si alguna deuda **vence** el mes que viene antes del día de pago, la tarjeta dice solo «Todo lo de este mes está pagado». No sale «Nada más que hacer…» ni el total»)
- l04 exige `cuerpo == título` y deja libres la puerta y el rótulo: es exactamente «dice solo».
- l05 cubre «antes del día de pago» con el día de pago en el mismo mes.
- **Menos:** «vence» no se prueba contra deudas que ya no vencen (₡0, compra a cuotas terminada). Ver c04.

**11** («Cuando lo de arriba no es claro, no se dice «la que cobra más intereses». Pasa cuando **otra deuda tiene la misma tasa máxima** o cuando **esa tasa** es supuesta…»)
- l06 a l09 citan bien las tres frases de reemplazo.
- **Menos (importante):**
  - El primer disparador («la misma tasa máxima») nunca se prueba solo. l06 es empate **y** «No la sé» a la vez, así que una versión que solo mira la tasa supuesta pasa las 23. Lo comprobé: con tasas dadas 24 % y 24 %, 475c08b dice «Es la más pequeña y también la que cobra más intereses.». Ver c01.
  - «esa tasa» es la de arriba. Ningún control tiene una tasa supuesta que **no** esté arriba. Ver c03.
  - La variante con compras a cuotas (`cmp_equal_cuo`, `wz4_why_first_cuo`) no se prueba. Hoy dice «sin contar las compras a cuotas, la más pequeña también es la más cara». Ver c02.

**4 · la frase** («Se quita «Tu primer sticker llega con tu primer pago»»)
- l10 y l11 dicen eso. La frase solo sale con 0 ganados (`k.got?'':…`), así que no falta otro estado.

**1 · filas** (filas «₡150,000 al mes · 20% · toca pagar el 15»; «Tu plan y «Cambiar mi pago» usan el plural»; «Con lo de más, la fila dice «₡20,000 + ₡5,000», sin palabra»; tipo y póliza no cambian; K-5 dice «Tu cuota»)
- l12 a l15 lo cubren entero.
- Barrí Hoy, la lista del mes, «Hasta que te paguen», Deudas, «Debés en total», ¿Y si…?, «¿Por qué este orden?», «Cambiar mi pago», Tu plata y Progreso buscando «cuota/mínimo». Lo hice con solo «Todas mis deudas» y con «Faltan de anotar» + Tarjeta. En 475c08b solo aparece donde las pruebas ya miran (`sondas/s5.py`).
- El paso 2 o el 5 de Armá tu plan con solo la deuda de la bienvenida no se alcanzan: el paso 1 pide «Anotá al menos una deuda».
- Con una sola deuda no hay fila de «Cuánto va a cada deuda», así que el «₡20,000 + ₡5,000» solo existe con dos o más. l14 lo cubre.

**D9** («Sin deudas con intereses, las horas de Hoy cuentan las compras a cuotas.»)
- l16 (a) es el caso de Wilmer.
- (b) y (c) son lectura literal de «con intereses»: una tarjeta en ₡0 y un préstamo al 0 % no cobran intereses. Coincide con plan-final (`hot=…balance>.005&&d.apr>0`).
- Lo marco como lectura, no como error. Si Wilmer entiende «con intereses» como «que no es compra a cuotas», (c) pide de más. Ver D-3.

**D7** («Después de guardar una compra a cuotas, **la siguiente** ya viene como compra a cuotas. Después de otro tipo, no cambia.»)
- l18 a l20 dicen eso.
- **Menos:** «la siguiente» es la deuda nueva, no el formulario de una deuda que ya existe. Nadie prueba que «Cambiar» de una tarjeta siga trayendo «Tarjeta» después de guardar una compra. Ver c05.

**D2** («se va sola a los 6,5 s y no vuelve en **esa** pantalla. Antes de eso, bajar la esconde y subir la trae… No tapa los avisos de error.»)
- l21, l22 y l23 lo dicen.
- **Menos:**
  - l23 pasa sin mirar nada si la píldora no sale. Ningún control obliga a que siga saliendo en la bienvenida (6l A F2). Ver c06.
  - l21 da la píldora por ida si su opacidad es < 0,05, aunque siga ahí y se pueda tocar. Ver c07.
  - «esa pantalla» implica que el reloj de una pantalla no apaga la píldora de otra. l21 cambia de pantalla después de que sonó el reloj de Deudas, no antes. Ver c08.
- **Más:** l22 `ok_antes_de_6_5s` es un chequeo de la propia prueba (que la máquina fue rápida), no del spec. Como clave `ok_`, una máquina lenta hace fallar un control. Debería ser condición de «no concluyente» o `info_`.

## 3. Implementaciones equivocadas: ¿las atrapan?

Dos o más por grupo. «Mutante» = la implementé sobre la copia con el parche de verificación del autor (`critica6l/mut/hacer.py`) y corrí las pruebas del grupo y mi caso propuesto (`critica6l/mutantes.json`).

| Grupo | Implementación equivocada | ¿La atrapan las 23? | Quién la atrapa |
|---|---|---|---|
| 2 | Solo las filas, no la hoja ni «Tus cuotas» | sí (l01) | |
| 2 | `Math.min(d.due,30)` / acotar también el campo o Ajustes | sí (l02 febrero / l03) | |
| 5 | Quita «Nada más…» pero deja el total | sí (l04) | |
| 5 | Compara solo el número del día (5 < 30) | sí (l05) | |
| 5 | **Mira el día de todas las deudas, también las en ₡0 o terminadas** (`m5_cuenta_las_en_cero`) | **no**: l04 y l05 pasan | c04 |
| 11 | Siempre «Da casi igual» / siempre la línea de la pequeña | sí (l09) | |
| 11 | Solo en el paso 4, no en Deudas | sí (l06–l08) | |
| 11 | **Solo la tasa supuesta, sin empates de tasas dadas** (`m11a_solo_supuesta`) | **no**: l06–l09 pasan | c01 |
| 11 | **Cualquier tasa supuesta, esté arriba o no** (`m11b_cualquier_supuesta`) | **no** | c03 |
| 11 | **Sin la variante de compras a cuotas** (`m11c_sin_cuotas`) | **no** | c02 |
| 4 | Quita solo el español | sí (l10 EN) | |
| 4 | Quita la tarjeta o las dos cajitas | sí (l11) | |
| 1 | Detecta por el nombre «Todas mis deudas» | sí (l13 EN, l14 «Faltan de anotar») | |
| 1 | Cambia todos los préstamos / no vuelve a «cuota» con K-5 | sí (l15) | |
| D9 | Cuenta las cuotas solo si todas las deudas son compras a cuotas | sí (l16 b y c) | |
| D9 | Cuenta siempre / deja la línea «no entran en estas horas» | sí (l17 / l16) | |
| D7 | Recuerda cualquier tipo / solo en Armá tu plan | sí (l20 / l19) | |
| D7 | **Pone el último tipo en todo formulario, también «Cambiar» de una deuda que ya existe** (`m7_tipo_en_todo_formulario`) | **no**: l18–l20 pasan | c05 |
| D2 | Se va a los 3 s / a los 10 s / vuelve con el tema | sí (l21) | |
| D2 | Se va para siempre al bajar | sí (l22) | |
| D2 | **La vuelve transparente: invisible, pero se sigue tocando** (`mD2a_transparente`) | **no**: l21–l23 pasan | c07 |
| D2 | **Quita la píldora de toda la bienvenida** (`mD2b_sin_pildora_en_bienvenida`) | **no**: l23 pasa sin mirar | c06 |
| D2 | **Un solo reloj para todas las pantallas** (el de Deudas apaga la de Progreso) (`mD2c_un_solo_reloj`) | **no** | c08 |

Resultado de los 8 mutantes (46 corridas, `critica6l/mutantes.err`):
- Cada mutante pasa **todas** las pruebas l de su grupo (l04–l05, l06–l09, l18–l20, l21–l23) y falla solo en su caso propuesto, por valor:
  - m11a → c01, en paso 4, Deudas y Tu plan;
  - m11b → c03, en `ok_deudas_la_mas_cara` y `ok_linea_la_mas_cara`;
  - m11c → c02, en Deudas;
  - m5 → c04, en ES y EN;
  - m7 → c05, en el tipo y el saldo;
  - mD2a → c07;
  - mD2b → c06, en ES y EN;
  - mD2c → c08.
- Ningún caso propuesto falla con un mutante que no es el suyo. Cada uno atrapa lo que dice que atrapa y nada más.

## 4. Lo que el spec pide y ninguna prueba cubre (y dudas que no son de las pruebas)

Cubierto por las propuestas: los cinco «no» de la tabla de arriba.

Sin cubrir, y no lo cubro porque el spec no decide (para el orquestador):
- **D-1 · 11 con órdenes distintos y la tasa de arriba supuesta.** La regla general dice «no se dice «la que cobra más intereses»». Con dos deudas (Tarjeta 230,000 al 18 % dado y Otra 1,400,000 en «No la sé») y «La más cara primero», 475c08b dice «Primero Otra, la más cara (36.48% al año): la que cobra más intereses por cada colón que debés.» (`sondas/s1.py`, `dif_aval`).
  - El spec solo da reemplazo cuando los órdenes coinciden. `plan_snow` mentiría, porque «Otra» no es la más pequeña.
  - En v7.56, sin texto nuevo, no hay forma de cumplir la regla ahí.
  - Hay que escribir en 6l S que ese caso «espera» (como T7) o darle texto. Si no, el constructor decide solo.
- **D-2 · «Con 3 o más deudas…» (T7):** ¿cuenta las compras a cuotas? Si las cuenta, el paso 4 de c02 (2 deudas con interés + 1 compra) espera T7. Por eso en c02 el paso 4 va solo como `info_`.
- **D-3 · D9 (c):** el préstamo al 0 % entra en «sin deudas con intereses» por las palabras, pero Wilmer solo vio el caso de las compras a cuotas. Confirmar.
- **D-4 · D2 «esa pantalla»:** ¿salir de Deudas y volver la trae de nuevo? Ni el spec ni las pruebas lo dicen. plan-final usa `cueKey` por pestaña, así que al volver no saldría, pero eso es del plan, no del spec.
- **2:** el campo del día del paso 1 de Armá tu plan al editar (ver 2.).

## 5. Fragilidad

- **Reloj de verdad:** l21 y l22 (y mis c07 y c08).
  - En l21 el margen real es asimétrico. El «se fue a los 7,6 s» no puede fallar por lentitud, porque t0 se toma después de ver la píldora. El «sigue a los 5 s» falla si detectar la píldora tarda más de 1,5 s.
  - En l22, `ok_antes_de_6_5s` hace fallar un control si la máquina va lenta (ver 2.).
  - Corrí las suites de a una para no cargarlas. No probé con la máquina cargada.
- **Esperas fijas:** 150–900 ms después de cada clic (`bienvenida()` 350 ms por paso, `anotar_wiz` 150 ms tras el tipo, tema y tamaño 1,6 s). Si la máquina se atrasa, el resultado sale como «valor», no como «excepción», y el corredor no lo distingue. Es el mismo patrón de la suite vieja; no lo cambiaría ahora, pero hay que saberlo al leer un rojo.
- **Textos que van a cambiar en tandas siguientes:** l05 y l04 («hasta que te paguen», `focus_done_b`) chocan con D3/`SW_NEUTRO` en v7.58. l12 y l15 (hoja «Cuota del mes») no la miran, bien. Hay que avisar que l05 se ajusta en v7.58.
- **D5 (v7.58):** `terminar_wiz` toca el primer `wiz-choose`. Con dos botones, el plan guardado puede cambiar. l06 y l09 tocan el chip de Tu plan después, así que no dependen de eso; l07 tampoco (mira Deudas).
- **10 (v7.57):** `poner()` ya maneja un `<select>`. Bien.
- **Orden:** cada caso abre su servidor y su navegador. Los `import` entre casos (l05←l04, l07←l06, l13←l12…) son solo de datos. No hay dependencia de orden.

## 6. Propuestas (escritas desde el spec; no las escribió el autor ni el constructor)

En `scratchpad/critica6l/propuestas/` (`c01.py`…`c08.py`; usan `_comun.py` de lista6l; `_ruta.py` solo para correrlas fuera del repo). Para el repo, renombrarlas l24–l31.

| Caso | Grupo | Qué | 475c08b | cff7e5c | parche del autor |
|---|---|---|---|---|---|
| c01 | 11 | Empate de tasas dadas 24 %/24 % | **falla por valor** (paso 4, Deudas, Tu plan) | falla por valor | pasa |
| c02 | 11 | «No la sé» + préstamo 14 % + compra a cuotas: Deudas «cuestan casi lo mismo», Tu plan sin «cobra más intereses» (paso 4 solo info, D-2) | **falla por valor** | falla por valor | pasa |
| c03 | 11 · control | Tasa supuesta (Faltan de anotar 20 %) que no está arriba: sigue `cmp_equal` y «la más cara (30% al año)» | pasa | pasa | pasa |
| c04 | 5 · control | Deuda en ₡0 y compra a cuotas terminada con día antes del día de pago: la frase completa sigue (ES y EN) | pasa | pasa | pasa |
| c05 | D7 · control | Después de guardar una compra a cuotas, «Cambiar» de una tarjeta trae «Tarjeta», su saldo y no «cuotas que faltan» | pasa | pasa | pasa |
| c06 | D2 · control | La píldora sigue saliendo en la bienvenida a 320 (ES y EN) | pasa | pasa | pasa |
| c07 | D2 | A los 7,6 s, `elementFromPoint` donde estaba la píldora ya no es la píldora | **falla por valor** | falla por valor | pasa |
| c08 | D2 · control | El reloj de Deudas no apaga la píldora de Progreso (sigue 5 s después de salir allá) | pasa | pasa | pasa |

Alternativa más barata: c07 cabe como una clave más de l21, y c06 como un guardia de l23 («la píldora sale en la primera pantalla de la bienvenida»).

## Cómo llegué aquí

- **Supuse** que la fila v7.56 de la tabla «Cómo se construye» es el alcance, igual que el autor. Para decidir qué pide cada arreglo leí las palabras de 6l S y usé plan-final solo como apoyo; donde el plan agrega algo (por ejemplo, «viva» en 5, `cueKey` en D2) lo marqué como del plan.
- **Pesé más** las implementaciones equivocadas plausibles que las rebuscadas: cada mutante cambia una o dos condiciones del parche del autor, como lo haría un constructor apurado.
- **Dudas:** D-1 a D-4. c03 y c04 son controles «por las palabras»: si Wilmer dice que una tasa supuesta en cualquier deuda vuelve todo dudoso, c03 sobra. c08 depende de leer «esa pantalla» como «el reloj es de cada pantalla».
- **Sesgo:** soy el mismo tipo de modelo que el autor y el constructor. Probé contra el parche del autor, no contra el arreglo real. Que mis 8 casos pasen con ese parche muestra que se pueden cumplir, no que el arreglo de verdad vaya a pasarlos.
- **No comprobado en iPhone:** nada de esto (D2 sobre todo: en Safari los tiempos y la opacidad pueden comportarse distinto).
- **Skills:** ninguno aplicaba (pruebas y una crítica para el orquestador, no una página ni un documento).
