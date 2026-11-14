"""arreglos.py · prueba independiente de la v7.90 (spec «## 6ah, v7.90 · Arreglos de la ronda adversarial P059»), un caso por punto:
b1–b5 (6ah.1, hojas) y d1–d5 (6ah.2, lo que entra). Cada caso trae controles (`ok_control_*`) que pasan con la v7.89 y con la v7.90, para ver
que la prueba mide lo que dice; los otros `ok_*` son el arreglo y fallan con la v7.89.

  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python pruebas/v790/arreglos.py [carpeta-de-la-app]   # SOLO=b1 corre uno
  cd pruebas && FONTCONFIG_FILE=$PWD/letra-angosta.conf python v790/arreglos.py ../app                             # con la letra angosta

Regla 12: la escribió quien no construye la v7.90, desde el texto de 6ah, sin ver el código que arregla. Supuestos y lecturas en LEEME.md.
Reloj fijo (28 oct 2026, 10:00 en Costa Rica), reducir movimiento, toques de verdad (CDP). No comprobado en iPhone.
"""
import os as _o_pegar  # v7.100 (spec 6az.8): «Pegar lo del banco» escondido en la beta; esta prueba lo enciende con window.HC_PEGAR
for _k in ('V764_INIT', 'V780_INIT', 'V790_INIT'):
    _o_pegar.environ.setdefault(_k, _o_pegar.path.join(_o_pegar.path.dirname(_o_pegar.path.abspath(__file__)), *(['..'] if _o_pegar.path.basename(_o_pegar.path.dirname(_o_pegar.path.abspath(__file__))) != 'pruebas' else []), 'pegar_init.js'))
import asyncio, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v790 import (ANCHOS, CLAVE_NOMBRE, Dedos, KEY_POR_DEFECTO, abrir, cifra, correr, diccionario, est, esperar, gasto, gastos_casa,  # noqa: E402
                   grp_de, hoja, js, MAQUETA_A, ok, pegar, restaurar, tu_plata, v789, valor)

LARGO = ('BAC Credomatic: Transaccion aprobada por CRC 12,500.00 en AUTOMERCADO ESCAZU el 28/10/2026 a las 10:01. '
         'Tarjeta ****1234. Si no reconoce esta transaccion llame al 2295-9797. ') * 4


async def cerrar_todo(pg):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}}"); await esperar(pg, 350)


# ================================================================ b1 · Deslizar adentro no cierra
async def abrir_pegar(b, W, H, texto, abajo=True):
    ctx, pg, errs = await abrir(b, W, H, est(), portapapeles=True)
    await tu_plata(pg)
    await pg.locator('[data-action=pf-paste]').first.scroll_into_view_if_needed()
    await pg.click('[data-action=pf-paste]'); await esperar(pg, 600)
    await pegar(pg, '#pfTxt', texto)
    # como queda al pegar: el cursor al final y el cuadro deslizado hasta abajo (o arriba del todo, para el control)
    await pg.evaluate("(abajo)=>{const t=document.getElementById('pfTxt');t.focus();const n=t.value.length;t.setSelectionRange(n,n);t.scrollTop=abajo?t.scrollHeight:0}", abajo)
    await esperar(pg, 250)
    await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()")
    await esperar(pg, 150)
    m = await pg.evaluate("()=>{const t=document.getElementById('pfTxt'),r=t.getBoundingClientRect();return {x:r.left+r.width/2,y:r.top+30,top:r.top,h:r.height,sh:t.scrollHeight,ch:t.clientHeight,st:t.scrollTop,len:t.value.length}}")
    return ctx, pg, errs, m


async def arrastra_y_vuelve(pg, x, y, dy=200):
    """v7.100 · spec 6aw.2 a: una hoja con algo escrito sigue al dedo y al soltar vuelve a su lugar (no se cierra). Un dedo baja dy px desde (x, y);
    se lee dónde está la hoja a la mitad y al final del gesto, con el dedo abajo. Devuelve cuánto bajó la hoja con el dedo (movio), si quedó abierta
    y cuánto quedó corrida de donde estaba (vuelve, px). El control pide movio > 20 (el gesto de verdad arrastra la hoja: si no la mueve, el control
    no sirve y falla) y después abierta y de vuelta (≤ 3 px)."""
    h0 = await hoja(pg)
    lect = await Dedos(pg).gesto([(1, x, y, x, y + dy)], pasos=14, leer=lambda: hoja(pg))
    await esperar(pg, 800)
    h1 = await hoja(pg)
    movio = round(max(z['top'] - h0['top'] for z in lect), 1) if lect else None
    return {'movio': movio, 'abierta': h1['abierta'], 'vuelve': round(abs(h1['top'] - h0['top']), 1) if h1['abierta'] else None, 'top_antes': h0['top']}


def bien_arrastrada(a):
    return a['movio'] is not None and a['movio'] > 20 and a['abierta'] and a['vuelve'] is not None and a['vuelve'] <= 3


