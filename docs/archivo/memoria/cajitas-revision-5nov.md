---
name: cajitas-revision-5nov
description: Revisión de «todo en cajitas» (5 nov): de dónde salió, qué dicen los skills anti-IA, maquetas sin cajita de 4 hojas y qué espera de Wil
metadata:
  type: project
---
- Wil 5 nov 06:18Z preguntó si «todo en cajitas» se ve hecho por IA y paró la v7.101 (proto/v7101, spec 6ba).
- Origen: las cajitas las pidió Wil (12 oct «en cajas», PF5, 20 oct «diseñar todo con cajitas»). No hay rastro de que se haya corrido unslop. El ai-design-check del 2 nov marcaba no-nested-cards, y Wil dijo que se quedaran (3 nov). Ver [[revision-ai-design-check]] y [[todo-con-cajitas-poco-texto]].
- Skills de GitHub: heydamir/unslop y pbakaus/impeccable. Marcan como IA la caja para todo, la caja dentro de otra caja y las cajas iguales con rótulo y número.
- Wil 06:47:34Z pidió dos versiones sin cajita de Pagos del mes, Qué podés mover, Historial y ¿Cuál me conviene?. Dona, Por día y Otros «tal cual»; Súper «sin cajita».
- Maquetas en claude/investigacion-finerd bd37fa93 (docs/investigacion/2026-11-05/cajitas-sin/, mock.js) y en /mnt/project-files/diseno/cajitas-revision-5nov/. Recomendado (Fable coincide en las cuatro): Pagos V2 (recibo), Mover V1 (titular), Historial V2 (barra partida), Cuál V2 (la frase).
- DECIDIDO Wil 07:02:39Z: Pagos V1, Mover V1 (ilustración OK según Fable), Historial V2, Cuál V1 con rayas de V2 (MV=3). Paquete a020185c. Propuesto además: shHist como Historial V2, grupo PRO y álbum como antes, Por día con número grande y filas.
- RONDA 2 (Wil 07:16:17Z): aprobó shHist como Historial V2, el grupo del PRO y el álbum como antes, y Por día con el número grande y filas. «Tal cual» = después de App, salvo lo que digan los skills o Fable. Por Fable: la dona con una deuda va como antes y Otros lleva «Lo gastado» sin caja. Paquete 260a08fa (FILAS/HERO en mock.js).
- Pendiente de Wil: el sí a pasar a filas Siguiente paso, Camino, Sus datos del gasto del año, Lo que te llega y Sus datos de una deuda;  Las pestañas (2×2 de Hoy, cajas dentro de tarjetas) quedan para después.
- DIBUJO de Mover: Wil eligió MONEDAS (tarjeta, 07:29:40Z). Día y noche (noche_nueva.convertir) en 6dd8af9b, dibujo-mover/. Pasado a App. wallet_mini se queda en Por día.
- RONDA 3 (Wil 07:33Z): aprobó Por día. Fable a ciegas eligió FILAS en las cinco hojas, aunque Wil se inclina por las cajitas; préstamo HV=3; Otros OV=4 con texto nuevo «de {amount} que gastaste en total». Espera el sí de Wil. Va en el commit siguiente a 6dd8af9b (ronda3/).
- DECIDIDO 07:41:27Z: filas en las cinco, préstamo HV=3, Otros OV=4 (el texto nuevo espera el sí). Siguiente paso «tallado»: .big tras h3 = 14 px arriba y 16 abajo (Fable de acuerdo). Pasado a App.
- RONDA 3 (Wil 07:41:27Z): «hagamos las líneas»: las 5 hojas a filas; préstamo encabezado 3. Otros opción 4: Wil se inclina pero pidió opinión; su texto espera el sí. Dibujo de Mover: Monedas (07:29:40Z).
- TALLADO (Wil 16:24:38Z aprobó Siguiente paso v2 y pidió revisar todo): medido con tinta, norma 12 px (spec 6m.2). Solo Siguiente paso estaba apretado (6,4 px). Número sin cajita con rótulo arriba sube a 12 px; préstamo y Por día igual (Fable a ciegas). Commit 766b43c6, LEEME «Tallado», CSS tallado/tallado-arreglo.css. Pasado a App vía coordinadora.
- OTROS texto aprobado (Wil 17:52:09Z): ES «de {amount} que gastaste en total», EN «of {amount} you spent in total» (aprobado en tarjeta 18:41:24Z); clave sugerida bg_de_total. LEEME commit siguiente a 766b43c6.
