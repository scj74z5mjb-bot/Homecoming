# Capas de la casa aprobada para la maqueta (solo lee arte/ y herramientas/; no escribe nada fuera de lo que se le pide).
# Usa la lógica de herramientas/casa_v740.py (cargar, moldes) para sacar la mecedora, el arbusto y el agave
# de la casa aprobada. El fondo es el mismo que ya usa la app (arte/aprobadas/casa-v740/house-fondo-day.png).
# La casa aprobada de día y la de noche son el mismo archivo (mismo md5), así que una sola serie sirve para los dos modos.
import base64, hashlib, importlib.util, io, os, sys
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), *['..'] * 5))
ARTE = os.path.join(RAIZ, 'arte', 'aprobadas')
DIA = os.path.join(ARTE, '1-nuevas-11-dia', 'house-day.png')
NOCHE = os.path.join(ARTE, '2-nuevas-11-noche', 'house-night.png')
SIN = os.path.join(ARTE, 'casa-v740', 'house-sin-piezas-day.png')
FONDO = os.path.join(ARTE, 'casa-v740', 'house-fondo-day.png')


def _casa():
    esp = importlib.util.spec_from_file_location('casa_v740', os.path.join(RAIZ, 'herramientas', 'casa_v740.py'))
    m = importlib.util.module_from_spec(esp)
    esp.loader.exec_module(m)   # solo define funciones; main() no corre (if __name__ == '__main__')
    return m


def _md5(p):
    return hashlib.md5(open(p, 'rb').read()).hexdigest()


def _webp(img, ancho, calidad=82):
    im = img.convert('RGBa').resize((ancho, max(1, round(img.height * ancho / img.width))), Image.LANCZOS).convert('RGBA')
    b = io.BytesIO()
    im.save(b, 'WEBP', quality=calidad, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode('ascii'), len(b.getvalue())


def capas(ancho=900):
    c = _casa()
    O, B = c.cargar(DIA), c.cargar(SIN)
    assert O.shape == B.shape
    M = c.moldes(O, B)
    H, W = O.shape[:2]
    esc = ancho / W
    salida, lugar, pesos = {}, {}, {}
    fondo = Image.open(FONDO).convert('RGBA')
    salida['fondo'], pesos['fondo'] = _webp(fondo, ancho)
    for k, m in M.items():
        ys, xs = np.where(m)
        x0, x1, y0, y1 = xs.min() - 2, xs.max() + 3, ys.min() - 2, ys.max() + 3
        p = np.zeros((y1 - y0, x1 - x0, 4), float)
        sub = m[y0:y1, x0:x1]
        p[sub] = O[y0:y1, x0:x1][sub]
        im = Image.fromarray(np.asarray(p).round().clip(0, 255).astype('uint8'), 'RGBA')
        salida[k], pesos[k] = _webp(im, max(1, round((x1 - x0) * esc)))
        lugar[k] = {'x': float(round(x0 / W * 100, 3)), 'y': float(round(y0 / H * 100, 3)), 'w': float(round((x1 - x0) / W * 100, 3)), 'h': float(round((y1 - y0) / H * 100, 3))}
        if 'corte' in c.PIEZAS[k]:
            lugar[k]['c'] = float(round((c.PIEZAS[k]['corte'] - y0) / H * 100, 3))
    info = {'dia_igual_noche': _md5(DIA) == _md5(NOCHE), 'pesos_bytes': pesos}
    return salida, lugar, info


if __name__ == '__main__':
    s, l, i = capas()
    print(l)
    print(i)
