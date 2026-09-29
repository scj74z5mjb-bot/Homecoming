# La casa de la bienvenida se mueve (spec 6e9 H, v7.40). No dibuja nada:
# - Las piezas que se mueven (mecedora, arbusto, agave) se recortan de la casa aprobada, de día y de noche
#   (calzan píxel por píxel), usando como molde la diferencia con la casa sin piezas que generó Wilmer en ChatGPT.
# - La casa de fondo es la aprobada; solo detrás de las piezas se rellena con la casa sin piezas de ChatGPT.
#   De noche, ese relleno pasa a noche con una tabla de colores aprendida de la pareja día/noche aprobada.
# - La planta de maceta queda quieta, en el fondo (está detrás de la columna).
# Uso (desde la raíz del repo): python herramientas/casa_v740.py
# Se puede correr otra vez: reemplaza las mismas claves y no toca ninguna otra del mapa WEBP.
import base64, io, json, os
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.spatial import cKDTree

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
APP = os.path.join(RAIZ, 'app', 'index.html')
DIA = os.path.join(RAIZ, 'arte', 'aprobadas', '1-nuevas-11-dia', 'house-day.png')
NOCHE = os.path.join(RAIZ, 'arte', 'aprobadas', '2-nuevas-11-noche', 'house-night.png')
SIN = os.path.join(RAIZ, 'arte', 'aprobadas', 'casa-v740', 'house-sin-piezas-day.png')
SALIDA = os.path.join(RAIZ, 'arte', 'aprobadas', 'casa-v740')
PREFIJO, LUGAR = 'const WEBP=', 'const HOUSE_L='
TAM = (1200, 900)          # como las demás piezas del mapa
UMBRAL = 40                # diferencia mínima (0–255) para decir que un píxel es de la pieza
# cajas (x0, y0, x1, y1) en el arte de 1448×1086, medidas sobre la diferencia; y el pie de cada pieza (punto que no se mueve)
PIEZAS = {
    'chair': {'caja': (1075, 590, 1265, 726), 'pie': 'abajo', 'corte': 717},   # 717: línea de arriba de la baranda (medida en la casa)
    'bush':  {'caja': (10, 620, 335, 905), 'pie': 'abajo'},
    'agave': {'caja': (335, 690, 500, 905), 'pie': 'abajo'},
}


def cargar(p):
    a = np.array(Image.open(p).convert('RGBA'))
    a[a[..., 3] < 13] = 0
    return a


def moldes(O, B):
    d = np.abs(O.astype(int) - B.astype(int)).max(-1) > UMBRAL
    M = {}
    for k, op in PIEZAS.items():
        x0, y0, x1, y1 = op['caja']
        m = np.zeros(d.shape, bool)
        m[y0:y1, x0:x1] = d[y0:y1, x0:x1]
        m = nd.binary_opening(m, iterations=1)       # fuera los bordes de 1–2 px del redibujo
        m = nd.binary_closing(m, iterations=3)
        m = nd.binary_fill_holes(m)
        lab, n = nd.label(m)
        tam = nd.sum(m, lab, range(1, n + 1))
        m = np.isin(lab, [i + 1 for i in range(n) if tam[i] >= 40])
        M[k] = nd.binary_dilation(m, iterations=2)   # incluye el borde suavizado de la pieza
    return M


def tabla_noche(O, N):
    """Color de día → color de noche, aprendido de la casa aprobada (mismos píxeles de día y de noche)."""
    m = O[..., 3] > 200
    d, n = O[m][:, :3].astype(int), N[m][:, :3].astype(float)
    q = d // 8
    clave = q[:, 0] * 1024 + q[:, 1] * 32 + q[:, 2]
    orden = np.argsort(clave)
    clave, n, q = clave[orden], n[orden], q[orden]
    u, ini, cuenta = np.unique(clave, return_index=True, return_counts=True)
    media = np.add.reduceat(n, ini, axis=0) / cuenta[:, None]
    centros = q[ini] * 8 + 4
    return cKDTree(centros), media


def a_noche(rgb, arbol, media):
    _, i = arbol.query(rgb.reshape(-1, 3).astype(float))
    return media[i].reshape(rgb.shape)


def webp(arr, tam=None):
    im = Image.fromarray(np.asarray(arr).round().clip(0, 255).astype('uint8'), 'RGBA')
    if tam:
        im = im.convert('RGBa').resize(tam, Image.LANCZOS).convert('RGBA')
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=85, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode('ascii')


