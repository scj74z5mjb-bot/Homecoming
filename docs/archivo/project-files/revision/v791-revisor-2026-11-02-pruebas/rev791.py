"""Revisión independiente de la v7.91 (pila de Hoy). Casos que la prueba del constructor/otro agente no cubre.
Uso: cd <repo>/pruebas && CHROME=... python3 <este archivo> ../app   [SOLO=caso,caso] [OUT=carpeta de fotos]
Imprime un JSON por caso. No es una prueba de regresión: es un guion de revisión, con lo que se vio."""
import asyncio, json, os, sys, re, io
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.environ['PRUEBAS'] + '/v791')
import pila as P  # noqa: E402
from pila import (abrir, est_n, leer, muestrear, muestras, resumen_copia, pagar_tarjeta, guardar_pago, esperar, cerrar_hojas, poner,  # noqa: E402
                  est, deuda, ir, desborde, esperado_mes, KEY_POR_DEFECTO, BASE)
from PIL import Image  # noqa: E402

OUT = os.environ.get('OUT', os.path.join(AQUI, 'fotos')); os.makedirs(OUT, exist_ok=True)
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
CH = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'


async def foto(pg, n, clip=None):
    await pg.screenshot(path=os.path.join(OUT, n + '.png'), clip=clip)


async def pila_medidas(pg):
    return await pg.evaluate("""()=>{const v=document.getElementById('view');const p=v.querySelector('.pila');if(!p)return null;
      const c=p.querySelector('.focus-card:not(.pila-out)'),b=c.querySelector('.pila-band'),bd=c.querySelector('.pila-body'),g=getComputedStyle(c);
      const r=c.getBoundingClientRect(),br=b?b.getBoundingClientRect():null,btn=c.querySelector('[data-action=pay]'),tabs=document.querySelector('.tabs');
      return {compacta:document.body.classList.contains('compacta'),iw:innerWidth,ih:innerHeight,card:{x:r.x,y:r.y,w:r.width,h:r.height},
        padT:g.paddingTop,padB:g.paddingBottom,marB:g.marginBottom,banda:br?{y:br.y,h:br.height,w:br.width,dy:br.y-r.y}:null,
        bodyPadB:bd?getComputedStyle(bd).paddingBottom:null,bodyPadT:bd?getComputedStyle(bd).paddingTop:null,
        boton:btn?{top:btn.getBoundingClientRect().top,bottom:btn.getBoundingClientRect().bottom}:null,tabsTop:tabs?tabs.getBoundingClientRect().top:null,
        lineas:(l=>l?Math.round(l.getBoundingClientRect().height/parseFloat(getComputedStyle(l).lineHeight)):null)(c.querySelector('.linea')),
        bordes:[...p.querySelectorAll('.pila-e')].map(e=>{const q=e.getBoundingClientRect();return {asoma:q.bottom-r.bottom,izq:q.left-r.left}}),
        pilaMarB:getComputedStyle(p).marginBottom,errs:null}}""")


async def pagar_y_muestrear(pg, monto=None, dur=2400, antes_guardar=None):
    await pagar_tarjeta(pg, monto)
    await muestrear(pg, dur)
    await guardar_pago(pg)
    if antes_guardar:
        await antes_guardar()
    D = await muestras(pg, dur)
    return D


# ---------- A. pago parcial desde la tarjeta: la copia dice «Pagado ✓» aunque el pago no quede completo
async def c_parcial(b):
    R = {}
    for k, monto, que in (('no_me_falta', 10000, 'no'), ('bajo_el_minimo', 1000, None), ('cerrar_pregunta', 10000, 'esc')):
        ctx, pg, errs = await abrir(b, 440, 956, est_n(3))
        await pg.emulate_media(reduced_motion='no-preference')
        a = await leer(pg)
        await pagar_tarjeta(pg, monto)
        await muestrear(pg, 3000)
        await guardar_pago(pg); await esperar(pg, 700)
        preg = await pg.locator('[data-action=pay-all][data-v="0"]').count()
        if que == 'no' and preg:
            await pg.click('[data-action=pay-all][data-v="0"]')
        elif que == 'esc' and preg:
            await pg.keyboard.press('Escape')
        await esperar(pg, 900)
        if k == 'no_me_falta':
            pass
        D = await muestras(pg, 3000)
        cp = resumen_copia(D['m'])
        d = await leer(pg)
        R[k] = {'pregunta_salio': preg, 'antes': {'nombre': a['nombre'], 'big': a['big'], 'bordes': len(a['bordes'])},
                'copia': {x: cp.get(x) for x in ('vista', 'pill', 'nom_copia', 'debajo', 'tx_max', 'ang_max')},
                'despues': {'nombre': d['nombre'], 'big': d['big'], 'bordes': len(d['bordes']), 'mp': d['mp']}, 'errores': errs}
        # lo que se ve: la copia con «Pagado ✓» sale y debajo queda LA MISMA deuda
        R[k]['HALLAZGO_misma_deuda_con_pagado'] = bool(cp.get('vista')) and d['nombre'] == a['nombre'] and bool(cp.get('pill'))
        await ctx.close()
    return R


