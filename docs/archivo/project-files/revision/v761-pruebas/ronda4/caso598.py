# Ronda 4: el caso 598 de nombres.py (semilla 1): ¿Y si…? dice «pagás ₡-N menos de intereses». ¿Es la cuenta de la app o del plan?
# Lee de la app: los intereses de los dos planes de «Terminás» (antes y después de anotar ₡60,000 a Banco Azul), mes por mes a quién le llega lo de más.
import asyncio, os, sys, json
sys.argv = sys.argv[:1]
import importlib.util
def carga(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(os.path.dirname(os.path.abspath(__file__)), n + '.py')); m = importlib.util.module_from_spec(s)
    src = open(s.origin, encoding='utf8').read().replace('asyncio.run(main())', ''); exec(compile(src, s.origin, 'exec'), m.__dict__); return m
E = carga('extras_azar')
ST = json.load(open(os.environ['ESTADO']))[0]['est']
PLAN = "()=>{const P=plan(),e=planEndQ(S.debts,S.budget,S.method,P,monthPayments());const h=[];simulate(e.q?e.E:S.debts,S.budget,S.method,{hits:h,firstLess:goneSum(S.debts,S.budget),first:e.q?monthEnd(S.debts,S.budget,S.method,undefined,e.E,goneSum(S.debts,S.budget)):null});return {m:e.m+e.sh,i:e.R.interest,q:e.q,hits:h.slice(0,16).map(L=>L.map(i=>S.debts[i].name).join('+'))}}"
async def main():
    async with E.async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        st = E.estado(ST['hoy'], ST['ps'], ST['bud'], ST['met'], 'es')
        ctx, pg = await E.abrir(b, st, '2026-10-14')
        a0 = await pg.evaluate(PLAN)
        await E.extra(pg, 'd1', 60000)
        a1 = await pg.evaluate(PLAN)
        print(json.dumps(dict(antes=a0, despues=a1, menos=round(a0['i'] - a1['i'], 2)), ensure_ascii=False, indent=0))
        await ctx.close(); await b.close()
asyncio.run(main())
