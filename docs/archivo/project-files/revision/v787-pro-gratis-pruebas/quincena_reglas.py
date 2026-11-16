# Compara dos reglas para la cajita de la quincena de hoy sobre los casos de toggle.py (copia mínima, PRO apagado). Solo lee.
#  B9 (hoy): qhp = qh − Gh, con Gh = máx(0, Sgh − eh) + Oh desde el 1 o el 16.
#  «resta G» (propuesta para Wil): qhp = qh − G, el mismo G de «Lo que te queda» (período de B4, tope M).
# La frase de abajo (move/short) se calcula igual que proQuin en a94813a5.
# Uso: python quincena_reglas.py <toggle_min.json>
import json, sys
from collections import Counter
R = json.load(open(sys.argv[1], encoding='utf-8'))


def pl(u, v):
    if u < 0 and v >= -u: return -u
    if v < 0 and u >= -v: return -v
    return None


def frase(q1, q2, h, G_hoy):
    qh = q1 if h == 1 else q2; qhp = qh - G_hoy
    q1p = qhp if h == 1 else q1; q2p = qhp if h == 2 else q2
    move = pl(q1p, q2) if (G_hoy > 0 and h == 1) else pl(q1, q2)
    short = -qhp if (move is None and qh >= 0 and qhp < 0) else None
    return q1p, q2p, move, short


c = Counter()
for x in R['casos']:
    s, m = x['off'], x['modelo']; Q = s['Q']
    if Q is None or not m['card']: continue
    c['casos'] += 1
    for nombre, Gx in (('B9', m['Gh']), ('resta_G', m['G'])):
        q1p, q2p, move, short = frase(Q['q1'], Q['q2'], Q['h'], Gx)
        if nombre == 'B9':
            assert (q1p, q2p, move, short) == (Q['q1p'], Q['q2p'], Q['move'], Q['short']), x['k']
        if q1p + q2p != s['left']: c[nombre + ': no cuadra con «Lo que te queda»'] += 1
        if short is not None and s['left'] >= 0: c[nombre + ': «no alcanza» con «Lo que te queda» ≥ 0'] += 1
        if short is None and s['left'] < 0 and q1p >= 0 and q2p >= 0: c[nombre + ': cajitas en positivo con «No alcanza por»'] += 1
print(json.dumps(c, ensure_ascii=False, indent=1))
