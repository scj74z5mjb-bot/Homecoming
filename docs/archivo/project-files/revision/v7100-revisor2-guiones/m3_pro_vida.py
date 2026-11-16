"""m3_pro_vida.py · revisor 2, v7.100: cuándo sale el recorrido del PRO (6az.4, 6az.5) con clics de verdad.
PRO prendido sin grupos → «Repartí lo básico en grupos» → montos → «Guardar» → Tu plata; variantes: ir a otra pestaña antes, recargar antes;
la segunda vez; PRO apagado y prendido; «Ver el recorrido otra vez» y saltar a medias; Comida en 0; nombres largos o con HTML."""
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rv import *
from _v7100 import est_base  # salario 1,150,000, lo básico 800,000, PRO prendido; tips todos vistos
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
MONT = {k: str(v) for k, v in MAQUETA_A.items()}

async def nueva(b, W=390, H=844, lang='es', tema='light', pegar=False, **k):
    ctx, pg, errs, BASE, KEY = await abrir1(b, W, H, tema, lang, pegar=pegar)
    e = est_base(lang=lang, theme=tema, **k)  # sin grp: PRO prendido sin grupos
    await poner(pg, BASE, KEY, e)
    return ctx, pg, errs

async def guarda(pg, montos=MONT, nombres=None):
    if await pg.evaluate("()=>tab") != 'savings':
        await pg.click('.tabs [data-tab=savings]'); await esperar(pg, 500)
    await pg.click('#view [data-action=bg-split]'); await esperar(pg, 800)
    for g, v in montos.items():
        await pg.fill('#bgA_' + g, v)
    for g, v in (nombres or {}).items():
        await pg.fill('#bgN_' + g, v)
    await pg.click('#sheet [data-action=bg-save]')

async def recorre(pg, x, tag=None):
    pasos = []
    while x and x['card'] and len(pasos) < 8:
        pasos.append({'tt': x['tourTab'], 'n': x['n'], 't': x['t'], 'sel': x['sel'], 'prob': mide(x), 'tap': x['tap']})
        if tag: await pg.screenshot(path=f"{SHOTS}/m3_{tag}_{len(pasos)}.png")
        x = await siguiente(pg)
    return pasos

ESC = {}
def esc(f):
    ESC[f.__name__] = f; return f

@esc
async def p01_primera(b):
    ctx, pg, errs = await nueva(b)
    await pg.click('.tabs [data-tab=savings]'); await esperar(pg, 500)
    hay_pegar = await pg.evaluate("()=>!!document.querySelector('.pf-paste,[data-action=pf-paste]')")
    await guarda(pg)
    x = await espera_tour(pg, 4)
    pasos = await recorre(pg, x, 'p01')
    st = await pg.evaluate("()=>({proTour:S.proTour,tips:S.tips,tourStep:S.tourStep||null})")
    await guarda(pg, {**MONT, 'casa': '290000', 'gustos': '100000'}); seg = await espera_tour(pg, 4)
    await recargar(pg); await pg.click('.tabs [data-tab=savings]'); rec = await espera_tour(pg, 4)
    r = {'pegar_visible_antes': hay_pegar, 'pasos': pasos, 'estado_tras_listo': st, 'segunda_vez_sale': bool(seg), 'tras_recargar_sale': bool(rec), 'errores': errores_utiles(errs)}
    await ctx.close(); return r

@esc
async def p02_otra_pestana_antes(b):
    ctx, pg, errs = await nueva(b)
    await guarda(pg); await esperar(pg, 150)
    await pg.click('.tabs [data-tab=progress]'); await esperar(pg, 300)
    en_prog = await espera_tour(pg, 3)
    await pg.click('.tabs [data-tab=today]'); en_hoy = await espera_tour(pg, 2.5)
    await pg.click('.tabs [data-tab=savings]'); x = await espera_tour(pg, 4)
    r = {'en_progreso': en_prog and en_prog['tourTab'], 'en_hoy': en_hoy and en_hoy['tourTab'], 'tu_plata': x and (x['tourTab'], x['n']), 'errores': errores_utiles(errs)}
    await ctx.close(); return r

