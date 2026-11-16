# PM-v · mira un estado en la app real: saldo cargado, filas, monthEnd y el texto de Tu plan
import asyncio, os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sonda_v as SV, casos_v as K
from playwright.async_api import async_playwright
JS = """()=>{const mp=monthPayments(),g=goneSum(S.debts,S.budget),E=f5Base(S.debts,S.budget,S.method,g),me=monthEnd(S.debts,S.budget,S.method,undefined,E,g);
 return {bal:S.debts.map(d=>d.balance),pays:S.payments,E:E.map(d=>d.balance),base:monthBase(S.debts).map(d=>d.balance),filas:mp.map(x=>({n:x.d.name,amount:x.amount,paid:!!x.paid,fin:x.fin,clears:x.clears})),me}}"""
async def main():
    base, key, carpeta = SV.servir()
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=os.environ['CHROME'])
            for n, st in K.casos().items():
                if os.environ.get('SOLO') and n not in os.environ['SOLO'].split(','): continue
                ctx = await b.new_context(service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page()
                await pg.clock.install(time=K.HOY + 'T10:00:00-06:00'); await pg.goto(base + '/manifest.webmanifest')
                await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [key, json.dumps(st)]); await pg.goto(base + '/index.html'); await pg.wait_for_timeout(500)
                o = await pg.evaluate(JS); await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(350)
                o['tuplan'] = await pg.evaluate("()=>{const e=document.querySelector('#planCard');return e?e.innerText.replace(/\\s+/g,' '):null}")
                print(n, json.dumps(o, ensure_ascii=False)); await ctx.close()
            await b.close()
    finally:
        import shutil; shutil.rmtree(carpeta, ignore_errors=True)
asyncio.run(main())
