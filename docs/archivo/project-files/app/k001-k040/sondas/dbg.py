import asyncio, sys, json
sys.path.insert(0, '/tmp/claude-0/wbeta/pruebas/v7113')
import k001_quincena as K
from _k import abrir, async_playwright, CHROME
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for i in range(3):
            e = K.estado_k('es', [(300000, '2026-10-30', 'casa')])
            try:
                ctx, pg, errs = await abrir(b, 440, 956, e, 'light', 'es', reloj='2026-10-31T10:00:00-06:00')
                print(i, 'ok', errs[:2]); await ctx.close()
            except Exception as ex:
                print(i, 'fail', str(ex)[:200])
        await b.close()
asyncio.run(main())
