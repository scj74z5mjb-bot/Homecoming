# Mide en la maqueta O (solo lectura) la cuenta de «Por semana» con el ejemplo base y saca capturas de prueba.
import os, asyncio, json, sys
from playwright.async_api import async_playwright
SP = os.environ['SP']; CHROME = os.environ['CHROME']
RUTA = 'file://' + SP + '/maq-O/app/index.html'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for demo in ('base', 'tight'):
            ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, locale='es-CR', color_scheme='light')
            pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.clock.set_fixed_time('2026-10-05T15:00:00')
            await pg.goto(RUTA); await pg.wait_for_timeout(400)
            await pg.evaluate("loadDemo('%s');S.lang='es';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='light';save();applyTheme();tab='savings';render()" % demo)
            await pg.wait_for_timeout(1500)
            r = await pg.evaluate("""()=>{const f=freeCash(),pd=paydays();return {free:f,cycleDays:pd.days,last:localISO(pd.last),next:localISO(pd.next),daysToPay:daysToPay(),week:weekAmount(),payday:S.payday,cur:S.cur,
              weekIfDaysToPay:Math.floor(7*Math.floor(f/daysToPay())/1000)*1000, div30:Math.floor(7*Math.floor(f/30)/1000)*1000, exact:f/pd.days*7}}""")
            print(demo, json.dumps(r), errs)
            await pg.screenshot(path=f'{SP}/preguntas-O/tmp/{demo}-plata.png', full_page=True)
            await ctx.close()
        await b.close()
asyncio.run(main())
