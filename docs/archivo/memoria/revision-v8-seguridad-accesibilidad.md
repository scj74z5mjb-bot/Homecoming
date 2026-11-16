---
name: revision-v8-seguridad-accesibilidad
description: Revisión de seguridad y accesibilidad de la v8 (14 nov 2026, acbce98b): nada bloquea; cómo se midió y qué quedó pendiente
metadata:
  type: project
  modified: 2026-11-14T08:42:41.918Z
---

Informe: `/mnt/project-files/revision/2026-11-14-v8-seguridad-accesibilidad.md`; guiones en `revision/2026-11-14-v8-seg-acc-guiones/` (axe-core 4.10.2 se instala aparte con npm en el scratchpad).

- Nada bloquea la beta. Pendiente: A1 contraste del botón «Ver con datos de ejemplo» (4,39:1, `--fl-vidrio` en v8/css/34-bienvenida-flotando.css:5), A2 «Cuánto del camino llevás» de 34 px de alto (v8/css/01-corredor.css:75), S1 sin CSP en netlify.toml, S2 la función del calendario sin tope de creación, S3 CSV sin neutralizar `=`. C1 FB_PHONE: Wil, 14 nov 09:37:34Z (cmsg_0133ZathTTJuAGqCPyYETvPGQ3iWycmCLG7WYU8txW4dka), a «¿es tu número personal? cualquiera lo puede leer»: «si todo bien» — leído como «sí, y está bien que quede público»; no volver a pedirlo.
- A3 (el revisor la halló): la bienvenida «Objetos flotando» se mueve sin fin y sin pausa, falla WCAG 2.2.2 nivel A (v8/js/15-bienvenida-flotando.js:107). «Reducir movimiento» no cuenta para 2.2.2. Toca diseño aprobado (fila 28): decide Wil.
- La hoja SÍ tiene nombre: openSheet pone aria-labelledby (index.html:4624); no leer solo el HTML fijo.
- axe da contraste «sin decidir» sobre el vidrio de la v8: el contraste se mide en píxeles (captura con texto y sin texto, `pix.cjs` + `pix.py`), sin contar texto tapado por una hoja (elementFromPoint).
- XSS se prueba sembrando HTML en nombres y recorriendo hojas (`audit.cjs`); `mutante.cjs` con esc() roto lo hace fallar.
- Para recorrer hojas: recargar con el localStorage guardado antes de cada toque; si no, Armá tu plan queda abierto tras recargar y tapa las pestañas.

**Why:** la próxima revisión antes de `main` no tiene que rehacer el método ni repetir lo que ya pasó.
**How to apply:** volver a correr los guiones sobre la rama unida (con la fila 33, el deslizador: revisar WCAG 2.5.7) y en WebKit/iPhone, que no se comprobó. Ver [[v8-construir-rama]].
