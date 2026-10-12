# Capturas de la página de opciones del PRO: a 390 px (device_scale_factor 2 → 780 px de ancho), de día y de noche, locale es-CR, zona America/Costa_Rica,
# reloj fijo 2026-10-05T15:00:00 (lunes), con el «Ejemplo del PRO». JPG calidad 80, recortadas a la pieza. Sin la barra de pestañas (tapa la pantalla larga).
# PF4 va entera (Tu plata de arriba abajo), con las áreas seguras del iPhone, y reducida a 520 px de ancho para que se vea el largo.
# Salida: OUT (por defecto ../imagenes) como <nombre>-<dia|noche>.jpg.  Uso: python3 capturas.py [nombre ...]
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
async def hoja(pg, nombre, espera=900):
    await pg.add_style_tag(content='#sheet{max-height:none!important}')
    await pg.wait_for_timeout(espera); guardar(await pg.locator('#sheet').first.screenshot(), nombre)
async def abrirC(b, tema, k, modo='pro', m='PF', seguras=False):
    ctx, pg = await abrir(b, m, 390, 844, tema, v=VARS.get(k) if m == 'PF' else None, modo=modo, seguras=seguras)
    await pg.add_style_tag(content=HIDE); await pg.wait_for_timeout(900)
    return ctx, pg
CAPS = {}
def cap(f): CAPS[f.__name__[2:].replace('_', '-')] = f; return f
# ---------------- PF1 · entrada al PRO (sin el PRO: pp-door)
@cap
async def c_pf1_ajustes(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pf1-a', 'sin'); await pg.evaluate("closeSheet(true);shSettings()"); await pg.wait_for_timeout(1200)
    await zona(pg, nom, ['#view .set-scr .set-sec:nth-of-type(2) h2', '#view .set-solo'], arriba=8); return ctx, pg   # de «Cómo se ve» hasta las filas de abajo
@cap
async def c_pf1_plata(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pf1-a', 'sin'); await zona(pg, nom, ['#yearlyCard', '#view .pf-entry', '#view .e1-endrow']); return ctx, pg
@cap
async def c_pf1_hoja(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pf1-a', 'sin'); await pg.click('#view .pf-entry [data-action=pf-pro]'); await hoja(pg, nom); return ctx, pg
@cap
async def c_pf1_on(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pf1-a', 'pro'); await pg.click('#view .pf-entry [data-action=pf-pro]'); await hoja(pg, nom); return ctx, pg
@cap
async def c_pf1_on_ajustes(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pf1-a', 'pro'); await pg.evaluate("closeSheet(true);shSettings()"); await pg.wait_for_timeout(1200)
    await zona(pg, nom, ['#view .set-solo']); return ctx, pg
@cap
async def c_pf1_on_plata(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pf1-a', 'pro'); await zona(pg, nom, ['#view .pf-entry', '#view .e1-endrow']); return ctx, pg
# ---------------- PF2a · la hoja después de pegar un aviso (el comercio ya tiene un grupo: Comida)
@cap
async def c_pf2a_a(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pf2a-a'); await pg.click('#pfSpent [data-action=pf-paste]'); await hoja(pg, nom); return ctx, pg
@cap
async def c_pf2a_b(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pf2a-b'); await pg.click('#pfSpent [data-action=pf-paste]'); await hoja(pg, nom); return ctx, pg
# ---------------- PF2b · lo gastado en Tu plata (con «Cuenta de una»)
@cap
async def c_pf2b_1(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pf2b-1'); await zona(pg, nom, ['#mnDuo', '#pfSpent']); return ctx, pg
@cap
async def c_pf2b_1_lista(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pf2b-1'); await pg.click('#pfSpent [data-action=pf-list]'); await hoja(pg, nom); return ctx, pg
@cap
async def c_pf2b_2(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pf2b-2'); await zona(pg, nom, ['#mnDuo', '#pfSpent']); return ctx, pg
@cap
async def c_pf2b_3(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pf2b-3'); await pg.fill('#pfKa', '78000'); await pg.click('#pfSpent [data-action=pf-k-go]'); await pg.wait_for_timeout(900)
    await zona(pg, nom, ['#mnDuo', '#pfSpent']); return ctx, pg
# ---------------- PF3 · por quincena
@cap
async def c_pf3_a(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pf3-a'); await zona(pg, nom, ['#pfQuin']); return ctx, pg
@cap
async def c_pf3_b(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pf3-b'); await zona(pg, nom, ['#payOrder [data-scroll=yearlyCard]', '#payOrder .pf-mes']); return ctx, pg
@cap
async def c_pf3_c(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pf3-c'); await zona(pg, nom, ['#pfQuin']); return ctx, pg
@cap
async def c_pf3_hoja(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pf3-a'); await pg.click('#pfQ1'); await hoja(pg, nom); return ctx, pg
# ---------------- PF4 · Tu plata entera, con las áreas seguras (la P de hoy y las tres)
async def entera(b, tema, nom, k, m='PF'):
    ctx, pg = await abrirC(b, tema, k, 'pro', m=m, seguras=True)
    guardar(await pg.screenshot(full_page=True), nom, ancho=520, q=72); return ctx, pg
@cap
async def c_pf4_p(b, tema, nom): return await entera(b, tema, nom, None, m='P')
@cap
async def c_pf4_a(b, tema, nom): return await entera(b, tema, nom, 'pf4-a')
@cap
async def c_pf4_b(b, tema, nom): return await entera(b, tema, nom, 'pf4-b')
@cap
async def c_pf4_c(b, tema, nom): return await entera(b, tema, nom, 'pf4-c')
# ---------------- PF6 · «Ya pagué» desde Hoy, con el monto del pago que sigue: las cajitas ya traen el número
@cap
async def c_pf6(b, tema, nom):
    ctx, pg = await abrirC(b, tema, 'pf6'); await ir(pg, 'today'); await pg.click('#view [data-action=pay]'); await pg.wait_for_timeout(700)
    await pg.fill('#pTotal', '100000'); await pg.evaluate("document.activeElement&&document.activeElement.blur()"); await hoja(pg, nom); return ctx, pg
async def main(b):
    for nom, f in CAPS.items():
        if SEL and nom not in SEL: continue
        for tema, tn in (('light', 'dia'), ('dark', 'noche')):
            ctx, pg = await f(b, tema, f'{nom}-{tn}')
            assert not pg.errs, pg.errs
            await ctx.close()
    for h in HECHAS: print(*h)
asyncio.run(con_navegador(main))
