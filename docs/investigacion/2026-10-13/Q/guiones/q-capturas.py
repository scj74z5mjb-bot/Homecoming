# Capturas de la maqueta Q: a 390 px (device_scale_factor 2 → 780 px de ancho), de día y de noche, locale es-CR, zona America/Costa_Rica, reloj fijo 2026-10-05T15:00:00 (lunes),
# con el «Ejemplo del PRO». JPG calidad 80, recortadas a la pieza (las pantallas largas, también enteras y reducidas a 520 px). Sin la barra de pestañas (tapa la pantalla larga).
# Salida: OUT (por defecto ../imagenes) como <nombre>-<dia|noche>.jpg.  Uso: python3 q-capturas.py [nombre ...]
import sys, os, asyncio, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf_comun import *
from PIL import Image
OUT = os.environ.get('OUT') or os.path.join(SP, 'imagenes'); os.makedirs(OUT, exist_ok=True)
SEL = sys.argv[1:]
HIDE = 'nav.tabs{display:none!important}'
HECHAS = []
def guardar(png, nombre, y0=None, y1=None, ancho=780, q=80):
    im = Image.open(io.BytesIO(png)).convert('RGB')
    if y0 is not None: im = im.crop((0, max(0, int(y0 * 2)), im.width, min(im.height, int(y1 * 2))))
    if ancho != im.width: im = im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS)
    im.save(f'{OUT}/{nombre}.jpg', quality=q, optimize=True, progressive=True); HECHAS.append((nombre, im.width, im.height, os.path.getsize(f'{OUT}/{nombre}.jpg')))
async def rect(pg, sel):
    return await pg.evaluate("(s)=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();return {y:r.top+scrollY,h:r.height}}", sel)
async def zona(pg, nombre, sels, pad=10, arriba=0):
    rs = [r for r in [await rect(pg, s) for s in sels] if r]
    assert rs, (nombre, sels)
    y0 = min(r['y'] for r in rs) - pad - arriba; y1 = max(r['y'] + r['h'] for r in rs) + pad
    guardar(await pg.screenshot(full_page=True), nombre, y0, y1)
async def entera(pg, nombre): guardar(await pg.screenshot(full_page=True), nombre, ancho=520)
async def hoja(pg, nombre, espera=900):
    await pg.add_style_tag(content='#sheet{max-height:none!important}')
    await pg.wait_for_timeout(espera); guardar(await pg.locator('#sheet').first.screenshot(), nombre)
async def abrirC(b, tema, modo='pro', qs='', tab='savings', demo='pro'):
    ctx, pg = await abrir(b, 'Q', 390, 844, tema, modo=modo, qs=qs, demo=demo)
    await pg.add_style_tag(content=HIDE); await ir(pg, tab, 2400 if tab == 'today' else 900)   # los carretes de Hoy ruedan hasta 1,8 s
    return ctx, pg
