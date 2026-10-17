# Calcula dónde va cada pieza en cada versión de la maqueta (coordenadas del mundo de 1600 px) y lo guarda en img/variantes.json.
# Uso: python3 -I docs/investigacion/2026-10-17/bienvenidas/colocar.py docs/investigacion/2026-10-17/bienvenidas/img
# Misma lógica que armar_calle.py (nubes y pájaros sobre el cable real), pasada a CSS: left/top/width y un giro alrededor del punto del cable.
import sys, json, math
import numpy as np
from PIL import Image
img = sys.argv[1]
info = json.load(open(f'{img}/piezas.json'))
K = 1600 / 2400
a = np.asarray(Image.open('/mnt/project-files/diseno/weave-17oct/calle-dia-base.png').convert('RGB')).astype(int)
cc = a[30, 1500]
def cable_y(x, n):
    d = np.abs(a[:560, x] - cc).sum(1)
    f = [i for i in range(140, 560) if d[i] > 60]
    g = []
    for i in f:
        if g and i - g[-1][-1] <= 2: g[-1].append(i)
        else: g.append([i])
    g = [k for k in g if len(k) >= 3]
    return sum(g[n]) / len(g[n])
def en_cable(nom, ancho, x, n):
    p = info[nom]; s = ancho * K / p['w']
    real = math.degrees(math.atan((cable_y(x + 30, n) - cable_y(x - 30, n)) / 60))
    gira = p['grados'] - real            # lo que hay que girar (sentido de PIL: antihorario)
    cx, cy = p['w'] / 2 * s, p['cable_y'] * s
    return {'src': nom, 'left': round(x * K - cx, 1), 'top': round(cable_y(x, n) * K - cy, 1), 'w': round(ancho * K, 1),
            'ox': round(cx, 1), 'oy': round(cy, 1), 'rot': round(-gira, 1)}
def de_pie(nom, ancho, x, ypie):
    p = info[nom]; s = ancho * K / p['w']
    return {'src': nom, 'left': round(x * K, 1), 'top': round(ypie * K - p['pie_y'] * s, 1), 'w': round(ancho * K, 1), 'ox': 0, 'oy': 0, 'rot': 0}
NUBES = [(1, 620, 640, 40), (4, 260, 260, 150), (5, 560, 1500, 330), (2, 380, 2050, 40)]
def nubes(modo):
    pre = 'nube-dia' if modo == 'dia' else 'nube-noche'
    return [{'src': f'{pre}-{k}', 'left': round(x * K, 1), 'top': round(y * K, 1), 'w': round(w * K, 1)} for k, w, x, y in NUBES]
V = {}
for grande, clave in ((1, 'cielo'), (2, 'grandes')):
    V[clave] = {'recorte': [0, round(1792 * K, 1)],
        'dia': {'nubes': nubes('dia'), 'pajaros': [en_cable('yig-cable2-4', 84 * grande, 1300, 0), en_cable('yig-cable3-2', 88 * grande, 760, 1)],
                'vuelo': {'ancho': round(110 * grande * K, 1), 'y': round(330 * K, 1), 'sube': round(50 * K, 1), 'quieto': [0.43, round(430 * K, 1)]}},
        'noche': {'nubes': nubes('noche'), 'pajaros': [en_cable('yig-noche-6', 80 * grande, 1300, 0), en_cable('yig-noche-5', 84 * grande, 1450, 1)], 'vuelo': None}}
# Recorte desde 580 y no 630: la cámara amplía 1,1 y se come un 5 % de arriba; con 630 el yigüirro del techo perdía la cabeza.
V['q'] = {'recorte': [round(580 * K, 1), round(1792 * K, 1)],
    'dia': {'nubes': [], 'pajaros': [de_pie('yig-posado-2', 70, 1210, 722), de_pie('yig-posado-5', 80, 1660, 1372)],
            'vuelo': {'ancho': round(150 * K, 1), 'y': round(950 * K, 1), 'sube': round(60 * K, 1)}},
    'noche': {'nubes': [], 'pajaros': [], 'vuelo': None}}
# «Al doble» sin cielo: el del techo, al doble, se sale del recorte por arriba, así que se baja al antepecho de la ventana de la derecha.
V['q2'] = {'recorte': V['q']['recorte'],
    'dia': {'nubes': [], 'pajaros': [de_pie('yig-posado-2', 140, 1500, 1086), de_pie('yig-posado-5', 160, 1660, 1372)],
            'vuelo': {'ancho': round(300 * K, 1), 'y': round(950 * K, 1), 'sube': round(60 * K, 1)}},
    'noche': {'nubes': [], 'pajaros': [], 'vuelo': None}}
V['_piezas'] = {k: v for k, v in info.items() if not k.startswith('_')}
json.dump(V, open(f'{img}/variantes.json', 'w'), indent=1)
for k in ('cielo', 'grandes', 'q'):
    print(k, [(p['src'], p['left'], p['top'], p['rot']) for p in V[k]['dia']['pajaros']])
