"""Modelo de referencia de 6ad.2 en proto/v787 @ 2b880849: la cajita de hoy resta G (1 nov 00:17:46Z), la quincena pide tarjeta (6bb544dd)
y, desde el 16, la frase usa las cajitas q1 y q2' y no hay «Esta quincena no alcanza» (1 nov 10:11:41Z).

Escrito desde el texto del spec. Lo que el spec no define aquí y se toma de la app (6ad no lo cambia):
- `free` (freeCash, R6); `L`, el último día de pago (paydays().last, B4); q1 y q2 de la quincena (R10).
La frase de la quincena (N9 y N10) se calcula igual que en el spec: «Pasá {move}» si una cajita en rojo se cubre con la otra; si no,
«Esta quincena no alcanza por {short}» cuando la de hoy estaba en positivo y lo anotado la pone en rojo.
"""
IDS = ['casa', 'comida', 'pasajes', 'familia', 'gustos']


def pl(u, v):
    if u < 0 and v >= -u: return -u
    if v < 0 and u >= -v: return -v
    return None


def modelo(g, hoy, L, free, q1=None, q2=None):
    inc = round(g['salary']); ess = round(g['essentials'])
    card = inc > 0 and ess > 0                                    # 6ad.2 «Hay tarjeta»
    pro = g.get('pro') or {}
    gs = [x for x in (pro.get('g') or []) if L <= x['d'] <= hoy]  # B4
    Sg = sum(x['a'] for x in gs if x['k'] in IDS); O = sum(x['a'] for x in gs if x['k'] == 'otros')  # B5
    M = ess                                                        # B0 con grupos válidos (Σ a = ess) o 6ad.2 sin grupos
    G = max(0, Sg - M) + O if card else 0                          # B7 / 6ad.2
    nombre = None
    if G > 0: nombre = 'bg_more_row' if (O > 0 and G - O > 0) else ('bg_other' if O > 0 else 'bg_over_row')   # B7
    r = {'card': card, 'Sg': Sg, 'O': O, 'M': M, 'X': M - Sg, 'G': G, 'left': free - G, 'nombre': nombre}
    q = pro.get('q') or {}
    if card and q.get('on') is True and isinstance(q.get('a'), (int, float)) and 0 < q['a'] < inc:   # 6ad.4 (1 A): gratis; con tarjeta (6bb544dd)
        h = 1 if int(hoy[8:10]) <= 15 else 2
        r.update({'quin': True, 'h': h, 'Gh': G})                  # 6ad.2, decidido 1 nov: qh' = qh − G
        if q1 is not None:
            qh = q1 if h == 1 else q2; qhp = qh - G
            q1p = qhp if h == 1 else q1; q2p = qhp if h == 2 else q2
            if h == 2:                                             # 6ad.2, «La frase de la quincena desde el 16»: con q1 y q2', sin N10
                move = pl(q1, q2p); short = None
            else:                                                  # del 1 al 15, como antes (N9 y N10)
                move = pl(q1p, q2) if G > 0 else pl(q1, q2)
                short = -qhp if (move is None and qh >= 0 and qhp < 0) else None
            r.update({'qhp': qhp, 'q1p': q1p, 'q2p': q2p, 'move': move, 'short': short})
    else:
        r['quin'] = False
    return r
