# Capas de la bienvenida con la calle para la app (v7.72; tanda única 1A, 2A, 6B y 7A).
# Código que integra el arte de Weave: recorta, enmascara y escala. No dibuja (regla 8).
# Uso: python3 -I docs/investigacion/2026-10-17/bienvenida-app/capas.py docs/investigacion/2026-10-17/bienvenida-app
# Entradas:
#   la escena de la Q: docs/investigacion/2026-10-14/casa-weave/barrio/escena-{dia,noche}.webp (1400 × 1045)
#   la escena grande (para la máscara del cielo): /mnt/project-files/diseno/weave-17oct/calle-{dia,noche}-base.png (2400 × 1792)
#   las luces de noche (2A): /mnt/project-files/diseno/weave-15oct/noche-luces-nano.png (2400 × 1792)
#   nubes y yigüirros: /mnt/project-files/diseno/weave-17oct/piezas/*.png
#   dónde va cada pieza: docs/investigacion/2026-10-17/bienvenidas/img/variantes.json (la maqueta de bienvenidas, mundo de 1600 px)
# Salidas en <carpeta>/stk/ y <carpeta>/piezas-app.json. Todo lo que se coloca va en % de la escena, así sirve a cualquier tamaño.
import sys, os, json
import numpy as np
from PIL import Image
from scipy import ndimage

OUT = sys.argv[1]
STK = os.path.join(OUT, 'stk')
os.makedirs(STK, exist_ok=True)
AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, '..', '..', '..', '..'))
BARRIO = os.path.join(REPO, 'docs/investigacion/2026-10-14/casa-weave/barrio/')
VAR = os.path.join(REPO, 'docs/investigacion/2026-10-17/bienvenidas/img/variantes.json')
W17 = '/mnt/project-files/diseno/weave-17oct/'
LUCES = '/mnt/project-files/diseno/weave-15oct/noche-luces-nano.png'
EW, EH = 1400, 1045          # la escena de la app
MW, MH = 1600, 1792 * 1600 / 2400   # el mundo de la maqueta de bienvenidas
DENS = 1.25                  # píxeles de imagen por píxel del mundo de 1600: alcanza para 3× con la escena más ancha (643 px de CSS)
pct = lambda v, tot: round(v / tot * 100, 3)
V = json.load(open(VAR))
info = {'_nota': 'left, top y width en % del ancho o del alto de la escena (.bz-camara); origen del giro en % de la pieza', 'capas': {}, 'piezas': {}}

# 1 · máscara del cielo (misma regla que la maqueta: preparar_capas.py), hecha a 2400 y bajada a 1400
def cielo(modo):
    a = np.asarray(Image.open(W17 + f'calle-{modo}-base.png').convert('RGB')).astype(int)
    d = np.abs(a - a[30, 1500]).sum(2)
    c = d < (40 if modo == 'dia' else 15)
    otros, n = ndimage.label(~c)
    areas = ndimage.sum(~c, otros, range(1, n + 1))
    c |= np.isin(otros, [i + 1 for i, s in enumerate(areas) if s < 600])
    if modo == 'noche':
        c = ~ndimage.binary_dilation(~c, iterations=2)
    c[900:] = False
    return Image.fromarray(((~c) * 255).astype('uint8')).resize((EW, EH), Image.BOX)

# 2 · nubes: hasta dónde bajan (el frente solo hace falta ahí)
nubes = V['cielo']['dia']['nubes']
fondo_nube = 0
for n in nubes:
    p = Image.open(W17 + f'piezas/{n["src"]}.png')
    fondo_nube = max(fondo_nube, (n['top'] + n['w'] * p.height / p.width) / MH)
FILAS = int(np.ceil(fondo_nube * EH)) + 8
for modo in ('dia', 'noche'):
    esc = Image.open(BARRIO + f'escena-{modo}.webp').convert('RGBA')
    esc.putalpha(cielo(modo))
    esc.crop((0, 0, EW, FILAS)).save(f'{STK}/barrio-frente-{modo}.webp', quality=86, method=6)
info['capas']['frente'] = {'archivos': ['barrio-frente-dia.webp', 'barrio-frente-noche.webp'], 'w': EW, 'h': FILAS, 'left': 0, 'top': 0, 'width': 100, 'height': pct(FILAS, EH),
                           'que': 'la escena con el cielo transparente, solo las filas de arriba hasta donde bajan las nubes; va delante de las nubes'}

