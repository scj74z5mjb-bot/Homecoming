# Pone en la maqueta de bienvenidas (../bienvenidas/img) las nubes de día nuevas y los 7 cuadros del aleteo nuevo (VIVA-17).
# Código que integra (escala y copia), no dibuja. Uso: python3 -I viva_maqueta.py
import json, os
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); IMG = os.path.join(AQUI, '..', 'bienvenidas', 'img')
VIVA = '/mnt/project-files/diseno/weave-17oct-viva/'
# nubes de día: mismo tamaño que las de antes en la maqueta (misma caja), así caen en el mismo sitio
for k in (1, 2, 4, 5):
    viejo = Image.open(f'{IMG}/nube-dia-{k}.png').size
    p = Image.open(VIVA + f'piezas-nubes/nube-dia-{k}.png')
    w = viejo[0]; p.resize((w, round(p.height * w / p.width)), Image.LANCZOS).save(f'{IMG}/nube-dia-{k}.png', optimize=True)
V = json.load(open(f'{IMG}/variantes.json'))
A = json.load(open(VIVA + 'recortes/cuadros.json'))
v1 = V['_piezas']['yig-vuelo-1']
F = v1['pico'][0] / (A['pico'][0] - A['cola_x'])     # el cuerpo (cola → pico) mide lo mismo que en el cuadro 1 viejo
NOM = ['a', 'treinta', 'nivel', 'abajo4', 'abajo5', 'subida2', 'plegado2']
for k, n in enumerate(NOM):
    p = Image.open(VIVA + f'recortes/{n}.png'); q = p.resize((round(p.width * F), round(p.height * F)), Image.LANCZOS)
    q.save(f'{IMG}/yig-aleteo-{k + 1}.png', optimize=True)
    V['_piezas'][f'yig-aleteo-{k + 1}'] = {'w': q.width, 'h': q.height, 'pico': [round(A['pico'][0] * F, 1), round(A['pico'][1] * F, 1)]}
json.dump(V, open(f'{IMG}/variantes.json', 'w'), indent=1)
print('escala', round(F, 4), V['_piezas']['yig-aleteo-1'])
