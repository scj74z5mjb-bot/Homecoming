# cuolista.py · la hoja «Tus cuotas» (mes en que termina cada compra) antes y después de anotar lo que dice ¿Y si…? con ₡65,000 (caso A). Solo lee.
import asyncio, json, os, sys
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'repro.py'), encoding='utf8').read()
SRC = SRC[:SRC.index('async def main():')]
exec(compile(SRC, 'repro_head', 'exec'))
async def hoja_cuotas(pg):
    await tab(pg, 'debts'); await pg.click('#view [data-action=cuotas]'); await pg.wait_for_timeout(500)
    t = await hoja(pg); await cerrar(pg); return t
async def main():
    from playwright.async_api import async_playwright
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        ctx, pg, errs = await nueva(b, ESTADOS['A'], 'es')
        out['antes'] = await hoja_cuotas(pg)
        await extra_ui(pg, 'r', 40000); await extra_ui(pg, 't', 25000)
        out['despues'] = await hoja_cuotas(pg)
        await pg.click('#view [data-action=cuotas]'); await pg.wait_for_timeout(500)
        await pg.screenshot(path=os.path.join(SALIDA, 'capturas', 'A-es-tus-cuotas-tras-extra.png')); await cerrar(pg)
        out['errores'] = errs; await ctx.close(); await b.close()
    json.dump(out, open(os.path.join(SALIDA, 'cuolista-salida.json'), 'w'), ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))
asyncio.run(main())
