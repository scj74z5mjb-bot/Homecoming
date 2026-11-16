---
name: v8-ronda4-accesos
description: Ronda 4 del rediseño v8 (12 nov 2026): accesos redondos de «Vidrio» en Deudas, Tu plata y Progreso; medidas, página entregada y tarjeta que espera voto
metadata:
  type: project
  modified: 2026-11-12T05:48:42.433Z
---

- Pedido de Wil 12 nov 05:11:31Z (cmsg_0133ZathTTJuAGqCPyYETvPGGCQvHskLuG4stUTwuFXHcy): «me gusta la B [Vidrio con accesos redondos] pero exploremos en otras páginas que impacto tendrían… quiero saber antes de darte el si final».
- ENTREGADA 12 nov 05:40Z. Página: https://claude.ai/artifact/BnCU9YAkVBBtDvC8TiWT77 (fuente `/mnt/project-files/diseno/v8-piloto/ronda4/accesos-vidrio.html`; imágenes con `pagina-accesos-img.py` desde `ronda4/capturas/`: `vidrioacc-*` = sin accesos en esas pestañas, `vidrioaccpest-*` = con). Maquetas del agente de Opus (`vidrio-accesos-pestanas.css` + `accesos-pestanas.js`; sección «Ronda 4» de `MEDIDAS.md`), revisadas por Fable; la página la revisó revisor-entrega con otro modelo.
- Accesos y costo (440 y 320 px, igual): Deudas «Ver deuda por deuda» + «Agregar una deuda», tarjetas bajan 72 px; Tu plata «Anotar a mano» + «Agregar un gasto del año», 134 px; Progreso «Tus logros» (8 de 26) + «Historial de pagos» (5), 128 px. A 320 × 568 con accesos no se ve ninguna tarjeta sin bajar. Competencia: Tu plata negritas 10→12; Progreso acciones 2→4. Los 6 accesos abren lo mismo que su fila; ninguna frase cambia; «+» y «›» no se ven en los círculos.
- Defecto conocido: en Tu plata la etiqueta de dos líneas tiene más interlineado (el `span` del «+»); corregir al construir.
- Opinión de Fable (cambió al verlas; antes dijo «Hoy y Deudas»): solo en Hoy; segunda mejor, Progreso.
- DECIDIDO por Wil 12 nov 05:49Z (mensaje cmsg_0133ZathTTJuAGqCPyYETvPGDcytx4Dbih3fbd3sggyHVt y toque en la tarjeta): accesos redondos SOLO EN HOY. Mismo mensaje, con captura de Hoy de noche: «arregla bien los espacios negativos que veo mucho espacio desperdiciado». Rondas 5 y 6: ver [[v8-ronda5-espacios]].
- Wil 05:48:16Z no entendió «Ver deuda por deuda» como acceso encima de la lista («¿es para verlas en carrusel o en lista?»). Respondido: abre la hoja «Lo que debés, deuda por deuda» (anillo con la parte de cada deuda; claves `tot_*`). Propuesta dicha: si hay accesos en Deudas, dejar ese botón en la franja y subir solo «Agregar una deuda» (pide maqueta; un acceso solo no se probó).
- Fuera de alcance, existen también sin accesos (mostrar a Wil con maqueta): Tu plata «tight» a 320, aviso de la franja en tinta oscura sobre índigo que toca la cifra; Tu plata vacía, «Anotá lo básico…» oscuro sobre índigo; de noche el círculo del acceso casi no se distingue del fondo (1,15:1; se leen icono y etiqueta); el ejemplo «base» muestra un próximo pago con fecha pasada.

**Why:** evita rehacer la ronda y volver a preguntar lo ya votado.
**How to apply:** leer la tarjeta antes de seguir. Después del voto va el pase escrito de [[v8-ronda3-vidrio]]. Decisiones en [[v8-rediseno-direccion]].
