# Pone en la maqueta de bienvenidas (../bienvenidas/img) las nubes de día nuevas y los 7 cuadros del aleteo nuevo (VIVA-17).
# Código que integra (escala y copia), no dibuja. Uso: python3 -I viva_maqueta.py. Se puede correr otra vez: todo sale de las piezas originales
import json, os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from linea_suave import suaviza   # línea más suave en los yigüirros de día (Wilmer, 17 oct 22:19Z)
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
# los cuadros del aleteo: los de la Q (capas.py): 12 + alas cerradas si están los intermedios (VUELO=7: los de antes) de Weave del 19 oct, si no los 6 + alas cerradas
ALE19 = '/mnt/project-files/diseno/weave-19oct-vuelo/recortes/'
DOCE = os.environ.get('VUELO') != '7' and os.path.exists(ALE19 + 'cuadros.json')   # VUELO=7: los de antes
if os.environ.get('VUELO') != '7' and not DOCE: sys.exit('faltan los cuadros del aleteo de Weave del 19 oct (' + ALE19 + 'cuadros.json); VUELO=7 para los 7 de antes')
REC = (ALE19 if os.environ.get('VUELO') != '12' else '/mnt/project-files/diseno/weave-19oct-vuelo/recortes-viejo12/') if DOCE else VIVA + 'recortes/'   # los 12 del 19 oct quedaron en recortes-viejo12
if DOCE: A = json.load(open(REC + 'cuadros.json')); F = v1['pico'][0] / (A['pico'][0] - A['cola_x'])
# Wilmer, 20 oct 00:34Z: «a ver si ya se ve muy muy fluido»: dos cuadros más de Weave donde la silueta saltaba en la subida (abajo4-medio salió casi igual a abajo4 y no va;
# subida-medio, subida2-medio) y fuera a-treinta, que era casi igual a treinta. 13 cuadros de 20 ms (260 ms) y el de alas cerradas. VUELO=12 deja los 12 del 19 oct.
PAREJO = ['a', 'treinta', 'treinta-nivel', 'nivel', 'nivel-abajo4', 'abajo4', 'abajo4-abajo5', 'abajo5', 'abajo5-subida2', 'subida-medio', 'subida2', 'subida2-medio', 'subida2-a', 'plegado2']
DOCE_N = ['a', 'a-treinta', 'treinta', 'treinta-nivel', 'nivel', 'nivel-abajo4', 'abajo4', 'abajo4-abajo5', 'abajo5', 'abajo5-subida2', 'subida2', 'subida2-a', 'plegado2']
if DOCE and os.environ.get('VUELO') != '12': assert all(os.path.exists(ALE19 + n + '.png') for n in PAREJO), 'faltan los cuadros del 20 oct; VUELO=12 para los del 19'
NOM = ((DOCE_N if os.environ.get('VUELO') == '12' else PAREJO) if DOCE
       else ['a', 'treinta', 'nivel', 'abajo4', 'abajo5', 'subida2', 'plegado2'])
DERIVA = float(os.environ.get('DERIVA', 90))   # cuánto van y vienen las nubes, px del mundo (antes 30): con la cámara quieta, se mueve el cielo
for k, n in enumerate(NOM):
    p = suaviza(Image.open(REC + f'{n}.png')); q = p.resize((round(p.width * F), round(p.height * F)), Image.LANCZOS)
    q.save(f'{IMG}/yig-aleteo-{k + 1}.png', optimize=True)
    V['_piezas'][f'yig-aleteo-{k + 1}'] = {'w': q.width, 'h': q.height, 'pico': [round(A['pico'][0] * F, 1), round(A['pico'][1] * F, 1)]}
