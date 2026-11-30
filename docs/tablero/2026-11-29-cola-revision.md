# Cola de Revisión · 29 nov 2026, 07:30Z (reparto 07:30Z; al día el 29 nov 14:45Z)

**Orden de la cola del Constructor (directora, 09:25Z):** la corrida y su reporte; K104; K168; las tandas 2 y 3; K173; K171; K165.

**K179 y K202 construidas** (30 nov 16:21Z, según el Constructor, punta 38c5c39a). K156, el caché de sw.js, va justo antes de publicar.

Sale de `docs/PENDIENTES.md` (rama claude/tablero). Junté las filas abiertas cuya última «Espera:» nombra a Revisión, y las que dicen «queda abierta hasta el informe de Revisión (regla 9)».

**Total: 33 de 55 abiertas esperan un informe de Revisión.**
- 16 la tienen como lo próximo.
- 16 la tienen después de otro paso.
- 1 tiene el paso que sigue sin aclarar.

Cuenta de la sección A: 28 + 1 = 29. A las 14:37Z la punta de lni42k pasó a 759e9486, y llegaron seis filas construidas: K104, K116, K117, K168, K171 y K173. K163 quedó hecha (e3498074). K119 quedó hecha a las 14:17Z. K165 pasó a la sección B a las 13:15Z: Revisión ya entregó la referencia, y ahora construye el Constructor. A las 12:40Z quedaron hechas K069, K073, K074, K096, K098, K099, K100, K103 y K106, con el informe de Revisión 2 de la tanda 4 sin matemática. K101 pasó a la sección 5. K133 llegó desde la B: solo le falta el informe de cierre. K119 volvió a la A a las 12:27Z: el Constructor ya la midió. A las 10:16Z quedaron hechas K102, K115, K118, K120 y K121, con el informe de Revisión 2 de la Parte D. K116 y K117 pasaron a la sección B. K119 pasó a la sección B. K136 y K168 tienen informe desde las 09:23Z: K168 pasó a la sección B y K136 espera a la directora. K040 quedó hecha a las 09:15Z con el informe de Revisión 2. K105 quedó hecha a las 08:12Z con el informe de Revisión 2. K104 pasó a la sección B: espera un arreglo del Constructor. Un script comprobó que cada id aparece una sola vez y que todos son filas abiertas.

## Quién revisa cada fila

- **Revisión 3 (hilo nuevo, 30 nov 20:55Z, la directora):** K213 (hecha, 21:14Z), K206 (hecha, 21:51Z), K211 (hecha, 21:17Z), P206, P207 y K203 (hecha, 21:33Z), en ese orden y en high. P196 y K175 siguen con Revisión 2. P177 y P205: el Constructor las construye antes de la corrida si nada las frena.

La directora abrió un segundo hilo de Revisión el 29 nov a las 07:21Z: «Revisar lo construido que espera informe» (cmsg_0133ZathTTJuAGqCPyYETvPGBSU6Nn11w573dvAxaTpqhC). Comparte el id con el mensaje de Wil de las 07:21Z porque el hilo se abrió sobre ese mensaje, según la directora. La regla es suya: el hilo nuevo toma las filas construidas que esperan informe, empezando por K104 y K105. La Revisión de siempre se queda con la tanda 3 de K157, K136, K168 y K165.

- **Revisión 2 (hilo nuevo):** desde el 30 nov 15:39Z tiene también K188, para la otra mirada que pide la regla 12 (directora). K116, K171, K173 y K133 quedaron hechas el 30 nov a las 14:29Z. Cola nueva (directora, 14:30Z): P176, P178, K164, P038, K136 y K175, en high. P196 pasó a esperar a Wil (14:50Z). Los 15 pedidos y las 6 votadas quedaron vistos a las 22:37Z. También tiene K179, que espera tarjeta. Antes:
  - K040, K102, K104, K105, K115 a K121 ya tienen informe (08:12Z, 09:15Z y 10:16Z) (según la directora, el «dale tomá la rienda vos» de Wil, 07:22:41Z, es su sí a xhigh para las tres);
  - la tanda 4 de Kimi ya no tiene filas en la A.
