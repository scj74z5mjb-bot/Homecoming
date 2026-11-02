# Tarjetas apiladas (P068) e ícono (P050) · 1 nov 2026

Pedidos: P068 (Wil, 31 oct 01:52:25Z, tarjetas apiladas con imágenes de Weave) y P050 (Wil, 29 oct 20:56:42Z, ícono con la estética de hoy).

- `maq_pila.py`: maquetas sobre la app real (beta-prueba v7.87, `git show origin/beta-prueba:app/index.html`), 440×956 DPR 3, día y noche. Reemplaza solo `#view .focus-card`. Opciones A (bordes), B (con nombre), C (abanico) y los cuadros del pago con la A. El arte es el que ya está en la app (tarjetas, casa, llaves, ventana); no se dibujó nada.
- `med.py`: medidas a 440 y 320 (cuánto baja «Anotar un pago extra», bordes contra la orilla, scroll horizontal).
- `home.py`: pantalla de inicio simulada con las opciones del ícono. `icono/`: recortes del arte aprobado sobre papel #F6F1E7.
- `pagina/`: la página para Wil (fotos en `pagina/f/`). Copia en /mnt/project-files/diseno/pila-icono-1nov/.
- Nada de Weave gastado: espera la tarjeta de Wil.

## Después del revisor (1 nov, 23:15–23:21Z)
- El ícono (P050) ya estaba decidido: DECISIONES ICONO-A (Wil, 29 oct 21:49:22Z, la «H» de la app sobre papel) y construido en la v7.81 de beta-prueba. Se sacó la pregunta del ícono de la página; solo falta que Wil quite la app del inicio y la ancle otra vez desde Safari. Las fotos del ícono quedan en `icono/` como historia.
- La página queda con una pregunta (la forma de la pila). Weave tiene luz verde (DECISIONES LUZ-VERDE-WEAVE); los dibujos se hacen después de elegir la forma, con el botón «Aprobar» de cada gasto.
- «Pagado ✓» reusa `yv_row_paid` (ya existe en ES y EN). El cuadro 2 ya no muestra «Ya pagué» en la tarjeta que se va.
- Medidas solo a 440 en Chromium: A +18 px de bordes, B +130 px sobre la A, C +10 px; esquinas de C a 10 px de la orilla a 440 y 320. La franja de la maqueta mide 118 px fijos; a 320 eso infla las medidas.
- Página publicada: https://claude.ai/artifact/9eZEuYrJZjJMxxGF5w5Be7
- `sheet.py`: arma hojas de contacto de las fotos para mirarlas.

## Weave (2 nov)
- Wil eligió «A · Pila con bordes» (tarjeta, 2 nov 01:58:54Z).
- Prompts en `prompts-pila.json` (tarjeta, préstamo, cuotas; el texto común va primero). Referencias de estilo: ventana de Hoy y tarjetas (día), subidas a un archivo de Figma propio para tener una URL que Weave pueda leer (las URLs de Figma duran poco: se piden de nuevo antes de correr).
- Cotización de Weave: 10 créditos por dibujo a 2K, 4:3 (7 a 1K). Tarjeta «Aprobar, 30 créditos» enviada a Wil. No se gastó nada todavía.
- 2 nov ~02:45Z: los 3 dibujos salieron (weave/*.png, 2400×1792). Revisor (02:47Z, el grande, high): sin verde, sin letras ni números; la tarjeta de crédito se ve poco (índigo sobre índigo) y los círculos del calendario son finos; detalles chicos (azulejo que falta, marco de la ventana). Arreglos sin gastar: recorte de la franja (tarjeta 50% 66%, cuotas 50% 60%), deuda de ejemplo «Licuadora a cuotas» (calza con el dibujo), «Ver los 4 pagos» en esa foto, y la página dice lo que no salió bien. Página v2 publicada en el mismo enlace. La página vieja (A, B, C y el ícono) queda en el historial de git.

## Ronda 2 (2 nov, 03:30Z en adelante)
- Pedido de Wil (03:30:45Z): «cambia la tarjeta de crédito y el préstamo, busca otros renders, podrías hacer un juego de 4 imágenes por categoría así las vamos rotando». Aprobó 110 créditos (03:41:37Z).
- 11 dibujos nuevos: t1–t4 (tarjeta), p1–p4 (préstamo), c2–c4 (cuotas; la cocina de la ronda 1 es la cuarta). Prompts en `prompts-pila-ronda2.json`, corridas en `runs-ronda2.json`, WebP en `weave/ronda2/` (PNG 2400×1792 en /mnt/project-files/diseno/pila-icono-1nov/weave/ronda2/).
- Maqueta: `WEAVE=2 OUT=r2 python3 maq_pila.py` desde la carpeta con `app/` y `art/` (art/r2_*-day.webp a 1200 px; t1 recortado a x≤1984 por una franja de papel). Los recortes usados están en `POS` dentro del script.
- Fallas: t1 no muestra la tarjeta (solo billetera) y trae marco; t4 banca café y tarjeta de ~15 px; p2 la moto se pierde abajo; cuotas rotando no calzan con lo comprado.
- Revisión regla 12 hecha antes de mostrar; arreglos de texto aplicados.
