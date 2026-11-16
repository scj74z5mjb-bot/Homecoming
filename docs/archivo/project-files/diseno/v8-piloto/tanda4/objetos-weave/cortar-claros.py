# Corta las cuatro hojas del 13 nov 2026, 19:49Z (18 íconos rehechos sin crema y 6 nuevos) en piezas con fondo transparente. No dibuja nada (regla 8).
# Guarda cada pieza a su tamaño natural en claros/<hoja>/<nombre>.png y .webp. Los nombres de los rehechos son los mismos de plano/ e iconos/.
# Uso: python3 -I cortar-claros.py [hoja ...]   (dentro de tanda4/objetos-weave/)
import os, sys
import numpy as np
from PIL import Image
HOJAS = {
 'clara-1': [['llave', 'reloj', 'casita'], ['calendario', 'reloj-de-arena', 'domino']],
 'clara-2': [['recibo', 'sobre', 'lampara'], ['ventana', 'taza', 'tendedero']],
 'clara-3': [['sombrilla', 'balanza', 'mapa'], ['paracaidas', 'eslabon', 'colchon']],
 'nuevos':  [['chorreador', 'cuadro', 'perrita'], ['avioncito', 'bolsa', 'mano']],
 # 20:07Z: la planta y cinco que quedaban suaves sobre crema (el sexto es un segundo chorreador, más parecido al de antes), y dos piezas grandes.
 'suaves':  [['planta', 'tarjetas', 'calculadora'], ['tarrito', 'chanchito', 'chorreador-2']],
 'grandes': [['puerta-grande', 'casita-grande']],
 # 21:21Z: la puerta abierta grande con la forma de la puerta original de la app (marco recto, hoja con dos paneles), en dos colores.
 'puertas': [['puerta-abierta-albaricoque', 'puerta-abierta-indigo']],
}
for h in (sys.argv[1:] or HOJAS):
    im = Image.open(f'crudo-claros/{h}.png').convert('RGBA'); W, H = im.size; al = np.asarray(im)[..., 3]
    os.makedirs(f'claros/{h}', exist_ok=True)
    NF, NC = len(HOJAS[h]), len(HOJAS[h][0])
    for fi in range(NF):
        for co in range(NC):
            x0, x1, y0, y1 = co * W // NC, (co + 1) * W // NC, fi * H // NF, (fi + 1) * H // NF
            ys, xs = np.where(al[y0:y1, x0:x1] > 24)
            bx0, bx1, by0, by1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
            toca = bx0 == 0 or by0 == 0 or bx1 == x1 - x0 or by1 == y1 - y0
            m = 6; p = im.crop((x0 + max(bx0 - m, 0), y0 + max(by0 - m, 0), x0 + min(bx1 + m, x1 - x0), y0 + min(by1 + m, y1 - y0)))
            n = HOJAS[h][fi][co]; p.save(f'claros/{h}/{n}.png'); p.save(f'claros/{h}/{n}.webp', quality=90, method=6)
            print(h, n, p.size, 'TOCA EL BORDE DE SU CELDA' if toca else 'ok')
