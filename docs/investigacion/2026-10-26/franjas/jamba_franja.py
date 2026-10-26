# Ventana de noche regenerada (noche-4): la jamba quedó como franja durazno entre dos líneas de tinta.
# Solo recolorea: en cada fila donde la franja está cerrada por tinta a los dos lados,
# los píxeles claros entre las tintas pasan al azul del postigo de al lado. No dibuja nada.
# Uso: python3 -I jamba_franja.py noche-4.png salida.png
import sys
import numpy as np
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
a = np.asarray(Image.open(src).convert('RGB')).astype(int)
H, W = a.shape[:2]
X0, X1 = int(W * 0.757), int(W * 0.786)          # ventana de búsqueda alrededor de la jamba (x 0,765–0,775)
tinta = a.max(-1) < 72               # tinta ~45–65; el cielo de noche ~83, el postigo ~92
claro = (a.min(-1) > 140) & (a[..., 0] - a[..., 2] > 15)
out = a.copy(); filas = 0; n = 0
for y in range(H):
    xs = np.where(tinta[y, X0:X1])[0] + X0
    if len(xs) < 2: continue
    izq, der = xs.min(), xs.max()
    if der - izq < W * 0.008: continue           # tienen que ser las dos líneas, no una sola
    tramo = claro[y, izq:der]
    if tramo.sum() < (der - izq) * 0.5: continue
    color = np.median(a[y, der + 4:der + 30], axis=0)   # postigo a la derecha
    if color.max() > 110: continue                # a la derecha no hay postigo oscuro: no es la jamba
    m = np.where(~tinta[y, izq:der])[0] + izq     # todo lo que no es tinta entre las dos líneas (incluye el antialias)
    out[y, m] = color; filas += 1; n += len(m)
# Puntas sueltas (arriba bajo el dintel y abajo sobre el alféizar): manchas durazno chicas que quedan
# encerradas dentro de la franja de la jamba. Solo esas; el alféizar y la taza no se tocan.
from scipy import ndimage
durazno = (out.min(-1) > 140) & (out[..., 0] - out[..., 2] > 40)
lab, k = ndimage.label(durazno)
fondo_jamba = np.median(out[np.asarray(Image.open(src).convert('RGB')).astype(int)[..., 0] != out[..., 0]].reshape(-1, 3), axis=0)
for i, sl in enumerate(ndimage.find_objects(lab), 1):
    ys, xs = sl
    if xs.start >= X0 and xs.stop <= X1 and (lab[sl] == i).sum() < 4000 * (H / 1792) ** 2:
        out[sl][lab[sl] == i] = fondo_jamba; n += int((lab[sl] == i).sum())
assert 500 * H / 1792 < filas < 1300 * H / 1792, filas
Image.fromarray(out.astype('uint8')).save(dst)
print(dst, 'filas', filas, 'píxeles', n)
