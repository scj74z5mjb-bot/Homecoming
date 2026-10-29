# Prueba: busca píxeles tenues (ni fondo ni marca) sueltos, lejos del borde de la marca. Con el dibujo a mano de antes debe fallar.
import sys, numpy as np
from PIL import Image, ImageFilter
def tenues(path):
  a=np.asarray(Image.open(path).convert('RGB')).astype(int); bg=a[5,5]; d=np.abs(a-bg).sum(2)
  # borde suavizado legítimo: a 2 px o menos de un píxel claramente de la marca
  near=np.asarray(Image.fromarray(((d>=120)*255).astype('uint8')).filter(ImageFilter.MaxFilter(5)))>0
  return int((((d>0)&(d<120))&~near).sum())
bad=0
for p in sys.argv[1:]:
  n=tenues(p); print(p.split('/')[-1],n); bad+=n>0
sys.exit(1 if bad else 0)
