# Ronda 6: el estado de cazatest 5042 (paso 29) en Tu plan, con las cuentas de la fecha quieta paso a paso.
import asyncio, os, sys, json, importlib.util
sys.argv = sys.argv[:1]; os.environ.setdefault('MODO', 'cero')
s = importlib.util.spec_from_file_location('ca', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'centimos_azar.py')); C = importlib.util.module_from_spec(s)
exec(compile(open(s.origin, encoding='utf8').read().replace('asyncio.run(main())', ''), s.origin, 'exec'), C.__dict__)
o = json.load(open(os.environ['DBG']))[0]['diffs'][0]
S0 = o['S']; W = o['wizd']['debts']; HOYR = os.environ.get('HOYR', '2026-10-16')
st = {'lang': 'es', 'theme': 'light', 'cur': S0['cur'], 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 6000, 'hours': 173, 'essentials': 0, 'payday': 30, 'budget': o['wizd']['budget'], 'method': o['wizd']['method'],
      'planDone': True, 'debts': W, 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': S0['payments'], 'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}
JS = """()=>{const mp=monthPayments(),P=plan(),e=planEndQ(S.debts,S.budget,S.method,P,mp),g=goneSum(S.debts,S.budget),E=f5Base(S.debts,S.budget,S.method,g),me=monthEnd(S.debts,S.budget,S.method,undefined,E,g);
 return {filas:mp.map(x=>[x.d.name,x.amount,!!x.paid,x.part||0,!!x.clears]),g,E:E.map(d=>[d.name,d.balance]),fin:me&&me.bal,m:e.m,sh:e.sh,q:e.q,payoff:e.R&&e.R.payoff,meses:e.R&&e.R.months}}"""
async def main():
    base, key = C.servir(C.APP)
    async with C.async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.clock.install(time=HOYR + 'T10:00:00-06:00'); await pg.goto(base + '/manifest.webmanifest')
        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [key, json.dumps(st)]); await pg.goto(base + '/index.html'); await pg.wait_for_timeout(450)
        r = await pg.evaluate(JS)
        await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(300); r['tp'] = (await pg.evaluate(C.TXT, '#planCard'))[:700]
        st5 = await pg.evaluate(C.JS_PASO, 5); await pg.wait_for_timeout(300)
        r['paso5'] = await pg.evaluate("()=>{const c=document.querySelectorAll('.wz-top .wz-stat')[1];return c?c.innerText.replace(/\\s+/g,' '):null}")
        r['errs'] = errs; print(json.dumps(r, ensure_ascii=False, indent=0)); await b.close()
asyncio.run(main())
