# Ronda 3: cuánto tarda en dibujarse Deudas (Tu plan) y Hoy con pagos este mes, con la CPU frenada 4 veces (como un teléfono más lento; supuesto, no es un iPhone).
# Uso: CHROME=... APP=/ruta/index.html python3 tiempo.py
import asyncio, os, sys, json, importlib.util
from playwright.async_api import async_playwright
def carga(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(os.path.dirname(os.path.abspath(__file__)), n + '.py')); m = importlib.util.module_from_spec(s)
    src = open(s.origin, encoding='utf8').read().replace('asyncio.run(main())', ''); exec(compile(src, s.origin, 'exec'), m.__dict__); return m
F = carga('flujos'); d = F.deuda
V = d('d0', 'Tarjeta Roja', 'card', 535000, 54000, 24); A = d('d1', 'Banco Azul', 'loan', 400000, 12000, 18); M_ = d('d2', 'Moto Verde', 'card', 403980.0, 25000, 24)
pays = [dict(id='g00', debt='q0', name='Quitada 1', date='2026-10-04', total=5000, interest=0, ins=0, extra=False), dict(id='p2', debt='d2', date='2026-10-05', total=105000, interest=9980.0, ins=0, extra=False),
        dict(id='x1', debt='d0', date='2026-10-08', total=30000, interest=0, ins=0, extra=True)]
MIDE = "async t=>{const r={};for(const tab of ['debts','today','debts']){const t0=performance.now();for(let k=0;k<5;k++){document.querySelector('#nav [data-tab='+tab+']').click();}r[tab]=(performance.now()-t0)/5;}const t1=performance.now();for(let k=0;k<5;k++){shWhatIf('extra');closeSheet(true);}r.ysi=(performance.now()-t1)/5;return r}"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for frena in (1, 4):
            ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page()
            await pg.clock.install(time='2026-10-14T10:00:00-06:00'); await pg.goto(F.BASE + '/manifest.webmanifest')
            await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [F.KEY, json.dumps(F.estado([V, A, M_], pays, 241000))]); await pg.goto(F.BASE + '/index.html'); await pg.wait_for_timeout(500)
            cdp = await ctx.new_cdp_session(pg); await cdp.send('Emulation.setCPUThrottlingRate', {'rate': frena})
            r = await pg.evaluate(MIDE, 0); print(json.dumps(dict(cpu_frenada=frena, ms_por_vez={k: round(v, 1) for k, v in r.items()}))); await ctx.close()
        await b.close()
asyncio.run(main())
