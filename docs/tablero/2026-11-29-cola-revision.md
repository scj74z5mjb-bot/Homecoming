# Cola de Revisión · 29 nov 2026, 07:30Z (reparto 07:30Z; al día el 29 nov 14:45Z)

**Orden de la cola del Constructor (directora, 09:25Z):** la corrida y su reporte; K104; K168; las tandas 2 y 3; K173; K171; K165.

**K179 y K202 construidas** (30 nov 16:21Z, según el Constructor, punta 38c5c39a). K156, el caché de sw.js, va justo antes de publicar.

Sale de `docs/PENDIENTES.md` (rama claude/tablero). Junté las filas abiertas cuya última «Espera:» nombra a Revisión, y las que dicen «queda abierta hasta el informe de Revisión (regla 9)».

**Total: 37 de 67 abiertas esperan un informe de Revisión.**
- 18 la tienen como lo próximo.
- 17 la tienen después de otro paso.
- 2 tienen el paso que sigue sin aclarar.

Cuenta de la sección A: 28 + 1 = 29. A las 14:37Z la punta de lni42k pasó a 759e9486, y llegaron seis filas construidas: K104, K116, K117, K168, K171 y K173. K163 quedó hecha (e3498074). K119 quedó hecha a las 14:17Z. K165 pasó a la sección B a las 13:15Z: Revisión ya entregó la referencia, y ahora construye el Constructor. A las 12:40Z quedaron hechas K069, K073, K074, K096, K098, K099, K100, K103 y K106, con el informe de Revisión 2 de la tanda 4 sin matemática. K101 pasó a la sección 5. K133 llegó desde la B: solo le falta el informe de cierre. K119 volvió a la A a las 12:27Z: el Constructor ya la midió. A las 10:16Z quedaron hechas K102, K115, K118, K120 y K121, con el informe de Revisión 2 de la Parte D. K116 y K117 pasaron a la sección B. K119 pasó a la sección B. K136 y K168 tienen informe desde las 09:23Z: K168 pasó a la sección B y K136 espera a la directora. K040 quedó hecha a las 09:15Z con el informe de Revisión 2. K105 quedó hecha a las 08:12Z con el informe de Revisión 2. K104 pasó a la sección B: espera un arreglo del Constructor. Un script comprobó que cada id aparece una sola vez y que todos son filas abiertas.

## Quién revisa cada fila

La directora abrió un segundo hilo de Revisión el 29 nov a las 07:21Z: «Revisar lo construido que espera informe» (cmsg_0133ZathTTJuAGqCPyYETvPGBSU6Nn11w573dvAxaTpqhC). Comparte el id con el mensaje de Wil de las 07:21Z porque el hilo se abrió sobre ese mensaje, según la directora. La regla es suya: el hilo nuevo toma las filas construidas que esperan informe, empezando por K104 y K105. La Revisión de siempre se queda con la tanda 3 de K157, K136, K168 y K165.

- **Revisión 2 (hilo nuevo):** desde el 30 nov 15:39Z tiene también K188, para la otra mirada que pide la regla 12 (directora). K116, K171, K173 y K133 quedaron hechas el 30 nov a las 14:29Z. Cola nueva (directora, 14:30Z): P176, P178, K164, P038, K136 y K175, en high. P196 pasó a esperar a Wil (14:50Z). Los 15 pedidos y las 6 votadas quedaron vistos a las 22:37Z. También tiene K179, que espera tarjeta. Antes:
  - K040, K102, K104, K105, K115 a K121 ya tienen informe (08:12Z, 09:15Z y 10:16Z) (según la directora, el «dale tomá la rienda vos» de Wil, 07:22:41Z, es su sí a xhigh para las tres);
  - la tanda 4 de Kimi ya no tiene filas en la A.
