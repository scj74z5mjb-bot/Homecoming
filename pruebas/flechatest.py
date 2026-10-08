# La flecha de la etiqueta del recorrido («Esto pagás / al mes», forma D, spec 6l J) va pegada a la burbuja, sin rendija.
# Wilmer (8 oct, iPhone): «Está separado y se nota de lejos y cerca». La burbuja es redonda (border-radius 999px = media altura) y la flecha
# de 6 px apoyaba su base justo en el borde: arriba y abajo de la base la curva ya se abrió (~0,8 px) y queda una rendija que se ve.
# Mide, para cada flecha (al lado del número y debajo, a 320), cuánto entra la base de la flecha en la burbuja comparado con lo que se abre la curva
# en las puntas de la base: la base tiene que quedar al menos 0,5 px adentro de la curva. Falla con la versión anterior (base en 0, curva en 0,83).
import asyncio, json, os, sys, math
from playwright.async_api import async_playwright
APP = 'file://' + os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'app', 'index.html'))
CHROME = os.environ.get('CHROME') or None
MIDE = """(()=>{const tg=document.querySelector('#planCard .tour-tag');if(!tg)return null;const g=tg.getBoundingClientRect(),st=getComputedStyle(tg),b=getComputedStyle(tg,'::before');
  return {below:tg.classList.contains('tag-below'),h:g.height,w:g.width,rad:parseFloat(st.borderTopLeftRadius),left:parseFloat(b.left),top:parseFloat(b.top),mt:parseFloat(b.marginTop),
    bw:parseFloat(b.borderTopWidth)||parseFloat(b.borderBottomWidth),bwr:parseFloat(b.borderRightWidth),bwb:parseFloat(b.borderBottomWidth)}})()"""
def dentro(m):
    r = min(m['rad'], m['h'] / 2, m['w'] / 2)
    if not m['below']:
        mitad = m['bw']  # media altura de la flecha (6)
        abre = r - math.sqrt(max(r * r - mitad * mitad, 0))
        base = m['left'] + m['bwr']  # x de la base de la flecha, desde el borde izquierdo de la burbuja
    else:
        x0, x1 = m['left'], m['left'] + 2 * m['bw']
        abre = max(r - math.sqrt(max(r * r - (r - x) ** 2, 0)) if x < r else 0 for x in (x0, x1))
        base = m['top'] + m['bwb']
    return round(base, 2), round(abre, 2), base >= abre + 0.5
async def main():
    R = {}; ok = True
    async with async_playwright() as p:
        for eng in ('chromium', 'webkit'):
            b = await (p.chromium.launch(executable_path=CHROME) if eng == 'chromium' else p.webkit.launch())
            for W in (320, 390):
                for lang in ('es', 'en'):
                    ctx = await b.new_context(viewport={'width': W, 'height': 844}, device_scale_factor=2)
                    pg = await ctx.new_page(); errs = []
                    pg.on('pageerror', lambda e: errs.append(str(e)))
                    await pg.goto(APP); await pg.wait_for_timeout(400)
                    await pg.evaluate(f"S=sample();S.lang='{lang}';S.onboarded=true;S.toured=true;save();tab='debts';render();startTour('debts',0)")
                    await pg.wait_for_timeout(1500)
                    m = await pg.evaluate(MIDE)
                    if not m: r = {'ok': False, 'error': 'sin etiqueta'}
                    else:
                        base, abre, bien = dentro(m); r = {'abajo': m['below'], 'base_adentro_px': base, 'curva_se_abre_px': abre, 'ok': bien and not errs, 'errores': errs}
                    k = f'{eng}-{W}-{lang}'; R[k] = r; ok &= bool(r['ok'])
                    await ctx.close()
            await b.close()
    print(json.dumps(R, ensure_ascii=False, indent=1)); print('TODO_OK' if ok else 'FALLA'); sys.exit(0 if ok else 1)
asyncio.run(main())
