"""Escrita por el revisor independiente de la v7.90 (2 nov 2026; /mnt/project-files/revision/v790-revisor-2026-11-02-pruebas/rev790.py), copiada a pruebas/v790 con la ruta relativa.
Revisión independiente de la v7.90: casos que arreglos.py no mide. Corre sobre la v7.90 (../app del worktree) y la v7.89 congelada.
Uso: CHROME=... python rev790.py <app v7.90> <app v7.89>"""
import os as _o_pegar  # v7.100 (spec 6az.8): «Pegar lo del banco» escondido en la beta; esta prueba lo enciende con window.HC_PEGAR
for _k in ('V764_INIT', 'V780_INIT', 'V790_INIT'):
    _o_pegar.environ.setdefault(_k, _o_pegar.path.join(_o_pegar.path.dirname(_o_pegar.path.abspath(__file__)), *(['..'] if _o_pegar.path.basename(_o_pegar.path.dirname(_o_pegar.path.abspath(__file__))) != 'pruebas' else []), 'pegar_init.js'))
import asyncio, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(W, 'v790')); sys.path.insert(0, os.path.join(W, 'v780')); sys.path.insert(0, os.path.join(W, 'lista6l'))
sys.argv = [sys.argv[0], sys.argv[1]] + sys.argv[2:]
from _v790 import abrir, est, gastos_casa, tu_plata, esperar, hoja, valor, pegar, restaurar, async_playwright, CHROME, js  # noqa
APP90 = os.path.abspath(sys.argv[1]); APP89 = os.path.abspath(sys.argv[2])


async def toast(pg):
    return await pg.evaluate("()=>document.getElementById('toast').textContent")


async def caso_punto(b, app):
    """«.5» en la tasa (campo sin data-amt) y en el saldo (data-amt): qué ve la persona y qué lee la app."""
    ctx, pg, errs = await abrir(b, 440, 956, est(), carpeta=app)
    await js(pg, "shDebt('d1')")
    await pg.fill('#dApr', ''); await pg.type('#dApr', '.5'); await esperar(pg, 200)
    apr_ve = await valor(pg, '#dApr'); apr_lee = await pg.evaluate("()=>num('dApr')")
    await pg.fill('#dBal', ''); await pg.type('#dBal', '.5'); await esperar(pg, 200)
    bal_ve = await valor(pg, '#dBal'); bal_lee = await pg.evaluate("()=>num('dBal')")
    # pegar «.50» en el saldo
    await ctx.grant_permissions(['clipboard-read', 'clipboard-write'])
    bal_peg = await pegar(pg, '#dBal', '.50'); bal_peg_lee = await pg.evaluate("()=>num('dBal')")
    # guardar con la tasa .5
    await pg.fill('#dBal', '300000'); await pg.click('[data-action=debt-save]'); await esperar(pg, 500)
    apr_guardada = await pg.evaluate("()=>S.debts[0].apr")
    await ctx.close()
    return {'tasa_ve': apr_ve, 'tasa_lee': apr_lee, 'tasa_guardada': apr_guardada, 'saldo_ve': bal_ve, 'saldo_lee': bal_lee,
            'saldo_pegado_ve': bal_peg, 'saldo_pegado_lee': bal_peg_lee, 'errores': errs}


async def caso_d6(b, app):
    """Un archivo con un campo desconocido de 6 millones de letras (no cabe en localStorage)."""
    ctx, pg, errs = await abrir(b, 440, 956, est(), carpeta=app)
    antes = await pg.evaluate("()=>({n:S.name,ls:localStorage.getItem('homecoming.v7.proto').length,d:S.debts.map(x=>x.name)})")
    f = est(); f['name'] = 'Benito'; f['debts'][0]['name'] = 'Préstamo Nuevo'; f['junk'] = 'A' * 6_000_000
    c = await restaurar(pg, f)
    tx = await toast(pg)
    desp = await pg.evaluate("()=>({n:S.name,ls:localStorage.getItem('homecoming.v7.proto').length,d:S.debts.map(x=>x.name),junk:typeof S.junk,sheet:document.getElementById('sheet').classList.contains('open'),texto:document.getElementById('view').innerText.replace(/\\s+/g,' ').slice(0,80)})")
    # ¿un cambio después se guarda?
    await pg.evaluate("()=>{S.budget=77777;save()}")
    guardado = await pg.evaluate("()=>JSON.parse(localStorage.getItem('homecoming.v7.proto')).budget")
    await pg.reload(); await esperar(pg, 800)
    tras = await pg.evaluate("()=>({n:S.name,b:S.budget})")
    # control: un archivo normal sí se restaura
    g = est(); g['name'] = 'Carla'
    c2 = await restaurar(pg, g); tx2 = await toast(pg)
    n2 = await pg.evaluate("()=>({n:S.name,ls:JSON.parse(localStorage.getItem('homecoming.v7.proto')).name})")
    await ctx.close()
    return {'confirmo': c, 'toast': tx, 'antes': antes, 'despues': desp, 'cambio_despues_guardado': guardado, 'tras_recargar': tras,
            'control_normal': {'confirmo': c2, 'toast': tx2, 'nombre': n2}, 'errores': errs}