async def b1(b):
    R = {'errores': []}
    for W, H in ANCHOS:
        t = f'{W}x{H}'
        # el arreglo: texto largo, el cuadro abajo del todo (puede subir), el dedo empieza adentro y baja 130 px
        ctx, pg, errs, m = await abrir_pegar(b, W, H, LARGO)
        h0 = await hoja(pg)
        ok(R, f'control_{t}_cuadro_puede_subir', m['sh'] > m['ch'] + 40 and m['st'] > 40, m)
        ok(R, f'control_{t}_hoja_de_abajo', h0['abierta'] and not h0['full'], h0)
        d = Dedos(pg)
        lect = await d.gesto([(1, m['x'], m['y'], m['x'], m['y'] + 130)], pasos=14, leer=lambda: hoja(pg))
        await esperar(pg, 800)
        h1 = await hoja(pg)
        t1 = await pg.evaluate("()=>{const t=document.getElementById('pfTxt');return t?{len:t.value.length,st:t.scrollTop}:null}")
        movio = max(abs(x['top'] - h0['top']) for x in lect) if lect else None
        ok(R, f'{t}_hoja_no_se_cierra', h1['abierta'], h1)
        ok(R, f'{t}_hoja_no_se_mueve', movio is not None and movio <= 3, {'px': movio})
        ok(R, f'{t}_lo_escrito_se_queda', bool(t1) and t1['len'] == m['len'], t1)
        ok(R, f'{t}_el_cuadro_se_desliza', bool(t1) and t1['st'] < m['st'] - 20, {'antes': m['st'], 'despues': t1})
        R['errores'] += errs; await ctx.close()

        # control: el mismo gesto con un texto corto (el cuadro no se desliza) es arrastrar la hoja. v7.100 · spec 6aw.2 a: con algo escrito (lo pegado)
        # la hoja sigue al dedo y al soltar vuelve a su lugar, ya no se cierra
        ctx, pg, errs, m = await abrir_pegar(b, W, H, 'Compra ₡1,000 en SODA')
        a = await arrastra_y_vuelve(pg, m['x'], m['y'])
        ok(R, f'control_{t}_corto_arrastra_y_vuelve', bien_arrastrada(a), {**a, 'cuadro': m})
        R['errores'] += errs; await ctx.close()

        # control: texto largo pero el cuadro ya arriba del todo: arrastrar desde adentro arrastra la hoja («cuando eso ya está arriba del todo»);
        # v7.100 · spec 6aw.2 a: con lo pegado, vuelve a su lugar en vez de cerrarse
        ctx, pg, errs, m = await abrir_pegar(b, W, H, LARGO, abajo=False)
        a = await arrastra_y_vuelve(pg, m['x'], m['y'])
        ok(R, f'control_{t}_arriba_del_todo_arrastra_y_vuelve', m['st'] == 0 and bien_arrastrada(a), {**a, 'cuadro': m})
        R['errores'] += errs; await ctx.close()

        # control: texto largo, cuadro abajo, pero el dedo empieza fuera del cuadro (el título de la hoja): se cierra
        ctx, pg, errs, m = await abrir_pegar(b, W, H, LARGO)
        y = await pg.evaluate("()=>{const h=document.querySelector('#sheetBody h3,#sheetBody h2');const r=(h||document.getElementById('sheet')).getBoundingClientRect();return r.top+r.height/2}")
        ok(R, f'control_{t}_titulo_fuera_del_cuadro', y < m['top'] - 4, {'y': y, 'cuadro': m['top']})
        a = await arrastra_y_vuelve(pg, W / 2, y)
        ok(R, f'control_{t}_desde_afuera_arrastra_y_vuelve', bien_arrastrada(a), a)   # v7.100 · spec 6aw.2 a: antes se cerraba
        R['errores'] += errs; await ctx.close()

    # control del método: con nada encima, un dedo que baja dentro de un cuadro que se desliza lo desliza (CDP produce el deslizamiento de verdad)
    ctx, pg, errs = await abrir(b, 440, 956, est())
    await pg.evaluate("""(t)=>{const a=document.createElement('textarea');a.id='v790ta';a.value=t;a.style.cssText='position:fixed;left:20px;top:200px;width:300px;height:120px;z-index:99999;font-size:16px';
      document.body.appendChild(a);a.scrollTop=a.scrollHeight}""", LARGO)
    st0 = await pg.evaluate("()=>document.getElementById('v790ta').scrollTop")
    await Dedos(pg).gesto([(1, 170, 230, 170, 360)], pasos=14)
    await esperar(pg, 600)
    st1 = await pg.evaluate("()=>document.getElementById('v790ta').scrollTop")
    ok(R, 'control_metodo_cdp_desliza_un_cuadro', st0 > 40 and st1 < st0 - 20, {'antes': st0, 'despues': st1})
    await pg.evaluate("()=>document.getElementById('v790ta').remove()")
    R['errores'] += errs; await ctx.close()
    return R


# ================================================================ b2 · Dos dedos no cierran
HOJAS_B2 = {
    'ya_pague': "()=>{tab='today';render(true);shPay('d1',25000)}",
    'casa': "()=>{tab='savings';render(true);shBgGroup('casa')}",
    'lo_basico': "()=>{shEss()}",
}


