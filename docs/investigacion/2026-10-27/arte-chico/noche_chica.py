# Versión de noche de un arte chico nuevo. No dibuja nada.
# Usa la conversión de herramientas/noche_nueva.py (cada color de la paleta pasa a su valor de noche)
# y, dentro de la silueta del objeto, devuelve los píxeles de día (devolver_dia): solo el contorno
# exterior queda en crema para leerse sobre el fondo oscuro, y las líneas de adentro siguen en tinta
# (mismo criterio que el chanchito y el tarrito, spec 6e3).
# Uso: python3 noche_chica.py dia.png noche.png   (desde cualquier carpeta; no toca app/index.html)
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
sys.path.insert(0, os.path.join(RAIZ, 'herramientas'))
from noche_nueva import convertir, devolver_dia
src, dst = sys.argv[1], sys.argv[2]
dia = np.asarray(Image.open(src).convert('RGBA'))
noche = convertir(dia)
sil = nd.binary_fill_holes(nd.binary_closing(dia[..., 3] > 128, iterations=6))
res = devolver_dia(noche, dia, sil)
res[..., 3] = dia[..., 3]
Image.fromarray(np.clip(res, 0, 255).astype(np.uint8)).save(dst)
print(dst)
