# Prueba del revisor, ronda 7 (17 oct; copia de pasan_check.py de la ronda 6 con una lectura más): lee la salida de pasan_azar.py, vuelve a armar los mismos estados (misma semilla y generador)
# y dice, con el modelo propio (8e.9 y 8e.1 B), cuál monto de «{pay} pasan a {next}» corresponde a cada caso:
#   - si la primera en caer recibe lo de más en algún mes antes de caer o el mes en que cae: lo del plan (planPay = pago del mes − mínimos de las que siguen vivas; línea 474 del spec);
#   - si no: lo que el plan le da (su mínimo).
# Uso: APP=... SALIDA=pas-sobre-s1.out SEMILLA=1 SESGO=sobre N=120 python3 pasan_check.py
import os, sys, json, re, random
from decimal import Decimal as D
sys.argv = sys.argv[:1]
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pasan_azar.py'); P = {'__file__': _p, '__name__': 'pas'}
_s = open(_p, encoding='utf8').read(); _i = _s.rindex('asyncio.run(main())'); exec(compile(_s[:_i] + _s[_i + 19:], _p, 'exec'), P)   # solo la última línea
G = P['G']; M = P['M']; YM = '2026-10'
out = {}
for l in open(os.environ['SALIDA'], encoding='utf8'):
    if l.startswith('{"k"'): o = json.loads(l); out[o['k']] = o
