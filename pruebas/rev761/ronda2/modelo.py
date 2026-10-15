# Modelo del revisor (15 oct; ronda 2: 8d.1 con menos1 y el piso), escrito desde el spec: §3, C1–C7 con sus aclaraciones, F1–F6, punto 9 del cierre de v7.60, 17b y 17c.
# Dinero con Decimal. No copia el motor de la app ni fechaquieta_ref.py.
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_CEILING, getcontext
getcontext().prec = 50
C = D('0.01')
def dec(x): return x if isinstance(x, D) else D(str(x))
def c2(x): return dec(x).quantize(C, ROUND_HALF_UP)                 # C3 (supuesto: .5 sube; el spec no lo dice)
def techo(x): return dec(x).to_integral_value(ROUND_CEILING)        # C4
def interes(saldo, apr): return c2(dec(saldo) * dec(apr) / 1200)    # C1

def minimo_visible(d, saldo):
    """C4: el mínimo hacia arriba; si debe menos que su mínimo, lo que debe ese mes (saldo + interés + póliza) hacia arriba"""
    saldo = dec(saldo)
    if saldo <= 0: return D(0)
    debe = saldo + interes(saldo, d['apr']) + dec(d.get('ins', 0))
    return techo(min(dec(d['min']), debe))

def orden(ds, sal, metodo):
    """C2 (aclaración): con el saldo que queda después del interés, pólizas y mínimos. Bola de nieve: saldo menor. Avalancha: tasa mayor, con la misma tasa el saldo menor.
    Empate: la que está antes en la lista. «Faltan de anotar» de última. Las compras a cuotas nunca reciben lo de más (C5)."""
    vivas = [i for i, d in enumerate(ds) if sal[i] > 0 and d.get('type') != 'cuotas']
    clase = lambda i: 1 if ds[i].get('onb') else 0
    if metodo == 'avalanche': clave = lambda i: (clase(i), -dec(ds[i]['apr']), sal[i], i)
    else: clave = lambda i: (clase(i), sal[i], i)
    return sorted(vivas, key=clave)

def simular(ds, pago, metodo, tope=1200, menos1=0):
    """devuelve dict(ok, short, meses, interes, pagos=[{i: monto}], hits=[[i...]], saldos=[[...]]).
    menos1 (ronda 2, spec 8d.1): lo pagado este mes a deudas quitadas sale del pago del mes 1, sin bajar de las pólizas y los mínimos de las que quedan (sin pasar del pago)"""
    pago = dec(pago); sal = [dec(d['balance']) for d in ds]
    r = dict(ok=False, short=False, meses=0, interes=D(0), pagos=[], hits=[], saldos=[], meta1=None)
    if sum(s for s in sal if s > 0) <= 0: r['ok'] = True; return r
    minimos = sum(minimo_visible(d, s) for d, s in zip(ds, sal))
    if pago < minimos: r['short'] = True; return r
    for mes in range(1, tope + 1):
        inicio = sum(s for s in sal if s > 0)
        for i, d in enumerate(ds):
            if sal[i] > 0:
                it = interes(sal[i], d['apr']); sal[i] += it; r['interes'] += it
        pot = max(min(pago, minimos), pago - dec(menos1)) if mes == 1 and dec(menos1) > 0 else pago; pm = {}
        for i, d in enumerate(ds):                       # primero las pólizas
            ins = dec(d.get('ins', 0))
            if sal[i] > 0 and ins > 0:
                f = min(ins, pot); pot -= f; pm[i] = pm.get(i, D(0)) + f
        for i, d in enumerate(ds):                       # el mínimo menos la póliza, con los céntimos escritos (C4, aclaración)
            if sal[i] > 0:
                p = c2(min(sal[i], max(D(0), dec(d['min']) - dec(d.get('ins', 0))), pot)); sal[i] -= p; pot -= p; pm[i] = pm.get(i, D(0)) + p
        o = orden(ds, sal, metodo)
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

def base_f1(ds, pagos, ym):
    """F1: saldo de hoy + capital de los pagos normales con fecha en el mes de hoy. Las quitadas no entran (no están en ds)."""
    return [dict(d, balance=dec(d['balance']) + sum((capital(p) for p in pagos if p['debt'] == d['id'] and not p.get('extra') and p['date'].startswith(ym)), D(0))) for d in ds]

def partes_mes(base, pago, metodo, gone=D(0)):
    """la parte de cada deuda en el pago del mes, en colones (como «Cuánto va a cada deuda»). gone: lo pagado este mes a deudas quitadas, que esa lista resta del pago"""
    pago = dec(pago).quantize(D(1), ROUND_HALF_UP); gone = dec(gone)
    if gone > 0: pago = max(min(pago, sum(minimo_visible(d, d['balance']) for d in base)), pago - gone)   # 8d.1: con piso
    r = simular(base, pago, metodo)
    if r['short'] or not r['pagos']: return None
    return [r['pagos'][0].get(i, D(0)).quantize(D(1), ROUND_HALF_UP) for i in range(len(base))]

def base_f5a(ds, pagos, ym, pago, metodo, gone=D(0)):
    """F5 A: si los pagos normales de este mes a una deuda pasan su parte, lo que pasa no vuelve a la base; nunca por debajo del saldo de hoy"""
    B = base_f1(ds, pagos, ym); pt = partes_mes(B, pago, metodo, gone)
    if pt is None: return B
    out = []
    for i, (b, d) in enumerate(zip(B, ds)):
        pag = sum((dec(p['total']) for p in pagos if p['debt'] == d['id'] and not p.get('extra') and p['date'].startswith(ym)), D(0)).quantize(D(1), ROUND_HALF_UP)
        sobra = pag - pt[i]
        out.append(dict(b, balance=max(dec(d['balance']), b['balance'] - sobra)) if sobra > 0 else b)
    return out

def nombres_lo_de_mas(ds, base, pago, metodo, menos1=0):
    """F6 y punto 9: a quién le llega lo de más en el plan desde la base; si la de este mes ya quedó en cero hoy, la que sigue en ese plan
    (el primer mes en que lo de más le llega a una deuda con saldo hoy); si ese mes termina una y sobra, las dos."""
    r = simular(base, pago, metodo, menos1=menos1)
    for h in r['hits']:
        vivos = [i for i in h if dec(ds[i]['balance']) > 0]
        if vivos: return vivos
    return []
