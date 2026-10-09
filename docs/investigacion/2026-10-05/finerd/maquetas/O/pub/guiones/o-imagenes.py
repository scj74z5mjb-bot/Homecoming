# Capturas antes (N) y después (O) a 390, día y noche: Tu plata, Progreso y las hojas nuevas. Cada par se junta en una sola imagen: izquierda N, derecha O.
import sys, os, asyncio, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o_comun import *
from PIL import Image, ImageDraw
OUT = f'{SP}/maq-O/cap'
def junta(a, b, destino, partes=1):
    A, B = Image.open(a).convert('RGB'), Image.open(b).convert('RGB'); H = max(A.height, B.height)
    im = Image.new('RGB', (A.width + B.width + 30, H), (128, 128, 128)); im.paste(A, (0, 0)); im.paste(B, (A.width + 30, 0))
    if partes == 1: im.save(destino, quality=88); return [destino]
    h = -(-H // partes); out = []
    for i in range(partes):
        p = destino.replace('.png', f'-{i+1}.png'); im.crop((0, i * h, im.width, min(H, (i + 1) * h))).save(p); out.append(p)
    return out
async def shot_el(pg, sel, path):
    await pg.evaluate("document.querySelectorAll('nav.tabs,#moreCue').forEach(e=>e.style.display='none')")
    await pg.locator(sel).first.screenshot(path=path)
async def main(b):
    for tema in ('light', 'dark'):
        for app in ('N', 'O'):
            ctx, pg = await abrir(b, app, 390, 844, tema, pildora=False)
            await pg.add_style_tag(content='nav.tabs,#moreCue{display:none!important}')
            await ir(pg, 'savings', 900); await pg.screenshot(path=f'{OUT}/tmp-plata-{app}-{tema}.png', full_page=True)
            await ir(pg, 'progress', 1200); await pg.screenshot(path=f'{OUT}/tmp-progreso-{app}-{tema}.png', full_page=True)
            await pg.evaluate("closeSheet(true);shMonth()"); await pg.wait_for_timeout(900); await shot_el(pg, '#sheet', f'{OUT}/tmp-pagos-{app}-{tema}.png')
            if app == 'O':
                await pg.evaluate("closeSheet(true);shSettings('sSal')"); await pg.wait_for_timeout(700); await shot_el(pg, '#sheet', f'{OUT}/tmp-ingreso-O-{tema}.png')
                await pg.evaluate("closeSheet(true);loadDemo('tight');S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};save();tab='savings';render()"); await pg.wait_for_timeout(900)
                await pg.screenshot(path=f'{OUT}/tmp-plata-justo-O-{tema}.png', full_page=True)
                await pg.evaluate("shMove()"); await pg.wait_for_timeout(700); await shot_el(pg, '#sheet', f'{OUT}/tmp-mover-O-{tema}.png')
            else:
                await pg.evaluate("closeSheet(true);loadDemo('tight');S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};save();tab='savings';render()"); await pg.wait_for_timeout(900)
                await pg.screenshot(path=f'{OUT}/tmp-plata-justo-N-{tema}.png', full_page=True)
            await ctx.close()
        r = []
        r += junta(f'{OUT}/tmp-plata-N-{tema}.png', f'{OUT}/tmp-plata-O-{tema}.png', f'{OUT}/antes-despues-plata-{tema}.png', 2)
        r += junta(f'{OUT}/tmp-progreso-N-{tema}.png', f'{OUT}/tmp-progreso-O-{tema}.png', f'{OUT}/antes-despues-progreso-{tema}.png', 1)
        r += junta(f'{OUT}/tmp-pagos-N-{tema}.png', f'{OUT}/tmp-pagos-O-{tema}.png', f'{OUT}/antes-despues-pagos-{tema}.png', 1)
        r += junta(f'{OUT}/tmp-plata-justo-N-{tema}.png', f'{OUT}/tmp-plata-justo-O-{tema}.png', f'{OUT}/antes-despues-plata-justo-{tema}.png', 2)
        r += junta(f'{OUT}/tmp-ingreso-O-{tema}.png', f'{OUT}/tmp-mover-O-{tema}.png', f'{OUT}/hojas-O-ingreso-mover-{tema}.png', 1)
        print(tema, [os.path.basename(x) for x in r])
asyncio.run(con_navegador(main))
