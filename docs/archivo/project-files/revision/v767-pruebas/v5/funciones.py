"""Saca el cuerpo de cada función por nombre (llaves balanceadas, sin mirar strings con llaves raras)
y compara entre copias. Uso: python3 -I funciones.py A.html B.html [C.html] -- nombre1 nombre2 ..."""
import sys, re, hashlib

def cuerpo(txt, nombre):
    m = re.search(r'(?<![\w.])function\s+' + re.escape(nombre) + r'\s*\(', txt)
    if not m:
        return None, None
    i = txt.index('{', m.end())
    # saltar la lista de parámetros: buscar el '{' que abre el cuerpo después del ')' que cierra
    depth = 0; j = m.end() - 1
    while True:
        c = txt[j]
        if c == '(':
            depth += 1
        elif c == ')':
            depth -= 1
            if depth == 0:
                break
        j += 1
    i = txt.index('{', j)
    depth = 0; k = i; q = None; esc = False
    while k < len(txt):
        c = txt[k]
        if q:
            if esc: esc = False
            elif c == '\\': esc = True
            elif c == q: q = None
        else:
            if c == '/' and txt[k+1:k+2] == '*':
                k = txt.index('*/', k + 2) + 2
                continue
            if c in '\'"`':
                q = c
            elif c == '{':
                depth += 1
            elif c == '}':
                depth -= 1
                if depth == 0:
                    break
        k += 1
    linea = txt.count('\n', 0, m.start()) + 1
    return txt[m.start():k + 1], linea

args = sys.argv[1:]
cut = args.index('--')
files, nombres = args[:cut], args[cut + 1:]
txts = [open(f, encoding='utf-8').read() for f in files]
for n in nombres:
    fila = [n]
    hs = []
    for t in txts:
        b, l = cuerpo(t, n)
        if b is None:
            fila.append('—'); hs.append(None)
        else:
            h = hashlib.md5(b.encode()).hexdigest()[:8]
            fila.append(f':{l} {h} ({len(b)})'); hs.append(h)
    igual = 'igual' if len(set(hs)) == 1 and hs[0] else 'CAMBIA'
    print(' | '.join(fila) + ' | ' + igual)
