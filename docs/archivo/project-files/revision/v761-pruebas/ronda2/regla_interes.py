# Prueba del revisor, ronda 2 (15 oct): solo con el modelo (sin la app). ¿La fecha de octubre se mueve el 1 de noviembre (F4)
# cuando hay plata extra o un pago normal de más que su parte (F5 A)? Compara la regla de hoy con la regla propuesta:
#   hoy:       el interés del mes 1 sale de la base con lo de más ya restado (F5 A), así que queda corto.
#   propuesta: el interés del mes 1 de cada deuda es el mayor entre el interés ya anotado este mes en sus pagos normales
#              y el interés de la base F1 (sin restar lo de más).
# Estados al azar: 1 a 3 deudas, pagos de octubre (ninguno, justo, de más, plata extra después o antes del pago normal), anotados
# como la hoja de «Ya pagué» (el interés que falta del mes, sin pasar del total menos la póliza). Después se paga lo que falta
# de «Cuánto va a cada deuda» y se calcula la fecha el 1 de noviembre desde los saldos de ese día.
# Uso: N=5000 SEMILLA=1 python3 regla_interes.py
import os, sys, random, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import modelo as M
from modelo import dec, D, interes, minimo_visible, orden, c2

def simular_i1(ds, pago, metodo, int1=None, tope=1200):
    """como modelo.simular (sin menos1), pero con el interés del mes 1 de cada deuda dado por int1"""
    pago = dec(pago); sal = [dec(d['balance']) for d in ds]
    if sum(s for s in sal if s > 0) <= 0: return 0
    minimos = sum(minimo_visible(d, s) for d, s in zip(ds, sal))
    if pago < minimos: return None
    for mes in range(1, tope + 1):
        inicio = sum(s for s in sal if s > 0)
        for i, d in enumerate(ds):
            if sal[i] > 0: sal[i] += (int1[i] if (mes == 1 and int1 is not None) else interes(sal[i], d['apr']))
        pot = pago
        for i, d in enumerate(ds):
            ins = dec(d.get('ins', 0))
            if sal[i] > 0 and ins > 0: f = min(ins, pot); pot -= f
        for i, d in enumerate(ds):
            if sal[i] > 0: p = c2(min(sal[i], max(D(0), dec(d['min']) - dec(d.get('ins', 0))), pot)); sal[i] -= p; pot -= p
        for i in orden(ds, sal, metodo):
            if pot <= 0: break
            p = min(pot, sal[i]); sal[i] -= p; pot -= p
        fin = sum(s for s in sal if s > 0)
        if fin <= 0: return mes
        if mes >= 3 and fin >= inicio: return None
    return None

YM = '2026-10'
def anotar(d, ps, total, extra, dia):
    """«Ya pagué» o «Me cayó plata extra» sobre la deuda d (cambia d['balance']); el interés como la hoja de «Ya pagué»"""
    regs = [p for p in ps if p['debt'] == d['id'] and not p['extra']]
    if extra: it, ins = D(0), D(0)
    else:
        base = dec(d['balance']) + sum((M.capital(p) for p in regs), D(0))
        ins = D(0) if regs else dec(d['ins']); pend = max(D(0), interes(base, d['apr']) - sum((dec(p['interest']) for p in regs), D(0)))
        it = max(D(0), min(pend, dec(total) - ins))
    p = dict(debt=d['id'], date='2026-10-%02d' % dia, total=dec(total), interest=it, ins=ins, extra=extra)
    ps.append(p); d['balance'] = max(D(0), dec(d['balance']) - M.capital(p))

def fecha_oct(hoy, ps, bud, met, propuesta):
    E = M.base_f5a(hoy, ps, YM, bud, met); B = M.base_f1(hoy, ps, YM); i1 = None
    if propuesta:
        i1 = [max(sum((dec(p['interest']) for p in ps if p['debt'] == d['id'] and not p['extra']), D(0)), interes(B[k]['balance'], d['apr'])) for k, d in enumerate(hoy)]
    if propuesta == 2:                                           # además, sin el piso de F5 A: la deuda pagada de más empieza en su saldo de hoy más el capital de su parte
        pt = M.partes_mes(B, bud, met)
        if pt is not None:
            E = [dict(e, balance=dec(d['balance']) + max(D(0), dec(pt[k]) - i1[k] - dec(d['ins']))) if e['balance'] != B[k]['balance'] else e for k, (e, d) in enumerate(zip(E, hoy))]
    m = simular_i1(E, bud, met, i1)
    return m                                                     # mes del plan en que termina (1 = octubre)