def main():
    O, N, B = cargar(DIA), cargar(NOCHE), cargar(SIN)
    assert O.shape == N.shape == B.shape, 'las tres casas tienen que medir lo mismo'
    M = moldes(O, B)
    hueco = np.any(list(M.values()), axis=0)
    arbol, media = tabla_noche(O, N)

    # fondo: la casa aprobada; detrás de las piezas, la casa sin piezas
    fondo_d, fondo_n = O.astype(float).copy(), N.astype(float).copy()
    Bc = B.astype(float).copy()
    for k, m in M.items():   # el relleno toma el tono de la pared de alrededor (mediana en un anillo de 8 px, solo donde es la misma superficie)
        anillo = nd.binary_dilation(m, iterations=8) & ~m & (O[..., 3] > 200) & (B[..., 3] > 200)
        igual = anillo & (np.abs(O.astype(int) - B.astype(int))[..., :3].max(-1) < 30)
        if igual.sum() > 50:
            delta = np.median(O[igual][:, :3].astype(float) - B[igual][:, :3].astype(float), axis=0)
            Bc[m, :3] = np.clip(Bc[m, :3] + delta, 0, 255)
            print(f'  tono {k}: {np.round(delta, 1).tolist()}')
    fondo_d[hueco] = Bc[hueco]
    rell = Bc[hueco].copy()
    rell[:, :3] = a_noche(np.round(Bc[hueco][:, :3]).astype(int), arbol, media)
    fondo_n[hueco] = rell
    for nombre, arr in (('house-fondo-day.png', fondo_d), ('house-fondo-night.png', fondo_n)):
        Image.fromarray(arr.round().clip(0, 255).astype('uint8'), 'RGBA').save(os.path.join(SALIDA, nombre))

    # piezas: recorte de la aprobada, cada una en su caja, con su lugar en % del lienzo
    H, W = O.shape[:2]
    lugar, piezas = {}, {}
    for k, m in M.items():
        ys, xs = np.where(m)
        x0, x1, y0, y1 = xs.min() - 2, xs.max() + 3, ys.min() - 2, ys.max() + 3
        par = {}
        for tema, src in (('day', O), ('night', N)):
            p = np.zeros((y1 - y0, x1 - x0, 4), float)
            sub = m[y0:y1, x0:x1]
            p[sub] = src[y0:y1, x0:x1][sub]
            esc = TAM[0] / W
            par[tema] = webp(p, (max(1, round((x1 - x0) * esc)), max(1, round((y1 - y0) * esc))))
        piezas[k] = par
        lugar[k] = {'x': round(x0 / W * 100, 3), 'y': round(y0 / H * 100, 3), 'w': round((x1 - x0) / W * 100, 3), 'h': round((y1 - y0) / H * 100, 3)}
        if 'corte' in PIEZAS[k]:   # la pieza se ve solo hasta esa fila, y gira desde ahí
            lugar[k]['c'] = round((PIEZAS[k]['corte'] - y0) / H * 100, 3)
        print(f'✓ {k}: {int(m.sum())} px, caja {x0},{y0}–{x1},{y1}, día {len(par["day"]) * 3 // 4 // 1024} KB')

    texto = open(APP, encoding='utf-8').read()
    lineas = texto.split('\n')
    idx = [i for i, l in enumerate(lineas) if l.startswith(PREFIJO)]
    assert len(idx) == 1, 'tiene que haber una sola línea del mapa WEBP'
    cuerpo = lineas[idx[0]][len(PREFIJO):-1]
    mapa = json.loads(cuerpo)
    assert json.dumps(mapa, separators=(',', ':'), ensure_ascii=False) == cuerpo, 'el mapa no se reescribe idéntico'
    nuevas = ['houseBase'] + ['house_' + k for k in PIEZAS]
    otras = {k: v for k, v in mapa.items() if k not in nuevas}
    mapa['houseBase'] = {'day': webp(fondo_d, TAM), 'night': webp(fondo_n, TAM)}
    for k in PIEZAS:
        mapa['house_' + k] = piezas[k]
    assert all(mapa[k] == v for k, v in otras.items()), 'cambió una pieza que no es de esta tanda'
    lineas[idx[0]] = PREFIJO + json.dumps(mapa, separators=(',', ':'), ensure_ascii=False) + ';'
    linea = LUGAR + json.dumps(lugar, separators=(',', ':')) + ';'
    il = [i for i, l in enumerate(lineas) if l.startswith(LUGAR)]
    if il:
        lineas[il[0]] = linea
    else:
        lineas.insert(idx[0] + 1, linea)
    open(APP, 'w', encoding='utf-8').write('\n'.join(lineas))
    print(f'✓ fondo: {int(hueco.sum())} px rellenos; día {len(mapa["houseBase"]["day"]) * 3 // 4 // 1024} KB, noche {len(mapa["houseBase"]["night"]) * 3 // 4 // 1024} KB')


if __name__ == '__main__':
    main()