# 3 · luces de noche (2A): la noche con luces de Weave, solo donde cambian ventanas, puerta y la luz en las gradas y la acera
noche = np.asarray(Image.open(BARRIO + 'escena-noche.webp').convert('RGB')).astype(int)
luz = Image.open(LUCES).convert('RGB').resize((EW, EH), Image.LANCZOS)
L = np.asarray(luz).astype(int)
d = ndimage.gaussian_filter(np.abs(L - noche).sum(2).astype(float), 4)
zona = np.zeros_like(d, bool); zona[200:850, 40:1035] = True   # casa de la izquierda, la nuestra y la acera; fuera del cielo y del portón de la derecha
m = (d > 28) & zona
lab, n = ndimage.label(m)
areas = ndimage.sum(m, lab, range(1, n + 1))
m = np.isin(lab, [i + 1 for i, s in enumerate(areas) if s > 1500])   # solo manchas grandes: halos, puerta, gradas
m = ndimage.binary_fill_holes(ndimage.binary_closing(m, iterations=6))
m = ndimage.binary_dilation(m, iterations=6)
al = np.clip(ndimage.gaussian_filter(m.astype(float), 5) * 1.6, 0, 1)
ys, xs = np.nonzero(al > 0.01)
x0, x1, y0, y1 = int(xs.min()), int(xs.max()) + 1, int(ys.min()), int(ys.max()) + 1
capa = luz.convert('RGBA'); capa.putalpha(Image.fromarray((al * 255).astype('uint8')))
capa.crop((x0, y0, x1, y1)).save(f'{STK}/barrio-luces-noche.webp', quality=86, method=6)
info['capas']['luces'] = {'archivos': ['barrio-luces-noche.webp'], 'w': x1 - x0, 'h': y1 - y0, 'left': pct(x0, EW), 'top': pct(y0, EH), 'width': pct(x1 - x0, EW), 'height': pct(y1 - y0, EH),
                          'manchas': int(ndimage.label(m)[1]), 'que': 'la noche con luces (Weave, 15 oct), solo donde cambia: las tres ventanas y la puerta, con su halo en la pared (y en los bajantes que tocan) y su luz en las gradas y la acera; se funde al entrar (2A)'}

# 4 · estrellas que titilan, del arte: el mismo sitio que las capas de la Q (que pintaba el código), pero con las estrellas de la noche con luces
for g in ('a', 'b'):
    a = np.asarray(Image.open(BARRIO + f'estrellas-{g}.png').convert('RGBA'))[..., 3] > 20
    lab, n = ndimage.label(a)
    cs = ndimage.center_of_mass(a, lab, range(1, n + 1))
    mm = np.zeros((EH, EW), float)
    yy, xx = np.mgrid[0:EH, 0:EW]
    for cy, cx in cs:
        mm = np.maximum(mm, np.clip((16 - np.hypot(yy - cy, xx - cx)) / 6, 0, 1))
    # solo los píxeles de la estrella: lo que brilla más que el cielo de la noche de antes (sin esto, el disco traía el cielo más claro de la noche con luces y dejaba un halo)
    brillo = L.sum(2) - np.median(noche[:200].reshape(-1, 3), 0).sum()
    mm *= np.clip((brillo - 60) / 120, 0, 1)
    filas = int(max(cy for cy, cx in cs)) + 20
    capa = luz.convert('RGBA'); capa.putalpha(Image.fromarray((mm * 255).astype('uint8')))
    capa.crop((0, 0, EW, filas)).save(f'{STK}/barrio-estrellas-{g}.webp', quality=90, method=6)
    info['capas'][f'estrellas-{g}'] = {'archivos': [f'barrio-estrellas-{g}.webp'], 'w': EW, 'h': filas, 'left': 0, 'top': 0, 'width': 100, 'height': pct(filas, EH),
                                       'estrellas': n, 'que': 'las estrellas de la noche con luces: en un disco de 16 px alrededor de cada una, solo lo que brilla más que el cielo; titilan sobre las de la escena'}

# 5 · piezas: nubes, yigüirros en el cable, en el techo, en el antepecho, en la acera, y el que vuela (4 cuadros)
def guarda(src, ancho_mundo):
    p = Image.open(W17 + f'piezas/{src}.png')
    w = min(p.width, round(ancho_mundo * DENS)); h = round(p.height * w / p.width)
    p.resize((w, h), Image.LANCZOS).save(f'{STK}/barrio-{src}.png', optimize=True)
    return p.width, p.height
def pieza(clave, d, deriva=None):
    pw, ph = guarda(d['src'], d['w'])
    alto = d['w'] * ph / pw
    r = {'src': f'barrio-{d["src"]}.png', 'left': pct(d['left'], MW), 'top': pct(d['top'], MH), 'width': pct(d['w'], MW), 'bottom': pct(d['top'] + alto, MH)}
    if d.get('rot'):
        r['rot'] = d['rot']; r['origen'] = [pct(d['ox'], d['w']), pct(d['oy'], alto)]
    if deriva:
        r['deriva'] = pct(deriva, d['w'])   # ± en % del ancho de la nube (30 px del mundo de 1600, como la maqueta)
    info['piezas'][clave] = r
for i, n in enumerate(V['cielo']['dia']['nubes']):
    pieza(f'nube-dia-{i}', n, 30)
for i, n in enumerate(V['cielo']['noche']['nubes']):
    pieza(f'nube-noche-{i}', n, 30)
