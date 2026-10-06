# Capturas de revisión: página larga sin la píldora «Más abajo» ni la barra fija encima (solo para mirar; no son las entregables)
import sys, os, asyncio
from playwright.async_api import async_playwright
CHROME=os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
TABS={'hoy':'today','deudas':'debts','plata':'savings'}
async def main():
    app='file://'+os.path.abspath('maq-E1/app/index.html'); out='maq-E1/revision'; os.makedirs(out,exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME); errs=[]
        for W in [int(x) for x in sys.argv[1].split(',')]:
          for tema in sys.argv[2].split(','):
            ctx=await b.new_context(viewport={'width':W,'height':844},device_scale_factor=1,locale='es-CR',color_scheme=tema)
            pg=await ctx.new_page()
            pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.clock.set_fixed_time('2026-10-05T15:00:00')
            await pg.goto(app); await pg.wait_for_timeout(400)
            await pg.evaluate("loadDemo('base');S.lang='es';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';save();applyTheme();tab='today';render()"%tema)
            for k in sys.argv[3].split(','):
                await pg.evaluate("tab='%s';render();window.scrollTo(0,0)"%TABS[k]); await pg.wait_for_timeout(2300)
                await pg.add_style_tag(content='.more-cue{display:none!important}nav,.tabs{position:static!important}')
                await pg.screenshot(path=f'{out}/{k}-{W}-{tema}.png',full_page=True)
            await ctx.close()
        await b.close(); print('errores:',errs or 'ninguno')
asyncio.run(main())
