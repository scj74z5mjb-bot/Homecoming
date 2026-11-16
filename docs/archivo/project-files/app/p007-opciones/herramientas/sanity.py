import asyncio, sys
sys.path.insert(0, '/tmp/claude-0/sp-p007')
from base import *
from medir import TEXTO
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CH)
        ctx, pg, e = await abrir(b, COPIA, 'light')
        await pg.evaluate("([c,g])=>P007(c,g)", [{'d1':'var(--ring-4)','d2':'var(--ring-2)','d3':'var(--ring-1)'}, True])
        await ir(pg, 'debts'); await pg.evaluate("shTotal()"); await pg.wait_for_timeout(500)
        print('anillo puntos', await pg.evaluate("[...document.querySelectorAll('#sheet .ring-rows .row-btn')].map(r=>r.innerText.split('\\n')[0]+' '+r.querySelector('.ring-dot').style.background)"))
        print('anillo pedazos', await pg.evaluate("[...document.querySelectorAll('#sheet .ring-seg')].map(s=>s.getAttribute('stroke'))"))
        await pg.evaluate("closeSheet()"); await ir(pg, 'progress')
        print('tu lista', await pg.evaluate("[...document.querySelectorAll('.tl-row')].map(r=>r.querySelector('.tl-name').innerText+' '+r.style.getPropertyValue('--c'))"))
        # mutante: cambia un saldo en la copia; la comparación tiene que dar DISTINTAS
        await pg.evaluate("S.debts[0].balance+=1000")
        txc = await pg.evaluate(TEXTO); await ctx.close()
        ctx, pg, e2 = await abrir(b, ORIG, 'light'); txo = await pg.evaluate(TEXTO)
        print('mutante:', {k: 'iguales' if txc[k]==txo[k] else 'DISTINTAS' for k in txo}, e, e2)
        await b.close()
asyncio.run(main())
