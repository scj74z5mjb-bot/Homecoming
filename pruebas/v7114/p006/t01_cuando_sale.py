"""t01 · 6bo.13 punto 1 · CUÁNDO SALE: el día de pago; la primera apertura después; no antes; no dos veces en el período; recargar sin contestar la trae;
después de contestar no. Reloj fijo, hora de Costa Rica. Referencia: ref_p006.py (6bo.2). Cada caso falla con la v7.113 (no hay tarjeta).

Estado base: día de pago 30; Visa (20), Préstamo (10) y Carro (25) con lo de octubre ya pagado; la marca `yp` del período anterior (30 oct) para que
«no antes» se pueda ver. Hoy 30 oct: ventana del 30 oct al 29 nov, con las tres filas de noviembre.

Mutante (se aplica después, sobre el código nuevo): la marca comparada con «no es» (`yp !== next`) en vez de «anterior» (`yp < next`). Lo ve el caso
`marca_futura` (marca después del siguiente día de pago: con «no es» la tarjeta sale) y `marca_rota`/t02. Otro mutante: la tarjeta sale en la v7.113
sin la marca (`yp` ignorada): lo ven `no_antes` y `no_dos_veces`.
"""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _p006 import *  # noqa: F401,F403


def base(**k):
    pagos = [pago_mes('o1', 'p', '2026-10-10'), pago_mes('o2', 'v', '2026-10-20'), pago_mes('o3', 'c', '2026-10-25')]
    return est(D3(), pagos, payday=30, nudge=k.pop('nudge', {'yp': '2026-10-30'}), **k)


ND = {'yp': '2026-10-30'}          # lo que S.nudge debe tener (la marca del período anterior)