# ---------- B. cambiar de pestaña en los 260 ms, durante la animación; render() de otro teléfono en medio; transition() en medio
async def c_interrumpir(b):
    R = {}
    for k, espera, accion in (('tab_antes_de_260', 40, 'tab'), ('tab_durante', 350, 'tab'), ('render_durante', 300, 'render'),
                              ('transition_durante', 300, 'transition'), ('tema_durante', 300, 'tema')):
        ctx, pg, errs = await abrir(b, 440, 956, est_n(3))
        await pg.emulate_media(reduced_motion='no-preference')
        await pagar_tarjeta(pg)
        await muestrear(pg, 2500)
        await guardar_pago(pg)
        await esperar(pg, espera)
        if accion == 'tab':
            await pg.click('.tabs [data-tab=debts]')
        elif accion == 'render':
            await pg.evaluate("()=>render(true)")
        elif accion == 'transition':
            await pg.evaluate("()=>transition(()=>render(true))")
        elif accion == 'tema':
            await pg.emulate_media(color_scheme='dark')
        D = await muestras(pg, 2500)
        cp = resumen_copia(D['m'])
        if accion == 'tab':
            await ir(pg, 'today')
        await esperar(pg, 400)
        x = await pg.evaluate("""()=>({out:document.querySelectorAll('.pila-out').length,anim:document.querySelectorAll('.pila-anim').length,
            focus:document.querySelectorAll('#view .focus-card').length,pilaArm:typeof pilaArm==='undefined'?'?':pilaArm,vt:window.__vt})""")
        L = await leer(pg)
        R[k] = {'copia': {y: cp.get(y) for y in ('vista', 'dura', 'n_max', 'debajo')}, 'queda': x, 'arriba': L['nombre'], 'id': L['id'], 'tema': L['tema'],
                'bordes': len(L['bordes']), 'errores': errs}
        await ctx.close()
    return R


# ---------- C. dos pagos seguidos rápidos desde la tarjeta
async def c_dos_seguidos(b):
    R = {}
    ctx, pg, errs = await abrir(b, 440, 956, est_n(3))
    await pg.emulate_media(reduced_motion='no-preference')
    await pagar_tarjeta(pg)
    await muestrear(pg, 4000)
    await guardar_pago(pg)
    await esperar(pg, 330)   # la hoja ya cerró (260 ms), la copia va saliendo
    abrio = await pagar_tarjeta(pg)
    await guardar_pago(pg)
    D = await muestras(pg, 4000)
    cp = resumen_copia(D['m'])
    await esperar(pg, 300)
    x = await pg.evaluate("()=>({out:document.querySelectorAll('.pila-out').length,anim:document.querySelectorAll('.pila-anim').length})")
    L = await leer(pg)
    R['segundo_abrio'] = abrio
    R['copia'] = {y: cp.get(y) for y in ('vista', 'n_max', 'dura', 'debajo')}
    R['queda'] = x; R['arriba'] = L['nombre']; R['bordes'] = len(L['bordes']); R['errores'] = errs
    R['max_copias_a_la_vez'] = max(s['nc'] for s in D['m'])
    await ctx.close()
    return R


