"""Revisión · 6bn.7 entre pantallas: el monto de «A {deuda}» de la hoja del aguinaldo contra ¿Y si…? «Pongo un pago extra».
Con ese monto, ¿Y si…? tiene que decir que la deuda queda pagada; con ₡1 menos, no. Uso: python3 r9ysi.py <app>"""
import sys, json, asyncio, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r9base import *
g = {'__file__': os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r9casos.py')}
exec(open(g['__file__']).read().split('async def main')[0], g)
TXT = "(sel)=>{const e=document.querySelector(sel);return e?e.innerText.replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim():null}"
async def main():
    base = servir(sys.argv[1])
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        pg, errs = await nueva(br)
        for cid, est in g['CASOS']:
            await cargar(pg, base, '2026-12-05', est)
            ap = await pg.evaluate("()=>{const a=aguiParts();return a&&{toDebt:a.toDebt,tg:a.tg?a.tg.name:null}}")
            if not ap or not ap['tg'] or ap['toDebt'] <= 0: continue
            await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}")
            await pg.evaluate("()=>{shWhatIf('extra')}"); await pg.wait_for_timeout(150)
            r = {'id': cid, 'A_deuda': ap}
            for d in (-1, 0):
                v = ap['toDebt'] + d
                await pg.evaluate("(v)=>{const i=document.getElementById('wAmt');i.value=String(v);i.dispatchEvent(new Event('input',{bubbles:true}))}", v)
                await pg.wait_for_timeout(120)
                r[str(v)] = await pg.evaluate(TXT, '#wRes')
            print(json.dumps(r, ensure_ascii=False), flush=True)
        await br.close()
asyncio.run(main())
