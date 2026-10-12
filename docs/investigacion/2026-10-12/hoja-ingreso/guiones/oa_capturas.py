#!/usr/bin/env python3
# Capturas de la hoja del ingreso A sobre la O cerrada (12 oct), a 390 de ancho: de día, de noche, abierta con «Cambiar» (de día) y en inglés (la quincena, «twice a month»);
# y la bienvenida en inglés en la pregunta del salario, con la nota de la quincena (oa-bienvenida-ingles, pantalla de 390 × 844).
# Ejemplo base con un aguinaldo de ₡650,000 anotado (así se ve la sugerencia). Hoja entera: se quita el tope de alto (en el teléfono, lo que no cabe se baja).
# Salida: ../imagenes/oa-*.jpg, JPG calidad 80, 780 px de ancho (device_scale_factor=2).   SP=…/scratchpad/oa python oa_capturas.py
import sys, os, asyncio, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oa_comun import *
from PIL import Image
DAT = 'S.aguinaldo=650000;S.aguiYear=2026'
LIBRE = '#sheet{max-height:none!important}'
def jpg(png, nombre):
    im = Image.open(io.BytesIO(png)).convert('RGB'); ruta = f'{IMG}/{nombre}.jpg'
    im.save(ruta, 'JPEG', quality=80, optimize=True, progressive=True); return im.size, os.path.getsize(ruta)
async def main(b):
    os.makedirs(IMG, exist_ok=True); hechas = []
    for nombre, tema, lang, cambiar in (('oa-a-dia', 'light', 'es', False), ('oa-a-noche', 'dark', 'es', False), ('oa-a-cambiar', 'light', 'es', True), ('oa-a-ingles', 'light', 'en', False)):
        ctx, pg = await abrir(b, 'OA', 390, 1000, tema, lang, datos=DAT); await pg.add_style_tag(content=LIBRE)
        await hoja_ingreso(pg, 900)
        if cambiar: await pg.click('#ingChg'); await pg.wait_for_timeout(900)
        hechas.append((nombre,) + jpg(await pg.locator('#sheet').screenshot(), nombre))
        assert not pg.errs, pg.errs
        await ctx.close()
    # la bienvenida en inglés, en la pregunta del salario, con la nota de la quincena («Paid twice a month…»): tocada de verdad desde datos borrados
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, locale='en-US', color_scheme='light', has_touch=True)
    pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.clock.set_fixed_time('2026-10-05T15:00:00'); await pg.goto(ruta('OA')); await pg.wait_for_timeout(400)
    await pg.evaluate("()=>{try{localStorage.clear()}catch(e){}}"); await pg.reload(); await pg.wait_for_timeout(900)
    await pg.evaluate("S.lang='en';render()"); await pg.wait_for_timeout(500)
    for paso, valor in (('onb-next', None), ('onb-skip', None), ('onb-next', '500000'), ('onb-next', '50000')):
        if valor: await pg.fill('#onbIn', valor)
        await pg.click(f'[data-action={paso}]'); await pg.wait_for_timeout(900)
    await pg.evaluate("document.activeElement&&document.activeElement.blur()"); await pg.wait_for_timeout(400)
    nota = await pg.evaluate("(document.querySelector('.onb-note3')||{}).textContent")
    assert nota == 'Paid twice a month: add both. If it changes, use a slow month.' and not errs, (nota, errs)
    hechas.append(('oa-bienvenida-ingles',) + jpg(await pg.screenshot(), 'oa-bienvenida-ingles'))
    await ctx.close()
    for h in hechas: print(h)
asyncio.run(con_navegador(main))
