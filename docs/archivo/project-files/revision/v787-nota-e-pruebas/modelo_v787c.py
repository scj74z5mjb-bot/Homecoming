"""Modelo de referencia de 6ad.2 en proto/v787 @ ef0178af: lo de modelo_v787b (la cajita de hoy resta G; la quincena pide tarjeta;
desde el 16 la frase usa las cajitas y no hay «Esta quincena no alcanza») más la nota E: desde el 16, G se reparte por la fecha
de cada gasto. G1 = máx(0, Sg1 − M) + O1, con Sg1 y O1 de L a mín(hoy, día 15 de este mes); G2 = G − G1; q1' = q1 − G1; q2' = q2 − G2.
La hoja: cada quincena con su fila de G (nombre de B7 con su parte) solo si es más de 0.

Escrito desde el texto del spec. Lo que el spec no define aquí y se toma de la app (6ad no lo cambia):
- `free` (freeCash, R6); `L`, el último día de pago (paydays().last, B4); q1 y q2 de la quincena (R10).
"""
IDS = ['casa', 'comida', 'pasajes', 'familia', 'gustos']


def pl(u, v):
    if u < 0 and v >= -u: return -u
    if v < 0 and u >= -v: return -v
    return None


def nombreG(G, O):  # B7
    if G <= 0: return None
    return 'bg_more_row' if (O > 0 and G - O > 0) else ('bg_other' if O > 0 else 'bg_over_row')


def modelo(g, hoy, L, free, q1=None, q2=None):
    inc = round(g['salary']); ess = round(g['essentials'])
    card = inc > 0 and ess > 0                                    # 6ad.2 «Hay tarjeta»
    pro = g.get('pro') or {}
    gs = [x for x in (pro.get('g') or []) if L <= x['d'] <= hoy]  # B4
    Sg = sum(x['a'] for x in gs if x['k'] in IDS); O = sum(x['a'] for x in gs if x['k'] == 'otros')  # B5
    M = ess
    G = max(0, Sg - M) + O if card else 0                          # B7 / 6ad.2
    r = {'card': card, 'Sg': Sg, 'O': O, 'M': M, 'X': M - Sg, 'G': G, 'left': free - G, 'nombre': nombreG(G, O)}
    q = pro.get('q') or {}
    if card and q.get('on') is True and isinstance(q.get('a'), (int, float)) and 0 < q['a'] < inc:
        h = 1 if int(hoy[8:10]) <= 15 else 2
        if h == 1:
            G1, O1 = G, O
        else:                                                      # nota E: hasta el 15 de este mes
            fin = hoy[:7] + '-15'
            gs1 = [x for x in gs if x['d'] <= fin]                 # si L es después del 15, queda vacío y G1 = 0
            Sg1 = sum(x['a'] for x in gs1 if x['k'] in IDS); O1 = sum(x['a'] for x in gs1 if x['k'] == 'otros')
            G1 = max(0, Sg1 - M) + O1
        G2 = G - G1; O2 = O - O1
        r.update({'quin': True, 'h': h, 'Gh': G, 'G1': G1, 'G2': G2, 'O1': O1, 'O2': O2,
                  'nombre1': nombreG(G1, O1), 'nombre2': nombreG(G2, O2),
                  'previo': [x for x in gs if x['d'] < hoy[:7] + '-01'], 'L': L})
        if q1 is not None:
            qh = q1 if h == 1 else q2; qhp = qh - G
            q1p = q1 - G1; q2p = q2 - G2
            move = pl(q1p, q2p)
            short = (-qhp if (move is None and qh >= 0 and qhp < 0) else None) if h == 1 else None
            r.update({'qhp': qhp, 'q1p': q1p, 'q2p': q2p, 'move': move, 'short': short})
    else:
        r['quin'] = False
    return r
