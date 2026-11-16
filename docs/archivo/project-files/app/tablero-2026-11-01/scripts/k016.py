"""K016: el aviso plan_under con pago = intereses, en la app de verdad (reloj fijo 21 oct 2026)."""
import asyncio, json, os, sys
from playwright.async_api import async_playwright
APP = 'file://' + os.path.abspath(sys.argv[1])
LISTO = "S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};"
async def main():
    R = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for nombre, deudas, budget in [
            ('tarjeta_igual', "[{id:'d1',name:'Tarjeta',type:'card',balance:1000000,apr:24,min:20000,due:20,ins:0}]", 20000),
            ('tarjeta_mas1', "[{id:'d1',name:'Tarjeta',type:'card',balance:1000000,apr:24,min:20000,due:20,ins:0}]", 20001),
            ('tarjeta_menos1', "[{id:'d1',name:'Tarjeta',type:'card',balance:1000000,apr:24,min:19999,due:20,ins:0}]", 19999),
            ('prestamo_poliza_igual', "[{id:'d1',name:'Préstamo',type:'loan',balance:1000000,apr:24,min:25000,due:20,ins:5000}]", 25000),
        ]:
            ctx = await b.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR')
            pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
            pg.on('console', lambda m: errs.append('console:' + m.text[:160]) if m.type == 'error' else None)
            await pg.clock.install(time='2026-10-21T10:00:00-06:00')
            await pg.goto(APP); await pg.wait_for_timeout(800)
            await pg.evaluate(f"S=sample();{LISTO}S.lang='es';S.debts={deudas};S.payments=[];S.budget={budget};save(true);tab='debts';render()")
            await pg.wait_for_timeout(600)
            r = await pg.evaluate("""()=>{const v=document.getElementById('view');
              const sim=simulate(S.debts.map(d=>({...d})),S.budget,S.method);
              const ps=[...v.querySelectorAll('p,div')].map(e=>e.innerText).filter(x=>/intereses/.test(x)&&x.length<300);
              return {monthCost:monthCost(),budget:S.budget,sim:{ok:sim.ok,months:sim.months,keys:Object.keys(sim).slice(0,12)},
                      avisoDeudas:[...new Set(ps)].slice(-2)};}""")
            await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(500)
            r['hoy'] = await pg.evaluate("()=>[...document.querySelectorAll('#view *')].map(e=>e.childElementCount===0?e.textContent:'').filter(x=>/intereses|plan/.test(x)).slice(0,6)")
            r['errores'] = errs
            R[nombre] = r
            await ctx.close()
        await b.close()
    print(json.dumps(R, ensure_ascii=False, indent=1))
asyncio.run(main())