async def b2(b):
    R = {'errores': []}
    for W, H in ANCHOS:
        for nom, abrir_js in HOJAS_B2.items():
            for gesto in ('pellizco', 'dos_bajan', 'segundo_a_mitad', 'un_dedo'):
                t = f'{W}x{H}_{nom}_{gesto}'
                ctx, pg, errs = await abrir(b, W, H, est())
                await js(pg, abrir_js, 800)
                escrito = None
                if nom == 'casa':
                    await pg.click('#bgAmt'); await pg.keyboard.type('15000'); escrito = await valor(pg, '#bgAmt')
                await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()"); await esperar(pg, 200)
                h0 = await hoja(pg)
                if gesto == 'pellizco':
                    ok(R, f'control_{W}x{H}_{nom}_hoja_de_abajo', h0['abierta'] and not h0['full'], h0)
                r = await pg.evaluate("()=>{const r=document.getElementById('sheet').getBoundingClientRect();return {top:r.top,bottom:r.bottom}}")
                cx = W / 2; cy = r['top'] + min(140, (r['bottom'] - r['top']) / 2)
                d = Dedos(pg)
                if gesto == 'pellizco':        # acercar: un dedo baja 120 px, el otro sube 120 px
                    lect = await d.gesto([(1, cx - 30, cy + 10, cx - 70, cy + 130), (2, cx + 30, cy - 10, cx + 70, cy - 130)], leer=lambda: hoja(pg))
                    movio = max(abs(x['top'] - h0['top']) for x in lect)
                elif gesto == 'dos_bajan':     # dos dedos que bajan juntos 160 px
                    lect = await d.gesto([(1, cx - 40, cy, cx - 40, cy + 160), (2, cx + 40, cy, cx + 40, cy + 160)], leer=lambda: hoja(pg))
                    movio = max(abs(x['top'] - h0['top']) for x in lect)
                elif gesto == 'segundo_a_mitad':   # un dedo baja 40 px, entra el segundo y los dos bajan 120 px más
                    await d.mandar('touchStart', [(1, (cx, cy))])
                    for k in range(1, 5):
                        await d.mandar('touchMove', [(1, (cx, cy + 10 * k))]); await asyncio.sleep(0.016)
                    await d.mandar('touchStart', [(1, (cx, cy + 40)), (2, (cx + 60, cy + 40))])
                    al_entrar = (await hoja(pg))['top']
                    peor = al_entrar
                    for k in range(1, 13):
                        await d.mandar('touchMove', [(1, (cx, cy + 40 + 10 * k)), (2, (cx + 60, cy + 40 + 10 * k))]); await asyncio.sleep(0.016)
                        if k in (6, 12):
                            peor = max(peor, (await hoja(pg))['top'])
                    await d.mandar('touchEnd', [])
                    movio = peor - al_entrar
                elif escrito is not None:      # control: un dedo que baja 200 px arrastra la hoja; v7.100 · spec 6aw.2 a: con el monto escrito, vuelve a su lugar
                    arr = await arrastra_y_vuelve(pg, cx, cy)
                    movio = None
                else:                          # control: un dedo que baja 200 px arrastra la hoja y la cierra («Gestos»; sin nada escrito, 6aw.2 a: como hoy)
                    await d.gesto([(1, cx, cy, cx, cy + 200)], pasos=14)
                    movio = None
                await esperar(pg, 900)
                h1 = await hoja(pg)
                if gesto == 'un_dedo' and escrito is not None:
                    ok(R, f'control_{t}_arrastra_y_vuelve', bien_arrastrada(arr) and await valor(pg, '#bgAmt') == escrito, {**arr, 'escrito': escrito})
                elif gesto == 'un_dedo':
                    ok(R, f'control_{t}_cierra', not h1['abierta'], h1)
                else:
                    ok(R, f'{t}_no_se_cierra', h1['abierta'], h1)
                    ok(R, f'{t}_no_se_arrastra', movio is not None and movio <= 3, {'px': movio})
                    if escrito is not None:
                        ok(R, f'{t}_lo_escrito_se_queda', h1['abierta'] and await valor(pg, '#bgAmt') == escrito, {'antes': escrito})
                R['errores'] += errs; await ctx.close()
    return R


# ================================================================ b3 · Al volver, lo escrito se queda
async def b3(b):
    R = {'errores': []}
    for (W, H), lang in ((ANCHOS[0], 'es'), (ANCHOS[1], 'en')):
        for via in ('listo', 'atras', 'arrastrar', 'lista_atras', 'quitar', 'cambiar_grupo'):
            t = f'{W}x{H}_{lang}_{via}'
            ctx, pg, errs = await abrir(b, W, H, est(lang=lang, gastos=gastos_casa()))
            D = await diccionario(pg)
            casa = D[lang]['g_casa']
            await tu_plata(pg)
            await pg.locator('#bgCard [data-g="casa"]').scroll_into_view_if_needed()
            await pg.click('#bgCard [data-g="casa"]'); await esperar(pg, 600)
            await pg.click('#bgAmt'); await pg.keyboard.type('15000'); await esperar(pg, 100)
            escrito = await valor(pg, '#bgAmt')
            antes = await pg.evaluate("()=>(document.querySelector('#sheetBody .bg-left')||{}).innerText||''")
            if via == 'lista_atras':
                await pg.click('#sheetBody [data-action="bg-list"]'); await esperar(pg, 700)
                arriba = await hoja(pg); arriba['sin_campo'] = await pg.locator('#bgAmt').count() == 0
                await pg.go_back(); await esperar(pg, 900)
            else:
                # el gasto más nuevo de «Lo último» (₡9,000; en «quitar», el segundo: ₡20,000)
                n = 1 if via == 'quitar' else 0
                await pg.locator('#sheetBody [data-action="pf-g"]').nth(n).click(); await esperar(pg, 700)
                arriba = await hoja(pg); arriba['sin_campo'] = await pg.locator('#bgAmt').count() == 0
                if via == 'listo':
                    await pg.click('#sheetBody [data-action="sheet-back"]')
                elif via == 'atras':
                    await pg.go_back()
                elif via == 'arrastrar':
                    r = await pg.evaluate("()=>{const h=document.querySelector('#sheetBody h3,#sheetBody h2')||document.getElementById('sheet');const r=h.getBoundingClientRect();return {y:r.top+r.height/2}}")
                    await Dedos(pg).gesto([(1, W / 2, r['y'], W / 2, r['y'] + 220)], pasos=14)
                elif via == 'quitar':
                    await pg.click('#sheetBody [data-action="pf-rm"]'); await esperar(pg, 500)
                    await pg.click('#confirmYes')
                elif via == 'cambiar_grupo':        # el gasto de ₡9,000 pasa a Comida: a Casa le quedan ₡230,000
                    await pg.click('#sheetBody [data-action="pf-k"] >> nth=1'); await esperar(pg, 300)
                    await pg.click('#sheetBody [data-action="sheet-back"]')
                await esperar(pg, 900)
            h = await hoja(pg)
            v = await valor(pg, '#bgAmt')
            ok(R, f'control_{t}_encima_otra_hoja', arriba['abierta'] and arriba['sin_campo'], arriba)
            ok(R, f'control_{t}_vuelve_a_casa', h['abierta'] and h['titulo'].endswith(casa) and v is not None, h)
            ok(R, f'{t}_lo_escrito_se_queda', v == escrito, {'escrito': escrito, 'al_volver': v})
            despues = await pg.evaluate("()=>(document.querySelector('#sheetBody .bg-left')||{}).innerText||''")
            quedan = {'quitar': '₡241,000', 'cambiar_grupo': '₡230,000'}.get(via, '₡221,000')
            ok(R, f'control_{t}_numero_al_dia', quedan in despues and '₡221,000' in antes, {'antes': antes, 'despues': despues})
            R['errores'] += errs; await ctx.close()

    # control (ya pasaba en la v7.89): «Cuánto va a cada grupo» › color › «Listo» conserva el monto escrito
    ctx, pg, errs = await abrir(b, 440, 956, est())
    await tu_plata(pg)
    await pg.locator('#bgEdit').scroll_into_view_if_needed(); await pg.click('#bgEdit'); await esperar(pg, 700)
    await pg.fill('#bgA_casa', ''); await pg.click('#bgA_casa'); await pg.keyboard.type('310000')
    await pg.click('#sheetBody [data-action="bg-color"][data-g="casa"]'); await esperar(pg, 700)
    await pg.click('#sheetBody [data-action="bg-c-ok"]'); await esperar(pg, 900)
    ok(R, 'control_reparto_color_conserva', cifra(await valor(pg, '#bgA_casa')) == 310000, await valor(pg, '#bgA_casa'))
    R['errores'] += errs; await ctx.close()

    # solo información (ver LEEME, ambigüedad A3): «Pegar lo del banco» sin monto abre «Anotar a mano» encima; al volver, ¿el cuadro trae lo pegado?
    ctx, pg, errs = await abrir(b, 440, 956, est(), portapapeles=True)
    await tu_plata(pg)
    await pg.locator('[data-action=pf-paste]').first.scroll_into_view_if_needed(); await pg.click('[data-action=pf-paste]'); await esperar(pg, 600)
    await pegar(pg, '#pfTxt', 'Hola, nos vemos mañana')
    await pg.click('#sheet [data-action=pf-paste-add]'); await esperar(pg, 700)
    encima = await pg.locator('#pfAmt').count() > 0
    await pg.go_back(); await esperar(pg, 900)
    R['info_pegar_sin_monto'] = {'abrio_anotar_a_mano': encima, 'cuadro_al_volver': await valor(pg, '#pfTxt')}
    R['errores'] += errs; await ctx.close()
    return R


