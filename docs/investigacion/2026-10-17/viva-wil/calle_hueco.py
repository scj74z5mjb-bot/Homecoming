# La calle sin el charco grande y con el hueco de antes, más adelante (VIVA-17; Wilmer, 19 oct 21:34–21:37Z:
# «mové el hueco más adelante», «quitemos ese hueco grande y usemos el hueco que habías creado antes, se ve más natural»,
# «en ese hueco nuevo también quiero ver la luna reflejada»).
# Sale un parche de día y uno de noche que van encima del fondo de la Q, a la misma resolución del fondo (1400 × 1045).
# Este código no dibuja (regla 8). Todo sale del arte de Weave:
#   · sin charco: la calle de la misma escena, copiada de 700 px más a la izquierda y 48 más abajo (a lo largo de la calle, calle lisa), con borde suave;
#   · el hueco: el que dibujó Weave sobre la escena de día (hueco-escena-1.png), recortado por diferencia y movido a lo largo de la calle;
#   · de noche: el mismo hueco con los colores de la noche, que salen de comparar el charco de día con el de noche (cada color del hueco
#     toma el de noche que tenía ese mismo color en el charco), y la luna reflejada es la del charco grande de noche, recortada y puesta en su agua.
# El fondo de la Q se desvanece abajo (.bz-fondo: desde el 88 % hacia el color de --calle); el parche lleva ese desvanecido ya mezclado.
# Uso como módulo: parche(stk, prefijo) escribe {prefijo}calle-{dia,noche}.png (formato='webp' para webp; PNG sin pérdida porque con webp se veía la costura del labio) y devuelve dónde van y dónde quedó el hueco (escena de 2400).
# Uso suelto: python3 -I calle_hueco.py carpeta   (escribe ahí y una vista calle-vista.png)
import sys, os, json
import numpy as np
from PIL import Image
from scipy import ndimage
AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, '..', '..', '..', '..'))
BARRIO = os.path.join(REPO, 'docs/investigacion/2026-10-14/casa-weave/barrio/')
CAR = '/mnt/project-files/diseno/weave-17oct-viva/carro/'
ESC = '/mnt/project-files/diseno/weave-prueba/casa-nueva-ronda4-nano-edit.png'   # la escena de día de 2400 × 1792 (el fondo de la Q es esta, a 1400)
HUECO_ED = CAR + 'hueco-escena-1.png'
EW, EH = 2400, 1792
CORDON = (1566.6, -0.0681)        # la raya del cordón de la acera, medida en la escena de 2400: y = 1566,6 − 0,0681·x (3,9°)
PEND = CORDON[1]
HUECO_X = int(os.environ.get('HUECO_X', 1650))   # dónde queda el centro del agua del hueco (antes 1356); se ve en todos los tamaños con la cámara quieta
COPIA_DX = 700                    # de dónde sale la calle lisa que tapa el charco: 700 px a la izquierda, siguiendo la calle
CALLE = {'dia': (199, 223, 247), 'noche': (50, 61, 91)}   # --calle de la Q (#C7DFF7 y #323D5B), lo que se ve donde el fondo se desvanece
DESDE = .88

def hueco_rgba():
    """El hueco que dibujó Weave: lo que cambió en la calle respecto de la escena, con su borde suave. (rgba 2400, centro del agua x, y)"""
    a = np.asarray(Image.open(HUECO_ED).convert('RGB')).astype(float); o = np.asarray(Image.open(ESC).convert('RGB')).astype(float)
    d = np.abs(a - o).sum(2); m = d > 90; m[:1480] = False; m = ndimage.binary_opening(m, iterations=2)
    lab, n = ndimage.label(m); sz = ndimage.sum(m, lab, range(1, n + 1)); h = lab == 1 + int(np.argmax(sz))
    h = ndimage.binary_fill_holes(ndimage.binary_closing(h, iterations=3))
    borde = ndimage.binary_dilation(h, iterations=3) & ~h
    al = np.where(h, 1., np.clip((d - 20) / 80, 0, 1) * borde)
    agua = h & (a[..., 2] > 150) & (a[..., 0] < 90) & (a[..., 1] < 120)
    ys, xs = np.where(agua)
    return np.dstack([a, al * 255]), float(xs.mean()), float(ys.mean()), agua

