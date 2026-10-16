# Comprobaciones de lo que afirmó la segunda opinión (15 oct): (1) regla A con un pago a la quitada mayor que lo de más; (2) ¿Y si…? con solo compras a cuotas
# y con un plan que termina todo este mes. Usa las funciones de quitada.py y sueltos.py. APP=... CHROME=... python3 segunda_opinion.py
import asyncio, os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('APP', 'v761/app/index.html')
import importlib.util
def carga(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(os.path.dirname(os.path.abspath(__file__)), n + '.py')); m = importlib.util.module_from_spec(s)
    src = open(s.origin, encoding='utf8').read().replace('asyncio.run(main())', ''); exec(compile(src, s.origin, 'exec'), m.__dict__); return m
Q = carga('quitada'); S = carga('sueltos')
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        A = Q.deuda('a', 'Tarjeta', 'card', 200000, 20000, 36); B = Q.deuda('b', 'Préstamo', 'loan', 900000, 40000, 24)
        for q in [55000, 100000]:
            r = await Q.escenario(b, f'quitada con ₡{q} (mínimos ₡60,000, pago ₡100,000)', [A, B], q, 100000, 'snowball')
            assert r['F3'] and r['F4'] and not r['errs'], ('8d.1 con piso', q)  # agregado por App (15 oct): que falle de verdad
        print('TODO PASA 8d.1 con piso')
        # solo compras a cuotas
        C = dict(S.deuda('c', 'Tienda', 'cuotas', 120000, 20000, 0))
        ctx, pg = await S.abrir(b, S.estado([C], [], 50000, 'snowball')); tp, r = await S.ysi(pg, 10000)
        print(json.dumps({'caso': 'solo cuotas', 'tu_plan': tp[-220:], 'ysi': r, 'errs': pg.errs}, ensure_ascii=False)); await ctx.close()
        # el plan termina todo este mes (saldos hoy > 0)
        T = S.deuda('t', 'Tarjeta', 'card', 30000, 5000, 36); U = S.deuda('u', 'Préstamo', 'loan', 20000, 5000, 24)
        ctx, pg = await S.abrir(b, S.estado([T, U], [], 60000, 'snowball')); tp, r = await S.ysi(pg, 10000)
        print(json.dumps({'caso': 'el plan termina todo este mes', 'tu_plan': tp[-220:], 'ysi': r, 'errs': pg.errs}, ensure_ascii=False)); await ctx.close()
        await b.close()
asyncio.run(main())
