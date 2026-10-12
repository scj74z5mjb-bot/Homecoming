#!/usr/bin/env python3
# Capturas de la hoja del ingreso: la de hoy («como está») y las variantes A, B y C, a 390 de ancho, de día y de noche, en español,
# más una de cada variante «al tocar» (A con los campos abiertos; B y C con la hoja del aguinaldo encima). Ejemplo base con un aguinaldo
# de ₡650,000 anotado (así se ve la sugerencia). Hoja entera: se quita el tope de alto (en el teléfono, lo que no cabe se baja).
# Salida: ../imagenes/ing-*.jpg, JPG calidad 80, 780 px de ancho (device_scale_factor=2).   SP=... python capturas.py
import sys, os, asyncio, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *
from PIL import Image
DAT = 'S.aguinaldo=650000;S.aguiYear=2026'
LIBRE = '#sheet{max-height:none!important}'
def jpg(png, nombre):
    im = Image.open(io.BytesIO(png)).convert('RGB'); ruta = f'{IMG}/{nombre}.jpg'
    im.save(ruta, 'JPEG', quality=80, optimize=True, progressive=True); return im.size, os.path.getsize(ruta)
async def main(b):
    os.makedirs(IMG, exist_ok=True); hechas = []
    for v in VARS:
        for tema, tn in (('light', 'dia'), ('dark', 'noche')):
            m = 'O' if v == 'hoy' else 'Oing'
            ctx, pg = await abrir(b, m, 390, 1000, tema, 'es', v, datos=DAT); await pg.add_style_tag(content=LIBRE)
            await hoja_ingreso(pg, 900)
            hechas.append((f'ing-{v}-{tn}',) + jpg(await pg.locator('#sheet').screenshot(), f'ing-{v}-{tn}'))
            if tema == 'light' and v != 'hoy':
                if v == 'a': await pg.click('#ingChg')
                elif v == 'b': await pg.click('#ingAgui')
                else: await pg.click('#ingR-agui')
                await pg.wait_for_timeout(900)
                hechas.append((f'ing-{v}-toque',) + jpg(await pg.locator('#sheet').screenshot(), f'ing-{v}-toque'))
            assert not pg.errs, pg.errs
            await ctx.close()
    # para la pregunta de cierre: las 4 cajitas que Hoy ya tiene (aprobadas), de día
    ctx, pg = await abrir(b, 'O', 390, 1000, 'light', 'es', 'hoy', datos=DAT)
    await pg.add_style_tag(content='nav.tabs{display:none!important}')   # la barra de pestañas tapaba la fila de abajo
    await pg.evaluate("tab='today';render();window.scrollTo(0,0)"); await pg.wait_for_timeout(1800)
    hechas.append(('ing-hoy-cajitas-de-hoy',) + jpg(await pg.locator('#view .e1-duo').first.screenshot(), 'ing-hoy-cajitas-de-hoy'))
    assert not pg.errs, pg.errs
    await ctx.close()
    for h in hechas: print(h)
asyncio.run(con_navegador(main))
