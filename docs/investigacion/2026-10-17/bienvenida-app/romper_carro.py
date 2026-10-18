# Arma las copias rotas a propósito de la Q con el carro, para ver fallar chk_carro.py. No imprime nada de la línea const WEBP=.
# Uso: python3 -I romper_carro.py mal|rev|rev2|rev3 entrada/index.html salida/index.html   (después copiar stk/ e icons/ junto a la salida)
#   mal (qc3-mal, f24804b1 desde qc3 b153c8db): el hueco al 85 %, el carro en top:76.5% y sin la regla de reducir movimiento del carro;
#   rev (qc3-rev, f546badf; la armó a mano la revisión del 18 oct): sin la animación de la carrocería (bzCarroC), las ruedas sin girar y el labio siempre invisible;
#   rev2 (qc3-rev2, f8653abb): la carrocería al revés (sube y levanta la nariz) y el labio antes del hueco, detrás del carro;
#   rev3: solo el cabeceo de la carrocería al revés (el translateY igual).
import sys, re
modo, ent, sal = sys.argv[1:4]
s = open(ent, encoding='utf-8').read()
def cambia(a, b):
    global s
    assert s.count(a) == 1, f'no aparece una vez: {a[:60]}'
    s = s.replace(a, b)
if modo == 'mal':
    cambia('class="bz-hueco" src="stk/barrio-carro-hueco.png" alt="" style="left:47.583%', 'class="bz-hueco" src="stk/barrio-carro-hueco.png" alt="" style="left:85%')
    cambia('<div class="bz-carro" style="top:77.514%', '<div class="bz-carro" style="top:76.5%')
    cambia('.bz-carro,.bz-salpica{display:none!important}', '')
elif modo == 'rev':
    cambia('.bz-fin .bz-carro-c{animation:bzCarroC 25s linear 4s infinite}', '')
    for k in ('bzRuedaD', 'bzRuedaT'):
        assert s.count('@keyframes ' + k + '{') == 1
        i = s.index('@keyframes ' + k + '{'); j = s.index('\n', i)
        s = s[:i] + re.sub(r'rotate\([-0-9.e]+deg\)', 'rotate(0deg)', s[i:j]) + s[j:]
    cambia('.bz-labio{opacity:0}.bz-fin .bz-labio{opacity:1}', '.bz-labio{opacity:0}')
elif modo == 'rev2':
    assert s.count('@keyframes bzCarroC{') == 1 and s.count('<img class="bz-labio"') == 1
    i = s.index('@keyframes bzCarroC{'); j = s.index('\n', i)
    s = s[:i] + re.sub(r'translateY\(([-0-9.e]+)%\) rotate\(([-0-9.e]+)deg\)', lambda m: f'translateY({-float(m.group(1))}%) rotate({-float(m.group(2))}deg)', s[i:j]) + s[j:]
    k = s.index('<img class="bz-labio"'); e = s.index('>', k) + 1; lab = s[k:e]; s = s[:k] + s[e:]
    cambia('<img class="bz-hueco"', lab + '<img class="bz-hueco"')
elif modo == 'rev3':
    assert s.count('@keyframes bzCarroC{') == 1
    i = s.index('@keyframes bzCarroC{'); j = s.index('\n', i)
    s = s[:i] + re.sub(r'rotate\(([-0-9.e]+)deg\)', lambda m: f'rotate({-float(m.group(1))}deg)', s[i:j]) + s[j:]
else:
    sys.exit('modo: mal, rev, rev2 o rev3')
open(sal, 'w', encoding='utf-8').write(s)