# ================================================================ b4 · Al volver, la pantalla no salta
async def b4(b):
    R = {'errores': []}
    for W, H in ((320, 568), (440, 560), (440, 956)):
        for via in ('listo', 'atras'):
            t = f'{W}x{H}_{via}'
            ctx, pg, errs = await abrir(b, W, H, est())
            await tu_plata(pg)
            await pg.locator('#bgEdit').scroll_into_view_if_needed(); await pg.click('#bgEdit'); await esperar(pg, 900)
            f0 = await pg.evaluate("()=>document.activeElement&&document.activeElement.id")
            ok(R, f'control_{t}_primera_vez_foco_en_el_primer_campo', f0 == 'bgA_casa', f0)
            await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()")
            await pg.evaluate("()=>{const s=document.getElementById('sheet');s.scrollTop=s.scrollHeight}"); await esperar(pg, 400)
            LEE = """()=>{const s=document.getElementById('sheet'),c=document.querySelector('#sheetBody [data-action=bg-color][data-g=gustos]');
              const a=document.activeElement;return {st:s.scrollTop,max:s.scrollHeight-s.clientHeight,top:c?Math.round(c.getBoundingClientRect().top):null,
              winY:scrollY,vv:window.visualViewport?Math.round(visualViewport.offsetTop):0,foco_circulo:!!(a&&a.closest&&a.closest('[data-action=bg-color][data-g=gustos]')),
              foco:a?(a.id||a.getAttribute('data-action')||a.tagName)+(a.getAttribute('data-g')?':'+a.getAttribute('data-g'):''):null}}"""
            a0 = await pg.evaluate(LEE)
            await pg.click('#sheetBody [data-action="bg-color"][data-g="gustos"]'); await esperar(pg, 800)
            enc = await hoja(pg)
            ok(R, f'control_{t}_abre_el_color', await pg.locator('#sheetBody [data-action="bg-c-ok"]').count() == 1 and enc['abierta'], enc)
            await pg.click('#sheetBody [data-action="bg-c"][data-c="verde"]'); await esperar(pg, 300)
            if via == 'listo':
                await pg.click('#sheetBody [data-action="bg-c-ok"]')
            else:
                await pg.go_back()
            muestras = []
            for ms in (450, 400, 500):
                await esperar(pg, ms); muestras.append(await pg.evaluate(LEE))
            ok(R, f'control_{t}_vuelve_al_reparto', await pg.locator('#bgA_casa').count() == 1, muestras[-1])
            salto = max(max(abs((m['top'] or 0) - (a0['top'] or 0)), abs(m['st'] - a0['st'])) for m in muestras)
            ok(R, f'{t}_queda_en_el_mismo_lugar', salto <= 2, {'antes': a0, 'despues': muestras})
            ok(R, f'{t}_la_pantalla_no_se_mueve', all(m['winY'] == a0['winY'] and m['vv'] == a0['vv'] for m in muestras), muestras)
            ok(R, f'{t}_foco_en_el_circulo_de_gustitos', muestras[-1]['foco_circulo'], muestras[-1]['foco'])
            R[f'info_{t}'] = {'scroll_antes': a0['st'], 'scroll_max': a0['max'], 'scroll_despues': [m['st'] for m in muestras]}
            R['errores'] += errs; await ctx.close()
    return R


# ================================================================ b5 · El tema del teléfono no borra lo escrito
def solo_cifras(v):
    return re.sub(r'[^\d]', '', v or '')


