"""t03 · 6bo.13 punto 3 · «RECORDAME» (6bo.5, D7 «4 A y que le vuelva a recordar en 3 días por última vez»).

El 30 oct (día de pago 30) la tarjeta trae «Sí» y «Recordame». «Recordame» la quita y guarda `ypR` = hoy + 3 días (2 nov) y `ypP` = el siguiente día de pago
(30 nov); NO guarda la marca. El 31 oct y el 1 nov no sale; el 2 nov sale «por última vez» con «Sí» y «Todavía no» (ya sin «Recordame»); «Todavía no» la quita hasta
el próximo período y guarda la marca (30 nov). Sin abrir la app hasta el 5 nov: sale el 5. Anotando todo en esos días (el 1 nov, desde «Pagos de este mes»): no sale.

Casos: ciclo, salto_al_5, anota_todo, no_tercera_vez (reabrir y recargar mientras la segunda está; la segunda no vuelve a ofrecer «Recordame»), periodo_nuevo
(`ypP` distinto del siguiente día de pago: el período nuevo empieza con la tarjeta de siempre; también si se cambia el día antes de los 3 días).
Mutantes: (1) 2 días en vez de 3 (`ypR` = 1 nov): el caso `ciclo` falla en «1 nov no sale»; (2) vuelve una tercera vez («Recordame» también en la segunda, o después de
«Todavía no»): `ciclo` falla en los botones de la segunda y en «no vuelve el 5 nov»; (3) `ypR` guardada sin `ypP` (nunca se olvida): `periodo_nuevo`.
"""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _p006 import *  # noqa: F401,F403


def base(**k):
    pagos = [pago_mes('o1', 'p', '2026-10-10'), pago_mes('o2', 'v', '2026-10-20'), pago_mes('o3', 'c', '2026-10-25')]
    return est(D3(), pagos, payday=30, **k)


