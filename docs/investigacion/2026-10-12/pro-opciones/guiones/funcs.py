# Extrae el código de una función JS por llaves balanceadas (simple: ignora llaves dentro de cadenas con plantillas; sirve para comparar).
import re, sys
def fuente(txt, nombre):
    m = re.search(r'(^|[;\s}])function ' + re.escape(nombre) + r'\(', txt, re.M)
    if not m: return None
    i = txt.index('{', m.end()); d = 0; j = i
    while True:
        c = txt[j]
        if c == '{': d += 1
        elif c == '}':
            d -= 1
            if d == 0: return txt[m.start():j + 1].lstrip(';} \n')
        j += 1
if __name__ == '__main__':
    a = open(sys.argv[1], encoding='utf-8').read(); b = open(sys.argv[2], encoding='utf-8').read()
    for n in sys.argv[3:]:
        x, y = fuente(a, n), fuente(b, n)
        print(n, 'igual' if x == y else 'DISTINTA', len(x or ''), len(y or ''))
