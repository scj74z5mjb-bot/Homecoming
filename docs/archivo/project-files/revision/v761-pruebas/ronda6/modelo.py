# Modelo del revisor (15 oct; ronda 2: 8d.1 con menos1 y el piso; ronda 3: 8e.1 regla B con terminas_b y nombres_b; ronda 4, 16 oct: 8e.5 con int1; ronda 5, 16 oct: 8e.7 con nombrable; ronda 6, 16 oct: 8e.9 con orden1), escrito desde el spec: §3, C1–C7 con sus aclaraciones, F1–F6, punto 9 del cierre de v7.60, 17b y 17c.
# Dinero con Decimal. No copia el motor de la app ni fechaquieta_ref.py.
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_CEILING, getcontext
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

def orden(ds, sal, metodo, k1=None):
    """C2 (aclaración): con el saldo que queda después del interés, pólizas y mínimos. Bola de nieve: saldo menor. Avalancha: tasa mayor, con la misma tasa el saldo menor.
    Empate: la que está antes en la lista. «Faltan de anotar» de última. Las compras a cuotas nunca reciben lo de más (C5).
    Ronda 6 (8e.9): k1 = el saldo con que se ordena en el mes 1 (el del inicio del mes con su mes 1); quién está viva sigue saliendo de sal."""
    vivas = [i for i, d in enumerate(ds) if sal[i] > 0 and d.get('type') != 'cuotas']
    clase = lambda i: 1 if ds[i].get('onb') else 0
    k = k1 if k1 is not None else sal
    if metodo == 'avalanche': clave = lambda i: (clase(i), -dec(ds[i]['apr']), k[i], i)
    else: clave = lambda i: (clase(i), k[i], i)
    return sorted(vivas, key=clave)

def simular(ds, pago, metodo, tope=1200, menos1=0, desde=1, int1=None, orden1=None):
    """devuelve dict(ok, short, meses, interes, pagos=[{i: monto}], hits=[[i...]], saldos=[[...]]).
    menos1 (ronda 2, spec 8d.1): lo pagado este mes a deudas quitadas sale del pago del mes 1, sin bajar de las pólizas y los mínimos de las que quedan (sin pasar del pago)
    int1 (ronda 4, spec 8e.5): el interés ya anotado este mes por deuda; en el mes 1 el interés de cada deuda con saldo es el mayor entre el de su saldo y ese; también en lo que se cobra (mínimos, piso de 8d.1)
    orden1 (ronda 6, spec 8e.9): los saldos con que empezó el mes (base F1 + capital de la plata extra de este mes); el orden del mes 1 sale de ahí,
    con el mismo mes 1 del motor (interés con 8e.5 y mínimo) hecho desde ese saldo. Los montos siguen saliendo de ds."""
    pago = dec(pago); sal = [dec(d['balance']) for d in ds]; i1 = [dec(x) for x in int1] if (int1 and desde == 1) else [D(0)] * len(ds)
    r = dict(ok=False, short=False, meses=0, interes=D(0), pagos=[], hits=[], saldos=[], meta1=None, o1=[])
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
        k1 = None
        if mes == 1 and orden1 is not None:              # 8e.9
            k1 = []
            for i, d in enumerate(ds):
                s = dec(orden1[i])
                if s > 0:
                    s += max(interes(s, d['apr']), i1[i]); s -= c2(min(s, max(D(0), dec(d['min']) - dec(d.get('ins', 0)))))
                k1.append(s)
        o = orden(ds, sal, metodo, k1)
        if mes == 1: r['meta1'] = o[0] if o else None; r['o1'] = list(o)   # ronda 6: el orden entero del mes 1 (para el recorrido de 17c)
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

def anotado(ds, pagos, ym):
    """8e.5: el interés que ya anotaron los pagos normales de este mes, deuda por deuda"""
    return [sum((dec(p.get('interest', 0)) for p in pagos if p['debt'] == d['id'] and not p.get('extra') and p['date'].startswith(ym)), D(0)) for d in ds]

def capital_extra(ds, pagos, ym):
    """8e.9: el capital de la plata extra de este mes, deuda por deuda (capital como en F1)"""
    return [sum((capital(p) for p in pagos if p['debt'] == d['id'] and p.get('extra') and p['date'].startswith(ym)), D(0)) for d in ds]

def orden1_de(ds, pagos, ym):
    """8e.9: los saldos con que empezó el mes: base F1 + capital de la plata extra de este mes"""
    return [b['balance'] + x for b, x in zip(base_f1(ds, pagos, ym), capital_extra(ds, pagos, ym))]

def base_f1(ds, pagos, ym):
    """F1: saldo de hoy + capital de los pagos normales con fecha en el mes de hoy. Las quitadas no entran (no están en ds)."""
    return [dict(d, balance=dec(d['balance']) + sum((capital(p) for p in pagos if p['debt'] == d['id'] and not p.get('extra') and p['date'].startswith(ym)), D(0))) for d in ds]

