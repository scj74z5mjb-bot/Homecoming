---
name: v8-ronda5-espacios
description: Rondas 5 y 6 del rediseño v8 (12 nov 2026): espacios de 32 px bajo la franja en «Vidrio» (aprobado por Wil) y el «?» de ayuda en la barra de arriba (aprobado: solo el «?»)
metadata:
  type: project
  modified: 2026-11-12T06:32:38.942Z
---

- RONDA 5, pedido de Wil 12 nov 05:49:47Z: «arregla bien los espacios negativos que veo mucho espacio desperdiciado». ENTREGADA 06:33Z: https://claude.ai/artifact/MC4CaSAsJ5bTBS22WruPGJ (fuente `/mnt/project-files/diseno/v8-piloto/ronda5/espacios-vidrio.html`; imágenes con `ronda5/img5.py`; capturas `ronda5/capturas/antes-…` y `despues-…`).
- Hecho por el agente de Opus en `vidrio-espacios.css` (se inyecta al final; no toca `vidrio.css` ni `vidrio-accesos.css`): una regla, 32 px entre lo último de la franja y lo primero de la hoja (antes 92; 88 a 320). La primera tarjeta sube 60 px a 440 y 56 a 320 en las cuatro pestañas. El desvanecido se cuenta desde la última línea blanca (pleno hasta 8 px, crema a 96 px). Detalle y scripts en la sección «Ronda 5 · espacios» de `MEDIDAS.md`; `con-servidor.sh` levanta la 8114 solo mientras corre un script.
- Punto débil: rótulo gris del primer bloque de vidrio de día 4,64–4,69:1 (antes 4,77–4,90; mínimo 4,5). Capas de desenfoque con «Ya pagué» abierta: 3 (tope). Arreglos posibles si hace falta margen: bajar el fin del desvanecido de 96 a 80 px; primer bloque sin vidrio; oscurecer la tinta suave (cambia un token, decide Wil).
- El mismo archivo trae dos arreglos de Tu plata «tight» y vacía (frase de ayuda de la franja ahora en blanco y debajo del rótulo; «Anotar lo básico» debajo de esa frase). NO se le han mostrado a Wil: van como decisión aparte, con las capturas `antes/despues-plata-tight-320-dia` y `…-vacio-320-dia`.
- DECIDIDO por Wil (tarjeta, 12 nov 06:34:54Z): «Sí, 32 px». Es la base para las pantallas que siguen. Revisión: maquetas del agente revisadas por Fable; la página no tuvo otra revisión.
- RONDA 6, idea de Wil 06:30:14Z (cmsg_0133ZathTTJuAGqCPyYETvPGMR5FP1fY8T9TgoVriLupWS): «el como funciona esta pantalla podríamos ponerlo en un signo de pregunta arriba». Hoy es la fila `door('tour', t('ct_help'), …)` al final de las 4 pestañas (spec 6m.11, v7.63). Fable opinó que sí (riesgo: un «?» sin texto se entiende menos; probar con 5 personas; 44 px de toque). Wil 06:31:08Z: «dale». ENTREGADA 06:47Z: https://claude.ai/artifact/5uWwRVfZSxwCD7E5yic5zq (fuente `ronda6/ayuda-vidrio.html`, `ronda6/img6.py`). Agente de Opus: `vidrio-ayuda.css` + `ayuda.js` (mueve el botón que ya existe delante del engranaje; texto como nombre accesible), sección «Ronda 6 · ayuda arriba», `prueba6.js`, `contraste6.py`, `falla6.js`. Medidas: 44 × 44 px cada ícono, 8 px entre ellos; contraste 7,36:1 día, 9,36:1 noche; páginas −68 px (Hoy, Deudas) y −53 px (Tu plata, Progreso); mismo recorrido y mismos pasos (4, 3, 2, 5); el «?» no sale en hojas, Ajustes, bienvenida ni Armá tu plan. Usa `:has()` (no comprobado en Safari). DECIDIDO por Wil (tarjeta, 06:47:02Z): «Solo el «?»». Pendiente al construir: actualizar antes el spec 6m.11 y sumar al plan de pruebas con 5 personas la pregunta «¿qué creés que hace el «?»?» (avisado a la directora). Ronda 7: ver [[v8-ronda7-hojas-detalle]].

**Why:** evita rehacer las rondas y mezclar decisiones.
**How to apply:** una decisión a la vez ([[v8-plan-pantallas]]). Ver [[v8-ronda4-accesos]].
