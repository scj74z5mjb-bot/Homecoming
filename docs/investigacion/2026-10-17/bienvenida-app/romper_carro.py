# Arma las copias rotas a propósito de la Q con el carro, para ver fallar chk_carro.py. No imprime nada de la línea const WEBP=.
# Uso: python3 -I romper_carro.py mal|rev|rev2|rev3 entrada/index.html salida/index.html   (después copiar stk/ e icons/ junto a la salida)
#   mal (qc4-mal, desde qc4; ver salidas/md5.txt): el labio al 85 % (ya no tapa la zona del charco donde baja la llanta), el carro en top:69.9%
#       (las ruedas flotan) y sin la regla de reducir movimiento del carro. Hasta el 19 oct movía el hueco nuevo (.bz-hueco), que ya no existe;
#   rev (la armó a mano la revisión del 18 oct): sin la animación de la carrocería (bzCarroC), las ruedas sin girar y el labio siempre invisible;
#   rev2: la carrocería al revés (sube y levanta la nariz) y el labio antes del carro, detrás de las ruedas;
#   rev3: solo el cabeceo de la carrocería al revés (el translateY igual).
#   (19 oct, la calle inclinada) recta: el carro en línea recta, como antes (sin el translateY de la calle ni el giro); sinparche: sin los parches
#   de la calle (vuelve el charco grande y no está el hueco); cada25: el carro (carrocería, ruedas y labio) cada 25 s, como antes.
#   derecha (19 oct, Wil pidió de derecha a izquierda): sin el espejo, el carro vuelve a ir de izquierda a derecha;
#   salfuera: la salpicada fuera del espejo (salta lejos del hueco); chico: el carro de 720 px (antes del 20 oct).
#   Para chk_cielo.py: ave30: el yigüirro cada 30 s; sinalas: el último cuadro del aleteo (alas cerradas) nunca se ve.
# Los números (dónde va el labio, el top del carro, el ciclo) salen de piezas-app.json, así sirven después de rehacer las piezas.
import sys, re, os, json
modo, ent, sal = sys.argv[1:4]
CI = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'piezas-app.json'), encoding='utf-8'))['carro']
CIC = f"{CI['ciclo_s']}s linear {CI['espera_s']}s infinite"
s = open(ent, encoding='utf-8').read()
def cambia(a, b):
    global s
    assert s.count(a) == 1, f'no aparece una vez: {a[:60]}'
    s = s.replace(a, b)
if modo == 'mal':
    cambia(f'class="bz-labio" src="stk/barrio-carro-labio.png" alt="" style="left:{CI["labio"]["left"]}%', 'class="bz-labio" src="stk/barrio-carro-labio.png" alt="" style="left:85%')
    cambia(f'<div class="bz-carro" style="top:{CI["caja"]["top"]}%', f'<div class="bz-carro" style="top:{round(CI["caja"]["top"] - 1, 3)}%')
    cambia('.bz-carro,.bz-salpica{display:none!important}', '')
elif modo == 'rev':
    cambia('.bz-fin .bz-carro-c{animation:bzCarroC ' + CIC + '}', '')
    for k in ('bzRuedaD', 'bzRuedaT'):
        assert s.count('@keyframes ' + k + '{') == 1
        i = s.index('@keyframes ' + k + '{'); j = s.index('\n', i)
        s = s[:i] + re.sub(r'rotate\([-0-9.e]+deg\)', 'rotate(0deg)', s[i:j]) + s[j:]
    cambia('.bz-fin .bz-labio{animation:bzLabio ' + CIC + '}', '')   # el labio siempre invisible (hasta el 19 oct: opacity:1 fijo)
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
elif modo == 'recta':
    assert s.count('@keyframes bzCarro{') == 1
    i = s.index('@keyframes bzCarro{'); j = s.index('\n', i)
    s = s[:i] + re.sub(r'translate\(([-0-9.e]+)%,[-0-9.e]+%\) rotate\([-0-9.e]+deg\)', r'translateX(\1%)', s[i:j]) + s[j:]
elif modo == 'sinparche':
    n = len(re.findall(r'<img class="bz-parche"[^>]*>', s)); assert n == 2, n
    s = re.sub(r'<img class="bz-parche"[^>]*>', '', s)
elif modo == 'cada25':
    n = s.count(CIC); assert n >= 4, n
    s = s.replace(CIC, CIC.replace(f"{CI['ciclo_s']}s ", '25s ', 1))   # todas: carrocería, ruedas y labio (hasta el 19 oct solo cambiaba bzCarro)
    # los fotogramas están en % del ciclo: se estiran por ciclo/25 para que la pasada dure lo mismo y solo cambie cada cuánto pasa (como qc5)
    f = CI['ciclo_s'] / 25
    for k in ('bzCarro', 'bzCarroC', 'bzRuedaD', 'bzRuedaT', 'bzLabio'):
        assert s.count('@keyframes ' + k + '{') == 1, k
        i = s.index('@keyframes ' + k + '{'); j = s.index('}}', i) + 2
        s = s[:i] + re.sub(r'([0-9]+(?:\.[0-9]+)?)%(?=[{,])', lambda m: m.group(0) if float(m.group(1)) >= 100 else f'{min(99.99, float(m.group(1)) * f):.3f}%', s[i:j]) + s[j:]
elif modo == 'derecha':   # sin el espejo: el carro va de izquierda a derecha por la calle espejada (como si no se hubiera dado vuelta)
    cambia('.bz-espejo{position:absolute;left:0;top:0;width:100%;height:100%;transform:scaleX(-1);', '.bz-espejo{position:absolute;left:0;top:0;width:100%;height:100%;')
elif modo == 'chico':   # el carro de antes del 20 oct: 720 px (30 % de la escena) en vez de 820
    cambia(f'<div class="bz-carro" style="top:{CI["caja"]["top"]}%;width:{CI["caja"]["width"]}%', f'<div class="bz-carro" style="top:{CI["caja"]["top"]}%;width:30.0%')
elif modo == 'salfuera':   # la salpicada fuera de .bz-espejo: salta en la calle espejada, lejos del hueco (la armó la REV-U del 20 oct)
    i = s.index('<div class="bz-espejo">'); j = s.index('<div class="bz-salpica bz-salpica-1"', i); k = s.index('<img class="bz-labio"', j)
    assert s[k - 6:k] == '</div>', s[k - 6:k]
    s = s[:j] + '</div>' + s[j:k - 6] + s[k:]
elif modo in ('ave30', 'sinalas'):
    VU = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'piezas-app.json'), encoding='utf-8'))['vuelo']
    if modo == 'ave30': cambia(f'.bz-fin .bz-vuelo{{animation:bzVuela {VU["ciclo_s"]}s linear 1.5s infinite}}', '.bz-fin .bz-vuelo{animation:bzVuela 30s linear 1.5s infinite}')
    else:
        NC = len(VU['cuadros']); m = re.findall(r'\.bz-fin \.bz-vuelo \.bz-f' + str(NC) + r'\{animation:[^}]*\}', s); assert len(m) == 1, m
        cambia(m[0], '')
else:
    sys.exit('modo: mal, rev, rev2, rev3, recta, sinparche, cada25, derecha, salfuera, chico, ave30 o sinalas')
open(sal, 'w', encoding='utf-8').write(s)
