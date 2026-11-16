# Modelo del revisor (15 oct; ronda 2: 8d.1 con menos1 y el piso; ronda 3: 8e.1 regla B con terminas_b y nombres_b; ronda 4, 16 oct: 8e.5 con int1; ronda 5, 16 oct: 8e.7 con nombrable; K078, 13 nov: 8e.9 con orden1), escrito desde el spec: §3, C1–C7 con sus aclaraciones, F1–F6, punto 9 del cierre de v7.60, 17b y 17c.
# Dinero con Decimal. No copia el motor de la app ni fechaquieta_ref.py.
# K078 (13 nov): este archivo es el mismo en pruebas/rev761/ y en ronda2 a ronda5 (cada carpeta importa el suyo); los de la raíz y las rondas 2 a 4 se quedaron
# sin las reglas que vinieron después (8e.1 B, 8e.5, 8e.7, 8e.9) y sus pruebas daban rojo por el modelo, no por la app. Si cambia uno, cambian los cinco.
# Las funciones de antes guardan su firma (los argumentos nuevos tienen valor por defecto), así que las pruebas que las llaman siguen corriendo.
# v7.116 · 116-Q41 (14 nov): dos reglas más, marcadas con ese comentario: 6by.2 (el final del mes 1 de una deuda N2 con su pago del mes completo,
# en fin_mes1_b) y 8e.3 H3 con more0 (nombres_b nombra desde el mes 2; more0_b). Lo demás no cambia.
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_CEILING, ROUND_FLOOR, getcontext
getcontext().prec = 50
C = D('0.01')
def dec(x): return x if isinstance(x, D) else D(str(x))
def c2(x): return dec(x).quantize(C, ROUND_HALF_UP)                 # C3 (supuesto: .5 sube; el spec no lo dice)
def techo(x): return dec(x).to_integral_value(ROUND_CEILING)        # C4
def interes(saldo, apr): return c2(dec(saldo) * dec(apr) / 1200)    # C1

def minimo_visible(d, saldo, i1=0):
    """C4: el mínimo hacia arriba; si debe menos que su mínimo, lo que debe ese mes (saldo + interés + póliza) hacia arriba.
    Ronda 4 (8e.5): i1 = el interés ya anotado este mes en sus pagos normales; en el reparto del mes 1 el interés es el mayor de los dos. En ₡0 no lleva (guarda)."""
    saldo = dec(saldo)
    if saldo <= 0: return D(0)
    debe = saldo + max(interes(saldo, d['apr']), dec(i1)) + dec(d.get('ins', 0))
    return techo(min(dec(d['min']), debe))

def orden(ds, sal, metodo, para_ordenar=None):
    """C2 (aclaración): con el saldo que queda después del interés, pólizas y mínimos. Bola de nieve: saldo menor. Avalancha: tasa mayor, con la misma tasa el saldo menor.
    Empate: la que está antes en la lista. «Faltan de anotar» de última. Las compras a cuotas nunca reciben lo de más (C5).
    K078 (8e.9): para_ordenar = el saldo con que se compara en el mes 1; cuáles siguen vivas sale siempre de sal."""
    vivas = [i for i, d in enumerate(ds) if sal[i] > 0 and d.get('type') != 'cuotas']
    k = sal if para_ordenar is None else para_ordenar
    clase = lambda i: 1 if ds[i].get('onb') else 0
    if metodo == 'avalanche': clave = lambda i: (clase(i), -dec(ds[i]['apr']), k[i], i)
    else: clave = lambda i: (clase(i), k[i], i)
    return sorted(vivas, key=clave)