# ---------- D. teclado y lector durante la salida; Safari viejo sin overflow:clip
async def c_teclado_safari(b):
    R = {}
    ctx, pg, errs = await abrir(b, 440, 956, est_n(3))
    await pg.emulate_media(reduced_motion='no-preference')
    await pagar_tarjeta(pg)
    await guardar_pago(pg); await esperar(pg, 300)
    focos = []
    for _ in range(8):
        await pg.keyboard.press('Tab'); await esperar(pg, 40)
        focos.append(await pg.evaluate("()=>{const a=document.activeElement;return {enCopia:!!a.closest('.pila-out'),tag:a.tagName,txt:(a.innerText||'').slice(0,20)}}"))
    R['tab_durante'] = focos
    R['foco_entro_en_la_copia'] = any(f['enCopia'] for f in focos)
    R['inert_soportado'] = await pg.evaluate("'inert' in HTMLElement.prototype")
    R['errores'] = errs
    await ctx.close()
    # Safari < 16 no conoce overflow:clip: se quita y se mide el ancho del documento durante la salida
    ctx, pg, errs = await abrir(b, 390, 844, est_n(3))
    await pg.emulate_media(reduced_motion='no-preference')
    await pg.add_style_tag(content='.pila.pila-anim{overflow-x:visible!important}')
    sop = await pg.evaluate("CSS.supports('overflow-x','clip')")
    await pagar_tarjeta(pg)
    await muestrear(pg, 2000)
    await guardar_pago(pg)
    D = await muestras(pg, 2000)
    R['sin_clip'] = {'chromium_soporta_clip': sop, 'desborde_ms': desborde(D['m'])[:4], 'sw_max': max(s['sw'] for s in D['m']), 'iw': D['m'][0]['iw'],
                     'html_overflow_x': await pg.evaluate("getComputedStyle(document.documentElement).overflowX+'/'+getComputedStyle(document.body).overflowX")}
    await ctx.close()
    return R


# ---------- E. medidas con la densidad compacta y normal: padding de la tarjeta, banda pegada arriba, «Ya pagué» con nombres largos, aviso, «1 ya pagado»
async def c_medidas(b):
    R = {}
    for W, H, k in ((320, 568, 'c320x568'), (390, 699, 'c390x699'), (390, 844, 'n390x844'), (440, 956, 'n440x956')):
        ctx, pg, errs = await abrir(b, W, H, est_n(3))
        m = await pila_medidas(pg)
        R[k] = m
        await foto(pg, f'medidas_{k}')
        await ctx.close()
    # 320×568: nombre largo (2 y 3 renglones), aviso de copia (bk) debajo, «1 ya pagado»
    for k, nombre, extra in (('largo2', 'Tarjeta Banco Nacional de Costa Rica', {}),
                             ('largo3', 'Tarjeta de crédito del Banco Nacional de Costa Rica Visa Oro', {}),
                             ('aviso_bk', 'Tarjeta Uno', {'bkAt': '2026-09-01T10:00:00.000Z', 'toured': True}),
                             ('un_pagado', 'Tarjeta Uno', {'pagado': 1})):
        e = est_n(3)
        e['debts'][0]['name'] = nombre
        if extra.get('pagado'):
            from _comun import pago
            e['payments'] = [pago('p1', 'a', '2026-10-27', 10000)]
            e['debts'][0]['balance'] = 40000
        else:
            e.update({x: y for x, y in extra.items()})
        ctx, pg, errs = await abrir(b, 320, 568, e)
        m = await pila_medidas(pg)
        L = await leer(pg)
        nud = await pg.evaluate("()=>{const n=document.querySelector('#view .nudge, #view [data-action=nudge-later]');if(!n)return null;const c=n.closest('section,.card,.focus-card')||n;const r=c.getBoundingClientRect();return {top:r.top,bottom:r.bottom}}")
        R['c320_' + k] = {'lineas_nombre': m['lineas'], 'boton': m['boton'], 'tabsTop': m['tabsTop'], 'sobra': m['tabsTop'] - m['boton']['bottom'] if m['boton'] else None,
                          'arriba': L['nombre'], 'puerta': L['puerta'], 'aviso': nud, 'errores': errs}
        await foto(pg, f'medidas_c320_{k}')
        await ctx.close()
    return R