def partes_mes(base, pago, metodo, gone=D(0), int1=None, orden1=None):
    """la parte de cada deuda en el pago del mes, en colones (como «Cuánto va a cada deuda»). gone: lo pagado este mes a deudas quitadas, que esa lista resta del pago"""
    pago = dec(pago).quantize(D(1), ROUND_HALF_UP); gone = dec(gone)
    a1 = int1 or [D(0)] * len(base)
    if gone > 0:
        mins = [minimo_visible(d, d['balance'], a) for d, a in zip(base, a1)]
        if pago - gone < sum(mins): return mins   # ronda 6 (cazatest 5042): con el piso de 8d.1, «Cuánto va a cada deuda» muestra los mínimos (C4, hacia arriba)
        pago = max(min(pago, sum(mins)), pago - gone)   # 8d.1: con piso (8e.5: con el interés anotado)
    r = simular(base, pago, metodo, int1=int1, orden1=orden1)
    if r['short'] or not r['pagos']: return None
    return [r['pagos'][0].get(i, D(0)).quantize(D(1), ROUND_HALF_UP) for i in range(len(base))]

def base_f5a(ds, pagos, ym, pago, metodo, gone=D(0)):
    """F5 A: si los pagos normales de este mes a una deuda pasan su parte, lo que pasa no vuelve a la base; nunca por debajo del saldo de hoy"""
    B = base_f1(ds, pagos, ym); pt = partes_mes(B, pago, metodo, gone, int1=anotado(ds, pagos, ym), orden1=orden1_de(ds, pagos, ym))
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

def fin_mes1_b(ds, pagos, ym, pago, metodo, gone=D(0), con_interes=False):
    """8e.1 B: el saldo de cada deuda al final de este mes si se paga lo que falta de «Cuánto va a cada deuda».
    Fila de «Cuánto va» = lo que el plan le da (partes_mes desde la base F1, con lo de las quitadas) menos lo pagado en pagos normales del mes (P6)."""
    a1 = anotado(ds, pagos, ym); o1 = orden1_de(ds, pagos, ym)
    B = base_f1(ds, pagos, ym); pt = partes_mes(B, pago, metodo, gone, int1=a1, orden1=o1)
    if pt is None: return None
    pg = dec(pago).quantize(D(1), ROUND_HALF_UP)
    if dec(gone) > 0: pg = max(min(pg, sum(minimo_visible(d, d['balance'], a) for d, a in zip(B, a1))), pg - dec(gone))
    s1 = simular(B, pg, metodo, int1=a1, orden1=o1)['saldos']; cero = [bool(s1) and B[i]['balance'] > 0 and s1[0][i] <= 0 for i in range(len(ds))]   # la fila dice «con esto queda en cero»
    fin = []; it1 = D(0)
    for i, d in enumerate(ds):
        regs = [p for p in pagos if p['debt'] == d['id'] and not p.get('extra') and p['date'].startswith(ym)]
        pagado = sum((dec(p['total']) for p in regs), D(0)).quantize(D(1), ROUND_HALF_UP); rec = sum((dec(p.get('interest', 0)) for p in regs), D(0))
        falta = max(D(0), pt[i] - pagado); hoy = dec(d['balance'])
        pi = max(D(0), interes(max(B[i]['balance'], D(0)), d['apr']) - rec) if (hoy > 0 or B[i]['balance'] > 0) else D(0)
        it1 += rec
        if regs and falta <= 0: fin.append(hoy); continue                          # pago del mes completo o de más: como hoy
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

def nombres_b(ds, pagos, ym, pago, metodo, gone=D(0)):
    """F6 con 8e.1: el mes 1 sale del plan desde la base (con 8d.1, como antes); si ahí lo de más no le llega a una deuda con saldo hoy, los meses siguientes salen del plan de «Terminás» (B)."""
    base = base_f5a(ds, pagos, ym, pago, metodo, gone); r = simular(base, pago, metodo, menos1=gone, int1=anotado(ds, pagos, ym), orden1=orden1_de(ds, pagos, ym))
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

# ---- Ronda 6 (spec 17c con 8e.9): el recorrido de ¿Y si…? «Pongo un pago extra» ----
def recorrido_b(ds, pagos, ym, pago, metodo, gone=D(0)):
    """17c: la que nombra «Esa plata va a» (la de F6, nombres_b) es la primera; después las demás que no son compras a cuotas, en el orden en que reciben
    lo de más este mes (el orden del mes 1 de Tu plan: base con F5 A y orden de 8e.9). Sin las que no se nombran (8e.7).
    Devuelve (recorrido, primera): primera = la primera del recorrido que el plan no deja en cero este mes (8e.1 B), la que recibe la plata (17c, 8d.2)."""
    nm = nombres_b(ds, pagos, ym, pago, metodo, gone)
    base = base_f5a(ds, pagos, ym, pago, metodo, gone); r = simular(base, pago, metodo, menos1=gone, int1=anotado(ds, pagos, ym), orden1=orden1_de(ds, pagos, ym))
    resto = [i for i in r['o1'] if i not in nm] + [i for i in range(len(ds)) if i not in nm and i not in r['o1']]
    rec = [i for i in nm + resto if ds[i].get('type') != 'cuotas' and nombrable(ds[i], pagos, ym)]
    fin = fin_mes1_b(ds, pagos, ym, pago, metodo, gone) if hay_pagos_mes(pagos, ym) else None
    if fin is None:   # sin pagos este mes: el mes 1 del plan desde la base
        s1 = r['saldos'][0] if r['saldos'] else [dec(d['balance']) for d in ds]; fin = list(s1)
    prim = next((i for i in rec if fin[i] > 0), None)
    return rec, prim