CAPS = {}
def cap(f): CAPS[f.__name__[2:].replace('_', '-')] = f; return f
@cap
async def c_plata_sin_pro(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'sin'); await zona(pg, nom, ['#yearlyCard', '#view .pf-entry', '#view .e1-endrow']); return ctx, pg
@cap
async def c_plata_sin_pro_entera(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'sin'); await entera(pg, nom); return ctx, pg
@cap
async def c_plata_con_pro(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pro'); await zona(pg, nom, ['#moneyCard', '#payOrder']); return ctx, pg
@cap
async def c_plata_con_pro_entera(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pro'); await entera(pg, nom); return ctx, pg
@cap
async def c_plata_con_pro_fila(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pro', qs='?q=fila'); await zona(pg, nom, ['#moneyCard', '#payOrder']); return ctx, pg
@cap
async def c_plata_con_pro_final(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pro'); await zona(pg, nom, ['#yearlyCard', '#view .pf-entry', '#view .e1-endrow']); return ctx, pg
@cap
async def c_hoja_pro_sin(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'sin'); await pg.click('#view .pf-entry [data-action=pf-pro]'); await hoja(pg, nom); return ctx, pg
@cap
async def c_hoja_pro_con(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pro'); await pg.click('#view .pf-entry [data-action=pf-pro]'); await hoja(pg, nom); return ctx, pg
@cap
async def c_quincena_cajitas(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pro'); await zona(pg, nom, ['#payOrder']); return ctx, pg
@cap
async def c_quincena_fila(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pro', qs='?q=fila'); await zona(pg, nom, ['#payOrder']); return ctx, pg
@cap
async def c_quincena_detalle(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pro'); await pg.click('#pfQ1'); await hoja(pg, nom); return ctx, pg
@cap
async def c_ya_pague_no_alcanza(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pro', tab='today'); await pg.evaluate("shPay(S.debts[0].id,10000)"); await hoja(pg, nom); return ctx, pg
@cap
async def c_ya_pague_alcanza(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pro', tab='today'); await pg.evaluate("shPay(S.debts[0].id,140000)"); await hoja(pg, nom); return ctx, pg
@cap
async def c_hoy_final(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pro', tab='today'); await zona(pg, nom, ['#view .e1-duo', '#moneyTip', '#view .e1-endrow']); return ctx, pg
@cap
async def c_hoy_entera(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pro', tab='today'); await entera(pg, nom); return ctx, pg
@cap
async def c_ingreso_cambiar(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pro'); await pg.evaluate("shSettings('sSal')"); await pg.wait_for_timeout(500); await pg.click('#ingChg'); await hoja(pg, nom); return ctx, pg
@cap
async def c_bienvenida(b, tema, nom):   # 14 oct (tarde): la bienvenida con el barrio a 390 × 844 (la pantalla de arriba, después de la entrada)
    ctx, pg = await abrir(b, 'Q', 390, 844, tema, modo='pro')
    await pg.evaluate("document.body.classList.add('menos-texto');S.onboarded=false;onbStep=0;save();render(true);window.scrollTo(0,0)"); await pg.wait_for_timeout(2200)
    guardar(await pg.screenshot(), nom); return ctx, pg
@cap
async def c_bienvenida_320(b, tema, nom):   # la bienvenida con el barrio a 320 × 568 (la pantalla de arriba, después de la entrada)
    ctx, pg = await abrir(b, 'Q', 320, 568, tema, modo='pro')
    await pg.evaluate("document.body.classList.add('menos-texto');S.onboarded=false;onbStep=0;save();render(true);window.scrollTo(0,0)"); await pg.wait_for_timeout(2200)
    guardar(await pg.screenshot(), nom, ancho=640); return ctx, pg
@cap
async def c_bienvenida_375(b, tema, nom):   # 14 oct (tarde, arreglo): la bienvenida a 375 × 667 (iPhone SE/8), después de la entrada: escena de 180 px y «Empezar» a la vista
    ctx, pg = await abrir(b, 'Q', 375, 667, tema, modo='pro')
    await pg.evaluate("document.body.classList.add('menos-texto');S.onboarded=false;onbStep=0;save();render(true);window.scrollTo(0,0)"); await pg.wait_for_timeout(2200)
    guardar(await pg.screenshot(), nom, ancho=750); return ctx, pg
@cap
async def c_bienvenida_barra(b, tema, nom):   # 15 oct (revisión 8): 390 × 844 con una barra de 52 px arriba (la de la publicable, simulada como en q-func), 2,2 s después de armar la bienvenida; ahí la cámara hace Ken Burns
    ctx, pg = await abrir(b, 'Q', 390, 844, tema, modo='pro')
    await pg.evaluate("(()=>{const d=document.createElement('div');d.style.height='52px';d.style.background='#888';document.body.prepend(d)})()")
    await pg.evaluate("document.body.classList.add('menos-texto');S.onboarded=false;onbStep=0;save();bzOlvida();document.getElementById('view').innerHTML='';render(true);window.scrollTo(0,0)"); await pg.wait_for_timeout(2200)
    guardar(await pg.screenshot(), nom); return ctx, pg
@cap
async def c_bienvenida_barra_12s(b, tema, nom):   # lo mismo 12 s después: la cámara ya se corrió (Ken Burns, 20 s por ida)
    ctx, pg = await abrir(b, 'Q', 390, 844, tema, modo='pro')
    await pg.evaluate("(()=>{const d=document.createElement('div');d.style.height='52px';d.style.background='#888';document.body.prepend(d)})()")
    await pg.evaluate("document.body.classList.add('menos-texto');S.onboarded=false;onbStep=0;save();bzOlvida();document.getElementById('view').innerHTML='';render(true);window.scrollTo(0,0)"); await pg.wait_for_timeout(12000)
    guardar(await pg.screenshot(), nom); return ctx, pg
@cap
async def c_bienvenida_375_12s(b, tema, nom):   # 375 × 667, 12 s después de armar la bienvenida
    ctx, pg = await abrir(b, 'Q', 375, 667, tema, modo='pro')
    await pg.evaluate("document.body.classList.add('menos-texto');S.onboarded=false;onbStep=0;save();bzOlvida();document.getElementById('view').innerHTML='';render(true);window.scrollTo(0,0)"); await pg.wait_for_timeout(12000)
    guardar(await pg.screenshot(), nom, ancho=750); return ctx, pg
@cap
async def c_bienvenida_entrando(b, tema, nom):   # la entrada a medias (0,5 s después de que las capas están listas): la escena casi entera, el título saliendo de borroso
    ctx, pg = await abrir(b, 'Q', 390, 844, tema, modo='pro')
    await pg.evaluate("document.body.classList.add('menos-texto');S.onboarded=false;onbStep=0;save();bzOlvida();document.getElementById('view').innerHTML='';render(true);window.scrollTo(0,0)")
    await pg.wait_for_function("!!document.querySelector('#view .onb-barrio.bz-listo')"); await pg.wait_for_timeout(500)
    guardar(await pg.screenshot(), nom); return ctx, pg
@cap
async def c_franja_pago(b, tema, nom):   # 14 oct (tarde), bloque 14: la franja del pago arriba, 0,8 s después de «Anotar el pago» desde «Ya pagué» de Hoy (390 × 844, la pantalla tal cual, con las pestañas)
    ctx, pg = await abrir(b, 'Q', 390, 844, tema, modo='pro'); await ir(pg, 'today', 2400)
    await pg.click('#view .focus-card [data-action=pay]'); await pg.wait_for_timeout(700); await pg.click('#sheet [data-action=pay-confirm]'); await pg.wait_for_timeout(800)
    guardar(await pg.screenshot(), nom); return ctx, pg
@cap
async def c_franja_pago_320(b, tema, nom):   # lo mismo a 320 × 568
    ctx, pg = await abrir(b, 'Q', 320, 568, tema, modo='pro'); await ir(pg, 'today', 2400)
    await pg.click('#view .focus-card [data-action=pay]'); await pg.wait_for_timeout(700); await pg.click('#sheet [data-action=pay-confirm]'); await pg.wait_for_timeout(800)
    guardar(await pg.screenshot(), nom, ancho=640); return ctx, pg
@cap
async def c_franja_pago_320_largo(b, tema, nom):   # a 320 × 568 con un nombre más largo («Préstamo Popular», desde Deudas): la línea fuerte va en dos renglones y la franja crece (no se corta)
    ctx, pg = await abrir(b, 'Q', 320, 568, tema, modo='pro'); await ir(pg, 'debts', 900)
    await pg.evaluate("(()=>{const d=S.debts.find(d=>/^Pr/.test(d.name));shPay(d.id,Math.round(d.min))})()"); await pg.wait_for_timeout(700); await pg.click('#sheet [data-action=pay-confirm]'); await pg.wait_for_timeout(800)
    guardar(await pg.screenshot(), nom, ancho=640); return ctx, pg
async def main(b):
    errs = []
    for k, f in CAPS.items():
        if SEL and k not in SEL: continue
        for tema, suf in (('light', 'dia'), ('dark', 'noche')):
            ctx, pg = await f(b, tema, f'q-{k}-{suf}'); errs += pg.errs; await ctx.close()
    for h in HECHAS: print(h)
    print('errores de consola:', errs[:3] or 'ninguno')
asyncio.run(con_navegador(main))