- **Revisión de siempre:** desde el 30 nov 15:39Z (directora) toma P199, K200, P206, P207 y K199. El 30 nov a las 15:38Z entregó las 7 (/mnt/project-files/revision/2026-11-30-siete-filas/INFORME.md): P180, K187, P193, K134 y P209 hechas, K190 hecha (es entorno, no la app), K188 a la directora por la regla 12. Antes, desde el 30 nov 13:39Z (directora, tras el barrido de hoy, /mnt/project-files/barrido/2026-11-30.md) revisa las 7 filas de la sección A que no tenían hilo: P180, K190, K187, P193, K188, K134 y P209. K063 quedó medida a las 21:27Z y pasó a la directora. K186 quedó hecha a las 22:44Z; K187 y K188 volvieron al Constructor. Después, la tanda 3 de K157, cuando esté la corrida de cierre del Constructor. K117, K168, K178 y la unión de K165 quedaron confirmadas a las 16:19Z, y K176 a las 17:29Z.
- **Secciones B y C (20, sin contar K157):** espera al Constructor. No tienen hilo de Revisión hasta que el Constructor termine la corrida, según la directora (07:24Z).

Wil, 29 nov 07:21:26Z (1:21 a. m. CR): «si hay que esperar la v8 y está bien que vayamos a ayudarle a revisión». Para K104 y K105 eso quiere decir que no hay un arreglo aparte en beta-prueba: esperan a la v8.

## A. Revisión es lo próximo (18)

**Construidas en la v8 y sin informe:**
- **P210** (30 nov 16:45Z, la Revisión de siempre): falta un informe escrito de «Aviso hasta contestar» (857b40c3); lo cierra en el informe de las cinco filas, junto con P199.
- **Los 15 pedidos y las 6 votadas:** Revisión 2 las corrió otra vez en ca60c22f a las 22:37Z. Quedaron hechas 13: P130, P144, P149, P155, P159, P170, P173, P175, P183, P186, P198, P200 y P208. P038 espera a la directora, y las 7 con prueba vieja pasaron a la sección B.


- **K179 y K202** (30 nov 16:21Z, según el Constructor): 8aa42eaa código y 38c5c39a prueba v8/k179.py, 20 de 20 (12 de 20 apagada). Revisión 2 revisa con su referencia aparte. mathcheck d1 da 2 de 300 en rojo por la regla de antes del voto; Revisión 2 decide si pone al día la referencia.
- **P196** (30 nov 16:02Z): cuenta196.cjs, matemática, la revisa Revisión 2 en high con el sí de Wil de las 16:02:08Z (según la directora).
- **K198** (30 nov 16:02Z, la Revisión de siempre): la matemática de K134, con el sí de Wil a xhigh (16:02:08Z, según Revisión). gratis.py con _g787.py en xhigh con revisor aparte en xhigh; c06, los 22 mutantes de fe053c17 y el retiro de m08 en high. Va después de sus cinco filas.
- **K203** (30 nov 15:52Z, según el Constructor, punta c6ca8686): las tres propuestas de prueba hechas (f1de2383 viene48, 2b63b403 donar, c6ca8686 mutantes.py). Falta el informe de Revisión.
- **P206, P207 y K199** (30 nov 14:45Z, según el Constructor, punta 2512b6b6): P206 y P207 con frases2.cjs, 792 de 792 (728d72a6); K199 con cazatest.py, TODO PASA, 81 escenarios y 760 comparaciones (2512b6b6). Falta el informe de Revisión.
- **P199 y K200** (30 nov 14:35Z, según el Constructor, punta cf8060a2): P199 con errcampo, 840 de 840 (6a6960a5); K200 con p10.py al día, 52 de 58 (1715941e), y la ayuda de control_5_igual (cf8060a2). Falta el informe de Revisión.
- **P176, P178, K164, P038, K136 y K175** (30 nov 14:02Z, según el Constructor, punta c3657537): P176 y P178 con sinpro.cjs, 672 de 672 (f81f23b2); K164 con color.py, 2 de 2; P038 con bu_medidas (letra angosta) 8 de 8, bu_salario 6 de 6 y bu_topes 44 de 44 (las de dos teléfonos esperan a Wil; bu_fila, a la directora); K136 y K175: la tanda 12 unida en c3657537 con R2 y R3. Falta el informe de Revisión. Revisión 2 las revisa en high; lo de matemática de K136 y K175 (los barridos de rev761 y n4_f3.py) también va en high, con el sí de Wil de las 16:02:08Z (según la directora).

## B. Revisión va después de otro paso (17)

