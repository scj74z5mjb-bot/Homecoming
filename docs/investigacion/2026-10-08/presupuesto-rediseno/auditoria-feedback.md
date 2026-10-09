# Auditoría del feedback de diseño (maquetas E a O)

Hecha el 9 oct 2026. Solo lectura: no se tocó código, ni `app/`, ni el spec.

**Todo lo que está en las tablas vive en maquetas (copias), no en la app real.**

Fuentes: `finerd/maquetas/LENGUAJE.md` (puntos 1 a 32), `presupuesto-rediseno/comentarios-wilmer-maqueta-O.md` (9 comentarios de hoy), los NOTAS de H2, I, J, K, M, N y O, `bienvenida-viva/` y las copias de O y N en el scratchpad (`maq-O/index.sinwebp.html` y `index.sinwebp.N.html`), con búsquedas por texto y clase. ESTADO §3, §5, §6 y §7b. Ninguna línea `const WEBP=` se abrió ni se imprimió.

Estados: **construido en O** · **construido en N (sigue en O)** · **en curso** · **para el PRO (después del 12 oct)** · **espera una decisión de Wilmer** · **no aplica a estas pantallas** · **NO ENCONTRADO** · **sin verificar** (no lo doy por construido).

Criterio de NO ENCONTRADO: pedido que no está construido y no tiene paso pendiente en ESTADO §5 o §6. Un pendiente que solo vive en LENGUAJE.md o en una nota de maqueta no cuenta como paso.

## Conteo

**LENGUAJE.md: 52 filas** (31 puntos; el 32 se separa en 15 decisiones).
- construido en O: 11
- construido en N (sigue en O): 28
- en curso: 2
- para el PRO (después del 12 oct): 4
- espera una decisión de Wilmer: 2
- no aplica a estas pantallas: 1
- NO ENCONTRADO: 2 (puntos 6 y 29.3)
- sin verificar: 2 (puntos 10 y 29.7)

**Comentarios de hoy: 9 filas.** En curso: 8. Para el PRO: 1 (C1).

**Abierto (sin número): 4 filas.** Espera decisión de Wilmer: 3. En curso: 1.

**Total: 65 filas.**

## Puntos de LENGUAJE.md

El punto 14 no existe en el archivo: salta del 13 al 15. No lo cuento. Hay que preguntar si se borró algo.

El punto 32 se separa en 15 decisiones (32.1 a 32.15), porque cada una tiene su estado.