@esc
async def p03_recargar_antes(b):
    ctx, pg, errs = await nueva(b)
    await guarda(pg); await esperar(pg, 100)
    await pg.reload(); await pg.wait_for_function("()=>document.getElementById('view').children.length>0"); await esperar(pg, 500)
    t = await pg.evaluate("()=>[tab,S.proTour]")
    if t[0] != 'savings': await pg.click('.tabs [data-tab=savings]')
    x = await espera_tour(pg, 4)
    r = {'tras_recargar': t, 'tu_plata': x and (x['tourTab'], x['n']), 'errores': errores_utiles(errs)}
    await ctx.close(); return r

@esc
async def p04_saltar_y_ver_otra_vez(b):
    ctx, pg, errs = await nueva(b)
    await guarda(pg); x = await espera_tour(pg, 4)
    await pg.click('#tourSkip'); await esperar(pg, 800)
    st = await pg.evaluate("()=>({proTour:S.proTour,tourStep:S.tourStep||null})")
    await pg.click('.tabs [data-tab=today]'); await esperar(pg, 300); await pg.click('.tabs [data-tab=savings]')
    vuelve = await espera_tour(pg, 3)
    # «¿Cómo funciona esta pantalla?» en Tu plata: el de Tu plata y después el del PRO
    await pg.evaluate("()=>window.scrollTo(0,document.documentElement.scrollHeight)"); await esperar(pg, 300)
    await pg.click('#view [data-action=tour][data-tt=savings]'); y = await espera_tour(pg)
    pasos = []
    while y and y['card'] and len(pasos) < 8:
        pasos.append((y['tourTab'], y['n'], y['sel'], mide(y)))
        y = await siguiente(pg)
        if not y['card']:
            z = await espera_tour(pg, 3); y = z
    # «Ver el recorrido otra vez» desde Ajustes, saltando el de Tu plata en el paso 1: ¿sale el del PRO?
    await pg.click('[data-action=settings]'); await esperar(pg, 800); await pg.click('[data-action=more]'); await esperar(pg, 800)
    await pg.click('[data-action=tour]:not([data-tt])'); h = await espera_tour(pg)
    hoy = []
    while h and h['card'] and h['tourTab'] == 'today':
        hoy.append(h['n']); h = await siguiente(pg)
    await esperar(pg, 800)
    await pg.evaluate("()=>{const b=document.querySelector('.tabs [data-tab=savings]');b.click()}"); s1 = await espera_tour(pg, 4)
    if s1: await pg.click('#tourSkip'); await esperar(pg, 700)
    pro_tras_saltar = await espera_tour(pg, 3)
    r = {'primero': x and x['n'], 'tras_saltar': st, 'vuelve_tras_saltar': bool(vuelve), 'como_funciona': pasos, 'ver_otra_vez_hoy': hoy,
         'tu_plata_tras_ver_otra_vez': s1 and (s1['tourTab'], s1['n']), 'pro_tras_saltar_tu_plata': pro_tras_saltar and (pro_tras_saltar['tourTab'], pro_tras_saltar['n']), 'errores': errores_utiles(errs)}
    await ctx.close(); return r

