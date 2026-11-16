# Ronda 6 (16 oct): abre un estado armado a mano (JSON con debts, payments, budget, method) y muestra las filas, Hoy, Tu plan, ¿Y si…? (MONTO), el paso 5 y la deuda que marca «Me cayó plata extra».
# Uso: CHROME=... APP=.../index.html EST=estado.json MONTO=10000 python3 sonda6.py
import asyncio, os, sys, json, importlib.util
sys.argv = sys.argv[:1]; os.environ.setdefault('MODO', 'cero')
s = importlib.util.spec_from_file_location('ca', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'centimos_azar.py')); C = importlib.util.module_from_spec(s)
exec(compile(open(s.origin, encoding='utf8').read().replace('asyncio.run(main())', ''), s.origin, 'exec'), C.__dict__)
E = json.load(open(os.environ['EST']))
st = {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000, 'payday': 30, 'budget': E['budget'], 'method': E['method'],
      'planDone': True, 'debts': E['debts'], 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': E['payments'], 'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}
JS = """()=>{const mp=monthPayments();const R=plan();return {filas:mp.map(x=>({n:x.d.name,amount:x.amount,paid:!!x.paid,part:x.part,target:x.target})),suma:mp.reduce((a,x)=>a+x.amount+(x.part||0),0),budget:S.budget,meses:R.months,
  hoy:S.debts.map(d=>[d.name,d.balance]),f5:typeof f5Base==='function'?f5Base(S.debts,S.budget,S.method).map(d=>[d.name,d.balance,d.xc]):null,wiOrder:typeof wiOrder==='function'?wiOrder().map(i=>S.debts[i].name):null,meta:(targetDebt()||{}).name}}"""
async def main():
    base, key = C.servir(C.APP)
    async with C.async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.clock.install(time=C.HOY + 'T10:00:00-06:00'); await pg.goto(base + '/manifest.webmanifest')
        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [key, json.dumps(st)]); await pg.goto(base + '/index.html'); await pg.wait_for_timeout(450)
        o = await pg.evaluate(JS)
        await pg.click('#nav [data-tab=today]'); await pg.wait_for_timeout(250); o['Hoy'] = (await pg.evaluate(C.TXT, '#view'))[:400]
        bx = await pg.query_selector('#view [data-action=extra]')
        if bx:
            await bx.click(); await pg.wait_for_timeout(250)
            o['extra_marca'] = await pg.evaluate("()=>{const s=document.querySelector('#xDebt');return s&&s.selectedOptions[0]?s.selectedOptions[0].textContent.trim():null}"); await pg.evaluate("()=>closeSheet(true)")
        await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(300); o['tp'] = await pg.evaluate(C.TXT, '#planCard')
        if os.environ.get('MONTO'):
            await pg.click('#planCard [data-action=whatif]'); await pg.wait_for_timeout(300)
            if await pg.query_selector('#wAmt'): await pg.fill('#wAmt', os.environ['MONTO']); await pg.wait_for_timeout(250); o['ysi'] = await pg.evaluate(C.TXT, '#wRes')
        await pg.evaluate("()=>closeSheet(true)")
        st5 = await pg.evaluate(C.JS_PASO, 5); await pg.wait_for_timeout(300)
        o['paso5'] = await pg.evaluate("()=>{const q=s=>{const e=document.querySelector(s);return e?e.textContent.replace(/\\s+/g,' ').trim():null};return {start:q('.wz-starts .wz-v'),zero:q('.wz-zero')}}")
        o['errs'] = errs; print(json.dumps(o, ensure_ascii=False, indent=1)); await b.close()
asyncio.run(main())
