# Cierre de la beta · decisiones y plan

Lunes 9 nov 2026, 7:45 p. m. en Costa Rica (01:45Z del 10 nov). Sexta versión, después de cinco revisiones independientes, de poner el documento al día con el tablero y de una sexta revisión de esos cambios. Las horas con «Z» son UTC: Costa Rica va 6 horas atrás. Fuente: `origin/claude/tablero:docs/PENDIENTES.md` (67109d66, 24 filas abiertas; las versiones anteriores de este documento se hicieron sobre 64e7d104, con 25) y `beta-prueba` (86723f82, v7.112), con su spec. Cada fila, salvo K070 y el hallazgo de los meses, tiene un informe en `analisis/` y una verificación de otro agente en `verificacion/`. Donde el verificador corrigió al informe, vale el verificador.

La v7.112 ya está en `beta-prueba` (la directora lo avisó el lunes 9 nov a las 4:10 p. m. de Costa Rica, 22:10Z). Wil avisó el lunes a las 6:54 p. m. (00:54:23Z del 10 nov) que ya la probó en su iPhone: «Bueno, ya por lo menos probé la 7.112 y funciona bien en el iPhone. Se comporta como yo espero, entonces pues vamos bien.» Este hilo no escribió nada en el repo. Todo lo que este documento decide **falta hacerlo**.

**Cuenta:** de las 24 filas abiertas, 8 las decido yo, 3 las preparo y piden algo de Wil, y 13 esperan su respuesta. P107 (el teclado) cerró el lunes con la palabra de Wil y ya no cuenta.

## 1. Las 24 filas abiertas (y P107, que cerró)

«Yo» = decidido acá, sin Wil: no cambia una cuenta, no agrega texto y no cambia algo que él aprobó. «Yo prepara, Wil…» = el trabajo es mío y una parte solo la puede hacer él. «Wil» = espera su respuesta o su palabra.