| # | Lo que pidió o eligió | Estado | Evidencia |
|---|---|---|---|
| 1 | Hoy H2: arte en franja arriba de la tarjeta del próximo pago; monto, «Ya pagué» y «Ver los 3 pagos del mes» dentro; «¿Te cayó plata extra?» como fila; «¿Cómo funciona esta pantalla?» al final | construido en N (sigue en O) | I/NOTAS §1 («La tarjeta del pago es la de H2»); H2/NOTAS §8 (fila «¿Te cayó plata extra?» y «¿Cómo funciona…?» al final); O: clave `focus_list` «Ver los {n} pagos del mes». La tabla «Pantallas (v7.57)» de LENGUAJE dice «hay que pasarlo a v7.57»: está desactualizada. |
| 2 | Cuatro cajitas de información en 2 × 2 (horas, hasta que te paguen, ahorro, camino); toda la cajita se toca; «›» arriba a la derecha; sin texto de enlace; en columna debajo de 360 px | construido en N (sigue en O) | H2/NOTAS §8a y «Menos de 360 px» (columna); I/NOTAS §1 y desbordes (320, 360 y 390: 0 fallas). |
| 3 | Densidad dinámica: siempre normal; se compacta con pantalla pequeña (menos de 700 de alto o 375 de ancho), decidida al abrir y al girar; con letra grande no se achica la letra | construido en N (sigue en O) | H2/NOTAS §7 (JS con `innerHeight<700` / `innerWidth<375`); I/NOTAS línea 31 (densidad dinámica); O: `h-compacta` aparece 10 veces. **Parcial:** la parte de letra grande no está hecha (ver Abierto A3). |
| 4 | Listas con dos vistas: Deudas arranca en carrusel y cambia a lista con un toque | construido en N (sigue en O) | I/NOTAS §1 («Deudas: carrusel al abrir, con cambio a lista»); H2/NOTAS línea 6 (carrusel, lista y carrusel probados). |
| 5 | Dona de «Debés en total» grande (cerca del 72 % del ancho), total al centro; porcentajes afuera; color del pedazo al lado del número | construido en N (sigue en O) | I/NOTAS §1 y línea 18 (aro de 278 px a 390; % solo afuera); H2/NOTAS §b (aro de 280). **Sin verificar:** que el color quede al lado del número, no lo encontré en las notas. |
| 6 | Arte que cambia de noche: la ventana con luna en vez del sol | NO ENCONTRADO | H2/NOTAS línea 68: «de noche sigue el sol; la luna no existe todavía». Solo hay prompt: `maquetas/prompt-ventana-luna.md`, marcado «por generar» en LENGUAJE. No aparece en ESTADO §5 ni §6. La franja de las tarjetas sí está (puntos 16 y 17). |
| 7 | En pantallas pequeñas se baja, y está bien; lo que importa es que el pago y «Ya pagué» se vean sin bajar | construido en N (sigue en O) | I/NOTAS §3 («El pago y “Ya pagué” se ven enteros en las tres»; 390 × 664 y 375 × 667). |
| 8 | Rótulos de cajitas en minúscula (solo la primera letra en mayúscula); «TU PRÓXIMO PAGO» en mayúscula; los demás rótulos quedan | construido en N (sigue en O) | O: `ct_today1_t` = «Tu deuda, en horas de trabajo». **Sin verificar:** la mayúscula de «Tu próximo pago» (`eb_next`) sale del CSS; no la vi en pantalla. |
| 9 | Quitar «DEBÉS EN TOTAL» de arriba del título de la hoja de la dona | construido en N (sigue en O) | I/NOTAS línea 18 (hoja sin el rótulo). Hecho en la ronda I y heredado. El «Debés en total» del centro del aro se queda (I/NOTAS línea 99). |
| 10 | Íconos en filas: solo en «¿Cómo funciona esta pantalla?» (el «?»); las demás filas sin ícono | sin verificar | No encontré en los NOTAS de I, J, K, L, M, N ni O una lista de filas con ícono. No revisé el marcado de Hoy, Deudas, Tu plata ni Progreso. |
| 11 | Flechitas «›» alineadas a 347 px del borde (a 390) | construido en N (sigue en O) | N/NOTAS §4 (Ajustes, yp-3, Pagos del mes, Deudas en 347); I/NOTAS §2 (Hoy en 347). **Excepción:** las tres de «Cuánto va a cada deuda este mes» terminan en 332 (N §4; pregunta sin respuesta). **Sin verificar en O:** Tu plata y Progreso no se midieron en 347. |
| 12 | «Ya pagué» en albaricoque solo en Hoy; los demás botones principales en azul | construido en N (sigue en O) | Superado por el punto 15, que lo reemplaza. Ver 15. |
| 13 | «¿Cómo funciona esta pantalla?» al final de cada pestaña (Hoy aprobado; en las otras, confirmar con Wilmer) | espera una decisión de Wilmer | I/NOTAS líneas 19 y 103 (Tu plata, Progreso y Deudas, con el «?» al final). Wilmer confirmó Tu plata y Progreso en 15a (9 oct). **Falta confirmar Deudas.** |
| 15 | «Ya pagué» en albaricoque en toda la app; es el único botón con resaltado | construido en N (sigue en O) | J/NOTAS línea 16 (`yp-alba` en Pagos del mes); N/NOTAS §2.2 («Anotar el pago» en albaricoque). Wilmer amplió el punto el 9 oct (respuesta 5c): «Ya lo pagué» (gasto del año) y «Anotar el pago» también van en albaricoque (LENGUAJE 32). |
| 16 | En las hojas, el arte va chico, nunca en franja | construido en N (sigue en O) | M/NOTAS línea 40 («Arte chico en todas las hojas; `hoja-franja` ya no existe»). O: `hoja-franja` aparece 0 veces. |
| 17 | Franja en la tarjeta «Debés en total» de Deudas, con velo para 4,5:1 | construido en N (sigue en O) | M/NOTAS línea 41 (`.e3-hero.e3-reloj`) y línea 92 (contraste del rótulo 5,78 de día y 7,26 de noche). O: `e3-reloj` aparece 4 veces. |
| 18 | Cajitas aprobadas en las hojas: historial de deuda, entradas y salidas, ¿Y si…?; celestes en hojas, blancas en pestañas; «Sus datos» del gasto del año pasa a cajitas | construido en N (sigue en O) | M/NOTAS línea 42 (cajitas de J, K y L; «Sus datos» en 2 × 2); N/NOTAS §2.4 (celeste; «Cambiar» a 44 px). |
| 19 | Menos texto aprobado en las hojas, la bienvenida y Armá tu plan; «¿Cuál me conviene?» igual | construido en N (sigue en O) | M/NOTAS línea 38 (`menos-texto` en J, K y L; excepción «¿Cuál me conviene?»). O: esa frase está (`why_h`); `menos-texto` aparece 12 veces. |
| 20 | Ajustes en una sola página; lo de «Más» adentro de Ajustes; Ajustes en grande | construido en N (sigue en O) | N/NOTAS §2.5 (aj-1: Tus datos, Cómo se ve, Tu respaldo, Datos de ejemplo, Archivos, El recorrido, Borrar todo). aj-1 es el valor por defecto de la copia. Ver 29.2. |
| 21a | La hoja «Ya pagué» se rediseña (yp-3: monto grande, dos cajitas, intereses y fecha detrás de «Cambiar») | construido en N (sigue en O) | N/NOTAS §2.2 (yp-3 es la hoja por defecto; yp-1, yp-2 y la de hoy se quitaron). Las cajitas muestran «—» hasta tocar intereses o pólizas: decisión de la coordinación, no de Wilmer (N/NOTAS §9.1). |
| 21b | Cambiar «el resto» por una frase más clara (`pay_hint`) | espera una decisión de Wilmer | N/NOTAS §2.2 y §7 p. 5: la frase no está elegida. La copia usa F4 («Tu comprobante dice cuánto fue de intereses. Eso no baja la deuda; lo demás, sí.»), que sigue con «lo demás» y es falsa con una comisión (N/NOTAS §10 b). `px_pay_hint` quedó sin uso. |
| 22 | Rechazados: horas como cifra gigante en Hoy; los «sobres» del BCR como dirección de diseño; porcentajes dentro del aro | no aplica a estas pantallas | LENGUAJE 22. No verifiqué que no estén construidos. |
| 23 | Barras de avance a 18 px (camino, ahorro, álbum) | construido en N (sigue en O) | N/NOTAS §2.1 (`.bar.thick` y `.ach .steps-count .bar` a 18 px, medido). O 4b («barra de 18 px»). |
| 24 | «Ya pagué» yp-3 con las cajitas; la frase sin elegir hasta resolver las comisiones | construido en N (sigue en O) | N/NOTAS §2.2 y §9.1. La frase va en el 21b (espera una decisión de Wilmer). |
| 25 | Deudas: «Tu plan» y «Cuánto va a cada deuda este mes» en dos tarjetas separadas | construido en N (sigue en O) | N/NOTAS §2.3 (`#planCard` y `#splitCard`). O: clave `plan_split_h`. |
| 26 | Ajustes: «Datos de ejemplo» es una fila que abre su propia pantalla | construido en N (sigue en O) | N/NOTAS §2.5 (`setScr.sub='demo'`; 85 comprobaciones de toques en n-toques). |
| 27 | Cajitas de las hojas: buscar otro color («no me mata» el celeste) | construido en N (sigue en O) | Resuelto en 29.1: queda el celeste de M. Pendiente menor: «Sus datos» de una deuda sigue celeste (N/NOTAS §9.7 p. 3, sin respuesta). |
| 28 | Flechitas en «Pagos de este mes»: no arriba de la pastilla | construido en N (sigue en O) | Resuelto en 29.4 («como en M»). En O la flechita va junto al nombre, como botón propio de 44 × 44 (O/NOTAS §1, punto 5c). |
| 29.1 | Panel de N: cajitas de las hojas en celeste, como en M; «Cambiar» del gasto del año a 44 px y 6 px de las cajitas | construido en N (sigue en O) | N/NOTAS §2.4 (sin clase queda el celeste; «Cambiar» mide 44 px y deja 6 px). |
| 29.2 | Ajustes: aj-2, la más corta (sin título en «El recorrido»; filas en una lista sin títulos) | construido en N (sigue en O) | N/NOTAS §2.5 (aj-2 con `<body class="aj-2">`). **Pero no es el valor por defecto:** la copia de O tiene `<body>` sin clase. Hay que fijarlo o confirmar cómo lo activa el panel. |
| 29.3 | Ajustes aj-2: el estado del respaldo se ve al entrar, sin abrir nada | NO ENCONTRADO | N/NOTAS §2.5 dice lo contrario: «ya no se ve el estado del respaldo sin entrar». §7 p. 6 vuelve a preguntarlo. No hay paso en ESTADO. |
| 29.4 | Flechitas en «Pagos de este mes»: como en M | construido en N (sigue en O) | N/NOTAS §2.6 (M es el valor por defecto; fl-1 y fl-2 son opciones). J/NOTAS línea 9 (flechita junto al nombre en M). |
| 29.5 | «‹ Atrás» arriba en la pantalla del respaldo | construido en N (sigue en O) | K/NOTAS línea 16 (clase `atras-arriba`). O: aparece 3 veces. **No es el valor por defecto:** hay que fijarlo. |
| 29.6 | Bienvenida: la de hoy, hasta el research nuevo | construido en N (sigue en O) | Sin cambio en la copia. La bienvenida nueva es el punto 30. |
| 29.7 | «Para lo de mis selecciones, es correcto lo que decís, cambié de opinión al verla» | sin verificar | No identifiqué qué selección es. No hay cambio en N ni en O que lo nombre. Wilmer tiene que aclararlo. |
| 30 | Bienvenida nueva: una escena que siempre corre en loop, con un carrito tico de los 90 genérico (sin marca), para renovar la bienvenida | en curso | `bienvenida-viva/` (encargo.md, LEEME.md, revision.md) y `maqueta/plantilla.html` (11 apariciones de «loop», 11 de «carrito»; `probar.py`). El research está terminado. No hay NOTAS de la maqueta ni revisión de ella. |
| 31 | Loop largo (6b, unas 8 cosas), para que se vea natural y fluida la animación | en curso | LENGUAJE 31; `bienvenida-viva/animacion-natural.md`; `maqueta/plantilla.html` (loop). Las otras siete preguntas siguen abiertas. **Sin verificar en iPhone.** |
| 32.1 | Tu plata: «Lo que te queda» con franja y dos cajitas («Por semana», «Hasta que te paguen») | construido en O | O/NOTAS §1 (1b); O: `px_wk_eb` aparece 5 veces; en N, 0. |
| 32.2 | Estado en cada salida: «Por pagar», «Pagadas 2 de 3», «Pagado ✓»; ahorro «Apartado ✓» o «Por pagar»; «Ahorro de emergencia» | construido en O | O/NOTAS §1 (2c); claves `px_o_paid_n`, `px_to_pay`, `px_paid_state`, `px_o_fund`, solo en O. Abierto en O §5.3: «Por pagar» se lee raro; «Lo básico» y «Gastos del año» no tienen estado. |
| 32.3 | Rótulos en mayúscula, en todas partes | construido en O | O/NOTAS §1 (3a: «Los rótulos siguen en mayúscula»). |
| 32.4 | Ahorro con dos cajitas: «Siguiente paso ›» con «faltan ₡600,000 · ago 2027» y «Entradas y salidas ›»; «Agregué» y «Usé» debajo de la barra; sin espacio sobre el monto | construido en O | O/NOTAS §1 (4b) y §3 (12 px); claves `px_next_eb`, `px_miss_when`, solo en O. **Pendiente:** a 360–414 la línea de «faltan» baja a dos renglones. Wilmer pidió «con una línea» (ESTADO §3, pregunta 1). |
| 32.5 | «Pagos de este mes» en filas con estado; tocar la fila la elige; la flechita abre la deuda; un solo «Ya pagué»; el calendario se queda | construido en O | O/NOTAS §1 (5c); claves `px_pick_row` y `px_open_debt`, solo en O. Son textos de lector de pantalla que hay que aprobar (O/NOTAS §2). |
| 32.6 | Cuando no alcanza: «Qué podés mover ›» con tres puertas y la frase «Si ni así alcanza…» | construido en O | O/NOTAS §1 (6b); claves `px_move_h`, `px_move_fund`, `px_move_budget`, `px_move_ess`, `px_move_talk`, solo en O. |
| 32.7 | Aguinaldo fuera de Tu plata; «Lo que te llega al mes» con el monto y «Salario escolar (llega en enero)» | construido en O | O/NOTAS §1 (7c); clave `px_esc_l`, solo en O. **Parcial:** el salario escolar se guarda pero no entra en las cuentas ni en el respaldo (motor y spec pendientes; ESTADO §3). |
| 32.8 | PRO: el presupuesto que anota lo gastado | para el PRO (después del 12 oct) | O/NOTAS línea 3 («El PRO (8c, 9b, 10b, 11b) queda para después del domingo 12»). ESTADO §3: recordatorio `trig_01DEPw5KWzx7SFsBskZHNEG8` para el 12 oct, 13:10 UTC. |
| 32.9 | PRO: quincena, sin rojo | para el PRO (después del 12 oct) | O/NOTAS línea 3; ESTADO §3 (mismo recordatorio). |
| 32.10 | PRO: el mes con una barra por grupo, con menos px y los colores del carrusel | para el PRO (después del 12 oct) | O/NOTAS línea 3; respuesta del 9 oct: barras de 12 px con los colores del carrusel de Deudas (LENGUAJE 32). |
| 32.11 | PRO: «puerta en contexto» | para el PRO (después del 12 oct) | O/NOTAS línea 3. **No está claro qué es «puerta en contexto»:** confirmarlo con Wilmer al hacerlo. |
| 32.12 | Progreso: «Faltan 115 h para…» (singular: «Falta 1 h…») y la barra dentro de la fila «Cuánto del camino llevás» | construido en O | O/NOTAS §1 (12b); claves `px_jar_left` y `px_jar_left_one`, solo en O. |
| 32.13 | Progreso: lo que falta bajo cada sticker, en minúscula; stickers que se deslizan en carrusel | construido en O | O/NOTAS §1 (13b) y §5.1 (26 stickers en carrusel; Wilmer puede preferir tres fijos). Claves `px_miss_*`, solo en O. |
| 32.14 | Progreso: «Deshacer el último pago» al final de la tarjeta, sin stickers en los pagos | construido en O | O/NOTAS §1 (14b). |
| 32.15 | «¿Cómo funciona esta pantalla?» al final, con el «?» (Tu plata y Progreso) | construido en O | O/NOTAS §1 (15a). Deudas: ver el punto 13. |

