"""t15b.py · v7.63, P15 (densidad, spec propuesto 6m.3) al acercar con dos dedos. Hallazgo de la revisión independiente (17 oct): en iPhone,
acercar con dos dedos puede cambiar innerWidth; eso no es abrir ni girar, así que la densidad no cambia.

Cómo se simula en Chromium (no es un iPhone): la ventana cambia de ancho con visualViewport.scale distinto de 1 (se reemplaza el getter de
VisualViewport.prototype.scale) y se dispara «resize», sin evento de giro.
  15b-pellizco  abierta a 390×844 (normal). Con scale 2, el ancho pasa a 300: sigue normal (sin body.compacta).
  15b-control   lo mismo con scale 1 (cambiar de ancho sin zoom, como una ventana que cambia): pasa a compacta. Y con zoom, girar
                (orientationchange) sí decide de nuevo. Si el control falla, la prueba no está cambiando la densidad.
Uso (desde pruebas/): CHROME=... python v763/t15b.py [carpeta-de-la-app]. Termina con assert.
"""
import asyncio, json, os, sys
from playwright.async_api import async_playwright

APP = 'file://' + os.path.abspath(os.path.join(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'app'), 'index.html'))
CHROME = os.environ.get('CHROME') or None
ESCALA = """(s)=>{Object.defineProperty(VisualViewport.prototype,'scale',{configurable:true,get:()=>s});}"""
COMPACTA = "()=>document.body.classList.contains('compacta')"


async def abrir(b):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', service_workers='block')
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    await pg.goto(APP); await pg.wait_for_timeout(900)
    await pg.evaluate("loadDemo('base');S.onboarded=true;S.toured=true;S.tips={debts:1,money:1,pro:1,progress:1,progress2:1};save();tab='today';render()")
    await pg.wait_for_timeout(600)
    return ctx, pg, errs


async def ancho(pg, w, escala, giro=False):
    await pg.evaluate(ESCALA, escala)
    await pg.set_viewport_size({'width': w, 'height': 844}); await pg.wait_for_timeout(300)
    await pg.evaluate("()=>dispatchEvent(new Event('resize'))")
    if giro:
        await pg.evaluate("()=>dispatchEvent(new Event('orientationchange'))")
    await pg.wait_for_timeout(300)
    return await pg.evaluate(COMPACTA)


async def principal():
    R = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        ctx, pg, errs = await abrir(b)
        R['ok_control_abre_normal'] = not await pg.evaluate(COMPACTA)
        R['info_con_zoom_a_300'] = c = await ancho(pg, 300, 2)
        R['ok_pellizco_no_compacta'] = c is False
        R['info_con_zoom_y_giro'] = g = await ancho(pg, 300, 2, giro=True)
        R['ok_control_girar_con_zoom_decide'] = g is True
        R['errores_pellizco'] = errs; await ctx.close()
        ctx, pg, errs = await abrir(b)
        R['info_sin_zoom_a_300'] = s = await ancho(pg, 300, 1)
        R['ok_control_sin_zoom_compacta'] = s is True
        R['errores_control'] = errs; await ctx.close()
        await b.close()
    malos = [k for k, v in R.items() if (k.startswith('ok_') and not v) or (k.startswith('errores') and v)]
    R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos)
    print(json.dumps(R, ensure_ascii=False, indent=1))
    assert not malos, malos


if __name__ == '__main__':
    asyncio.run(principal())
