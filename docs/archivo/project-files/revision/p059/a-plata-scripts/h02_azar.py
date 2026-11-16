"""H02 · estados al azar: ¿dicen lo mismo Hoy, Tu plata, Tu mes, la quincena (cajitas, hoja y frase), «Por día» y su hoja?"""
import asyncio, json, sys, os, random, datetime, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _h import *

N = int(os.environ.get('N', '150')); SEED = int(os.environ.get('SEED', '59'))
R = random.Random(SEED)

def rdate(y, m, d):
    import calendar
    return datetime.date(y, m, min(d, calendar.monthrange(y, m)[1]))

def gen(i):
    y = R.choice([2026, 2027]); m = R.randint(1, 12)
    import calendar
    dd = R.choice([1, 2, 14, 15, 16, 17, 28, 29, 30, 31, R.randint(1, 31)])
    hoy = rdate(y, m, dd)
    hh = R.choice(['00:00:30', '10:00:00', '23:59:30'])
    reloj = f'{hoy.isoformat()}T{hh}-06:00'
    cur = R.choice(['₡'] * 4 + ['$'])
    big = 1 if cur == '$' else 1000
    sal = R.choice([R.randint(300, 3000) * big, R.randint(300, 3000) * big + R.choice([0.4, 0.5, 0.6, 0.25])])
    ess = R.choice([R.randint(100, 900) * big, R.randint(100, 900) * big + R.choice([0, 0.5, 0.49]), 0]) if R.random() < .95 else 0
    payday = R.choice([1, 15, 16, 30, 31, R.randint(1, 31)])
    fundm = R.choice([0, R.randint(10, 200) * big, R.randint(10, 200) * big + 0.5])
    debts = []; pays = []
    ym = hoy.isoformat()[:7]
    for j in range(R.choice([0, 0, 1, 2, 3])):
        due = R.choice([1, 5, 15, 16, 20, 28, 31, R.randint(1, 31)])
        bal = R.choice([R.randint(50, 2000) * big, R.randint(50, 2000) * big + 0.37, 0])
        typ = R.choice(['card', 'card', 'loan', 'cuotas'])
        mn = R.randint(5, 80) * big
        d = deuda(f'd{j}', f'Deuda {j}', typ, bal, mn, due, apr=0 if typ == 'cuotas' else R.choice([0, 24, 36]))
        debts.append(d)
        for k in range(R.choice([0, 0, 1, 2])):
            pd_ = rdate(hoy.year, hoy.month, R.randint(1, hoy.day))
            tot = R.choice([mn, mn // 2, mn * 3, R.randint(1, 100) * big])
            p = pago(f'p{j}{k}', d['id'], pd_.isoformat(), tot)
            if R.random() < .15: p['all'] = 1
            pays.append(p)
        # pagos del mes pasado
        if R.random() < .3:
            lm = hoy.replace(day=1) - datetime.timedelta(days=1)
            pays.append(pago(f'q{j}', d['id'], rdate(lm.year, lm.month, R.randint(1, 31)).isoformat(), mn))
    budget = sum(d['min'] for d in debts) + R.choice([0, 0, R.randint(1, 100) * big])
    yearly = []
    for j in range(R.choice([0, 0, 1, 2])):
        yearly.append({'id': f'y{j}', 'name': f'Año {j}', 'amount': R.randint(10, 500) * big, 'month': R.randint(0, 11), 'once': R.random() < .2})
    flog = []
    if fundm and R.random() < .4:
        flog.append({'id': 'f1', 'date': hoy.isoformat(), 'amount': R.choice([fundm // 2, fundm, fundm * 2])})
    # gastos
    gastos = []
    on = R.random() < .5
    grp = None
    ess_r = round(ess)
    if R.random() < .5 and ess_r > 0:
        parts = [R.randint(0, 10) for _ in IDS]; s = sum(parts) or 1
        a = [int(ess_r * p_ / s) for p_ in parts]; a[0] += ess_r - sum(a)
        grp = grp_de(dict(zip(IDS, a)))
    for j in range(R.choice([0, 0, 1, 3, 6])):
        back = R.randint(0, 45)
        dg = hoy - datetime.timedelta(days=back)
        k = R.choice(IDS + ['otros', 'otros'])
        gastos.append(gasto(j, dg.isoformat(), R.choice([R.randint(1, 300) * big, R.randint(1, 3000) * big]), k))
    q = None
    if R.random() < .6 and round(sal) > 1:
        q = {'on': True, 'a': R.choice([round(sal) // 2, R.randint(1, max(1, round(sal) - 1)), round(sal) - 1, 1])}
    e = estado(debts, pays, salary=sal, essentials=ess, payday=payday, budget=budget, cur=cur,
               fund={'balance': 0, 'monthly': fundm, 'log': flog}, yearly=yearly)
    e['tips'] = {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}
    e['pro'] = {'on': on, 'g': gastos, 'q': q or {'on': False, 'a': 0}}
    if grp: e['pro']['grp'] = grp
    return e, reloj, hoy

def chk(o, hoy, cur):
    bad = []
    js = o['js']; LN = js['LN']
    st = 100 if cur == '₡' else 1
    def eq(a, b, tol=0.5):
        return a is not None and b is not None and abs(a - b) <= tol
    p = js['p']
    if p['ess'] > 0:
        if not eq(num(o['hoy_until']), LN): bad.append(('hoy!=LN', o['hoy_until'], LN))
        bv = num(o['big']); bv = -bv if (o['big_eb'] or '').startswith(('No alcanza', 'Short')) else bv
        if not eq(bv, LN): bad.append(('big!=LN', o['big_eb'], o['big'], LN))
        if o['tot']:
            tv = num(o['tot']['a']); tv = -abs(tv) if o['tot']['n'].startswith(('No alcanza', 'Short')) else tv
            if not eq(tv, LN): bad.append(('tot!=LN', o['tot'], LN))
            inc = num(o['filas'][0]['a']); outs = sum(num(f['a']) or 0 for f in o['filas'][1:])
            if not eq(inc + outs, tv): bad.append(('filas no suman', o['filas'], o['tot']))
        dy = math.floor(math.floor(LN / js['pd']['days']) / st) * st if LN > 0 else 0
        if dy > 0 and not eq(num(o['pordia']), dy): bad.append(('pordia', o['pordia'], dy))
        if dy <= 0 and o['pordia']: bad.append(('pordia sin cuenta', o['pordia']))
    if o['q1'] is not None:
        q1, q2 = num(o['q1']), num(o['q2'])
        if not eq(q1 + q2, LN): bad.append(('q1+q2!=LN', o['q1'], o['q2'], LN))
        hq = o.get('hoja_q')
        if isinstance(hq, list):
            for k, box in enumerate(hq[:2]):
                vals = [num(r) for r in box]
                if not eq(vals[0] + sum(vals[1:-1]), vals[-1]): bad.append(('hoja caja no suma', k + 1, box))
                if not eq(vals[-1], (q1, q2)[k]): bad.append(('hoja queda != cajita', k + 1, box, o['q1'], o['q2']))
        # frase (6ad.2 nota E + N9/N10)
        Q = js['q']; h = Q['h']
        def pl(u, v):
            return -u if (u < 0 and v >= -u) else (-v if (v < 0 and u >= -v) else None)
        mv = pl(q1, q2)
        short = (-(q1)) if (h == 1 and mv is None and Q['q1'] >= 0 and q1 < 0) else None
        fr = o['frase'] or ''
        if mv is not None:
            if not (fr.startswith(('Pasá', 'Move')) and eq(num(fr), mv)): bad.append(('frase pasá', fr, mv, q1, q2, h))
        elif short is not None:
            if not (eq(num(fr), short) and not fr.startswith('Pasá')): bad.append(('frase no alcanza', fr, short))
        elif fr: bad.append(('frase de más', fr, q1, q2, h, Q['q1'], Q['q2']))
    # Tu mes «Por pagar» contra «Pagos de este mes»
    mp = js['mp']
    if p['live'] and mp:
        pend = sum(x['amount'] for x in mp if not x['paid'])
        filas_d = [f for f in o['filas'] if f['n'].startswith(('Tus deudas', 'Your debts'))]
        pp = [f for f in filas_d if 'Por pagar' in f['n'] or 'To pay' in f['n']]
        over = any(x['paid'] and x['paidTotal'] > (x['plan'] or 0) + 0.5 for x in mp)
        if pp and not eq(-num(pp[0]['a']), pend, 1): bad.append(('por pagar != pendientes' + (' (pago de más)' if over else ''), filas_d, pend))
        if not pp and pend > 0.5 and filas_d and all(('Pagad' in f['n'] or 'Paid' in f['n']) for f in filas_d) and len(filas_d) == 1 and not over:
            bad.append(('sin por pagar con pendientes', filas_d, pend))
    hd = o.get('hoja_dia')
    if isinstance(hd, list) and hd and js['p']['ess'] > 0 and LN > 0 and hd[0]:
        v = [num(r) for r in hd]
        if not eq(v[0], LN): bad.append(('hoja dia LN', hd, LN))
    return bad

async def main(nueva):
    ctx, pg, errs = await nueva(est=est_base(), reloj=RELOJ)
    res = {'n': 0, 'malos': []}
    for i in range(N):
        e, reloj, hoy = gen(i)
        try:
            await aplicar(pg, e, reloj=reloj, tab='savings', espera=60)
            if os.environ.get('MUT'): await pg.evaluate(os.environ['MUT'])
            o = await leer_todo(pg)
        except Exception as ex:
            res['malos'].append({'i': i, 'excepcion': str(ex)[:300]}); continue
        b = chk(o, hoy, e['cur'])
        res['n'] += 1
        if b or errs:
            res['malos'].append({'i': i, 'reloj': reloj, 'bad': b, 'errs': errs[:3], 'q': o['js']['q'], 'p': o['js']['p'], 'pd': o['js']['pd'], 'G': o['js']['G'], 'LN': o['js']['LN']})
            if os.environ.get('GUARDA'):
                json.dump(e, open(f'/tmp/claude-0/p059/a/estado_{SEED}_{i}.json', 'w'), ensure_ascii=False)
            errs.clear()
    await ctx.close()
    print(json.dumps(res, ensure_ascii=False, default=str)[:30000])
if __name__ == '__main__':
    asyncio.run(con_nav(main))