rng = random.Random(int(os.environ.get('SEMILLA', '1'))); N = int(os.environ.get('N', '150')); modo = os.environ.get('SESGO', 'sobre')
RX = r'(.+?) queda en cero en (.+?) ?₡([\d,]+) pasan a (.+)$'
cuenta = dict(casos=0, con_cajita=0, fz_distinta=0, sin_modelo=0, a_bien=0, a_mal=0, b_bien=0, b_mal=0, a_mal_b_bien=0, a_bien_b_mal=0, ambas_mal=0); ej = []
for k in range(N):
    c = G['generar'](rng) if modo == 'nom' else P['generar_sesgo'](rng, modo)
    if c is None or k not in out: continue
    o = out[k]; cuenta['casos'] += 1
    ma = re.match(RX, o['app'] or ''); mb = re.match(RX, o['app2'] or '')
    if not ma: continue
    cuenta['con_cajita'] += 1
    ds = c['hoy']; ps = c['ps']; pago = D(str(c['bud'])); met = c['met']
    a1 = M.anotado(ds, ps, YM); o1 = M.orden1_de(ds, ps, YM); B = M.base_f1(ds, ps, YM)
    pt = M.partes_mes(B, pago, met, D(0), int1=a1, orden1=o1); fin = M.fin_mes1_b(ds, ps, YM, pago, met)
    if pt is None or fin is None: cuenta['sin_modelo'] += 1; continue
    nom = [d['name'] for d in ds]; fz = ma.group(1).strip()
    if fz not in nom: cuenta['sin_modelo'] += 1; continue
    i = nom.index(fz)
    # mes en que cae cada una
    vivas = [j for j in range(len(ds)) if ds[j]['balance'] > 0.005 and M.nombrable(ds[j], ps, YM)]   # «Primera en caer» es una deuda con saldo (spec línea 166), sin las pagadas con céntimos (8e.7)
    caida = {j: 1 for j in vivas if fin[j] <= 0}
    r2 = M.simular([dict(d, balance=f) for d, f in zip(ds, fin)], pago, met, desde=2) if any(f > 0 for f in fin) else dict(saldos=[], hits=[])
    for m, s in enumerate(r2['saldos'], start=2):
        for j in range(len(ds)):
            if j in vivas and j not in caida and s[j] <= 0: caida[j] = m
    if i not in caida: cuenta['sin_modelo'] += 1; continue
    primera = min(caida.values()); prim = [nom[j] for j in caida if caida[j] == primera]
    if fz not in prim: cuenta['fz_distinta'] += 1; ej.append(dict(k=k, nota='fz distinta', app=o['app'], modelo=prim)); continue
    P_ = caida[i]
    extra1 = pt[i] > M.minimo_visible(B[i], B[i]['balance'], a1[i]) + D('0.5')
    extra = extra1 or any(i in h for h in r2['hits'][:max(0, P_ - 1)])
    plan = max(D(0), pago - sum(M.minimo_visible(d, d['balance']) for j, d in enumerate(ds) if j != i and caida.get(j, 10**6) >= P_)).quantize(D(1))
    # ronda 7: «los mínimos de las otras» sobre la base del plan de «Terminás» (F1 con F5 A), como «libera» y {pay} (spec líneas 157 y 474; 8e.1 B),
    # y «no quedan en cero antes que ella» con el mes en que cae cada una en ese plan, también las que hoy están en ₡0 o con céntimos
    E = M.base_f5a(ds, ps, YM, pago, met)
    caeB = {}
    for j in range(len(ds)):
        if E[j]['balance'] > D('0.005'):
            if fin[j] <= 0: caeB[j] = 1
            else:
                for m, s_ in enumerate(r2['saldos'], start=2):
                    if s_[j] <= 0: caeB[j] = m; break
    plan_base = max(D(0), pago - sum(M.minimo_visible(E[j], E[j]['balance']) for j in range(len(ds)) if j != i and E[j]['balance'] > D('0.005') and caeB.get(j, 10**6) >= P_)).quantize(D(1))
    va = int(ma.group(3).replace(',', '')); vb = int(mb.group(3).replace(',', '')) if mb and mb.group(1).strip() == fz else None
    suyo = M.minimo_visible(B[i], B[i]['balance'], a1[i])   # sin lo de más: lo que el plan le da este mes (su mínimo o cuota, C4)
    # lectura «mes P»: el mínimo de cada otra deuda como se cobra el mes en que cae fz (C4 «lo que debe ese mes»), con el saldo al empezar ese mes en el mismo plan
    if P_ == 1: ini = [e['balance'] for e in E]
    elif P_ == 2: ini = list(fin)
    else: ini = list(r2['saldos'][P_ - 3])
    plan_mesP = max(D(0), pago - sum(M.minimo_visible(E[j], ini[j]) for j in range(len(ds)) if j != i and ini[j] > D('0.005') and caeB.get(j, 10**6) >= P_)).quantize(D(1))
    LE = os.environ.get('LECTURA')
    bueno = int(plan_base if LE == 'base' else plan_mesP if LE == 'mesP' else plan) if extra else int(suyo)
    def bien(v):
        if v is None: return None
        return abs(v - bueno) <= 1
    ba, bb = bien(va), bien(vb)
    cuenta['a_bien' if ba else 'a_mal'] += 1
    if bb is not None:
        cuenta['b_bien' if bb else 'b_mal'] += 1
        if not ba and bb: cuenta['a_mal_b_bien'] += 1
        if ba and not bb: cuenta['a_bien_b_mal'] += 1
        if not ba and not bb: cuenta['ambas_mal'] += 1
    if not ba or bb is False: ej.append(dict(k=k, met=met, app=o['app'], app2=o['app2'], recibe_lo_de_mas=extra, mes_cae=P_, plan=int(plan), plan_base=int(plan_base), plan_mesP=int(plan_mesP), bueno=bueno, est=c))
for e in ej:
    if os.environ.get('VER') == 'todo' or 'nota' in e or (e.get('recibe_lo_de_mas') is False):
        print(json.dumps({x: e[x] for x in e if x != 'est'} | ({'est': e['est']} if os.environ.get('EST') else {}), ensure_ascii=False, default=str))
open(os.environ.get('EJ', '/dev/null'), 'w').write(json.dumps(ej, ensure_ascii=False, default=str, indent=1))
print('RESUMEN', json.dumps(cuenta))
