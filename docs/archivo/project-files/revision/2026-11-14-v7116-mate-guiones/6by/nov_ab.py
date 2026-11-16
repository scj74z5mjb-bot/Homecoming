import asyncio, json, os, h
from playwright.async_api import async_playwright
async def main():
    st = json.load(open('est_more0_AB_cap1000.json'))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for a, c in (('v116', h.APP116), ('v115', h.APP115)):
            for dia in ('2026-10-14', '2026-11-03'):
                ctx, pg = await h.abrir(b, c, st, dia)
                n = await pg.evaluate(h.NUMS)
                print(a, dia, 'm', n['m'], 'more', n['more'], 'saldo', n['saldo'], 'F', n['F'] and n['F']['bal'], pg.errs)
                await ctx.close()
        await b.close()
asyncio.run(main())
