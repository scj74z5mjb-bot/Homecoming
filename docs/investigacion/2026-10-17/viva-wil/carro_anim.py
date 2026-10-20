# El carrito que cae en el hueco (VIVA-17; Wilmer, 17 oct 22:19Z: «aquel imitación de Toyota Tercel… que se iba en el hueco…
# hay que crear muchos cuadros… para que sea natural»). Arte de Weave (carro_piezas.py: carrocería, pozo de los arcos y dos ruedas;
# salpica-hoja.png: cuatro tiempos de la salpicadura). El hueco lo dibujó Weave sobre la escena de día (hueco-escena-1.png) y sale
# por diferencia, como la colita: el charco grande de la escena queda a la derecha, fuera de la pantalla en el Pro Max a 440 px.
# Este código no dibuja (regla 8): recorta, escala, y calcula el movimiento. El movimiento sale de una simulación chica:
# el carro avanza, cada rueda baja al pasar por el charco (un hueco de 24 px de la escena de 2400, con forma de coseno),
# la carrocería sigue a las ruedas con un resorte amortiguado (rebota y se asienta), el carro frena un poco al caer y recupera,
# y las ruedas giran según lo que avanza (no patinan). Se muestrea a 60 por segundo cerca de cada caída y a 20 por segundo el resto:
# así salen «muchos cuadros» sin dibujar ninguno.
# Uso como módulo: piezas(salida, prefijo, densidad) escribe las imágenes y devuelve el dict con sitios (en % de la escena) y fotogramas.
# Uso suelto: python3 -I carro_anim.py carpeta  (escribe ahí con densidad 1 a la escala de 2400 y carro-anim.json)
import sys, os, json, math
import numpy as np
from PIL import Image
from scipy import ndimage
CAR = '/mnt/project-files/diseno/weave-17oct-viva/carro/'
ESC = '/mnt/project-files/diseno/weave-prueba/casa-nueva-ronda4-nano-edit.png'   # la escena de día de la Q (2400 × 1792)
EW, EH = 2400, 1792
# Wilmer, 19 oct 19:13Z: «ese carro es sumamente pequeño, no es tamaño proporcional a las casas, perro, calle»; «pasa encima de un hueco nuevo
# al que ya estaba… la luna se refleja en él». Desde ahí: el carro mide 720 px de la escena (antes 460) y cae en el charco de la escena.
# Escala de la escena: la puerta mide unos 428 px de alto y el perro echado unos 210 de largo, o sea unos 200 a 220 px por metro; 720 px son unos 3,3 m.
# La bici está dibujada más grande: mide unos 450 a 480 px (lo midió la REV-U del 19 oct; antes anoté 395, mal); con ella de regla, 720 px son unos 2,7 m
# de largo y el carro de Weave queda de unos 1,5 m de alto (es más alto que un Tercel real; con 800 px pasaría de la mitad de la puerta… de alto 1,7 m).
# Wilmer, 19 oct 21:34–21:37Z: «que el carro vaya en sentido de la calle, ahorita está pasando en línea recta», «mové el hueco más adelante»,
# «quitemos ese hueco grande y usemos el hueco que habías creado antes», «que el pájaro, solo pase cada minuto… al igual que el carro».
# Desde ahí (CHARCO=calle, lo de siempre): la calle va sin el charco grande y con el hueco de antes en x = 1650 (calle_hueco.py); el carro
# sube con la calle (3,9°: la raya del cordón, y = 1566,6 − 0,0681·x), inclinado igual, y pasa una vez por minuto.
# CHARCO=escena CICLO=25 rehace lo del 19 oct (el charco grande, en línea recta); CHARCO=nuevo LARGO=460 CICLO=25, lo de antes (el hueco al centro).
LARGO = int(os.environ.get('LARGO', 820))   # Wilmer, 20 oct 00:34Z: «tal vez hay que hacerlo un poco más grande» (era 720; la pregunta abierta era 720 u 820)
CHARCO = os.environ.get('CHARCO', 'calle')
PISO = 1598          # donde apoyan las llantas en la calle lisa (escena y nuevo: en línea recta)
PEND = -0.0681 if CHARCO == 'calle' else 0.     # la calle sube hacia la derecha: y = PISO + PEND·(x − HUECO_X)
HUECO_ED = CAR + 'hueco-escena-1.png'
if CHARCO == 'nuevo': HUECO_W, HUECO_D = 150, 24      # ancho y hondo del hueco por donde pasa la llanta
else: HUECO_W, HUECO_D = 220, 28                       # el carro grande: más ancho, para la llanta más grande (el agua del hueco mide unos 280)
def hueco():
    """El hueco: lo que cambió en la calle (abajo de 1480), y su agua. Devuelve (rgba de la escena entera, x del centro del agua)."""
    a = np.asarray(Image.open(HUECO_ED).convert('RGB')).astype(float); o = np.asarray(Image.open(ESC).convert('RGB')).astype(float)
    d = np.abs(a - o).sum(2); m = d > 90; m[:1480] = False; m = ndimage.binary_opening(m, iterations=2)
    lab, n = ndimage.label(m); sz = ndimage.sum(m, lab, range(1, n + 1)); h = lab == 1 + int(np.argmax(sz))
    h = ndimage.binary_fill_holes(ndimage.binary_closing(h, iterations=3))
    borde = ndimage.binary_dilation(h, iterations=3) & ~h
    al = np.where(h, 1., np.clip((d - 20) / 80, 0, 1) * borde)
    agua = h & (a[..., 2] > 150) & (a[..., 0] < 90) & (a[..., 1] < 120)
    ys, xs = np.where(agua)
    return np.dstack([a, al * 255]), float(xs.mean())