async def dia_de_pago(nueva):
    ctx, pg, errs = await abrir(nueva, base(), '2026-10-30')
    R, c, forma, t = await verificar(pg, nudge=ND)
    R['ok_modelo_dice_sale'] = forma == 'primera'
    R['info_filas'] = leidas_filas(t)
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def no_antes(nueva):
    # 29 oct: la marca (30 oct) es la del siguiente día de pago de este período → no sale, aunque haya una fila sin pagar (Luz, 25 oct)
    d = D3() + [deuda('l', 'Luz', 'cuotas', 50000, 5000, 25, apr=0, n=10)]
    e = est(d, [pago_mes('o1', 'p', '2026-10-10'), pago_mes('o2', 'v', '2026-10-20'), pago_mes('o3', 'c', '2026-10-25')], payday=30, nudge=dict(ND))
    ctx, pg, errs = await abrir(nueva, e, '2026-10-29')
    R, c, forma, t = await verificar(pg, None, 'a_', nudge=ND)
    R['ok_modelo_no_sale'] = forma is None
    # control: la misma foto sin marca → sale (con la fila de Luz del 25 oct)
    s = await estado_guardado(pg)
    s['nudge'] = {}
    await pg.evaluate("([k,v])=>{localStorage.setItem(k,JSON.stringify(v))}", [KEY_POR_DEFECTO, s])
    await recargar(pg)
    R2, c2, f2, t2 = await verificar(pg, None, 'b_', nudge={})
    R.update(R2)
    R['ok_control_sin_marca_modelo_sale'] = f2 == 'primera'
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def primera_despues(nueva):
    # no abrió el 30 ni el 31 oct; abre el 3 nov por primera vez en el período: sale con lo de la ventana (las filas de noviembre)
    ctx, pg, errs = await abrir(nueva, base(), '2026-11-03')
    R, c, forma, t = await verificar(pg, nudge=ND)
    R['ok_modelo_dice_sale'] = forma == 'primera'
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def no_dos_veces(nueva):
    # 30 oct: «Sí», se anota UNA de las tres filas desde la hoja y se cierra; ni el 31 oct, ni el 3 nov, ni el 29 nov vuelve; el 1 dic (período nuevo) sí
    ctx, pg, errs = await abrir(nueva, base(), '2026-10-30')
    R = {}
    nd = dict(ND)
    R0, c, forma, t = await verificar(pg, None, 'el30_', nudge=nd)
    R.update(R0)
    if t:
        await clic_tarjeta(pg, 'Sí')
        nd.update(REF.tras_si(c))
        h = await hoja(pg)
        R['ok_hoja_abierta'] = bool(h) and bool(h['rows'])
        if h and h['rows']:
            await pg.locator('#sheet #mpPay').first.click(); await esperar(pg, 450)
            await pg.locator('#sheet [data-action=pay-confirm]').first.click(); await esperar(pg, 800)
            await cerrar(pg); await cerrar(pg)
    s = await estado_app(pg)
    R['ok_marca_guardada'] = (s.get('nudge') or {}).get('yp') == nd['yp'] == '2026-11-30'
    await recargar(pg)
    R['ok_recargar_despues_no_sale'] = (await tarjeta(pg)) is None
    for dia in ['2026-10-31', '2026-11-03', '2026-11-29']:
        await mover(pg, dia)
        Rk, ck, fk, tk = await verificar(pg, None, f'd{dia[5:]}_', nudge=nd)
        R.update(Rk)
        R[f'ok_modelo_no_sale_{dia}'] = fk is None
    # período nuevo (30 nov): lo de noviembre quedó atrás (sin pagar) y espera hasta el 1 dic; el 1 dic sale con las filas de diciembre
    await agregar_pagos(pg, [pago_mes('n1', 'p', '2026-11-10'), pago_mes('n2', 'v', '2026-11-20'), pago_mes('n3', 'c', '2026-11-25')])
    await mover(pg, '2026-12-01')
    R2, c, forma, t = await verificar(pg, None, 'dic_', nudge=nd)
    R.update(R2)
    R['ok_dic_modelo_sale'] = forma == 'primera'
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def recargar_sin_contestar(nueva):
    ctx, pg, errs = await abrir(nueva, base(), '2026-10-30')
    R = {}
    for i in range(3):
        Ri, c, forma, t = await verificar(pg, None, f'c{i + 1}_', nudge=ND)
        R.update(Ri)
        R[f'ok_c{i + 1}_modelo_sale'] = forma == 'primera'
        await recargar(pg)
    s = await estado_app(pg)
    R['ok_no_guardo_marca_nueva'] = (s.get('nudge') or {}) == ND   # recargar sin contestar no cambia nada (6bo.2 regla 10)
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def marca_futura(nueva):
    # marca después del siguiente día de pago (30 dic > 30 nov): no sale. MUTANTE «no es»: sale.
    nd = {'yp': '2026-12-30'}
    ctx, pg, errs = await abrir(nueva, base(nudge=dict(nd)), '2026-10-30')
    R, c, forma, t = await verificar(pg, None, 'a_', nudge=nd)
    R['ok_modelo_no_sale'] = forma is None
    # control: la misma foto con la marca del período anterior → sale
    s = await estado_guardado(pg); s['nudge'] = dict(ND)
    await pg.evaluate("([k,v])=>{localStorage.setItem(k,JSON.stringify(v))}", [KEY_POR_DEFECTO, s]); await recargar(pg)
    R2, c2, f2, t2 = await verificar(pg, None, 'b_', nudge=ND); R.update(R2)
    R['ok_control_marca_vieja_sale'] = f2 == 'primera'
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def marca_rota(nueva):
    # una marca que no es AAAA-MM-DD cuenta como «no hay marca» (6bo.2 regla 6): sale
    R = {}
    for k, v in enumerate(['basura', '2026-13-45', '30/10/2026', '', 12345, None]):
        nd = {'yp': v}
        ctx, pg, errs = await abrir(nueva, base(nudge=dict(nd)), '2026-10-30')
        Rk, c, forma, t = await verificar(pg, None, f'm{k}_', nudge=nd)
        R.update(Rk)
        R[f'ok_m{k}_modelo_sale'] = forma == 'primera'
        R[f'errores{k}'] = sin_errores(errs)
        await ctx.close()
    return R


async def ctrl_periodo_de_la_app(nueva):
    """CONTROL (no depende de P006): `paydays()` de la app calza con el período del modelo (6bo.2 regla 1), con un día de pago de 1 a 31 en varias fechas."""
    ctx, pg, errs = await abrir(nueva, base(), '2026-10-30')
    R = {}
    malos = []
    for P in range(1, 32):
        await pg.evaluate("(P)=>{S.payday=P;save(true)}", P)
        for hoy in ['2026-01-31', '2026-02-28', '2027-02-27', '2028-02-29', '2026-04-30', '2026-11-01', '2026-11-30', '2026-12-31', '2027-03-01']:
            await pg.clock.set_system_time(reloj(hoy))
            got = await pg.evaluate("()=>{const p=paydays();const f=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');return [f(p.last),f(p.next)]}")
            last, nxt = REF.periodo(fecha(hoy), P)
            if got != [REF.iso(last), REF.iso(nxt)]:
                malos.append((P, hoy, got, [REF.iso(last), REF.iso(nxt)]))
    R['ok_ctrl_paydays_igual_al_modelo'] = not malos
    R['info_malos'] = malos[:5]
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


CASOS = [('dia_de_pago', dia_de_pago), ('no_antes', no_antes), ('primera_despues', primera_despues), ('no_dos_veces', no_dos_veces),
         ('recargar_sin_contestar', recargar_sin_contestar), ('marca_futura', marca_futura), ('marca_rota', marca_rota),
         ('ctrl_periodo_de_la_app', ctrl_periodo_de_la_app)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 't01_cuando_sale'))
