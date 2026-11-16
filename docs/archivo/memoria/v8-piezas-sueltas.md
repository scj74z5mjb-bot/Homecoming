---
name: v8-piezas-sueltas
description: v8 (12 nov 2026): familia de la confirmación, la burbuja del recorrido y el aviso de abajo; qué espera voto de Wil y qué quedó como en la 7.114
metadata:
  type: project
  modified: 2026-11-12T22:18:45.442Z
---

Decidido por el hilo de diseño el 12 nov ~22:20Z y avisado al hilo «Construir la v8 en rama nueva» (pedido de la directora 21:59Z). Medido a 440 px, de día y de noche, con `/mnt/project-files/diseno/v8-piloto/piezas-sueltas.js`.

- CONFIRMACIÓN (`#confirm`, «¿Quitar…?», «¿Borrar todo?»): no se toca hasta el voto de Wil. Hoy es crema de día sobre la hoja oscura. Va en tarjeta con la familia «hojas sobre hojas», tres opciones con nombre completo: «Confirmación crema, encima (como hoy)», «Confirmación oscura, encima», «Confirmación dentro de la hoja».
- BURBUJA DEL RECORRIDO: se queda como en la 7.114 (crema de día, oscura de noche; «Siguiente» en índigo). El recorrido (W6) lleva maqueta y voto aparte.
- AVISO DE ABAJO (toast): en la 7.114 es del color contrario al tema (tinta de día, crema de noche), no crema. Se queda así. Defecto que trae Vidrio: de día, sobre una hoja oscura, queda sin borde (1,10:1). Arreglo medido: filo claro de 1 px, `vidrio-aviso.css` (4,28:1). Wil lo tiene que ver antes de que el constructor lo meta.
- Ojo técnico: `ask()` devuelve una promesa que no se resuelve hasta contestar; en Playwright va dentro de llaves (`pg.evaluate(() => { ask(...); })`) o el script se cuelga. `lib.js` esconde `#toast` en las capturas.

**Why:** el hilo que construye tenía tres piezas sin regla y esperaba esta decisión.
**How to apply:** no dar por aprobado el color de la confirmación ni el filo del aviso sin voto de Wil. Ver [[v8-arte-y-orden]], [[v8-mover-funciones]].
