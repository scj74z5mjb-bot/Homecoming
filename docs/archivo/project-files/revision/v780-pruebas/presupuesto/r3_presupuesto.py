# Modelo del revisor · borrador «El presupuesto del PRO (v7.80)» (claude/dreamy-faraday-wt46rh @ fbfd895), reglas B4–B7,
# con la quincena de 6q N6–N10 (proto/v7702-codigo). Escrito desde el texto, sin leer el JS de la app. 28 oct 2026. Solo lee.
# Uso: python3 -I r3_presupuesto.py [ESTADOS [SEMILLA]]
# Mide: (1) X = Σ r_i − O; (2) G = máx(0, −X); (3) barras entre 0 y 1; (4) arranca limpio el 1; (5) los casos fijos;
# (6) cuántas veces la quincena dice «no alcanza» (o «Pasá») mientras la tarjeta dice que quedan, en cada mitad del mes,
#     con la regla del borrador (Gh = máx(0, Sh − eh)) y con la propuesta del revisor para la segunda mitad (Gh = máx(0, S − M)).
import sys, json, random
from datetime import date, timedelta
IDS = ['casa', 'comida', 'pasajes', 'familia', 'gustos']

def periodo(hoy, regla, payday=30):
    if regla == 'A':  # B4 A: del 1 del mes de hoy a hoy
        return hoy.replace(day=1), hoy
    # B4 B (R4): del último día de pago a hoy (día de pago recortado al largo del mes)
    def dia_pago(y, m):
        ult = (date(y + (m == 12), m % 12 + 1, 1) - timedelta(days=1)).day
        return date(y, m, min(payday, ult))
    L = dia_pago(hoy.year, hoy.month)
    if L > hoy:
        y, m = (hoy.year - 1, 12) if hoy.month == 1 else (hoy.year, hoy.month - 1)
        L = dia_pago(y, m)
    return L, hoy

def tarjeta(grp, gastos, hoy, regla='A', payday=30):
    ini, fin = periodo(hoy, regla, payday)
    mes = [g for g in gastos if ini <= g['d'] <= fin]
    s = {i: sum(g['a'] for g in mes if g['k'] == i) for i in IDS}
    O = sum(g['a'] for g in mes if g['k'] == 'otros')
    S = sum(s.values()) + O                      # B5
    M = sum(grp.values())                        # B2
    X = M - S                                    # B6
    r = {i: grp[i] - s[i] for i in IDS}
    barra = min(1, max(0, S / M)) if M > 0 else None
    barritas = {i: (min(1, s[i] / grp[i]) if grp[i] > 0 else (1 if s[i] > 0 else 0)) for i in IDS}
    G = max(0, S - M)                            # B7
    return dict(M=M, S=S, O=O, X=X, r=r, s=s, G=G, barra=barra, barritas=barritas)

def quincena(grp, gastos, hoy, inc, a, dA, dB, yr, fund, propuesta=False):
    M = sum(grp.values()); a1 = min(round(a), inc); a2 = inc - a1
    e1 = M // 2; e2 = M - e1; y1 = yr // 2; y2 = yr - y1           # N6 con ess = M
    q1 = a1 - (e1 + dA + y1); q2 = a2 - (e2 + dB + y2 + fund)
    h = 1 if hoy.day <= 15 else 2; I = hoy.replace(day=1 if h == 1 else 16)
    Sh = sum(g['a'] for g in gastos if I <= g['d'] <= hoy)          # B7: todos, con «Otros»
    eh = e1 if h == 1 else e2
    if propuesta and h == 2:
        Smes = sum(g['a'] for g in gastos if hoy.replace(day=1) <= g['d'] <= hoy)
        Gh = max(0, Smes - M)
    else:
        Gh = max(0, Sh - eh)
    qh = q1 if h == 1 else q2; qhp = qh - Gh
    q1p = qhp if h == 1 else q1
    q2o = q2 + min(e2, Gh) if (propuesta == 'completa' and h == 1) else q2   # la otra cajita ya no cuenta lo básico que se gastó antes
    pl = lambda u, v: -u if (u < 0 and v >= -u) else (-v if (v < 0 and u >= -v) else None)
    move = pl(q1p, q2o) if (Gh > 0 and h == 1) else pl(q1, q2)       # N9
    short = -qhp if (move is None and qh >= 0 and qhp < 0) else None  # N10
    return dict(q1=q1, q2=q2, q2_otra=q2o, h=h, Gh=Gh, qhp=qhp, move=move, short=short, free=inc - M - dA - dB - yr - fund)

