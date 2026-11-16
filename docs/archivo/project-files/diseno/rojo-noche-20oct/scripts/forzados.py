# Busca los .warn reales: pone el pago del mes por debajo de los mínimos / de los intereses y recorre pestañas y la hoja «Ya pagué» con un pago imposible.
import asyncio,json,os
from playwright.async_api import async_playwright
import medir
HERE=os.path.dirname(os.path.abspath(__file__))
async def main():
    R={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=medir.CHROME)
        for op in ('hoy','a','b','c'):
            url='file://'+os.path.abspath(os.path.join(HERE,'..','copias',op,'index.html'))
            ctx=await b.new_context(viewport={'width':440,'height':956},color_scheme='dark',locale='es-CR')
            pg=await ctx.new_page();await pg.goto(url);await pg.wait_for_timeout(300)
            await medir.preparar(pg,'dark')
            tok=(await pg.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--red')")).strip()
            usos=[]
            for bud in (1,50000,200000):
                await pg.evaluate("closeSheet(true);S.budget=%d;save(true);render()"%bud)
                for tab in ('today','debts','savings','progress'):
                    await pg.evaluate("closeSheet(true);tab='%s';render()"%tab);await pg.wait_for_timeout(300)
                    for u in await pg.evaluate(medir.SCAN,tok):
                        if u['visible']: u['vista']=f'pago={bud} tab:{tab}';usos.append(u)
            # hoja Ya pagué con interés > pago, y Me cayó plata extra con monto de más
            await pg.evaluate("closeSheet(true);tab='debts';render();shPay('d1')");await pg.wait_for_timeout(300)
            await pg.evaluate("document.getElementById('pTotal').value='100';document.getElementById('pTotal').dispatchEvent(new Event('input',{bubbles:true}));(document.getElementById('pInt')||{}).value='50000';(document.getElementById('pInt')||document.body).dispatchEvent(new Event('input',{bubbles:true}))");await pg.wait_for_timeout(300)
            for u in await pg.evaluate(medir.SCAN,tok):
                if u['visible']: u['vista']='shPay pago imposible';usos.append(u)
            await pg.evaluate("closeSheet(true);shExtra()");await pg.wait_for_timeout(300)
            await pg.evaluate("document.getElementById('xAmt').value='99999999';document.getElementById('xAmt').dispatchEvent(new Event('input',{bubbles:true}))");await pg.wait_for_timeout(300)
            for u in await pg.evaluate(medir.SCAN,tok):
                if u['visible']: u['vista']='shExtra de más';usos.append(u)
            R[op]=usos;await ctx.close()
        await b.close()
    json.dump(R,open(os.path.join(HERE,'..','forzados.json'),'w'),indent=1,ensure_ascii=False)
    for op,us in R.items():
        seen={}
        for u in us: seen.setdefault((u['sel'],tuple(u['props']),u['bgBehind'],u['color'],u['background']),[]).append(u['vista'])
        print('==',op)
        for k,v in seen.items(): print(k,len(v),v[:3])
asyncio.run(main())
