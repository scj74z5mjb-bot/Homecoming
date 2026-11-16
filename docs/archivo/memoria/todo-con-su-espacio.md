---
name: todo-con-su-espacio
description: Regla de diseño de Wil (13 nov 2026 03:30Z): nada pegado; todo elemento con su espacio, mínimo 8 px medido; y pidió seguir proponiendo ideas fuera de lo esperado
metadata:
  type: feedback
---

- Wil, 13 nov 2026 03:30:33Z (cmsg_0133ZathTTJuAGqCPyYETvPGDJ9ZHWVp726YXLUKCpM1zn): en «Ya pagué» vio «el cuadrito… pegando con el texto de arriba» y dijo: «Quiero que todo tenga siempre su espacio, por más pequeño que sean los píxeles, siempre un pequeñito espacio».
- Medido: 4 px entre el título y el cuadrito de color, en los 9 anchos, día y noche. Arreglo en la maqueta: `tanda1/hojas-con-campos/hc-campos.css`, última regla (`h3+.yp-n{margin-top:12px}`), queda en 12 px. Prueba: `tanda1/hojas-con-campos/espacio.js` (mínimo 8 px; falló en 18 casos, pasa después).
- Wil vio el antes y el después: «Quedó apenas, super» (13 nov 03:59:16Z). `medir.js` de «Ya pagué» después: 180 de 180.
- Comprobación general: `v8-piloto/espacio-lib.js` (función `pegados`); ejemplo `tanda1/hojas-con-campos/espacio-todo.js` (`SIN_ARREGLO=1` la hace fallar con el defecto que vio Wil). Hojas con campos: 396 casos, 0 pares a menos de 8 px (04:51Z). Las 4 pestañas y la barra (`tanda3/espacio/espacio-pestanas.js`): 288 casos, 0 pares (04:59Z). Dentro de un mismo control (dibujo y rótulo de un botón) el mínimo es 4 px. Falta correrla en bienvenida, Armá tu plan, Ajustes, hoja del total y gasto del año.
- Regla que se mide (escrita en `tanda1/LEEME-AGENTES.md` y en PASE-V8 sección 6): ninguna cosa con fondo, borde o dibujo queda a menos de 8 px de un texto o de otra cosa distinta; se mide la tinta, no solo la caja; cada hoja lleva esa comprobación.
- Mismo mensaje: «Seguí… pensando opciones outside of the box, porque es lo que nos ha tenido innovando. Quiero que sigamos innovando, cambiando». Le gustó la propuesta de un solo «Anotar». Quiere propuestas nuevas de orden, no solo pasar pantallas a Vidrio.

**Why:** Wil revisa las imágenes con detalle y un elemento pegado le resta confianza; el criterio de la v8 es orden.
**How to apply:** medir el espacio en cada maqueta antes de mostrarla; al entregar una familia, traer también una propuesta de orden nueva, dibujada, con antes y después y con voto. Ver [[v8-paginas-en-curso]], [[v8-mover-funciones]].