def simular(ds, pago, metodo, tope=1200, menos1=0, desde=1, int1=None, orden1=None):
    """devuelve dict(ok, short, meses, interes, pagos=[{i: monto}], hits=[[i...]], saldos=[[...]]).
    menos1 (ronda 2, spec 8d.1): lo pagado este mes a deudas quitadas sale del pago del mes 1, sin bajar de las pólizas y los mínimos de las que quedan (sin pasar del pago)
    int1 (ronda 4, spec 8e.5): el interés ya anotado este mes por deuda; en el mes 1 el interés de cada deuda con saldo es el mayor entre el de su saldo y ese; también en lo que se cobra (mínimos, piso de 8d.1)
    orden1 (K078, spec 8e.9): los saldos con que empezó el mes, deuda por deuda (base F1 + capital de su plata extra de este mes, sin restar lo pagado de más de F5 A).
    El orden del mes 1 (la deuda del mes y a cuál pasa lo de más) sale de ahí: a cada una se le hace el mismo mes 1 (interés con 8e.5 y su mínimo) desde ese saldo.
    Los montos siguen saliendo de ds; desde el mes 2, el orden sale de los saldos de ese mes, como siempre."""
    pago = dec(pago); sal = [dec(d['balance']) for d in ds]; i1 = [dec(x) for x in int1] if (int1 and desde == 1) else [D(0)] * len(ds)
    r = dict(ok=False, short=False, meses=0, interes=D(0), pagos=[], hits=[], saldos=[], meta1=None)
    if sum(s for s in sal if s > 0) <= 0: r['ok'] = True; return r
    minimos = sum(minimo_visible(d, s, a) for d, s, a in zip(ds, sal, i1))
    if pago < minimos: r['short'] = True; return r
    for mes in range(desde, tope + 1):                   # desde=2: sigue el plan después de un mes 1 ya armado (8e.1 B); el mes es el del plan
        inicio = sum(s for s in sal if s > 0)
        for i, d in enumerate(ds):
            if sal[i] > 0:
                it = interes(sal[i], d['apr'])
                if mes == 1 and i1[i] > it: it = i1[i]               # 8e.5; una deuda en ₡0 no entra aquí (guarda)
                sal[i] += it; r['interes'] += it
        pot = max(min(pago, minimos), pago - dec(menos1)) if mes == 1 and dec(menos1) > 0 else pago; pm = {}
        for i, d in enumerate(ds):                       # primero las pólizas
            ins = dec(d.get('ins', 0))
            if sal[i] > 0 and ins > 0:
                f = min(ins, pot); pot -= f; pm[i] = pm.get(i, D(0)) + f
        for i, d in enumerate(ds):                       # el mínimo menos la póliza, con los céntimos escritos (C4, aclaración)
            if sal[i] > 0:
                p = c2(min(sal[i], max(D(0), dec(d['min']) - dec(d.get('ins', 0))), pot)); sal[i] -= p; pot -= p; pm[i] = pm.get(i, D(0)) + p
        if mes == 1: r['c1'] = dict(pm)                  # 6bh.3: lo que cobra el banco este mes (pólizas y mínimos), antes de lo de más
        po = None
        if mes == 1 and orden1 is not None:                # 8e.9
            po = []
            for i, d in enumerate(ds):
                s0 = dec(orden1[i])
                if s0 > 0:
                    s0 += max(interes(s0, d['apr']), i1[i])
                    s0 -= c2(min(s0, max(D(0), dec(d['min']) - dec(d.get('ins', 0)))))
                po.append(s0)
        o = orden(ds, sal, metodo, po)
        if mes == 1: r['meta1'] = o[0] if o else None
        hit = []
        for i in o:                                      # lo que sobra a una sola; si queda en cero, a la siguiente el mismo mes
            if pot <= 0: break
            p = min(pot, sal[i]); sal[i] -= p; pot -= p; pm[i] = pm.get(i, D(0)) + p
            if p > 0: hit.append(i)
        r['pagos'].append(pm); r['hits'].append(hit); r['saldos'].append(list(sal))
        fin = sum(s for s in sal if s > 0)
        if fin <= 0: r['ok'] = True; r['meses'] = mes; return r
        if mes >= 3 and fin >= inicio: return r          # C6 (aclaración): desde el mes 3, el total no baja
    return r

def capital(p): return max(D(0), dec(p['total']) - dec(p.get('interest', 0)) - dec(p.get('ins', 0)))   # F1

def capital_extra(ds, pagos, ym):
    """8e.9: el capital de la plata extra de este mes («Me cayó plata extra»), deuda por deuda; el capital como en F1"""
    return [sum((capital(p) for p in pagos if p['debt'] == d['id'] and p.get('extra') and p['date'].startswith(ym)), D(0)) for d in ds]