def g(d, a, k): return {'d': d, 'a': a, 'k': k}
D = lambda m, d: date(2026, m, d)

def fijos():
    R = {}
    maq = {'casa': 380000, 'comida': 220000, 'pasajes': 90000, 'familia': 60000, 'gustos': 50000}
    gm = [g(D(10, 5), 312500, 'casa'), g(D(10, 26), 96300, 'comida'), g(D(10, 20), 41200, 'pasajes'), g(D(10, 12), 12000, 'familia'), g(D(10, 22), 58900, 'gustos')]
    t = tarjeta(maq, gm, D(10, 28))
    R['maqueta'] = {'M': t['M'], 'X': t['X'], 'r': t['r'], 'G': t['G'], 'ok': t['M'] == 800000 and t['X'] == 279100 and t['r']['gustos'] == -8900 and t['G'] == 0}
    # Arranca limpio: el 1 de noviembre, sin gastos nuevos, todo vuelve al monto.
    t2 = tarjeta(maq, gm, D(11, 1)); R['arranca_limpio_1_nov'] = {'X': t2['X'], 'ok': t2['X'] == 800000 and all(t2['r'][i] == maq[i] for i in IDS)}
    # Otros dentro de lo básico (P3 A): ₡300,000 de «Otros» sin pasarse en ningún grupo.
    t3 = tarjeta(maq, gm + [g(D(10, 27), 300000, 'otros')], D(10, 28))
    R['otros_300mil'] = {'X': t3['X'], 'O': t3['O'], 'grupos_pasados': [i for i in IDS if t3['r'][i] < 0], 'G': t3['G'], 'suma_r_menos_O': sum(t3['r'].values()) - t3['O']}
    # Quincena: ₡1,300,000 al mes, ₡650,000 del 1 al 15, deuda ₡200,000 que vence el 20 (dB), ahorro ₡50,000, sin gastos del año.
    Q = dict(inc=1300000, a=650000, dA=0, dB=200000, yr=0, fund=50000)
    # Alquiler el 30: primera mitad gasta poco, segunda paga Casa entera. El mes queda dentro de lo básico.
    ga = [g(D(10, 3), 100000, 'comida'), g(D(10, 10), 50000, 'pasajes'), g(D(10, 20), 100000, 'comida'), g(D(10, 22), 60000, 'familia'),
          g(D(10, 25), 50000, 'gustos'), g(D(10, 30), 380000, 'casa')]
    hoy = D(10, 30); t4 = tarjeta(maq, ga, hoy)
    R['alquiler_el_30'] = {'tarjeta_X': t4['X'], 'borrador': quincena(maq, ga, hoy, **Q), 'propuesta': quincena(maq, ga, hoy, propuesta=True, **Q),
                           'plata_de_verdad_al_30': Q['inc'] - Q['dB'] - Q['fund'] - t4['S']}
    # Alquiler el 1: la primera mitad sí se pasa de su parte (lo de la quincena es plata de esa mitad).
    gb = [g(D(10, 1), 380000, 'casa'), g(D(10, 8), 60000, 'comida')]
    hoy = D(10, 10); t5 = tarjeta(maq, gb, hoy)
    R['alquiler_el_1'] = {'tarjeta_X': t5['X'], 'borrador': quincena(maq, gb, hoy, **Q)}
    # P1 B con B7: Gustitos ₡50,000 dentro de su monto → G = 0, así que «Gastaste {G}» diría ₡0.
    t6 = tarjeta(maq, [g(D(10, 20), 50000, 'gustos')], D(10, 28)); R['p1b_gastaste_G'] = {'G': t6['G'], 'gastado_S': t6['S']}
    # P2: día de pago 30, hoy 31 oct. Con A cuenta todo octubre; con B cuenta desde el 30.
    gc = [g(D(10, 5), 700000, 'casa'), g(D(10, 30), 20000, 'comida')]
    R['p2_pago_el_30_hoy_31'] = {'A': tarjeta(maq, gc, D(10, 31), 'A')['X'], 'B': tarjeta(maq, gc, D(10, 31), 'B', 30)['X']}
    # P2 B sin día de pago escrito (onbFinish guarda 30, 70-Q23) y le pagan el 15: hoy 20 oct, el gasto del 16 al 20 cuenta con el 15 y no con el 30.
    gd = [g(D(10, 2), 300000, 'casa'), g(D(10, 18), 40000, 'comida')]
    R['p2b_dia_30_guardado_pero_es_15'] = {'B_con_30': tarjeta(maq, gd, D(10, 20), 'B', 30)['X'], 'B_con_15': tarjeta(maq, gd, D(10, 20), 'B', 15)['X'], 'A': tarjeta(maq, gd, D(10, 20), 'A')['X']}
    # P2: pago una vez al mes el 15 (como los ejemplos «cards» y «tight»; «base» es el 24 y «house» el 25). Hoy 20 oct.
    # Con A, la tarjeta cuenta del 1 al 14, que se pagó con la plata del 15 de setiembre.
    ge = [g(D(10, 3), 380000, 'casa'), g(D(10, 10), 200000, 'comida'), g(D(10, 16), 30000, 'comida')]
    R['p2_pago_el_15_hoy_20'] = {'A': tarjeta(maq, ge, D(10, 20), 'A')['X'], 'B': tarjeta(maq, ge, D(10, 20), 'B', 15)['X']}
    return R

