# D0 · sonda: quitadas_azar (ronda5) SEMILLA=2 caso 40 (y otros con CASOS=sem:k,...), abierto en la app el 14 oct.
# Lee lo que la app guardó al abrir (6y.2), las filas, si ¿Y si…? trae «Pongo un pago extra», liveName y moreNobody,
# y calcula «a alguna deuda le falta algo» (8d.5) como la prueba (falta() con el estado del generador) y con el estado normalizado como 6y.2.
# Uso: CHROME=... APP=<carpeta>/index.html [CASOS=2:40] python3 sonda_q40.py
import asyncio, os, sys, json, math, random, importlib.util
from decimal import Decimal as D
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R5 = P + '/tree/pruebas/rev761/ronda5'
sys.path.insert(0, R5); sys.argv = sys.argv[:1]
s = importlib.util.spec_from_file_location('qa', R5 + '/quitadas_azar.py'); Q = importlib.util.module_from_spec(s)
exec(compile(open(s.origin, encoding='utf8').read().replace('asyncio.run(main())', ''), s.origin, 'exec'), Q.__dict__)
CASOS = [tuple(map(int, x.split(':'))) for x in os.environ.get('CASOS', '2:40').split(',')]
def cero_6y2(ds, pagos):
    return [dict(d, balance=0.0) if 0 < d['balance'] < 1 and any(p['debt'] == d['id'] for p in pagos) else dict(d) for d in ds]
def alguna(hoy, filas):
    pl = {x['id']: x for x in filas}
    def falta(d):   # copiada de quitadas_azar.py (ronda5, líneas 152-155)
        x = pl.get(d['id'])
        if x and x['paid']: return math.ceil(d['balance'] - 1e-9)
        return max(0, math.ceil(d['balance'] + Q.r0(D(str(d['balance'])) * D(str(d['apr'])) / 1200) + d['ins'] - (x['amount'] if x else 0) - 1e-9))
    return any(d['balance'] > .005 and falta(d) > 0 for d in hoy)
async def main():
    async with Q.async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for sem, K in CASOS:
            rng = random.Random(sem)
            for k in range(K + 1): c = Q.generar(rng)
            lang = 'en' if K % 5 == 4 else 'es'
            ctx, pg = await Q.abrir(b, Q.estado(c, lang), '2026-10-14')
            g = await pg.evaluate("k=>JSON.parse(localStorage.getItem(k))", Q.KEY)
            filas = await pg.evaluate(Q.FILAS)
            vivo = await pg.evaluate("()=>({live:S.debts.map(d=>[d.name,d.balance,liveName(d)]),moreNobody:moreNobody()})")
            await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(300)
            tp = await pg.evaluate("()=>{const e=document.querySelector('#planCard');return e?e.innerText.replace(/\\s+/g,' ').trim():''}")
            chips = []
            if await pg.query_selector('#planCard [data-action=whatif]'):
                await pg.click('#planCard [data-action=whatif]'); await pg.wait_for_timeout(300)
                chips = await pg.evaluate("()=>[...document.querySelectorAll('[data-action=whatif][data-k]')].map(b=>b.dataset.k)")
            await ctx.close()
            a_prueba = alguna(c['hoy'], filas); a_6y2 = alguna(cero_6y2(c['hoy'], c['ps']), filas)
            msg = lambda a: (f'8d.5: «Pongo un pago extra» {"está" if "extra" in chips else "no está"} y a alguna deuda {"le falta" if a else "no le falta"} algo') if chips and ('extra' in chips) != a else 'pasa'
            print(json.dumps(dict(semilla=sem, caso=K, app=os.path.basename(os.path.dirname(os.environ['APP'])),
                antes=[(d['name'], d['balance']) for d in c['hoy']], guardado=[(d['name'], d['balance']) for d in g['debts']],
                cero=[(x['id'], x['debt'], x.get('cero')) for x in g['payments'] if 'cero' in x], filas=filas, vivo=vivo, chips=chips,
                tuplan=tp[-160:], prueba_tal_cual=msg(a_prueba), prueba_6y2=msg(a_6y2)), ensure_ascii=False), flush=True)
        await b.close()
asyncio.run(main())