def charco_mask():
    """El charco grande de la escena de día (agua, orilla clara y raya), en la escena de 2400."""
    a = np.asarray(Image.open(ESC).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = (b > 150) & (r < 90) & (g < 120); m[:1480] = False; m[:, :1400] = False
    lab, n = ndimage.label(m); sz = ndimage.sum(m, lab, range(1, n + 1))
    agua = ndimage.binary_fill_holes(ndimage.binary_closing(lab == 1 + int(np.argmax(sz)), iterations=3))
    # la orilla clara y la raya de tinta rodean el agua: todo lo que se aparta del color de la calle cerca del agua
    calle = np.median(a[1500:1700, 1100:1600].reshape(-1, 3), 0)
    lejos = np.abs(a - calle).sum(2) > 18
    cerca = ndimage.binary_dilation(agua, iterations=40)
    return ndimage.binary_fill_holes(agua | (lejos & cerca))

def parche(stk, pre='', vista=False, fondos=None, mascara=(DESDE, CALLE), formato='png'):
    """fondos: (día, noche), las imágenes que pinta la página (por defecto las de la Q, 1400 × 1045); el parche sale a su tamaño.
    mascara: (desde, {'dia': rgb, 'noche': rgb}) si el fondo se desvanece abajo, como en la Q; None si no (la maqueta).
    formato: png, sin pérdida, para que el labio del carro (que sale del mismo compuesto) calce píxel por píxel con lo que pinta la página;
    con webp, la tinta del hueco se corre un poco y el labio deja una raya mientras pasa el carro (lo vio chk_carro.py el 19 oct)."""
    fondos = fondos or (BARRIO + 'escena-dia.webp', BARRIO + 'escena-noche.webp')
    dia = np.asarray(Image.open(fondos[0]).convert('RGB')).astype(float)
    noche = np.asarray(Image.open(fondos[1]).convert('RGB')).astype(float)
    FH, FW = dia.shape[:2]; K = FW / EW
    assert noche.shape == dia.shape and abs(FH / FW - EH / EW) < .002
    # 1 · el charco grande, a la escala del fondo, con un margen de 4 px
    ch = np.asarray(Image.fromarray(charco_mask().astype(np.uint8) * 255).resize((FW, FH), Image.BOX)) > 0
    ch = ndimage.binary_dilation(ch, iterations=4)
    al_ch = np.clip(ndimage.gaussian_filter(ch.astype(float), 2.0) * 1.5, 0, 1)    # 1 adentro, borde suave de unos 3 px afuera
    ys, xs = np.nonzero(al_ch > .002)
    dx = round(COPIA_DX * K); dy = round(-PEND * COPIA_DX * K)       # a lo largo de la calle: 700 px a la izquierda está 48 px más abajo
    assert xs.min() - dx > 0 and ys.max() + dy < FH
    # la calle lisa de dónde se copia no tiene nada encima: se aparta poco de su propia mediana
    for nom, F in (('dia', dia), ('noche', noche)):
        fuente = F[ys.min() + dy:ys.max() + 1 + dy, xs.min() - dx:xs.max() + 1 - dx]
        med = np.median(fuente.reshape(-1, 3), 0)
        assert np.abs(fuente - med).sum(2).max() < 30, (nom, 'la calle de donde se copia no está lisa', float(np.abs(fuente - med).sum(2).max()))
    sin = {}
    for nom, F in (('dia', dia), ('noche', noche)):
        copia = np.roll(F, (-dy, dx), axis=(0, 1))                    # copia[y, x] = F[y + dy, x − dx]
        sin[nom] = F * (1 - al_ch[..., None]) + copia * al_ch[..., None]
    # 2 · el hueco de día, movido a lo largo de la calle: misma distancia al cordón que antes
    rgba, hx, hy, agua = hueco_rgba()
    mx = HUECO_X - hx; my = PEND * mx                       # sube con la calle
    H = Image.fromarray(rgba.clip(0, 255).astype(np.uint8), 'RGBA')
    bb = H.getbbox(); Hc = H.crop(bb)
    x0, y0 = bb[0] + mx, bb[1] + my
    # se escala a la del fondo con su posición fraccionaria (se mueve con el desplazamiento afín, sin redondear a píxel)
    def a_fondo(im, x0, y0):
        out = Image.new('RGBA', (FW, FH), (0, 0, 0, 0))
        w, h = im.size
        X0, Y0 = int(np.floor(x0 * K)) - 1, int(np.floor(y0 * K)) - 1
        W, Hh = int(np.ceil(w * K)) + 3, int(np.ceil(h * K)) + 3
        # transform afín: píxel de salida (u, v) → píxel de la pieza ((X0 + u) / K − x0, (Y0 + v) / K − y0); la pieza premultiplicada
        p = np.asarray(im).astype(float); pa = p[..., 3:] / 255
        pre_m = Image.fromarray(np.dstack([p[..., :3] * pa, p[..., 3:]]).clip(0, 255).astype(np.uint8), 'RGBA')
        t = pre_m.transform((W, Hh), Image.AFFINE, (1 / K, 0, X0 / K - x0, 0, 1 / K, Y0 / K - y0), resample=Image.BICUBIC)
        # bajar 1,7 veces con BICUBIC aliasa poco; se suaviza igual que BOX con un filtro chico
        out.paste(t, (X0, Y0))
        o = np.asarray(out).astype(float); oa = o[..., 3:] / 255
        rgb = np.where(oa > 0, o[..., :3] / np.maximum(oa, 1e-6), 0)
        return rgb, oa[..., 0]
    hrgb, hal = a_fondo(Hc, x0, y0)
    hal = np.clip(hal, 0, 1)
    cdia = sin['dia'] * (1 - hal[..., None]) + hrgb * hal[..., None]
    # 3 · de noche: cada color del hueco toma el de noche que tenía ese color en el charco grande (los dos fondos calzan píxel por píxel)
    zona = ndimage.binary_dilation(ch, iterations=6)
    pd, pn = dia[zona], noche[zona]
    luna_n = (noche.sum(2) > 330) & ch                     # la luna del charco (y alguna raya de luz): fuera de los pares
    keep = ~luna_n[zona]
    pd, pn = pd[keep], pn[keep]
    from scipy.spatial import cKDTree
    arbol = cKDTree(pd)
    sel = hal > .002
    dist, idx = arbol.query(hrgb[sel], k=12)
    w = 1 / (dist + 4)
    hn = np.zeros_like(hrgb); hn[sel] = (pn[idx] * w[..., None]).sum(1) / w.sum(1)[:, None]
    # las rayitas blancas del agua: en el charco de noche hay rayitas de luz donde de día estaban (no en el mismo sitio, así que el
    # vecino más cercano las mezcla con el agua); toman el color de las rayitas de la noche (lo claro del charco que no es la luna)
    labn, nn = ndimage.label(luna_n); szn = ndimage.sum(np.ones_like(labn), labn, range(1, nn + 1))
    rayas_n = luna_n & (labn != 1 + int(np.argmax(szn)))
    blanco = sel & (hrgb.min(2) > 200)
    if rayas_n.any() and blanco.any():
        hn[blanco] = np.median(noche[rayas_n], 0)
    cnoche = sin['noche'] * (1 - hal[..., None]) + hn * hal[..., None]
    # 4 · la luna reflejada: la del charco grande de noche, con su agua alrededor, puesta en el agua del hueco
    lab, n = ndimage.label(ndimage.binary_dilation(luna_n, iterations=1))
    sz = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1)); L = lab == 1 + int(np.argmax(sz))
    ly, lx = np.nonzero(L)
    agua_n = np.median(noche[ch & ~ndimage.binary_dilation(L, iterations=4) & (noche.sum(2) < 160)].reshape(-1, 3), 0)
    pad = 5
    ly0, ly1, lx0, lx1 = ly.min() - pad, ly.max() + 1 + pad, lx.min() - pad, lx.max() + 1 + pad
    luna = noche[ly0:ly1, lx0:lx1]
    lal = np.clip((np.abs(luna - agua_n).sum(2) - 12) / 60, 0, 1)    # solo lo que se aparta del agua: la luna y su borde suave
    # el agua del hueco, a la escala del fondo
    agua_f = np.zeros((FH, FW), bool)
    ay, ax = np.nonzero(agua)
    agua_f[np.clip(np.round((ay + my) * K).astype(int), 0, FH - 1), np.clip(np.round((ax + mx) * K).astype(int), 0, FW - 1)] = True
    agua_f = ndimage.binary_erosion(ndimage.binary_closing(agua_f, iterations=2), iterations=2)
    cy, cx = [float(v.mean()) for v in np.nonzero(agua_f)]
    ESC_LUNA = float(os.environ.get('LUNA', .8))
    lw, lh = luna.shape[1], luna.shape[0]
    tw, th = max(1, round(lw * ESC_LUNA)), max(1, round(lh * ESC_LUNA))
    lim = Image.fromarray(np.dstack([luna, lal * 255]).clip(0, 255).astype(np.uint8), 'RGBA').resize((tw, th), Image.LANCZOS)
    l = np.asarray(lim).astype(float)
    # un poco a la derecha del centro del agua, como en el charco grande (la luna está arriba a la derecha del cielo)
    px, py = int(round(cx + 6 - tw / 2)), int(round(cy - th / 2))
    reg = cnoche[py:py + th, px:px + tw]
    la = (l[..., 3:] / 255) * agua_f[py:py + th, px:px + tw, None]
    assert la.max() > .9, 'la luna no cayó dentro del agua del hueco'
    cnoche[py:py + th, px:px + tw] = reg * (1 - la) + l[..., :3] * la
    # 5 · el parche: lo que cambió (charco o hueco), con margen; fuera de eso son los píxeles del fondo
    cambio = (al_ch > .002) | (hal > .002)
    ys, xs = np.nonzero(ndimage.binary_dilation(cambio, iterations=2))
    X0, X1, Y0, Y1 = int(xs.min()), int(xs.max()) + 1, int(ys.min()), int(ys.max()) + 1
    yf = (np.arange(Y0, Y1) + .5) / FH
    desde, colores = mascara if mascara else (1, CALLE)
    fade = np.clip(1 - (yf - desde) / (1 - desde), 0, 1)[:, None, None] if mascara else np.ones((Y1 - Y0, 1, 1))
    info = {'left': round(X0 / FW * 100, 4), 'top': round(Y0 / FH * 100, 4), 'width': round((X1 - X0) / FW * 100, 4), 'w': X1 - X0, 'h': Y1 - Y0,
            'hueco': {'x': round(HUECO_X, 1), 'y': round(hy + my, 1), 'antes': [round(hx, 1), round(hy, 1)], 'movido': [round(mx, 1), round(my, 1)]},
            'luna': {'escala': ESC_LUNA, 'en': [px + tw / 2, py + th / 2]},
            'que': 'el fondo sin el charco grande y con el hueco de antes más adelante; de noche con la luna reflejada. Va encima de .bz-fondo, con el desvanecido de abajo ya mezclado'}
    for nom, C in (('dia', cdia), ('noche', cnoche)):
        P = C[Y0:Y1, X0:X1] * fade + np.array(colores[nom], float) * (1 - fade)
        im = Image.fromarray(P.round().clip(0, 255).astype(np.uint8), 'RGB')
        nf = f'{pre}calle-{nom}.{formato}'
        im.save(os.path.join(stk, nf), **({'quality': 90, 'method': 6} if formato == 'webp' else {'optimize': True}))
        info[nom] = nf
    info['_compuesto'] = {'dia': cdia, 'noche': cnoche}      # para el labio del carro (no va al json)
    if vista:
        V = Image.new('RGB', (X1 - X0 + 200, 2 * (Y1 - Y0 + 100) + 10), 'white')
        for i, C in enumerate((cdia, cnoche)):
            V.paste(Image.fromarray(C[Y0 - 50:Y1 + 50, X0 - 100:X1 + 100].round().clip(0, 255).astype(np.uint8)), (0, i * (Y1 - Y0 + 110)))
        V.resize((V.width * 2, V.height * 2), Image.LANCZOS).save(os.path.join(stk, 'calle-vista.png'))
    return info

if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    I = parche(d, '', vista=True); I.pop('_compuesto')
    print(json.dumps(I, ensure_ascii=False))
