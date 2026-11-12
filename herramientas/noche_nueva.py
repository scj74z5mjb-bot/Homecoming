# Noche de las piezas nuevas de v7.32 (spec 6e8 G) e integración en la app.
# No dibuja nada. Cada píxel del arte de día se lee como mezcla de dos colores de la paleta
# (así los bordes suavizados no dejan halos) y cada color pasa a su valor de noche, medido en las
# noches ya aprobadas (billetera: diferencia mediana de 6 sobre 255).
# Por pieza: el celeste de la ropa del tendedero queda celeste; en el chanchito, el cuerpo conserva la
# tinta de día (mismo método que noche_chanchito.py) y el cuadro con la foto queda como de día.
# Uso (desde la raíz del repo): python herramientas/noche_nueva.py
# Se puede correr otra vez: reemplaza las mismas claves y no toca ninguna otra del mapa WEBP.
import base64, io, json, os, sys
from itertools import combinations
import numpy as np
from PIL import Image
from scipy import ndimage as nd

sys.path.insert(0, os.path.dirname(__file__))
from noche_chanchito import silueta, BORDE, SUAVE

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CARPETA = os.path.join(RAIZ, 'arte', 'aprobadas', '4-nuevas-v732')
APP = os.path.join(RAIZ, 'app', 'index.html')
PREFIJO = 'const WEBP='
TAM = (1200, 900)  # como las demás piezas del mapa

DIA = {'ink': (0x25, 0x2B, 0x3A), 'indigo': (0x30, 0x4D, 0xB5), 'celeste': (0xDB, 0xE5, 0xF1),
       'apricot': (0xF2, 0xA9, 0x7E), 'peach': (0xF8, 0xDC, 0xC8), 'paper': (0xF6, 0xF1, 0xE7)}
NOCHE = {'ink': (246, 241, 231), 'indigo': (45, 82, 182), 'celeste': (49, 64, 94),
         'apricot': (245, 175, 128), 'peach': (250, 220, 194), 'paper': (247, 242, 235)}
# clave del mapa WEBP ← archivo; celeste_queda: el celeste no pasa a pizarra
PIEZAS = {'tendedero': {'celeste_queda': True}, 'calc': {}, 'domino': {}, 'piggy': {'chanchito': True}}


def convertir(rgba, celeste_queda=False):
    noche = dict(NOCHE)
    if celeste_queda:
        noche['celeste'] = DIA['celeste']
    nombres = list(DIA)
    D = np.array([DIA[n] for n in nombres], float)
    N = np.array([noche[n] for n in nombres], float)
    c = rgba[..., :3].reshape(-1, 3).astype(float)
    mejor = np.full(len(c), 1e9)
    sale = np.zeros_like(c)
    for i, j in combinations(range(len(nombres)), 2):
        A, v = D[i], D[j] - D[i]
        t = np.clip(((c - A) @ v) / (v @ v), 0, 1)[:, None]
        p = A + t * v
        r = np.linalg.norm(c - p, axis=1)
        m = r < mejor
        mejor[m] = r[m]
        sale[m] = N[i] + t[m] * (N[j] - N[i]) + (c[m] - p[m])
    res = rgba.astype(float).copy()
    res[..., :3] = np.clip(sale, 0, 255).reshape(rgba.shape[:2] + (3,))
    return res


def devolver_dia(noche, dia, mascara):
    """Dentro de la máscara vuelven los píxeles de día; el borde exterior queda de noche."""
    dist = nd.distance_transform_edt(mascara)
    w = np.clip((dist - BORDE) / SUAVE, 0, 1)[..., None]
    return noche * (1 - w) + dia.astype(float) * w


def marco(dia):
    """El cuadro de la cómoda: el borde de papel más grande arriba a la izquierda, con su foto adentro."""
    rgb, a = dia[..., :3].astype(int), dia[..., 3]
    papel = (np.abs(rgb - DIA['paper']).sum(-1) < 40) & (a > 200)
    h, w = papel.shape
    papel[:, int(w * 0.48):] = False
    papel[int(h * 0.48):, :] = False
    lab, n = nd.label(papel)
    tam = nd.sum(papel, lab, range(1, n + 1))
    return nd.binary_fill_holes(nd.binary_closing(lab == int(np.argmax(tam)) + 1, iterations=4))


def webp(arr):
    im = Image.fromarray(arr.round().clip(0, 255).astype('uint8'), 'RGBA')
    im = im.convert('RGBa').resize(TAM, Image.LANCZOS).convert('RGBA')
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=80, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode('ascii')


def main():
    texto = open(APP, encoding='utf-8').read()
    lineas = texto.split('\n')
    idx = [i for i, l in enumerate(lineas) if l.startswith(PREFIJO)]
    assert len(idx) == 1, 'tiene que haber una sola línea del mapa WEBP'
    cuerpo = lineas[idx[0]][len(PREFIJO):-1]
    mapa = json.loads(cuerpo)
    assert json.dumps(mapa, separators=(',', ':'), ensure_ascii=False) == cuerpo, 'el mapa no se reescribe idéntico'
    otras = {k: v for k, v in mapa.items() if k not in PIEZAS}

    for clave, op in PIEZAS.items():
        dia = np.array(Image.open(os.path.join(CARPETA, f'{clave}-day.png')).convert('RGBA'))
        dia[dia[..., 3] < 13] = 0  # restos invisibles del recorte
        noche = convertir(dia, op.get('celeste_queda', False))
        if op.get('chanchito'):
            noche = devolver_dia(noche, dia, silueta(dia))
            noche = devolver_dia(noche, dia, marco(dia))
        noche[..., 3] = dia[..., 3]
        Image.fromarray(noche.round().clip(0, 255).astype('uint8'), 'RGBA').save(os.path.join(CARPETA, f'{clave}-night.png'))
        mapa[clave] = {'day': webp(dia.astype(float)), 'night': webp(noche)}
        print(f'✓ {clave}: día {len(mapa[clave]["day"]) * 3 // 4 // 1024} KB, noche {len(mapa[clave]["night"]) * 3 // 4 // 1024} KB')

    assert all(mapa[k] == v for k, v in otras.items()), 'cambió una pieza que no es de esta tanda'
    lineas[idx[0]] = PREFIJO + json.dumps(mapa, separators=(',', ':'), ensure_ascii=False) + ';'
    open(APP, 'w', encoding='utf-8').write('\n'.join(lineas))
    print(f'✓ app: {len(PIEZAS)} piezas; las otras {len(otras)} claves sin cambios')


if __name__ == '__main__':
    main()
