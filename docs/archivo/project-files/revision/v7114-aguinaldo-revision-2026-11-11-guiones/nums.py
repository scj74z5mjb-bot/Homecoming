import asyncio, json, sys, os
src = open(os.path.join(os.path.dirname(__file__), 'dif6bn2.py')).read().split('async def main')[0]
exec(compile(src, 'dif6bn2', 'exec'))
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        base = servir(sys.argv[1]); ctx = await br.new_context(locale='es-CR', service_workers='block'); pg = await ctx.new_page()
        await pg.goto(base + '/index.html'); await pg.wait_for_timeout(600)
        print(await pg.evaluate("()=>['95624,45','95.624,45','95624.45','1527.80','2,069.90','127554,85'].map(s=>[s,numS(s)])"))
        await br.close()
asyncio.run(main())