- **Revisión de siempre:** desde el 30 nov 15:39Z (directora) toma P199, K200, P206, P207 y K199. El 30 nov a las 15:38Z entregó las 7 (/mnt/project-files/revision/2026-11-30-siete-filas/INFORME.md): P180, K187, P193, K134 y P209 hechas, K190 hecha (es entorno, no la app), K188 a la directora por la regla 12. Antes, desde el 30 nov 13:39Z (directora, tras el barrido de hoy, /mnt/project-files/barrido/2026-11-30.md) revisa las 7 filas de la sección A que no tenían hilo: P180, K190, K187, P193, K188, K134 y P209. K063 quedó medida a las 21:27Z y pasó a la directora. K186 quedó hecha a las 22:44Z; K187 y K188 volvieron al Constructor. Después, la tanda 3 de K157, cuando esté la corrida de cierre del Constructor. K117, K168, K178 y la unión de K165 quedaron confirmadas a las 16:19Z, y K176 a las 17:29Z.
- **Secciones B y C (20, sin contar K157):** espera al Constructor. No tienen hilo de Revisión hasta que el Constructor termine la corrida, según la directora (07:24Z).

Wil, 29 nov 07:21:26Z (1:21 a. m. CR): «si hay que esperar la v8 y está bien que vayamos a ayudarle a revisión». Para K104 y K105 eso quiere decir que no hay un arreglo aparte en beta-prueba: esperan a la v8.

## A. Revisión es lo próximo (16)
- **K228** (construida el 30 nov a las 22:40Z en 5434c1c3, según el Constructor; ahora Revisión 2 con referencia aparte en high) (Wil votó las frases el 30 nov a las 21:36:46Z, «Sí, «de intereses y pólizas»», según la directora; ahora el Constructor construye en high) (30 nov 21:12:03Z, Wil en palabras: «quiero que se arregle antes de la beta y correrlo en high o en medium»): primero el Constructor trae el spec y las frases, Wil las vota, se construye, y después Revisión 2 con referencia aparte en high. Frena la corrida, detrás de K229.
- **K229** (ajuste construido el 30 nov a las 22:40Z en 559464d5, según el Constructor; ahora Revisión 3) (30 nov 21:10:58Z, Wil votó «Agregar la frase antes de la beta», según la directora): el Constructor construye la frase de la planilla; el inglés espera tarjeta. Después Revisión. Frena la corrida. Construida el 30 nov a las 21:23Z (b8f33dcb, según el Constructor); Wil votó las tres tarjetas a las 21:37Z (bienvenida sí, siempre sí, inglés con «paycheck»; según la directora); ahora el Constructor ajusta.
- **K235** (construida el 30 nov a las 22:40Z en 20f66bb4, según el Constructor; ahora Revisión 3) (30 nov 21:52Z, decisión de la directora por K063; revertible por Wil): la cajita «Apartá al mes» de la hoja «Gastos del año», sin prueba. Primero el arreglo del Constructor, después Revisión. Frena.
- **K236** (30 nov 22:40Z, la directora): el hallazgo H1 de Revisión 2, «Terminás todo este mes.» con una fila que no termina la deuda. Posible (a). Revisión 2 lo cierra en su informe, y después la directora arma la tarjeta. Frena.

**Al final de la cola, detrás de todo lo que frena (la directora, 30 nov 20:22Z y 20:51Z):**
- **K226**: t70-c01 y mutantes.py de v770, hechos en fed152d3. La Revisión de siempre, al final. No frena.
- **K223**: correr v782test.py con los logros apagados y comparar, antes de unir la tanda 13. No frena.