## Los 9 comentarios de hoy (9 oct, sobre la maqueta O)

El encargo pedía marcarlos «en curso». Los que dicen «en curso» los están arreglando ahora. El comentario 1 lo pone el propio archivo para después del 12 oct, así que lo marqué como PRO y no como «en curso».

| # | Comentario | Estado | Evidencia |
|---|---|---|---|
| C1 | Hoja del ingreso: «mucho texto y no hay cajitas»; rediseñarla con el límite renovado | para el PRO (después del 12 oct) | comentarios, «Cómo se reparte»; ESTADO §3 («Para después del 12 oct»). |
| C2 | Falta la leyenda de «Agregué» en el ahorro (como la de «Usé») | en curso | comentarios, línea 18. |
| C3 | «Gastos del año»: los meses con la primera letra en mayúscula | en curso | comentarios, línea 18. |
| C4 | La barra de ahorro de emergencia vuelve a su lugar al tocar «Ya pagué» (¿es de la maqueta o de la app?) | en curso | comentarios, línea 18. **Sin verificar la causa.** Si es de la app, es un error (regla 2). |
| C5 | Frase «lo de más, al mes»: cambiarla por algo como «al interés» o «al plan» | en curso | comentarios, línea 19 (opciones en español e inglés). Wilmer decide el texto. |
| C6 | «Pagos anotados» con el «1» muy largo: línea fina que separe el concepto 1 del 2 | en curso | comentarios, línea 18. |
| C7 | Filas y montos disparejos en la lista de deudas | en curso | comentarios, línea 18. |
| C8 | El monto de «Tu plan» sale subrayado en el recorrido (error que Wilmer ya había marcado) | en curso | comentarios, línea 18. Registrado en ESTADO §7b (9 oct). |
| C9 | Los dos botones de «Tu plan» (cuál va primero) deben tener el mismo ancho, de 320 a 414 px, en español e inglés | en curso | comentarios, líneas 22 a 24. **Sin verificar si se perdió lo de «Orden de ataque» (v7.48):** no encontré ese texto en N ni en O; la copia usa «Cuál va primero». |

