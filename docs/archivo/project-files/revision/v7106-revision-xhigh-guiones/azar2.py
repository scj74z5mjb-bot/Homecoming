"""Segunda vuelta: minVsPlan nuevo (solo el mínimo desde Q.E con d.min) y yearInt nuevo (round(total−ins)−round(capital)), contra cuentas propias."""
import asyncio, json, os, random, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import *
N = int(os.environ.get('N', '300')); SEED = int(os.environ.get('SEED', '7106'))
JR = lambda x: math.floor(x + .5)   # Math.round
def una(d):
    """Mi modelo, desde el texto de 6bf.2 (Revisión): cada mes interés a céntimos, póliza primero, después d.min − póliza al saldo; lo que se debe si es menos; nada pasa."""
    bal = float(d['balance']); I = 0.0; ins = d.get('ins', 0) or 0
    for m in range(1, 1201):
        antes = bal; it = cents(max(bal, 0) * d['apr'] / 1200); bal = cents(bal + it); I = cents(I + it)
        pot = cents(min(d['min'], ins + bal)); f = cents(min(ins, pot)); pot = cents(pot - f)
        bal = cents(bal - cents(min(bal, max(0, d['min'] - ins), pot)))
        if bal <= .005: return True, m, I
        if bal >= antes - .005: return False, None, I
    return False, None, I
def check2(R):
    Q = R['Q']; bud, met = R['budget'], R['method']
    if not any(d['balance'] > .005 for d in R['ds']) or not R['P']['ok']: return {'null': True}
    F = Q['F'] if Q['q'] else None; E = Q['E']
    if F:
        after = [dict(d, balance=cents(max(0, F['bal'][i])), xc=0) for i, d in enumerate(E)]
        ok, n, I, *_ = sim(after, bud, met); planI = cents(F['int'] + (I or 0)); planM = 1 + (n or 0)
    else:
        ok, n, I, *_ = sim([dict(d, xc=0) for d in E], bud, met); planI = I; planM = n
    never = []; mI = 0; M = 0
    for d in E:
        if not d['balance'] > .005: continue
        t, mm, ii = una(d)
        if not t: never.append(d['name']); continue
        mI = cents(mI + ii); M = max(M, mm)
    if never: return {'never': never}
    return {'A': JR(planI), 'B': JR(mI), 'mB': M, 'planM': planM}
def year2(pays, today='2026-11-06'):
    T = 0; n = 0; by = {}
    for p in pays:
        dt = p.get('date')
        if not isinstance(dt, str) or dt[:4] != today[:4] or dt[:10] > today: continue
        n += 1; tot = float(p.get('total') or 0); ins = float(p.get('ins') or 0); it = float(p.get('interest') or 0)
        k = JR(tot - ins) - JR(max(0, tot - it - ins))
        if k > 0: T += k; by[p['debt']] = by.get(p['debt'], 0) + k
    return T, n, by
async def main():
    rnd = random.Random(SEED)
    out = {'n': 0, 'null': 0, 'never': 0, 'num': 0, 'neg': 0, 'zero': 0, 'withF': 0, 'mism': [], 'neg_cases': [], 'year_mism': []}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        ctx, pg, errs = await abrir(b)
        for k in range(N):
            st, acts = gen(rnd); R = await correr_estado(pg, st, acts); out['n'] += 1
            V = R['V']; Q = R['Q']; exp = check2(R)
            T, n, by = year2(R['payments']); Y = R['Y']
            if Y['T'] != T or Y['n'] != n or sum(r['v'] for r in Y['rows']) != Y['T'] or {r['id']: r['v'] for r in Y['rows']} != by:
                out['year_mism'].append({'k': k, 'app': Y, 'py': [T, n, by]})
            if V is None:
                out['null'] += 1
                if not exp.get('null'): out['mism'].append({'k': k, 'why': 'app null'})
                continue
            if Q['q'] and Q['F']: out['withF'] += 1
            if V.get('never'):
                out['never'] += 1
                if sorted(V['never']) != sorted(exp.get('never') or []): out['mism'].append({'k': k, 'never': V['never'], 'exp': exp})
                continue
            out['num'] += 1
            if 'A' not in exp: out['mism'].append({'k': k, 'why': 'py sin número', 'exp': exp}); continue
            bad = [(x, V[y], exp[z]) for x, y, z in (('A', 'A', 'A'), ('B', 'B', 'B'), ('mB', 'mB', 'mB'), ('mA', 'mA', 'planM')) if V[y] != exp[z]]
            if bad: out['mism'].append({'k': k, 'bad': bad, 'acts': acts, 'st': st})
            if V['save'] < 0:
                out['neg'] += 1
                if len(out['neg_cases']) < 8: out['neg_cases'].append({'k': k, 'V': V, 'acts': acts, 'st': st, 'pays_now': [p for p in R['payments'] if p['date'].startswith('2026-11')]})
            if V['save'] == 0: out['zero'] += 1
        out['errs'] = errs[:10]; await b.close()
    print(json.dumps({k: (v if not isinstance(v, list) else len(v)) for k, v in out.items()}, ensure_ascii=False))
    json.dump(out, open(f'azar2-{SEED}.json', 'w'), ensure_ascii=False, indent=1, default=str)
asyncio.run(main())