def charco():
    """El charco de la escena (el que de noche refleja la luna): el agua azul oscura de la calle, a la derecha. Devuelve la máscara."""
    a = np.asarray(Image.open(ESC).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = (b > 150) & (r < 90) & (g < 120); m[:1480] = False; m[:, :1400] = False
    lab, n = ndimage.label(m); sz = ndimage.sum(m, lab, range(1, n + 1))
    return ndimage.binary_fill_holes(ndimage.binary_closing(lab == 1 + int(np.argmax(sz)), iterations=3))
if CHARCO == 'nuevo':
    _H = hueco(); HUECO_X = round(_H[1])
elif CHARCO == 'calle':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import calle_hueco
    HUECO_X = calle_hueco.HUECO_X
    _, _hx, _hy, _ = calle_hueco.hueco_rgba()
    PISO = round(_hy + PEND * (HUECO_X - _hx) + 7)      # como en el hueco de antes: las llantas apoyan 7 px debajo del centro del agua (1591 → 1598)
else:
    _C = charco()
    HUECO_X = 1830    # en el tercio izquierdo del charco (1683 a 2247): se ve en el Pro Max, que muestra hasta 2016–2088; ahí el agua va de 1540 a 1623
    assert _C[PISO, HUECO_X] and _C[:, HUECO_X - HUECO_W // 2:HUECO_X + HUECO_W // 2].any(0).all()
# Wilmer, 19 oct 23:22Z: «es de derecha a izq entonces, que "baje"». SENTIDO=izq (lo de siempre con CHARCO=calle): el carro entra por la
# derecha y baja con la calle. La simulación corre igual que siempre (de izquierda a derecha) en la calle espejada: el hueco en EW − HUECO_X y la
# pendiente al revés; en la página el carro y la salpicada van dentro de .bz-espejo (scaleX(−1) del tamaño de la escena), así que en pantalla quedan
# en su sitio y van al revés. El labio no se espeja: es el fondo y va en el sitio de verdad. Espejar el dibujo es como girarlo (regla 8: no dibuja).
SENTIDO = os.environ.get('SENTIDO', 'izq' if CHARCO == 'calle' else 'der')
HX, PS = (EW - HUECO_X, -PEND) if SENTIDO == 'izq' else (HUECO_X, PEND)   # el hueco y la pendiente en el marco de la simulación
V0, FRENA, TAU = 480, .18, .7               # px/s; cuánto frena al caer (18 %) y en cuánto recupera
W_RES, ZETA = 2 * math.pi * 2.4, .32        # resorte de la carrocería: 2,4 Hz, amortiguado
CICLO, ESPERA = int(os.environ.get('CICLO', 60)), 4   # pasa una vez por minuto (antes cada 25 s); la primera vez, 4 s después de que entra la escena
SALPICA_MS, SALPICA_ANCHO = 90, round(170 * LARGO / 460)   # cada tiempo de la salpicadura; ancho en la escena de 2400 (crece con el carro)

def simula():
    J = json.load(open(CAR + 'carro.json')); s = LARGO / (J['cuerpo']['caja'][2] - J['cuerpo']['caja'][0])
    tr, de = J['ruedas'][0], J['ruedas'][1]
    base = (de['centro'][0] - tr['centro'][0]) * s            # entre ejes
    R = (tr['radio'] + de['radio']) / 2 * s
    atras = (de['centro'][0] - J['cuerpo']['caja'][0]) * s     # del eje de adelante al final del carro
    delante = (J['cuerpo']['caja'][2] - de['centro'][0]) * s
    F0, F1 = -delante - 10, EW + atras + 10                    # de afuera a la izquierda hasta afuera a la derecha
    dip = lambda x: HUECO_D * math.cos(math.pi * (x - HX) / HUECO_W) ** 2 if abs(x - HX) < HUECO_W / 2 else 0.
    dt = 1 / 240; t = 0; F = F0; v = V0; zf = zr = vf = vr = 0; giro = 0; golpes = []; filas = []
    while F < F1:
        yf, yr = dip(F), dip(F - base)
        for z, w in ((F, 'del'), (F - base, 'tras')):
            if abs(z - HX) < 1.1 and not any(g[1] == w for g in golpes): golpes.append((t, w))
        frena = sum(FRENA * math.exp(-(t - g[0]) / TAU) for g in golpes if g[1] == 'del' and t >= g[0])
        v = V0 * (1 - frena)
        af = W_RES ** 2 * (yf - zf) - 2 * ZETA * W_RES * vf; ar = W_RES ** 2 * (yr - zr) - 2 * ZETA * W_RES * vr
        vf += af * dt; zf += vf * dt; vr += ar * dt; zr += vr * dt
        filas.append((t, F, yf, yr, zf, zr, giro))
        F += v * dt; giro += v * dt / R * 180 / math.pi; t += dt
    return dict(s=s, base=base, R=R, atras=atras, delante=delante, filas=filas, golpes=golpes, J=J, dur=t)

def muestras(sim):
    # 20 por segundo; 60 por segundo desde 0,1 s antes de cada caída hasta 1,4 s después
    fil = sim['filas']; dur = sim['dur']; ts = []
    t = 0.
    while t < dur:
        cerca = any(g[0] - .1 <= t <= g[0] + 1.4 for g in sim['golpes'])
        ts.append(t); t += 1 / 60 if cerca else 1 / 20
    ts.append(fil[-1][0])
    idx = [min(len(fil) - 1, round(x * 240)) for x in ts]
    return [fil[i] for i in idx]

def piezas(out, pre, dens, fondo=None, mascara=None, calle=None):
    """dens: píxeles de imagen por píxel de la escena de 2400. fondo: la imagen de la escena que pinta la página (la Q: escena-dia.webp
    de 1400); si viene, el labio se corta de ella, a su tamaño y en sus píxeles enteros, para que calce con el fondo píxel por píxel.
    mascara: (desde, (r, g, b)) si el fondo se desvanece abajo, como en la Q (.bz-fondo: mask-image linear-gradient(#000 88%, transparent),
    sobre el color de .bz-escena): el labio lleva ya mezclado ese mismo desvanecido sobre ese color, opaco, para tapar la llanta igual.
    calle: lo que devuelve calle_hueco.parche() (CHARCO=calle): el labio se corta del fondo con el parche puesto, que es lo que pinta la página."""
    sim = simula(); J = sim['J']; s = sim['s']
    cx0, cy0, cx1, cy1 = J['cuerpo']['caja']; top_img = cy0; piso_img = J['piso_y']
    # la caja del carro (en px de la imagen de Weave): de la carrocería hasta el piso
    caja = [cx0, cy0, cx1, max(cy1, int(math.ceil(piso_img)))]
    cw, ch = caja[2] - caja[0], caja[3] - caja[1]
    k = s * dens
    def guarda(nom, im):
        im = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS); im.save(os.path.join(out, f'{pre}{nom}.png'), optimize=True); return im.size
    info = {'_nota': 'carro: left/top/width en % de la escena; dentro, cada pieza en % de la caja del carro. Fotogramas: [% del ciclo, ...]. '
                     'mueve: translate del carro en % de su ancho y alto; cuerpo: translateY en % del alto de la caja y giro en grados (positivo baja la nariz), '
                     'sobre el punto del piso entre las ruedas; ruedas: translateY en % de su alto y giro en grados.',
            'ciclo_s': CICLO, 'espera_s': ESPERA, 'sentido': SENTIDO}
    if SENTIDO == 'izq':
        info['_nota'] += (' sentido izq: el carro y la salpicada van dentro de .bz-espejo (la escena espejada con scaleX(-1)); sus fotogramas, '
                          'la salpicada y pendiente_deg están en ese marco espejado. El labio y zona van en la escena de verdad.')
    if PS:
        info['_nota'] += (' mueve lleva también translateY en % del alto de la caja: el carro sube con la calle; pendiente_deg: el giro de todo el carro'
                          ' (negativo levanta la nariz), sobre origen_cuerpo, el mismo en toda la pasada.')
        info['pendiente_deg'] = round(math.degrees(math.atan(PS)), 3)
    pc = lambda v, t: round(v / t * 100, 3)
    info['caja'] = {'width': pc(cw * s, EW), 'aspect': [cw, ch], 'top': pc(PISO - (piso_img - caja[1]) * s, EH)}
    capas = {}
    for nom in ('pozo', 'cuerpo'):
        guarda(f'carro-{nom}', Image.open(CAR + f'carro-{nom}.png'))
        capas[nom] = {'src': f'{pre}carro-{nom}.png', 'left': pc(cx0 - caja[0], cw), 'top': pc(cy0 - caja[1], ch), 'width': pc(cx1 - cx0, cw)}
    for r in J['ruedas']:
        x0, y0, x1, y1 = r['caja']; guarda(f'carro-rueda-{r["nom"]}', Image.open(CAR + f'carro-rueda-{r["nom"]}.png'))
        capas['rueda-' + r['nom']] = {'src': f'{pre}carro-rueda-{r["nom"]}.png', 'left': pc(x0 - caja[0], cw), 'top': pc(y0 - caja[1], ch), 'width': pc(x1 - x0, cw), 'alto_px': (y1 - y0)}
    info['capas'] = capas
    org = [pc((J['ruedas'][0]['centro'][0] + J['ruedas'][1]['centro'][0]) / 2 - caja[0], cw), pc(piso_img - caja[1], ch)]
    info['origen_cuerpo'] = org
    # fotogramas
    m = muestras(sim); off = J['ruedas'][1]['centro'][0] - caja[0]   # del borde izquierdo de la caja al eje de adelante (px de la imagen)
    fr = {'mueve': [], 'cuerpo': [], 'del': [], 'tras': []}
    alto_caja = ch * s
    for (t, F, yf, yr, zf, zr, giro) in m:
        p = round(t / CICLO * 100, 3)
        x_izq = F - off * s
        xg = F - sim['base'] / 2                                    # el punto del piso entre las ruedas: ahí apoya el carro en la calle
        fr['mueve'].append([p, round(x_izq / (cw * s) * 100, 2)] + ([round(PS * (xg - HX) / (ch * s) * 100, 3)] if PS else []))
        h = (zf + zr) / 2; th = math.degrees(math.atan2(zf - zr, sim['base']))
        fr['cuerpo'].append([p, round(h / alto_caja * 100, 3), round(th, 3)])
        for w, y in (('del', yf), ('tras', yr)):
            dw = capas['rueda-' + w]['alto_px'] * s
            fr[w].append([p, round(y / dw * 100, 2), round(giro % 360000, 1)])
    info['fotogramas'] = fr
    info['pasada_s'] = round(sim['dur'], 3)
    # salpicaduras: dónde, cuándo
    hoja = Image.open(CAR + 'salpica-hoja.png').convert('RGB'); a = np.asarray(hoja).astype(float)
    r_, g_, b_ = a[..., 0], a[..., 1], a[..., 2]; verde = g_ - np.maximum(r_, b_); al = np.clip((160 - verde) / 140, 0, 1)
    rgb = a.copy(); rgb[..., 1] = g_ - np.clip(verde, 0, None) * (1 - al)
    Y0, Y1 = 150, 906                                  # la raya de abajo de la hoja (909 a 915) queda fuera
    cel = hoja.width // 4; tam = None
    for i in range(4):
        c = np.dstack([rgb, al * 255])[Y0:Y1, i * cel:(i + 1) * cel]
        q = (c[..., 3] > 128); lab, n = ndimage.label(q); sz = ndimage.sum(q, lab, range(1, n + 1))
        c[..., 3] *= np.isin(lab, 1 + np.flatnonzero(sz >= 30))     # fuera las motas sueltas del verde
        im = Image.fromarray(c.clip(0, 255).astype(np.uint8), 'RGBA')
        k2 = SALPICA_ANCHO / cel * dens; im = im.resize((round(im.width * k2), round(im.height * k2)), Image.LANCZOS)
        im.save(os.path.join(out, f'{pre}carro-salpica-{i + 1}.png'), optimize=True); tam = (cel, Y1 - Y0)
    sal = []
    for t, w in sim['golpes']:
        esc = 1 if w == 'del' else .75
        sal.append({'rueda': w, 'inicio': round(t / CICLO * 100, 3), 'escala': esc})
    info['salpica'] = {'srcs': [f'{pre}carro-salpica-{i + 1}.png' for i in range(4)], 'cuadro_ms': SALPICA_MS,
                       'left': pc(HX + 18 - SALPICA_ANCHO / 2, EW), 'width': pc(SALPICA_ANCHO, EW), 'bottom': pc(PISO + 16, EH), 'aspect': list(tam), 'golpes': sal}
    # el labio del charco: la escena misma, desde 2 px debajo del piso, en las columnas del charco. Tapa lo que baja de la llanta al
    # meterse al hueco: se ve hundirse en el agua. Son los mismos píxeles de la escena, así que quieto no se nota.
    esc = np.asarray(Image.open(ESC).convert('RGB')).astype(float)
    if CHARCO == 'calle':
        # el labio del hueco nuevo: el fondo con el parche de la calle puesto (calle_hueco.py), en sus píxeles, desde 2 px debajo de la
        # línea por donde pasan las llantas, que sube con la calle; arriba de esa línea es transparente. Solo se ve mientras una llanta baja.
        assert calle is not None, 'CHARCO=calle necesita el parche de la calle (calle_hueco.parche)'
        Cf = calle['_compuesto']['dia']; FH_, FW_ = Cf.shape[:2]; f = FW_ / EW
        X0, X1, YB = HUECO_X - HUECO_W // 2 - 70, HUECO_X + HUECO_W // 2 + 70, 1680
        lin = lambda x: PISO + PEND * (x - HUECO_X) + 2                 # en px de la escena de 2400
        x0, x1 = math.floor(X0 * f), math.ceil(X1 * f)
        y0, y1 = math.floor(min(lin(X0), lin(X1)) * f), math.ceil(YB * f)
        L = Cf[y0:y1, x0:x1].copy()
        if mascara:
            desde, color = mascara; yf = (np.arange(y0, y1) + .5) / FH_
            a = np.clip(1 - (yf - desde) / (1 - desde), 0, 1)[:, None, None]
            L = L * a + np.array(color, float) * (1 - a)
        xs_ = (np.arange(x0, x1) + .5) / f; ys_ = (np.arange(y0, y1) + .5) / f
        al = np.clip(ys_[:, None] - np.array([lin(x) for x in xs_])[None, :] + .5 / f, 0, 1 / f) * f   # 0 arriba de la línea, 1 debajo, un píxel de borde
        Image.fromarray(np.dstack([L, al * 255]).round().clip(0, 255).astype(np.uint8), 'RGBA').save(os.path.join(out, f'{pre}carro-labio.png'), optimize=True)
        info['labio'] = {'src': f'{pre}carro-labio.png', 'left': round(x0 / FW_ * 100, 4), 'top': round(y0 / FH_ * 100, 4),
                         'width': round((x1 - x0) / FW_ * 100, 4), 'fondo': 'el fondo de día con ' + calle['dia'] + ' puesto', 'mascara': mascara}
        # 20 oct (la app, escena de 282 px de alto a 360 × 780): el labio en PNG se aparta del fondo de 2,5 a 9,6 de promedio según el alto,
        # porque el navegador escala distinto la pieza y el fondo con su desvanecido. Una copia de las capas recortada (la «ventana») también
        # se aparta (1,0 a 1,7 en la Q a 360, con la cámara en scale(1.1)). Lo que queda: no se tapa nada; al carro se le recorta este
        # cuadrilátero (clip-path en .bz-espejo), así lo que se ve ahí es el fondo mismo. En % de la capa, borde de arriba como el PNG
        # (la línea 2 px debajo del piso): arriba izquierda, arriba derecha, abajo derecha, abajo izquierda.
        xa, xb = x0 / f, x1 / f
        info['labio']['clip'] = [[round(x0 / FW_ * 100, 4), round(lin(xa) * f / FH_ * 100, 4)], [round(x1 / FW_ * 100, 4), round(lin(xb) * f / FH_ * 100, 4)],
                                 [round(x1 / FW_ * 100, 4), round(y1 / FH_ * 100, 4)], [round(x0 / FW_ * 100, 4), round(y1 / FH_ * 100, 4)]]
        info['hueco'] = None
        info['golpes_s'] = [[round(t, 3), w] for t, w in sim['golpes']]
        info['zona'] = {'left': pc(HUECO_X - HUECO_W / 2, EW), 'right': pc(HUECO_X + HUECO_W / 2, EW), 'hondo_px': HUECO_D, 'charco': CHARCO,
                        'camino': {'x': HUECO_X, 'y': PISO, 'pendiente': PEND}}
        return info
    if CHARCO == 'nuevo':
        rgba, _ = _H; al = rgba[..., 3:] / 255
        E = (rgba[..., :3] * al + esc * (1 - al)).round()          # la escena con el hueco puesto
        ys, xs = np.where(al[..., 0] > .5); hx0, hy0, hx1, hy1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
        im = Image.fromarray(rgba[hy0:hy1, hx0:hx1].clip(0, 255).astype(np.uint8), 'RGBA'); im = im.resize((round(im.width * dens), round(im.height * dens)), Image.LANCZOS)
        im.save(os.path.join(out, f'{pre}carro-hueco.png'), optimize=True)
        info['hueco'] = {'src': f'{pre}carro-hueco.png', 'left': pc(hx0, EW), 'top': pc(hy0, EH), 'width': pc(hx1 - hx0, EW)}
    else:
        E = esc                                                     # el charco ya está en la escena: no hay pieza de hueco
        ys, xs = np.where(_C); hx0, hy0, hx1, hy1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
        info['hueco'] = None
    agua = np.zeros(E.shape[:2], bool); agua[hy0:hy1, hx0:hx1] = True
    X0, X1 = hx0, hx1; YB = 1680
    if CHARCO != 'nuevo':
        # REV-U del 19 oct: el labio iba a lo ancho del charco entero y, cortado de la escena de 2400, dejaba una costura fija sobre el
        # fondo de la Q (un webp de 1400 con pérdida). Ahora va solo donde baja la llanta, más 70 px a cada lado
        # (la llanta, de radio 62, se mete 52 px a cada lado de su centro con 28 de hondo), y con fondo se corta del mismo fondo.
        X0, X1 = HUECO_X - HUECO_W // 2 - 70, HUECO_X + HUECO_W // 2 + 70; agua[PISO:YB, X0:X1] = True
        if fondo:
            F = Image.open(fondo).convert('RGB'); f = F.width / EW
            x0, x1, y0, y1 = math.floor(X0 * f), math.ceil(X1 * f), math.floor((PISO + 2) * f), math.ceil(YB * f)
            assert y0 / f > PISO, 'el labio taparía la llanta en la calle lisa'
            L = np.asarray(F.crop((x0, y0, x1, y1))).astype(float)
            if mascara:
                desde, color = mascara; yf = (np.arange(y0, y1) + .5) / F.height
                a = np.clip(1 - (yf - desde) / (1 - desde), 0, 1)[:, None, None]
                L = L * a + np.array(color, float) * (1 - a)
            Image.fromarray(L.round().clip(0, 255).astype(np.uint8), 'RGB').save(os.path.join(out, f'{pre}carro-labio.png'), optimize=True)
            info['labio'] = {'src': f'{pre}carro-labio.png', 'left': round(x0 / F.width * 100, 4), 'top': round(y0 / F.height * 100, 4),
                             'width': round((x1 - x0) / F.width * 100, 4), 'fondo': os.path.basename(fondo), 'mascara': mascara}
            info['golpes_s'] = [[round(t, 3), w] for t, w in sim['golpes']]
            info['zona'] = {'left': pc(HUECO_X - HUECO_W / 2, EW), 'right': pc(HUECO_X + HUECO_W / 2, EW), 'hondo_px': HUECO_D, 'charco': CHARCO}
            return info
    lab_al = np.zeros(E.shape[:2], bool)
    for x in range(X0, X1):
        col = np.where(agua[:, x])[0]
        if len(col): lab_al[PISO + 2:YB, x] = True
    Y0l = int(np.where(lab_al.any(1))[0].min())
    pz = np.dstack([E, lab_al * 255])[Y0l:YB, X0:X1].clip(0, 255).astype(np.uint8)
    im = Image.fromarray(pz, 'RGBA'); im = im.resize((round(im.width * dens), round(im.height * dens)), Image.LANCZOS); im.save(os.path.join(out, f'{pre}carro-labio.png'), optimize=True)
    info['labio'] = {'src': f'{pre}carro-labio.png', 'left': pc(X0, EW), 'top': pc(Y0l, EH), 'width': pc(X1 - X0, EW)}
    info['golpes_s'] = [[round(t, 3), w] for t, w in sim['golpes']]
    # donde la llanta baja (en % del ancho de la escena) y cuánto (px de la escena de 2400): lo usa chk_carro.py
    info['zona'] = {'left': pc(HUECO_X - HUECO_W / 2, EW), 'right': pc(HUECO_X + HUECO_W / 2, EW), 'hondo_px': HUECO_D, 'charco': CHARCO}
    return info

def recorte(I):
    """El clip-path de .bz-espejo (20 oct): toda la capa menos el labio (labio.clip) y lo que tiene debajo hasta el borde, en el marco
    espejado (x → 100 − x). Lo que el labio tapaba del carro ahora no se pinta, y ahí se ve el fondo tal cual."""
    (xa, ya), (xb, yb) = I['labio']['clip'][:2]
    m = lambda x: round(100 - x, 4)
    pts = [(100, 0), (0, 0), (0, 100), (m(xb), 100), (m(xb), yb), (m(xa), ya), (m(xa), 100), (100, 100)]
    return 'polygon(' + ','.join(f'{x}% {y}%' for x, y in pts) + ')'

def html_css(I, sel, pre='', recortar=False):
    """El carro en HTML y CSS. sel: lo que lleva delante cada regla para que corra (por ejemplo '.bz-fin '); pre: prefijo de las rutas.
    recortar (20 oct): si el labio trae 'clip' y el carro va espejado, no hay labio: .bz-espejo lleva clip-path (recorte()) y el hueco
    de la calle tapa la llanta solo, con los píxeles del fondo. Si no, el <img> del labio PNG de antes (LABIO=png también lo deja).
    Todo en % de la escena; solo transform y opacity. Devuelve (html, css)."""
    C, c = I['caja'], I['capas']; ciclo = f"{I['ciclo_s']}s"; esp = f"{I['espera_s']}s"
    pieza = lambda cl, d: f'<img class="{cl}" src="{pre}{d["src"]}" alt="" style="left:{d["left"]}%;top:{d["top"]}%;width:{d["width"]}%">'
    S = I['salpica']
    sal = ''.join(f'<div class="bz-salpica bz-salpica-{i + 1}" style="left:{S["left"]}%;bottom:{round(100 - S["bottom"], 3)}%;width:{S["width"]}%;--e:{g["escala"]}">'
                  + ''.join(f'<img class="bz-sp{k + 1}" src="{pre}{src}" alt="">' for k, src in enumerate(S['srcs'])) + '</div>' for i, g in enumerate(S['golpes']))
    html = (f'<div class="bz-carro" style="top:{C["top"]}%;width:{C["width"]}%;aspect-ratio:{C["aspect"][0]}/{C["aspect"][1]}">'
            f'<div class="bz-carro-c">{pieza("", c["pozo"])}</div>{pieza("bz-rueda bz-rueda-tras", c["rueda-tras"])}{pieza("bz-rueda bz-rueda-del", c["rueda-del"])}'
            f'<div class="bz-carro-c">{pieza("", c["cuerpo"])}</div></div>' + sal)
    V = recortar and I['labio'].get('clip') and I.get('sentido') == 'izq' and os.environ.get('LABIO') != 'png'
    if V:
        pol = recorte(I); html = f'<div class="bz-espejo" style="-webkit-clip-path:{pol};clip-path:{pol}">' + html + '</div>'
    else:
        if I.get('sentido') == 'izq': html = '<div class="bz-espejo">' + html + '</div>'
        html += pieza('bz-labio', I['labio'])
    if I.get('hueco'): html = pieza('bz-hueco', I['hueco']) + html   # el hueco nuevo (CHARCO=nuevo), quieto en la calle, detrás del carro
    F = I['fotogramas']; o = I['origen_cuerpo']
    kf = lambda nom, filas, f: f'@keyframes {nom}{{' + ''.join(f'{r[0]}%{{transform:{f(r)}}}' for r in filas) + f'100%{{transform:{f(filas[-1])}}}}}'
    th = I.get('pendiente_deg')
    mv = (lambda r: f'translate({r[1]}%,{r[2]}%) rotate({th}deg)') if th else (lambda r: f'translateX({r[1]}%)')
    css = ('.bz-carro{position:absolute;left:0;transform:translateX(-200%)' + (f';transform-origin:{o[0]}% {o[1]}%' if th else '') + '}\n'
           + ('.bz-espejo{position:absolute;left:0;top:0;width:100%;height:100%;transform:scaleX(-1);pointer-events:none}\n' if I.get('sentido') == 'izq' else '') +
           '.bz-carro img,.bz-salpica img' + ('' if V else ',.bz-labio') + (',.bz-hueco' if I.get('hueco') else '') + '{position:absolute;max-width:none;height:auto}\n' +
           f'.bz-carro-c{{position:absolute;left:0;top:0;width:100%;height:100%;transform-origin:{o[0]}% {o[1]}%}}\n'
           f'{sel}.bz-carro{{animation:bzCarro {ciclo} linear {esp} infinite}}{sel}.bz-carro-c{{animation:bzCarroC {ciclo} linear {esp} infinite}}'
           f'{sel}.bz-rueda-del{{animation:bzRuedaD {ciclo} linear {esp} infinite}}{sel}.bz-rueda-tras{{animation:bzRuedaT {ciclo} linear {esp} infinite}}\n'
           + kf('bzCarro', F['mueve'], mv) + '\n'
           + kf('bzCarroC', F['cuerpo'], lambda r: f'translateY({r[1]}%) rotate({r[2]}deg)') + '\n'
           + kf('bzRuedaD', F['del'], lambda r: f'translateY({r[1]}%) rotate({r[2]}deg)') + '\n'
           + kf('bzRuedaT', F['tras'], lambda r: f'translateY({r[1]}%) rotate({r[2]}deg)') + '\n'
           '.bz-salpica{position:absolute;aspect-ratio:' + f'{S["aspect"][0]}/{S["aspect"][1]}' + ';transform:scale(var(--e));transform-origin:50% 100%}.bz-salpica img{left:0;top:0;width:100%;opacity:0}\n')
    ms = S['cuadro_ms'] / 1000 / I['ciclo_s'] * 100
    for i, g in enumerate(S['golpes']):
        for k in range(4):
            a = g['inicio'] + k * ms; b = a + ms if k < 3 else a + 2.5 * ms
            pasos = f'0%,{round(a - .001, 3)}%{{opacity:0}}{round(a, 3)}%{{opacity:1}}' + (f'{round(b - .001, 3)}%{{opacity:1}}{round(b, 3)}%{{opacity:0}}' if k < 3 else f'{round(b, 3)}%{{opacity:0}}')
            css += f'@keyframes bzSal{i + 1}{k + 1}{{{pasos}100%{{opacity:0}}}}{sel}.bz-salpica-{i + 1} .bz-sp{k + 1}{{animation:bzSal{i + 1}{k + 1} {ciclo} linear {esp} infinite}}\n'
    if V: pass   # sin labio: nada que prender
    elif I.get('hueco'):
        css += '.bz-labio{opacity:0}' + f'{sel}.bz-labio{{opacity:1}}\n'
    else:
        # en el charco de la escena, el labio se ve solo mientras alguna llanta baja (más 0,15 s a cada lado, con 0,1 s de fundido):
        # así, quieto, el charco es solo la escena (la REV-U del 19 oct halló una costura fija con el labio siempre puesto)
        hon = [r[0] for k in ('del', 'tras') for r in F[k] if abs(r[1]) > .01]
        m, f = .15 / I['ciclo_s'] * 100, .1 / I['ciclo_s'] * 100; a0, a1 = min(hon) - m, max(hon) + m
        css += ('.bz-labio{opacity:0}' + f'@keyframes bzLabio{{0%,{round(a0 - f, 3)}%{{opacity:0}}{round(a0, 3)}%,{round(a1, 3)}%{{opacity:1}}{round(a1 + f, 3)}%,100%{{opacity:0}}}}'
                + f'{sel}.bz-labio{{animation:bzLabio {ciclo} linear {esp} infinite}}\n')
    return html, css

if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    I = piezas(d, '', 1.0); json.dump(I, open(os.path.join(d, 'carro-anim.json'), 'w'), indent=1)
    print('pasada', I['pasada_s'], 's; golpes', I['golpes_s'], '; fotogramas', {k: len(v) for k, v in I['fotogramas'].items()})
