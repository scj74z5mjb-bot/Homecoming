# Peso de index.html (v7.64 de beta-prueba): medidas

Medido el 20 oct 2026 (UTC). Todo en Chromium 1194 de este contenedor; nada se probó en un iPhone.
Copia entregada (fuera de esta carpeta): `/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/peso/copia/index.html`, md5 `3148f31b63263357dbe11025c54d0985`, 4.402.472 bytes.

## 1. Antes y después

| | antes | después | cambio |
|--|--:|--:|--:|
| index.html sin comprimir | 6.006.800 | 4.402.472 | −1.604.328 (−26,7 %) |
| gzip nivel 6 | 4.151.801 | 2.962.222 | −1.189.579 (−28,7 %) |
| gzip nivel 9 | 4.151.412 | 2.961.850 | −28,7 % |
| brotli calidad 5 | 3.606.769 | 2.652.545 | −26,5 % |
| brotli calidad 11 | 3.564.924 | 2.612.405 | −26,7 % |
| imágenes decodificadas (suma de los 102 WebP) | 3.992.762 | 2.789.516 | −30,1 % |
| imágenes en base64 | 5.323.812 | 3.719.484 | −30,1 % |

Lo que Netlify manda de verdad (gzip, medido con un servidor local que comprime a nivel 6): 4.172.850 → 2.977.022 bytes de transferencia con cabeceras. No sé si Netlify usa gzip o brotli ni a qué nivel para este archivo: no pude verlo (ver sección 7).

Carga de la primera visita con la red **emulada** (CDP, servidor local con gzip, service worker bloqueado, mediana de 3 corridas; no es 4G real):

| perfil | llega el HTML completo (antes → después) | app lista (DOMContentLoaded) |
|--|--|--|
| lenta, 1,6 Mbps y 150 ms | 21,0 s → 15,0 s | 21,3 s → 15,3 s |
| buena, 9 Mbps y 40 ms | 3,8 s → 2,7 s | 4,1 s → 2,9 s |

Ojo: la app no pinta nada útil hasta que baja todo el archivo, porque el `<script>` va al final y el JS espera a todo el HTML. El primer pintado (FCP) sale a 0,3 s, pero es solo la cabecera vacía.

## 2. Inventario del peso (detalle en `inventario.csv`)

| parte | bytes | % del archivo |
|--|--:|--:|
| JS: código | 381.365 | 6,3 |
| JS: textos I18N (es + en) | 119.547 | 2,0 |
| JS: SVG del tarrito (`JAR`) | 77.716 | 1,3 |
| CSS | 72.809 | 1,2 |
| JS: `ART` (SVG de respaldo) | 13.941 | 0,2 |
| JS: `SHAPES` | 9.048 | 0,2 |
| HTML | 4.420 | 0,1 |
| **Total** | **6.006.800** | 100 |

Las imágenes: todas ya son WebP, 7 claves en lossless (clock, envelope, mug, plant, receipt-día, scale, cards) y el resto con pérdida con canal alfa (VP8X+ALPH+VP8). Ninguna trae metadatos (EXIF, XMP, ICC: 0 bytes). Quitar metadatos no ahorra nada.
Base64 pesa 4/3 de lo decodificado: 5.323.812 contra 3.992.762 bytes. Con gzip esa diferencia casi desaparece.

Las 20 piezas más pesadas (suman 2.223.948 bytes en base64, 41,8 % de todas las imágenes):

| # | pieza | px | formato | base64 | decod. | % index | mostrada (px CSS) |
|--|--|--|--|--:|--:|--:|--|
| 1 | house.day | 1200x900 | con pérdida | 155.324 | 116.492 | 2,59 | no se usa (respaldo) |
| 2 | house.night | 1200x900 | con pérdida | 155.324 | 116.492 | 2,59 | no se usa (respaldo) |
| 3 | houseBase.day | 1200x900 | con pérdida | 140.180 | 105.134 | 2,33 | 340 |
| 4 | houseBase.night | 1200x900 | con pérdida | 140.072 | 105.052 | 2,33 | 340 |
| 5 | umbrella.night | 1200x900 | con pérdida | 127.240 | 95.430 | 2,12 | 96 |
| 6 | tendedero.day | 1200x900 | con pérdida | 111.616 | 83.710 | 1,86 | 96 |
| 7 | calendar.night | 1200x900 | con pérdida | 111.328 | 83.494 | 1,85 | 96 |
| 8 | umbrella.day | 1200x900 | con pérdida | 111.272 | 83.454 | 1,85 | 96 |
| 9 | tendedero.night | 1200x900 | con pérdida | 109.428 | 82.070 | 1,82 | 96 |
| 10 | door.night | 1200x900 | con pérdida | 106.400 | 79.800 | 1,77 | 260 |
| 11 | calendar.day | 1200x900 | con pérdida | 102.784 | 77.086 | 1,71 | 96 |
| 12 | sunrise.night | 1200x900 | con pérdida | 100.268 | 75.200 | 1,67 | 612 (tablet; 470 en iPhone) |
| 13 | wings.night | 1200x900 | con pérdida | 99.124 | 74.342 | 1,65 | 96 |
| 14 | wallet.night | 1200x900 | con pérdida | 96.960 | 72.718 | 1,61 | 498 (tablet; 382 en iPhone) |
| 15 | hourglass.night | 1200x900 | con pérdida | 95.720 | 71.790 | 1,59 | 518 (tablet; 398 en iPhone) |
| 16 | wings.day | 1200x900 | con pérdida | 94.688 | 71.014 | 1,58 | 96 |
| 17 | key.night | 1200x900 | con pérdida | 93.676 | 70.256 | 1,56 | 96 |
| 18 | calc.night | 1200x900 | con pérdida | 91.048 | 68.286 | 1,52 | 96 |
| 19 | wallet.day | 1200x900 | con pérdida | 90.856 | 68.140 | 1,51 | 498 (tablet; 382 en iPhone) |
| 20 | door.day | 1200x900 | con pérdida | 90.640 | 67.978 | 1,51 | 260 |

