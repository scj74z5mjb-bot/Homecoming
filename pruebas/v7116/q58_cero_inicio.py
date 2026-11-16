"""q58_cero_inicio.py · v7.116, spec 116-Q58 (6bu.9 «Sin nada que pagar» y 6bu.18 «Con datos de antes de la v7.116»). Usa assert.

Regla 12: lo escribió el agente de pruebas, que no escribe el código ni el spec, desde el texto de 116-Q58 y sus líneas en 6bu.9 y 6bu.18.
Reloj fijo: 13 nov 2026, 10:00 de Costa Rica. De la app se usa lo que ya existía en la v7.115 para LLEGAR (el estado en localStorage, los
botones con data-action, shPay, wizOpen por K.wiz_al) y para LEER (el DOM, el toast, S, mins() y lo guardado en localStorage). Lo esperado
sale del spec, no de la app. Cada caso imprime un JSON (ok_*); SOLO=caso[,caso] elige casos (un nombre que no existe es error).

a · 6bu.9 (116-Q58 a): sin nada que pagar este mes no hay «lo que se debe»: no sale `wz_budget_all` y se guarda lo que se escribió.
  a_cero_bamt     una sola deuda en ₡0; «Cambiar mi pago» (el botón de Deudas) con ₡50,000 → sin aviso, S.budget y lo guardado = 50,000,
                  Tu plan dice ₡50,000 y la hoja, al abrirla otra vez, dice 50,000 (2eba7b42 guardaba 0 con el aviso).
  a_pagado_bamt   «todo lo de este mes ya está pagado»: una deuda de ₡100,000 se paga entera hoy con «Ya pagué» (queda en ₡0, con su pago
                  de noviembre); después «Cambiar mi pago» con ₡50,000 → lo mismo.
  a_cero_paso2    Armá tu plan con las dos deudas en ₡0: en el paso 2, ₡50,000 de más → wBudgetR sin el aviso, «Siguiente» avanza, al volver
                  al paso 2 el campo dice 50,000, y en el paso 5 wiz.more = 50,000, también en el plan a medias guardado (.wiz): sin deudas
                  con saldo el paso 5 dice «no hay plan que armar» y no tiene «Listo» (si lo tuviera, S.budget − mins() = 50,000).
  a_pagado_paso2  lo mismo con la deuda pagada entera hoy con «Ya pagué».
  ctrl_debe_avisa CONTROL: con algo que pagar sigue el aviso. Tarjeta ₡100,000 al 36 %: «Cambiar mi pago» con ₡5,000,000 → aviso y
                  S.budget = ₡103,000 (100,000 + cents(100,000 × 36 ÷ 1200), 6bu.9). Pasa con 2eba7b42 y con 40c3cf89; falla si el arreglo
                  quitara el aviso siempre.
b · 6bu.18 (116-Q58 b): con datos de la v7.115 (sin startAt, con deudas y un pago del 15 ago), startAt no se escribe.
  b_otra_deuda    «+ Agregar una deuda» (el botón de Deudas) y guardar una tercera → sin startAt en S ni en lo guardado (también al recargar);
                  «Ya pagué» con min="2026-08-01"; un pago del 30 oct se anota (está en S.payments y en lo guardado) y no sale el error
                  de fecha (2eba7b42: startAt 2026-11-13, min 2026-11-01 y el pago del 30 oct no entra).
  b_rehacer_plan  pasar por Armá tu plan hasta «Listo» sin cambiar nada → lo mismo.
  ctrl_nueva_bienvenida  CONTROL: una persona nueva termina la bienvenida → startAt «2026-11-13» guardado.
  ctrl_nueva_deuda       CONTROL: con la bienvenida hecha y sin deudas ni startAt, «+ Agregar una deuda» guarda la primera → «2026-11-13».
  ctrl_nueva_plan        CONTROL: igual, la primera deuda en Armá tu plan → «2026-11-13» al terminar (116-Q38).
  Los tres controles fallan con un arreglo que no escriba nunca startAt.

Medido el 16 nov (Chromium): con 40c3cf89 pasan los 10. Con 2eba7b42 fallan los 4 de a y los 2 de b; pasan los 4 controles. Mutantes de
40c3cf89 (uno a la vez): owedAll con `return 0` (sin 116-Q58 a) → fallan los 4 de a; wizFinish sin `fst` → falla b_rehacer_plan; debtSave
sin `fst` → falla b_otra_deuda; `fst=false` en los dos → fallan ctrl_nueva_deuda y ctrl_nueva_plan. Tabla en la entrega.

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/q58_cero_inicio.py   (APPDIR=copia; SOLO=caso)
Solo Chromium; no comprobado en iPhone.
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402
import _campos as K  # noqa: E402

AVISO = C.tx('wz_budget_all')
HOY = '2026-11-13'
GUARDADO = "(k)=>{try{return JSON.parse(localStorage.getItem(k))}catch(e){return null}}"


async def guardado(pg):
    await C.esperar(pg, 300)
    g = await pg.evaluate(GUARDADO, C.KEY) or {}
    return {'startAt': g.get('startAt', 'no está'), 'budget': g.get('budget'), 'n_deudas': len(g.get('debts') or []),
            'pagos': [(p.get('debt'), p.get('date'), p.get('total')) for p in (g.get('payments') or [])]}


async def start_S(pg):
    return await pg.evaluate("()=>S.startAt===undefined?'no está':S.startAt")


# ---------------------------------------------------------------- a
async def cambiar_pago(pg, R, monto):
    """«Cambiar mi pago» desde el botón de Tu plan (Deudas), escribe `monto` y guarda. Devuelve los toasts."""
    await C.ir(pg, 'debts')
    bt = pg.locator('#view [data-action=budget]')
    C.ok(R, 'control_hay_boton_cambiar_mi_pago', await bt.count() > 0)
    if await bt.count():
        await bt.first.click(); await C.esperar(pg, 500)
    else:
        await K.ev(pg, "()=>shBudget()", 500)
    await pg.fill('#bAmt', monto)
    t0 = await C.ahora(pg)
    await K.clic(pg, '#sheet [data-action=budget-save]', 700)
    return await C.toasts(pg, t0)


async def leer_pago(pg):
    """Lo que dice Tu plan (el número grande de #planCard) y la hoja «Cambiar mi pago» abierta otra vez."""
    await C.ir(pg, 'debts')
    big = C.norm(await pg.evaluate("()=>{const e=document.querySelector('#planCard .big');return e?e.innerText:null}") or '')
    await K.ev(pg, "()=>{closeSheet(true);shBudget()}", 500)
    campo = await C.valor(pg, '#bAmt')
    await K.ev(pg, "()=>closeSheet(true)", 300)
    return big, campo


async def pagar_entera(pg, R, id_='a', total='103,000'):
    """«Ya pagué» de hoy por todo lo que se debe; si pregunta «¿Pagaste todo?», «Sí». Comprueba que quedó en ₡0 con su pago de hoy."""
    await K.ev(pg, f"()=>{{closeSheet(true);shPay('{id_}')}}", 600)
    await pg.fill('#pTotal', total)
    await K.clic(pg, '#sheet [data-action=pay-confirm]', 700)
    si = pg.locator('#sheet [data-action=pay-all][data-v="1"]')
    if await si.count():
        await si.first.click(); await C.esperar(pg, 700)
    s = await pg.evaluate("(i)=>({saldo:(S.debts.find(d=>d.id===i)||{}).balance,pagos:S.payments.filter(p=>p.debt===i).map(p=>p.date)})", id_)
    C.ok(R, 'control_pagada_entera_hoy', s['saldo'] is not None and s['saldo'] <= .005 and HOY in s['pagos'], s)
    await K.ev(pg, "()=>closeSheet(true)", 300)


def una_en_cero():
    return C.estado([C.deuda('a', 'Tarjeta Roja', 'card', 0, 20000, 5, apr=36)], budget=100000, salary=1500000)


def para_pagar():
    return C.estado([C.deuda('a', 'Tarjeta Roja', 'card', 100000, 20000, 25, apr=36)], budget=100000, salary=1500000)


async def bamt(b, est, pagar):
    R = {}
    ctx, pg, errs = await C.abrir(b, est)
    if pagar:
        await pagar_entera(pg, R)
    av = await cambiar_pago(pg, R, '50,000')
    s = await pg.evaluate("()=>S.budget")
    g = await guardado(pg)
    big, campo = await leer_pago(pg)
    R['info'] = {'toasts': av, 'S.budget': s, 'guardado': g, 'tu_plan': big, 'campo_otra_vez': campo}
    C.ok(R, 'sin_aviso', AVISO not in av, av)
    C.ok(R, 'S_budget_50000', s == 50000, s)
    C.ok(R, 'guardado_50000', g['budget'] == 50000, g)
    C.ok(R, 'tu_plan_dice_50000', big == C.plata(50000), big)
    C.ok(R, 'la_hoja_dice_50000', campo == '50,000', campo)
    R['errores'] = errs; await ctx.close()
    return R


async def c_cero_bamt(b):
    return await bamt(b, una_en_cero(), False)


async def c_pagado_bamt(b):
    return await bamt(b, para_pagar(), True)


async def paso2(b, est, pagar):
    R = {}
    ctx, pg, errs = await C.abrir(b, est)
    if pagar:
        await pagar_entera(pg, R)
    await K.wiz_al(pg, 2)
    C.ok(R, 'control_llega_al_paso_2', await pg.evaluate("()=>wiz&&wiz.step") == 2)
    await pg.fill('#wBudget', '50,000'); await C.esperar(pg, 400)
    r = C.norm(await pg.evaluate("()=>{const r=document.getElementById('wBudgetR');return r?r.innerText:''}"))
    await K.clic(pg, '.wiz [data-action=wiz-next]', 450)
    st = await pg.evaluate("()=>({step:wiz&&wiz.step,more:wiz&&wiz.more})")
    await K.clic(pg, '.wiz [data-action=wiz-back]', 450)
    campo = await C.valor(pg, '#wBudget') if await pg.evaluate("()=>wiz&&wiz.step") == 2 else 'no volvió al paso 2'
    await K.clic(pg, '.wiz [data-action=wiz-next]', 450)
    for _ in range(6):
        p = await pg.evaluate("()=>wiz&&wiz.step")
        if p is None or p == 5:
            break
        if p == 4 and await pg.locator('.wiz [data-action=wiz-choose]').count():
            await pg.locator('.wiz [data-action=wiz-choose]').first.click(); await C.esperar(pg, 400); continue
        await K.clic(pg, '.wiz [data-action=wiz-next]', 450)
    # Sin deudas con saldo el paso 5 dice que no hay plan que armar y no tiene «Listo»: lo de más queda en el plan a medias (.wiz, guardado).
    await C.esperar(pg, 300)
    p5 = await pg.evaluate("""(k)=>({step:wiz&&wiz.step,more:wiz&&wiz.more,listo:!!document.querySelector('.wiz [data-action=wiz-finish]'),
      texto:(document.querySelector('.wiz')||{}).innerText||'',guardado:(()=>{try{const w=JSON.parse(localStorage.getItem(k+'.wiz'));return w&&{step:w.step,more:w.more}}catch(e){return 'no se lee'}})()})""", C.KEY)
    p5['texto'] = C.norm(p5['texto'])[-120:]
    fin = None
    if p5['listo']:
        await K.clic(pg, '.wiz [data-action=wiz-finish]', 900)
        fin = await pg.evaluate("()=>({wiz:!!wiz,budget:S.budget,mins:mins()})")
        fin['guardado'] = (await guardado(pg))['budget']
    R['info'] = {'wBudgetR': r, 'tras_siguiente': st, 'campo_al_volver': campo, 'paso5': p5, 'al_terminar': fin}
    C.ok(R, 'sin_aviso_en_wBudgetR', AVISO not in r, r)
    C.ok(R, 'siguiente_avanza_con_50000', st == {'step': 3, 'more': 50000}, st)
    C.ok(R, 'al_volver_el_campo_dice_50000', campo == '50,000', campo)
    C.ok(R, 'control_llega_al_paso_5', p5['step'] == 5, p5)
    C.ok(R, 'en_el_paso_5_lo_de_mas_50000', p5['more'] == 50000, p5)
    C.ok(R, 'guardado_en_el_plan_a_medias_50000', isinstance(p5['guardado'], dict) and p5['guardado'].get('more') == 50000, p5)
    if fin is not None:   # si hubiera «Listo», lo guardado es mínimos + lo que se escribió
        C.ok(R, 'al_terminar_lo_de_mas_50000', not fin['wiz'] and abs(fin['budget'] - fin['mins'] - 50000) < .005 and fin['guardado'] == fin['budget'], fin)
    R['errores'] = errs; await ctx.close()
    return R


async def c_cero_paso2(b):
    e = C.estado([C.deuda('a', 'Tarjeta Roja', 'card', 0, 20000, 5, apr=36),
                  C.deuda('b', 'Préstamo Verde', 'loan', 0, 30000, 20, apr=24)], budget=100000, salary=1500000)
    return await paso2(b, e, False)


async def c_pagado_paso2(b):
    return await paso2(b, para_pagar(), True)


async def c_debe_avisa(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, para_pagar())
    av = await cambiar_pago(pg, R, '5,000,000')
    s = await pg.evaluate("()=>S.budget")
    R['info'] = {'toasts': av, 'S.budget': s}
    C.ok(R, 'control_sale_el_aviso', AVISO in av, av)
    C.ok(R, 'control_guarda_103000', s == 103000, s)
    R['errores'] = errs; await ctx.close()
    return R


# ---------------------------------------------------------------- b
def viejo():
    """Datos de la v7.115: sin startAt, dos deudas y un pago del 15 ago."""
    ds = [C.deuda('a', 'Tarjeta Roja', 'card', 400000, 20000, 5, apr=36),
          C.deuda('b', 'Préstamo Verde', 'loan', 720000, 36000, 20, apr=24, ins=5000)]
    e = C.estado(ds, [C.pago('p1', 'a', '2026-08-15', 20000, interest=12000)], budget=100000, salary=1500000)
    assert 'startAt' not in e
    return e


async def agregar_deuda(pg, R, nombre='Tarjeta Azul'):
    """«+ Agregar una deuda» (el botón de Deudas) y guardar."""
    await C.ir(pg, 'debts')
    bt = pg.locator('#view [data-action=edit][data-id=""]')
    C.ok(R, 'control_hay_boton_agregar', await bt.count() > 0)
    if await bt.count():
        await bt.first.click(); await C.esperar(pg, 550)
    else:
        await K.ev(pg, "()=>{closeSheet(true);shDebt('')}", 550)
    await pg.fill('#dName', nombre); await pg.fill('#dBal', '100,000'); await pg.fill('#dApr', '30'); await pg.fill('#dMin', '5,000')
    await K.poner(pg, '#dDue', '10')
    await K.clic(pg, '#sheet [data-action=debt-save]', 700)


async def ya_pague_30oct(pg, R):
    """«Ya pagué» de la Tarjeta Roja: el min del campo de fecha, y un pago de ₡15,000 con fecha 30 oct."""
    await K.ev(pg, "()=>{closeSheet(true);shPay('a')}", 600)
    mn = await pg.evaluate("()=>{const e=document.getElementById('pDate');return e?e.getAttribute('min'):'sin campo'}")
    n0 = await pg.evaluate("()=>S.payments.length")
    await pg.fill('#pTotal', '15,000')
    await pg.evaluate("()=>{const d=document.querySelector('#sheet details.yp-more')||document.getElementById('pDate').closest('details');if(d)d.open=true}")
    await pg.fill('#pDate', '2026-10-30')
    t0 = await C.ahora(pg)
    await K.pagar_y_contestar(pg)
    err = await C.linea(pg, 'pErr') if await pg.locator('#pErr').count() else ''
    av = await C.toasts(pg, t0)
    n1 = await pg.evaluate("()=>S.payments.length")
    hay = await pg.evaluate("()=>S.payments.some(p=>p.debt==='a'&&p.date==='2026-10-30')")
    await K.ev(pg, "()=>closeSheet(true)", 300)
    return {'min': mn, 'pagos_antes': n0, 'pagos_despues': n1, 'el_30oct_en_S': hay, 'toasts': av, 'linea_error': err}


async def revisar_viejo(pg, R, n):
    sa = await start_S(pg)
    g = await guardado(pg)
    C.ok(R, f'control_{n}_deudas', g['n_deudas'] == n, g)
    C.ok(R, 'sin_startAt_en_S', sa == 'no está', sa)
    C.ok(R, 'sin_startAt_guardado', g['startAt'] == 'no está', g)
    p = await ya_pague_30oct(pg, R)
    g2 = await guardado(pg)
    fecha_mal = C.tx('date_before_start', date='').split('{')[0][:30]
    R['info'] = {'startAt_S': sa, 'guardado': g, 'ya_pague': p, 'guardado_tras_pago': g2}
    C.ok(R, 'pDate_min_2026_08_01', p['min'] == '2026-08-01', p)
    C.ok(R, 'el_pago_del_30oct_se_anota', p['el_30oct_en_S'] and p['pagos_despues'] == p['pagos_antes'] + 1, p)
    C.ok(R, 'el_pago_del_30oct_guardado', ('a', '2026-10-30', 15000) in [tuple(x) for x in g2['pagos']], g2)
    C.ok(R, 'sin_error_de_fecha', not any(fecha_mal in x for x in p['toasts']) and fecha_mal not in (p['linea_error'] or ''), p)
    await C.recargar(pg)
    sa2 = await start_S(pg)
    mn2 = await pg.evaluate("()=>{closeSheet(true);shPay('a');const e=document.getElementById('pDate');const m=e?e.getAttribute('min'):'sin campo';closeSheet(true);return m}")
    R['info']['al_recargar'] = {'startAt_S': sa2, 'min': mn2}
    C.ok(R, 'al_recargar_sin_startAt_y_min_2026_08_01', sa2 == 'no está' and mn2 == '2026-08-01', R['info']['al_recargar'])


async def c_otra_deuda(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, viejo())
    await K.ev(pg, "()=>{closeSheet(true);shPay('a')}", 500)
    m0 = await pg.evaluate("()=>{const e=document.getElementById('pDate');const m=e?e.getAttribute('min'):'sin campo';closeSheet(true);return m}")
    C.ok(R, 'control_antes_min_2026_08_01', m0 == '2026-08-01', m0)
    await agregar_deuda(pg, R)
    await revisar_viejo(pg, R, 3)
    R['errores'] = errs; await ctx.close()
    return R


async def c_rehacer_plan(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, viejo())
    await K.wiz_al(pg, 5)
    C.ok(R, 'control_llega_al_paso_5', await pg.evaluate("()=>wiz&&wiz.step") == 5)
    await K.clic(pg, '.wiz [data-action=wiz-finish]', 900)
    C.ok(R, 'control_el_plan_termina', not await pg.evaluate("()=>!!wiz"))
    await revisar_viejo(pg, R, 2)
    R['errores'] = errs; await ctx.close()
    return R


async def terminar_bienvenida(pg):
    for _ in range(12):
        if not await pg.evaluate("()=>onb()"):
            return True
        st = await pg.evaluate("()=>onbStep")
        if st == 1 and await pg.locator('#onbName').count():
            await K.clic(pg, '[data-action=onb-skip]', 350); continue
        if st == 2:
            await pg.fill('#onbIn', '500,000')
        if st == 3:
            await pg.fill('#onbIn', '60,000')
        if st == 4:
            await pg.fill('#onbIn', '900,000')
            if await pg.locator('#onbDay').count():
                await pg.fill('#onbDay', '15')
        if st == 5 and await pg.locator('[data-action=onb-hw]').count():
            await pg.locator('[data-action=onb-hw]').nth(1).click(); await C.esperar(pg, 400)
        for a in ('onb-finish', 'onb-next'):
            loc = pg.locator(f'[data-action={a}]')
            if await loc.count() and await loc.first.is_visible():
                await loc.first.click(); await C.esperar(pg, 450); break
    return not await pg.evaluate("()=>onb()")


async def c_nueva_bienvenida(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, None)
    C.ok(R, 'control_la_bienvenida_termina', await terminar_bienvenida(pg))
    g = await guardado(pg)
    C.ok(R, 'control_startAt_guardado_2026_11_13', g['startAt'] == HOY, g)
    R['errores'] = errs; await ctx.close()
    return R


def sin_deudas():
    e = C.estado([], budget=0, planDone=False)
    assert 'startAt' not in e
    return e


async def c_nueva_deuda(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, sin_deudas())
    await agregar_deuda(pg, R, 'Tarjeta Primera')
    g = await guardado(pg)
    C.ok(R, 'control_1_deuda', g['n_deudas'] == 1, g)
    C.ok(R, 'control_startAt_guardado_2026_11_13', g['startAt'] == HOY, g)
    R['errores'] = errs; await ctx.close()
    return R


async def c_nueva_plan(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, sin_deudas())
    await K.wiz_paso1(pg)
    await K.clic(pg, '.wiz [data-action=wiz-add]', 450)
    for _ in range(8):
        st = await pg.evaluate("()=>wiz&&wiz.step")
        if st is None or st == 5:
            break
        if st == 4 and await pg.locator('.wiz [data-action=wiz-choose]').count():
            await pg.locator('.wiz [data-action=wiz-choose]').first.click(); await C.esperar(pg, 400); continue
        await K.clic(pg, '.wiz [data-action=wiz-next]', 450)
    await K.clic(pg, '.wiz [data-action=wiz-finish]', 900)
    g = await guardado(pg)
    C.ok(R, 'control_1_deuda', g['n_deudas'] == 1, g)
    C.ok(R, 'control_startAt_guardado_2026_11_13', g['startAt'] == HOY, g)
    R['errores'] = errs; await ctx.close()
    return R


CASOS = [('a_cero_bamt', c_cero_bamt), ('a_pagado_bamt', c_pagado_bamt), ('a_cero_paso2', c_cero_paso2), ('a_pagado_paso2', c_pagado_paso2),
         ('ctrl_debe_avisa', c_debe_avisa), ('b_otra_deuda', c_otra_deuda), ('b_rehacer_plan', c_rehacer_plan),
         ('ctrl_nueva_bienvenida', c_nueva_bienvenida), ('ctrl_nueva_deuda', c_nueva_deuda), ('ctrl_nueva_plan', c_nueva_plan)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/q58_cero_inicio.py (spec 116-Q58: 6bu.9 y 6bu.18)')
