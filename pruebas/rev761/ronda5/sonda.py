# Ronda 5: abre un estado completo de la app (campo "est" de una falla) y muestra las filas del mes, Hoy y Tu plan.
# Uso: CHROME=... APP=... ARCH=falla.json K=97 python3 sonda.py
import asyncio, os, sys, json, importlib.util
sys.argv = sys.argv[:1]; os.environ.setdefault('MODO', 'cero')
s = importlib.util.spec_from_file_location('ca', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'centimos_azar.py')); C = importlib.util.module_from_spec(s)
exec(compile(open(s.origin, encoding='utf8').read().replace('asyncio.run(main())', ''), s.origin, 'exec'), C.__dict__)
K = int(os.environ['K']); X = next(x for x in json.load(open(os.environ['ARCH'])) if x['k'] == K); st = X['est']
JS = """()=>{const mp=monthPayments();const R=plan();return {filas:mp.map(x=>({n:x.d.name,amount:x.amount,paid:!!x.paid,part:x.part,target:x.target})),suma:mp.reduce((a,x)=>a+x.amount+(x.part||0),0),budget:S.budget,meses:R.months,base:typeof f5Base==='function'?f5Base(S.debts,S.budget,S.method).map(d=>[d.name,d.balance]):null}}"""
async def main():
    base, key = C.servir(C.APP)
    async with C.async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.clock.install(time=C.HOY + 'T10:00:00-06:00'); await pg.goto(base + '/manifest.webmanifest')
        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [key, json.dumps(st)]); await pg.goto(base + '/index.html'); await pg.wait_for_timeout(450)
        o = await pg.evaluate(JS)
        await pg.click('#nav [data-tab=today]'); await pg.wait_for_timeout(250); o['hoy'] = await pg.evaluate(C.TXT, '#view')
        await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(300); o['tp'] = await pg.evaluate(C.TXT, '#planCard')
        if os.environ.get('MONTO'):
            await pg.click('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]'); await pg.wait_for_timeout(300)
            if await pg.query_selector('#wAmt'): await pg.fill('#wAmt', os.environ['MONTO']); await pg.wait_for_timeout(250); o['ysi'] = await pg.evaluate(C.TXT, '#wRes')
        o['errs'] = errs; print(json.dumps(o, ensure_ascii=False, indent=1)); await b.close()
asyncio.run(main())
