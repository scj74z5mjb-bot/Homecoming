"""m2_interrupciones.py · revisor 2, v7.100: romper el motor del recorrido a medio camino (Progreso y el del PRO).
Cada escenario: abre el recorrido, llega a un paso, hace algo (otra pestaña, girar, recargar, abrir una hoja, atrás) y mira qué queda:
capa o candado pegados, marco sobre el elemento equivocado, tarjeta que tapa el marco, errores de consola."""
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rv import *
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]

async def preparar(b, W, H, tips, tema='light', lang='es', pegar=False):
    ctx, pg, errs, BASE, KEY = await abrir1(b, W, H, tema, lang, pegar=pegar)
    await poner(pg, BASE, KEY, estado([], lang=lang, theme=tema))
    await pg.evaluate(DEMO_PRO, [tips, True, True, f"S.lang='{lang}';S.theme='{tema}';"])
    await recargar(pg)
    return ctx, pg, errs

async def abrir_tour(pg, tb):
    await pg.click(f'.tabs [data-tab={"savings" if tb=="pro" else tb}]'); await esperar(pg, 500)
    if tb == 'pro':
        await pg.evaluate("()=>startTour('pro',0)")
    else:
        await pg.evaluate("()=>window.scrollTo(0,document.documentElement.scrollHeight)"); await esperar(pg, 300)
        await pg.click(f'#view [data-action=tour][data-tt={tb}]')
    return await espera_tour(pg)

async def a_paso(pg, k):
    x = await quieto(pg)
    for _ in range(k - 1):
        x = await siguiente(pg)
    return x

def foto(x):
    return {k: x[k] for k in ('tourI', 'tourTab', 'tab', 'n', 'sel', 'card', 'hole', 'el', 'layer', 'touring', 'locked', 'sheet', 'tourStep', 'proTour', 'tap')}

async def tap_xy(pg, x, y):
    await pg.touchscreen.tap(x, y); await esperar(pg, 600)

ESC = {}
def esc(f):
    ESC[f.__name__] = f; return f

@esc
async def e01_pestana_a_medias(b, W, H):
    """Progreso paso 2: la persona toca la pestaña Deudas (en la capa oscura). ¿Qué pasa? Luego vuelve a Progreso."""
    ctx, pg, errs = await preparar(b, W, H, TIPS_TODOS)
    await abrir_tour(pg, 'progress'); x = await a_paso(pg, 2)
    tb = await pg.evaluate("()=>{const r=document.querySelector('.tabs [data-tab=debts]').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}")
    await tap_xy(pg, *tb)
    y = await quieto(pg, 2)
    await pg.screenshot(path=f'{SHOTS}/m2_e01_{W}_tras_toque.png')
    # si el toque no hizo nada (capa), forzar el cambio de pestaña con un clic de código, como lo haría un toque que sí llega
    await pg.evaluate("()=>{const b=document.querySelector('.tabs [data-tab=debts]');b.click()}"); await esperar(pg, 800)
    z = await quieto(pg, 2)
    await pg.screenshot(path=f'{SHOTS}/m2_e01_{W}_tras_clic.png')
    await pg.evaluate("()=>{document.querySelector('.tabs [data-tab=progress]').click()}"); await esperar(pg, 1500)
    w = await quieto(pg, 2)
    await pg.screenshot(path=f'{SHOTS}/m2_e01_{W}_vuelta.png')
    r = {'paso2': foto(x), 'tras_toque': foto(y), 'tras_clic': foto(z), 'vuelta': foto(w), 'prob_vuelta': mide(w) if w['card'] else None, 'errores': errores_utiles(errs)}
    await ctx.close(); return r

