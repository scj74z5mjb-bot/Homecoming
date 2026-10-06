# Capturas extra de Deudas en F2: carrusel corrido al 2.º sobre (scrollLeft) y «Ver todas en lista» (con un clic real en la fila; después otro clic vuelve a los sobres).
# python3 capturas-extra.py [salida]  → deudas-sobre2-{ancho}-{dia|noche}.png y deudas-lista-{ancho}-{dia|noche}.png (390, 360, 320 a 844 de alto; 375 a 667)
import sys, os, asyncio
from playwright.async_api import async_playwright
AQUI = os.path.dirname(os.path.abspath(__file__))
CHROME = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
SALIDA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, 'capturas')
APP = 'file://' + os.path.join(AQUI, 'app', 'index.html')
async def main():
    os.makedirs(SALIDA, exist_ok=True); errs = []; info = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for (W, H) in ((390, 844), (360, 844), (320, 844), (375, 667)):
            for tema in ('light', 'dark'):
                ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, locale='es-CR', color_scheme=tema)
                pg = await ctx.new_page()
                pg.on('pageerror', lambda e: errs.append(f'{W}/{tema}: {e}')); pg.on('console', lambda m: errs.append(f'{W}/{tema}: {m.text}') if m.type == 'error' else None)
                await pg.clock.set_fixed_time('2026-10-05T15:00:00'); await pg.goto(APP); await pg.wait_for_timeout(400)
                await pg.evaluate("loadDemo('base');S.lang='es';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';save();applyTheme();tab='debts';render();window.scrollTo(0,0)" % tema)
                await pg.wait_for_timeout(3600)  # que se vaya el aviso «Logro nuevo» (es de la app) antes de sacar la foto
                n = f'{W}-{"dia" if tema == "light" else "noche"}'
                # 1) carrusel corrido al segundo sobre: scrollLeft = donde queda alineado (snap) el segundo
                await pg.evaluate("(()=>{const c=document.getElementById('f2Car'),s=c.children[1];c.scrollLeft=s.offsetLeft-20})()")
                await pg.wait_for_timeout(500)
                est = await pg.evaluate("({i:[...document.querySelectorAll('#f2Dots i')].findIndex(d=>d.classList.contains('on')),cuenta:document.getElementById('f2Count').textContent,sl:document.getElementById('f2Car').scrollLeft,sw:document.documentElement.scrollWidth,W:innerWidth})")
                info.append((n, 'sobre2', est))
                await pg.screenshot(path=f'{SALIDA}/deudas-sobre2-{n}.png')
                # 2) al tercero (y que el último se alinee)
                await pg.evaluate("(()=>{const c=document.getElementById('f2Car');c.scrollLeft=c.scrollWidth})()"); await pg.wait_for_timeout(400)
                est3 = await pg.evaluate("({i:[...document.querySelectorAll('#f2Dots i')].findIndex(d=>d.classList.contains('on')),cuenta:document.getElementById('f2Count').textContent})")
                info.append((n, 'sobre3', est3))
                await pg.screenshot(path=f'{SALIDA}/deudas-sobre3-{n}.png')
                # 3) «Ver todas en lista»: clic real en la fila
                await pg.evaluate("window.scrollTo(0,0)")
                await pg.click('#f2Tog'); await pg.wait_for_timeout(600)
                lst = await pg.evaluate("({filas:document.querySelectorAll('.f2-lrow').length,sobres:document.querySelectorAll('.f2-sobre').length,tog:document.getElementById('f2Tog').textContent.trim(),sw:document.documentElement.scrollWidth,W:innerWidth,foco:document.activeElement&&document.activeElement.id})")
                info.append((n, 'lista', lst))
                await pg.screenshot(path=f'{SALIDA}/deudas-lista-{n}.png')
                # 4) y vuelve
                await pg.click('#f2Tog'); await pg.wait_for_timeout(600)
                vuelve = await pg.evaluate("({filas:document.querySelectorAll('.f2-lrow').length,sobres:document.querySelectorAll('.f2-sobre').length,tog:document.getElementById('f2Tog').textContent.trim()})")
                info.append((n, 'vuelve', vuelve))
                await ctx.close()
        await b.close()
    for i in info: print(i)
    print('errores:', errs if errs else 'ninguno')
asyncio.run(main())
