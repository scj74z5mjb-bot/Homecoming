# Tarrito nuevo de v7.36 (spec 6e9 G): integra el arte de ChatGPT (vacío y lleno), hace su noche y el
# orden en que aparecen las monedas. No dibuja nada: cada píxel sale del tarrito vacío o del lleno.
# - La tapa va aparte (para que salte) y sale del tarrito vacío.
# - Orden de llenado: cada moneda del tarrito lleno (cada zona de color de moneda entre trazos) tiene
#   su altura; se llena de abajo hacia arriba moneda por moneda, así el borde de arriba no es una raya.
#   La cara (lentes, nariz, boca) cambia entera cuando el nivel llega a su altura.
# - Noche (mismo criterio de 6e7): la tinta de afuera pasa a crema; los lentes quedan oscuros con un borde
#   crema fino; dentro de las monedas todo queda como de día. Lleno desde 6l T3: la noche de tarrito_niveles.noche.
# - La moneda sola (coin-day.png, v7.38) es la de las monedas que rebosan; el signo ¢ lo pone la app como texto.
# Uso (desde la raíz del repo): python herramientas/tarrito_v736.py
# Se puede correr otra vez: reemplaza las mismas claves y no toca ninguna otra del mapa WEBP.
import base64, io, json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd

sys.path.insert(0, os.path.dirname(__file__))
from noche_nueva import convertir, devolver_dia, DIA, NOCHE, APP, PREFIJO

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CARPETA = os.path.join(RAIZ, 'arte', 'aprobadas', 'tarrito-v736')
CAJA = (280, 150, 975, 1130)   # recorte del arte de 1254 px (el tarrito y su sombra)
CORTE = 396                    # fila donde termina la tapa, en el arte de 1254 px
ANCHO = 460                    # ancho en la app (se muestra a 190 px: 2,4 veces)
ORDEN = 'const JAR_ORD='
MONEDA = (201, 207, 1052, 1047)   # recorte de la moneda sola (coin-day.png); la cara queda al 48 % y 48 %
ANCHO_MONEDA = 96                  # se muestra a 26 px


def cargar(nombre):
    a = np.array(Image.open(os.path.join(CARPETA, nombre)).convert('RGBA'))
    a[a[..., 3] < 13] = 0
    return a


def cerca(rgb, color, tol):
    return np.abs(rgb.astype(int) - color).sum(-1) < tol


def interior(E):
    """Lo de adentro del vidrio: el tarrito vacío sin tapa, sin sombra y sin el contorno."""
    rgb, a = E[..., :3], E[..., 3]
    m = (a > 128) & ~cerca(rgb, DIA['apricot'], 90)
    m[:CORTE] = False
    lab, n = nd.label(m)
    m = lab == int(np.argmax(nd.sum(m, lab, range(1, n + 1)))) + 1
    m = nd.binary_fill_holes(m)
    return nd.binary_erosion(m, iterations=9)


def cara(E, dentro):
    """Lentes, nariz y boca del tarrito vacío (tinta dentro del vidrio), de mayor a menor."""
    tinta = cerca(E[..., :3], DIA['ink'], 120) & dentro & (E[..., 3] > 128)
    lab, n = nd.label(nd.binary_closing(tinta, iterations=2))
    tam = nd.sum(tinta, lab, range(1, n + 1))
    return [lab == i + 1 for i in np.argsort(-tam)[:3] if tam[i] > 300]


