# Corta las cuatro hojas de íconos planos (13 nov 2026, 18:59Z) en piezas con fondo transparente. No dibuja nada (regla 8).
# Guarda cada pieza a su tamaño natural (sin achicar) en iconos/<hoja>/<nombre>.png y .webp.
# Uso: python3 -I cortar-iconos.py [hoja ...]   (dentro de tanda4/objetos-weave/)
import os, sys
import numpy as np
from PIL import Image
HOJAS = {
 'plata':  [['billetera', 'tarjetas', 'recibo'], ['calculadora', 'sobre', 'tarrito']],
 'casa':   [['lampara', 'ventana', 'mecedora'], ['planta', 'taza', 'tendedero']],
 'tiempo': [['calendario', 'reloj-de-arena', 'sol'], ['sombrilla', 'balanza', 'domino']],
 'camino': [['puerta-entreabierta', 'mapa', 'alas'], ['paracaidas', 'eslabon', 'colchon']],
}
for h in (sys.argv[1:] or HOJAS):
    im = Image.open(f'crudo-iconos/{h}.png').convert('RGBA'); W, H = im.size; al = np.asarray(im)[..., 3]
    os.makedirs(f'iconos/{h}', exist_ok=True)
    for fi in range(2):
        for co in range(3):
            x0, x1, y0, y1 = co * W // 3, (co + 1) * W // 3, fi * H // 2, (fi + 1) * H // 2
            ys, xs = np.where(al[y0:y1, x0:x1] > 24)
            bx0, bx1, by0, by1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
            toca = bx0 == 0 or by0 == 0 or bx1 == x1 - x0 or by1 == y1 - y0
            m = 6; p = im.crop((x0 + max(bx0 - m, 0), y0 + max(by0 - m, 0), x0 + min(bx1 + m, x1 - x0), y0 + min(by1 + m, y1 - y0)))
            n = HOJAS[h][fi][co]; p.save(f'iconos/{h}/{n}.png'); p.save(f'iconos/{h}/{n}.webp', quality=90, method=6)
            print(h, n, p.size, 'TOCA EL BORDE DE SU CELDA' if toca else 'ok')