| Fila | Decisión | Razón | Quién |
|---|---|---|---|
| P118 | **L** (recomendada): desde el 16 la cajita «Esta quincena» muestra «Lo que te queda». Del 1 al 15 no cambia. Sin texto nuevo. | Ahora dice «−₡50,000 te falta» con ₡200,000 en «Lo que te queda». L cambia, solo desde el 16, la regla que Wil eligió el 3 nov («A · Arrastra lo que faltó», 6an.4). Con L la cajita repite «Lo que te queda» y deja de calzar con la caja «Del 16 al fin de mes» de su hoja (con quincenas iguales: ₡200,000 contra ₡50,000). El spec que hay que tocar incluye 6an.5 punto 2, 6an.3 y 6an.4 puntos 1 y 3. M además cambia N6 (spec l.3050). | Wil (tanda 1) |
| K001 | Cerrar con prueba: alquiler el 30 (caja 1 + caja 2 = ₡250,000, sin «no alcanza»); alquiler el 3, día 10 (cajita ₡175,000). | Wil la decidió el 1 nov, 00:17:46Z: «Sí, que sumen siempre igual» (spec 6ad.2). La nota del tablero está vieja. | Yo |
| K040 | La cuenta se queda como está y recibe una prueba (pago el 31 oct; relojes 31 oct, 2, 20 y 30 nov). La fila no cierra: falta el rótulo. | La cuenta sigue la regla escrita. El 20 nov «Tu mes» dice «Pagadas este mes ✓» y la hoja dice «31 de octubre». El rótulo es texto: lo decide Wil. | Wil (el rótulo, tanda 3). La prueba, yo. |
| K063 | No cierra todavía. El inventario existe (79 cifras, 6 nov). Falta la tanda 2 de pruebas rojas viejas, la segunda vuelta de la lista completa y que Revisión lo compruebe. Todo fijado al commit congelado y con las dos letras. | La garantía pide prueba para cada cifra. Dos piezas esperan a Wil: el porcentaje (abajo) y la semana. | Wil (dos piezas). El método, yo. |
| K063 · «Cuánto del camino llevás» | Recomendada: redondear hacia abajo, como cada deuda en Deudas. «100%» solo con todo pagado. Aplica en Progreso, en su hoja y en la cajita «Cuánto del camino llevás» de Hoy, que sale cuando ninguna deuda pendiente tiene fecha de salida (el pago no cubre los intereses) o no hay deudas. Un solo lugar común (`wayPct()`); hoy hay tres redondeos (`hoyFirst`, Progreso y `shWay`). Prueba con cinco casos: ₡1,000, 0,5 %, ₡0.004, ₡0.006 y el de la derecha. | Pagaste ₡300,000 de ₡301,000: Progreso dice «100%» y esa deuda, en Deudas, dice «99% pagado». «Hacia abajo» cambia cualquier porcentaje, no solo el 100. Caso: deuda de ₡5,190,000 al 36 %, mínimo ₡100,000, pago extra ₡190,000 (3,66 %). Hoy: Hoy, Progreso y la hoja dicen «4%» y Deudas «3%». Con la regla nueva, todos «3%». | Wil (tanda 1) |
| K063 · semana | Semana de lunes a domingo. | El número de semanas cambia según el día en que se mira. | Wil (tanda 2) |
| P005 | «Este mes bajaste {n} h» no está construida. Falta decidir dónde va, cómo se cuenta {n} y el inglés. Propuesta de regla: {n} = suma de las «Horas a casa» de los pagos anotados este mes. | En la página «Progreso: 4 preguntas» quedó guardada la **A** («Sí. Sale solo cuando ese mes bajó algo, así nunca dice «0 h».») a «¿Ponemos «Este mes bajaste 21 h» debajo del tarrito?», el 30 oct, 01:08:38Z (29 oct, 7:08 p. m. en Costa Rica). La página no guarda quién tocó. El spec (l.3924) llama «solo ilustración» al «22 h» de una foto de la maqueta: es nota de App, no regla ni palabra de Wil. Los textos aprobados a las 04:30:04Z no la traen. Progreso cambió el 6 nov (Y2, 6cb.2): el tarrito por niveles ya no se ve ahí. La cifra es una regla de cálculo nueva. | Wil (tanda 2: lugar, regla e inglés) |
| P006 | «¿Ya pagaste?»: recomendada, justo después de la beta. | Wil decidió cómo funciona el 27 oct, 09:03Z. No tiene código. Es grande y no cabe en la semana. Es fila abierta: mientras siga así, la puerta de la beta no abre. Pasarla a «después» pide la palabra de Wil. | Wil (tanda 1) |
| P007 | Color de cada deuda: recomendada, justo después de la beta. El diseño (D, H, E o G; para todos o solo PRO) es otra pregunta. | Wil dijo «Las dos» el 28 oct, 06:16:05Z (deudas y grupos). Los grupos ya tienen color; las deudas no. Toca cuatro pantallas y pide otra revisión. Wil no ha elegido el diseño. Es fila abierta, igual que la anterior. | Wil (tanda 1 el cuándo; el diseño aparte) |
| P010 | Releer el plan de pruebas con personas contra la v7.112. Releer las preguntas abiertas de la bienvenida (VIVA-17, spec l.4429–4435, del 20 oct) contra la v7.112 y llevarle a Wil las que sigan abiertas. | Lo demás de la fila ya está en `beta-prueba`. «Contanos» por WhatsApp desde la app instalada ya lo probó Wil («Sip y todo 10/10», lunes 7:11 p. m., 01:11:59Z del 10 nov): no se le pregunta más. VIVA-17 pide cosas que solo se ven en su teléfono (bienvenida instalada, medida de la pantalla, tamaño de los yigüirros, color nuevo `--calle`). La fila pide también su ensayo como persona nueva. El tablero nombra además la `beta` con sus finanzas reales: va con la fecha de la beta (K028, tanda 5). | Yo preparo. Wil: VIVA-17 (tanda 4) y su ensayo (sábado 14). |
| P119 | Las dos preguntas de nombre de la encuesta. | Es texto nuevo. Pide versión nueva (la encuesta va en el caché). | Wil (tanda 2 o 4) |
| P112 | Agregar a la narrativa las frases de Wil, textuales. | Son sus palabras; no es texto de la app. No bloquea. | Yo |
| P045 | La hoja de un gasto anotado, como «Súper» (PRO), va a quedar como era en la v7.100: el monto grande y la fecha, sin cajita. Primero las tres líneas del spec que dicen «cajita» (6ba.3 fila 7, 6ba.8 y 6ba.9 c), después el código. Prueba: el HTML de la hoja igual al de la v7.100 (`big pf-big` y `pf-date`), cero cajitas, sin desborde a 320 y 390, español e inglés, día y noche. La escribe otro agente. `v7101test.py` (l.779–786) hoy exige la cajita: cambia junto con el spec. | **Es un cambio que se ve.** Wil, 5 nov 06:47:34Z: «Super se puede cambiar todo bien sin cajita me gusta como queda». Diseño le contestó «Súper lo leí como antes, sin cajita» (06:51:56Z y 07:04:50Z) y Wil dijo «ok se ve perfecto…» (07:16:17Z). Supuesto: la frase habla de la hoja de un gasto. Se le cuenta a Wil con sus palabras; si la lectura está mal, se devuelve. El tablero (P104) dejó abierta la duda «antes o después» de las 07:04Z; por eso va el aviso a Wil. P034: App confirma los estados de la galería («No alcanza», sin datos, error) con datos de prueba el miércoles 11, con la v7.113. | Yo (con aviso a Wil) |
| P104 | Las cuatro hojas de 6ba.4 se quedan como están. | Wil paró ese paso y pidió «menos AI». Las cuatro piden texto nuevo. | Wil (tanda 4) |
| P038 | Una sola pregunta, con la foto `pago-iban.png`. Propuesta: sin tope de dígitos; vacío o ₡0 muestra el error que ya existe; 20 dígitos o más se rechaza con la frase nueva «No entendí ese monto.». | Un tope cortaría un IBAN pegado y pondría una deuda en cero. Cambia lo que se ve y agrega una frase. | Wil (tanda 3) |
| K023 | Versión corta de `yv_paid_grace`. | Ocupa 4 renglones a 320 px. Es texto. | Wil (tanda 3) |
| K004 | «¿Es otro pago?» solo si faltan 2 meses o más. | Cambia la 6t.6 C que Wil aprobó. No bloquea. | Wil (tanda 3) |
| K017 | Cerrar con las pruebas que ya existen: `pruebas/v766/t66-sug.py` (caso 24 A, `centimos_sin_pago`) y `pruebas/v770/t70-c04.py` (`ok_24a`). | Wil la decidió el 20 oct, 18:57:34Z (24 A: la sugerencia del aguinaldo no lleva la fila de una deuda cuando le tocan ₡0). Está construida. El verificador vio fallar `ok_24a` con el código cambiado. La nota del tablero está vieja. | Yo |
| K025 | Cerrar con una prueba de medida (₡12,890,300 a 320, 360, 390 y 440; dos letras). | Es el número de la cajita «Por día». El spec (66-Q10, l.2834) le dejó a Wil dos caminos: dejarlo, o «Por día» sin «unos». Wil eligió «1 A · Sin «unos»» el 20 oct (spec 6q.8, l.3154); está construido desde la v7.70. Desde la v7.64 el número se ajusta solo. La nota del tablero está vieja. Sin la prueba, el cierre es una afirmación. | Yo |
| K067 | (a) Bajar el límite de 10^15 a ₡90,071,992,547,409.92. (b) Sacar `presupuesto.html` de lo publicado. | (a) Arriba de ese número los céntimos ya no son exactos; cambia una regla de monto. (b) Ya estaba decidido (U1). | (a) Wil (tanda 2). (b) Yo |
| K069 | Borrar el código muerto en dos commits, con prueba de «todo igual». Incluye `stkCardHTML` y 7 claves `ach_miss_*` en español y en inglés. | No cambia nada visible. Que nadie usa ese código todavía hay que probarlo con una prueba; hoy sale de leer. | Yo |
| K070 | Buscar la causa del marco corrido 2,98 px (recorrido en Deudas, teléfono acostado). No cambio la prueba. | Es la única roja de la lista completa (149 de 150, según App). Viene del 1 oct. | Yo |
| P107 (cerrada, no cuenta) | Nada. No se le pide grabación ni captura. | El tablero la pasó a «hecho» (a0857f22). Wil, lunes 6:54 p. m. (00:54:48Z del 10 nov): «Esa captura ya quedó bien, ya la probé y todo funcionó bien.» Es su prueba en el iPhone con la v7.112. Sin captura: la confirmación es su palabra. | Cerrada |
| P059 | Revisión adversarial grande: 13 recorridos, lentes y verificador, sobre el commit congelado. Cálculo: cerca de 6 millones de tokens en dos pasadas; no medido (la chica gastó 1,09 millones y unas 2 horas). Si el uso semanal de Wil no alcanza: una pasada (unos 3 millones) o se corre el día. | Wil la pidió «gigante» (4 nov, 06:04:09Z: «revisión gigante adversarial… y de ahí yo doy mi listo»). Solo Chromium: no comprobado en Safari. Solo Wil ve su % semanal. | Yo (Wil confirma su %) |
| K062 | A `main` va el commit congelado más un commit que cambia `BETA` a `false` (spec U4) y quita el `noindex` (las otras dos protecciones se quedan), con el diff de `netlify.toml` revisado, por un PR nuevo que une Wil. | Falta decidir qué enlace usan las 5–8 personas. Con `BETA=false` desaparece «Contanos». | Wil (tanda 5) |
| P124 | El orden sale de las palabras de Wil: beta lista → su otro modelo → digo cuáles sí y cuáles no → se arregla. | El texto para su otro modelo va pegado en el chat. No comprobé cómo ese modelo lee el código (el repo es privado). | Yo preparo, Wil corre |
| P047 | Cierra de última. | La puerta corre justo antes del «listo». | Yo |

