---
name: v8-letra-plus-jakarta
description: v8 (Wil 13 nov 2026 15:30Z): Bricolage Grotesque sale de toda la app; cifras grandes y nombre «homecoming» del logo pasan a Plus Jakarta Sans; medidas y archivos
metadata:
  type: project
  modified: 2026-11-13T16:04:15.988Z
---

Wil, 13 nov 15:30:03Z (cmsg_0133ZathTTJuAGqCPyYETvPG1QFVGQQzLDkR41FYAmE7h2): «Los números de una vez podemos cambiarlos… Ese bricolage grotesque no va. Entonces busca números que ya sean afines… al Plus Jakarta Sans». Antes, 15:19Z: el nombre «homecoming» también debe ir en la letra recta. Cambia lo aprobado con Vidrio (cifras en Bricolage). Tablero lo anotó como P132.

- Cómo: una sola regla. En la maqueta todo lo que usa `--cr-num` (cifras grandes, `.brand`, fichas con número) pasa a `'PJS v8'`. Archivo: `/mnt/project-files/diseno/v8-piloto/tanda4/cifras-pjs/cifras-pjs.css`. La letra embebida ya trae ₡ y cifras tabulares (comprobado con fontTools).
- Medido (`cifras.js`, `datos/`): 90 de 90 con la letra nueva (9 tamaños, 4 pestañas y «Ya pagué», nombres normales y largos, solo de día). Visto fallar con `FALLA=1` (el monto de «Ya pagué» no cabe a 320).
- Plus Jakarta Sans es más ancha: «₡140,000» 303 px (antes 278). El dato grande de Hoy se achica solo: a 320 queda en 64 px (antes 68); con «₡5,550,000», 54 px a 320 (antes 58) y 60 px a 360 (antes 66); a 440 no cambia (`sonda.js`).
- La coma queda más suelta (dibujo de la letra); sin ajustar.
- La revisión halló que la coma bajaba hasta 1 px del rótulo «TU PRÓXIMO PAGO»: el dato grande lleva 12 px abajo en vez de 4 (9 px libres a 440, 360 y 320; `tinta.py`).
- Fila 26 de PASE-V8.md; hilo que construye avisado 16:25Z. Wil tiene el antes y después en https://claude.ai/artifact/7Ks1nTBtCSoa5SHZzQAjw8; falta que comente el detalle.
- CONSTRUIDO por el hilo que construye (17:54Z, commit 5e364df8, spec 6v8.1 fila 27): Bricolage ya no va embebida; `pruebas/v8/cifras.cjs` 552 de 552 (bienvenida, Armá tu plan paso 5, «Ya pagué», anillo, 4 pestañas, 9 anchos, día y noche, ES y EN). Cambió sin voto, y lo vi bien: 12 px bajo la cifra de horas de la bienvenida; marca con −.04em bajo 360 px y −.045em bajo 340 px. La coma suelta («6 ,654») sigue esperando a Wil.
- El logo: la directora pidió mostrar el logo completo antes y después (el nombre es parte del Logo 01). Hecho en la página.
- Las páginas nuevas para Wil ya no usan Bricolage en sus títulos.

**Why:** Wil dijo que Bricolage «desentona» con la letra recta de «Tu ritmo. Tu plan.».
**How to apply:** no volver a proponer Bricolage ni otra letra con curvas para títulos o cifras. Ver [[v8-bienvenida-primera-pantalla]], [[v8-objetos-weave]].