async def caso_pellizco(b, app):
    """Pellizco de Chromium (synthesizePinchGesture) con el dedo dentro de «Ya pagué»: ¿acerca? ¿se cierra la hoja?"""
    ctx, pg, errs = await abrir(b, 440, 956, est(), carpeta=app)
    await js(pg, "shPay('d1',25000)")
    h0 = await hoja(pg)
    s = await ctx.new_cdp_session(pg)
    r = await pg.evaluate("()=>{const r=document.getElementById('sheet').getBoundingClientRect();return {x:r.left+r.width/2,y:r.top+r.height/2}}")
    await s.send('Input.synthesizePinchGesture', {'x': r['x'], 'y': r['y'], 'scaleFactor': 2.0, 'relativeSpeed': 400})
    await esperar(pg, 600)
    esc = await pg.evaluate("()=>visualViewport.scale")
    h1 = await hoja(pg)
    ta = await pg.evaluate("()=>getComputedStyle(document.getElementById('sheet')).touchAction")
    await ctx.close()
    return {'hoja_antes': h0['abierta'], 'hoja_despues': h1['abierta'], 'escala': esc, 'touch_action_sheet': ta, 'errores': errs}


async def caso_pegar_sin_monto(b, app):
    """«Pegar lo del banco» sin monto → «Anotar a mano» encima → anotar: ¿qué hoja queda, y el cuadro trae lo pegado?"""
    ctx, pg, errs = await abrir(b, 440, 956, est(), carpeta=app, portapapeles=True)
    await tu_plata(pg)
    await pg.locator('[data-action=pf-paste]').first.scroll_into_view_if_needed(); await pg.click('[data-action=pf-paste]'); await esperar(pg, 500)
    await pegar(pg, '#pfTxt', 'Compra en SODA LA ESQUINA sin monto')
    await pg.click('[data-action=pf-paste-add]'); await esperar(pg, 600)
    h1 = await hoja(pg)
    await pg.fill('#pfAmt', '5000'); await esperar(pg, 100)
    await pg.locator('#sheetBody [data-action=pf-hk]').first.click(); await esperar(pg, 200)
    await pg.click('[data-action=pf-hand-add]'); await esperar(pg, 700)
    h2 = await hoja(pg)
    txt = await valor(pg, '#pfTxt')
    n = await pg.evaluate("()=>S.pro.g.length")
    # el camino de atrás (sin anotar): Anotar a mano → atrás → ¿el cuadro?
    await pg.evaluate("()=>closeSheet(true)"); await esperar(pg, 500)
    await pg.locator('[data-action=pf-paste]').first.scroll_into_view_if_needed(); await pg.click('[data-action=pf-paste]'); await esperar(pg, 500)
    await pegar(pg, '#pfTxt', 'Compra en SODA LA ESQUINA sin monto')
    await pg.click('[data-action=pf-paste-add]'); await esperar(pg, 600)
    await pg.go_back(); await esperar(pg, 700)
    h3 = await hoja(pg); txt3 = await valor(pg, '#pfTxt')
    await ctx.close()
    return {'encima': h1['titulo'], 'tras_anotar': {'hoja': h2['titulo'], 'abierta': h2['abierta'], 'cuadro': txt, 'gastos': n},
            'tras_atras_sin_anotar': {'hoja': h3['titulo'], 'cuadro': txt3}, 'errores': errs}


async def caso_deuda_hist(b, app):
    """Hoja de la deuda: tipo cambiado (segmento) y saldo escrito → historial encima → atrás: ¿qué queda?"""
    e = est(); e['payments'] = [{'id': 'p1', 'debt': 'd1', 'date': '2026-10-20', 'total': 25000, 'interest': 5000, 'ins': 0}]
    ctx, pg, errs = await abrir(b, 440, 956, e, carpeta=app)
    await js(pg, "shDebt('d1')")
    t0 = await pg.evaluate("()=>document.querySelector('#dType .on').dataset.v")
    await pg.click('#dType [data-v=loan]'); await esperar(pg, 150)
    await pg.fill('#dBal', ''); await pg.type('#dBal', '280000'); await pg.fill('#dIns', ''); await pg.type('#dIns', '1500'); await esperar(pg, 150)
    hist = await pg.locator('#sheetBody [data-action=dhist]').count()
    if hist:
        await pg.locator('#sheetBody [data-action=dhist]').first.click(); await esperar(pg, 600)
    h1 = await hoja(pg)
    if hist:
        await pg.go_back(); await esperar(pg, 700)
    h2 = await hoja(pg)
    r = await pg.evaluate("()=>({tipo:document.querySelector('#dType .on')&&document.querySelector('#dType .on').dataset.v,bal:$('dBal')?$('dBal').value:null,ins:$('dIns')?$('dIns').value:null,insVisible:$('dInsWrap')?$('dInsWrap').style.display:null,foco:document.activeElement.id||document.activeElement.getAttribute('data-action')||document.activeElement.tagName})")
    await ctx.close()
    return {'tipo_inicial': t0, 'hay_historial': hist, 'encima': h1['titulo'], 'vuelta': h2['titulo'], 'campos': r, 'errores': errs}


async def main():
    R = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for nombre, fn in [('punto_inicial', caso_punto), ('d6_no_cabe', caso_d6), ('pellizco', caso_pellizco),
                           ('pegar_sin_monto', caso_pegar_sin_monto), ('deuda_tipo_hist', caso_deuda_hist)]:
            if os.environ.get('SOLO') and nombre not in os.environ['SOLO'].split(','):
                continue
            for ver, app in [('v790', APP90), ('v789', APP89)]:
                try:
                    R[f'{nombre}:{ver}'] = await fn(b, app)
                except Exception as ex:
                    R[f'{nombre}:{ver}'] = {'EXCEPCION': repr(ex)[:300]}
                print(json.dumps({f'{nombre}:{ver}': R[f'{nombre}:{ver}']}, ensure_ascii=False), flush=True)
        await b.close()

asyncio.run(main())