@esc
async def e02_girar(b, W, H):
    """Progreso paso 3 (#fundTop) y PRO paso 2: girar a horizontal y volver."""
    ctx, pg, errs = await preparar(b, W, H, TIPS_TODOS)
    out = {}
    for tb, k in (('progress', 3), ('progress', 4), ('pro', 2), ('pro', 3)):
        await abrir_tour(pg, tb); x = await a_paso(pg, k)
        await pg.set_viewport_size({'width': H, 'height': W}); await esperar(pg, 900); y = await quieto(pg, 3)
        await pg.screenshot(path=f'{SHOTS}/m2_e02_{W}_{tb}{k}_horiz.png')
        await pg.set_viewport_size({'width': W, 'height': H}); await esperar(pg, 900); z = await quieto(pg, 3)
        await pg.screenshot(path=f'{SHOTS}/m2_e02_{W}_{tb}{k}_vuelta.png')
        out[f'{tb}{k}'] = {'antes': foto(x), 'prob_antes': mide(x), 'horiz': foto(y), 'prob_horiz': mide(y) if y['card'] else 'sin tarjeta',
                           'vuelta': foto(z), 'prob_vuelta': mide(z) if z['card'] else 'sin tarjeta', 'mismo_paso': x['n'] == z['n'] and x['sel'] == z['sel']}
        await pg.evaluate("()=>{if(tourI>=0)endTour(true)}"); await esperar(pg, 500)
    out['errores'] = errores_utiles(errs); await ctx.close(); return out

@esc
async def e03_recargar(b, W, H):
    """Recargar a medias: Progreso que salió solo (tips sin progress) en el paso 2, y el del PRO pendiente (S.proTour) en el paso 2."""
    out = {}
    tips = {'today': True, 'debts': True, 'money': True}
    ctx, pg, errs = await preparar(b, W, H, tips)
    await pg.click('.tabs [data-tab=progress]'); x = await espera_tour(pg)
    x = await siguiente(pg)
    await recargar(pg); await esperar(pg, 1500)
    y = await lee(pg)
    tab_tras = y['tab']
    if tab_tras != 'progress':
        await pg.click('.tabs [data-tab=progress]')
    z = await espera_tour(pg, 4)
    await pg.screenshot(path=f'{SHOTS}/m2_e03_{W}_prog_tras_recargar.png')
    out['progreso'] = {'paso_antes': foto(x), 'tab_tras_recargar': tab_tras, 'tras': foto(z) if z else None, 'prob': mide(z) if z else 'no volvió'}
    await ctx.close()
    ctx, pg, errs2 = await preparar(b, W, H, TIPS_TODOS)
    await pg.evaluate("()=>{S.proTour=1;save(true)}"); await pg.click('.tabs [data-tab=savings]')
    x = await espera_tour(pg); x2 = await siguiente(pg)
    await recargar(pg); await esperar(pg, 1200)
    t = (await lee(pg))['tab']
    if t != 'savings':
        await pg.click('.tabs [data-tab=savings]')
    z = await espera_tour(pg, 4)
    await pg.screenshot(path=f'{SHOTS}/m2_e03_{W}_pro_tras_recargar.png')
    out['pro'] = {'primero': foto(x) if x else None, 'paso_antes': foto(x2), 'tab_tras_recargar': t, 'tras': foto(z) if z else None, 'prob': mide(z) if z else 'no volvió'}
    # lo termino: ya no debe volver
    if z:
        while (await lee(pg))['card']:
            await siguiente(pg)
    await recargar(pg); await pg.click('.tabs [data-tab=savings]') if (await lee(pg))['tab'] != 'savings' else None
    out['pro']['tras_listo_y_recargar_sale'] = (await espera_tour(pg, 3.5)) is not None
    out['pro']['proTour_al_final'] = await pg.evaluate("()=>S.proTour")
    out['errores'] = errores_utiles(errs) + errores_utiles(errs2); await ctx.close(); return out

@esc
async def e04_hoja(b, W, H):
    """Tocar lo iluminado que abre una hoja: Progreso paso 3 «Agregué»; PRO paso 2 la cajita de Comida; PRO paso 3 «Cambiar montos».
    Al cerrar la hoja, el recorrido tiene que seguir en el paso siguiente (6l A, F2), en la pestaña correcta, sin capa pegada."""
    ctx, pg, errs = await preparar(b, W, H, TIPS_TODOS)
    out = {}
    for nombre, tb, k, sel in (('prog3_agregue', 'progress', 3, '#view [data-action=fund][data-k=add]'), ('pro2_comida', 'pro', 2, '#view #bgC_comida'), ('pro3_cambiar', 'pro', 3, '#view #bgEdit')):
        await abrir_tour(pg, tb); x = await a_paso(pg, k)
        c = await pg.evaluate("(s)=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+Math.min(r.height/2,20)]}", sel)
        if not c:
            out[nombre] = 'no está ' + sel; continue
        await tap_xy(pg, *c); await esperar(pg, 600)
        y = await lee(pg)
        await pg.screenshot(path=f'{SHOTS}/m2_e04_{W}_{nombre}_hoja.png')
        # cerrar como persona: atrás del navegador (lo mismo que el gesto de borde)
        await pg.evaluate("()=>history.back()"); await esperar(pg, 1500)
        z = await espera_tour(pg, 3)
        await pg.screenshot(path=f'{SHOTS}/m2_e04_{W}_{nombre}_tras.png')
        out[nombre] = {'paso': foto(x), 'tras_toque_hoja': y['sheet'], 'tras_toque': foto(y), 'tras_cerrar': foto(z) if z else foto(await lee(pg)), 'prob': mide(z) if z else 'no siguió'}
        await pg.evaluate("()=>{if(tourI>=0)endTour(true);closeSheet(true)}"); await esperar(pg, 600)
    out['errores'] = errores_utiles(errs); await ctx.close(); return out