K060, K066, P123 y P107 ya están en «hecho» en el tablero.

## 2. Cosas sin fila

| Qué | Decisión | Quién |
|---|---|---|
| Meses para terminar. Para la misma fecha (ago. 2028): Deudas y el paso 5 de Armá tu plan dicen «22 meses» (el paso 2 cuenta igual cuando muestra meses); Progreso dice «1 año y 9 meses»; la hoja «Tus intereses» dice «1 año y 10 meses». | Recomendada: meses de calendario en todo (21). Cambia la regla F2 que Wil aprobó el 14 oct, 20:19Z («N = meses del plan», spec l.1276 y l.1294). El último mes pide una frase nueva. La otra opción, contar pagos (22), cambia la cuenta de Progreso (la regla 6w.3, spec l.3938, la escribió App) y el texto «este mes», que Wil aprobó el 30 oct, 04:30:04Z («Sí, así»): diría «en 1 mes». Ese sí cubre el texto, no la cuenta. | Wil (tanda 1) |
| `netlify/functions/sync.mjs` (la función del respaldo) publicada sin uso | Sacarla de lo publicado mientras `SW_RESPALDO` sea `false`. Primero el spec (U1; su l.1504 no calza con el código de la v7.112; las pruebas 1 y 2 de U1 quedan en pausa). El código queda en el repo. Vuelve con el respaldo, en la versión por contexto de 087c583c y con `bovedatest.mjs`. `cal.mjs` se queda: la app la usa en `/api/cal/`. Razón: el respaldo no va en la beta («lo del respaldo nel», Wil, 14 oct); la función acepta paquetes sin cuenta y sin límite; ninguna prueba la importa. Nadie verificó todavía el retiro. **Esto cambia una línea de U1 (Wilmer, 6 oct):** la l.1519 deja la bóveda «lista para cuando el respaldo vuelva». Es la única excepción a la definición de «Yo» de arriba. Por eso el mensaje se lo dice a Wil y él puede decir que no. No se construye antes de que lo lea. | Yo (con aviso a Wil) |
| `presupuesto.html` publicado | Sacarlo de lo publicado (U1, ya escrito), y anotar el error en el registro. El archivo queda en el repo. | Yo |
| Tres cosas del sitio que no se ven | (1) Que otra página no pueda meter la app en un marco. (2) Que el navegador no adivine tipos de archivo. (3) `noindex` de U1 (prueba 6) en el `netlify.toml` de `beta-prueba`, en commit propio, con `[headers.values]`: que los buscadores no guarden el enlace de prueba. Verlo fallar antes (hoy no hay `x-robots-tag`). El `noindex` no viaja a `main` (spec l.2213). La CSP no entra: la decide Wil. Primero en `beta-prueba`. No comprobado contra Netlify real. | Yo |
| `ESTADO.md` y `CLAUDE.md` viejos | App los pone al día. | Yo |
| Aviso si el teléfono no pudo guardar | Texto nuevo. Propuesta: después de la beta. | Wil (tanda 5) |
| Textos legales con corchetes; «ningún servidor» contra `/api/cal/` | Antes de invitar personas. Entran en la v7.113 si Wil da los datos antes de construirla (miércoles 11). Si llegan después, van en una v7.114 y el cierre se corre. | Wil (tanda 4) |
| Fecha de la beta (K028) | La pone Wil. | Wil (tanda 5) |