def saldos_inicio(ds, pagos, ym):
    """8e.9: los saldos con que empezó el mes = base F1 + capital de la plata extra de este mes"""
    return [b['balance'] + x for b, x in zip(base_f1(ds, pagos, ym), capital_extra(ds, pagos, ym))]

def anotado(ds, pagos, ym):
    """8e.5: el interés que ya anotaron los pagos normales de este mes, deuda por deuda"""
    return [sum((dec(p.get('interest', 0)) for p in pagos if p['debt'] == d['id'] and not p.get('extra') and p['date'].startswith(ym)), D(0)) for d in ds]

def base_f1(ds, pagos, ym):
    """F1: saldo de hoy + capital de los pagos normales con fecha en el mes de hoy. Las quitadas no entran (no están en ds)."""
    return [dict(d, balance=dec(d['balance']) + sum((capital(p) for p in pagos if p['debt'] == d['id'] and not p.get('extra') and p['date'].startswith(ym)), D(0))) for d in ds]

def partes_mes(base, pago, metodo, gone=D(0), int1=None, orden1=None, filas=False):
    """la parte de cada deuda en el pago del mes, en colones (como «Cuánto va a cada deuda»). gone: lo pagado este mes a deudas quitadas, que esa lista resta del pago"""
    pago = dec(pago).quantize(D(1), ROUND_HALF_UP); gone = dec(gone)
    a1 = int1 or [D(0)] * len(base)
    if gone > 0:
        mins = sum((minimo_visible(d, d['balance'], a) for d, a in zip(base, a1)), D(0))
        # m6bh3v (14 nov, escéptico de 6bh.3): las filas de «Cuánto va a cada deuda» (filas=True) no llevan el piso de 8d.1: si el pago menos lo de las
        # quitadas no alcanza los mínimos, cada fila pide su mínimo hacia arriba (6bh.3, «Modo corto»), sin repartir los céntimos de redondeo como lo de más.
        # La parte de F5 A (base_f5a, filas=False) sigue con el piso, como bud1 en f5Base (6bv.1).
        if filas and pago >= mins and pago - gone < mins: return [minimo_visible(d, d['balance'], a) for d, a in zip(base, a1)]
        pago = max(min(pago, mins), pago - gone)   # 8d.1: con piso (8e.5: con el interés anotado)
    r = simular(base, pago, metodo, int1=int1, orden1=orden1)
    if r['short'] or not r['pagos']: return None
    # 6bh.3 (K064): hacia abajo, los colones que sobran por los decimales más grandes; ninguna parte baja de c (lo que cobra el banco) hacia arriba,
    # ni la que termina este mes de lo que le falta hacia arriba; el colón que falta sale de la que recibe más lo de más y no está en su piso; si ninguna, el total sube
    n = len(base); a = [r['pagos'][0].get(i, D(0)) for i in range(n)]; c = [r['c1'].get(i, D(0)) for i in range(n)]
    term = [dec(base[i]['balance']) > 0 and r['saldos'][0][i] <= 0 for i in range(n)]
    lo = [max(techo(c[i]), techo(a[i]) if term[i] else D(0)) for i in range(n)]
    rr = [max(a[i].to_integral_value(ROUND_FLOOR), lo[i]) for i in range(n)]
    left = sum(a, D(0)).quantize(D(1), ROUND_HALF_UP) - sum(rr, D(0))
    if left < 0:
        for i in sorted([i for i in range(n) if rr[i] > lo[i]], key=lambda i: -(a[i] - c[i])):
            while left < 0 and rr[i] > lo[i]: rr[i] -= 1; left += 1
    for i in sorted([i for i in range(n) if a[i] > 0], key=lambda i: -(a[i] - rr[i])):
        if left > 0: rr[i] += 1; left -= 1
    return rr