# ---------- F. fotos para comparar con la maqueta (sample(), 440×956, DPR 3, día y noche), y de la pila con 1, 2 y 3 pendientes
async def c_fotos(b):
    R = {}
    for tema in ('light', 'dark'):
        ctx = await b.new_context(viewport={'width': 440, 'height': 956}, device_scale_factor=3, color_scheme=tema, service_workers='block',
                                 reduced_motion='reduce', locale='es-CR', timezone_id='America/Costa_Rica')
        pg = await ctx.new_page()
        await pg.clock.set_fixed_time('2026-11-02T10:00:00-06:00')
        await pg.goto(BASE + '/index.html'); await esperar(pg, 600)
        await pg.evaluate("()=>{const s=sample();s.theme='auto';s.toured=true;s.tips={today:true,debts:true,money:true,progress:true};localStorage.setItem(KEY,JSON.stringify(s));}")
        await pg.reload(); await pg.wait_for_function("()=>document.getElementById('view').children.length>0"); await esperar(pg, 900)
        await P.cerrar_recorrido(pg)
        await pg.evaluate("()=>{document.querySelectorAll('.toast,#toast').forEach(e=>e.classList.remove('on'))}")
        L = await leer(pg)
        m = await pila_medidas(pg)
        R[tema] = {'arriba': L['nombre'], 'id': L['id'], 'tema': L['tema'], 'bordes': len(L['bordes']), 'card': m['card'], 'banda': m['banda']}
        await foto(pg, f'sample_440_{tema}')
        r = m['card']
        y0 = max(0, r['y'] - 8); h = r['h'] + 40
        await foto(pg, f'sample_440_{tema}_pila', clip={'x': 0, 'y': y0, 'width': 440, 'height': h})
        # paso 2 del recorrido: la tarjeta iluminada
        await pg.evaluate("()=>{S.toured=false;S.tips={};save(true);}")
        await pg.evaluate("()=>startTour('today')"); await esperar(pg, 900)
        await pg.click('[data-action=tour-next]'); await esperar(pg, 900)
        await foto(pg, f'sample_440_{tema}_recorrido_paso2')
        await ctx.close()
    return R


# ---------- G. deudas viejas sin type; tema automático que cambia con la app abierta
async def c_tipo_y_tema(b):
    R = {}
    e = est()
    e['debts'] = [deuda('a', 'Tarjeta Uno', None, 50000, 10000, 3), deuda('b', 'Préstamo', None, 400000, 20000, 6), deuda('c', 'Mueble', None, 90000, 15000, 9)]
    for d in e['debts']:
        d.pop('type', None)
    e['budget'] = 60000
    ctx, pg, errs = await abrir(b, 440, 956, e)
    for i in range(3):
        L = await leer(pg)
        R[f'sin_type_{i}'] = {'nombre': L['nombre'], 'id': L['id'], 'tipo_app': await pg.evaluate("()=>debtType(S.debts.find(d=>d.id===document.querySelector('#view [data-action=pay]').dataset.id))")}
        await pagar_tarjeta(pg); await guardar_pago(pg); await esperar(pg, 800); await cerrar_hojas(pg)
    R['errores_tipo'] = errs
    await ctx.close()
    ctx, pg, errs = await abrir(b, 440, 956, est_n(3), tema='light', tema_app='auto')
    a = await leer(pg)
    await pg.emulate_media(color_scheme='dark'); await esperar(pg, 600)
    d = await leer(pg)
    R['tema_auto'] = {'antes': [a['id'], a['tema']], 'despues': [d['id'], d['tema']], 'errores': errs}
    await ctx.close()
    return R


CASOS = [('parcial', c_parcial), ('interrumpir', c_interrumpir), ('dos_seguidos', c_dos_seguidos), ('teclado_safari', c_teclado_safari),
         ('medidas', c_medidas), ('fotos', c_fotos), ('tipo_y_tema', c_tipo_y_tema)]


async def main():
    async with P.async_playwright() as p:
        b = await p.chromium.launch(executable_path=CH)
        for n, fn in CASOS:
            if SOLO and n not in SOLO:
                continue
            try:
                R = await fn(b)
            except Exception as ex:
                import traceback
                R = {'excepcion': repr(ex)[:300], 'traza': traceback.format_exc().splitlines()[-6:]}
            print(json.dumps({'caso': n, **R}, ensure_ascii=False, default=str)); sys.stdout.flush()
        await b.close()

asyncio.run(main())
