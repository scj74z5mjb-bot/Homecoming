"""t03b · 6bo.13 punto 3b · «SÍ» Y CERRAR LA HOJA SIN ANOTAR (6bo.6 punto 5, «hueco 4a de la revisión»).

El 30 oct, «Sí» abre la hoja «Pagos hasta el {date}» y guarda `yp` (marca = 30 nov) y `ypS` = 30 oct. Si se cierra sin anotar nada, la tarjeta vuelve UNA sola vez, el
día siguiente (31 oct), la primera vez que se abre Hoy: mismo título, mismas cajitas, y un solo botón, «Anotar» (`pp_add`), que abre la misma hoja. Si se vuelve a cerrar
sin anotar, no sale más en el período (ni el 1 nov, ni el 3, ni el 29). Con un pago anotado desde «Sí» (aunque sea uno), no vuelve. Nunca vuelve después del fin del período:
el 1 dic la tarjeta que sale es la de siempre (período nuevo), no «Anotar».

Casos: cierra_sin_anotar, anota_una_y_cierra, no_pasa_al_periodo_nuevo.
Mutantes: (1) vuelve todos los días (no se acuerda de que ya volvió): `cierra_sin_anotar` falla en «no vuelve el 1 nov / 3 nov / 29 nov»; (2) vuelve con «Sí» y
«Recordame» (la tarjeta de siempre otra vez): `cierra_sin_anotar` falla en los botones («solo Anotar»); (3) no mira si se anotó algo desde «Sí»:
`anota_una_y_cierra` falla; (4) vuelve el mismo día 30 oct (sin esperar al día siguiente): `cierra_sin_anotar` falla en «el 30 oct, recargando, no sale».
"""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _p006 import *  # noqa: F401,F403


def base():
    pagos = [pago_mes('o1', 'p', '2026-10-10'), pago_mes('o2', 'v', '2026-10-20'), pago_mes('o3', 'c', '2026-10-25')]
    return est(D3(), pagos, payday=30)


async def cierra_sin_anotar(nueva):
    ctx, pg, errs = await abrir(nueva, base(), '2026-10-30')
    R = {}
    nd = {}
    R0, c, forma, t = await verificar(pg, None, 'a_', nudge=nd)
    R.update(R0)
    filas_tarjeta = leidas_filas(t)
    h1 = await tocar_si(pg)
    nd.update(REF.tras_si(c))
    R['ok_hoja_abre'] = bool(h1)
    esp_titulo = f'Pagos hasta el {dm(REF.hasta_el(c))}'
    R['ok_hoja_titulo'] = bool(h1) and h1['title'] == esp_titulo
    R['ok_hoja_mismas_filas'] = bool(h1) and [(r['id'], r['mes'], r['amt']) for r in h1['rows'] if not r['done']] == [(a, b, d) for a, b, _, d in filas_tarjeta]
    n = await nudge(pg)
    R['ok_guarda_marca_y_ypS'] = n.get('yp') == '2026-11-30' and n.get('ypS') == '2026-10-30'
    await cerrar(pg)
    R['ok_cierra_sin_anotar'] = not await hoja_abierta(pg)
    s = await estado_app(pg)
    R['ok_nada_anotado'] = len([p for p in s['payments'] if p['date'] >= '2026-10-30']) == 0
    # el mismo día, recargando: no sale (vuelve el día siguiente)
    await recargar(pg)
    R['ok_30oct_recarga_no_sale'] = (await tarjeta(pg)) is None
    # 31 oct: «Anotar», solo ese botón, mismas cajitas
    await mover(pg, '2026-10-31')
    R1, c1, f1, t1 = await verificar(pg, None, 'b_', nudge=nd)
    R.update(R1)
    R['ok_b_modelo_anotar'] = f1 == 'anotar'
    R['ok_b_solo_anotar'] = t1 is not None and t1['buttons'] == ['Anotar']
    R['ok_b_mismas_cajitas'] = [(r[0], r[1], r[3]) for r in leidas_filas(t1)] == [(a, b, d) for a, b, _, d in filas_tarjeta]
    R['ok_b_mismo_titulo'] = t1 is not None and t is not None and t1['title'] == t['title']
    # «Anotar» abre la misma hoja
    if t1:
        await clic_tarjeta(pg, 'Anotar')
        h2 = await hoja(pg)
        R['ok_anotar_abre_la_misma_hoja'] = bool(h2) and h2['title'] == esp_titulo and [(r['id'], r['mes'], r['amt'], r['done']) for r in h2['rows']] == [(r['id'], r['mes'], r['amt'], r['done']) for r in h1['rows']]
        await cerrar(pg)
    # cerrada otra vez sin anotar: no vuelve en el período
    await recargar(pg)
    R['ok_31oct_recarga_no_sale'] = (await tarjeta(pg)) is None
    for dia in ['2026-11-01', '2026-11-03', '2026-11-29']:
        await mover(pg, dia)
        Rk, ck, fk, tk = await verificar(pg, None, f'd{dia[5:]}_', nudge=nd, anotar_cerrada=True)   # «Anotar» ya salió y se cerró: no vuelve en el período (6bo.6 punto 5)
        R.update(Rk)
        R[f'ok_modelo_no_sale_{dia}'] = fk is None
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def anota_una_y_cierra(nueva):
    ctx, pg, errs = await abrir(nueva, base(), '2026-10-30')
    R = {}
    R0, c, forma, t = await verificar(pg, None, 'a_', nudge={})
    R.update(R0)
    nd = REF.tras_si(c)
    h = await tocar_si(pg)
    hechas = await anotar_en_hoja_abierta(pg, tope=1)
    R['ok_anoto_una'] = len(hechas) == 1
    await cerrar(pg); await cerrar(pg)
    for dia in ['2026-10-31', '2026-11-03']:
        await mover(pg, dia)
        Rk, ck, fk, tk = await verificar(pg, None, f'd{dia[5:]}_', nudge=nd)
        R.update(Rk)
        R[f'ok_modelo_no_sale_{dia}'] = fk is None
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def no_pasa_al_periodo_nuevo(nueva):
    ctx, pg, errs = await abrir(nueva, base(), '2026-10-30')
    R = {}
    R0, c, forma, t = await verificar(pg, None, 'a_', nudge={})
    R.update(R0)
    nd = REF.tras_si(c)
    await tocar_si(pg)
    await cerrar(pg)
    await agregar_pagos(pg, [pago_mes('n1', 'p', '2026-11-10'), pago_mes('n2', 'v', '2026-11-20'), pago_mes('n3', 'c', '2026-11-25')])
    await mover(pg, '2026-12-01')
    R1, c1, f1, t1 = await verificar(pg, None, 'b_', nudge=nd)
    R.update(R1)
    R['ok_b_modelo_primera'] = f1 == 'primera'
    R['ok_b_no_es_anotar'] = t1 is not None and t1['buttons'] != ['Anotar']
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


CASOS = [('cierra_sin_anotar', cierra_sin_anotar), ('anota_una_y_cierra', anota_una_y_cierra), ('no_pasa_al_periodo_nuevo', no_pasa_al_periodo_nuevo)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 't03b_si_cerrar'))
