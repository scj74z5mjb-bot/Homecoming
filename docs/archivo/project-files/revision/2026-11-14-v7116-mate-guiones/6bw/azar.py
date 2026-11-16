"""azar.py · 160 estados al azar SIN deudas con saldo (deudas en ₡0, quitadas, pagos de la bienvenida con `to`, adelantos, «extra»,
céntimos, fechas futuras del mes, días de pago 5 a 31, tres meses). Compara dA/dB de la app v7.116 con modelo6bw (spec 6bw.3) y revisa
dA + dB = debt, cajas sin negativos, enteros y q1 + q2 = «Lo que te queda» (freeCash). Imprime JSON."""
import asyncio, datetime as dt, json, random
import h, modelo6bw as M

V, P_, E = h.deuda, h.pago, h.estado
rnd = random.Random(20261114)


def mes_next(d):
    y, m = int(d[:4]), int(d[5:7])
    y, m = (y, m + 1) if m < 12 else (y + 1, 1)
    return f'{y}-{m:02d}'


def estado_azar():
    hoy = dt.date.fromisoformat(rnd.choice(['2026-11-02', '2026-11-09', '2026-11-15', '2026-11-16', '2026-11-27', '2027-01-03', '2027-01-20', '2027-03-01', '2027-03-12']))
    P = rnd.choice([5, 10, 15, 20, 25, 28, 30, 31])
    L = M.last_payday(hoy, P)
    ids = ['v', 'p', 't'][:rnd.randint(1, 3)]
    debts = [V(i, i.upper(), 0, 10000 * (k + 1), rnd.choice([1, 5, 10, 15, 16, 20, 28, 31]), type=rnd.choice(['card', 'loan', 'cuotas'])) for k, i in enumerate(ids)]
    pays = []
    for j in range(rnd.randint(1, 6)):
        d = L + dt.timedelta(days=rnd.randint(-4, (hoy - L).days + 3))
        if d.year > hoy.year or (d.year == hoy.year and d.month > hoy.month):
            d = hoy
        ds = d.isoformat()
        k = {}
        tipo = rnd.random()
        dbt = rnd.choice(ids + ['g', 'g2'])
        if tipo < .3:
            k['mes'] = mes_next(ds)
        elif tipo < .4:
            k['extra'] = True
        elif tipo < .5 and any(x['type'] != 'cuotas' for x in debts):
            dbt = 'o'; k['pre'] = 1; k['to'] = rnd.choice([x['id'] for x in debts if x['type'] != 'cuotas'])
        if dbt in ('g', 'g2', 'o'):
            k['name'] = 'Vieja'
        tot = rnd.choice([30000, 50000, 75000.30, 100000, 120000.40, 150000.50, 200000, 99999.70])
        pays.append(P_(f'r{j}', dbt, ds, tot, **k))
    e = E(debts, pays, P=P, a=rnd.choice([300000, 450000, 500000, 700000]), fund=rnd.choice([0, 0, 100000]), budget=rnd.choice([60000, 100000]))
    return e, hoy.isoformat()


async def main():
    C = [estado_azar() for _ in range(160)]
    out = {'n': 0, 'con_prev': 0, 'mal': [], 'suma': [], 'neg': [], 'noent': [], 'inv': [], 'sin_q': 0}
    async with h.Apps({'v116': h.APP116}) as A:
        for e, d in C:
            a = await A.medir('v116', e, d)
            q = a['q']
            if not q:
                out['sin_q'] += 1
                continue
            if a['npays'] != len(e['payments']):
                out.setdefault('pagos_quitados_al_cargar', []).append(d)
            m = M.cuenta(e, d)
            out['n'] += 1
            out['con_prev'] += m['prev'] > 0
            row = {'dia': d, 'P': e['payday'], 'debt': a['p']['debt'], 'app': (q['dA'], q['dB']), 'modelo': (m['dA'], m['dB'], m['debt']), 'prev': m['prev'], 'w': m['w'],
                   'pagos': e['payments'], 'deudas': [(x['id'], x['due'], x['type']) for x in e['debts']], 'filas': a['mp']}
            if (q['dA'], q['dB'], a['p']['debt']) != (m['dA'], m['dB'], m['debt']):
                out['mal'].append(row)
            if q['dA'] + q['dB'] != a['p']['debt']:
                out['suma'].append(row)
            if q['dA'] < 0 or q['dB'] < 0:
                out['neg'].append(row)
            if any(x != int(x) for x in (q['dA'], q['dB'], q['q1p'], q['q2p'])):
                out['noent'].append(row)
            if q['q1'] + q['q2'] != a['free']:
                out['inv'].append(row)
        out['errores'] = A.errs
    print(json.dumps(out, ensure_ascii=False, indent=1))

asyncio.run(main())
