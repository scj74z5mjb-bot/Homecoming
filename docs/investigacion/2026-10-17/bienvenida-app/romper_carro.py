# Arma las copias rotas a propósito de la Q con el carro, para ver fallar chk_carro.py. No imprime nada de la línea const WEBP=.
# Uso: python3 -I romper_carro.py mal|rev|rev2|rev3 entrada/index.html salida/index.html   (después copiar stk/ e icons/ junto a la salida)
#   mal (qc4-mal, desde qc4; ver salidas/md5.txt): el labio al 85 % (ya no tapa la zona del charco donde baja la llanta), el carro en top:69.9%
#       (las ruedas flotan) y sin la regla de reducir movimiento del carro. Hasta el 19 oct movía el hueco nuevo (.bz-hueco), que ya no existe;
#   rev (la armó a mano la revisión del 18 oct): sin la animación de la carrocería (bzCarroC), las ruedas sin girar y el labio siempre invisible;
#   rev2: la carrocería al revés (sube y levanta la nariz) y el labio antes del carro, detrás de las ruedas;
#   rev3: solo el cabeceo de la carrocería al revés (el translateY igual).
import sys, re
modo, ent, sal = sys.argv[1:4]
s = open(ent, encoding='utf-8').read()
def cambia(a, b):
    global s
    assert s.count(a) == 1, f'no aparece una vez: {a[:60]}'
    s = s.replace(a, b)
if modo == 'mal':
    cambia('class="bz-labio" src="stk/barrio-carro-labio.png" alt="" style="left:68.7143%', 'class="bz-labio" src="stk/barrio-carro-labio.png" alt="" style="left:85%')
    cambia('<div class="bz-carro" style="top:70.923%', '<div class="bz-carro" style="top:69.9%')
    cambia('.bz-carro,.bz-salpica{display:none!important}', '')
elif modo == 'rev':
    cambia('.bz-fin .bz-carro-c{animation:bzCarroC 25s linear 4s infinite}', '')
    for k in ('bzRuedaD', 'bzRuedaT'):
        assert s.count('@keyframes ' + k + '{') == 1
        i = s.index('@keyframes ' + k + '{'); j = s.index('\n', i)
        s = s[:i] + re.sub(r'rotate\([-0-9.e]+deg\)', 'rotate(0deg)', s[i:j]) + s[j:]
    cambia('.bz-fin .bz-labio{animation:bzLabio 25s linear 4s infinite}', '')   # el labio siempre invisible (hasta el 19 oct: opacity:1 fijo)
elif modo == 'rev2':
    assert s.count('@keyframes bzCarroC{') == 1 and s.count('<img class="bz-labio"') == 1
    i = s.index('@keyframes bzCarroC{'); j = s.index('\n', i)
    s = s[:i] + re.sub(r'translateY\(([-0-9.e]+)%\) rotate\(([-0-9.e]+)deg\)', lambda m: f'translateY({-float(m.group(1))}%) rotate({-float(m.group(2))}deg)', s[i:j]) + s[j:]
    k = s.index('<img class="bz-labio"'); e = s.index('>', k) + 1; lab = s[k:e]; s = s[:k] + s[e:]
    cambia('<div class="bz-carro"', lab + '<div class="bz-carro"')
elif modo == 'rev3':
    assert s.count('@keyframes bzCarroC{') == 1
    i = s.index('@keyframes bzCarroC{'); j = s.index('\n', i)
    s = s[:i] + re.sub(r'rotate\(([-0-9.e]+)deg\)', lambda m: f'rotate({-float(m.group(1))}deg)', s[i:j]) + s[j:]
else:
    sys.exit('modo: mal, rev, rev2 o rev3')
open(sal, 'w', encoding='utf-8').write(s)
