# F2: el recorrido (startTour) sigue encontrando lo que ilumina en Hoy y Deudas (390 × 844 y 320 × 568). Sin errores de consola.
import os, asyncio, json
from playwright.async_api import async_playwright
AQUI = os.path.dirname(os.path.abspath(__file__)); CHROME = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
APP = 'file://' + os.path.join(AQUI, 'app', 'index.html')
async def main():
    out = {}; errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for (W, H) in ((390, 844), (320, 568)):
            ctx = await b.new_context(viewport={'width': W, 'height': H}, locale='es-CR'); pg = await ctx.new_page()
            pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
            await pg.clock.set_fixed_time('2026-10-05T15:00:00'); await pg.goto(APP); await pg.wait_for_timeout(300)
            await pg.evaluate("loadDemo('base');S.lang='es';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};save();tab='today';render()"); await pg.wait_for_timeout(3600)
            for tab in ('today', 'debts'):
                await pg.evaluate("tab='%s';render();window.scrollTo(0,0)" % tab); await pg.wait_for_timeout(800)
                await pg.evaluate("startTour('%s',0)" % tab); await pg.wait_for_timeout(700)
                pasos = []
                for i in range(6):
                    r = await pg.evaluate("(()=>{const e=tourEl();if(!e)return null;const b=e.getBoundingClientRect(),n=document.querySelector('nav.tabs').getBoundingClientRect().top;return {id:e.id||e.className,top:Math.round(b.top),bottom:Math.round(b.bottom),nav:Math.round(n),iluminadoEntero:b.top>=0&&b.bottom<=n+1}})()")
                    if r is None: break
                    pasos.append(r)
                    if tourI_last := await pg.evaluate("tourI>=tourL.length-1"): break
                    await pg.evaluate("tourStep(1)"); await pg.wait_for_timeout(700)
                out[f'{tab} {W}x{H}'] = pasos
            await ctx.close()
        await b.close()
    for k, v in out.items(): print(k, json.dumps(v, ensure_ascii=False))
    print('errores de consola:', errs or 'ninguno')
asyncio.run(main())