async def b5(b):
    R = {'errores': []}
    for W, H in ANCHOS:
        for como in ('sistema', 'sistema_vuelta', 'boton'):
            # Armá tu plan, paso de las deudas, con nombre y saldo escritos sin guardar
            t = f'{W}x{H}_wiz_{como}'
            ctx, pg, errs = await abrir(b, W, H, est(debts=[], planDone=False), tema='dark' if como == 'sistema_vuelta' else 'light', tema_app='auto')
            await js(pg, "()=>wizOpen()", 800)
            await pg.locator('#view [data-action="wiz-next"]').first.click(); await esperar(pg, 700)
            await pg.fill('#wName', 'Tarjeta Prueba'); await pg.click('#wBal'); await pg.keyboard.type('250000'); await esperar(pg, 100)
            antes = await pg.evaluate("()=>({dark:isDark(),step:wiz&&wiz.step})")
            if como == 'boton':
                await pg.locator('header [data-action=theme]').first.click()
            else:
                await pg.emulate_media(color_scheme='light' if como == 'sistema_vuelta' else 'dark')
            await esperar(pg, 900)
            r = await pg.evaluate("()=>({dark:isDark(),step:wiz&&wiz.step,n:(document.getElementById('wName')||{}).value,b:(document.getElementById('wBal')||{}).value})")
            ok(R, f'control_{t}_cambio_el_tema', r['dark'] != antes['dark'], {'antes': antes, 'despues': r})
            ok(R, f'control_{t}_sigue_en_el_paso', r['step'] == antes['step'], {'antes': antes, 'despues': r})
            pre = 'control_' if como == 'boton' else ''
            ok(R, f'{pre}{t}_nombre_se_queda', r['n'] == 'Tarjeta Prueba', r)
            ok(R, f'{pre}{t}_saldo_se_queda', solo_cifras(r['b']) == '250000', r)
            R['errores'] += errs; await ctx.close()
        # una hoja: Casa con «¿Cuánto gastaste?» escrito, y el formulario de una deuda con nombre y saldo cambiados
        for nom, abrir_js, campos in (('casa', "()=>{tab='savings';render(true);shBgGroup('casa')}", [('#bgAmt', '15000')]),
                                      ('deuda', "()=>shDebt('d1')", [('#dName', 'Tarjeta Nueva'), ('#dBal', '410000')])):
            t = f'{W}x{H}_hoja_{nom}'
            ctx, pg, errs = await abrir(b, W, H, est(), tema='light', tema_app='auto')
            await js(pg, abrir_js, 800)
            for sel, txt in campos:
                await pg.fill(sel, ''); await pg.click(sel); await pg.keyboard.type(txt)
            escrito = {sel: await valor(pg, sel) for sel, _ in campos}
            d0 = await pg.evaluate("()=>isDark()")
            await pg.emulate_media(color_scheme='dark'); await esperar(pg, 900)
            h = await hoja(pg)
            ok(R, f'control_{t}_cambio_el_tema', await pg.evaluate("()=>isDark()") != d0)
            ok(R, f'{t}_hoja_sigue_abierta', h['abierta'], h)
            for sel, _ in campos:
                v = await valor(pg, sel)
                ok(R, f'{t}_{sel[1:]}_se_queda', v == escrito[sel], {'escrito': escrito[sel], 'despues': v})
            R['errores'] += errs; await ctx.close()
    return R


# ================================================================ d1, d2 · campos de monto
CAMPOS = {
    # nombre: (abrir, campo, guardar, leer lo guardado (JS que recibe el largo de S.pro.g antes) o None)
    'lo_basico': ("()=>shEss()", '#eEss', '[data-action=ess-save]', "()=>S.essentials"),
    'anotar_a_mano': ("()=>{tab='savings';render(true);shHand()}", '#pfAmt', '[data-action=pf-hand-add]', "(n)=>S.pro.g.length>n?S.pro.g[S.pro.g.length-1].a:null"),
    'casa': ("()=>{tab='savings';render(true);shBgGroup('casa')}", '#bgAmt', '[data-action=bg-log]', "(n)=>S.pro.g.length>n?S.pro.g[S.pro.g.length-1].a:null"),
    'saldo_deuda': ("()=>shDebt('d1')", '#dBal', '[data-action=debt-save]', "()=>S.debts[0].balance"),
    'ya_pague': ("()=>{tab='today';render(true);shPay('d1',25000)}", '#pTotal', None, None),
    'reparto_casa': ("()=>{tab='savings';render(true);shBgSplit()}", '#bgA_casa', None, None),
}


async def probar_pegado(pg, campo, texto, guardar=True):
    abrir_js, sel, boton, leer = CAMPOS[campo]
    await cerrar_todo(pg)
    await js(pg, abrir_js, 600)
    v = await pegar(pg, sel, texto)
    guardado = None
    if guardar and boton:
        n = await pg.evaluate("()=>(S.pro&&S.pro.g||[]).length")
        await pg.click('#sheet ' + boton); await esperar(pg, 600)
        guardado = await pg.evaluate(leer, n)
    return v, guardado


async def tipear(pg, campo, texto):
    abrir_js, sel, boton, leer = CAMPOS[campo]
    await cerrar_todo(pg)
    await js(pg, abrir_js, 600)
    await pg.fill(sel, ''); await pg.click(sel); await pg.keyboard.type(texto); await esperar(pg, 100)
    v = await valor(pg, sel)
    guardado = None
    if boton:
        n = await pg.evaluate("()=>(S.pro&&S.pro.g||[]).length")
        await pg.click('#sheet ' + boton); await esperar(pg, 600)
        guardado = await pg.evaluate(leer, n)
    return v, guardado


async def montos(b, R, casos, controles, W=440, H=956):
    """casos y controles: [(texto, esperado)]. En cada campo de CAMPOS: el campo muestra el esperado y, donde se guarda, se guarda el esperado."""
    for campo in CAMPOS:
        # una página por campo: guardar «Lo básico» cambia lo básico y deja los grupos sin repartir (B0), y la hoja de Casa ya no saldría
        ctx, pg, errs = await abrir(b, W, H, est(), portapapeles=True)
        for lista, pre in ((controles, 'control_'), (casos, '')):
            for texto, esp in lista:
                v, g = await probar_pegado(pg, campo, texto)
                k = f'{pre}{campo}_{texto.strip()}'
                ok(R, k + '_en_el_campo', cifra(v) == esp, {'pegado': texto, 'campo': v, 'esperado': esp})
                if CAMPOS[campo][2]:
                    ok(R, k + '_guardado', g == esp, {'pegado': texto, 'guardado': g, 'esperado': esp})
        R['errores'] += errs; await ctx.close()


