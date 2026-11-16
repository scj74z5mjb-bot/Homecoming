# barrido.py · barrido de estados con «Faltan de anotar» contra la referencia (ref.py).
# Uso: APP=nueva|vieja|/ruta/a/app  FORMULA=A|vieja  N=200 SEED=1 python barrido.py
# Por estado: (C1) saldo y pago de «Faltan de anotar» al abrir = ref_onb; (C2) la parte de cada fila del mes = ref_mes; (C3) las partes suman el pago del mes;
# (M) pagar una fila con lo que pide no cambia la parte de las otras ni la suya (y C1 sigue); (U) Deshacer deja las filas y su pago como estaban.
import asyncio, json, os, sys, random, copy, math
from h import *
import ref

APP = os.environ.get('APP', 'nueva'); APPDIR = APPS.get(APP, APP)
FORMULA = os.environ.get('FORMULA', 'A'); N = int(os.environ.get('N', '200')); SEED = int(os.environ.get('SEED', '1'))
YM = '2026-11'; HOY = '2026-11-11'

def gen(rnd):
    cur = rnd.choice(['₡'] * 7 + ['$'] * 3)
    k = 1 if cur == '₡' else 1 / 500
    m = (lambda x: float(round(x))) if cur == '₡' else (lambda x: round(x, 2))
    o0 = m(rnd.choice([120000, 450000, 850000, 1300000, 3200000]) * k * rnd.uniform(.9, 1.1))
    m0 = m(o0 * rnd.uniform(.02, .12)) if rnd.random() < .9 else m(o0 * rnd.uniform(.12, .5))
    frac = rnd.choice([0, .3, .6, .85, .94, .97, .99, 1.0, 1.05])
    n_own = 0 if frac == 0 else rnd.randint(1, 3)
    debts, pays = [], []; pid = [0]
    def P(debt, date, total, interest=0.0, ins=0.0, **kw):
        pid[0] += 1; p = {'id': f'p{pid[0]}', 'debt': debt, 'date': date, 'total': total, 'interest': interest, 'ins': ins}; p.update(kw); pays.append(p)
    got_target = o0 * frac; parts = [rnd.random() + .2 for _ in range(n_own)]; s = sum(parts) or 1
    for j in range(n_own):
        b0 = m(got_target * parts[j] / s)
        if b0 <= 0: b0 = m(1000 * k)
        ty = rnd.choice(['card', 'loan', 'loan', 'cuotas']) if b0 >= 20000 * k else rnd.choice(['card', 'loan'])
        apr = 0 if ty == 'cuotas' else rnd.choice([0, 12, 24, 36.48, 45])
        if ty == 'cuotas':
            q = m(b0 / rnd.randint(2, 18)); b0 = m(q * round(b0 / q)); mn = q
        else:
            mn = m(max(b0 * rnd.uniform(.03, .1), b0 * apr / 1200 * 1.2, 500 * k))
        ins = m(rnd.choice([0, 0, 0, 1500, 4200]) * k) if ty == 'loan' else 0
        if ins > mn: ins = 0
        bal = b0
        if rnd.random() < .4:   # un pago del mes pasado
            pr = m(min(bal, mn * rnd.uniform(.5, 1.5))); it = m(bal * apr / 1200)
            if pr > 0: P(f'd{j}', '2026-10-1' + str(rnd.randint(0, 9)), m(pr + it + ins), it, ins); bal = m(bal - pr)
        if rnd.random() < .3 and bal > 0:   # un pago de este mes (a medias o entero)
            pr = m(min(bal, mn * rnd.choice([.4, 1.0]))); it = m(bal * apr / 1200)
            if pr > 0: P(f'd{j}', '2026-11-0' + str(rnd.randint(1, 9)), m(pr + it + ins), it, ins); bal = m(bal - pr)
        d = deuda(f'd{j}', ['Visa', 'Carro', 'BAC'][j], ty, bal, mn, rnd.choice([3, 10, 15, 20, 28]), apr=apr, ins=ins)
        if rnd.random() < .8: d['b0'] = b0
        debts.append(d)
    # deudas que quitaste, con pagos (cuentan como anotado)
    for q in range(rnd.choice([0, 0, 1, 2])):
        pr = m(o0 * rnd.uniform(.005, .06)); it = m(pr * .02)
        P(f'q{q}', rnd.choice(['2026-09-20', '2026-10-05', '2026-11-03']), m(pr + it), it, 0.0, name=f'Quitada {q}')
    # pagos a «Faltan de anotar»: meses anteriores, este mes (normal) y plata extra
    # (98e321b6) antes de armar el plan los pagos con «Ya pagué» llevan pre:1; con el plan armado, los de meses anteriores pueden ser de antes (pre:1) o de después
    onb_apr = rnd.choice([20, 20, 36.48]); plan_hecho = rnd.random() < .85
    preP = (lambda: {'pre': 1}) if not plan_hecho else (lambda: {'pre': 1} if rnd.random() < .5 else {})
    if os.environ.get('SINPRE') and not plan_hecho: preP = lambda: {'pre': 1} if rnd.random() < .5 else {}   # SINPRE=1: pagos viejos (antes de la v7.59) sin pre:1 con el plan sin armar
    if rnd.random() < .5:
        pr = m(o0 * rnd.choice([.002, .01, .03, .06, .1])); it = m(pr * .1)
        if os.environ.get('COLA') and n_own:   # «la cola»: lo pagado deja a «Faltan de anotar» con 0.2 a 2.2 veces su pago al mes
            gotj = sum(d.get('b0', d['balance']) for d in debts); falta0 = o0 - gotj; mA = m0 * max(0, falta0) / o0
            if falta0 > 0 and mA > 0: pr = m(max(0, falta0 - mA * rnd.uniform(.2, 2.2)))
        if pr > 0: P('onb1', '2026-10-0' + str(rnd.randint(1, 9)), m(pr + it), it, **preP())
    if rnd.random() < .25:
        pr = m(o0 * rnd.choice([.002, .01, .04])); it = m(pr * .1)
        P('onb1', '2026-11-0' + str(rnd.randint(1, 9)), m(pr + it), it, **({} if plan_hecho else preP()))
    if rnd.random() < .15:
        P('onb1', '2026-11-0' + str(rnd.randint(1, 9)), m(o0 * rnd.choice([.005, .02, .05])), 0.0, extra=True)
    onb = deuda('onb1', 'Faltan de anotar' if n_own else 'Todas mis deudas', 'loan', m(o0 * rnd.uniform(.05, 1)), m(m0 * rnd.uniform(.3, 1)), rnd.choice([5, 15, 28]),
                apr=onb_apr, onb=True, aprAssumed=True, o0=o0, m0=m0)
    if rnd.random() < .1: del onb['o0']; del onb['m0']                 # dato viejo sin o0 / m0
    if rnd.random() < .1: onb['minFix'] = True                          # pago cambiado en su hoja
    if rnd.random() < .05: onb['m0'] = 0                                 # m0 en 0
    if os.environ.get('P0') and 'o0' in onb and rnd.random() < .6:   # P0=1 (5cb675c4): lo pagado a ella al anotar la primera deuda propia; a veces un dato raro
        todo = sum(ref.principal(p) for p in pays if p['debt'] == 'onb1'); pre = sum(ref.principal(p) for p in pays if p['debt'] == 'onb1' and p.get('pre'))
        onb['p0'] = rnd.choice([pre, pre, 0, 0, todo, m(todo * rnd.random()), -5, onb['o0'], onb['o0'] + 10, 'x', None])
    debts.insert(rnd.randint(0, len(debts)), onb)
    st = estado(debts, pays, cur=cur, method=rnd.choice(['snowball', 'avalanche']), payday=rnd.choice([1, 15, 30]),
                salary=m(900000 * k), essentials=m(300000 * k), planDone=plan_hecho)
    # pago del mes: lo que se cobra (con la referencia) + algo de más; a veces menos (modo corto)
    r, ds = ref.ref_onb(st, FORMULA)
    reg = lambda i: [p for p in pays if p['debt'] == i and not p.get('extra') and p['date'][:7] == YM]
    mins = sum(ref.due_min(dict(d, balance=ref.cents(d['balance'] + sum(ref.principal(p) for p in reg(d['id'])))), sum(p['interest'] for p in reg(d['id']))) for d in ds)
    ids = {d['id'] for d in ds}
    gone_mes = sum(ref.jround(p['total']) for p in pays if not p.get('extra') and p['date'][:7] == YM and p['debt'] not in ids)
    st['budget'] = m(max(0, mins + gone_mes + rnd.choice([0, 0, 1, 5000, 25000, 120000]) * k * (1 if rnd.random() > .08 else -1)))
    return st