def azar(n, seed):
    rnd = random.Random(seed); fallas = {'X_igual_suma_r_menos_O': 0, 'G_igual_max0_menosX': 0, 'barras_0_a_1': 0}
    choque = {'borrador': {1: 0, 2: 0}, 'propuesta': {1: 0, 2: 0}, 'completa': {1: 0, 2: 0}}; mitades = {1: 0, 2: 0}
    for _ in range(n):
        grp = {i: rnd.choice([0, rnd.randrange(1, 400) * 1000, rnd.randrange(1, 10**6)]) for i in IDS}
        if sum(grp.values()) == 0: grp['casa'] = 100000
        M = sum(grp.values()); hoy = D(rnd.choice([10, 11, 12]), rnd.randrange(1, 29))
        gastos = []
        for _ in range(rnd.randrange(0, 25)):
            d = hoy - timedelta(days=rnd.randrange(0, 60)); gastos.append(g(d, rnd.randrange(1, max(2, M // 6)), rnd.choice(IDS + ['otros'])))
        if grp['casa'] > 0 and rnd.random() < 0.6:  # el alquiler entero, un solo día del mes
            dia = rnd.randrange(1, 29); dd = hoy.replace(day=dia)
            if dd <= hoy: gastos.append(g(dd, grp['casa'], 'casa'))
        t = tarjeta(grp, gastos, hoy)
        if t['X'] != sum(t['r'].values()) - t['O']: fallas['X_igual_suma_r_menos_O'] += 1
        if t['G'] != max(0, -t['X']): fallas['G_igual_max0_menosX'] += 1
        if not (0 <= t['barra'] <= 1 and all(0 <= v <= 1 for v in t['barritas'].values())): fallas['barras_0_a_1'] += 1
        dA = rnd.choice([0, rnd.randrange(0, 200000)]); dB = rnd.choice([0, rnd.randrange(0, 300000)]); fund = rnd.choice([0, rnd.randrange(0, 100000)]); yr = rnd.choice([0, rnd.randrange(0, 50000)])
        inc = max(1000, M + dA + dB + fund + yr + rnd.randrange(-50000, 300000)); a = max(1, min(inc - 1, round(inc * rnd.uniform(0.35, 0.65))))
        Q = dict(inc=inc, a=a, dA=dA, dB=dB, yr=yr, fund=fund)
        for k, prop in (('borrador', False), ('propuesta', True), ('completa', 'completa')):
            q = quincena(grp, gastos, hoy, propuesta=prop, **Q)
            if k == 'completa':  # invariante propuesto: las dos cajitas suman free − G, lo mismo que dice la tarjeta
                caj = (q['qhp'] + q['q2_otra']) if q['h'] == 1 else (q['q1'] + q['qhp'])
                if caj != q['free'] - t['G']: fallas.setdefault('completa_pareja_igual_free_menos_G', 0); fallas['completa_pareja_igual_free_menos_G'] += 1
                else: fallas.setdefault('completa_pareja_igual_free_menos_G', 0)
            if q['free'] < 0: continue  # el plan ya no alcanza: ahí «no alcanza» es cierto
            if k == 'borrador': mitades[q['h']] += 1
            if t['X'] >= 0 and q['short'] is not None: choque[k][q['h']] += 1
    return {'estados': n, 'fallas': fallas, 'tarjeta_queda_pero_quincena_no_alcanza': choque, 'estados_por_mitad': mitades}

if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 500; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 728
    print(json.dumps({'fijos': fijos(), 'azar': azar(n, seed)}, ensure_ascii=False, indent=1, default=str))
