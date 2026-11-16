import asyncio, sys
sys.path.insert(0, '/tmp/claude-0/wn3/pruebas/v7114'); sys.path.insert(0, '/tmp/claude-0/wn3/pruebas/v7114/p006'); sys.path.insert(0, '.')
import k2a_snap as K
from _p006 import *  # noqa
from pantallas_n3 import estado
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        ctx, pg, errs = await abrir(nueva, estado('es', 20000, 20000, 20, [pago_mes('a1', 't', '2026-11-11', 15000, mes='2026-12')]), '2026-11-11')
        await ir(pg, 'debts'); await esperar(pg, 500)
        await pg.locator('#view #cuoGroup').click(); await esperar(pg, 500)
        t = await pg.evaluate("()=>[...document.querySelectorAll('#sheet #cuoList [data-id] small')].map(e=>e.innerText)")
        print(t)
        print(await K.n_de(pg, 'cuo_row', K.limpio_txt(t[0])))
        await ctx.close(); await b.close()
asyncio.run(main())
