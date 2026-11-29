# Cola de Revisión · 29 nov 2026, 07:30Z (reparto 07:30Z; al día el 29 nov 13:25Z)

**Orden de la cola del Constructor (directora, 09:25Z):** la corrida y su reporte; K104; K168; las tandas 2 y 3; K173; K171; K165.

Sale de `docs/PENDIENTES.md` (rama claude/tablero). Junté las filas abiertas cuya última «Espera:» nombra a Revisión, y las que dicen «queda abierta hasta el informe de Revisión (regla 9)».

**Total: 50 de 80 abiertas esperan un informe de Revisión.**
- 24 la tienen como lo próximo.
- 24 la tienen después de otro paso.
- 2 tienen el paso que sigue sin aclarar.

Cuenta de la sección A: 23 + 1 = 24. K165 pasó a la sección B a las 13:15Z: Revisión ya entregó la referencia, y ahora construye el Constructor. A las 12:40Z quedaron hechas K069, K073, K074, K096, K098, K099, K100, K103 y K106, con el informe de Revisión 2 de la tanda 4 sin matemática. K101 pasó a la sección 5. K133 llegó desde la B: solo le falta el informe de cierre. K119 volvió a la A a las 12:27Z: el Constructor ya la midió. A las 10:16Z quedaron hechas K102, K115, K118, K120 y K121, con el informe de Revisión 2 de la Parte D. K116 y K117 pasaron a la sección B. K119 pasó a la sección B. K136 y K168 tienen informe desde las 09:23Z: K168 pasó a la sección B y K136 espera a la directora. K040 quedó hecha a las 09:15Z con el informe de Revisión 2. K105 quedó hecha a las 08:12Z con el informe de Revisión 2. K104 pasó a la sección B: espera un arreglo del Constructor. Un script comprobó que cada id aparece una sola vez y que todos son filas abiertas.

## Quién revisa cada fila

La directora abrió un segundo hilo de Revisión el 29 nov a las 07:21Z: «Revisar lo construido que espera informe» (cmsg_0133ZathTTJuAGqCPyYETvPGBSU6Nn11w573dvAxaTpqhC). Comparte el id con el mensaje de Wil de las 07:21Z porque el hilo se abrió sobre ese mensaje, según la directora. La regla es suya: el hilo nuevo toma las filas construidas que esperan informe, empezando por K104 y K105. La Revisión de siempre se queda con la tanda 3 de K157, K136, K168 y K165.

- **Revisión 2 (hilo nuevo), 23 filas de la sección A, más K104, K116 y K117 cuando vuelvan del Constructor.** Son 21 construidas, más K119 y K133:
  - K040, K102, K104, K105, K115 a K121 ya tienen informe (08:12Z, 09:15Z y 10:16Z) (según la directora, el «dale tomá la rienda vos» de Wil, 07:22:41Z, es su sí a xhigh para las tres);
  - la tanda 4 de Kimi ya no tiene filas en la A; quedan K119, K133, los 15 pedidos de Wil y las 6 votadas hoy.
- **Revisión de siempre:** K063, al final de su cola (1 de la sección A); K165, K168 y K176 cuando vuelvan del Constructor, más la tanda 3 de K157, que está en la sección B.
- **Secciones B y C (20, sin contar K157):** espera al Constructor. No tienen hilo de Revisión hasta que el Constructor termine la corrida, según la directora (07:24Z).

Wil, 29 nov 07:21:26Z (1:21 a. m. CR): «si hay que esperar la v8 y está bien que vayamos a ayudarle a revisión». Para K104 y K105 eso quiere decir que no hay un arreglo aparte en beta-prueba: esperan a la v8.

## A. Revisión es lo próximo (24)

**Construidas en la v8 y sin informe.** Casi todas son de la unión cfb8a11e o de antes:
- **Kimi tanda 4:** K119 (H8), que el Constructor midió a las 12:27Z: se comporta como manda 6bu.9.
- **K133:** el «Refri» partido. Está construida en 487819f3 y su prueba dio 460 de 460 el 24 nov; le falta solo el informe de cierre.
- **Pedidos de Wil construidos:** P038, P130, P144, P149, P155, P159, P170, P173, P175, P176, P178, P183, P186, P193 y P196 (15).
- **Construidas, con «salen en la beta» votado hoy:** P198, P199, P200, P206, P207 y P208 (6). P206 todavía espera variantes de Diseño, según su nota.

**Sin construcción:**
- **K063:** el inventario completo de cifras con prueba. Falta desde el 9 nov.

## B. Revisión va después de otro paso (24)

**Primero la corrida única del constructor contra la punta:**
- K123, K147, K148, K149, K150, K151, K152, K153, K154, K155 y K157 (11).

**Primero un arreglo o una construcción del constructor:**
- P177: los textos de donar.
- P205: la caja con dos textos.
- P210: el spec y la construcción.
- K134: las pruebas que rompió «Sin PRO».
- K164: color.py.
- P209: el resto de la auditoría.
- P194: el día de la beta.
- K168: el arreglo chico de H10 en wizRead (numK) que propone Revisión, no el parche de Kimi. Lo construye el Constructor y lo revisa Revisión en high.
- K116 y K117: van al Constructor con K168. K117 se cierra junto con K168 (causa D3).
- K165: la referencia está entregada (9f2b2a8c); construye el Constructor con el grande, después la prueba al azar y la revisión en xhigh.
- K176: sale de la referencia de K165; se mide cuando K165 esté construida.
- K104: el arreglo del caso d1_wmore5, después de la corrida y antes de la tanda 2. Lo revisa Revisión 2 en xhigh.

## C. Sin aclarar (2)
- **K128:** H9 en dólares. La nota dice «la construye Kimi en la tanda 6; Revisión revisa antes de unir». Según la memoria, las tandas 6 a 9 ya están unidas. No sé si Revisión ya la revisó.
- **K156:** el caché de sw.js. Espera solo al constructor, pero Revisión lo tiene que ver antes de publicar.

## Las 30 que no esperan a Revisión

- **Esperan a Wil:** P212, P190, K160, K162, K166, K172 (6bw-4, tarjeta), K174 y K101 (las dos en la sección 5). K169 pasó a después de la beta (08:16:28Z). P217, la pasada de Marco al inglés, pasó a después de la beta (07:59:57Z).
- **Esperan a Kimi:** K136 (prompt de la tanda 12, que Wil le pega).
- **Esperan a Diseño o a Fable:** K139, P133, P134, P137 y P169.
- **Esperan al constructor o a App, sin pasar por Revisión:** K175 (la lista del Constructor; lo de fuera, a la tanda 12), K173 (primero comprueba la fila 22), K171 (la prueba de K040), K163, K167, P180, P119, K076, K077 y K078.
- **Esperan a la directora:** K177 y K178 (una tarjeta: el orden de las dos preguntas, y el doble toque en «Guardar»), y P139 (tarjeta: la política habla de un respaldo que la beta no ofrece).
- **Coordinación o fuera de la app:** P191, P188 y P216 (barrido, el rápido contra el intermedio). P214 y P215 quedaron hechas a las 07:44Z y 07:47Z. P213, el barrido, quedó hecha a las 07:29Z.
