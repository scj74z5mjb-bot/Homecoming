# O3 (9 oct) · capturas a 390, de día, de lo que se arregló (JPG calidad 80) en imagenes/o3-*.jpg. «antes» sale de la maqueta N (que trae lo mismo que v7.57 en estos puntos).
import sys, os, asyncio
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o_comun import *
from PIL import Image
import io
OUT = os.environ.get('OUT') or '/home/user/Homecoming/docs/investigacion/2026-10-05/finerd/imagenes'
def jpg(png, dest, y0=None, y1=None):
    im = Image.open(io.BytesIO(png) if isinstance(png, bytes) else png).convert('RGB')
    if y0 is not None: im = im.crop((0, int(y0 * 2), im.width, int(y1 * 2)))
    im.save(f'{OUT}/{dest}.jpg', quality=80, optimize=True); print(dest, im.width, im.height)
async def main(b):
    for m, suf in (('N', '-antes'), ('O', '')):
        ctx, pg = await abrir(b, m, 390, 844, 'light', pildora=False)
        await pg.add_style_tag(content='nav.tabs,#moreCue{display:none!important}')
        # lista de deudas (al ancho de 320 se nota más; se muestra a 320 y a 390 en una sola hoja de contacto)
        for W in (320, 390):
            c2, p2 = await abrir(b, m, W, 844, 'light', pildora=False)
            await p2.add_style_tag(content='nav.tabs,#moreCue{display:none!important}')
            await p2.evaluate("loadDemo('house');S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};save();dList=true;tab='debts';render()"); await p2.wait_for_timeout(900)
            y = await p2.evaluate("document.querySelector('.e3-deudas').getBoundingClientRect().top+scrollY-6"); h = await p2.evaluate("document.querySelector('.e3-deudas .lst').getBoundingClientRect().bottom+scrollY+6")
            png = await p2.screenshot(full_page=True); jpg(png, f'o3-lista-{W}{suf}', y, h); await c2.close()
        # botones de orden (inglés a 414, donde antes quedaban distintos) y español a 390
        for W, lang in ((414, 'en'), (320, 'es')):
            c2, p2 = await abrir(b, m, W, 844, 'light', lang=lang, pildora=False)
            await p2.add_style_tag(content='nav.tabs,#moreCue{display:none!important}')
            await p2.evaluate("tab='debts';render()"); await p2.wait_for_timeout(900)
            await p2.evaluate("document.querySelector('.chips.order').scrollIntoView({block:'center'})"); await p2.wait_for_timeout(300)
            y = await p2.evaluate("document.querySelector('.chips.order').getBoundingClientRect().top+scrollY-34"); h = await p2.evaluate("document.querySelector('.chips.order').getBoundingClientRect().bottom+scrollY+20")
            png = await p2.screenshot(full_page=True); jpg(png, f'o3-orden-{W}-{lang}{suf}', y, h); await c2.close()
        # historial de una deuda: «Pagos anotados»
        await pg.evaluate("tab='debts';render();shHist(S.debts[0].id)"); await pg.wait_for_timeout(900)
        png = await pg.locator('#sheet').first.screenshot(); jpg(png, f'o3-pagos-anotados{suf}')
        await pg.evaluate("closeSheet(true)")
        # recorrido de Deudas, paso 1: el monto de «Tu plan» (antes con raya)
        await pg.evaluate("S.tips={};save();tab='debts';render();startTour('debts',0)"); await pg.wait_for_timeout(2200)
        png = await pg.screenshot(); jpg(png, f'o3-recorrido-tu-plan{suf}')
        await pg.evaluate("endTour(true)"); await pg.wait_for_timeout(500); await pg.evaluate("S.tips={debts:1,progress:1,money:1};save()")
        await pg.evaluate("closeSheet(true)")
        if m == 'O':
            # ¿Y si…? (el que se caía), con y sin menos-texto no aplica: la maqueta siempre lo trae
            await pg.evaluate("tab='debts';render();shWhatIf('raise')"); await pg.wait_for_timeout(500)
            await pg.evaluate("(()=>{const i=document.getElementById('wAmt');i.value='10';i.dispatchEvent(new Event('input',{bubbles:true}))})()"); await pg.wait_for_timeout(500)
            png = await pg.locator('#sheet').first.screenshot(); jpg(png, 'o3-y-si')
            await pg.evaluate("closeSheet(true)")
        # Agregué / Usé
        for k in (('add', 'use') if m == 'O' else ('add',)):
            await pg.evaluate(f"shFund('{k}')"); await pg.wait_for_timeout(700)
            png = await pg.locator('#sheet').first.screenshot(); jpg(png, f'o3-ahorro-{k}{suf}'); await pg.evaluate("closeSheet(true)")
        # Gastos del año: lista y hoja
        await pg.evaluate("tab='savings';render()"); await pg.wait_for_timeout(1500)
        y = await pg.evaluate("document.querySelector('#yearlyCard').getBoundingClientRect().top+scrollY-8"); h = await pg.evaluate("document.querySelector('#yearlyCard').getBoundingClientRect().bottom+scrollY+8")
        png = await pg.screenshot(full_page=True); jpg(png, f'o3-gastos-anio{suf}', y, h)
        await pg.evaluate("shYearlyView(S.yearly[0].id)"); await pg.wait_for_timeout(700)
        png = await pg.locator('#sheet').first.screenshot(); jpg(png, f'o3-gasto-hoja{suf}'); await pg.evaluate("closeSheet(true)")
        print(m, sorted(set(pg.errs))[:2]); await ctx.close()
asyncio.run(con_navegador(main))
