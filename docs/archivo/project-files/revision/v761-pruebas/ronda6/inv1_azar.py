# Prueba del revisor, ronda 6 (16 oct): invariante 1 (§5: los pagos del mes en Hoy suman el pago del mes) después de cada tipo de pago, en orden al azar,
# con las hojas de la app («Ya pagué» y «Me cayó plata extra»): fila entera, media fila, el resto de una fila a medias, plata extra a la deuda del mes
# o a otra, y a veces un pago de más (F5 A). Después de cada paso se leen las filas de «Cuánto va a cada deuda» (monthPayments) y se comprueba:
#   (a) sin pagos de más: la suma de las filas nunca pasa del pago del mes (+₡1); H8 era esto;
#   (b) sin plata extra ni pagos de más: la suma es el pago del mes (±₡1);
#   (c) 8e.9: la plata extra a otra deuda no cambia la deuda del mes (la fila marcada como meta), si la meta sigue con saldo.
# Uso: CHROME=... APP=/ruta/index.html N=150 SEMILLA=1 python3 inv1_azar.py
import asyncio, os, sys, json, random
sys.argv = sys.argv[:1]
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ysi_azar.py'); Y = {'__file__': _p, '__name__': 'ysi'}
exec(compile(open(_p, encoding='utf8').read().replace('asyncio.run(main())', ''), _p, 'exec'), Y)
M = Y['M']; async_playwright = Y['async_playwright']
FIL = "()=>monthPayments().map(x=>({id:x.d.id,gone:!!x.d.gone,amount:x.amount,paid:!!x.paid,part:x.part||0,target:!!x.target,bal:(S.debts.find(d=>d.id===x.d.id)||{}).balance}))"

def generar(rng):
    n = rng.choice([2, 2, 3, 3, 4]); met = rng.choice(['snowball', 'snowball', 'avalanche']); ds = []
    for k in range(n):
        tipo = rng.choice(['card', 'card', 'loan', 'loan', 'cuotas']) if k else rng.choice(['card', 'loan'])
        if tipo == 'cuotas':
            cu = rng.choice([10000, 15000, 25000]); ds.append(dict(id='d%d' % k, onb=False, name=Y['NOMBRES'][k % 3] + ('' if k < 3 else ' 2'), type='cuotas', balance=cu * rng.randrange(2, 12), apr=0, min=cu, due=15, ins=0)); continue
        bal = rng.randrange(30, 700) * 1000; apr = rng.choice([0, 12, 18, 24, 30, 36, 36.48]); mn = max(5000, round(bal * rng.choice([.03, .05, .1]) / 1000) * 1000)
        if rng.random() < .25: mn += 0.45
        ins = rng.choice([0, 1500]) if tipo == 'loan' else 0
        ds.append(dict(id='d%d' % k, onb=False, name=Y['NOMBRES'][k % 3] + ('' if k < 3 else ' 2'), type=tipo, balance=bal, apr=apr, min=mn, due=15, ins=ins))
    bud = sum(int(M.minimo_visible(d, d['balance'])) for d in ds) + rng.choice([0, 5000, 20000, 60000, 150000])
    pasos = [rng.choice(['fila', 'fila', 'fila', 'media', 'media', 'resto', 'extra_meta', 'extra_otra', 'extra_otra', 'sobre']) for _ in range(rng.randrange(3, 8))]
    return dict(ds=ds, bud=bud, met=met, pasos=pasos, xs=[rng.choice([5000, 20000, 60000, 150000]) for _ in pasos], r=[rng.random() for _ in pasos])

def suma(f): return sum((x['amount'] if x['paid'] else x['amount'] + x['part']) for x in f if not x['gone'])