El peso de la app no es pregunta: Wil ya dijo «Después de beta» (20 oct, 03:04:09Z).

### Mejoras propuestas (no decididas; se ven en pantalla)

No se construyen sin el sí de Wil. Van después de cerrar las filas. Son 4.

| Qué | Propuesta |
|---|---|
| Fila «A tu ahorro ₡0» en la sugerencia del aguinaldo | Esconderla cuando es ₡0. El spec (6o.2 c) pide tres filas: es un cambio a lo aprobado. |
| Paso 1 de Armá tu plan | Botones fijos abajo. |
| Consejo de «plata extra» con una sola deuda | Esconderlo. |
| «Usé» con ₡0 de ahorro | Esconderlo. |

## 3. Tanda 1 (hoy, 4 tarjetas)

La recomendada es la primera opción de cada tarjeta. Las tarjetas 1 a 3 reemplazan las preguntas del domingo (el diseño del color va en otra tanda). La 4 es un hallazgo nuevo en la v7.112.

1. **Alcance:** «¿Ya pagaste?» y el color de cada deuda, ¿antes o justo después de la beta? Recomendada: las dos después. Las dos son pedidos de Wil ya decididos (27 y 28 oct); solo pregunta el cuándo.
2. **Cajita «Esta quincena»:** L, M, R o dejarlo. Recomendada: L. Es la misma pregunta que la directora le pegó el lunes a la 1:23 p. m. de Costa Rica (19:23Z), con un dato corregido: con L la cajita deja de calzar con su hoja. Con quincenas iguales (₡500,000 y ₡500,000) L también cambia el número: el día 20 la cajita pasa de «₡50,000 te queda» a «₡200,000 te queda» y su hoja sigue en ₡50,000 (el «ahora» se corrió en Chromium; el número de L sale de una cuenta). Costos de L: cambia desde el 16 la regla del 3 nov; repite «Lo que te queda»; ya no calza con su hoja. Las fotos L, M y R son maquetas. En R la frase «la otra quincena lo cubre» reemplaza a «te falta»; la negrita de la maqueta no es parte de la propuesta.
3. **«Cuánto del camino llevás»:** hacia abajo, como cada deuda, o dejarlo. Recomendada: hacia abajo. Vale para Progreso, su hoja y la cajita de Hoy.
4. **Meses para terminar:** calendario (21), pagos (22) o dejarlo. Recomendada: calendario. Antes de construir: el spec lista todas las pantallas que cuentan meses, incluidos el paso 4 de Armá tu plan (`wz4_why_*`, «la ves en cero en {m}») y ¿Y si…?.

