# Capas de la maqueta de bienvenidas (código que integra el arte de Weave, no dibuja).
# Uso: python3 -I docs/investigacion/2026-10-17/bienvenidas/preparar_capas.py docs/investigacion/2026-10-17/bienvenidas/img
# Todo sale a 1600 px de ancho (escala 2/3 de la escena de 2400). Capas por modo (dia/noche):
#   fondo-*.webp  la escena entera (cielo y estrellas incluidos), va atrás
#   frente-*.webp la escena con el cielo y las estrellas transparentes, va delante de las nubes
#   nube-*-N.png, pájaros y cuadros de vuelo a la misma escala.
import sys, json
import numpy as np
from PIL import Image
from scipy import ndimage
out = sys.argv[1]
W = '/mnt/project-files/diseno/weave-17oct/'
K = 1600 / 2400
def esc(im):
    return im.resize((round(im.width * K), round(im.height * K)), Image.LANCZOS)
for modo in ('dia', 'noche'):
    base = Image.open(W + f'calle-{modo}-base.png').convert('RGB')
    a = np.asarray(base).astype(int)
    cielo_c = a[30, 1500]
    dist = np.abs(a - cielo_c).sum(2)
    cielo = dist < (40 if modo == 'dia' else 15)
    otros, n = ndimage.label(~cielo)
    areas = ndimage.sum(~cielo, otros, range(1, n + 1))
    cielo |= np.isin(otros, [i + 1 for i, s in enumerate(areas) if s < 600])
    if modo == 'noche':
        cielo = ~ndimage.binary_dilation(~cielo, iterations=2)
    # solo el cielo de arriba: lo que está bajo los techos nunca es cielo
    cielo[900:] = False
    al = Image.fromarray(((~cielo) * 255).astype('uint8'))
    frente = base.convert('RGBA'); frente.putalpha(al)
    esc(base).save(f'{out}/fondo-{modo}.webp', quality=82)
    esc(frente).save(f'{out}/frente-{modo}.webp', quality=82)
    pre = 'nube-dia' if modo == 'dia' else 'nube-noche'
    for k in (1, 2, 4, 5):  # la 3 no se usa
        p = Image.open(W + f'piezas/{pre}-{k}.png')
        p.resize((round(p.width * K * 0.5), round(p.height * K * 0.5)), Image.LANCZOS).save(f'{out}/{pre}-{k}.png', optimize=True)
info = {}
for nom in ['yig-cable2-4', 'yig-cable3-2', 'yig-noche-6', 'yig-noche-5', 'yig-posado-2', 'yig-posado-5',
            'yig-vuelo-1', 'yig-vuelo-2', 'yig-vuelo-3', 'yig-vuelo-4']:
    p = Image.open(W + f'piezas/{nom}.png')
    # todos a la misma escala (F), para que no cambien de tamaño entre sí; alcanza para verlos hasta 2,5 veces más grandes
    F = 0.34
    q = p.resize((round(p.width * F), round(p.height * F)), Image.LANCZOS)
    q.save(f'{out}/{nom}.png', optimize=True)
    d = {'w': q.width, 'h': q.height}
    try:
        j = json.load(open(W + f'piezas/{nom}.json'))
        d['cable_y'] = round(j['cable_y_centro'] * F, 1); d['grados'] = j['grados']
    except FileNotFoundError:
        al = np.asarray(q)[..., 3]
        d['pie_y'] = int(np.nonzero(al.max(1) > 128)[0].max())
    if nom.startswith('yig-vuelo'):
        qq = np.asarray(q).astype(int)
        o = (qq[..., 0] > 170) & (qq[..., 1] > 120) & (qq[..., 2] < 100) & (qq[..., 3] > 128)
        ys, xs = np.nonzero(o)
        d['pico'] = [int(xs.max()), round(float(ys[xs >= xs.max() - 2].mean()), 1)]
    info[nom] = d
# los cables de la escena (a 1600 px): altura de los 3 primeros cables cada 20 px, para apoyar los pájaros
a = np.asarray(Image.open(W + 'calle-dia-base.png').convert('RGB')).astype(int)
cc = a[30, 1500]
cables = {}
for x in range(0, 2400, 30):
    d_ = np.abs(a[:560, x] - cc).sum(1)
    f = [i for i in range(140, 560) if d_[i] > 60]
    g = []
    for i in f:
        if g and i - g[-1][-1] <= 2: g[-1].append(i)
        else: g.append([i])
    cables[round(x * K)] = [round(sum(k) / len(k) * K, 1) for k in g if len(k) >= 3][:3]
info['_cables'] = cables
info['_escala_piezas'] = 0.34
info['_escala_mundo'] = K
json.dump(info, open(f'{out}/piezas.json', 'w'), indent=1)
print(json.dumps(info))