async def main():
    rng = random.Random(int(os.environ.get('SEMILLA', '1'))); N = int(os.environ.get('N', '150')); SOLO = {int(x) for x in os.environ.get('SOLO', '').split(',') if x}
    cuenta = dict(casos=0, pasos=0, a=0, b=0, c=0, con_extra=0, con_sobre=0); fallas = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for k in range(N):
            c = generar(rng)
            if SOLO and k not in SOLO: continue
            st = Y['estado'](c['ds'], [], c['bud'], c['met']); ctx, pg = await Y['abrir'](b, st, '2026-10-14')
            B = round(c['bud']); hubo_x = hubo_s = False; f = []; log = []
            for j, (paso, X, r) in enumerate(zip(c['pasos'], c['xs'], c['r'])):
                fl = await pg.evaluate(FIL); vivas = [x for x in fl if not x['gone'] and (x['bal'] or 0) > 1000]
                antes_meta = next((x['id'] for x in fl if x['target']), None)
                if paso in ('fila', 'media', 'sobre'):
                    cand = [x for x in fl if not x['gone'] and not x['paid'] and x['amount'] > 0]
                    if not cand: continue
                    x = cand[int(r * len(cand))]; monto = {'fila': x['amount'], 'media': max(1, x['amount'] // 2), 'sobre': x['amount'] + X}[paso]
                    monto = min(monto, int(x['bal'] + x['bal'] * 0.05) + 1)   # nunca más de lo que debe (con su interés)
                    if paso == 'sobre': hubo_s = True
                    await Y['ya_pague'](pg, x['id'], monto); log.append((paso, x['id'], monto))
                elif paso == 'resto':
                    cand = [x for x in fl if not x['gone'] and not x['paid'] and x['part'] > 0 and x['amount'] > 0]
                    if not cand: continue
                    x = cand[int(r * len(cand))]; await Y['ya_pague'](pg, x['id'], x['amount']); log.append((paso, x['id'], x['amount']))
                else:
                    meta = await pg.evaluate("()=>{const d=(typeof extraTarget==='function'&&extraTarget())||targetDebt();return d?d.id:null}")
                    cand = [x for x in vivas if (x['id'] == meta) == (paso == 'extra_meta')]
                    if not cand: continue
                    x = cand[int(r * len(cand))]; monto = min(X, int(x['bal']) - 500)
                    if monto <= 0: continue
                    ok = await Y['extra'](pg, x['id'], monto); hubo_x = True; log.append((paso, x['id'], monto, ok))
                fl2 = await pg.evaluate(FIL); s = suma(fl2); cuenta['pasos'] += 1; nueva_meta = next((y['id'] for y in fl2 if y['target']), None)
                if not hubo_s and s > B + 1: f.append(f'(a) paso {j} {paso}: las filas suman ₡{s:,} y el pago del mes es ₡{B:,}'); cuenta['a'] += 1
                if not hubo_s and not hubo_x and abs(s - B) > 1: f.append(f'(b) paso {j} {paso}: las filas suman ₡{s:,} y el pago del mes es ₡{B:,}'); cuenta['b'] += 1
                if paso == 'extra_otra' and antes_meta and nueva_meta != antes_meta:
                    mb = next((y for y in fl2 if y['id'] == antes_meta), None)
                    if mb and (mb['bal'] or 0) > 1: f.append(f'(c) paso {j}: la plata extra a {x["id"]} cambió la deuda del mes de {antes_meta} a {nueva_meta}'); cuenta['c'] += 1
            errs = pg.errs[:]; await ctx.close(); cuenta['casos'] += 1; cuenta['con_extra'] += hubo_x; cuenta['con_sobre'] += hubo_s
            if errs: f.append(f'errores: {errs[:2]}')
            out = dict(k=k, met=c['met'], bud=c['bud'], pasos=log, fallas=f)
            if f: fallas.append(dict(out, ds=c['ds']))
            print(json.dumps(out, ensure_ascii=False), flush=True)
        await b.close()
    json.dump(fallas, open(os.environ.get('FALLAS', '/dev/null'), 'w'), ensure_ascii=False, indent=1, default=str)
    print('RESUMEN', json.dumps(cuenta))
asyncio.run(main())