## Lo que está en «Abierto» de LENGUAJE.md (sin número)

| # | Pendiente | Estado | Evidencia |
|---|---|---|---|
| A1 | Avisos que salieron de Hoy: la tasa supuesta, las compras a cuotas y lo que vale tu hora | espera una decisión de Wilmer | LENGUAJE, «Abierto». ESTADO no los menciona (no aparecen «tasa supuesta» ni «vale tu hora»). Conviene agregarlos a ESTADO §6. |
| A2 | Cajita de ahorro con ₡0: hoy abre una lista vacía | espera una decisión de Wilmer | LENGUAJE, «Abierto». ESTADO no lo menciona. H2/NOTAS línea 65 y I/NOTAS línea 96 lo muestran sin la línea de texto. |
| A3 | Letra del iPhone (tamaño de texto): ¿la app la sigue? | espera una decisión de Wilmer | LENGUAJE, «Abierto». ESTADO lo tiene solo en el registro del 7 oct, no en §6. |
| A4 | Bienvenida: tarrito como compañero, arte del camino («algo tico»), dibujo chico en las hojas | en curso | LENGUAJE, «Abierto». ESTADO §3: research del 7 oct «en curso». No hay decisión. **Sin verificar** si los informes F1 y F4 a F6 cerraron. |

