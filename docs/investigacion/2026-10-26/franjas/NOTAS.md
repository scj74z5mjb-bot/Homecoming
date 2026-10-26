# Arte de las tarjetas grandes (26 oct)

Pedido de Wilmer (21 oct 20:18:18Z): 4 opciones para Deudas y 4 para Tu plata, en hi-res, tan lindas como Hoy; quitar el reloj de arena y la billetera que se corta. Weave aprobado con tarjeta (26 oct 15:34Z, 40 créditos).

- Prompts: `prompts-opciones.json` (D1–D4 Deudas, T1–T4 Tu plata). Modelo de imagen de Weave, 2K, 4:3; referencias: ventana de Hoy (día), casa (día) y, en T4, la billetera.
- Salidas (2400×1792): `/mnt/project-files/diseno/franjas-26oct/opciones/`. En la tarjeta a 440 px, con el recorte de hoy: `/mnt/project-files/diseno/franjas-26oct/tarjetas/`.
- `swap.py`: pone una imagen en la tarjeta sin tocar index.html.

## Ventana de Hoy de noche
- La raya gruesa venía del arte: la jamba derecha quedó durazno. `jamba_noche.py` la recolorea (v2), pero Wilmer pidió regenerar (26 oct 15:36Z: «esas líneas están bien mal pintadas»).
- Regenerada con tarjeta (15:36:37Z, «Dos versiones», 10 créditos), desde el día aprobado y la noche aprobada como guía. Versión 1: la jamba siguió durazno y el fondo salió papel, se descarta. Versión 2: jamba azul y contornos limpios; el telón sale un poco más claro.
- `fondo_transparente.py` le quita el fondo blanco (42,4 % transparente, igual que la aprobada: 42,6 %). Resultado: `/mnt/project-files/diseno/franjas-26oct/hoy-noche/regenerada/noche-2-transparente.png`.