def base_f5a(ds, pagos, ym, pago, metodo, gone=D(0)):
    """F5 A: si los pagos normales de este mes a una deuda pasan su parte, lo que pasa no vuelve a la base; nunca por debajo del saldo de hoy"""
    B = base_f1(ds, pagos, ym); pt = partes_mes(B, pago, metodo, gone, int1=anotado(ds, pagos, ym), orden1=saldos_inicio(ds, pagos, ym))
    if pt is None: return B
    out = []
    for i, (b, d) in enumerate(zip(B, ds)):
        pag = sum((dec(p['total']) for p in pagos if p['debt'] == d['id'] and not p.get('extra') and p['date'].startswith(ym)), D(0)).quantize(D(1), ROUND_HALF_UP)
        sobra = pag - pt[i]
        out.append(dict(b, balance=max(dec(d['balance']), b['balance'] - sobra)) if sobra > 0 else b)
    return out

def nombrable(d, pagos=None, ym=None):
    """8e.7 (H6): se nombra una deuda con saldo hoy, salvo la que tiene menos de ₡1 y un pago normal anotado este mes: esa se nombra como una en ₡0"""
    b = dec(d['balance'])
    if b <= 0: return False
    if b < 1 and pagos is not None and any(p['debt'] == d['id'] and not p.get('extra') and p['date'].startswith(ym) for p in pagos): return False
    return True

def nombres_lo_de_mas(ds, base, pago, metodo, menos1=0):
    """F6 y punto 9: a quién le llega lo de más en el plan desde la base; si la de este mes ya quedó en cero hoy, la que sigue en ese plan
    (el primer mes en que lo de más le llega a una deuda con saldo hoy); si ese mes termina una y sobra, las dos."""
    r = simular(base, pago, metodo, menos1=menos1)
    for h in r['hits']:
        vivos = [i for i in h if dec(ds[i]['balance']) > 0]
        if vivos: return vivos
    return []


# ---- Ronda 3 (spec 8e.1, regla B), escrito leyendo solo el spec ----
def hay_pagos_mes(pagos, ym): return any(p['date'].startswith(ym) for p in pagos)

def poliza_falta(d, pagos, ym):
    """8e.4: la póliza del mes menos la ya anotada en sus pagos normales del mes, sin bajar de 0; sin pagos normales, la póliza tal cual"""
    regs = [p for p in pagos if p['debt'] == d['id'] and not p.get('extra') and p['date'].startswith(ym)]
    r = sum((dec(p.get('ins', 0)) for p in regs), D(0))
    return max(D(0), dec(d.get('ins', 0)) - r) if r > 0 else dec(d.get('ins', 0))

def cobra_c(d, saldo, i1=0):
    """PM · 6bh.3 c en el modo corto: lo que cobra el banco este mes al céntimo (la póliza más el saldo con su interés, sin pasar del mínimo; 8e.5 con el interés anotado)"""
    saldo = dec(saldo)
    if saldo <= 0: return D(0)
    return c2(min(dec(d['min']), dec(d.get('ins', 0)) + c2(saldo + max(interes(saldo, d['apr']), dec(i1)))))

