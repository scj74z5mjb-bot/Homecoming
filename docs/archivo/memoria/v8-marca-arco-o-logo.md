---
name: v8-marca-arco-o-logo
description: v8 (14 nov 2026): forma final del logo decidida por Wil (pieza albaricoque volteada y pellizco en la barra), medidas, íconos -v3 ya dibujados, dónde está cada cosa y la regla para no repetir el error del arco
metadata:
  type: project
  modified: 2026-11-14T02:00:33.147Z
---

- FORMA FINAL (Wil): «Logo de hoy, volteado» (hilo de diseño, 14 nov 01:38:30Z, cmsg_0133ZathTTJuAGqCPyYETvPGECdT1MTK1ENLa92yFUUGoB: «es el de en medio que me gusta que parece una h») con «Pellizco en la barra» (tarjeta, 01:59:00Z, cmsg_0133ZathTTJuAGqCPyYETvPGJpYErW7XD5B8oehgbbRTZN). El pellizco lo pidió él (01:40:57Z): alguien vio «dos barras nada más».
- MEDIDAS: `.brand i:before` (barra 12 × 30) `border-radius:3px 3px 6px 3px` (antes 3px); `.brand i:after` (pieza 12 × 18) `3px 8px 3px 3px` (antes 3px 3px 8px 3px). Tamaños, colores y nombre no cambian. Marca grande de la página dos de «Tus horas» = eso por 5,5.
- DÓNDE: PASE-V8.md filas 28 y 30; `/mnt/project-files/diseno/v8-piloto/tanda4/revelacion/marca-final.css` (la forma sobre la maqueta `opciones.html`, que dibuja un arco que NO se usa); `pagina-marca/` (`capturar-pellizco.js`, `iconos.py`, `m-pellizco-*.png`, `m-iconos.png`). Página v4 (no vigilada): https://claude.ai/artifact/RdkA4zJtKPVUcTGEXDDJYz.
- ÍCONOS: `pagina-marca/iconos-barra/icon-{180,192,512,maskable-512}-v3.png`, dibujados con el método del ícono en uso (`docs/investigacion/2026-10-29/icono/css_marca.py` y `finales.py`); `iconos.py` comprueba antes que con los radios viejos reproduce los `-v2` con 0 píxeles distintos; maskable radio 0,277 de 0,40. Wil vio los íconos en la página antes de tocar la tarjeta.
- AVISADOS 14 nov 02:00Z: hilo que construye (se levantó la espera de la marca grande) y la directora. Falta de ellos: spec y CLAUDE.md antes del código, `apple-touch-icon`, `rel="icon"`, manifest, `CORE` y `CACHE` de `sw.js`. Un iPhone con la app ya instalada no cambia el ícono solo (quitar y agregar; cuidado con los datos: `docs/investigacion/2026-10-29/icono/PARA-APP-icono.md`). No comprobado en iPhone ni Safari.
- La marca al final de «El camino a casa» (reacomodo de Deudas, `.rc-marca`) usa todavía la forma vieja: cambiarla si gana esa propuesta.
- ERROR MÍO que originó esto: la maqueta de «La h es la puerta» dibujó un arco y le dije a construcción que era el logo sin medirlo; Wil votó viendo el arco.

**Why:** una maqueta redibujó una pieza aprobada y nadie la comparó con el original.
**How to apply:** toda marca o arte aprobado que una maqueta reproduce se compara con el original (medidas o píxeles) antes de mostrarla. Wil itera la marca en vivo: mostrar variantes rápido, con opinión propia y la del revisor. Ver [[v8-revelacion-tus-horas]], [[wil-riesgo-e-innovacion]], [[v8-reacomodo-por-area]].