@esc
async def p05_ver_otra_vez_completo(b):
    """«Ver el recorrido otra vez» → Hoy (Listo) → Tu plata (Listo) → PRO: 3 pasos; luego en Progreso, Deudas sale lo suyo y nada del PRO."""
    ctx, pg, errs = await nueva(b, grp=grp_de(MAQUETA_A))
    await pg.click('[data-action=settings]'); await esperar(pg, 800); await pg.click('[data-action=more]'); await esperar(pg, 800)
    await pg.click('[data-action=tour]:not([data-tt])'); h = await espera_tour(pg)
    while h and h['card']:
        h = await siguiente(pg)
    await esperar(pg, 600)
    await pg.evaluate("()=>document.querySelector('.tabs [data-tab=savings]').click()"); s = await espera_tour(pg, 4)
    pasos = []
    while s and s['card'] and len(pasos) < 8:
        pasos.append((s['tourTab'], s['n'], s['sel'], mide(s)))
        s = await siguiente(pg)
        if not s['card']:
            s = await espera_tour(pg, 3)
    await pg.click('.tabs [data-tab=progress]'); pr = await espera_tour(pg, 4)
    r = {'tu_plata_y_pro': pasos, 'progreso_sale': pr and (pr['tourTab'], pr['n']), 'errores': errores_utiles(errs)}
    await ctx.close(); return r

@esc
async def p06_pro_apagado(b):
    """S.proTour pendiente con el PRO apagado: no sale; al prenderlo (Ajustes › Presupuesto PRO), sí, en Tu plata."""
    ctx, pg, errs = await nueva(b)
    await guarda(pg); await esperar(pg, 200)
    # apagar antes de que salga (tocar Ajustes enseguida)
    await pg.evaluate("()=>{S.pro.on=false;save(true);render()}"); await esperar(pg, 200)
    await pg.click('.tabs [data-tab=today]'); await esperar(pg, 300); await pg.click('.tabs [data-tab=savings]')
    apagado = await espera_tour(pg, 3)
    st = await pg.evaluate("()=>S.proTour")
    await pg.evaluate("()=>{S.pro.on=true;save(true);render()}"); await pg.click('.tabs [data-tab=today]'); await esperar(pg, 300); await pg.click('.tabs [data-tab=savings]')
    prendido = await espera_tour(pg, 4)
    r = {'apagado_sale': bool(apagado), 'pendiente': st, 'prendido_sale': prendido and (prendido['tourTab'], prendido['n']), 'errores': errores_utiles(errs)}
    await ctx.close(); return r

@esc
async def p07_comida0(b):
    ctx, pg, errs = await nueva(b)
    await guarda(pg, {**MONT, 'comida': '0', 'casa': '550000'}); x = await espera_tour(pg, 4)
    x2 = await siguiente(pg)
    late = await pg.evaluate("()=>[...document.querySelectorAll('.tour-tap')].map(e=>({p:e.parentElement.id,cls:e.parentElement.className}))")
    await pg.screenshot(path=f'{SHOTS}/m3_p07_comida0.png')
    r = {'paso2': (x2['n'], x2['sel'], x2['tap'], mide(x2)), 'late': late, 'errores': errores_utiles(errs)}
    await ctx.close()
    # Casa y Comida en 0: la primera cajita es Casa, sin monto: ¿qué ilumina y qué late?
    ctx, pg, errs = await nueva(b)
    await guarda(pg, {'casa': '0', 'comida': '0', 'pasajes': '400000', 'familia': '200000', 'gustos': '200000'}); x = await espera_tour(pg, 4)
    x2 = await siguiente(pg) if x else None
    await pg.screenshot(path=f'{SHOTS}/m3_p07_casa_comida0.png')
    r['casa_comida0'] = x2 and (x2['n'], x2['sel'], x2['tap'], mide(x2), await pg.evaluate("()=>{const e=document.querySelector('#view #bgCard .bg-caj .cajita');return e?e.id+' · '+e.innerText.replace(/\\s+/g,' ').slice(0,60):null}"))
    r['errores2'] = errores_utiles(errs)
    await ctx.close(); return r