def fin_mes1_b(ds, pagos, ym, pago, metodo, gone=D(0), con_interes=False):
    """8e.1 B: el saldo de cada deuda al final de este mes si se paga lo que falta de «Cuánto va a cada deuda».
    Fila de «Cuánto va» = lo que el plan le da (partes_mes desde la base F1, con lo de las quitadas) menos lo pagado en pagos normales del mes (P6)."""
    a1 = anotado(ds, pagos, ym); o1 = saldos_inicio(ds, pagos, ym)
    B = base_f1(ds, pagos, ym); pt = partes_mes(B, pago, metodo, gone, int1=a1, orden1=o1, filas=True)
    if pt is None: return None
    pg = dec(pago).quantize(D(1), ROUND_HALF_UP)
    mn = sum((minimo_visible(d, d['balance'], a) for d, a in zip(B, a1)), D(0))
    if dec(gone) > 0 and pg >= mn and pg - dec(gone) < mn:   # m6bh3v: modo corto de 6bh.3; queda en cero solo la que debe menos que su mínimo (monthSplit, short)
        cero = [B[i]['balance'] > 0 and minimo_visible(B[i], B[i]['balance'], a1[i]) < dec(B[i]['min']) - D('0.005') for i in range(len(ds))]
        cc = [cobra_c(B[i], B[i]['balance'], a1[i]) for i in range(len(ds))]; aa = list(cc)   # PM (6bh.3 «Modo corto»): Faltan también usa c; lo que la termina es lo que debe
    else:
        if dec(gone) > 0: pg = max(min(pg, mn), pg - dec(gone))
        R1 = simular(B, pg, metodo, int1=a1, orden1=o1); s1 = R1['saldos']; cero = [bool(s1) and B[i]['balance'] > 0 and s1[0][i] <= 0 for i in range(len(ds))]   # la fila dice «con esto queda en cero»
        cc = [R1.get('c1', {}).get(i, D(0)) for i in range(len(ds))]; aa = [R1['pagos'][0].get(i, D(0)) if R1['pagos'] else D(0) for i in range(len(ds))]   # PM: c y a de 6bh.3
    fin = []; it1 = D(0)
    for i, d in enumerate(ds):
        regs = [p for p in pagos if p['debt'] == d['id'] and not p.get('extra') and p['date'].startswith(ym)]
        pX = sum((dec(p['total']) for p in regs), D(0)); pagado = pX.quantize(D(1), ROUND_HALF_UP); rec = sum((dec(p.get('interest', 0)) for p in regs), D(0))
        # PM · 6bh.3 «Pago a medias» (texto final): Faltan = máx(0, parte − lo pagado al colón, c − lo pagado hacia arriba, y si termina este mes: lo que falta para terminarla hacia arriba)
        falta = max(D(0), pt[i] - pagado, techo(c2(cc[i] - pX)), techo(c2(aa[i] - pX)) if cero[i] else D(0)); hoy = dec(d['balance'])
        if regs and hoy < 1: falta = D(0)                                              # PM-v · 6t.7 punto 6 (DEUDA_EN_CERO, monthPayments: pend = fin ? 0 : …): menos de ₡1 con pagos del mes es una deuda terminada; no pide nada
        pi = max(D(0), interes(max(B[i]['balance'], D(0)), d['apr']) - rec) if (hoy > 0 or B[i]['balance'] > 0) else D(0)
        it1 += rec
        if regs and falta <= 0:                                                       # pago del mes completo o de más: como hoy
            # v7.116 · 116-Q41 (spec 6by.2, 8e.1 B): si es N2 este mes (sus pagos normales del mes sin capital, F1), termina en el saldo de hoy
            # más el interés que falta (pi) y la póliza que falta (8e.4), cuando eso es ₡1 o más y el saldo de hoy no es ₡0; ese interés suma al mes 1.
            if hoy > D('0.005') and sum((capital(p) for p in regs), D(0)) <= D('0.005'):
                pf = poliza_falta(d, pagos, ym)
                if pi + pf >= 1: it1 += pi; fin.append(hoy + pi + pf); continue
            fin.append(hoy); continue
        it1 += pi                                                                     # 8e.1: los intereses del mes 1 son los ya anotados más los que faltan
        if pt[i] <= 0 and not regs: fin.append(hoy + pi); continue                  # sin fila: el interés queda en el saldo
        if cero[i]: fin.append(D(0)); continue                                          # «con esto queda en cero»: ₡0 aunque la fila en colones deje céntimos
        pf = poliza_falta(d, pagos, ym)
        fin.append(max(D(0), hoy - (falta - pf - pi)))                              # lo que falta baja el capital; si no cubre interés y póliza, sube (N2)
    return (fin, it1) if con_interes else fin

def terminas_b(ds, pagos, ym, pago, metodo, gone=D(0)):
    """«Terminás» con 8e.1 B: N (meses del plan, 1 = este mes). Sin pagos este mes: el plan desde la base de siempre (con 8d.1)."""
    if not hay_pagos_mes(pagos, ym):
        base = base_f5a(ds, pagos, ym, pago, metodo, gone); r = simular(base, pago, metodo, menos1=gone); return r['meses'] if r['ok'] else None
    fin = fin_mes1_b(ds, pagos, ym, pago, metodo, gone)
    if fin is None: return None
    if sum(f for f in fin if f > 0) <= D('0.005'): return 1
    r = simular([dict(d, balance=f) for d, f in zip(ds, fin)], pago, metodo, desde=2)
    return r['meses'] if r['ok'] else None