### Lectura de las maquetas de la cajita (solo claridad y jerarquía)

Lo primero que se ve en la cajita es el número grande. La frase chica de abajo se lee después.

| Maqueta | Lo que se lee en 2 segundos | Problema |
|---|---|---|
| Ahora | «−₡50,000», y 150 px arriba «Lo que te queda ₡200,000» | Dos números que se contradicen. En la foto de día, el rótulo rojo tapa el final de «Lo básico hasta tu día de pago». |
| L | «₡200,000 te queda», igual que la fila de arriba | Repite un dato. No contradice nada en la pantalla; sí deja de calzar con su hoja. |
| M | «₡80,000 te queda», y arriba «Lo que te queda ₡200,000» | Las mismas palabras, «te queda», con dos números distintos. |
| R | «−₡50,000»; la frase que calma va en letra chica | El número negativo sigue siendo lo primero. «La otra quincena» no dice cuál. |

No medí contraste ni tamaño de toque: las maquetas no cambian esos valores.

### Respuestas de Wil a la tanda 1

| Tarjeta | Respuesta | Cuándo | Qué sigue |
|---|---|---|---|
| 1 · «¿Ya pagaste?» y el color | «Las dos justo después de la beta» (la recomendada) | Lunes 9 nov, 8:20 p. m. en Costa Rica (02:20:08Z del 10 nov), tocando la tarjeta | P006 y P007 pasan a «después» en el tablero, con su palabra. No entran en la v7.113. El diseño del color se pregunta después de la beta. |
| 2 · Cajita «Esta quincena» (P118) | «L · Lo que te queda del mes» (la recomendada) | 8:20 p. m. (02:20:17Z) | Va a la v7.113. Primero el spec (6an.3, 6an.4 puntos 1 y 3, 6an.5 punto 2), después una referencia escrita por otro modelo, la prueba y Revisión. |
| 3 · «Cuánto del camino llevás» (K063) | «Hacia abajo, como cada deuda» (la recomendada) | 8:20 p. m. (02:20:20Z) | Va a la v7.113: un solo `wayPct()` para Progreso, su hoja y la cajita de Hoy. Spec, referencia de otro modelo, prueba con los cinco casos y Revisión. |
| 4 · Meses que faltan | «Meses de calendario en todo» (la recomendada) | 8:20 p. m. (02:20:32Z) | Va a la v7.113. Cambia la regla F2 del 14 oct. Falta la frase del último mes: es texto nuevo y va a Wil en la tanda 2. |

