---
name: v8-mover-funciones
description: v8 (12 nov 2026): Wil eligió «También mover funciones» antes de la beta (P045); qué hay que dibujar lado a lado, en qué orden y qué ya tenía voto
metadata:
  type: project
---

- Wil, tarjeta del chat principal, 12 nov 21:25:20Z (según la directora; no vi la tarjeta): «También mover funciones» antes de la beta. Pide verlo dibujado: no decide gráfica sin ver.
- Base: `/mnt/project-files/tablero/2026-11-12-p045-k082-lo-aprobado.md` y `docs/investigacion/2026-10-29/navegacion/PARA-APP.md` (rama `claude/investigacion-finerd`): 20 pantallas completas y 35 hojas aprobadas el 29 oct; la lista `PANT` del código decide qué es pantalla.
- Sin voto de Wil: W1 (presupuesto fuera del PRO; la clasificación recomendó «No», es el modelo de negocio, spec 6q), W6 (recorrido que no impida cambiar de pestaña), W8 (una sola acción «Anotar»), W9 (nada de hojas sobre hojas ni confirmaciones encima), cambios a la lista de pantallas completas, y Progreso (no sé cuál pregunta sigue abierta; se lo pregunté a la directora).
- YA TENÍA VOTO: total encima del teclado (P002, Wil eligió A el 29 oct 15:48Z; construido según Tablero, spec 6aw). No volver a preguntarlo.
- ORDEN propuesto a la directora 21:30Z (tanda 2, después de la tanda 1): (1) hojas sobre hojas y pantallas completas juntas, con el ejemplo Tu plata › Gastos del año › Marchamo; va primero porque decide el marco de las ~50 hojas de las familias; (2) «Anotar» único en Hoy contra los dos accesos redondos aprobados; necesita texto nuevo; (3) Progreso; (4) W1 y W6 con una imagen y ejemplo en palabras (no son de dibujo).
- Avisado: nada de esto es solo dibujo; cada punto pide spec, recorrido, Atrás y pruebas en el hilo de construcción.
- Wil 12 nov 22:45:04Z, al ver Ajustes en Vidrio (hilo de votos, cmsg_0133ZathTTJuAGqCPyYETvPGMvMW5aXef3DdK7GAgNa5a4): «El estilo bien pero no hubo redistribución, rediseño o categorización, entonces?». Espera ver el reacomodo. La directora (22:45Z): al cerrar la tanda 1, adelantar W9 y la lista de pantallas, «Anotar» (W8), después W1 y W6.
- AJUSTES (medido en la 7.114 el 12 nov): lista plana de 11 filas (Cómo te llamo, Lo que te llega al mes, Horas que trabajás a la semana, Lo básico al mes, Día de pago, Ahorro al mes, Idioma, Tema, Moneda, Más, Contanos). «Más» es otra pantalla con 7 ejemplos, «Tus datos» (Descargar respaldo, Exportar pagos (CSV), Restaurar un respaldo), «Ver el recorrido otra vez» y «Borrar todo y empezar de cero». Ajustes se pinta en `#view` (`body.set-mode`), no en `#sheet`; se abre con `button.icon[data-action=settings]`.
- VOTADO 13 nov 01:45–01:59Z: Ajustes agrupado, sin la llave, grupos que se abren, «Solo «Tus números» abierto», nombres «Tus números», «Preferencias», «Tus datos», «Ayuda» (detalle en [[v8-paginas-en-curso]]). «Más» desaparece.
- VOTADO 13 nov 01:46Z: W9 = «Sin hoja sobre hoja, con dos «Atrás»», «Confirmación crema, encima (como hoy)».
- W8 «Anotar»: VOTADO 13 nov 03:29:46Z «Atajo ya, repetidos después» (detalle en [[v8-paginas-en-curso]]). Siguiente voto en construcción (`tanda3/anotar-lugar/ENCARGO.md`, agente lanzado 04:18Z, puerto 8130): tres versiones, «Anotar solo en Hoy», «Anotar en la barra» (botón al centro de la barra; salen el acceso de Hoy y «Anotar a mano») y «Anotar en la barra, sin repetidos» (salen también «Agregué» y «Usé»); nombres nuevos de filas. Recomiendo la segunda; sin voto.
- Faltan: W1 y W6 (una imagen y ejemplo en palabras), Progreso, la hoja de una deuda, y el barrido de cajas claras en hojas oscuras (agente lanzado 02:50Z, `tanda2/cajas-claras/`).

**Why:** un hilo nuevo no sabría qué votó Wil ni qué ya estaba decidido.
**How to apply:** cada maqueta con su antes y después en una imagen y un ejemplo; máximo 4 preguntas por bloque; lo que mueva algo aprobado se dice en la tarjeta. Ver [[v8-construccion-y-familias]], [[v8-plan-pantallas]].
