# ¿La sugerida de la hoja (extraRest(d)[0], en el orden de wiOrder) es la que «Tu lista» muestra después de d? Solo se lee (info).
import asyncio, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); PRUEBAS = os.environ['PRUEBAS']
sys.path.insert(0, AQUI); sys.path.insert(0, os.path.join(PRUEBAS, 'v765')); sys.path.insert(0, os.path.join(PRUEBAS, 'v764')); sys.path.insert(0, os.path.join(PRUEBAS, 'lista6l'))
from _v765 import deuda, estado  # noqa: E402
from _v764 import hacer_nueva, CHROME, FUENTE  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402
from reparto_gen import GEN  # noqa: E402
LEE = r"""()=>{const out=[];const T=tlData(),tl=T?T.live.map(x=>x.d.id):[];for(const d of S.debts.filter(liveName)){const R=extraRest(d).map(x=>x.id);
  out.push({el:d.id,tipo:d.type,sug:R[0]||null,lista:tl.filter(i=>i!==d.id)[0]||null,R,tl});}return {out,tg:(extraTarget()||{}).id||null};}"""
async def main():
    res = {'iguales': 0, 'distintas': 0, 'ejemplos': [], 'distintas_con_la_elegida_por_defecto': 0, 'por_defecto': 0}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        ctx, pg, errs = await nueva(390, 844, est=estado([deuda('a', 'A', 'card', 1000, 100, 5)], [], name='Ana', nameAsked=True))
        for seed in (11, 12):
            for k in range(int(os.environ.get('N_ESTADOS', '40'))):
                g = await pg.evaluate(GEN, [seed, k])
                await pg.evaluate("(g)=>{closeSheet(true);S.debts=g.debts;S.payments=g.payments;S.budget=g.budget;S.method=g.method;S.earned=[];save();render(true)}", g)
                r = await pg.evaluate(LEE)
                for x in r['out']:
                    if not x['sug']:
                        continue
                    same = x['sug'] == x['lista']; res['iguales' if same else 'distintas'] += 1
                    if x['el'] == r['tg']:
                        res['por_defecto'] += 1; res['distintas_con_la_elegida_por_defecto'] += (not same)
                    if not same and len(res['ejemplos']) < 6:
                        res['ejemplos'].append({'seed': seed, 'k': k, 'metodo': g['method'], **x, 'tipos': {d['id']: d['type'] for d in g['debts']}, 'saldos': {d['id']: d['balance'] for d in g['debts']}, 'apr': {d['id']: d['apr'] for d in g['debts']}})
        res['errores'] = list(errs); await ctx.close(); await b.close()
    json.dump(res, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1); print(json.dumps({k: v for k, v in res.items() if k != 'ejemplos'}))
asyncio.run(main())