async def d1(b):
    R = {'errores': []}
    await montos(b, R,
                 casos=[('₡350.000.', 350000), ('350.000.', 350000), ('350.000,', 350000), ('₡12.500,00.', 12500), ('₡12.500.', 12500)],
                 controles=[('₡350.000', 350000), ('₡12.500,00', 12500)])
    # control: escrito con el teclado, «350.000.» ya daba ₡350,000 (P8 b y el punto que se toca es el decimal)
    for campo in ('lo_basico', 'anotar_a_mano'):
        ctx, pg, errs = await abrir(b, 440, 956, est())
        v, g = await tipear(pg, campo, '350.000.')
        ok(R, f'control_{campo}_escrito_350.000._guardado', g == 350000, {'campo': v, 'guardado': g})
        R['errores'] += errs; await ctx.close()
    return R


DOS_NUMEROS = ['12.500 y 3.000', 'Total: 12.500,00 CRC 3.000,00']


async def d2(b):
    R = {'errores': []}
    await montos(b, R,
                 casos=[('CRC 12.500,00', 12500), ('12.500,00 colones', 12500), ('Total: 12.500,00', 12500), ('CRC 12 500,00', 12500),
                        ('CRC 350.000,00', 350000)],
                 # «espacios alrededor» y «₡ » con espacio ya se leían bien en la v7.89: quedan como control
                 controles=[('₡12.500,00', 12500), ('12.500,00', 12500), ('  12.500,00  ', 12500), ('₡ 12.500,00', 12500)])
    # v7.116 · 6bu.2 a y b (116-Q7; «Esto sí cambia 6ah D2»): lo pegado con dos números ya no «queda como hoy» (la v7.89 juntaba las cifras).
    # No entra: el campo dice lo mismo que antes de pegar (vacío) y sale `num_bad` donde dice 6bu.2 c (dErr en la hoja de la deuda; `toast` en
    # lo básico y en «Anotar a mano»). «Guardar» guarda lo que se ve: lo mismo que guardar con el campo vacío.
    for campo in ('lo_basico', 'anotar_a_mano', 'saldo_deuda'):
        ctx, pg, errs = await abrir(b, 440, 956, est(), portapapeles=True)
        vacio = await guardar_vacio(pg, campo)
        for texto in DOS_NUMEROS:
            v, aviso, g = await pegar_con_aviso(pg, campo, texto)
            ok(R, f'{campo}_dos_numeros_{texto}_no_entra', v == '', {'pegado': texto, 'campo': v})
            ok(R, f'{campo}_dos_numeros_{texto}_num_bad', aviso == NUM_BAD, {'pegado': texto, 'aviso': aviso})
            ok(R, f'{campo}_dos_numeros_{texto}_guarda_lo_que_se_ve', g == vacio, {'pegado': texto, 'guardado': g, 'con_el_campo_vacio': vacio})
        R['errores'] += errs; await ctx.close()
    return R


NUM_BAD = 'No entendí ese monto. Escribilo solo con números, por ejemplo 150.000.'   # v7.116 · 6bu.11 (`num_bad`): el texto exacto
LINEA_DE_ERROR = {'#dBal': 'dErr'}   # v7.116 · 6bu.2 c: la hoja de la deuda tiene su línea; las otras dos lo dicen en el `toast`
AVISO_JS = """(l)=>{if(l){const e=document.getElementById(l);return e?e.textContent.trim():null}
  const t=document.getElementById('toast');return t&&t.classList.contains('on')?t.textContent.trim():null}"""


async def pegar_con_aviso(pg, campo, texto):
    """v7.116 · 6bu.2 b: pega, lee el aviso que sale al pegar (antes de «Guardar») y guarda. Devuelve (campo, aviso, guardado)."""
    abrir_js, sel, boton, leer = CAMPOS[campo]
    await cerrar_todo(pg)
    await js(pg, abrir_js, 600)
    v = await pegar(pg, sel, texto)
    aviso = await pg.evaluate(AVISO_JS, LINEA_DE_ERROR.get(sel))
    n = await pg.evaluate("()=>(S.pro&&S.pro.g||[]).length")
    await pg.click('#sheet ' + boton); await esperar(pg, 600)
    return v, aviso, await pg.evaluate(leer, n)


async def guardar_vacio(pg, campo):
    """Lo que guarda esa hoja con el campo vacío (lo que se ve después de un pegado que no entra)."""
    abrir_js, sel, boton, leer = CAMPOS[campo]
    await cerrar_todo(pg)
    await js(pg, abrir_js, 600)
    await pg.fill(sel, '')
    n = await pg.evaluate("()=>(S.pro&&S.pro.g||[]).length")
    await pg.click('#sheet ' + boton); await esperar(pg, 600)
    return await pg.evaluate(leer, n)


# ================================================================ d3 · espacio fino en «Pegar lo del banco»
async def pegar_banco(pg, texto):
    await cerrar_todo(pg)
    await tu_plata(pg)
    await pg.locator('[data-action=pf-paste]').first.scroll_into_view_if_needed(); await pg.click('[data-action=pf-paste]'); await esperar(pg, 600)
    puesto = await pegar(pg, '#pfTxt', texto)
    n = await pg.evaluate("()=>S.pro.g.length")
    await pg.click('#sheet [data-action=pf-paste-add]'); await esperar(pg, 700)
    r = await pg.evaluate("(n)=>{const L=S.pro.g;const b=document.getElementById('sheetBody');return {g:L.length>n?L[L.length-1]:null,hoja:b?b.innerText.replace(/\\s+/g,' ').trim().slice(0,160):''}}", n)
    return puesto, r


