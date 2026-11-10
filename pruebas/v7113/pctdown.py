"""v7113/pctdown.py · spec 6bl.2: el porcentaje hacia abajo (pctDown) da el entero exacto hacia abajo, también con montos rotos enormes.
Casos de Revisión (10 nov, 07:22Z): con dos montos de entre 10^304 y 10^306, P*100 se desbordaba y la pantalla decía 99 % cuando la cuenta da 50 %.
La referencia se calcula aquí con fracciones exactas (Fraction), no con la app. Lee pctDown de ../../app/index.html (o APP=carpeta) y la corre en Node.
Falla con 9a2cc5a7 (caso enorme_50). Uso: python v7113/pctdown.py"""
import json, os, re, subprocess, sys
from fractions import Fraction
from decimal import Decimal
AQUI = os.path.dirname(os.path.abspath(__file__))
APP = os.environ.get('APP') or os.path.join(AQUI, '..', '..', 'app')
html = open(os.path.join(APP, 'index.html'), encoding='utf-8').read()
m = re.search(r'function pctDown\(p,tt\)\{.*?\n', html)
assert m, 'no encontré pctDown'
src = re.sub(r'/\*.*?\*/', '', m.group(0))
def ref(p, tt):
    # hacia abajo del valor exacto; con montos que no caben en céntimos, del cociente exacto de los dos montos
    P, T = Fraction(Decimal(repr(p))), Fraction(Decimal(repr(tt)))
    if T <= 0: return 0
    return int((P * 100) // T) if abs(P) < 10**300 else int((P / T * 100) // 1)
C = {'exacto_29': (290, 1000), 'casi_100': (300000, 301000), 'medio': (0.5, 100), 'c5': (190000, 5190000),
     'enorme_50': (5e304, 1e305), 'enorme_33': (1e305, 3e305), 'enorme_igual': (1e308, 1e308), 'enorme_mitad_306': (5e305, 1e306)}
js = src + 'const C=' + json.dumps(C) + ';console.log(JSON.stringify(Object.fromEntries(Object.entries(C).map(([k,[p,t]])=>[k,pctDown(p,t)]))));'
out = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True, check=True).stdout)
R = {k: {'app': out[k], 'ref': ref(*v), 'ok': out[k] == ref(*v)} for k, v in C.items()}
print(json.dumps(R, ensure_ascii=False))
malos = [k for k, v in R.items() if not v['ok']]
assert not malos, 'fallan: ' + ', '.join(malos)
print('pctdown: todo bien')
