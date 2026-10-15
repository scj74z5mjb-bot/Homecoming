# Recorta el fondo verde #00FF00 de una imagen generada: alfa por distancia al verde, sin verde en los bordes (despill).
import sys
import numpy as np
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
a = np.asarray(Image.open(src).convert('RGB')).astype(float)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
verdor = g - np.maximum(r, b)              # 255 en verde puro, ~0 en el dibujo
alfa = np.clip(1 - (verdor - 40) / (180 - 40), 0, 1)
g2 = np.minimum(g, np.maximum(r, b) + 10)  # quita el verde que se filtra en el borde
out = np.dstack([r, np.where(alfa < 1, g2, g), b, alfa * 255]).astype('uint8')
Image.fromarray(out, 'RGBA').save(dst)
esq = [out[:16, :16, 3].max(), out[:16, -16:, 3].max(), out[-16:, :16, 3].max(), out[-16:, -16:, 3].max()]
print(dst, 'transparente:', round((out[..., 3] == 0).mean() * 100, 1), '%', 'esquinas max alfa:', esq,
      'pixeles verdes que quedan:', int(((out[..., 1].astype(int) - np.maximum(out[..., 0], out[..., 2])) > 60).sum() * (out[..., 3] > 128).mean()))