**Construidas en la v8 y sin informe:**
- **K230** (30 nov 21:11Z, según el Constructor, bf8201f4): descargaaviso.cjs lee las dos líneas de la caja de P205 (64 de 64). Va con P205. Frena la corrida.
- **P205** (P177 quedó hecha el 30 nov a las 21:38Z, con el informe de la Revisión de siempre) (30 nov 21:07Z; ya construidas en 9027bdda y 321ceefe, según el Constructor y comprobado por Tablero): donar en las dos páginas y la caja de «No se pudo guardar». Las toma la Revisión de siempre antes de lo que no frena. Frenan.
- **K207** (30 nov 20:28Z, según el Constructor, punta ccc89828): «No avisar hasta saber» y owedAll (c0c0de95, 4e295d73, 0a965f6b, ccc89828). Revisión 2, con referencia aparte y en xhigh. Frena la corrida de cierre.
- **K212** (K213 quedó hecha el 30 nov a las 21:14Z, con el informe de Revisión 3) (30 nov 18:43Z, según el Constructor, punta 4c416f78): «¿Ya pagaste?» en columna a 320 (b60be4bf, 25f97dcd; fotos en constructor/2026-11-30-ya-pagaste-320/) y el arnés de v782 (4c416f78) a Revisión 2. K218 quedó hecha (30 nov 20:33Z).
- **K209 y K210** (K206 quedó hecha el 30 nov a las 21:51Z; K211 quedó hecha el 30 nov a las 21:17Z, con el informe de Revisión 3) (30 nov 18:26Z, según el Constructor, punta 71978d7d; solo pruebas): v7702 entra por «Tu mes» 13 de 13 (b9c06d8f); color.py con dcol_t_onb (cb789d84); pago_extra 188 de 203 con 15 VIEJAS por la fila 22 (330e5f57); k5-extra 91 de 91 con tres VIEJAS (71978d7d). Revisión 2, después de K179 manera 1 (directora, 18:27Z).
- **Los 15 pedidos y las 6 votadas:** Revisión 2 las corrió otra vez en ca60c22f a las 22:37Z. Quedaron hechas 13: P130, P144, P149, P155, P159, P170, P173, P175, P183, P186, P198, P200 y P208. P038 espera a la directora, y las 7 con prueba vieja pasaron a la sección B.

- **P196** (30 nov 16:02Z): cuenta196.cjs, matemática, la revisa Revisión 2 en high con el sí de Wil de las 16:02:08Z (según la directora).
- **P206 y P207**: la Revisión de siempre (30 nov 17:33Z) confirmó frases2.cjs y la corrección del spec; faltan los textos, que no revisó (la directora dice quién los revisa) y una frase del spec del borde de ₡0,30 (Constructor). P199, K200, K199 y P210 quedaron hechas (/mnt/project-files/revision/2026-11-30-cinco-filas/INFORME.md).
- **K175** (30 nov 18:14Z, Revisión 2): la matemática va después de K179 manera 1. K136 quedó hecha a las 18:15Z; sus hallazgos pasaron a K209 a K216. P176, P178, K164 y P038 quedaron hechas.

## B. Revisión va después de otro paso (16)


- **K233** (30 nov 21:23Z, según el Constructor): cuatro pruebas Python que leen «No se pudo guardar» salen rojas (sf_semana, revext, logro_una_vez, igual_color). A las 21:28Z, la directora la amplió a la lista entera de pruebas viejas del 29 nov (constructor/2026-11-30-pruebas-viejas.md, 35 filas). Primero el arreglo del Constructor, después Revisión. Frena la corrida.

- **K222** (30 nov 20:20Z, del informe de K179 manera 1): menores para el Constructor (el `to` tras recortar, el título de 6v8.108, la línea 148 del LEEME, conv4 sin mutante). No frena. Primero el Constructor; después Revisión 2.