Las cuatro respuestas llegaron tocando las tarjetas, en 24 segundos. Cada tarjeta nombraba la regla aprobada que cambia.


## 4. Tandas siguientes (con fotos, de a 4)

Calculo que quedan entre 14 y 20 preguntas: 4 o 5 tandas más. Pueden ser más: VIVA-17 junta varios puntos y no se releyó. Una sexta tanda no tiene día en el plan.

Las 14 seguras: semana de lunes a domingo · enlace de las personas, «Contanos» y `BETA=false` · lugar, regla e inglés de «Este mes bajaste» · montos raros y «No entendí ese monto.» · «¿Es otro pago?» (K004) · frase corta de `yv_paid_grace` (K023) · las cuatro hojas (P104) · preguntas de nombre de la encuesta · aviso si no se pudo guardar · límite de monto (K067) · rótulo «Pagadas este mes» · textos legales · fecha de la beta · las preguntas de la bienvenida que sigan abiertas (VIVA-17).

Hasta 6 posibles: diseño del color (D, H, E o G; todos o PRO) · frase del último mes, si Wil elige calendario · las 4 mejoras propuestas.

Orden: primero lo que pide texto o código antes del congelado.

| Tanda | Día | Qué |
|---|---|---|
| 2 | Mar 10 | «Este mes bajaste» (lugar, regla, inglés) · límite de monto (K067) · semana · la frase del último mes si Wil elige calendario; si no, la encuesta (P119) |
| 3 | Mar 10 | `yv_paid_grace` (K023) · «¿Es otro pago?» (K004) · montos raros (P038) · rótulo «Pagadas este mes» (K040) |
| 4 | Mié 11, temprano | textos legales · las cuatro hojas (P104) · VIVA-17 · la encuesta (P119), si no entró en la 2 |
| 5 | Mié 11 | enlace de las personas, «Contanos» y `BETA=false` (K062) · fecha de la beta · aviso si no se pudo guardar (propuesta: después de la beta) |
| Posible | Después de la beta | las 4 mejoras, en una tanda propia · diseño del color (si Wil elige el color antes de la beta, se pregunta el martes 10, en tarjeta aparte) |