**`app/stk/`** (aparte del index): 26 archivos de 960×960, 1.781.462 bytes en total (46.592 a 106.078 cada uno). No se bajan con la app: el navegador los pide solo al abrir un sticker de cerca y `sw.js` los guarda entonces.

**Qué baja el teléfono la primera vez** (leyendo `sw.js`, caché `homecoming-v7.64`): al instalarse hace `fetch('./')` (el index.html completo, 6.006.800 bytes) y `addAll` de `guia.html`, `encuesta.html`, `manifest.webmanifest` y 4 iconos PNG (7.909 + 8.021 + 11.915 + 10.868 bytes; las dos páginas pesan 9.257 y 3.604, el manifiesto 756). Total de la instalación: unos 6,06 MB sin comprimir más lo que mande el navegador por la página misma. El código del `sw.js` no pide los `stk/` hasta que se abre un sticker.
Pregunta abierta: la página se baja una vez al abrir y el service worker la pide otra vez al instalarse. Si el navegador la revalida con ETag (304) no se paga dos veces; si no, sí. No lo pude medir (sección 7).

## 3. A qué tamaño se muestra cada imagen de verdad

Medido en la app, no leído del CSS: por cada pantalla (bienvenida, 5 pasos de onboarding, 4 pestañas, 14 hojas, Armá tu plan en 7 pasos, tarrito en 6 niveles, tarjeta de pago hecho) leí el ancho real de cada `<img>` a 440×956 (DPR 3), a 768 y a 1280 de ancho, 652 imágenes en total. `tamanos_mostrados.csv` tiene el resultado por clave.

| uso | ancho mostrado (px CSS) | px de imagen a DPR 3 | tamaño real del archivo |
|--|--|--|--|
| `.card-art`: calc, calendar, cards (hojas), envelope, key, lamp, mug, piggy, receipt, tendedero, umbrella, wings | 96 | 288 | 1200 (12,5 veces más) |
| `.onb-art`: cards (Armá tu plan), door, houseBase | 340, 260 y 340 | 1020, 780 y 1020 | 1200 |
| franjas: sunrise (Hoy), hourglass (Deudas), wallet (Tu plata) | 470 / 398 / 382 en iPhone; 612 / 518 / 498 en tablet | 1410 / 1194 / 1146 (y más) | 1200: ya están **por debajo** de 3× |
| tarrito (`jar*`) | 190 | 570 | 460: ya por debajo de 3× |
| stickers `stk_*` en el álbum | 118 a 127 (170 en tablet) | 354 a 381 | 288: ya por debajo de 3× |
| sticker de cerca | 320 | 960 | primero el de 288, luego `stk/stk-NN.webp` de 960 |
| piezas de la casa (silla, arbusto, agave) y moneda | 44, 75, 40 y 26 | 132, 225, 120 y 78 | 151, 264, 135 y 96 |

Lo que dijiste de 1320 px (440 × 3) vale para las franjas; las imágenes de 96 px CSS necesitan solo 288. Ese es el mayor desperdicio: 12 claves, casi todas con 60–127 KB cada versión, para mostrarse en 96×72 px CSS.
Redondeé los anchos hacia arriba (`ceil`): con `round`, la silla de la casa (44 px) quedaba en 2,99×. Lo corregí y repetí toda la medición.

## 4. Pruebas de recompresión (detalle en `pruebas.csv`: 1.381 filas)

Para cada una de las 102 imágenes: WebP calidad 80, 85 y 90 al tamaño original (Pillow 12.3, método 6); si el original era lossless, también lossless otra vez; reescalado a 2×, 3× y 4× del ancho mostrado con calidad 80, 85 y 90 (y lossless a 3× y 4× para los lossless); una segunda tanda con calidad 95 y 98 y anchos de 5×, 6× y 8×; el control a 1×; y quitar metadatos.