async def d3(b):
    R = {'errores': []}
    ctx, pg, errs = await abrir(b, 440, 956, est(), portapapeles=True)
    CASOS = [('fino', '\u2009'), ('espacio', ' '), ('duro', '\u00a0'), ('angosto_duro', '\u202f')]   # U+2009 es el arreglo; los otros tres, R2 de siempre
    for nom, sp in CASOS:
        pre = '' if nom == 'fino' else 'control_'
        for forma, texto, esp, comercio in (('antes', f'Compra ₡12{sp}500 en SODA LA ESQUINA', 12500, 'SODA LA ESQUINA'),
                                            ('al_final', f'Compra en SODA ₡12{sp}500', 12500, None),
                                            ('millon', f'Compra CRC 1{sp}250{sp}000,00 en FERRETERIA', 1250000, 'FERRETERIA')):
            puesto, r = await pegar_banco(pg, texto)
            g = r['g'] or {}
            k = f'{pre}{nom}_{forma}'
            ok(R, k + '_se_pego', puesto == texto, puesto)
            ok(R, k + '_monto', g.get('a') == esp, {'texto': texto, 'gasto': g, 'esperado': esp})
            ok(R, k + '_en_la_hoja', ('₡' + f'{esp:,}') in r['hoja'], r['hoja'])
            if comercio:
                ok(R, k + '_comercio', g.get('m') == comercio, g.get('m'))
    R['errores'] += errs; await ctx.close()
    return R


# ================================================================ d4 · ids repetidos en un archivo
def archivo_con(gs, lang):
    a = est(lang=lang)
    a['pro']['g'] = gs
    return a


async def quitar_por_texto(pg, D, lang, quien):
    """Lista de «Otros»: toca la fila que dice `quien`, lee la hoja, «Quitar» y «Sí». Devuelve lo que se vio."""
    await cerrar_todo(pg)
    await tu_plata(pg)
    await pg.locator('#bgOther').scroll_into_view_if_needed(); await pg.click('#bgOther'); await esperar(pg, 700)
    filas = await pg.evaluate("()=>[...document.querySelectorAll('#sheetBody [data-action=pf-g]')].map(b=>b.innerText.replace(/\\s+/g,' ').trim())")
    await pg.locator('#sheetBody [data-action=pf-g]', has_text=quien).first.click(); await esperar(pg, 700)
    h = await hoja(pg)
    await pg.click('#sheetBody [data-action=pf-rm]'); await esperar(pg, 500)
    pregunta = await pg.evaluate("()=>{const c=document.getElementById('confirm');return c&&c.classList.contains('open')?c.innerText.replace(/\\s+/g,' ').trim():''}")
    await pg.click('#confirmYes'); await esperar(pg, 800)
    quedan = await pg.evaluate("(k)=>{const L=JSON.parse(localStorage.getItem(k)||'{}');return {mem:S.pro.g.map(x=>[x.id,x.m,x.a]),ls:((L.pro||{}).g||[]).map(x=>[x.id,x.m,x.a])}}", KEY_POR_DEFECTO)
    return {'filas': filas, 'hoja': h['texto'], 'pregunta': pregunta, 'quedan': quedan}


async def d4(b):
    R = {'errores': []}
    for lang in ('es', 'en'):
        for nom, ids in (('repetidos', ('dup', 'dup')), ('control_distintos', ('u1', 'u2'))):
            pre = 'control_' if nom.startswith('control') else ''
            t = f'{lang}_{nom}'
            ctx, pg, errs = await abrir(b, 440, 956, est(lang=lang))
            D = await diccionario(pg)
            q = D[lang]
            k_q = next((k for k, v in D['es'].items() if v == '¿Quitar este gasto de {amount}?'), None)
            gs = [gasto(0, '2026-10-25', 5000, 'casa', 'OTRO'), dict(gasto(0, '2026-10-26', 1111, 'otros', 'PRIMERO'), id=ids[0]),
                  dict(gasto(0, '2026-10-26', 2222, 'otros', 'SEGUNDO'), id=ids[1])]
            gs[0]['id'] = 'a1'
            c = await restaurar(pg, archivo_con(gs, lang))
            ok(R, f'control_{t}_restaurado', c)
            g = await pg.evaluate("()=>S.pro.g.map(x=>({id:x.id,m:x.m,a:x.a}))")
            idsv = [x['id'] for x in g]
            ok(R, f'control_{t}_entran_los_tres', sorted(x['m'] for x in g) == ['OTRO', 'PRIMERO', 'SEGUNDO'], g)
            ok(R, f'{pre}{t}_ids_distintos', len(set(idsv)) == len(idsv), g)
            p1 = next((x for x in g if x['m'] == 'PRIMERO'), {})
            p2 = next((x for x in g if x['m'] == 'SEGUNDO'), {})
            ok(R, f'control_{t}_los_que_no_chocan_guardan_su_id', next((x['id'] for x in g if x['m'] == 'OTRO'), None) == 'a1' and p1.get('id') == ids[0], g)
            if pre == '':
                ok(R, f'{t}_el_segundo_recibe_uno_nuevo', p2.get('id') not in (None, 'dup', 'a1'), g)
            v = await quitar_por_texto(pg, D, lang, 'SEGUNDO')
            preg = q.get(k_q, '').replace('{amount}', '₡2,222') if k_q else None
            ok(R, f'{pre}{t}_tocar_segundo_abre_segundo', 'SEGUNDO' in v['hoja'] and '₡2,222' in v['hoja'] and 'PRIMERO' not in v['hoja'], v)
            ok(R, f'{pre}{t}_pregunta_por_su_monto', bool(preg) and v['pregunta'].startswith(preg), {'pregunta': v['pregunta'], 'esperada': preg})
            ok(R, f'{pre}{t}_quitar_quita_solo_ese', sorted(x[1] for x in v['quedan']['mem']) == ['OTRO', 'PRIMERO'] and
               sorted(x[1] for x in v['quedan']['ls']) == ['OTRO', 'PRIMERO'], v['quedan'])
            R['errores'] += errs; await ctx.close()
    # solo información: tres con el mismo id (6ah dice «dos»; la lectura natural es que cada repetido después del primero recibe uno nuevo)
    ctx, pg, errs = await abrir(b, 440, 956, est())
    gs = [dict(gasto(0, '2026-10-26', 1000 * (i + 1), 'otros', n), id='dup') for i, n in enumerate(('UNO', 'DOS', 'TRES'))]
    await restaurar(pg, archivo_con(gs, 'es'))
    R['info_tres_repetidos'] = await pg.evaluate("()=>S.pro.g.map(x=>[x.id,x.m])")
    R['errores'] += errs; await ctx.close()
    return R