**Regla:** si una respuesta de la tanda 4 o 5 pide código y llega después de construir la v7.113, va en una v7.114. El congelado y la revisión grande se corren un día y el cierre pasa a la otra semana.

## 5. Plan de la semana

Cada día depende de lo que dice la columna de la derecha.

| Día | Qué | Depende de |
|---|---|---|
| Lun 9 | La v7.112 ya está en `beta-prueba` y Wil ya la probó en su iPhone. Wil contesta la tanda 1. | Wil. |
| Mar 10 | Spec de la v7.113. Pruebas nuevas escritas por otro modelo. Tandas 2 y 3 con fotos. | Las respuestas de la tanda 1. Que la directora diga quién escribe en cada rama. |
| Mié 11 | Spec de lo que Wil contestó en las tandas 2 a 4, antes del código. Tandas 4 y 5. v7.113 construida. Revisión de la matemática. Lista completa «X de Y». Sube a `beta-prueba`. | Las respuestas de las tandas 2, 3 y 4. |
| Jue 12 | Commit congelado. Revisión adversarial grande. Arreglos. | Lo anterior. El % semanal de Wil. |
| Vie 13 | «Beta lista». Wil corre su otro modelo. Digo cuáles hallazgos sí y cuáles no. Arreglos. | El tiempo de Wil. Que las revisiones no pidan otra versión. |
| Sáb 14 | Ensayo de Wil como persona nueva (P010), en su iPhone. | Wil. |
| Dom 15 | «Listo» de Wil. PR nuevo a `main`, que une Wil. Puerta ABIERTA. | El enlace de las personas (K062), `BETA=false`, quitar el `noindex` y los textos legales. |

## 6. Riesgos

- La semana es justa. La v7.113 no está construida. No se puede prometer el domingo 15.
- Lo que mueve el plan: las respuestas de Wil (5 o 6 tandas en total), sus pruebas en el iPhone y que las revisiones del jueves y del viernes no pidan otra versión.
- «¿Ya pagaste?» no cabe. Si entra, la beta no cierra el domingo.
- Si Wil no contesta una tanda el mismo día, el plan se corre un día por cada día de espera.
- `main` nunca corrió las funciones de Netlify. La primera vez es en producción.
- Los textos legales tienen corchetes sin llenar.

## 7. Lo que no comprobé

- Safari, modo noche e inglés leído por una persona. En iPhone solo existe la prueba de Wil del lunes con la v7.112; este hilo no tiene iPhone, y esa prueba no cubre lo que cambie en la v7.113.
- Netlify real: las tres cosas del sitio y el retiro de la función salen de leer `netlify.toml` y el spec.
- «149 de 150 pruebas» de la v7.112 lo dice App. Este hilo no corrió la lista completa.
- Los mensajes del chat principal del lunes 9 nov (15:38Z a 22:39Z; de 9:38 a. m. a 4:39 p. m. en Costa Rica) los leyeron dos agentes, no yo: mi lectura del chat solo devuelve los mensajes más viejos. Los tres mensajes de Wil sobre su prueba (6:54 p. m. y 7:11 p. m. del lunes) y la pregunta de la directora de las 6:57 p. m. sí los leí yo, por su id. Según los dos agentes: la lista del domingo (los 4 temas, sin opciones) le llegó a Wil el 9 nov, 15:38Z, y la pregunta 1 (quincena) con opciones a las 19:23Z; no la ha contestado. Las otras tres no se le pegaron con opciones en el chat principal.
- Quién tocó la A de «Este mes bajaste» en la página de Progreso: la página no guarda el autor.
- VIVA-17 es del 20 oct. Falta releerla contra la v7.112 antes de preguntar.
- Los números de L y M salen de una cuenta, no de la app construida. Las fotos L, M y R son maquetas. Las cifras de las tarjetas 2, 3 y 4 («ahora») sí se reprodujeron en Chromium con la v7.112.
- Con calendario, el último mes diría «unos 0 meses» en Deudas y «en 0 meses» en el paso 5 (corrido en Chromium); «unos 1 meses» no sale.
- Los días extra de la tarjeta 1 y los tokens de la revisión grande son un cálculo, no una medida.
