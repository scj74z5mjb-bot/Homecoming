import asyncio, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import *
from casos import D, hoja_int
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        ctx, pg, errs = await abrir(b)
        async def caso(tag, st, js=None, lang='es'):
            await pg.evaluate("(o)=>__set(o)", st)
            if js: await pg.evaluate(js)
            await pg.evaluate("(l)=>{S.lang=l}", lang)
            row, txt = await hoja_int(pg); V = await pg.evaluate("()=>minVsPlan()")
            print(tag, lang, '|', row, '|', V, '\n   ', txt[:420])
        # A2 (es y en)
        st4 = {'debts': [D('c', 'Cuotas tele', 'cuotas', 120000, 30000), D('t', 'Tarjeta', 'card', 200000, 20000, 36)], 'budget': 60000, 'method': 'snowball',
               'payments': [{'id': 'p1', 'debt': 'c', 'date': '2026-09-10', 'total': 30000, 'interest': 0, 'ins': 0}, {'id': 'p2', 'debt': 'c', 'date': '2026-10-10', 'total': 30000, 'interest': 0, 'ins': 0},
                            {'id': 'p3', 'debt': 't', 'date': '2026-10-20', 'total': 50000, 'interest': 0, 'ins': 0, 'extra': True}]}
        await caso('A2', st4); await caso('A2', st4, lang='en')
        await caso('A2 sin pagos', dict(st4, payments=[]))
        # B2: solo cuotas, 0 %, plan termina este mes con una al 0 % que tarda con el mínimo
        await caso('B2 cuotas', {'debts': [D('c', 'Cuotas tele', 'cuotas', 180000, 30000), D('c2', 'Cuotas cel', 'cuotas', 60000, 20000)], 'budget': 80000, 'method': 'snowball', 'payments': []})
        await caso('B2 termina este mes', {'debts': [D('t', 'Tarjeta', 'card', 8000, 10000, 36), D('a', 'Préstamo mamá', 'loan', 20000, 5000, 0)], 'budget': 60000, 'method': 'snowball', 'payments': []})
        # B2 con el interés de este mes ya pagado y lo que queda al 0 %
        await caso('B2 lo que queda al 0%', {'debts': [D('t', 'Tarjeta', 'card', 8000, 10000, 36), D('a', 'Préstamo mamá', 'loan', 200000, 5000, 0)], 'budget': 15000, 'method': 'snowball', 'payments': []},
                   "()=>{const x=__part('t');__pay('t',x.amount,'2026-11-03','reg')}")
        # B3
        st = {'debts': [D('t', 'Tarjeta', 'card', 300000, 20000, 36)], 'budget': 30000, 'method': 'snowball', 'payments': [
            {'id': 'a1', 'debt': 't', 'date': '2026-08-10', 'total': 1000.5, 'interest': 10.5, 'ins': 0}, {'id': 'a2', 'debt': 't', 'date': '2026-09-10', 'total': 1000.5, 'interest': 10.5, 'ins': 0},
            {'id': 'a3', 'debt': 't', 'date': '2026-10-10', 'total': 1000.5, 'interest': 10.5, 'ins': 0}]}
        await pg.evaluate("(o)=>__set(o)", st); row, txt = await hoja_int(pg)
        await pg.evaluate("()=>{save();shPays()}"); await pg.wait_for_timeout(300)
        tp = await pg.evaluate("()=>document.getElementById('sheetBody').innerText.replace(/\\s+/g,' ')")
        print('B3 hoja año:', txt[:40], '| historial:', re.findall(r'Intereses[^₡]*₡[\d,]+', tp))
        print('errs', errs[:3]); await b.close()
asyncio.run(main())
