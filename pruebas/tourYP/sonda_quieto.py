# sonda: ¿por qué «final» de tourtest no ve quieto el paso 3 de Deudas? (no es una prueba)
import asyncio, json, os, re, sys
sys.path.insert(0, sys.argv[1])
src = open(os.path.join(sys.argv[1], 'tourtest.py'), encoding='utf-8').read()
QUIETO = re.search(r'QUIETO="""(.*?)"""', src, re.S).group(1)
HOY = re.search(r"^HOY=(.*)$", src, re.M).group(1)
from playwright.async_api import async_playwright
APP = 'file://' + os.path.abspath(os.path.join(sys.argv[1], '..', 'app', 'index.html'))
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for W, H in ((390, 844),):
            ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True, locale='es-CR', timezone_id='America/Costa_Rica', color_scheme='light')
            pg = await ctx.new_page()
            await pg.clock.set_fixed_time(eval(HOY)); await pg.goto(APP); await pg.wait_for_timeout(400)
            await pg.evaluate("loadDemo('base');S.onboarded=true;S.toured=true;S.tips={today:1};save();tab='today';render()"); await pg.wait_for_timeout(400)
            await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(2200)
            print('n', await pg.evaluate('tourL.length'))
            for k in range(2):
                await pg.click('#tourNext'); await pg.wait_for_timeout(700)
                t0 = await pg.evaluate('performance.now()')
                an = await pg.evaluate("()=>document.getAnimations().filter(a=>a.playState==='running'||a.pending).map(a=>({el:(a.effect.target.className||a.effect.target.tagName)+'',fin:Math.round(a.effect.getComputedTiming().endTime-(a.currentTime||0)),it:a.effect.getComputedTiming().iterations}))")
                print('paso', await pg.evaluate('tourI') + 1, 'animaciones corriendo a los 700 ms:', json.dumps(an, ensure_ascii=False))
                try:
                    await pg.wait_for_function(QUIETO, polling='raf', timeout=6000); ok = True
                except Exception:
                    ok = False
                t1 = await pg.evaluate('performance.now()')
                print('  quieto', ok, 'después de', round(t1 - t0), 'ms más')
                await pg.evaluate('window.__quieto=null')
            await ctx.close()
        await b.close()
asyncio.run(main())
