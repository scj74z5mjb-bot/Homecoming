# Vuelve transparente el papel de fondo de un arte chico de Weave. Solo enmascara; no dibuja.
# El papel se toma de las esquinas (mediana). Es fondo lo que se parece al papel y toca el borde,
# más las manchitas sueltas del mismo color que quedan dentro del fondo. El borde se suaviza 1 px
# con el color del dibujo más cercano (sin halo claro).
# Uso: python3 -I fondo_papel.py entrada.png salida.png
import sys
import numpy as np
from PIL import Image
from scipy import ndimage

src, dst = sys.argv[1], sys.argv[2]
a = np.asarray(Image.open(src).convert('RGBA')).copy()
rgb = a[..., :3].astype(int)
esq = np.concatenate([rgb[:40, :40].reshape(-1, 3), rgb[-40:, -40:].reshape(-1, 3),
                      rgb[:40, -40:].reshape(-1, 3), rgb[-40:, :40].reshape(-1, 3)])
papel = np.median(esq, 0)
dist = np.abs(rgb - papel).max(-1)
cand = dist < 16
lab, _ = ndimage.label(cand)
borde = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
fondo = np.isin(lab, borde[borde > 0])
# manchitas del color del papel rodeadas de fondo
resto, n = ndimage.label(~fondo)
if n:
    idx = np.arange(1, n + 1)
    area = ndimage.sum(np.ones_like(resto), resto, idx)
    media = ndimage.mean(dist, resto, idx)
    quitar = idx[(area < 400) & (media < 30)]
    fondo |= np.isin(resto, quitar)
cerca = ndimage.binary_dilation(fondo, iterations=1) & ~fondo
alfa = np.full(fondo.shape, 255, np.uint8)
alfa[fondo] = 0
claro = np.clip((30 - dist) / 30, 0, 1)
alfa[cerca] = (255 * (1 - 0.6 * claro[cerca])).astype(np.uint8)
a[..., 3] = alfa
_, (iy, ix) = ndimage.distance_transform_edt(fondo | cerca, return_indices=True)
a[..., :3][cerca] = a[..., :3][iy[cerca], ix[cerca]]
Image.fromarray(a).save(dst)
print(dst, 'papel', papel.tolist(), 'transparente %.3f' % fondo.mean())
