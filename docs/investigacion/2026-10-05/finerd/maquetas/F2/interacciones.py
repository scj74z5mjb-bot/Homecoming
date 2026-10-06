# Interacciones de F2 con clic real (Chromium, 390 × 844): el sobre abre la hoja de su deuda, «Ya pagué» del sobre abre la hoja de pago de ESA deuda,
# «Ver deuda por deuda» abre el anillo, la cajita «Horas a casa» lleva a Progreso, el clic en «Ver todas en lista» cambia y vuelve, y movimiento reducido no anima.
import os, asyncio, json
from playwright.async_api import async_playwright
AQUI = os.path.dirname(os.path.abspath(__file__)); CHROME = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
APP = 'file://' + os.path.join(AQUI, 'app', 'index.html')
INI = "loadDemo('base');S.lang='es';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='light';save();applyTheme();tab='%s';render();window.scrollTo(0,0)"
async def main():
    r = {}; errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        async def nuevo(tab, **kw):
            ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=1, locale='es-CR', **kw); pg = await ctx.new_page()
            pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
            await pg.clock.set_fixed_time('2026-10-05T15:00:00'); await pg.goto(APP); await pg.wait_for_timeout(300); await pg.evaluate(INI % tab); await pg.wait_for_timeout(3600); return ctx, pg
        sheet = "(()=>{const s=document.getElementById('sheet');return s&&s.classList.contains('open')?(s.querySelector('h3')||{}).textContent||'(sin título)':null})()"
        ctx, pg = await nuevo('debts')
        await pg.click('.f2-sobre:nth-child(2) .f2-top'); await pg.wait_for_timeout(500); r['clic en el 2.º sobre abre la hoja de esa deuda'] = await pg.evaluate("[document.getElementById('sheet').textContent.includes('Préstamo Popular'),document.getElementById('sheet').className]")
        await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(400)
        await pg.click('.f2-sobre:nth-child(1) .btn'); await pg.wait_for_timeout(500); r['«Ya pagué» del 1.er sobre abre el pago de Tarjeta BAC por ₡140,000'] = await pg.evaluate("[document.getElementById('sheet').textContent.includes('Tarjeta BAC'),document.getElementById('sheet').textContent.includes('140,000')]")
        await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(400)
        await pg.click('#totalCard .door'); await pg.wait_for_timeout(600); r['«Ver deuda por deuda» abre el anillo'] = await pg.evaluate("[document.getElementById('sheet').textContent.length>50,!!document.querySelector('#sheet .ring')]")
        await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(400)
        # teclado: el carrusel se alcanza con Tab y se mueve con las flechas
        await pg.focus('#f2Car'); await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(700); r['teclado: flecha derecha mueve el carrusel (scrollLeft>0)'] = await pg.evaluate("document.getElementById('f2Car').scrollLeft>0")
        await ctx.close()
        ctx, pg = await nuevo('today')
        await pg.click('#homeCard .door'); await pg.wait_for_timeout(600); r['cajita «Horas a casa» lleva a Progreso'] = await pg.evaluate("tab")
        await ctx.close()
        ctx, pg = await nuevo('today')
        await pg.click('#untilCard .door'); await pg.wait_for_timeout(600); r['cajita «Hasta que te paguen» abre el recibo'] = await pg.evaluate("document.getElementById('sheet').textContent.includes('24')")
        await ctx.close()
        # movimiento reducido: ni la entrada de las tarjetas ni el carrusel animan
        ctx, pg = await nuevo('today', reduced_motion='reduce'); await pg.evaluate("tab='debts';render()"); await pg.wait_for_timeout(300)
        r['movimiento reducido: animación de .f2-deudas'] = await pg.evaluate("getComputedStyle(document.querySelector('.f2-deudas')).animationName"); await ctx.close()
        ctx, pg = await nuevo('today'); await pg.evaluate("tab='debts';render()"); await pg.wait_for_timeout(100)
        r['sin reducir movimiento: animación de .f2-deudas'] = await pg.evaluate("getComputedStyle(document.querySelector('.f2-deudas')).animationName"); await ctx.close()
        # inglés: textos
        ctx, pg = await nuevo('debts'); await pg.evaluate("S.lang='en';save();render()"); await pg.wait_for_timeout(300)
        r['inglés Deudas'] = await pg.evaluate("[document.querySelector('.f2-sobre .f2-sub').textContent,document.querySelector('.f2-count').textContent,document.getElementById('f2Tog').textContent.trim()]")
        await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(300)
        r['inglés Hoy'] = await pg.evaluate("[document.querySelector('.f2-hours .eyebrow').textContent,document.querySelector('.f2-hours .sub').textContent,document.querySelector('#untilCard .sub').textContent]")
        await ctx.close(); await b.close()
    for k, v in r.items(): print(k, '→', json.dumps(v, ensure_ascii=False))
    print('errores de consola:', errs or 'ninguno')
asyncio.run(main())