for i, b in enumerate(V['cielo']['dia']['pajaros']):
    pieza(f'cable-dia-{i}', b)
for i, b in enumerate(V['cielo']['noche']['pajaros']):
    pieza(f'cable-noche-{i}', b)
pieza('techo', V['q']['dia']['pajaros'][0])
pieza('acera', V['q']['dia']['pajaros'][1])
# el del antepecho de la ventana de la derecha (el de «al doble» sin cielo, a tamaño normal): cuando el techo no cabe
P = V['_piezas']['yig-posado-2']; s = 70 * MW / 2400 / P['w']
pieza('antepecho', {'src': 'yig-posado-2', 'left': 1500 * MW / 2400, 'top': 1086 * MW / 2400 - P['pie_y'] * s, 'w': 70 * MW / 2400})
# el que vuela: 4 cuadros alineados en el pico; ancho del cuadro 1 en % de la escena; el resto en % de ese ancho
F1 = V['_piezas']['yig-vuelo-1']['w']
vmax = max(V['cielo']['dia']['vuelo']['ancho'], V['q']['dia']['vuelo']['ancho'])
cuadros = []
for k in range(1, 5):
    pz = V['_piezas'][f'yig-vuelo-{k}']
    guarda(f'yig-vuelo-{k}', vmax * pz['w'] / F1)
    cuadros.append({'src': f'barrio-yig-vuelo-{k}.png', 'width': pct(pz['w'], F1), 'left': -pct(pz['pico'][0], F1), 'mtop': round(-pct(pz['pico'][1], F1) + (4.6 if k == 4 else 0), 3)})   # el cuadro 4 baja 4 px del mundo, como en la maqueta (≈ 4,6 % del ancho del vuelo)
info['vuelo'] = {'cuadros': cuadros, 'orden': [0, 1, 2, 1, 0, 3, 3], 'cuadro_ms': 90, 'pasada_s': 9, 'ciclo_s': 16, 'sale': pct(-120, MW), 'llega': pct(MW + 120, MW),
                 'cielo': {'ancho': pct(V['cielo']['dia']['vuelo']['ancho'], MW), 'y': pct(V['cielo']['dia']['vuelo']['y'], MH), 'sube': pct(V['cielo']['dia']['vuelo']['sube'], MH),
                           'quieto': [V['cielo']['dia']['vuelo']['quieto'][0], pct(V['cielo']['dia']['vuelo']['quieto'][1], MH)]},
                 'bajo': {'ancho': pct(V['q']['dia']['vuelo']['ancho'], MW), 'y': pct(V['q']['dia']['vuelo']['y'], MH), 'sube': pct(V['q']['dia']['vuelo']['sube'], MH)},
                 'nota': 'cada cuadro: width y left en % del ancho del vuelo; mtop es margin-top, que en CSS también se mide sobre el ancho; el pico queda en el punto (0, 0) del vuelo; arriba y abajo: lo más alto y lo más bajo de su pasada, en % del alto de la escena'}
for k in ('cielo', 'bajo'):
    v = V[k if k == 'cielo' else 'q']['dia']['vuelo']; sc = v['ancho'] / F1
    arr = max(V['_piezas'][f'yig-vuelo-{i}']['pico'][1] for i in range(1, 5)) * sc
    aba = max(V['_piezas'][f'yig-vuelo-{i}']['h'] - V['_piezas'][f'yig-vuelo-{i}']['pico'][1] + (4 / sc if i == 4 else 0) for i in range(1, 5)) * sc
    info['vuelo'][k]['arriba'] = pct(v['y'] - v['sube'] - arr, MH); info['vuelo'][k]['abajo'] = pct(v['y'] + aba, MH)
# 6 · cuánto cielo hace falta para cada grupo: lo más alto de cada pieza, en fracción del alto de la escena
top = lambda ks: round(min(info['piezas'][k]['top'] for k in ks) / 100, 4)
info['umbral'] = {
  'cielo': top([k for k in info['piezas'] if k.startswith('cable')]),
  'techo': top(['techo']),
  'nota': 'f = fracción de arriba de la escena que la cámara no muestra. Con cielo si f ≤ umbral.cielo − 0,01; sin cielo, el del techo si f ≤ umbral.techo − 0,01 y si no el del antepecho. Además, cada yigüirro sin cielo (techo, antepecho, acera, el que vuela bajo) sale solo si cabe entero: su top ≥ f + 0,01 y su bottom ≤ lo que se ve abajo − 0,01 (piezas[].top/bottom y vuelo.bajo.arriba/abajo).'}
json.dump(info, open(os.path.join(OUT, 'piezas-app.json'), 'w'), indent=1, ensure_ascii=False)
tam = {f: os.path.getsize(os.path.join(STK, f)) for f in sorted(os.listdir(STK))}
print(json.dumps(info['umbral']), FILAS, info['capas']['luces'])
print(tam, sum(tam.values()))