def main():
    rng = random.Random(int(os.environ.get('SEMILLA', '1'))); N = int(os.environ.get('N', '3000'))
    cuenta = dict(casos=0, con_extra_o_de_mas=0, f4_hoy=0, f4_hoy_sin_extra=0, f4_propuesta=0); ejemplos = []
    for k in range(N):
        n = rng.choice([1, 2, 2, 3]); met = rng.choice(['snowball', 'avalanche']); ds = []
        for j in range(n):
            tipo = rng.choice(['card', 'loan']); bal = rng.randrange(30, 900) * 1000; apr = rng.choice([12, 18, 24, 30, 36, 36.48])
            mn = max(5000, round(bal * rng.choice([.03, .05, .08]) / 1000) * 1000); ins = rng.choice([0, 0, 1500]) if tipo == 'loan' else 0
            ds.append(dict(id='d%d' % j, name='D%d' % j, type=tipo, balance=D(bal), apr=apr, min=mn, ins=ins, onb=False))
        bud = int(sum(minimo_visible(d, d['balance']) for d in ds)) + rng.choice([0, 10000, 40000, 120000])
        hoy = [dict(d) for d in ds]; ps = []; modos = [rng.choice(['nada', 'justo', 'justo', 'demas', 'extra_despues', 'extra_antes']) for d in hoy]; xs = [rng.choice([5000, 30000, 100000]) for d in hoy]
        for j, d in enumerate(hoy):                              # 1) la plata extra que llegó antes del pago normal
            if modos[j] == 'extra_antes': anotar(d, ps, min(xs[j], int(dec(d['balance']))), True, 3)
        partes = M.partes_mes(M.base_f1(hoy, ps, YM), bud, met)  # 2) «Cuánto va a cada deuda» en ese momento
        if partes is None: continue
        for j, d in enumerate(hoy):                              # 3) los pagos normales con esas partes
            parte = partes[j]; debe = int(dec(d['balance']) + interes(d['balance'], d['apr']) + dec(d['ins']))
            if modos[j] in ('justo', 'extra_despues', 'extra_antes') and parte > 0: anotar(d, ps, parte, False, 5)
            elif modos[j] == 'demas': anotar(d, ps, min(debe, int(parte) + xs[j]), False, 5)
        for j, d in enumerate(hoy):                              # 4) la plata extra que llegó después
            if modos[j] == 'extra_despues' and dec(d['balance']) > 0: anotar(d, ps, min(xs[j], int(dec(d['balance']))), True, 8)
        neg = any(not p['extra'] and dec(p['interest']) < interes(M.base_f1([x for x in hoy if x['id'] == p['debt']], ps, YM)[0]['balance'], next(x for x in hoy if x['id'] == p['debt'])['apr']) for p in ps)
        resto = any(D(0) < dec(d['balance']) < 1 for d in hoy)
        if neg or resto: cuenta['fuera'] = cuenta.get('fuera', 0) + 1; continue   # fuera: pago menor que interés + póliza (ambigüedad conocida) o céntimos sueltos
        if not any(dec(d['balance']) > 0 for d in hoy): continue
        m_hoy = fecha_oct(hoy, ps, bud, met, False); m_pro = fecha_oct(hoy, ps, bud, met, True); m_pro2 = fecha_oct(hoy, ps, bud, met, 2)
        # pagar lo que falta de «Cuánto va» (las filas sin pago este mes, con su parte de la base F1)
        B = M.base_f1(hoy, ps, YM); pt = M.partes_mes(B, bud, met)
        if pt is None or m_hoy is None: continue
        nov = [dict(d) for d in hoy]
        for j, d in enumerate(nov):
            if not any(p['debt'] == d['id'] and not p['extra'] for p in ps) and pt[j] > 0 and dec(d['balance']) > 0: anotar(d, ps, pt[j], False, 14)
        if not any(dec(d['balance']) > 0 for d in nov): continue
        if any(dec(p['total']) < dec(p['interest']) + dec(p['ins']) + D('0.005') and not p['extra'] and dec(p['interest']) < interes(next(x for x in ds if x['id'] == p['debt'])['balance'], next(x for x in ds if x['id'] == p['debt'])['apr']) for p in ps):
            cuenta['fuera'] = cuenta.get('fuera', 0) + 1; continue   # fuera: un pago (también el de noviembre) no cubre el interés más la póliza; la app no suma ese interés al saldo (ambigüedad conocida)
        m_nov = simular_i1(nov, bud, met)                       # 1 = noviembre
        if m_nov is None: continue
        cuenta['casos'] += 1; hay = any(m in ('demas', 'extra_despues', 'extra_antes') for m in modos); cuenta['con_extra_o_de_mas'] += hay
        f_hoy, f_pro, f_nov = m_hoy, m_pro, m_nov + 1           # en meses desde octubre
        if f_hoy != f_nov:
            cuenta['f4_hoy'] += 1; cuenta['f4_hoy_sin_extra'] += (not hay)
            if len(ejemplos) < 6: ejemplos.append(dict(k=k, modos=modos, oct=f_hoy, propuesta=f_pro, nov=f_nov))
        if m_pro2 != f_nov: cuenta['f4_propuesta2'] = cuenta.get('f4_propuesta2', 0) + 1; print('PROPUESTA2 FALLA', k, modos, f_hoy, m_pro2, f_nov)
        if f_pro != f_nov:
            cuenta['f4_propuesta'] += 1; o1 = M.orden(B, [b['balance'] for b in B], met); o0 = M.orden(ds, [d['balance'] for d in ds], met)
            cl = 'propuesta: cambió el orden en el mes' if o0[:1] != o1[:1] else 'propuesta: otra causa'; cuenta[cl] = cuenta.get(cl, 0) + 1
            print('PROPUESTA FALLA', k, modos, f_hoy, f_pro, f_nov)
    print(json.dumps(dict(cuenta, ejemplos=ejemplos), ensure_ascii=False))

main()
