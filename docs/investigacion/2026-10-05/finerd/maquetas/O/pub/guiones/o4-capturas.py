# Capturas antes/después del cierre del 12 oct, a 390 px, de día y de noche (device_scale_factor 2 → 780 px de ancho), locale es-CR, zona America/Costa_Rica,
# reloj fijo 2026-10-05T15:00:00. «Antes» = la maqueta O del 9 oct (maq-O0); «después» = la de hoy (maq-O). JPG calidad 80, recortadas en alto al pedazo que cambió.
# Salen en OUT (por defecto <raíz>/cap4) como o4-<cambio>-<antes|despues>-<dia|noche>.jpg. Uso: python3 o4-capturas.py [cambio ...]
import sys, os, asyncio, io, subprocess, threading, http.server, functools, tempfile, shutil
from PIL import Image
from playwright.async_api import async_playwright
AQUI = os.path.dirname(os.path.abspath(__file__)); SP = os.path.dirname(os.path.dirname(AQUI))
CHROME = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
OUT = os.environ.get('OUT', f'{SP}/cap4'); os.makedirs(OUT, exist_ok=True)
REPO = os.environ.get('REPO', '/home/user/Homecoming')
SEL = [a for a in sys.argv[1:]]
EXTRA = "S.toured=true;S.tips={debts:1,progress:1,money:1};S.name='Wilmer';"
HIDE = '.toast{display:none!important}#moreCue{display:none!important}nav.tabs{display:none!important}'
def guardar(png, nombre, y0=None, y1=None):
    im = Image.open(io.BytesIO(png)).convert('RGB')
    if y0 is not None: im = im.crop((0, max(0, int(y0 * 2)), im.width, min(im.height, int(y1 * 2))))
    assert im.width == 780, im.width
    im.save(f'{OUT}/{nombre}.jpg', quality=80, optimize=True); print(nombre, im.width, im.height)
async def abrir(b, app, tema, init=None):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, locale='es-CR', timezone_id='America/Costa_Rica', color_scheme=tema)
    if init: await ctx.add_init_script(init)
    pg = await ctx.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    await pg.clock.set_fixed_time('2026-10-05T15:00:00')
    await pg.goto('file://' + f'{SP}/maq-{app}/app/index.html'); await pg.add_style_tag(content=HIDE); await pg.wait_for_timeout(400)
    await pg.evaluate(f"loadDemo('base');S.lang='es';{EXTRA}S.theme='{tema}';save();applyTheme();tab='today';render()"); await pg.wait_for_timeout(500)
    return ctx, pg
async def rect(pg, sel):
    return await pg.evaluate("(s)=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();return {y:r.top+scrollY,h:r.height}}", sel)
