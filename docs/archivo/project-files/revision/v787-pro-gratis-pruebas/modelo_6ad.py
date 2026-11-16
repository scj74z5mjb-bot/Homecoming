"""Modelo de referencia de 6ad.2 (v7.87, borrador): la cuenta sin grupos, sobre B4, B5, B7 y B9 de 6u.2.

Escrito desde el texto del spec en a94813a5. Lo que el spec no define aquí y se toma de la app:
- `free` (freeCash: salario − lo básico − deudas − ahorro − gastos del año; R6, sin cambios en 6ad);
- `L`, el último día de pago (paydays().last; B4, sin cambios);
- q1 y q2 de la quincena (R10, sin cambios).
Un mismo modelo para el PRO prendido y apagado: 6ad.2 dice que con grupos válidos M = Σ a_i = ess (B0) y sin grupos M = ess.
"""


def modelo(g, hoy, L, free):
    inc = round(g['salary']); ess = round(g['essentials'])
    card = inc > 0 and ess > 0                                   # 6ad.2 «Hay tarjeta»
    ids = ['casa', 'comida', 'pasajes', 'familia', 'gustos']
    G5 = [x for x in g['pro']['g'] if L <= x['d'] <= hoy]          # B4
    Sg = sum(x['a'] for x in G5 if x['k'] in ids); O = sum(x['a'] for x in G5 if x['k'] == 'otros')   # B5
    M = ess                                                       # B0 con grupos válidos (Σ a = ess) o 6ad.2 sin grupos
    G = max(0, Sg - M) + O if card else 0                         # B7 / 6ad.2
    r = {'card': card, 'Sg': Sg, 'O': O, 'M': M, 'G': G, 'left': free - G}
    q = g['pro']['q']
    if q.get('on') and inc > 0 and 0 < q['a'] < inc:              # la quincena prendida (6ad.4: gratis)
        dd = int(hoy[8:10]); h = 1 if dd <= 15 else 2; I = hoy[:7] + ('-01' if h == 1 else '-16')
        e1 = ess // 2; e2 = ess - e1; eh = e1 if h == 1 else e2
        GH = [x for x in g['pro']['g'] if I <= x['d'] <= hoy]
        Sgh = sum(x['a'] for x in GH if x['k'] in ids); Oh = sum(x['a'] for x in GH if x['k'] == 'otros')
        Gh = max(0, Sgh - eh) + Oh if card else 0                 # B9 / 6ad.2 «siempre que haya tarjeta y quincena»
        r.update({'quin': True, 'h': h, 'I': I, 'eh': eh, 'Sgh': Sgh, 'Oh': Oh, 'Gh': Gh})
    else:
        r['quin'] = False
    return r