Medida: SSIM estándar (Wang 2004: ventana gaussiana 11×11, sigma 1,5, K1 = 0,01, K2 = 0,03) escrito en `scripts/medidas_lib.py`, sin librerías de imagen. Original y candidata se llevan al mismo ancho, **3× el ancho mostrado** (o el original si 3× pasa de su tamaño), se pegan sobre el color de tarjeta de la app (claro #FBF8F1, oscuro #272E3D) y se compara en los píxeles donde hay dibujo (alfa > 8, ensanchado 5 px; si no, el fondo vacío sube el número). Además se mide el SSIM del canal alfa. La cifra que decide es la menor de las dos. También anoto PSNR y el peor 1 % local.

Resumen por tipo de prueba (suma de las filas, bytes decodificados):

| prueba | n | antes | después | cambio | cuántas llegan a SSIM ≥ 0,98 |
|--|--:|--:|--:|--:|--:|
| nativo q80 | 102 | 3.992.762 | 3.692.920 | −7,5 % | 75 |
| nativo q85 | 102 | 3.992.762 | 4.025.174 | +0,8 % | 90 |
| nativo q90 | 102 | 3.992.762 | 4.462.686 | +11,8 % | 100 |
| nativo lossless | 13 | 121.762 | 117.784 | −3,3 % | 13 (idéntico en píxeles) |
| 2× q80 / q85 / q90 | 60 | 2.766.756 | 1.140.802 / 1.268.146 / 1.462.502 | −59 / −54 / −47 % | 2 / 3 / 6 |
| 3× q80 / q85 / q90 / q95 / q98 | 36 | 1.650.600 | 569.014 / 627.754 / 719.538 / 873.912 / 1.012.594 | −66 / −62 / −56 / −47 / −39 % | 12 / 17 / 21 / 21 / 22 |
| 4× q80 / q85 / q90 / q95 / q98 | 24 | 1.349.090 | 423.664 / 466.048 / 531.690 / 636.088 / 732.702 | −69 / −65 / −61 / −53 / −46 % | 12 / 14 / 17 / 17 / 18 |
| 5× q80 / q90 / q98 | 22 | 1.201.312 | 400.728 / 503.484 / 700.412 | −67 / −58 / −42 % | 16 / 18 / 20 |
| 6× q80 / q90 / q98 | 22 | 1.201.312 | 499.102 / 628.674 / 885.934 | −58 / −48 / −26 % | 20 / 21 / 22 |
| 8× q80 / q90 / q98 | 22 | 1.201.312 | 719.130 / 913.244 / 1.293.284 | −40 / −24 / +8 % | 22 / 22 / 22 |
| lossless a 3× / 4× | 7 / 5 | 63.580 / 39.364 | 222.860 / 73.706 | +251 / +87 % | todas (idéntico en píxeles al reescalado) |
| quitar metadatos | 102 | 3.992.762 | 3.992.762 | 0 % | 102 |

(Cada fila suma solo las imágenes a las que se les probó esa configuración; las de 3× en adelante son las que se pueden reescalar. Todas las filas están en `pruebas.csv`.)

Lo que enseñan estas cifras:
- Las imágenes ya vienen comprimidas a algo parecido a calidad 80: recomprimir al mismo tamaño ahorra poco (q80: −7,5 %) y q85 incluso agranda.
- La ganancia grande es reducir las de 96 px CSS. A 2× casi nunca llegan al 0,98; a 3× solo la mitad; las de noche son las más difíciles (el trazo claro sobre fondo oscuro pierde color con el submuestreo 4:2:0), así que varias necesitan 5× a 8× para llegar. Aun así bajan entre −45 % y −90 %.
- Los lossless (planos, sin degradados) pesan mucho más si se pasan a lossy a otro tamaño o se reescalan: `cards.3x_lossless` pesa 87 KB contra los 12 KB del original. Se dejan en lossless.

## 5. Qué se cambia, pieza por pieza

Regla (script `06_construir.py`): para cada imagen se elige la prueba de menos bytes que cumple las tres cosas: SSIM ≥ 0,98; ancho ≥ 3× del ancho mostrado (o el original, sin reescalar); y bytes menores que los de antes. Las 10 piezas que ningún código usa no se tocan. Con ese criterio:

- 31 reescaladas (21 de las de 96 px; `door` ×2 y `coin` ×2; y `houseBase`, `house_bush` y `house_chair`, día y noche), 61 recomprimidas y 10 sin cambio (las que ningún código usa).
- Por grupo (bytes decodificados antes → después): tarjetas de 96 px y otras reescaladas, 1.348.702 → 459.064 (−66 %); piezas de la casa reescaladas, 252.570 → 185.224 (−27 %); tarrito (20 imágenes) recomprimidas, 838.576 → 721.842 (−14 %); stickers (26) recomprimidos, 480.702 → 417.104 (−13 %); franjas y otras, 567.220 → 518.254 (−9 %); casa recomprimida 249.996 → 233.032 (−7 %).
- Mínimo de SSIM entre las elegidas: 0,98001. 14 de las 92 están entre 0,980 y 0,981 (calendar.night, coin.day, door.night, houseBase.night, key.night, lamp.day y .night, piggy.day, stk_debtall, stk_ess, stk_extra5, stk_h173, wings.day y .night): están en el borde de la regla, no por encima con margen.
- PSNR mínimo de las elegidas con pérdida: 31,3 dB (wings.day). El peor 1 % local baja a 0,82 en envelope.night: hay zonas pequeñas más afectadas que el promedio.
- El tamaño con que se pinta cada imagen no cambió en ninguna de las 652 mediciones antes y después (mismo ancho y alto en pantalla).
- Todo lo que reduje queda en 3× o más del ancho mostrado, medido en la app copiada (la menor relación medida es 3,00×). Lo que ya estaba por debajo de 3× (tarrito 2,4×, stickers 1,7 a 2,3×, franjas 1,96 a 2,6×) no se reescaló, solo se recomprimió.

Tabla completa (ancho mostrado en px CSS; SSIM = la cifra que decide):

| pieza | mostrada | px | acción | bytes | cambio | SSIM |
|--|--|--|--|--|--|--|
| calc.day | 96 | 1200x900 → 480 px | reescalada 5x_q80 | 65,604 → 20,858 | -68 % | 0.98513 |
| calc.night | 96 | 1200x900 → 768 px | reescalada 8x_q80 | 68,286 → 37,832 | -45 % | 0.98435 |
| calendar.day | 96 | 1200x900 → 384 px | reescalada 4x_q90 | 77,086 → 22,060 | -71 % | 0.98188 |
| calendar.night | 96 | 1200x900 → 480 px | reescalada 5x_q85 | 83,494 → 26,364 | -68 % | 0.98039 |
| cards.day | 340 | 1200x900 → 1200 px | recomprimida nativo_lossless_m6 | 12,226 → 11,862 | -3 % | 1.0 |
| cards.night | 340 | 1200x900 → 1200 px | recomprimida nativo_lossless_m6 | 11,990 → 11,612 | -3 % | 1.0 |
| chair.day | — | 1152x768 → 1152 px | recomprimida nativo_q80 | 56,184 → 41,392 | -26 % | 0.9876 |
| chair.night | — | 1152x768 → 1152 px | recomprimida nativo_q80 | 61,206 → 45,734 | -25 % | 0.98541 |
| clock.day | — | 1200x900 → 1200 px | sin cambio  | 10,770 → 10,770 | +0 % | — |
| clock.night | — | 1200x900 → 1200 px | sin cambio  | 11,572 → 11,572 | +0 % | — |
| coin.day | 26 | 96x95 → 78 px | reescalada 3x_q80 | 3,856 → 2,760 | -28 % | 0.98083 |
| coin.night | 26 | 96x95 → 78 px | reescalada 3x_q85 | 3,856 → 3,038 | -21 % | 0.98239 |
| domino.day | — | 1200x900 → 1200 px | sin cambio  | 46,160 → 46,160 | +0 % | — |
| domino.night | — | 1200x900 → 1200 px | sin cambio  | 47,496 → 47,496 | +0 % | — |
| door.day | 260 | 1200x900 → 780 px | reescalada 3x_q90 | 67,978 → 45,850 | -33 % | 0.98376 |
| door.night | 260 | 1200x900 → 780 px | reescalada 3x_q85 | 79,800 → 44,742 | -44 % | 0.98001 |
| envelope.day | 96 | 1200x900 → 288 px | reescalada 3x_q80 | 8,070 → 6,068 | -25 % | 0.98757 |
| envelope.night | 96 | 1200x900 → 288 px | reescalada 3x_q80 | 7,800 → 5,884 | -25 % | 0.98513 |
| hourglass.day | 518 | 1200x900 → 1200 px | recomprimida nativo_q80 | 64,932 → 62,426 | -4 % | 0.98861 |
| hourglass.night | 518 | 1200x900 → 1200 px | recomprimida nativo_q80 | 71,790 → 68,582 | -4 % | 0.99073 |
| house.day | — | 1200x900 → 1200 px | recomprimida nativo_q80 | 116,492 → 108,956 | -6 % | 0.99014 |
| house.night | — | 1200x900 → 1200 px | recomprimida nativo_q80 | 116,492 → 108,956 | -6 % | 0.98965 |
| houseBase.day | 340 | 1200x900 → 1020 px | reescalada 3x_q80 | 105,134 → 75,612 | -28 % | 0.9816 |
| houseBase.night | 340 | 1200x900 → 1020 px | reescalada 3x_q80 | 105,052 → 75,496 | -28 % | 0.98047 |
| house_agave.day | 40 | 135x135 → 135 px | recomprimida nativo_q80 | 8,506 → 7,560 | -11 % | 0.98718 |
| house_agave.night | 40 | 135x135 → 135 px | recomprimida nativo_q80 | 8,506 → 7,560 | -11 % | 0.98672 |
| house_bush.day | 75 | 264x223 → 225 px | reescalada 3x_q80 | 12,780 → 10,282 | -20 % | 0.98354 |
| house_bush.night | 75 | 264x223 → 225 px | reescalada 3x_q80 | 12,780 → 10,282 | -20 % | 0.98247 |
| house_chair.day | 44 | 151x100 → 132 px | reescalada 3x_q80 | 8,412 → 6,776 | -19 % | 0.99213 |
| house_chair.night | 44 | 151x100 → 132 px | reescalada 3x_q80 | 8,412 → 6,776 | -19 % | 0.99048 |
| jarE.day | 190 | 460x649 → 460 px | recomprimida nativo_q80 | 21,266 → 18,746 | -12 % | 0.99443 |
| jarE.night | 190 | 460x649 → 460 px | recomprimida nativo_q80 | 23,836 → 20,930 | -12 % | 0.99344 |
| jarF.day | 190 | 460x649 → 460 px | recomprimida nativo_q80 | 66,888 → 58,126 | -13 % | 0.9821 |
| jarF.night | 190 | 460x649 → 460 px | recomprimida nativo_q80 | 66,278 → 57,270 | -14 % | 0.9816 |
| jarL1.day | 190 | 460x649 → 460 px | recomprimida nativo_q80 | 33,778 → 29,462 | -13 % | 0.99079 |
| jarL1.night | 190 | 460x649 → 460 px | recomprimida nativo_q80 | 37,628 → 32,380 | -14 % | 0.99095 |
| jarL2.day | 190 | 460x649 → 460 px | recomprimida nativo_q80 | 35,682 → 30,922 | -13 % | 0.98957 |
| jarL2.night | 190 | 460x649 → 460 px | recomprimida nativo_q80 | 39,526 → 33,776 | -15 % | 0.98685 |
| jarL3.day | 190 | 460x649 → 460 px | recomprimida nativo_q80 | 42,570 → 37,136 | -13 % | 0.98786 |
| jarL3.night | 190 | 460x649 → 460 px | recomprimida nativo_q80 | 45,758 → 39,604 | -13 % | 0.98724 |
| jarL4.day | 190 | 460x649 → 460 px | recomprimida nativo_q80 | 45,398 → 39,606 | -13 % | 0.98745 |
| jarL4.night | 190 | 460x649 → 460 px | recomprimida nativo_q80 | 48,654 → 41,910 | -14 % | 0.98565 |
| jarL5.day | 190 | 460x649 → 460 px | recomprimida nativo_q80 | 49,224 → 41,708 | -15 % | 0.98468 |
| jarL5.night | 190 | 460x649 → 460 px | recomprimida nativo_q80 | 52,450 → 44,314 | -16 % | 0.98479 |
| jarL6.day | 190 | 460x649 → 460 px | recomprimida nativo_q80 | 51,002 → 43,174 | -15 % | 0.98339 |
| jarL6.night | 190 | 460x649 → 460 px | recomprimida nativo_q80 | 52,912 → 45,154 | -15 % | 0.98345 |
| jarL7.day | 190 | 460x649 → 460 px | recomprimida nativo_q80 | 52,020 → 44,350 | -15 % | 0.98305 |
| jarL7.night | 190 | 460x649 → 460 px | recomprimida nativo_q80 | 53,656 → 45,636 | -15 % | 0.98273 |
| jarLid.day | 190 | 460x167 → 460 px | recomprimida nativo_q80 | 9,082 → 7,972 | -12 % | 0.98555 |
| jarLid.night | 190 | 460x167 → 460 px | recomprimida nativo_q80 | 10,968 → 9,666 | -12 % | 0.98973 |
| key.day | 96 | 1200x900 → 384 px | reescalada 4x_q85 | 64,016 → 15,552 | -76 % | 0.98138 |
| key.night | 96 | 1200x900 → 576 px | reescalada 6x_q80 | 70,256 → 23,340 | -67 % | 0.98042 |
| lamp.day | 96 | 1200x900 → 384 px | reescalada 4x_q90 | 47,116 → 12,950 | -73 % | 0.98098 |
| lamp.night | 96 | 1200x900 → 576 px | reescalada 6x_q85 | 50,548 → 18,494 | -63 % | 0.98052 |
| mug.day | 96 | 1200x900 → 288 px | reescalada 3x_q85 | 8,172 → 7,044 | -14 % | 0.98157 |
| mug.night | 96 | 1200x900 → 1200 px | recomprimida nativo_lossless_m6 | 8,100 → 7,824 | -3 % | 1.0 |
| piggy.day | 96 | 1200x900 → 480 px | reescalada 5x_q80 | 62,898 → 19,842 | -68 % | 0.98001 |
| piggy.night | 96 | 1200x900 → 576 px | reescalada 6x_q80 | 65,404 → 25,028 | -62 % | 0.98299 |
| plant.day | — | 1200x900 → 1200 px | sin cambio  | 6,852 → 6,852 | +0 % | — |
| plant.night | — | 1200x900 → 1200 px | sin cambio  | 7,212 → 7,212 | +0 % | — |
| receipt.day | 96 | 1200x900 → 288 px | reescalada 3x_q80 | 7,222 → 6,760 | -6 % | 0.98653 |
| receipt.night | 96 | 1200x900 → 288 px | reescalada 3x_q80 | 17,220 → 6,954 | -60 % | 0.98744 |
| scale.day | — | 1200x900 → 1200 px | sin cambio  | 10,952 → 10,952 | +0 % | — |
| scale.night | — | 1200x900 → 1200 px | sin cambio  | 10,824 → 10,824 | +0 % | — |
| stk_debt1.day | 320 | 288x288 → 288 px | recomprimida nativo_q85 | 17,514 → 14,534 | -17 % | 0.98166 |
| stk_debtall.day | 320 | 288x288 → 288 px | recomprimida nativo_q85 | 19,600 → 16,044 | -18 % | 0.98051 |
| stk_ess.day | 320 | 288x288 → 288 px | recomprimida nativo_q85 | 18,792 → 15,892 | -15 % | 0.98062 |
| stk_extra1.day | 320 | 288x288 → 288 px | recomprimida nativo_q85 | 16,010 → 13,270 | -17 % | 0.98189 |
| stk_extra5.day | 320 | 288x288 → 288 px | recomprimida nativo_q85 | 17,700 → 14,588 | -18 % | 0.98096 |
| stk_fund0.day | 320 | 288x288 → 288 px | recomprimida nativo_q85 | 15,748 → 12,814 | -19 % | 0.98309 |
| stk_fund1.day | 320 | 288x288 → 288 px | recomprimida nativo_q85 | 13,942 → 11,580 | -17 % | 0.98254 |
| stk_fund2.day | 320 | 288x288 → 288 px | recomprimida nativo_q90 | 15,158 → 14,464 | -5 % | 0.99333 |
| stk_fund3.day | 320 | 288x288 → 288 px | recomprimida nativo_q85 | 16,960 → 14,122 | -17 % | 0.98195 |
| stk_h1038.day | 320 | 288x288 → 288 px | recomprimida nativo_q90 | 19,734 → 18,592 | -6 % | 0.98675 |
| stk_h173.day | 320 | 288x288 → 288 px | recomprimida nativo_q85 | 18,000 → 14,758 | -18 % | 0.98076 |
| stk_h2076.day | 320 | 288x288 → 288 px | recomprimida nativo_q90 | 18,050 → 17,202 | -5 % | 0.98903 |
| stk_h346.day | 320 | 288x288 → 288 px | recomprimida nativo_q90 | 18,852 → 18,114 | -4 % | 0.98955 |
| stk_h40.day | 320 | 288x288 → 288 px | recomprimida nativo_q90 | 18,896 → 18,106 | -4 % | 0.9883 |
| stk_h519.day | 320 | 288x288 → 288 px | recomprimida nativo_q90 | 18,818 → 18,090 | -4 % | 0.98957 |
| stk_h8.day | 320 | 288x288 → 288 px | recomprimida nativo_q90 | 18,850 → 18,156 | -4 % | 0.98934 |
| stk_ontime1.day | 320 | 288x288 → 288 px | recomprimida nativo_q85 | 18,716 → 15,946 | -15 % | 0.98342 |
| stk_ontime12.day | 320 | 288x288 → 288 px | recomprimida nativo_q85 | 20,326 → 17,276 | -15 % | 0.98316 |
| stk_ontime2.day | 320 | 288x288 → 288 px | recomprimida nativo_q85 | 19,894 → 16,980 | -15 % | 0.98438 |
| stk_ontime3.day | 320 | 288x288 → 288 px | recomprimida nativo_q85 | 21,100 → 17,952 | -15 % | 0.98329 |
| stk_ontime6.day | 320 | 288x288 → 288 px | recomprimida nativo_q85 | 25,762 → 22,086 | -14 % | 0.98131 |
| stk_pay1.day | 320 | 288x288 → 288 px | recomprimida nativo_q90 | 19,618 → 18,894 | -4 % | 0.98887 |
| stk_plan.day | 320 | 288x288 → 288 px | recomprimida nativo_q90 | 20,592 → 19,696 | -4 % | 0.98627 |
| stk_s_dec.day | 320 | 288x288 → 288 px | recomprimida nativo_q80 | 18,392 → 13,306 | -28 % | 0.98335 |
| stk_s_double.day | 320 | 288x288 → 288 px | recomprimida nativo_q80 | 16,936 → 12,336 | -27 % | 0.98388 |
| stk_s_early.day | 320 | 288x288 → 288 px | recomprimida nativo_q80 | 16,742 → 12,306 | -26 % | 0.98605 |
| sunrise.day | 612 | 1200x900 → 1200 px | recomprimida nativo_q80 | 64,734 → 61,750 | -5 % | 0.99176 |
| sunrise.night | 612 | 1200x900 → 1200 px | recomprimida nativo_q80 | 75,200 → 71,850 | -4 % | 0.99319 |
| tendedero.day | 96 | 1200x900 → 288 px | reescalada 3x_q90 | 83,710 → 17,368 | -79 % | 0.98307 |
| tendedero.night | 96 | 1200x900 → 288 px | reescalada 3x_q90 | 82,070 → 16,988 | -79 % | 0.98103 |
| umbrella.day | 96 | 1200x900 → 288 px | reescalada 3x_q90 | 83,454 → 15,280 | -82 % | 0.98169 |
| umbrella.night | 96 | 1200x900 → 384 px | reescalada 4x_q85 | 95,430 → 21,120 | -78 % | 0.98153 |
| wallet.day | 498 | 1200x900 → 1200 px | recomprimida nativo_q80 | 68,140 → 64,414 | -5 % | 0.99292 |
| wallet.night | 498 | 1200x900 → 1200 px | recomprimida nativo_q80 | 72,718 → 70,808 | -3 % | 0.99545 |
| window.day | — | 1536x1024 → 1536 px | sin cambio  | 49,602 → 49,602 | +0 % | — |
| window.night | — | 1536x1024 → 1536 px | sin cambio  | 53,556 → 53,556 | +0 % | — |
| wings.day | 96 | 1200x900 → 384 px | reescalada 4x_q80 | 71,014 → 15,224 | -79 % | 0.98062 |
| wings.night | 96 | 1200x900 → 480 px | reescalada 5x_q85 | 74,342 → 21,664 | -71 % | 0.98015 |

## 6. Verificación de la copia

Chromium 1194 (`/opt/pw-browsers/chromium-1194/chrome-linux/chrome`), 440×956, DPR 3, movimiento reducido (para que la casa y el carrete no muevan las capturas), día y noche.

- Errores de consola, de página y de red: 0 en el original, 0 en la copia, en los dos esquemas. 111 imágenes revisadas por esquema (bienvenida, 5 pasos, 4 pestañas, 14 hojas, 7 pasos de Armá tu plan, 6 niveles del tarrito): 0 rotas (`complete` y `naturalWidth` > 0) en ambos.
- Capturas antes y después: bienvenida, Hoy (viewport y página entera), Deudas, Tu plata y Progreso, de día y de noche (en `capturas/`). Cada par con su comparación lado a lado y diferencia ×8 en `capturas/comparaciones/`, y las cifras en `capturas/comparacion.csv`.

| par | SSIM de la captura entera | PSNR | píxeles que difieren > 8 |
|--|--:|--:|--:|
| bienvenida día / noche | 0,9977 / 0,9976 | 42,4 / 42,5 dB | 2,3 % / 2,2 % |
| Hoy día / noche | 0,9994 / 0,9996 | 54,3 / 54,5 dB | 0,13 % / 0,11 % |
| Deudas día / noche | 0,9998 / 0,9999 | 58,4 / 57,6 dB | 0,06 % / 0,08 % |
| Tu plata día / noche | 0,9997 / 0,9998 | 56,8 / 57,6 dB | 0,09 % / 0,08 % |
| Progreso día / noche | 0,9990 / 0,9990 | 50,0 / 49,5 dB | 0,5 % / 0,6 % |

El SSIM de la pantalla entera engaña: casi todo es texto idéntico. El de la zona del arte (caja donde difiere la copia rota del control), contra el original:

| pantalla | copia entregada | control roto a 1× |
|--|--:|--:|
| bienvenida día / noche (casa) | 0,9836 / 0,9827 | 0,8359 / 0,8398 |
| Hoy día / noche (sunrise) | 0,9924 / 0,9947 | 0,9204 / 0,9104 |
| Deudas día / noche (hourglass) | 0,9930 / 0,9947 | 0,9140 / 0,8827 |
| Tu plata día / noche (wallet) | 0,9966 / 0,9977 | 0,9317 / 0,9158 |

Con los ojos, sobre las comparaciones de bienvenida (casa) y Hoy (amanecer) y de Progreso (tarrito): no veo diferencias a la escala de la captura; la diferencia ×8 muestra solo bordes finos. Las piezas reescaladas están en `ejemplos_piezas/` (antes | después a 3×, ampliadas 2×): en las que miré (key.night, umbrella.day) el trazo se ve igual. Lo miré yo, en Chromium; falta que lo vea Wilmer en el iPhone (no comprobado en iPhone).

Pruebas del repo corridas contra la copia (copia del árbol en scratchpad; `pruebas/` del bp):

| prueba | original | copia |
|--|--|--|
| achtest | pasa | pasa, salida idéntica |
| onbtest | pasa | pasa (cambia solo un tiempo de 0,1 s a 0,06 s) |
| zoomtest | pasa | pasa, salida idéntica |
| v764test | los casos que alcanzó pasan; se corta a los 600 s | igual, mismos casos pasan y mismo corte |
| hoytest | pasa | **falla en `piggy_night_face`**, ver abajo |
| v740test, stktest | no corren: piden `arte/` y `herramientas/`, que no están en la copia del bp | igual |

`piggy_night_face` cuenta píxeles oscuros en el recorte fijo (559,200,907,465) de la imagen de 1200 px. La copia dejó `piggy.night` en 576 px y el recorte cae fuera de la imagen: 0 en vez de 2.380. Escalé el recorte y el conteo a 576 px y da 554, que son 2.405 a 1200 px: la cara (ojos y hocico) sigue ahí. Es una prueba que depende del tamaño del archivo, no un daño de la imagen. Habría que cambiarla antes de publicar esta copia.
`v740test` (la casa de la bienvenida) compara contra `arte/aprobadas/.../house-day.png` a píxel; no pude correrla. La casa base pasó de 1200 a 1020 px (3× de 340), y las piezas siguen puestas por porcentaje, pero eso no está probado con esa prueba.

## 7. Control: la medida tiene que fallar cuando debe

60 imágenes reducidas a **1×** del ancho mostrado (calidad 90). La cifra que decide salió **por debajo de 0,98 en las 60**: máximo 0,9507 (jarE.day), mínimo 0,5136. Ejemplo: `umbrella.day` a 96 px: 0,542 (contra 0,9817 la elegida a 288 px). La medida por imagen sirve.

Control de página: copia rota con `houseBase`, `sunrise`, `wallet`, `hourglass`, `umbrella`, `key`, `cards` y `door` a 1× en las dos variantes (en `copia_rota/` del scratchpad, no entregada). Mismas capturas, SSIM de la **pantalla entera** contra el original:

| pantalla | copia entregada | control roto a 1× |
|--|--:|--:|
| bienvenida día / noche | 0,9977 / 0,9976 | 0,9774 / 0,9781 |
| Hoy día / noche | 0,9994 / 0,9995 | 0,9932 / 0,9922 |
| Deudas día / noche | 0,9998 / 0,9999 | 0,9976 / 0,9967 |
| Tu plata día / noche | 0,9997 / 0,9998 | 0,9948 / 0,9936 |

Solo la bienvenida cae por debajo de 0,98. **Hoy, Deudas y Tu plata rotas siguen en 0,99 o más: la medida sobre la captura entera no detecta el daño** (casi todo es texto idéntico). En la caja del arte sí lo detecta (tabla de arriba: 0,83 a 0,93 la rota contra 0,98 a 0,998 la copia entregada). Por eso la medida que sirve es la de cada imagen y la de la zona del arte, no la de la pantalla entera. (Progreso no cambia en la rota porque el tarrito y los stickers no se tocaron.)

## 8. Lo que no se puede bajar sin que se note

- **Franjas (sunrise, wallet, hourglass)**: a 440 con DPR 3 piden 1.146 a 1.410 px de imagen y tienen 1200; ya están justas o cortas. Solo se pudo recomprimir a q80: −4 %. Si se reduce a 3×, quedarían por debajo del tamaño que necesita el iPhone.
- **Stickers del álbum (288 px) y tarrito (460 px)**: están a 1,7× y 2,4× de lo mostrado a DPR 3. No se pueden reducir, solo recomprimir (−13 % y −14 %).
- **Los lossless** (cards, envelope, mug, plant, receipt-día, scale, clock): ya son chicos; el lossless otra vez da −3 %.
- **Las piezas de noche de 96 px** necesitan hasta 5× a 8× de ancho para pasar 0,98; ahí se gana menos (−45 % a −68 %).
- **Texto y código**: 678.846 bytes (11,3 %) que no toqué. No medí cuánto se ahorraría minificando.
- Con el umbral de 0,99 en vez de 0,98 el archivo queda en 5.020.392 bytes (−16,4 %) en vez de 4.402.472 (−26,7 %): ahí está el costo de pedir más.

## 9. Lo que sí se podría bajar, y no hice (cambian contenido o código)

Todo medido con la misma regla en `politicas.csv` (build en memoria, no entregado):

| variante | sin comprimir | gzip 6 | brotli 5 |
|--|--:|--:|--:|
| 0. original | 6.006.800 | 4.151.801 | 3.606.769 |
| A. la regla pedida (copia entregada) | 4.402.472 | 2.962.222 | 2.652.545 |
| B. con margen: ≥ 4× en vez de 3× | 4.509.248 | 3.025.341 | 2.704.048 |
| C. solo recomprimir, sin reducir tamaño | 5.568.216 | 3.825.478 | 3.294.649 |
| D. estricta: SSIM ≥ 0,99 | 5.020.392 | 3.430.409 | 3.163.996 |
| E. A + quitar 10 piezas sin uso en el código | 4.062.090 | 2.712.912 | 2.433.241 |
| F. E + `night` duplicado de `day` (cambia el código) | 3.883.850 | 2.603.488 | 2.433.697 |

- **10 piezas que ningún código usa**: `clock`, `scale`, `window`, `plant` y `domino`, día y noche: 340.000 bytes en base64 (5,7 % del archivo), unos 250 KB en gzip. Busqué las claves en todo el código (incluidas las dinámicas `'stk_'+id`, `'jarL'+i`, `STK_ART`). `domino` está pendiente de decidir según CLAUDE.md. Quitarlas le toca a Wilmer.
- **`house` (día y noche, 310.648 bytes en base64)**: solo se usa si falta `houseBase` o `HOUSE_L` (`art('house')`) y como respaldo del sticker de código `debtall` (`STK_ART`), que ya tiene su propia imagen. Tiene referencias en el código, así que no la conté con las 10 de arriba; en la práctica no se dibuja nunca.
- **5 pares idénticos día = noche** (`house`, `coin`, `house_chair`, `house_bush`, `house_agave`): 200.068 bytes en base64 repetidos. Con brotli casi no pesan (los reconoce); con gzip sí. Se arreglan con `w.night||w.day` en el código.
- **AVIF** (Pillow lo trae; solo muestra de 7 piezas en `avif_muestra.csv`): `sunrise.day` 64.734 → 23.375 bytes a calidad 50 con SSIM 0,988; `houseBase.day` 105.134 → 33.996 a q60 con 0,984; `wallet.night` 72.718 → 31.441 con 0,985. Es otro formato: cambia el código (`data:image/avif`), Safari lo abre desde iOS 16 (de memoria, no lo verifiqué) y no lo probé en Chromium ni en iPhone. Habría que decidir si el piso de iOS lo permite.
- **`stk/`**: recomprimir los 26 de 960 px a q80 daría 1.781.462 → 1.531.964 (−14 %, 25 de 26 con SSIM ≥ 0,98; `pruebas.csv`, filas `stk/`). No lo apliqué: no están en el index.

## 10. Lo que no pude medir

- La carga en 4G real. Lo que medí es una red emulada en este contenedor con un servidor local.
- Cómo comprime Netlify de verdad (gzip, brotli, nivel) ni sus cabeceras de caché para index.html; `netlify.toml` no define nada.
- Si la instalación del service worker vuelve a bajar el HTML (ETag/304) o no.
- Nada en iPhone ni en Safari: ni cómo se ven las imágenes, ni la memoria al decodificarlas, ni la velocidad. Todo es Chromium de computador.
- El tiempo de decodificación en un teléfono lento.
- v740test y stktest (faltan archivos); v764test se corta a los 600 s en las dos copias.
- Otros anchos de iPhone (390, 430) y otros DPR: medí 440 con DPR 3 (lo que pediste) y 768 y 1280 con DPR 2 y 1.

## Cómo llegué aquí

- Supuse que «a 3× el ancho mostrado» es el piso de píxeles (no de bytes) y que 3 es el DPR del iPhone. Por eso las de 96 px bajan a 288 como mínimo.
- Supuse que SSIM de 0,98 en los píxeles con dibujo es lo que querías, no el de toda la imagen. Es más duro: el de la imagen entera sale 0,99 en casi todas.
- Dudo del 0,98 como regla: 14 piezas quedan pegadas al límite, y el peor tramo local baja a 0,82. Con 0,99 se ahorra bastante menos (−16 % contra −27 %). Mi voto: dejar la copia A, mirarla en el iPhone y, si no se nota, listo; si algo se ve, pasar a la variante B o D.
- Dudo de la medida de caja y de captura: la del control de página me mostró que el SSIM de pantalla entera no basta.
- Un sesgo mío: el `ceil` y los anchos de 5× a 8× lo agregué yo para alcanzar 0,98 en las de noche. No estaba en lo que pediste.

## Archivos de esta carpeta

- `inventario.csv`: cada imagen (clave, variante, formato, px, bytes base64 y decodificados, md5, duplicados, ancho mostrado), el resto del index, los 26 de `stk/` y totales.
- `pruebas.csv`: las 1.381 recompresiones (bytes antes y después, SSIM, PSNR, peor 1 %), con la columna `elegida_en_copia`.
- `seleccion.csv`: lo que se aplicó a cada una de las 102 imágenes. `politicas.csv`: pesos con otras reglas. `avif_muestra.csv`: 28 pruebas de AVIF. `tamanos_mostrados.csv`: ancho mostrado por clave. `carga_emulada.json`: la carga con red emulada.
- `capturas/`: `antes_*`, `despues_*` y `rota_*` (control) de bienvenida, Hoy, Deudas, Tu plata y Progreso, claro y oscuro, 1320×2868 (440×956 a DPR 3); `comparaciones/par_*.png` (antes | después | diferencia ×8); `comparacion.csv` y `comparacion_regiones.csv`; `verificacion_*.json` (errores de consola e imágenes rotas).
- `ejemplos_piezas/`: antes y después de cada pieza reescalada, a 3× y ampliado 2×.
- `pruebas_repo/`: salida de las pruebas del repo contra el original y la copia.
- `scripts/`: todo lo que usé, en orden (`01_` a `17_`; `common.py` y `medidas_lib.py` son las librerías). Tienen escritas las rutas del scratchpad de esta sesión; hay que cambiarlas para correrlos en otro lado. Necesitan Pillow, numpy, scipy, Playwright y node (para brotli).
