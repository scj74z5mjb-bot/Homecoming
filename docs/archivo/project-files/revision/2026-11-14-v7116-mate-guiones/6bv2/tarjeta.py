import asyncio, json, sys
sys.path.insert(0, '<revisor>/v116/tree/pruebas/v7116')
import _c116 as C
from playwright.async_api import async_playwright
async def main():
    casos = json.load(open(sys.argv[1])); vers = [a.split('=', 1) for a in sys.argv[2:]]
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        for k, est in casos.items():
            for carpeta, et in vers:
                ctx, pg, errs = await C.abrir(b, est, reloj='2026-10-14T10:00:00-06:00', carpeta=carpeta, fijo=True)
                await C.ir(pg, 'debts')
                t = C.norm(await pg.evaluate("()=>{const c=document.getElementById('planCard');return c?c.innerText:''}"))
                print(k, et, '|', t[:400], '| err', errs[:1]); await ctx.close()
        await b.close()
asyncio.run(main())