def plan_mes1(ds, pagos, ym, pago, metodo, gone=D(0)):
    """K078: el plan desde la base con F5 A (F6) y todas las reglas del mes 1: 8d.1 (menos1), 8e.5 (int1) y 8e.9 (orden1).
    Su meta1 es la deuda del mes (8e.5 y 8e.9: «la deuda del mes» sale de este reparto) y sus hits[0], a quién le llega lo de más este mes."""
    base = base_f5a(ds, pagos, ym, pago, metodo, gone)
    return simular(base, pago, metodo, menos1=gone, int1=anotado(ds, pagos, ym), orden1=saldos_inicio(ds, pagos, ym))

def more0_b(ds, pagos, ym, pago, metodo, gone=D(0)):
    """v7.116 · 116-Q41 (spec 8e.3 H3, 6bv.1 y 6bv.2): el pago al mes es mayor que los mínimos y lo de las deudas quitadas (8d.1) deja el pago del
    mes 1 en los mínimos de la base. La base es la de F6 (con F5 A). Los mínimos son los de C4 «ya redondeados», sin el interés ya anotado de 8e.5:
    6bv.1 dice que en el mes 1 «el pago (bud1) es la suma de los mínimos ya redondeados (dueMin)». (Con el interés anotado, 13 de 240 estados de
    k064_barrido.json cambian de lado: el spec no lo dice con esas palabras en H3; se sigue 6bv.1.)"""
    if not dec(gone) > 0: return False
    base = base_f5a(ds, pagos, ym, pago, metodo, gone)
    m = sum((minimo_visible(d, d['balance']) for d in base), D(0)); pg = dec(pago)
    return pg > m and max(min(pg, m), pg - dec(gone)) <= m

def nombres_b(ds, pagos, ym, pago, metodo, gone=D(0)):
    """F6 con 8e.1: el mes 1 sale del plan desde la base (con 8d.1, como antes); si ahí lo de más no le llega a una deuda con saldo hoy, los meses siguientes salen del plan de «Terminás» (B)."""
    r = plan_mes1(ds, pagos, ym, pago, metodo, gone)
    # v7.116 · 116-Q41 (spec 8e.3 H3, 6bv.2): con more0 el mes 1 queda en los mínimos; los céntimos de redondeo que deja no son lo de más, así que
    # no se nombra desde la lista del mes 1 sino desde el mes 2 del plan de «Terminás» (8e.1 B, con el final del mes 1 de 6by.2), como sigue abajo.
    if more0_b(ds, pagos, ym, pago, metodo, gone): r = dict(r, hits=[])
    if r['hits']:
        vivos = [i for i in r['hits'][0] if nombrable(ds[i], pagos, ym)]
        if vivos: return vivos
    if not hay_pagos_mes(pagos, ym):
        for h in r['hits'][1:]:
            vivos = [i for i in h if nombrable(ds[i], pagos, ym)]
            if vivos: return vivos
        return []
    fin = fin_mes1_b(ds, pagos, ym, pago, metodo, gone)
    if fin is None: return []
    r2 = simular([dict(d, balance=f) for d, f in zip(ds, fin)], pago, metodo, desde=2)
    for h in r2['hits']:
        vivos = [i for i in h if nombrable(ds[i], pagos, ym)]
        if vivos: return vivos
    return []

def interes_b(ds, pagos, ym, pago, metodo, gone=D(0)):
    """8e.2: los intereses del plan de «Terminás» (8e.1 B). Sin pagos este mes: los del plan desde la base de siempre (con 8d.1)."""
    if not hay_pagos_mes(pagos, ym):
        base = base_f5a(ds, pagos, ym, pago, metodo, gone); r = simular(base, pago, metodo, menos1=gone); return r['interes'] if r['ok'] else None
    x = fin_mes1_b(ds, pagos, ym, pago, metodo, gone, con_interes=True)
    if x is None: return None
    fin, it1 = x
    if sum(f for f in fin if f > 0) <= D('0.005'): return it1
    r = simular([dict(d, balance=f) for d, f in zip(ds, fin)], pago, metodo, desde=2)
    return it1 + r['interes'] if r['ok'] else None