**Primero la corrida única del constructor contra la punta:**
- K123, K147, K148, K149, K150, K151, K152, K153, K154, K155 y K157 (11). La corrida de cierre la destraban Revisión 2 (K181 y K182, confirmadas a las 18:07Z), Wil (K180 y K179; votadas a las 18:46Z: K180 después de la beta, K179 al Constructor) y la tanda 12 de Kimi (entera a las 23:02Z; falta que Revisión la revise y que el Constructor la una). Ahora espera K179 construida y revisada (17:33Z, según la directora), en ese orden según el Constructor (17:47Z). K180 y K179 pueden traer cambios de matemática.
- La corrida se hizo el 29 nov sobre aa4b3ba8, no sobre la punta nueva 759e9486: Python 88 de 169, Node 92 de 118, galería 2698 vistas con 0 fallas (/mnt/project-files/constructor/2026-11-29-corrida/INFORME.md). No cierra ninguna fila; solo sirve como lista de fallas para clasificar (directora, 14:39Z). La corrida de cierre se hace una sola vez, sobre la punta que ya tenga K165 unida y los arreglos que salgan de clasificar las fallas. La destraba el Constructor.

**Después de la corrida de cierre, antes de Fable:**
- K204 (30 nov 16:43Z, la abre la directora): la galería entera, fotos a 440 px de día y de noche de todas las hojas y estados (salvaguarda 4). La hace el Constructor y el revisor mira la galería entera.

**Después de K198, en la Revisión de siempre:**
- K217 (30 nov 18:25Z): los tres huecos de la prueba de K188 y el error de la línea 163 del LEEME. K188 quedó hecha.

**Primero un arreglo o una construcción del constructor:**
- P194: el día de la beta.

## C. Sin aclarar (1)
- **K156:** el caché de sw.js. Espera solo al constructor, pero Revisión lo tiene que ver antes de publicar.

## Las 22 que no esperan a Revisión

- **Esperan a Wil:** P212 y P190. K229 (21:10:58Z) y K228 (21:12:03Z) pasaron al Constructor con el voto de Wil. K191, K192, K196 y K197 pasaron a después de la beta (30 nov 20:52:08Z, «Sí, quedan como están», según la directora). K076, K078, K101, K160, K162, K166, K174, K177, K189, K194, K195 y K201 pasaron a después de la beta (30 nov 20:19:03Z, «Apruebo menos esas cuatro», según la directora). K169 pasó a después de la beta (08:16:28Z). K172 pasó a después de la beta (18:46:10Z). K180 pasó a después de la beta (18:46:34Z). K185 quedó hecha con el voto de Wil (18:46:38Z). P217, la pasada de Marco al inglés, pasó a después de la beta (07:59:57Z).
- **Esperan a Diseño o a Fable:** K165 (unida y confirmada por Revisión a las 16:19Z; falta Fable), K139, P133, P134, P137 y P169.
- **Esperan al hilo de Kimi:** K224 (hallazgos chicos de la tanda 13; A6 y A7 a la tanda siguiente), K063 (ya no frena: Wil votó «No espera» a las 20:19:16Z; la tanda 13 entra en la versión siguiente a la beta), K205 (solo «¿Pagaste todo?» y las paradas del principio), K214, K215 y K216 (tanda siguiente a la 13).
- **Esperan al constructor o a App, sin pasar por Revisión:** K234 (detalles de P177; después de la corrida), K232 (huecos de prueba de K211; después de la corrida), K231 (cuatro detalles de K213; después de la corrida), K225 (v7602, 53 px contra 48; decide el Constructor), K184 (sonda49, con P187; espera que se encienda el respaldo) (K167 pasó a Revisión a las 16:45Z). K077 y K193 quedaron hechas a las 23:07Z.
- **Coordinación o fuera de la app:** P191, P188 y P216 (barrido, el rápido contra el intermedio). P214 y P215 quedaron hechas a las 07:44Z y 07:47Z. P213, el barrido, quedó hecha a las 07:29Z.
