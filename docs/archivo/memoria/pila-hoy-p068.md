---
name: pila-hoy-p068
description: P068 pila de Hoy con dibujos por tipo de deuda: spec 6ai y v7.91 construida en proto/v791 (2 nov); qué falta y qué decidió App
metadata:
  type: project
---

Diseño pasó el paquete 2 nov 13:55Z (rama claude/investigacion-finerd @ 904d35f9, SPEC-PROPUESTA-pila.md, final/dia|noche, recortes.json). Wil aprobó forma A (01:58:54Z), dibujos «listo aprobado todo» (09:18:33Z), «Cada mes» (09:28:19Z).
v7.91 en proto/v791 (sale de proto/v790): spec 6ai ced58974+9938ed6b, dibujos 2d06fb41 (herramientas/pila_v791.py: recorta a lo que la banda muestra, WebP q85, 1,48 MB; app 8,4→10,4 MB), código 29efd73b, caché v7.91 221fc377, prueba de otro agente pruebas/v791/pila.py 3e17b7b5 (falla con v7.90, 318 ok), une v7.90 en e3388c18.
Decisiones de App: banda 118 px como la maqueta (92 px con body.compacta para que «Ya pagué» quepa a 320×568); recorte con margin-top calc((a−p)·74.6667% + p·alto); la salida es una copia quieta y ese redibujo va sin el fundido.
Tarjeta a Wil 2 nov ~14:05Z (cmsg_0133ZathTTJuAGqCPyYETvPG1jUoUJtjMunExbDEEERf4c): 3 preguntas abiertas, recomendada «las 3 recomendadas» (máx. 2 bordes, mismo dibujo para dos deudas del mismo tipo, deshacer sin animación). Construido con la recomendada.
Revisor (2 nov): H1 parcial, H2 compacta, H5 Safari 15: arreglados (1afadc84, 7648ef0d, 8dee08e1). 15:50Z q24 halló que la pila (z-index 3) tapaba nav.tabs a 320×568: spec 6ai.1.4 + `.pila{isolation:isolate}` f1118dd8. hoytest cards_order: fallaba desde el 1 nov por el paso «agui» (reloj real), arreglado fd53581c. Falta: casos parcial/compacta/nombre_largo/pestanas en pila.py (otro agente), fotos para Wil. Subir después de v7.88→v7.89→v7.90.
**Why:** spec antes que código; nada a Wil sin revisión.
**How to apply:** si Wil elige otra opción en la tarjeta, cambia 6ai.1/6ai.2/6ai.4 y pila.py. Ver [[v790-ronda-chica]].
2 nov 17:40–17:55Z SUBIDAS a beta-prueba con Wil «ok si se mueve bien, sigamos adelante entonces» (17:38:29Z, cmsg_0133ZathTTJuAGqCPyYETvPG3E96cJ88xmsaNgeRQAzAUJ): v7.88 997edfcd, v7.89 f8848c80, v7.90 4db7f23d, v7.91 117f21db (merge --no-ff de cada proto; presupuesto.html fuera; prueba-cal y netlify quedan). Cada una verificada con curl: sw.js, noindex, presupuesto 404, x-hc-boveda en /api/sync/x, md5 de index igual a la rama. Scripts /tmp/claude-0/v787s/subir.sh y verificar.sh. Humo en vivo 440/320 sin errores.