# ================================================================ d5 · nombres de puros invisibles
INVIS = {'casa': '\u2060', 'pasajes': '\u3164', 'familia': '\u2060\u3164\u200b'}
CONTROL_INVIS = {'comida': '\u200b'}                                     # U+200B solo: ya quedaba vacío en la v7.89


async def cajitas(pg):
    return await pg.evaluate("()=>Object.fromEntries([...document.querySelectorAll('#bgCard [data-g]')].map(e=>[e.dataset.g,e.innerText.replace(/\\s+/g,' ').trim()]))")


async def d5(b):
    R = {'errores': []}
    for (W, H), lang in ((ANCHOS[0], 'es'), (ANCHOS[1], 'en')):
        # escrito en «Cuánto va a cada grupo»
        t = f'{W}x{H}_{lang}_escrito'
        ctx, pg, errs = await abrir(b, W, H, est(lang=lang))
        D = await diccionario(pg)
        await tu_plata(pg)
        await pg.locator('#bgEdit').scroll_into_view_if_needed(); await pg.click('#bgEdit'); await esperar(pg, 700)
        for gid, s in {**INVIS, **CONTROL_INVIS}.items():
            await pg.fill(f'#bgN_{gid}', ''); await pg.click(f'#bgN_{gid}'); await pg.keyboard.insert_text(s)
        puestos = await pg.evaluate("(ids)=>ids.map(g=>[g,[...document.getElementById('bgN_'+g).value].map(c=>c.codePointAt(0).toString(16))])", list({**INVIS, **CONTROL_INVIS}))
        ok(R, f'control_{t}_se_escribieron', all(len(x[1]) > 0 for x in puestos), puestos)
        await pg.locator('#sheet [data-action=bg-save]').scroll_into_view_if_needed(); await pg.click('#sheet [data-action=bg-save]'); await esperar(pg, 800)
        await cerrar_todo(pg); await tu_plata(pg)
        n = await pg.evaluate("()=>Object.fromEntries(S.pro.grp.map(g=>[g.id,g.n]))")
        c = await cajitas(pg)
        for gid in {**INVIS, **CONTROL_INVIS}:
            pre = 'control_' if gid in CONTROL_INVIS else ''
            fab = D[lang][CLAVE_NOMBRE[gid]]
            ok(R, f'{pre}{t}_{gid}_guardado_vacio', n.get(gid) == '', [hex(ord(x)) for x in (n.get(gid) or '')])
            ok(R, f'{pre}{t}_{gid}_cajita_con_el_de_fabrica', (c.get(gid) or '').startswith(fab), {'cajita': c.get(gid), 'de_fabrica': fab})
        R['errores'] += errs; await ctx.close()

        # de un archivo
        t = f'{W}x{H}_{lang}_archivo'
        ctx, pg, errs = await abrir(b, W, H, est(lang=lang))
        D = await diccionario(pg)
        a = est(lang=lang)
        a['pro']['grp'] = grp_de(MAQUETA_A, nombres={**INVIS, 'comida': ''})
        await restaurar(pg, a)
        await tu_plata(pg)
        n = await pg.evaluate("()=>Object.fromEntries(S.pro.grp.map(g=>[g.id,g.n]))")
        c = await cajitas(pg)
        for gid in list(INVIS) + ['comida']:
            pre = 'control_' if gid == 'comida' else ''
            fab = D[lang][CLAVE_NOMBRE[gid]]
            ok(R, f'{pre}{t}_{gid}_cajita_con_el_de_fabrica', (c.get(gid) or '').startswith(fab), {'cajita': c.get(gid), 'de_fabrica': fab, 'n': n.get(gid)})
            ok(R, f'{pre}{t}_{gid}_vacio_en_S', n.get(gid) == '', [hex(ord(x)) for x in (n.get(gid) or '')])
        R['errores'] += errs; await ctx.close()

    # deudas («si hoy les pasa»: en la v7.89 sí pasa): un nombre de puros invisibles queda como un nombre vacío (el que la app pone sin nombre)
    for lang in ('es', 'en'):
        ctx, pg, errs = await abrir(b, 440, 956, est(lang=lang))
        guardados = {}
        for nom, s in (('vacio', ''), ('u200b', '\u200b'), ('u2060', '\u2060'), ('u3164', '\u3164'), ('mezcla', '\u2060\u3164\u200b')):
            await cerrar_todo(pg)
            await js(pg, "()=>shDebt('d1')", 600)
            await pg.fill('#dName', '')
            if s:
                await pg.click('#dName'); await pg.keyboard.insert_text(s)
            await pg.click('#sheet [data-action=debt-save]'); await esperar(pg, 700)
            guardados[nom] = await pg.evaluate("()=>S.debts[0].name")
        sin = guardados['vacio']
        ok(R, f'control_deuda_{lang}_sin_nombre_tiene_uno', bool(sin) and sin.strip() != '', guardados)
        ok(R, f'control_deuda_{lang}_u200b_como_vacio', guardados['u200b'] == sin, guardados)
        for nom in ('u2060', 'u3164', 'mezcla'):
            ok(R, f'deuda_{lang}_{nom}_como_vacio', guardados[nom] == sin, {k: [hex(ord(x)) for x in v] for k, v in guardados.items()})
        R['errores'] += errs; await ctx.close()
    return R


CASOS = [('b1', b1), ('b2', b2), ('b3', b3), ('b4', b4), ('b5', b5), ('d1', d1), ('d2', d2), ('d3', d3), ('d4', d4), ('d5', d5)]

if __name__ == '__main__':
    asyncio.run(correr(CASOS, 'v790 arreglos (6ah)'))