def orden(E, F):
    dentro = interior(E)
    partes = cara(E, dentro)
    assert len(partes) == 3, f'se esperaban lentes, nariz y boca; salieron {len(partes)}'
    rgb = F[..., :3].astype(int)
    # la cara del tarrito lleno: trazos gruesos de tinta (los bordes de las monedas son finos y se van al abrir)
    oscura = nd.binary_opening((rgb.sum(-1) < 220) & dentro, iterations=3)
    unidades = []
    for p in partes:
        cerca_p = nd.binary_dilation(p, iterations=60)
        lab, n = nd.label(oscura & cerca_p)
        f = np.isin(lab, [k for k in range(1, n + 1) if (p & (lab == k)).any() or (lab == k).sum() > 400])
        unidades.append(nd.binary_dilation(p | f, iterations=7) & dentro)
    en_cara = np.any(unidades, axis=0)
    # caras de moneda: el color claro de moneda; los cantos y trazos quedan de frontera
    moneda = dentro & ~en_cara & (rgb[..., 0] > 225) & (rgb[..., 1] > 155) & (rgb[..., 2] < 170)
    lab, n = nd.label(moneda)
    tam = nd.sum(moneda, lab, range(1, n + 1))
    lab[np.isin(lab, np.where(tam < 120)[0] + 1)] = 0      # migas: se pegan a la moneda más cercana
    _, (iy, ix) = nd.distance_transform_edt(lab == 0, return_indices=True)
    lab = lab[iy, ix]
    ys = np.indices(lab.shape)[0]
    altura = {int(k): float(ys[(lab == k) & moneda].mean()) for k in np.unique(lab[dentro]) if k}
    # la cara cambia cuando las monedas llegan a su parte de abajo
    alto_u = [float(np.percentile(ys[u], 85)) for u in unidades]
    todas = list(altura.values()) + alto_u
    arriba, abajo = min(todas), max(todas)
    val = lambda y: int(round(1 + (abajo - y) / (abajo - arriba) * 254))
    O = np.zeros(lab.shape, np.uint8)
    tabla = np.zeros(int(lab.max()) + 1, np.uint8)
    for k, y in altura.items():
        tabla[k] = val(y)
    O[dentro] = tabla[lab[dentro]]
    for u, y in zip(unidades, alto_u):
        O[u] = val(y)
    return O, dentro, partes


def noche_vacio(E, lentes):
    N = convertir(E)
    # los lentes quedan oscuros (tinta de día) con un borde crema fino
    borde = nd.binary_dilation(lentes, iterations=5) & ~lentes
    N[lentes, :3] = DIA['ink']
    N[borde, :3] = NOCHE['ink']
    N[..., 3] = E[..., 3]
    return N


def noche_lleno(F, dentro):
    """6l T3 (6 oct): la misma noche que los niveles (tarrito_niveles.noche): el vidrio entre las monedas a noche y el contorno crema.
    Antes devolvía al día todo lo de adentro, y quedaba la franja celeste."""
    from tarrito_niveles import noche
    return noche(F, dentro)


_CORTES = None


def cortes():
    """v7.43 · Fila donde termina la tapa en cada columna del arte. Donde hay tapa, debajo de su borde de tinta (llega a la fila ~400):
    así la raya de abajo de la tapa viaja entera con la tapa y no queda una rayita en el vidrio (cierre del tarrito, 2026-09-29).
    Donde no hay tapa, CORTE. Sale del tarrito vacío aprobado, porque la tapa es la misma para todos los niveles."""
    global _CORTES
    if _CORTES is None:
        E = cargar('jar-empty-day.png')
        rgb, al = E[..., :3].astype(int), E[..., 3]
        tapa = cerca(rgb, DIA['indigo'], 120) & (al > 200)
        tinta = (rgb.sum(-1) < 250) & (al > 128)
        c = np.full(E.shape[1], CORTE)
        for x in range(E.shape[1]):
            ys = np.where(tapa[CORTE - 80:CORTE + 6, x])[0]
            if len(ys):
                y = CORTE - 80 + ys.max() + 1
                while y < CORTE + 6 and tinta[y, x]:
                    y += 1
                c[x] = max(CORTE, y + 1)       # + 1: el borde suavizado de la raya
        _CORTES = c
    return _CORTES


def recorte(arr, parte):
    x0, y0, x1, y1 = CAJA
    a = arr[y0:y1, x0:x1].copy()
    c = cortes()[x0:x1] - y0
    arriba = np.arange(a.shape[0])[:, None] < c[None, :]
    if parte == 'tapa':
        a = a[:c.max()]
        a[~arriba[:c.max()]] = 0
    else:
        a[arriba] = 0
    return a