def cmp_onb(app_onb, st, formula):
    r, _ = ref.ref_onb(st, formula)
    bad = []
    A = {o['id']: o for o in app_onb}
    for i, v in r.items():
        a = A.get(i)
        if v[0] == 'se_va':
            if a: bad.append(['debia_irse', i, a['balance'], a['min']])
        else:
            if not a: bad.append(['se_fue', i, v[1], v[2]])
            elif abs(a['balance'] - v[1]) > .005 or abs(a['min'] - v[2]) > .005: bad.append(['monto', i, 'app', a['balance'], a['min'], 'ref', v[1], v[2]])
    return bad

async def main():
    rnd = random.Random(SEED)
    res = {'app': APP, 'formula': FORMULA, 'n': 0, 'c1_bad': 0, 'c2_bad': 0, 'c2_bad1': 0, 'c3_bad': 0, 'pagos': 0, 'm_bad': 0, 'm_bad_onb': 0, 'u_bad': 0,
           'cortos': 0, 'onb_se_fue_al_pagar': 0, 'con_cola': 0, 'ej': {'c1': [], 'c2': [], 'c3': [], 'm': [], 'u': []}, 'errs': []}
    async def fn(new):
        s = new(); await s.open(estado([]), iso=HOY)
        for i in range(N):
            st = gen(rnd)
            await s.ev("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(st)])
            await s.pg.reload(); await s.pg.wait_for_timeout(250)
            res['n'] += 1
            S0 = await s.ev("()=>JSON.parse(JSON.stringify({debts:S.debts,payments:S.payments,cur:S.cur,budget:S.budget,method:S.method}))")
            onb0 = await s.ev(ONB)
            b = cmp_onb(onb0, st, FORMULA)
            if b:
                res['c1_bad'] += 1
                if len(res['ej']['c1']) < 6: res['ej']['c1'].append({'i': i, 'bad': b})
            # C2/C3: el reparto del mes contra la referencia, con las deudas que la app dejó (si C1 falla, esto sigue con lo de la app)
            want, goneAmt, short = ref.ref_mes(S0['debts'], S0['payments'], S0['budget'], S0['method'], YM)
            rows = await s.ev(FILAS); res['cortos'] += short
            for row in rows:
                if row[7]:
                    if abs(row[2] - goneAmt.get(row[0], -1)) > 0: res['c2_bad'] += 1
                    continue
                w = want.get(row[0])
                if w is not None and abs(row[5] - w) > 0:
                    res['c2_bad'] += 1; res['c2_bad1'] += abs(row[5] - w) <= 1
                    if len(res['ej']['c2']) < 6: res['ej']['c2'].append({'i': i, 'fila': row, 'ref': w, 'short': short})
            if not short:
                tot = sum(r[5] for r in rows if not r[7]) + sum(r[2] for r in rows if r[7])
                planned = sum(want.values()) + sum(goneAmt.values())
                if abs(tot - planned) > 0 and len([r for r in rows if not r[7]]) == len([d for d in S0['debts'] if d['balance'] > .005 or want.get(d['id'], 0) > 0]):
                    res['c3_bad'] += 1
                    if len(res['ej']['c3']) < 4: res['ej']['c3'].append({'i': i, 'filas': rows, 'budget': S0['budget'], 'ref': want})
            # M: pagar cada fila pendiente, una por una, con lo que pide; la onb primero la mitad de las veces
            pend = [r for r in rows if not r[6] and not r[7] and r[2] > 0]
            rnd.shuffle(pend)
            if rnd.random() < .5: pend.sort(key=lambda r: r[0] != 'onb1')
            for row in pend[:3]:
                before = await s.ev(FILAS); onbB = await s.ev(ONB)
                x = [r for r in before if r[0] == row[0]]
                if not x or x[0][6] or x[0][2] <= 0: continue
                cola = [o for o in onbB if o['balance'] < 2 * o['min'] + 1]
                await s.ev(PAGAR, [row[0], x[0][2]]); res['pagos'] += 1
                after = await s.ev(FILAS); onbA = await s.ev(ONB)
                if row[0] == 'onb1' and not onbA and onbB: res['onb_se_fue_al_pagar'] += 1
                if row[0] == 'onb1' and cola: res['con_cola'] += 1
                Bm = {r[0]: r for r in before}; Am = {r[0]: r for r in after}
                diffs = []
                for id_, rb in Bm.items():
                    if rb[7]: continue
                    ra = Am.get(id_)
                    if ra is None: continue
                    if ra[7]: continue   # se fue (la onb que quedó en 0): fila de pagos de una quitada
                    if ra[5] != rb[5]: diffs.append([id_, 'parte', rb[5], ra[5]])
                if diffs:
                    res['m_bad'] += 1; res['m_bad_onb'] += row[0] == 'onb1'
                    if row[0] == 'onb1': res['m_bad_onb_pre' if not st['planDone'] else 'm_bad_onb_plan'] = res.get('m_bad_onb_pre' if not st['planDone'] else 'm_bad_onb_plan', 0) + 1
                    if len(res['ej']['m']) < 8: res['ej']['m'].append({'i': i, 'pague': [row[0], x[0][2]], 'cambios': diffs, 'onb_antes': onbB, 'onb_despues': onbA,
                                                                        'suma_antes': sum((r[4] if r[6] else r[2] + r[3]) for r in before), 'suma_despues': sum((r[4] if r[6] else r[2] + r[3]) for r in after), 'budget': S0['budget'], 'cur': S0['cur']})
                # C1 sigue después del pago (con los pagos que la app guardó)
                Sx = await s.ev("()=>JSON.parse(JSON.stringify({debts:S.debts,payments:S.payments,cur:S.cur}))")
                stx = dict(st, debts=Sx['debts'], payments=Sx['payments'])
                b = cmp_onb(onbA, stx, FORMULA)
                if b:
                    res['c1_bad'] += 1
                    if len(res['ej']['c1']) < 6: res['ej']['c1'].append({'i': i, 'despues_de_pagar': row[0], 'bad': b})
            # U: Deshacer el último pago deja las filas como estaban antes de él
            if pend:
                n_p = await s.ev("()=>S.payments.length")
                if n_p > len(S0['payments']):
                    # filas antes del último pago: se rehace la cuenta quitándolo con el botón de la app
                    lastB = await s.ev("()=>{const p=S.payments[S.payments.length-1];return p.debt}")
                    pre = None
                    await s.ev("()=>{const b=document.createElement('button');b.dataset.action='undo-pay';b.id='xUndo';document.getElementById('view').appendChild(b);b.click()}")
                    await s.pg.wait_for_timeout(120)
                    await s.ev("()=>{const y=document.getElementById('confirmYes');if(y)y.click()}"); await s.pg.wait_for_timeout(350)
                    after_u = await s.ev(FILAS); onbU = await s.ev(ONB)
                    Sx = await s.ev("()=>JSON.parse(JSON.stringify({debts:S.debts,payments:S.payments,cur:S.cur}))")
                    b = cmp_onb(onbU, dict(st, debts=Sx['debts'], payments=Sx['payments']), FORMULA)
                    w2, g2, sh2 = ref.ref_mes(Sx['debts'], Sx['payments'], S0['budget'], S0['method'], YM)
                    bad_u = [r for r in after_u if not r[7] and r[0] in w2 and r[5] != w2[r[0]]]
                    if b or bad_u or await s.ev("()=>S.payments.length") != n_p - 1:
                        res['u_bad'] += 1
                        if len(res['ej']['u']) < 4: res['ej']['u'].append({'i': i, 'c1': b, 'filas': bad_u})
            if s.errs: res['errs'] += s.errs[:3]; s.errs.clear()
        await s.close()
    base = servir(APPDIR)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        try: await fn(lambda: Pag(b, base))
        finally: await b.close()
    print(json.dumps(res, ensure_ascii=False))

asyncio.run(main())
