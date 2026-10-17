# Línea más suave en los yigüirros de día (Wilmer, 17 oct 22:19Z: «quiero suavizar un poco las líneas de los pájaros»).
# Cambia de color la tinta del arte generado (no dibuja ni mueve nada): cada píxel cerca de la tinta #252B3A se lleva hacia
# un café oliva oscuro, en proporción a qué tan tinta es. El relleno y la transparencia no se tocan. De noche no se usa.
# Uso como módulo: suaviza(imagen_RGBA) -> imagen_RGBA. Como script: python3 -I linea_suave.py entrada.png salida.png
import sys
import numpy as np
from PIL import Image
TINTA = np.array([37, 43, 58.]); DESTINO = np.array([92, 82, 64.]); FUERZA = .6; RADIO = 90.
def suaviza(im):
    a = np.asarray(im.convert('RGBA')).astype(float)
    d = np.sqrt(((a[..., :3] - TINTA) ** 2).sum(2))
    w = np.clip(1 - d / RADIO, 0, 1)[..., None] * FUERZA
    a[..., :3] = a[..., :3] + (DESTINO - TINTA) * w
    return Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBA')
if __name__ == '__main__':
    suaviza(Image.open(sys.argv[1])).save(sys.argv[2], optimize=True)
