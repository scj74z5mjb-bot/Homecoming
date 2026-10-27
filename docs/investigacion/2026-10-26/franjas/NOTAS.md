# Arte de las tarjetas grandes (26 oct)

Pedido de Wilmer (21 oct 20:18:18Z): 4 opciones para Deudas y 4 para Tu plata, en hi-res, tan lindas como Hoy; quitar el reloj de arena y la billetera que se corta. Weave aprobado con tarjeta (26 oct 15:34Z, 40 créditos).

- Prompts: `prompts-opciones.json` (D1–D4 Deudas, T1–T4 Tu plata). Modelo de imagen de Weave, 2K, pedido 4:3 (salen de 2400×1792, 1,339); referencias: ventana de Hoy (día), casa (día) y, en T4, la billetera.
- Salidas (2400×1792): `/mnt/project-files/diseno/franjas-26oct/opciones/`. En la tarjeta a 440 px, con el recorte de hoy: `/mnt/project-files/diseno/franjas-26oct/tarjetas/`.
- `swap.py`: pone una imagen en la tarjeta sin tocar index.html.
- Revisión (revisor-entrega, 26 oct): el modelo puso el tema más abajo de lo pedido. Con el recorte de hoy solo D4 se ve entera; D1, D2 y D3 necesitan acercar el arte (recorte de la imagen, sin dibujar: `/mnt/project-files/diseno/franjas-26oct/encuadre/`, cajas en píxeles: D1 240,358–2160,1792; D2 240,520–1920,1774; D3 480,663–1920,1738; T1 600,896–1800,1792). La franja de Tu plata es corta: T1 acercada y T2, T3 tal cual muestran parte; T4 no muestra la billetera. Colores fuera de paleta: maderas café (D3, T1, T2), naranjas saturados en T3, gradas gris-arena en D4; nada de verde. D3 tiene dos arcos tipo «((» en el puente.
- Solo hay versión de día; la noche se hace después, solo de las elegidas.
- Hojas para Wilmer: `deudas-en-la-tarjeta.jpg`, `tu-plata-en-la-tarjeta.jpg`.

## Ventana de Hoy de noche
- La raya gruesa venía del arte: la jamba derecha quedó durazno. `jamba_noche.py` la recolorea (v2), pero Wilmer pidió regenerar (26 oct 15:36Z: «esas líneas están bien mal pintadas»).
- Regenerada con tarjeta (15:36:37Z, «Dos versiones», 10 créditos), desde el día aprobado y la noche aprobada como guía. Versión 1: la jamba siguió durazno y el fondo salió papel, se descarta. Versión 2: jamba azul y contornos limpios, pero el azul del telón y los cerros sale más grisáceo (telón #465BA7 contra #2A53B1) y el reflejo del sol en el agua sale borroso. Marco, sol y taza en el mismo lugar. Comparación: `hoy-noche/reflejo-aprobada-vs-nueva.jpg`.
- `fondo_transparente.py` le quita el fondo blanco (42,4 % transparente, igual que la aprobada: 42,6 %). Resultado: `/mnt/project-files/diseno/franjas-26oct/hoy-noche/regenerada/noche-2-transparente.png`.

## Tu plata: 4 opciones más (26 oct, 16:18Z)
Wil (16:15Z): «probemos el chorreador, si no me gustara, buscamos algo… un fondo que no necesariamente tenga que ser tico… que llene el espacio de esa tarjeta». 16:17Z: «apruebo y dame todas plus el chorreador».
- T5 repisa, T6 matas, T7 flores, T8 bahía. Prompts en `prompts-opciones.json`.
- T6 y T8 traían el dibujo muy abajo; la franja mostraba casi solo la ventana. Se acercaron (cajas en `encuadres_T`). Quedan a 1200×896 y en la tarjeta se estiran a 1320 px: un poco más blandas.
- Recomendada: repisa (llena la franja de borde a borde sin acercar). Espera la elección de Wil.

## Ventana de noche: arreglos de la revisión (26 oct, 16:40Z)
- El revisor midió que noche-4 seguía con la jamba durazno (5 px CSS a 440, sin los contornos). `jamba_franja.py` la recolorea al azul del postigo, solo en las filas donde está cerrada por tinta a los dos lados, más dos puntitas sueltas dentro de la franja (29.437 px, x 1830–1870, y 297–1331 de 2400×1792). No dibuja nada.
- `fondo_transparente.py` se comía la línea crema de arriba de la ventana (pegada al fondo por la esquina). Ahora lo que una apertura de 6 px quita y tiene grosor medio ≤ 12 px vuelve a ser dibujo (22.688 px). Fila 308: 100 % opaca (antes 0 %).
- Final: `final/hoy-ventana-noche.png` = noche-4 → jamba_franja → fondo_transparente. Copia anterior en `hoy-noche/hoy-ventana-noche-v1-con-jamba.png`.

## Repisa sin monedas (26 oct, 16:35–16:45Z)
Wil 16:35Z: «no tiene sentido tener monedas en una repisa… son detalles que humanamente no tienen sentido». Las monedas venían de mi prompt de T5 («some holding coins»). Lección: en arte de «lo que te queda», nada de dinero suelto donde no tiene sentido; pensar si la escena es creíble.
- T5b (edición general): no sirvió. T5c (frascos nombrados por lugar): sin monedas. Papel corregido por canal (solo color). Archivo: `opciones/T5c-repisa-papel.png`.

## Chanchito, repisa de noche y 3 ventanas (26 oct, 16:43–16:55Z)
- Repisa: la maceta vacía de la 2.ª repisa pasa a chanchito de barro (T5d). Papel corregido por canal. Noche hecha con el chorreador de noche como referencia de estilo. Finales: `final/tuplata-repisa-dia.png` y `-noche.png` (2400×1792, sin recorte; la franja ya cae en la 2.ª repisa).
- Los «bordes blancos en el puro límite a la derecha» (captura de Wil 16:42Z) eran el halo de `fondo_transparente.py`: el píxel del borde guardaba el color claro del fondo con alfa parcial. Ahora toma el color del dibujo más cercano. En las tarjetas a 440: 0 píxeles claros (min>150) en el borde derecho, en las cuatro ventanas.
- `franja_clara.py`: recolorea una franja clara vertical encerrada por oscuro a los dos lados (canto de postigo o jamba), con x dados.
- Ventanas A, B, C en `hoy-noche/opciones-27/`; hoja `hoy-noche/ventana-4-opciones.jpg`.
- Cadena exacta de `final/hoy-ventana-noche.png` («la de ahora»): noche-4.png → jamba_franja.py → fondo_transparente.py (con apertura para líneas y sin halo, 16:49Z); md5 286cd8bc9684898c34e357ac105f3f6f. `franja_clara.py` no se usó en esta; solo en A y B.
- Revisión de esa versión (16:5xZ): lista para App. Queda: la cresta del cerro a la derecha del sol es tinta oscura (parece una grieta); en la aprobada es blanca. Viene de noche-4 y de A, B y C. Decidir con Wil. Cuña crema de 659 px en la esquina alféizar-marco, fuera de lo que se ve.

## Revisión final y entrega (26 oct, ~17:35Z)
- Repisa día y noche: listas (sin monedas a 1:1; día y noche calzan; 0 verde; sin letras). Los discos morados del 4.º estante leen como lentejas.
- Ventana A: lista. `restos_ventana_a.py` quitó tres restos fuera de la franja (dos tapas crema del canto del postigo y una cuña de fondo blanco; 565 px). Cadena: ventana-A.png → franja_clara.py 2122 2160 → fondo_transparente.py → restos_ventana_a.py.
- Queda para Wil: la cresta del cerro a la derecha del sol es tinta oscura (en la aprobada vieja era blanca). Viene de la A tal como la eligió.

## Corrección (27 oct, 00:35Z)
Wil: «Esa carreta nunca la aprobé». La carreta salió de leer «sigamos con tus recomendaciones» (escrito en otro hilo) como aprobación. Deudas vuelve a estar abierta: 4 opciones en `/mnt/project-files/diseno/franjas-26oct/deudas-elegir-de-nuevo.jpg`. App avisada de no integrarla.

## Deudas: matas de interior (27 oct, ~01:55Z)
- Wil eligió las matas (01:15:21Z) y dejó el frasco con monedas del piso (01:43:43Z «Dejarlo»; queda 533 px bajo la franja).
- Noche hecha con el chorreador de noche como referencia de estilo. Revisión independiente: lista. Día y noche calzan (0,0); 0 verde; sin letras; `.fr-reloj` sin bordes raros a 440 y 320. Pared de noche #2B375D contra tarjeta #272E3D (más azul arriba; el fundido lo tapa). Contraste tinta/pared 1,22:1, igual o mejor que lo aprobado. Mota lavanda de 14 px en una hoja de día recoloreada al índigo de al lado.
- Finales: `final/deudas-matas-dia.png` y `-noche.png`. Enviado a App por la directora.
