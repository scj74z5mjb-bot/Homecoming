---
name: canoa-casa-bienvenida
description: Canoa de la casita de la bienvenida (3 nov): qué se cambió, cómo se integró, estado y qué espera
metadata:
  type: project
  modified: 2026-11-03T22:03:02.203Z
---
Pedido de Wil 3 nov 20:33Z: «el tech de zinc tiene un bajante pero no hay canoa». Coordinadora: mostrarle a Wil antes de pasar nada a App.

- La casita = WEBP.houseBase (bienvenida, con mecedora/arbusto/agave encima por HOUSE_L) y WEBP.house (respaldo de houseArt y logro). En la app (fc758482) house y las piezas son el mismo archivo de día y de noche; houseBase de noche era casi idéntico al de día (23 px, debajo del arbusto). La entrega usa un solo archivo para los dos.
- Weave (40 créditos): elegida la corrida f03b3561 (fondo de día). La de noche y la de house no sirvieron.
- Integración: docs/investigacion/2026-11-03/canoa/ (rama claude/investigacion-finerd, último commit 0ef6e850). Paso 1 casa_canoa.py (dibujo de Weave con el color ajustado y el recorte arreglado). Paso 2 zona_canoa.py: fuera del alero y del bajante vuelve el píxel original aprobado. Sin ese paso, Weave cambiaba azulejos y planta. house = original + cambio de la base.
- Lecciones: el relleno crema de la canoa casi tiene el color del papel, así que el recorte se saca de la línea tinta (relleno por inundación), no del color. Sobre fondo oscuro, la línea corrida 1 px deja una rayita clara: el script la filtra.
- Imágenes: /mnt/project-files/diseno/canoa-3nov/.
- CERRADO (4 nov 00:47Z): la canoa de la casita vieja NO se usa. Wil: «Esta está bien, entonces no hay nada que cambiar». Se refería a la casa de la bienvenida viva (proto/v772-sobre-766), que ya trae una canoa plana con bajantes en las puntas. La directora le pidió a App fecha para la v7.72 (P010).
- Lección: antes de arreglar un dibujo de la app, ver si hay un reemplazo aprobado o en camino (PENDIENTES, spec, ramas proto/). Relacionado: [[pila-mas-dibujos]].
