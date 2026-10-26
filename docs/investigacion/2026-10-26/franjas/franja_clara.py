# Recolorea una franja clara vertical (jamba o canto de un postigo) al azul del postigo de al lado.
# Solo filas donde la franja clara está encerrada por tinta o azul oscuro a los dos lados (así no toca el fondo ni el alféizar).
# No dibuja nada. Uso: python3 -I franja_clara.py entrada.png salida.png x0 x1   (x en píxeles, la franja con sus bordes)
import sys
import numpy as np
from PIL import Image
src, dst, x0, x1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
a = np.asarray(Image.open(src).convert('RGB')).astype(int)
out = a.copy(); filas = 0; n = 0
oscuro = a.min(-1) < 110            # tinta, azul oscuro o índigo (no crema, durazno ni blanco)
for y in range(a.shape[0]):
    fila = a[y, x0:x1]
    claro = fila.min(-1) > 140
    if claro.sum() < (x1 - x0) * 0.5: continue
    izq = oscuro[y, max(0, x0 - 14):x0 + 2].any(); der = oscuro[y, x1 - 2:x1 + 14].any()
    if not (izq and der): continue
    lado = np.concatenate([a[y, max(0, x0 - 45):x0 - 6], a[y, x1 + 6:x1 + 45]])
    navy = lado[(lado.max(-1) > 75) & (lado.max(-1) < 112)]
    if len(navy) < 10: continue
    color = np.median(navy, axis=0)
    m = np.where(fila.min(-1) > 110)[0] + x0      # lo claro dentro de la franja (incluye el antialias claro)
    out[y, m] = color; filas += 1; n += len(m)
assert filas > 300, filas
Image.fromarray(out.astype('uint8')).save(dst)
print(dst, 'filas', filas, 'píxeles', n)
