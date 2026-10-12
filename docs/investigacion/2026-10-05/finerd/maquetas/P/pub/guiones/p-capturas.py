# Capturas de la maqueta P a 390 px, de día y de noche (device_scale_factor 2 → 780 px de ancho), locale es-CR, zona America/Costa_Rica, reloj fijo 2026-10-05T15:00:00,
# con el ejemplo del PRO (base + tres gastos: ₡35,000 de lo básico el 1, ₡8,000 y ₡12,000 de lo que te queda el 3 y el 5; quincena con ₡700,000 del 1 al 15).
# JPG calidad 80, recortadas en alto a la pieza. Sin la barra de pestañas (tapa la pantalla larga). «p-o-…» es lo mismo en la O cerrada, para comparar.
# Salen en OUT (por defecto docs/investigacion/2026-10-05/finerd/imagenes del repo) como p-<pantalla>-<dia|noche>.jpg. Uso: python3 p-capturas.py [pantalla ...]
import sys, os, asyncio, io
from PIL import Image
from playwright.async_api import async_playwright
AQUI = os.path.dirname(os.path.abspath(__file__)); SP = os.path.dirname(os.path.dirname(AQUI))
CHROME = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
OUT = os.environ.get('OUT', '/home/user/Homecoming/docs/investigacion/2026-10-05/finerd/imagenes'); os.makedirs(OUT, exist_ok=True)
SEL = sys.argv[1:]
EXTRA = "S.toured=true;S.tips={debts:1,progress:1,money:1};S.name='Wilmer';"
G3 = "S.pro={g:[{id:'a1',d:'2026-10-01',a:35000,g:'b'},{id:'a2',d:'2026-10-03',a:8000,g:'q'},{id:'a3',d:'2026-10-05',a:12000,g:'q'}],q:{on:true,a:700000}};"
HIDE = '.toast{display:none!important}#moreCue{display:none!important}nav.tabs{display:none!important}'
HECHAS = []
def guardar(png, nombre, y0=None, y1=None):
    im = Image.open(io.BytesIO(png)).convert('RGB')
    if y0 is not None: im = im.crop((0, max(0, int(y0 * 2)), im.width, min(im.height, int(y1 * 2))))
    if im.width != 780:
        lienzo = Image.new('RGB', (780, im.height), (255, 255, 255)); lienzo.paste(im, ((780 - im.width) // 2, 0)); im = lienzo
    im.save(f'{OUT}/{nombre}.jpg', quality=80, optimize=True); HECHAS.append(nombre); print(nombre, im.width, im.height)
async def abrir(b, app, tema, cls='pp-on', datos=G3, demo='base'):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, locale='es-CR', timezone_id='America/Costa_Rica', color_scheme=tema)
    pg = await ctx.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    pg.on('console', lambda x: pg.errs.append(x.text) if x.type == 'error' else None)
    await pg.clock.set_fixed_time('2026-10-05T15:00:00')
    await pg.goto('file://' + f'{SP}/maq-{app}/app/index.html'); await pg.add_style_tag(content=HIDE); await pg.wait_for_timeout(400)
    await pg.evaluate(f"{('document.body.classList.add(%r);' % cls) if cls else ''}loadDemo('{demo}');S.lang='es';{EXTRA}{datos}S.theme='{tema}';save();applyTheme();tab='savings';render()"); await pg.wait_for_timeout(1600)
    return ctx, pg
async def rect(pg, sel):
    return await pg.evaluate("(s)=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();return {y:r.top+scrollY,h:r.height}}", sel)
async def zona(pg, nombre, sels, pad=10):
    rs = [r for r in [await rect(pg, s) for s in sels] if r]
    assert rs, (nombre, sels)
    y0 = min(r['y'] for r in rs) - pad; y1 = max(r['y'] + r['h'] for r in rs) + pad
    guardar(await pg.screenshot(full_page=True), nombre, y0, y1)
async def hoja(pg, nombre):
    await pg.wait_for_timeout(900); guardar(await pg.locator('#sheet').first.screenshot(), nombre)
CAPS = {}
def cap(f): CAPS[f.__name__[2:].replace('_', '-')] = f; return f
@cap
async def c_plata_arriba(b, tema, nom):
    ctx, pg = await abrir(b, 'P', tema); await zona(pg, nom, ['#moneyCard', '#mnDuo', '#ppSpent']); return ctx, pg
@cap
async def c_o_plata_arriba(b, tema, nom):
    ctx, pg = await abrir(b, 'O', tema, cls='', datos=''); await zona(pg, nom, ['#moneyCard', '#mnDuo']); return ctx, pg
@cap
async def c_plata_mes(b, tema, nom):
    ctx, pg = await abrir(b, 'P', tema); await zona(pg, nom, ['#payOrder']); return ctx, pg
@cap
async def c_plata_quincena(b, tema, nom):
    ctx, pg = await abrir(b, 'P', tema); await zona(pg, nom, ['#ppQuin']); return ctx, pg
@cap
async def c_plata_justo(b, tema, nom):
    ctx, pg = await abrir(b, 'P', tema, demo='tight', datos="S.pro={g:[{id:'t1',d:'2026-10-05',a:6000,g:'q'}],q:{on:true,a:300000}};"); await zona(pg, nom, ['#mnDuo', '#ppSpent', '#payOrder', '#ppQuin']); return ctx, pg
@cap
async def c_hoja_s2a(b, tema, nom):
    ctx, pg = await abrir(b, 'P', tema); await pg.click('#ppWk'); await hoja(pg, nom); return ctx, pg
@cap
async def c_hoja_s2a_5dias(b, tema, nom):
    ctx, pg = await abrir(b, 'P', tema, datos='S.payday=10;' + G3); await pg.click('#ppWk'); await hoja(pg, nom); return ctx, pg
@cap
async def c_hoja_s2a_pasado(b, tema, nom):
    ctx, pg = await abrir(b, 'P', tema, datos="S.pro={g:[{id:'p1',d:'2026-10-05',a:46292,g:'q'}]};"); await zona(pg, nom.replace('hoja-s2a-pasado', 'plata-pasado'), ['#mnDuo'])
    await pg.click('#ppWk'); await hoja(pg, nom); return ctx, pg
@cap
async def c_hoja_gastado(b, tema, nom):
    ctx, pg = await abrir(b, 'P', tema); await pg.click('#ppSpent .pp-sum'); await hoja(pg, nom); return ctx, pg
@cap
async def c_hoja_ingreso(b, tema, nom):
    ctx, pg = await abrir(b, 'P', tema); await pg.click('#dayMini'); await pg.wait_for_timeout(700)
    await pg.evaluate("$('pQon').scrollIntoView({block:'start'})"); await hoja(pg, nom); return ctx, pg
@cap
async def c_hoja_basico_sin(b, tema, nom):
    ctx, pg = await abrir(b, 'P', tema, cls='pp-door', datos='S.pro={};'); await pg.click('#payOrder [data-action=ess]'); await hoja(pg, nom); return ctx, pg
@cap
async def c_hoja_oferta(b, tema, nom):
    ctx, pg = await abrir(b, 'P', tema, cls='pp-door', datos='S.pro={};'); await pg.click('#payOrder [data-action=ess]'); await pg.wait_for_timeout(700)
    await pg.click('#sheet .pp-doors .door'); await hoja(pg, nom); return ctx, pg
@cap
async def c_hoja_basico_pro(b, tema, nom):
    ctx, pg = await abrir(b, 'P', tema); await pg.click('#payOrder [data-action=ess]'); await hoja(pg, nom); return ctx, pg
async def main():
    errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for k, f in CAPS.items():
            if SEL and k not in SEL: continue
            for tema, t in (('light', 'dia'), ('dark', 'noche')):
                ctx, pg = await f(b, tema, f'p-{k}-{t}'); errs += pg.errs; await ctx.close()
        await b.close()
    print('capturas:', len(HECHAS), '| errores de consola:', errs or 'ninguno')
asyncio.run(main())
