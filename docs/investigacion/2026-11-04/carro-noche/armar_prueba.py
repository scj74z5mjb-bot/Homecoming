# Copia de prueba de la app (solo capturas): mete el carro de noche en la capa de noche de la bienvenida.
# Uso: python armar_prueba.py carpeta_app_origen carpeta_piezas_noche carpeta_destino
import sys, os, shutil, json
src, piezas, dst = sys.argv[1:4]
if os.path.exists(dst): shutil.rmtree(dst)
shutil.copytree(src, dst)
for f in os.listdir(piezas):
    if f.endswith('.png'): shutil.copy(os.path.join(piezas, f), os.path.join(dst, 'stk', f))
info = json.load(open(os.path.join(piezas, 'colocacion.json')))
p = os.path.join(dst, 'index.html'); s = open(p, encoding='utf-8').read()
i = s.find('function bzEscena(){'); j = s.find('<div class="bz-carro"', i); w = s.rfind('<div ', i, j)
k = w; depth = 0
while True:
    a = s.find('<div', k); b = s.find('</div>', k)
    if a != -1 and a < b: depth += 1; k = a + 4
    else:
        depth -= 1; k = b + 6
        if depth == 0: break
blk = s[w:k]
n = blk
for nom in ['cuerpo', 'rueda-tras', 'rueda-del', 'salpica-1', 'salpica-2', 'salpica-3', 'salpica-4']:
    n = n.replace(f'stk/barrio-carro-{nom}.png', f'stk/barrio-carro-{nom}-noche.png')
L = info['luz']; alto_caja = 683 * 1140 / 2509
luz = (f'<div class="bz-carro-c"><img class="bz-carro-luz" src="stk/barrio-carro-luz-noche.png" alt="" '
       f'style="left:{L["left_pct_cuerpo"]}%;top:{round(L["y_px_en_cuerpo"]/alto_caja*100,3)}%;width:{L["width_pct_cuerpo"]}%"></div>')
car = n.find('<div class="bz-carro"'); car = n.find('>', car) + 1
n = n[:car] + luz + n[car:]
# al final de la capa de noche
c = s.find('<div class="bz-capa bz-noche"', k)
d = c; depth = 0
while True:
    a = s.find('<div', d); b = s.find('</div>', d)
    if a != -1 and a < b: depth += 1; d = a + 4
    else:
        depth -= 1; d = b + 6
        if depth == 0: break
s = s[:d-6] + n + s[d-6:]
open(p, 'w', encoding='utf-8').write(s)
print('listo', luz)
