# Ronda 2: el caso 34 de quitadas_azar.py (semilla 2). ¿Y si…? dice «Pagás ₡-2,669 menos de intereses». Se mira en una app dada,
# con y sin la deuda quitada: Tu plan («Lo de más va a»), ¿Y si…? con ₡15,000 y la deuda que sugiere «Me cayó plata extra».
# Uso: CHROME=... APP=/ruta/index.html python3 caso34.py
import asyncio, os, sys, json, re, importlib.util
from playwright.async_api import async_playwright
def carga(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(os.path.dirname(os.path.abspath(__file__)), n + '.py')); m = importlib.util.module_from_spec(s)
    src = open(s.origin, encoding='utf8').read().replace('asyncio.run(main())', ''); exec(compile(src, s.origin, 'exec'), m.__dict__); return m
F = carga('flujos'); d = F.deuda
V = d('d0', 'Tarjeta Roja', 'card', 535000, 54000, 24); A = d('d1', 'Banco Azul', 'loan', 400000, 12000, 18); M_ = d('d2', 'Moto Verde', 'card', 403980.0, 25000, 24)
pm = dict(id='p2', debt='d2', date='2026-10-05', total=105000, interest=9980.0, ins=0, extra=False)
q = [dict(id='g00', debt='q0', name='Quitada 1', date='2026-10-04', total=5000, interest=0, ins=0, extra=False), dict(id='g01', debt='q0', name='Quitada 1', date='2026-10-08', total=250000, interest=0, ins=0, extra=False)]
LEE = """async()=>{const r={};const tp=document.querySelector('#planCard');r.tuplan=tp?tp.innerText.replace(/\\s+/g,' ').trim():'';
  const m=r.tuplan.match(/Lo de más va a ([^.]+)\\./);r.va=m?m[1]:null;
  try{shExtra();const s=document.querySelector('#xDebt');r.sug=s?s.options[s.selectedIndex].text:null;closeSheet(true);}catch(e){r.sug='error '+e;}
  return r}"""
async def uno(b, nombre, pays):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.clock.install(time='2026-10-14T10:00:00-06:00'); await pg.goto(F.BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [F.KEY, json.dumps(F.estado([V, A, M_], pays, 241000))]); await pg.goto(F.BASE + '/index.html'); await pg.wait_for_timeout(450)
    await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(250)
    r = await pg.evaluate(LEE)
    await pg.click('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]'); await pg.wait_for_timeout(300); await pg.fill('#wAmt', '15000'); await pg.wait_for_timeout(250)
    r['ysi'] = await pg.evaluate("()=>document.querySelector('#wRes').innerText.replace(/\\s+/g,' ').trim()")
    print(json.dumps(dict(caso=nombre, va=r['va'], sug=r['sug'], ysi=r['ysi'][:200], errs=errs), ensure_ascii=False)); await ctx.close()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        await uno(b, 'caso 34 (con la quitada)', q + [pm]); await uno(b, 'caso 34 sin la quitada', [pm]); await uno(b, 'caso 34 sin pagos este mes (Moto Verde ₡499,000)', [])
        await b.close()
asyncio.run(main())
