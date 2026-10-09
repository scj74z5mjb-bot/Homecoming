# Capturas de la revisión (9 oct) a 390, día y noche: Pagos de este mes, Tu plata (ejemplo base y el que no alcanza, con la parte del ahorro) y Progreso. JPG calidad 80.
import sys, os, asyncio
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o_comun import *
from PIL import Image
OUT = os.environ.get('OUT') or '/home/user/Homecoming/docs/investigacion/2026-10-05/finerd/imagenes'
def jpg(png, dest, partes=1, corte=None):
    im = Image.open(png).convert('RGB'); H = im.height
    cortes = [0, H] if partes == 1 else [0, corte, H]
    for i in range(partes):
        d = f'{OUT}/{dest}.jpg' if partes == 1 else f'{OUT}/{dest}-{i+1}.jpg'
        im.crop((0, cortes[i], im.width, cortes[i + 1])).save(d, quality=80, optimize=True); print(os.path.basename(d), im.width, cortes[i + 1] - cortes[i])
async def main(b):
    for tema in ('light', 'dark'):
        ctx, pg = await abrir(b, 'O', 390, 844, tema, pildora=False)
        await pg.add_style_tag(content='nav.tabs,#moreCue{display:none!important}')
        await ir(pg, 'savings', 1500)
        corte = int(2 * (await pg.evaluate("$('fundCard').getBoundingClientRect().top+scrollY-14")))
        await pg.screenshot(path='/tmp/o2a.png', full_page=True); jpg('/tmp/o2a.png', f'o2-plata-base-{tema}', 2, corte)
        await pg.evaluate("MSEL=null;shMonth()"); await pg.wait_for_timeout(900)
        await pg.locator('#sheet').first.screenshot(path='/tmp/o2b.png'); jpg('/tmp/o2b.png', f'o2-pagos-{tema}')
        await pg.evaluate("closeSheet(true);loadDemo('tight');S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};save();tab='savings';render()"); await pg.wait_for_timeout(1500)
        corte = int(2 * (await pg.evaluate("$('fundCard').getBoundingClientRect().top+scrollY-14")))
        await pg.screenshot(path='/tmp/o2c.png', full_page=True); jpg('/tmp/o2c.png', f'o2-plata-justo-{tema}', 2, corte)
        await pg.evaluate("loadDemo('base');S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};save()"); await ir(pg, 'progress', 1500)
        await pg.screenshot(path='/tmp/o2d.png', full_page=True); jpg('/tmp/o2d.png', f'o2-progreso-{tema}')
        print(pg.errs); await ctx.close()
asyncio.run(con_navegador(main))
