"""u14 · 6l S 6 (SW_APOYADO; T5 lo incluye): el consejo del recorrido no abre con un dedo en la pantalla. Abre al soltar el dedo, o a los 6 s aunque el
teléfono no avise que lo soltaste. Si al soltar lo iluminado quedó fuera, se trae (aquí «fuera» = ya no se ve entero: más de 20 px de su parte de arriba quedaron fuera de la pantalla). Con SW_APOYADO=false vuelve a lo de antes (abre aunque haya dedo).
Escena: primera vez en Deudas (S.tips.debts=false). Se toca la pestaña y enseguida un dedo queda apoyado en la página (eventos táctiles de verdad por CDP).
  a) dedo quieto 2,5 s → no abre; se suelta → abre en ≤ 2 s.
  b) dedo que no se suelta → abre entre 5,5 y 7,5 s después de tocar la pestaña.
  c) el dedo baja la página hasta que «Tu plan» (#planHead) queda fuera y se suelta → al abrir, lo iluminado está en la pantalla.
Solo Chromium: WebKit de Playwright no tiene dedo de verdad ni deja construir Touch (u09), y un touchstart sin dedos no prueba nada.
CONTROL: sin dedo, el consejo de Deudas abre solo en ≤ 2,5 s; y, con el consejo ya visto, el arrastre de c) deja «Tu plan» fuera (pasan con 1ab6204).
Falla con 1ab6204: abre a los ~0,7 s con el dedo apoyado, y SW_APOYADO no existe."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _tui import *

EST = lambda: estado(tres_deudas(), tips={'today': True, 'debts': False, 'money': True, 'progress': True})


# 12 oct (noche), spec punto 22 · el dedo se apoya donde no hay nada tocable: con una letra más ancha, (200, 420) caía sobre un botón,
# el «dedo» lo tocaba al soltarse, se abría una hoja y el consejo esperaba (lo correcto). Se busca el punto en la página, de 420 px hacia abajo.
NADA_TOCABLE = """(()=>{const toca=e=>!!e.closest('button,a,input,select,textarea,label,summary,[data-action],[role=button],[onclick],[contenteditable]');
  for(let y=420;y<=640;y+=10){const e=document.elementFromPoint(200,y);if(e&&!toca(e))return y;}return null;})()"""


async def dedo_en_nada(pg, R, clave):
    y = await pg.evaluate(NADA_TOCABLE)
    R['ok_dedo_sin_nada_tocable_' + clave] = y is not None   # si no hay punto libre, la prueba falla en vez de tocar un botón
    R['info_dedo_y_' + clave] = y
    return y if y is not None else 420


async def sigue_libre(pg, y, R, clave):
    # el diseño se puede mover después de tocar la pestaña: justo antes de soltar, lo que hay bajo el dedo tampoco es tocable
    libre = await pg.evaluate("(y)=>{const e=document.elementFromPoint(200,y);return !!e&&!e.closest('button,a,input,select,textarea,label,summary,[data-action],[role=button],[onclick],[contenteditable]')}", y)
    R['ok_dedo_sigue_sin_nada_tocable_' + clave] = libre


async def abre_en(pg, ms_max, paso=100):
    t0 = time.time()
    while (time.time() - t0) * 1000 < ms_max:
        if await recorrido_abierto(pg):
            return int((time.time() - t0) * 1000)
        await pg.wait_for_timeout(paso)
    return None


async def caso(nueva, motor):
    R = {}
    # CONTROL: sin dedo
    ctx, pg, errs = await nueva()
    await inyectar(pg, EST())
    await tocar(pg, '.tabs [data-tab=debts]', 0)
    R['ok_control_sin_dedo_abre'] = (await abre_en(pg, 2500)) is not None
    R['errores_control'] = errs; await ctx.close()
    # a) dedo quieto
    ctx, pg, errs = await nueva()
    await inyectar(pg, EST()); cs = await cdp(pg)
    await tocar(pg, '.tabs [data-tab=debts]', 0)
    y = await dedo_en_nada(pg, R, 'a')
    await cs.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': 200, 'y': y}]})
    t = await abre_en(pg, 2500)
    R['a_abrio_con_dedo_ms'] = t
    R['ok_a_no_abre_con_el_dedo'] = t is None
    await sigue_libre(pg, y, R, 'a')
    await cs.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
    t2 = await abre_en(pg, 2000)
    R['a_tras_soltar_ms'] = t2
    R['ok_a_abre_al_soltar'] = R['ok_a_no_abre_con_el_dedo'] and t2 is not None
    R['errores_a'] = errs; await ctx.close()
    # b) dedo que no avisa que se soltó
    ctx, pg, errs = await nueva()
    await inyectar(pg, EST()); cs = await cdp(pg)
    await tocar(pg, '.tabs [data-tab=debts]', 0); t0 = time.time()
    y = await dedo_en_nada(pg, R, 'b')
    await cs.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': 200, 'y': y}]})
    t = await abre_en(pg, 8000)
    R['b_abrio_ms_desde_la_pestana'] = int((time.time() - t0) * 1000) if t is not None else None
    R['ok_b_abre_a_los_6_s'] = t is not None and 5500 <= R['b_abrio_ms_desde_la_pestana'] <= 7500
    R['errores_b'] = errs; await ctx.close()
    # c) lo iluminado quedó fuera
    async def arrastrar(pg, cs):
        await cs.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': 200, 'y': 630}]})
        for i in range(1, 26):
            await cs.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': [{'x': 200, 'y': 630 - 24 * i}]})
            await pg.wait_for_timeout(30)
        await pg.wait_for_timeout(400)
        return await pg.evaluate("()=>{const e=document.querySelector('#planHead')||document.querySelector('#planCard');if(!e)return null;const r=e.getBoundingClientRect();return r.top<-20||r.bottom>innerHeight}")   # fuera: ya no se ve entero (más de 20 px de arriba quedaron fuera de la pantalla)
    # CONTROL de la escena: con el consejo ya visto, el mismo arrastre deja «Tu plan» fuera de la pantalla
    ctx, pg, errs = await nueva()
    await inyectar(pg, estado(tres_deudas())); cs = await cdp(pg)
    await tocar(pg, '.tabs [data-tab=debts]', 600)
    R['control_c_fuera'] = await arrastrar(pg, cs); R['control_c_pos'] = await pg.evaluate("()=>[scrollY,(document.querySelector('#planHead')||document.body).getBoundingClientRect().top]")
    R['ok_control_el_arrastre_deja_tu_plan_fuera'] = R['control_c_fuera'] is True
    await cs.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
    R['errores_control_c'] = errs; await ctx.close()
    ctx, pg, errs = await nueva()
    await inyectar(pg, EST()); cs = await cdp(pg)
    await tocar(pg, '.tabs [data-tab=debts]', 0)
    fuera = await arrastrar(pg, cs)
    abierto_antes = await recorrido_abierto(pg)
    await cs.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
    t = await abre_en(pg, 3000); await esperar(pg, 900)
    vis = await pg.evaluate("()=>{const e=typeof tourEl==='function'?tourEl():null;if(!e)return null;const r=e.getBoundingClientRect();return {top:r.top,bottom:r.bottom,ih:innerHeight}}")
    R['c'] = dict(fuera_al_soltar=fuera, abierto_antes_de_soltar=abierto_antes, abrio=t, iluminado=vis)
    R['ok_c_precondicion_quedo_fuera_con_el_dedo'] = fuera is True and not abierto_antes
    R['ok_c_al_abrir_lo_trae'] = R['ok_c_precondicion_quedo_fuera_con_el_dedo'] and t is not None and bool(vis) and vis['top'] >= 0 and vis['top'] < vis['ih'] - 60
    R['errores_c'] = errs; await ctx.close()
    # interruptor
    R['ok_SW_APOYADO_existe_en_true'] = interruptor('SW_APOYADO')
    copia = app_con('SW_APOYADO', False)
    if copia:
        app, base = copia
        ctx, pg, errs = await nueva(app=app)
        await inyectar(pg, EST(), base=base, app=app); cs = await cdp(pg)
        await tocar(pg, '.tabs [data-tab=debts]', 0)
        y = await dedo_en_nada(pg, R, 'sw')
        await cs.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': 200, 'y': y}]})
        R['ok_SW_APOYADO_false_abre_con_el_dedo'] = (await abre_en(pg, 2500)) is not None
        await cs.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
        R['errores_sw'] = errs; await ctx.close()
    else:
        R['ok_SW_APOYADO_false_abre_con_el_dedo'] = False
    return R

if __name__ == '__main__':
    correr('u14', caso)