Ya resueltos, en otros puntos: «Rótulos de las demás tarjetas» (32.3), «Cajitas 2 × 2 en Tu plata y Progreso» (32.1 y 32.4), «Ya lo pagué» y «Anotar el pago» en albaricoque (15), «Atrás» en el respaldo (29.5), flechitas de «Pagos de este mes» (28 y 29.4), barras de 18 px (23) y arte chico en hojas (16).

## Lo que falta para pasar a la app

ESTADO no tiene ningún paso escrito para pasar a `app/` lo que hay en las maquetas H, I, J, K, L, M, N y O (ni spec primero ni código). Lo más cercano es la regla de LENGUAJE («cada punto pasa al spec antes de tocar la app»), que es una regla, no un paso con fecha.

El spec no tiene los puntos de LENGUAJE. Tiene una regla de 2026-09-25 que choca con este rediseño: «el lenguaje visual de v6.15 se conserva tal cual» (`docs/HOMECOMING-v7-SPEC.md`, línea 73). Hay que decidir esa regla antes de escribir el spec.

## Límites de esta auditoría

- Se comprobó por texto, clase y notas. Nada se miró en iPhone ni en Safari. Las medidas de los NOTAS son de Chromium y del WebKit de Playwright para Linux.
- No corrí `revisor-entrega`: este agente no puede lanzar otros agentes. Queda sin comprobar (regla 12).
- El punto 14 no existe en LENGUAJE.md. No sé si se borró algo.
- La tabla «Pantallas (v7.57) y su estado», al final de LENGUAJE.md, está desactualizada: marca como «Falta» Tu plata, Progreso, las hojas, Armá tu plan, la bienvenida y Ajustes, que ya están en J, K, L, M, N u O. No la usé como fuente de estado.
- Skills (regla 11): ninguno aplica. Es un Markdown que se pidió explícitamente, sin conector de documentos. No cargué ninguno.

## Cómo llegué aquí

- Supuse que los NOTAS describen lo que está en la copia. Lo comprobé con búsquedas en las copias de O y N cuando fue posible, y los casos en que no pude quedaron como «sin verificar».
- Me pesó más la evidencia de O y N que la tabla de LENGUAJE, que está vieja.
- Dudas: si «puerta en contexto» (32.11) es lo que entendí; si el panel de N activa aj-2 y «‹ Atrás» arriba sin cambiar el valor por defecto (29.2 y 29.5); y qué selección quiso decir Wilmer (29.7).
- Sesgo posible: los NOTAS los escribieron los mismos agentes que hicieron el trabajo. Por eso revisé el código de las copias y no solo leí sus notas.
