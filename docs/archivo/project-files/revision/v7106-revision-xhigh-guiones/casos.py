import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import *

SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]


def D(id, name, ty, bal, mn, apr=0, ins=0, **k):
    d = {'id': id, 'onb': False, 'name': name, 'type': ty, 'balance': bal, 'apr': 0 if ty == 'cuotas' else apr, 'min': mn, 'due': 15, 'ins': ins}
    d.update(k); return d


async def hoja_int(pg):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(150)
    await pg.evaluate("()=>{save();tab='progress';render(true);}"); await pg.wait_for_timeout(200)
    row = await pg.evaluate("()=>{const r=document.getElementById('intRow');return r?r.innerText.replace(/\\s+/g,' ').trim():null}")
    await pg.evaluate("()=>shInt()"); await pg.wait_for_timeout(350)
    txt = await pg.evaluate("()=>{const b=document.getElementById('sheetBody');return b?b.innerText.replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim():null}")
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(150)
    return row, txt


async def tu_plan(pg):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}")
    await pg.evaluate("()=>{save();tab='debts';render(true);}"); await pg.wait_for_timeout(250)
    t = await pg.evaluate("()=>document.getElementById('view').innerText.replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ')")
    import re
    m = re.search(r'Terminás todo en unos (\d+) mes', t)
    return int(m.group(1)) if m else None


async def caso(pg, nombre, st, acts=(), extra_js=None):
    R = await correr_estado(pg, st, list(acts))
    if extra_js:
        await pg.evaluate(extra_js)
        R = await pg.evaluate("()=>__calc()")
    row, txt = await hoja_int(pg)
    n = await tu_plan(pg)
    out = {'caso': nombre, 'V': R['V'], 'Q': R['Q'] and {k: R['Q'][k] for k in ('q', 'm', 'sh')}, 'F': R['Q'] and R['Q']['F'], 'P': R['P'],
           'Y': {'T': R['Y']['T'], 'n': R['Y']['n'], 'rows': [(r['name'], r['v']) for r in R['Y']['rows']]}, 'fila': row, 'hoja': txt, 'tu_plan_n': n, 'D1': R['D1']}
    print(json.dumps(out, ensure_ascii=False))
    return R, out


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        ctx, pg, errs = await abrir(b)
        C = {}
        # N1 · ahorro negativo: céntimos en el mínimo de la tarjeta, bola de nieve manda los céntimos a un préstamo al 0 %
        st = {'debts': [D('a', 'Préstamo mamá', 'loan', 50000, 1000, 0), D('b', 'Tarjeta', 'card', 500000, 25000.01, 45)], 'budget': 26001, 'method': 'snowball', 'payments': []}
        C['neg'] = (st, [])
        # N1b · lo mismo con el pago de este mes de la tarjeta anotado completo
        C['neg_conpago'] = (st, [('b', 'full'), ('a', 'full')])
        # N1c · bienvenida en avalancha: «Faltan de anotar» (20 %) con céntimos y un 0 % que recibe lo de más
        st2 = {'debts': [D('a', 'Préstamo mamá', 'loan', 300000, 5000, 0), {'id': 'onb1', 'onb': True, 'name': 'Faltan de anotar', 'type': 'loan', 'balance': 800000, 'apr': 20, 'aprAssumed': True, 'min': 30000.01, 'due': 15, 'ins': 0}],
               'budget': 35001, 'method': 'avalanche', 'payments': []}
        C['neg_onb'] = (st2, [])
        # S1 · solo compras a cuotas (0 %): ahorro 0
        st3 = {'debts': [D('c', 'Cuotas tele', 'cuotas', 180000, 30000), D('c2', 'Cuotas cel', 'cuotas', 60000, 20000)], 'budget': 80000, 'method': 'snowball', 'payments': []}
        C['solo_cuotas'] = (st3, [])
        # S2 · préstamo al 0 % solo
        C['cero_pct'] = ({'debts': [D('a', 'Préstamo mamá', 'loan', 50000, 5000, 0)], 'budget': 5000, 'method': 'snowball', 'payments': []}, [])
        # Y1 · pagos este año pero ninguno con intereses (cuotas y un extra): ¿«Todavía no anotaste pagos este año»?
        st4 = {'debts': [D('c', 'Cuotas tele', 'cuotas', 120000, 30000), D('t', 'Tarjeta', 'card', 200000, 20000, 36)], 'budget': 60000, 'method': 'snowball',
               'payments': [{'id': 'p1', 'debt': 'c', 'date': '2026-09-10', 'total': 30000, 'interest': 0, 'ins': 0}, {'id': 'p2', 'debt': 'c', 'date': '2026-10-10', 'total': 30000, 'interest': 0, 'ins': 0},
                            {'id': 'p3', 'debt': 't', 'date': '2026-10-20', 'total': 50000, 'interest': 0, 'ins': 0, 'extra': True}]}
        C['anio_sin_int'] = (st4, [])
        # E1 · todo termina este mes con lo de este mes
        st5 = {'debts': [D('t', 'Tarjeta', 'card', 30000, 10000, 36), D('l', 'Préstamo', 'loan', 20000, 5000, 18)], 'budget': 60000, 'method': 'snowball', 'payments': []}
        C['todo_este_mes'] = (st5, [('t', 'full')])
        # J1 · salto al anotar el primer pago del mes: el ejemplo de la app, sin pagos de noviembre y después con el pago de la Tarjeta
        C['ej_sin'] = (None, [])
        C['ej_con'] = (None, [('d1', 'full')])
        C['ej_con2'] = (None, [('d1', 'full'), ('d2', 'full'), ('d3', 'full')])
        # O1 · modo viejo (covered): un pago de antes del plan a la deuda de la bienvenida este mes
        st6 = {'debts': [D('t', 'Tarjeta', 'card', 400000, 20000, 36), D('l', 'Préstamo', 'loan', 900000, 40000, 18)], 'budget': 80000, 'method': 'snowball',
               'payments': [{'id': 'pp', 'debt': 'onbX', 'date': '2026-11-02', 'total': 90000, 'interest': 0, 'ins': 0, 'pre': 1, 'name': 'Todas mis deudas'}]}
        C['covered'] = (st6, [])
        for k, (st, acts) in C.items():
            if SOLO and k not in SOLO:
                continue
            if st is None:
                await pg.evaluate("()=>{const s=sample();__set({debts:s.debts,payments:s.payments,budget:s.budget,method:s.method})}")
                st = await pg.evaluate("()=>({debts:S.debts,payments:S.payments,budget:S.budget,method:S.method})")
            await caso(pg, k, st, acts)
        print('errores', errs[:5])
        await b.close()

if __name__ == "__main__":
    asyncio.run(main())