# la colita (VIVA-17): la pieza de cola_pieza.py tal cual (escala de 2400) y su sitio en el mundo de 1600; gira sobre donde sale del cuerpo.
# El giro es el mismo de capas.py (piezas-app.json de la app), para que maqueta y app se muevan igual.
COLA = VIVA + 'cola/'; K = 1600 / 2400
GIRO = json.load(open(os.path.join(AQUI, '..', 'bienvenida-app', 'piezas-app.json')))['cola']
V['cola'] = {'giro': GIRO['giro'], 'ciclo_s': GIRO['ciclo_s'], 'espera_s': GIRO['espera_s']}
for modo in ('dia', 'noche'):
    J = json.load(open(COLA + f'cola-{modo}.json')); x0, y0, x1, y1 = J['caja']; px, py = J['pivote']
    Image.open(COLA + f'cola-{modo}.png').save(f'{IMG}/cola-{modo}.png', optimize=True)
    V['cola'][modo] = {'left': round(x0 * K, 1), 'top': round(y0 * K, 1), 'w': round((x1 - x0) * K, 1), 'ox': round((px - x0) * K, 1), 'oy': round((py - y0) * K, 1)}
# el carro que cae en el hueco (VIVA-17): las mismas piezas y fotogramas que en la Q (carro_anim.py), a 1 px de imagen por px del mundo de 1600;
# solo de día (la plantilla lo pone en la pantalla de día); sin movimiento no se muestra.
import carro_anim
from carro_anim import piezas as carro_piezas, html_css
if carro_anim.CHARCO == 'calle':
    # la calle sin el charco grande y con el hueco de antes más adelante, de día y de noche con la luna (calle_hueco.py; Wilmer, 19 oct 21:34–21:37Z).
    # Sale del fondo de la maqueta (1600 × 1195, sin desvanecido abajo) y va encima de él; el labio del carro sale del mismo compuesto.
    import calle_hueco
    CA = calle_hueco.parche(IMG, '', fondos=(f'{IMG}/fondo-dia.webp', f'{IMG}/fondo-noche.webp'), mascara=None)
    V['calle'] = {'dia': CA['dia'], 'noche': CA['noche'], 'left': round(CA['left'] * 16, 2), 'top': round(CA['top'] / 100 * 1195, 2), 'w': round(CA['width'] * 16, 2)}
    CI = carro_piezas(IMG, '', K, calle=CA)
else:
    V.pop('calle', None)
    CI = carro_piezas(IMG, '', K)
ch, cc = html_css(CI, '.mueve ', 'img/')
V['carro'] = {'html': ch, 'css': '.carro-capa{position:absolute;left:0;top:0;width:1600px;height:1195px}\n' + cc
              + '.pantalla:not(.mueve) .bz-carro,.pantalla:not(.mueve) .bz-salpica{display:none}\n'}
# el vuelo (19 oct): los mismos números que la Q (piezas-app.json, vuelo): cuadros, orden, cada cuántos ms, la ola, la pasada y el ciclo
VQ = json.load(open(os.path.join(AQUI, '..', 'bienvenida-app', 'piezas-app.json')))['vuelo']
V['vuelo'] = {'cuadros': [c['src'].replace('barrio-yig-', 'yig-').replace('.png', '') for c in VQ['cuadros']], 'orden': VQ['orden'], 'paso_ms': VQ['cuadro_ms'],
              'ola': VQ['ola'], 'pasada_ms': round(VQ['pasada_s'] * 1000), 'ciclo_ms': VQ['ciclo_s'] * 1000, 'deriva': DERIVA}
json.dump(V, open(f'{IMG}/variantes.json', 'w'), indent=1)
print('escala', round(F, 4), V['_piezas']['yig-aleteo-1'])
# los yigüirros de día que ya estaban (cable y posados), con la línea más suave: se rehacen desde la pieza original al mismo tamaño
for n in ('yig-cable2-4', 'yig-cable3-2', 'yig-posado-2', 'yig-posado-5'):
    tam = Image.open(f'{IMG}/{n}.png').size
    suaviza(Image.open(f'/mnt/project-files/diseno/weave-17oct/piezas/{n}.png')).resize(tam, Image.LANCZOS).save(f'{IMG}/{n}.png', optimize=True)
print('línea suave en', 7 + 4, 'piezas de día')
