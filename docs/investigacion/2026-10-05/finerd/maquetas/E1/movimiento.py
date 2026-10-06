import os, asyncio, json
from playwright.async_api import async_playwright
CHROME='/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
async def main():
    app='file://'+os.path.abspath('maq-E1/app/index.html'); out={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        for rm in ['no-preference','reduce']:
            ctx=await b.new_context(viewport={'width':390,'height':844},reduced_motion=rm); pg=await ctx.new_page()
            await pg.clock.set_fixed_time('2026-10-05T15:00:00'); await pg.goto(app); await pg.wait_for_timeout(400)
            await pg.evaluate("loadDemo('base');S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};save();tab='today';render()")
            await pg.wait_for_timeout(300)
            out[rm]=await pg.evaluate("tab='debts';render();[...document.querySelectorAll('#view>.card')].map(e=>{const s=getComputedStyle(e);return s.animationName+' '+s.animationDuration+' '+s.animationDelay})")
            await ctx.close()
        await b.close()
    print(json.dumps(out,indent=1))
asyncio.run(main())