@esc
async def p08_nombres(b):
    """Nombres largos (30 letras) y con HTML o comillas en «Cuánto va a cada grupo»: el recorrido no se rompe y nada se ejecuta."""
    out = {}
    for tag, nom in (('largo', {'comida': 'Supermercado y feria del barrio', 'casa': 'Alquiler, luz, agua e internet'}),
                     ('html', {'comida': '<img src=x onerror=window.__x=1>', 'casa': '"><b>x</b>'}),
                     ('comillas', {'comida': 'Tom & "Jerry" \'y\' ñandú', 'casa': '&lt;b&gt;'})):
        for W, H in ((320, 568), (390, 844)):
            ctx, pg, errs = await nueva(b, W, H)
            await guarda(pg, MONT, nom); x = await espera_tour(pg, 4)
            pasos = await recorre(pg, x, f'p08_{tag}_{W}')
            info = await pg.evaluate("()=>({x:window.__x||0,b:document.querySelectorAll('#bgCard b').length,img:document.querySelectorAll('#bgCard img[src=x]').length,grp:(S.pro.grp||[]).map(g=>g.n),txt:(document.querySelector('#bgCard')||{}).innerText})")
            info['txt'] = (info['txt'] or '').replace('\n', ' | ')[:300]
            out[f'{tag}_{W}'] = {'pasos': [(p['n'], p['sel'], p['prob']) for p in pasos], 'info': info, 'errores': errores_utiles(errs)}
            await ctx.close()
    return out

@esc
async def p09_sin_tips(b):
    """Antes de terminar el recorrido de Hoy (S.toured falso, S.tips sin poner; se cerró con atrás): guardar los grupos. ¿Sale el del PRO antes que el de Tu plata y el de Hoy?"""
    ctx, pg, errs = await nueva(b, toured=False, tips=None)
    await pg.evaluate("()=>{delete S.tips;S.toured=false;S.tourStep={t:'today',i:1};save(true)}"); await recargar(pg)
    h = await espera_tour(pg, 3)
    if h: await pg.evaluate("()=>history.back()"); await esperar(pg, 900)
    await guarda(pg); x = await espera_tour(pg, 4)
    st0 = await pg.evaluate("()=>JSON.stringify(S.tourStep||null)")
    x2 = await siguiente(pg) if x else None
    st1 = await pg.evaluate("()=>JSON.stringify(S.tourStep||null)")
    await pg.evaluate("()=>history.back()"); await esperar(pg, 900)
    st2 = await pg.evaluate("()=>JSON.stringify(S.tourStep||null)")
    await recargar(pg); await esperar(pg, 1200); hoy = await espera_tour(pg, 3)
    r = {'hoy_salio': h and h['tourTab'], 'tourStep_antes_de_guardar': st0, 'tras_guardar': x and (x['tourTab'], x['n']), 'tourStep_paso2_pro': st1, 'tourStep_tras_atras': st2,
         'tras_recargar_vuelve_hoy': hoy and (hoy['tourTab'], hoy['n']), 'tips': await pg.evaluate("()=>S.tips||null"), 'toured': await pg.evaluate("()=>S.toured"), 'errores': errores_utiles(errs)}
    await ctx.close(); return r

@esc
async def p10_borrar_todo(b):
    """S.proTour pendiente y «Borrar todo»: lo pendiente se va (6az.5)."""
    ctx, pg, errs = await nueva(b)
    await pg.evaluate("()=>{S.pro.grp=null;delete S.pro.grp;save(true)}")
    await guarda(pg); await esperar(pg, 100)
    a = await pg.evaluate("()=>S.proTour")
    await pg.evaluate("()=>{const f=[...Object.getOwnPropertyNames(window)].filter(n=>/^(wipe|eraseAll|borrarTodo|resetAll)/.test(n));return f}")
    r = {'antes': a}
    # buscar la acción de borrar todo
    r['acciones'] = await pg.evaluate("()=>[...new Set([...document.querySelectorAll('[data-action]')].map(e=>e.dataset.action))].filter(a=>/wipe|erase|reset|borr/i.test(a))")
    await ctx.close(); return r

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for n, f in ESC.items():
            if SOLO and n not in SOLO: continue
            try:
                r = await f(b)
            except Exception as e:
                r = {'excepcion': repr(e)[:600]}
            print(json.dumps({'caso': n, 'r': r}, ensure_ascii=False), flush=True)
        await b.close()

if __name__ == '__main__':
    asyncio.run(main())