async def zona(pg, nombre, sels, pad=10, hoja=False):
    if hoja:
        png = await pg.locator('#sheet').first.screenshot(); im = Image.open(io.BytesIO(png))
        if im.width != 780:   # la hoja no llega de borde a borde: se pega sobre un lienzo de 390 px
            lienzo = Image.new('RGB', (780, im.height), (255, 255, 255)); lienzo.paste(im, ((780 - im.width) // 2, 0)); b = io.BytesIO(); lienzo.save(b, 'PNG'); png = b.getvalue()
        guardar(png, nombre); return
    rs = [r for r in [await rect(pg, s) for s in sels] if r]
    y0 = min(r['y'] for r in rs) - pad; y1 = max(r['y'] + r['h'] for r in rs) + pad
    png = await pg.screenshot(full_page=True); guardar(png, nombre, y0, y1)

async def c_o3c(b, app, tema, nom):
    ctx, pg = await abrir(b, app, tema); await pg.evaluate("tab='progress';render()"); await pg.wait_for_timeout(1500)
    await zona(pg, nom, ['#stkCard']); await ctx.close()
async def c_o4c(b, app, tema, nom):
    ctx, pg = await abrir(b, app, tema); await pg.evaluate(f"loadDemo('tight');{EXTRA}save();tab='savings';render()"); await pg.wait_for_timeout(1300)
    await zona(pg, nom, ['#payOrder']); await ctx.close()
async def c_o6c(b, app, tema, nom):
    ctx, pg = await abrir(b, app, tema); await pg.evaluate("tab='debts';render();shBudget()"); await pg.wait_for_timeout(900)
    await zona(pg, nom, [], hoja=True); await ctx.close()
async def c_s1b_cajita(b, app, tema, nom):
    ctx, pg = await abrir(b, app, tema); await pg.evaluate("tab='savings';render()"); await pg.wait_for_timeout(1500)
    await zona(pg, nom, ['#moneyCard', '#mnDuo']); await ctx.close()
async def c_s1b_hoja(b, app, tema, nom):
    ctx, pg = await abrir(b, app, tema); await pg.evaluate("tab='savings';render()"); await pg.wait_for_timeout(900)
    await pg.click('#wkMini'); await pg.wait_for_timeout(900)
    await zona(pg, nom, [], hoja=True); await ctx.close()
async def c_w23(b, app, tema, nom):
    ctx, pg = await abrir(b, app, tema); await pg.evaluate("S.tips={};save();tab='debts';render()"); await pg.wait_for_timeout(800)
    await pg.evaluate("startTour('debts',0)"); await pg.wait_for_timeout(1800)
    png = await pg.screenshot(); guardar(png, nom); await ctx.close()
async def c_w2(b, app, tema, nom):
    ctx, pg = await abrir(b, app, tema); await pg.evaluate(f"loadDemo('house');{EXTRA}save();dList=true;tab='debts';render()"); await pg.wait_for_timeout(1200)
    await zona(pg, nom, ['.e3-deudas .lst']); await ctx.close()
async def c_w4(b, app, tema, nom):
    ctx, pg = await abrir(b, app, tema); await pg.evaluate("shPay(S.debts.find(d=>d.type==='card').id,140000)"); await pg.wait_for_timeout(600)
    await pg.evaluate("document.querySelector('#sheet details.yp-more').open=true"); await pg.wait_for_timeout(300)
    await pg.fill('#pInt', '17000'); await pg.evaluate("document.activeElement.blur()"); await pg.wait_for_timeout(400)
    await zona(pg, nom, [], hoja=True); await ctx.close()
async def c_w6(b, app, tema, nom):
    ctx, pg = await abrir(b, app, tema); await pg.evaluate("document.body.classList.add('yp-hoy');shPay(S.debts.find(d=>d.type==='card').id,140000)"); await pg.wait_for_timeout(800)
    await zona(pg, nom, [], hoja=True); await ctx.close()
async def c_w7(b, app, tema, nom):
    ctx, pg = await abrir(b, app, tema); await pg.evaluate("shSettings()"); await pg.wait_for_timeout(800)
    y = await pg.evaluate("(()=>{const c=document.querySelector('#view [data-action=currency]').parentElement;const r=c.getBoundingClientRect();return {y:r.top+scrollY,h:r.height}})()")
    png = await pg.screenshot(full_page=True); guardar(png, nom, y['y'] - 60, y['y'] + y['h'] + 20); await ctx.close()
async def c_w8(b, app, tema, nom):
    ctx, pg = await abrir(b, app, tema); await pg.evaluate("tab='debts';render()"); await pg.wait_for_timeout(1300)
    await zona(pg, nom, ['#splitCard']); await ctx.close()
async def c_w11(b, app, tema, nom):
    ctx, pg = await abrir(b, app, tema); await pg.evaluate("S.fund.balance=0;S.fund.log=[];save();render()"); await pg.wait_for_timeout(800)
    await pg.click('#fundMini'); await pg.wait_for_timeout(900)
    await zona(pg, nom, [], hoja=True); await ctx.close()
async def c_w19(b, app, tema, nom):
    port = 8795 + (0 if app == 'O' else 1)
    srv = subprocess.Popen(['node', f'{REPO}/servidor/local.mjs', str(port)], stdout=subprocess.PIPE, text=True); srv.stdout.readline()
    try:
        ctx, pg = await abrir(b, app, tema, init=f"window.HC_API='http://localhost:{port}'")
        await pg.evaluate("document.body.classList.add('aj-2','atras-arriba');shSettings()"); await pg.wait_for_timeout(500)
        await pg.click('#view [data-action=set-sub][data-k=sync]'); await pg.wait_for_timeout(400)
        await pg.click('[data-action=sync-on]'); await pg.wait_for_timeout(400)
        key = (await pg.inner_text('#syncKey')).replace(' ', '')
        await pg.click('[data-action=sync-saved]'); await pg.wait_for_timeout(300)
        await pg.fill('#syConf', key[-4:]); await pg.click('[data-action=sync-confirm]'); await pg.wait_for_timeout(2600)
        await pg.evaluate("window.scrollTo(0,0)"); await pg.wait_for_timeout(300)
        png = await pg.screenshot(); guardar(png, nom); await ctx.close()
    finally: srv.terminate()
async def c_n585(b, app, tema, nom):
    ctx, pg = await abrir(b, app, tema); await pg.evaluate(f"loadDemo('cards');{EXTRA}S.method='avalanche';save();render();wizOpen()"); await pg.wait_for_timeout(500)
    await pg.evaluate("wiz.step=4;wiz.method='avalanche';render()"); await pg.wait_for_timeout(1200)
    png = await pg.screenshot(); guardar(png, nom); await ctx.close()

PUBS = {'O0': os.environ.get('PUB_ANTES', f'{os.path.dirname(SP)}/maq-O-pub'), 'O': f'{SP}/maq-O-pub'}   # la navegable del 9 oct (solo se lee) y la nueva
async def c_w6_panel(b, app, tema, nom):
    pub = PUBS[app]; w = tempfile.mkdtemp(prefix='o4cap-', dir=SP)
    for d in ('stk', 'icons'): os.symlink(f'{pub}/{d}', f'{w}/{d}')
    open(f'{w}/w.html', 'w', encoding='utf-8').write('<!doctype html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>body{margin:0}[hidden]{display:none!important}</style></head><body>%s</body></html>' % open(f'{pub}/index.html', encoding='utf-8').read())
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(s, *a): pass
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=w)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, locale='es-CR', timezone_id='America/Costa_Rica', color_scheme=tema)
        pg = await ctx.new_page(); await pg.clock.set_fixed_time('2026-10-05T15:00:00')
        await pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/w.html'); await pg.wait_for_timeout(1200)
        await pg.click('#mqOpen'); await pg.click('#mqDemo'); await pg.wait_for_timeout(600)
        if await pg.evaluate("document.getElementById('confirm').classList.contains('open')"): await pg.click('#confirmYes'); await pg.wait_for_timeout(500)
        await pg.evaluate(f"{EXTRA}S.theme='{tema}';save();applyTheme();render()"); await pg.add_style_tag(content=HIDE); await pg.wait_for_timeout(500)
        await pg.click('#mqOpen'); await pg.wait_for_timeout(400)
        png = await pg.screenshot(); guardar(png, nom); await ctx.close()
    finally:
        srv.shutdown(); shutil.rmtree(w, ignore_errors=True)

CAMBIOS = {'w6-panel': c_w6_panel, 'o3c': c_o3c, 'o4c': c_o4c, 'o6c': c_o6c, 's1b-cajita': c_s1b_cajita, 's1b-hoja': c_s1b_hoja, 'w23': c_w23, 'w2': c_w2, 'w4': c_w4, 'w6': c_w6, 'w7': c_w7, 'w8': c_w8, 'w11': c_w11, 'w19': c_w19, 'n585': c_n585}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for k, f in CAMBIOS.items():
            if SEL and k not in SEL: continue
            for app, cual in (('O0', 'antes'), ('O', 'despues')):
                for tema, t in (('light', 'dia'), ('dark', 'noche')):
                    await f(b, app, tema, f'o4-{k}-{cual}-{t}')
        await b.close()
asyncio.run(main())
