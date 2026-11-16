# Ronda 5: compara el mes 1 (8e.1 B) de la app y del modelo en un estado guardado; después el resto del plan.
import asyncio, os, sys, json, importlib.util
from decimal import Decimal as D
sys.argv = sys.argv[:1]; os.environ.setdefault('MODO', 'cero')
s = importlib.util.spec_from_file_location('ca', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'centimos_azar.py')); C = importlib.util.module_from_spec(s)
exec(compile(open(s.origin, encoding='utf8').read().replace('asyncio.run(main())', ''), s.origin, 'exec'), C.__dict__)
import modelo as M
K = int(os.environ['K']); X = next(x for x in json.load(open(os.environ['ARCH'])) if x['k'] == K); st = X['est']
JS = """()=>{const g=goneSum(S.debts,S.budget),E=f5Base(S.debts,S.budget,S.method,g),me=monthEnd(S.debts,S.budget,S.method,undefined,E,g);
 const tr=[];const R=simulate(S.debts.map((d,i)=>({...d,balance:me.bal[i]})),S.budget,S.method,{});
 return {E:E.map(d=>d.balance),bal:me.bal,int:me.int,fee:me.fee,rest:R.interest,months:R.months,mp:monthPayments().map(x=>[x.d.name,x.amount,x.part,!!x.paid])}}"""
async def main():
    base, key = C.servir(C.APP)
    async with C.async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page()
        await pg.clock.install(time=C.HOY + 'T10:00:00-06:00'); await pg.goto(base + '/manifest.webmanifest')
        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [key, json.dumps(st)]); await pg.goto(base + '/index.html'); await pg.wait_for_timeout(450)
        o = await pg.evaluate(JS); await b.close()
    ds = [dict(d) for d in st['debts']]; ym = C.HOY[:7]
    fin, it1 = M.fin_mes1_b(ds, st['payments'], ym, st['budget'], st['method'], con_interes=True)
    r = M.simular([dict(d, balance=f) for d, f in zip(ds, fin)], st['budget'], st['method'], desde=2)
    r_app = M.simular([dict(d, balance=f) for d, f in zip(ds, o['bal'])], st['budget'], st['method'], desde=2)
    print(json.dumps(dict(app=o, modelo=dict(fin=[str(x) for x in fin], it1=str(it1), resto=str(r['interes']), meses=r['meses'], resto_con_fin_app=str(r_app['interes']))), ensure_ascii=False, indent=1))
asyncio.run(main())
