"""m5b · con los dibujos del carro de noche que llegan a los 7 s: ¿el carro aparece de golpe en media calle? Capturas a 6,8 / 7,2 / 7,6 s."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rv import *
from m5_bienvenida_noche import rutas, MIRA
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        ctx, pg, errs, BASE, KEY = await abrir1(b, 390, 844, 'dark', 'es', mov='no-preference', rutas=rutas('lento', 7000))
        await pg.goto(BASE + '/index.html', wait_until='domcontentloaded')
        t0 = asyncio.get_event_loop().time()
        for t in (6.8, 7.3, 7.8):
            while asyncio.get_event_loop().time() - t0 < t: await asyncio.sleep(0.05)
            m = await pg.evaluate(MIRA)
            pos = await pg.evaluate("()=>{const c=document.querySelector('.bz-noche .bz-espejo .bz-carro');if(!c)return null;const r=c.getBoundingClientRect();return [Math.round(r.left),Math.round(r.right),getComputedStyle(c).animationName]}")
            print(t, m['ok'], m['visN'][:1], pos)
            await pg.screenshot(path=f'{SHOTS}/m5b_{t}.png')
        await b.close()
asyncio.run(main())