**Primero la corrida única del constructor contra la punta:**
- K123, K147, K148, K149, K150, K151, K152, K153, K154, K155 y K157 (11). La corrida de cierre la destraban Revisión 2 (K181 y K182, confirmadas a las 18:07Z), Wil (K180 y K179; votadas a las 18:46Z: K180 después de la beta, K179 al Constructor) y la tanda 12 de Kimi (entera a las 23:02Z; falta que Revisión la revise y que el Constructor la una). Ahora espera K179 construida y revisada (17:33Z, según la directora), en ese orden según el Constructor (17:47Z). K180 y K179 pueden traer cambios de matemática.
- La corrida se hizo el 29 nov sobre aa4b3ba8, no sobre la punta nueva 759e9486: Python 88 de 169, Node 92 de 118, galería 2698 vistas con 0 fallas (/mnt/project-files/constructor/2026-11-29-corrida/INFORME.md). No cierra ninguna fila; solo sirve como lista de fallas para clasificar (directora, 14:39Z). La corrida de cierre se hace una sola vez, sobre la punta que ya tenga K165 unida y los arreglos que salgan de clasificar las fallas. La destraba el Constructor.

**Después de K198, en la Revisión de siempre:**
- K167 (30 nov 16:45Z, la directora): clasifica las tres sondas de rev761 (vieja, error de prueba o error de app). Frena la subida hasta su respuesta.

**Después de la corrida de cierre, antes de Fable:**
- K204 (30 nov 16:43Z, la abre la directora): la galería entera, fotos a 440 px de día y de noche de todas las hojas y estados (salvaguarda 4). La hace el Constructor y el revisor mira la galería entera.

**Primero un arreglo o una construcción del constructor:**
- P177: los textos de donar.
- P205: la caja con dos textos.
- P194: el día de la beta.
- K179 (Wil 18:46:15Z, «Sí, ya lo tiene restado»): el spec 6v8.108 está en 4df4da5a. Revisión 2 comprueba las convenciones; la convención (3) va a tarjeta de la directora y después a Wil. Recién entonces construye el Constructor, y Revisión 2 revisa en xhigh.

## C. Sin aclarar (2)
- **K128:** H9 en dólares. La nota dice «la construye Kimi en la tanda 6; Revisión revisa antes de unir». Según la memoria, las tandas 6 a 9 ya están unidas. No sé si Revisión ya la revisó.
- **K156:** el caché de sw.js. Espera solo al constructor, pero Revisión lo tiene que ver antes de publicar.

## Las 30 que no esperan a Revisión

- **Esperan a Wil:** K201 (7 hojas que guardan en azul; candidata a la sección 5 desde las 14:36Z), P212, P190, K160, K162, K166, K174, K101 y K177 (las tres en la sección 5; K177 desde las 14:52Z), K189 (¿ok_otras_filas_igual sale como vieja?, sección 5), K076, K078, K191, K192, K194, K195, K196 y K197 (candidatas a la sección 5 desde las 23:07Z). K169 pasó a después de la beta (08:16:28Z). K172 pasó a después de la beta (18:46:10Z). K180 pasó a después de la beta (18:46:34Z). K185 quedó hecha con el voto de Wil (18:46:38Z). P217, la pasada de Marco al inglés, pasó a después de la beta (07:59:57Z).
- **Esperan a Diseño o a Fable:** K165 (unida y confirmada por Revisión a las 16:19Z; falta Fable), K139, P133, P134, P137 y P169.
- **Esperan al constructor o a App, sin pasar por Revisión:** K063 (frena la beta según la directora; arreglar k063test l. 421 y contar cuántas de las 31 rojas cubre la tanda 12), K184 (sonda49, con P187; espera que se encienda el respaldo) (K167 pasó a Revisión a las 16:45Z). K077 y K193 quedaron hechas a las 23:07Z.
- **Esperan a la directora:** P119 (tarjeta con dos textos: «tus logros» y «Ver con datos de ejemplo»), y P139 (tarjeta: la política habla de un respaldo que la beta no ofrece).
- **Coordinación o fuera de la app:** P191, P188 y P216 (barrido, el rápido contra el intermedio). P214 y P215 quedaron hechas a las 07:44Z y 07:47Z. P213, el barrido, quedó hecha a las 07:29Z.
