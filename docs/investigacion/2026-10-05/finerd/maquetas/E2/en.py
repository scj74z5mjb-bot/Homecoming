import os, asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
        pg=await (await b.new_context(viewport={'width':320,'height':844})).new_page(); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.clock.set_fixed_time('2026-10-05T15:00:00')
        await pg.goto('file://'+os.path.abspath('app/index.html')); await pg.wait_for_timeout(300)
        await pg.evaluate("loadDemo('base');S.lang='en';S.toured=true;S.tips={debts:1,progress:1,money:1};save();tab='today';render()")
        print(await pg.evaluate("document.getElementById('untilCard').innerText.replace(/\\n/g,' | ')"))
        for tb in ('today','debts','savings'):
            await pg.evaluate(f"tab='{tb}';render()"); print(tb, await pg.evaluate("document.documentElement.scrollWidth"), await pg.evaluate("/until_to|undefined/.test(document.getElementById('view').innerText)"))
        await pg.evaluate("tab='debts';render()"); await pg.click('.lsw .lrow'); await pg.wait_for_timeout(500)
        print('toque normal abre hoja:', await pg.evaluate("document.getElementById('sheet').className"))
        await b.close(); print('errs',errs)
asyncio.run(main())
