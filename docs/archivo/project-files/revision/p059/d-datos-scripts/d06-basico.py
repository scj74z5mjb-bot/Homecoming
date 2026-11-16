# d06 · el mismo pegado con punto final en «Lo básico» (shEss, #eEss): ¿cuánto queda guardado?
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _d import *
sys.path.insert(0, os.path.join(W, 'pruebas', 'v789'))
from _e789 import esperar
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        for s in ['₡350.000.', '350.000', 'CRC 350.000,00']:
            ctx, pg, errs = await nueva(est=est_base(on=False))
            await ctx.grant_permissions(['clipboard-read', 'clipboard-write'])
            await pg.evaluate("()=>shEss()"); await esperar(pg, 500)
            await pg.fill('#eEss', ''); await pg.click('#eEss')
            await pg.evaluate("(s)=>navigator.clipboard.writeText(s)", s); await pg.keyboard.press('Control+V'); await esperar(pg, 150)
            v = await pg.input_value('#eEss')
            await pg.click('#sheet [data-action=ess-save]'); await esperar(pg, 500)
            out(pegado=s, campo=v, numS=await pg.evaluate("(s)=>numS(s)", s), essentials_guardado=await pg.evaluate("()=>S.essentials"), errores=errs)
            await ctx.close()
        await b.close()
asyncio.run(main())