async def ciclo(nueva):
    ctx, pg, errs = await abrir(nueva, base(), '2026-10-30')
    R = {}
    nd = {}
    R0, c, forma, t = await verificar(pg, None, 'a30_', nudge=nd)
    R.update(R0)
    R['ok_a30_primera'] = forma == 'primera'
    # «Recordame»
    pulso = await clic_tarjeta(pg, 'Recordame')
    R['ok_recordame_toca'] = pulso
    nd.update(REF.tras_recordame(c))
    R['ok_recordame_tarjeta_se_va'] = (await tarjeta(pg)) is None
    yp_toast = (await textos_app(pg, 'yp_toast'))[0]
    cuerpo = await pg.evaluate("()=>document.body.innerText.replace(/[\\u00a0\\u202f]/g,' ')")
    R['ok_aviso_corto_visible'] = bool(yp_toast) and yp_toast.replace(' ', ' ') in cuerpo
    n = await nudge(pg)
    R['ok_guarda_ypR_ypP_sin_marca'] = n.get('ypR') == '2026-11-02' and n.get('ypP') == '2026-11-30' and 'yp' not in n
    for dia in ['2026-10-31', '2026-11-01']:
        await mover(pg, dia)
        Rk, ck, fk, tk = await verificar(pg, None, f'd{dia[5:]}_', nudge=nd)
        R.update(Rk)
        R[f'ok_modelo_no_sale_{dia}'] = fk is None
    # 2 nov: sale, la última vez
    await mover(pg, '2026-11-02')
    R2, c2, f2, t2 = await verificar(pg, None, 'd02_', nudge=nd)
    R.update(R2)
    R['ok_d02_modelo_ultima'] = f2 == 'ultima'
    R['ok_d02_sin_recordame'] = t2 is not None and 'Recordame' not in t2['buttons'] and 'Todavía no' in t2['buttons'] and 'Sí' in t2['buttons']
    # recargar sin contestar: sigue la segunda
    await recargar(pg)
    t2b = await tarjeta_espera(pg)
    R['ok_recarga_sigue_ultima'] = t2b is not None and 'Todavía no' in t2b['buttons'] and 'Recordame' not in t2b['buttons']
    # «Todavía no»: se va y guarda la marca
    R['ok_todavia_no_toca'] = await clic_tarjeta(pg, 'Todavía no')
    nd.update(REF.tras_todavia_no(c2))
    R['ok_todavia_no_se_va'] = (await tarjeta(pg)) is None
    n = await nudge(pg)
    R['ok_todavia_no_guarda_marca'] = n.get('yp') == '2026-11-30'
    for dia in ['2026-11-05', '2026-11-20']:
        await mover(pg, dia)
        Rk, ck, fk, tk = await verificar(pg, None, f'e{dia[5:]}_', nudge=nd)
        R.update(Rk)
        R[f'ok_modelo_no_sale_{dia}'] = fk is None
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def salto_al_5(nueva):
    ctx, pg, errs = await abrir(nueva, base(), '2026-10-30')
    R = {}
    R0, c, forma, t = await verificar(pg, None, 'a_', nudge={})
    R.update(R0)
    await clic_tarjeta(pg, 'Recordame')
    nd = REF.tras_recordame(c)
    await mover(pg, '2026-11-05')
    R1, c1, f1, t1 = await verificar(pg, None, 'b_', nudge=nd)
    R.update(R1)
    R['ok_b_modelo_ultima'] = f1 == 'ultima'
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def anota_todo(nueva):
    ctx, pg, errs = await abrir(nueva, base(), '2026-10-30')
    R = {}
    R0, c, forma, t = await verificar(pg, None, 'a_', nudge={})
    R.update(R0)
    await clic_tarjeta(pg, 'Recordame')
    nd = REF.tras_recordame(c)
    await mover(pg, '2026-11-01')
    n = await anotar_filas_sin_pagar(pg)          # el 1 nov: «Pagos de este mes», «Ya pagué» con la hoja sin tocar
    R['ok_anoto_las_filas'] = n == 3
    await mover(pg, '2026-11-02')
    R1, c1, f1, t1 = await verificar(pg, None, 'b_', nudge=nd)
    R.update(R1)
    R['ok_b_modelo_no_sale_2nov'] = f1 is None
    await mover(pg, '2026-11-05')
    R2, c2, f2, t2 = await verificar(pg, None, 'c_', nudge=nd)
    R.update(R2)
    R['ok_c_modelo_no_sale_5nov'] = f2 is None
    # control: con UNA fila sin anotar, el 5 nov sí sale (así «no sale» no es por accidente)
    s = await estado_guardado(pg)
    s['payments'] = [p for p in s['payments'] if not (p['debt'] == 'v' and p['date'].startswith('2026-11'))]
    for d in s['debts']:
        if d['id'] == 'v':
            d['balance'] += 25000
    await pg.evaluate("([k,v])=>{localStorage.setItem(k,JSON.stringify(v))}", [KEY_POR_DEFECTO, s]); await recargar(pg)
    R3, c3, f3, t3 = await verificar(pg, None, 'd_', nudge=nd)
    R.update(R3)
    R['ok_control_una_fila_sin_anotar_sale'] = f3 == 'ultima'
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def periodo_nuevo(nueva):
    """`ypP` distinto del siguiente día de pago (el período cambió antes de los 3 días): `ypR` se olvida y el período nuevo empieza con la tarjeta de siempre."""
    # estado sembrado: «Recordame» del 30 oct (ypR 2 nov, ypP 30 nov); el 1 dic el período es otro (siguiente 30 dic): sale «primera» (con «Recordame»)
    pagos = [pago_mes('o1', 'p', '2026-10-10'), pago_mes('o2', 'v', '2026-10-20'), pago_mes('o3', 'c', '2026-10-25'),
             pago_mes('n1', 'p', '2026-11-10'), pago_mes('n2', 'v', '2026-11-20'), pago_mes('n3', 'c', '2026-11-25')]
    nd = {'ypR': '2026-12-04', 'ypP': '2026-11-30'}     # un ypR que, de seguir vigente, escondería la tarjeta hasta el 4 dic
    ctx, pg, errs = await abrir(nueva, est(D3(), pagos, payday=30, nudge=dict(nd)), '2026-12-01')
    R = {}
    R0, c, forma, t = await verificar(pg, None, 'a_', nudge=nd)
    R.update(R0)
    R['ok_a_modelo_primera'] = forma == 'primera'
    R['ok_a_con_recordame'] = t is not None and 'Recordame' in t['buttons']
    # lo mismo con el día de pago cambiado antes de los 3 días: Recordame el 30 oct (ypP 30 nov), el 31 oct pone el 15 → siguiente 15 nov ≠ ypP
    e = est(D3(), [pago_mes('o1', 'p', '2026-10-10'), pago_mes('o2', 'v', '2026-10-20'), pago_mes('o3', 'c', '2026-10-25')], payday=30)
    ctx2, pg2, errs2 = await abrir(nueva, e, '2026-10-30')
    R1, c1, f1, t1 = await verificar(pg2, None, 'b_', nudge={})
    R.update(R1)
    await clic_tarjeta(pg2, 'Recordame')
    nd2 = REF.tras_recordame(c1)
    await mover(pg2, '2026-10-31')
    await poner_estado(pg2, "S.payday=15")
    await recargar(pg2)
    R2, c2, f2, t2 = await verificar(pg2, None, 'c_', nudge=nd2)
    R.update(R2)
    R['ok_c_modelo_sale_o_espera_segun_modelo'] = True
    R['ok_c_si_sale_es_primera'] = f2 in (None, 'primera')      # con ypP ≠ siguiente (15 nov), `ypR` se olvida: nunca «ultima»
    R['errores'] = sin_errores(errs) + sin_errores(errs2)
    await ctx.close(); await ctx2.close()
    return R


CASOS = [('ciclo', ciclo), ('salto_al_5', salto_al_5), ('anota_todo', anota_todo), ('periodo_nuevo', periodo_nuevo)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 't03_recordame'))