@esc
async def e05_atras(b, W, H):
    """history.back a medias (Progreso paso 2 y PRO paso 2): cierra el recorrido; nada queda pegado; no sale de nuevo solo; la pestaña se queda o va a Hoy."""
    ctx, pg, errs = await preparar(b, W, H, TIPS_TODOS)
    out = {}
    for tb in ('progress', 'pro'):
        await abrir_tour(pg, tb); x = await a_paso(pg, 2)
        await pg.evaluate("()=>history.back()"); await esperar(pg, 1200)
        y = await lee(pg)
        await pg.screenshot(path=f'{SHOTS}/m2_e05_{W}_{tb}_tras_atras.png')
        await esperar(pg, 2500); z = await lee(pg)
        out[tb] = {'paso': foto(x), 'tras_atras': foto(y), 'tras_3s': foto(z)}
    # el PRO con S.proTour pendiente: atrás a medias, ¿vuelve solo al tocar Tu plata otra vez en esta sesión? ¿y tras recargar?
    await pg.evaluate("()=>{S.proTour=1;delete S.tourStep;save(true)}")
    await pg.evaluate("()=>document.querySelector('.tabs [data-tab=today]').click()"); await esperar(pg, 600)
    await pg.click('.tabs [data-tab=savings]'); a = await espera_tour(pg, 3)
    if a: await siguiente(pg)
    await pg.evaluate("()=>history.back()"); await esperar(pg, 1200)
    b1 = await lee(pg)
    await pg.evaluate("()=>document.querySelector('.tabs [data-tab=today]').click()"); await esperar(pg, 600)
    await pg.evaluate("()=>document.querySelector('.tabs [data-tab=savings]').click()")
    misma = await espera_tour(pg, 3)
    await recargar(pg)
    if (await lee(pg))['tab'] != 'savings':
        await pg.click('.tabs [data-tab=savings]')
    rec = await espera_tour(pg, 4)
    out['pro_pendiente'] = {'salio': bool(a), 'tras_atras': foto(b1), 'vuelve_misma_sesion': bool(misma), 'vuelve_tras_recargar': foto(rec) if rec else None}
    out['errores'] = errores_utiles(errs); await ctx.close(); return out

@esc
async def e06_ajustes_a_medias(b, W, H):
    """Con el del PRO abierto, abrir Ajustes desde el encabezado (si se puede tocar) y volver."""
    ctx, pg, errs = await preparar(b, W, H, TIPS_TODOS)
    await abrir_tour(pg, 'pro'); x = await a_paso(pg, 2)
    c = await pg.evaluate("()=>{const e=document.querySelector('header [data-action=settings]');if(!e)return null;const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}")
    if c: await tap_xy(pg, *c)
    y = await lee(pg)
    await pg.screenshot(path=f'{SHOTS}/m2_e06_{W}.png')
    r = {'paso': foto(x), 'tras_toque_ajustes': foto(y), 'errores': errores_utiles(errs)}
    await ctx.close(); return r

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for W, H in ((390, 844), (320, 568)):
            for n, f in ESC.items():
                if SOLO and n not in SOLO: continue
                try:
                    r = await f(b, W, H)
                except Exception as e:
                    r = {'excepcion': repr(e)[:500]}
                print(json.dumps({'caso': n, 'W': W, 'r': r}, ensure_ascii=False), flush=True)
        await b.close()

if __name__ == "__main__":
    asyncio.run(main())