def escala(arr, nearest=False):
    h, w = arr.shape[:2]
    alto = round(h * ANCHO / w)
    if nearest:
        return np.array(Image.fromarray(arr).resize((ANCHO, alto), Image.NEAREST))
    im = Image.fromarray(np.asarray(arr).round().clip(0, 255).astype('uint8'), 'RGBA')
    return np.array(im.convert('RGBa').resize((ANCHO, alto), Image.LANCZOS).convert('RGBA'))


def uri(arr, fmt='WEBP'):
    buf = io.BytesIO()
    im = Image.fromarray(arr)
    if fmt == 'WEBP':
        im.save(buf, 'WEBP', quality=85, method=6)
        return 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode('ascii')
    im.save(buf, 'PNG', optimize=True)
    return 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode('ascii')


def main():
    E, F = cargar('jar-empty-day.png'), cargar('jar-full-day.png')
    O, dentro, partes = orden(E, F)
    EN, FN = noche_vacio(E, partes[0]), noche_lleno(F, dentro)
    for nombre, arr in (('jar-empty-night.png', EN), ('jar-full-night.png', FN)):
        Image.fromarray(arr.round().clip(0, 255).astype('uint8'), 'RGBA').save(os.path.join(CARPETA, nombre))

    texto = open(APP, encoding='utf-8').read()
    lineas = texto.split('\n')
    idx = [i for i, l in enumerate(lineas) if l.startswith(PREFIJO)]
    assert len(idx) == 1, 'tiene que haber una sola línea del mapa WEBP'
    cuerpo = lineas[idx[0]][len(PREFIJO):-1]
    mapa = json.loads(cuerpo)
    assert json.dumps(mapa, separators=(',', ':'), ensure_ascii=False) == cuerpo, 'el mapa no se reescribe idéntico'
    nuevas = ('jarE', 'jarF', 'jarLid', 'coin')
    otras = {k: v for k, v in mapa.items() if k not in nuevas}
    mapa['jarE'] = {'day': uri(escala(recorte(E, 'cuerpo'))), 'night': uri(escala(recorte(EN, 'cuerpo')))}
    mapa['jarF'] = {'day': uri(escala(recorte(F, 'cuerpo'))), 'night': uri(escala(recorte(FN, 'cuerpo')))}
    mapa['jarLid'] = {'day': uri(escala(recorte(E, 'tapa'))), 'night': uri(escala(recorte(convertir(E), 'tapa')))}
    # la moneda sola (v7.38): la misma de día y de noche, como las monedas dentro del tarrito (6e7)
    m = Image.fromarray(cargar('coin-day.png')).crop(MONEDA)
    m = np.array(m.convert('RGBa').resize((ANCHO_MONEDA, round(m.height * ANCHO_MONEDA / m.width)), Image.LANCZOS).convert('RGBA'))
    mapa['coin'] = {'day': uri(m), 'night': uri(m)}
    for k in nuevas:
        print(f'✓ {k}: día {len(mapa[k]["day"]) * 3 // 4 // 1024} KB, noche {len(mapa[k]["night"]) * 3 // 4 // 1024} KB')
    assert all(mapa[k] == v for k, v in otras.items()), 'cambió una pieza que no es de esta tanda'
    lineas[idx[0]] = PREFIJO + json.dumps(mapa, separators=(',', ':'), ensure_ascii=False) + ';'

    if os.environ.get('ORDEN') != '1':   # desde v7.41 el llenado usa niveles (tarrito_niveles.py): el mapa de orden ya no se escribe
        open(APP, 'w', encoding='utf-8').write('\n'.join(lineas))
        return
    O2 = escala(recorte(O, 'cuerpo'), nearest=True)
    orden_uri = uri(O2, 'PNG')
    print(f'✓ orden: {len(np.unique(O2)) - 1} niveles, {len(orden_uri) * 3 // 4 // 1024} KB')
    linea = ORDEN + json.dumps(orden_uri) + ';'
    io_ = [i for i, l in enumerate(lineas) if l.startswith(ORDEN)]
    if io_:
        lineas[io_[0]] = linea
    else:
        lineas.insert(idx[0] + 1, linea)
    open(APP, 'w', encoding='utf-8').write('\n'.join(lineas))


if __name__ == '__main__':
    main()
