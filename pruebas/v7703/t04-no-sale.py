"""t04-no-sale · spec 6t.6 «Pruebas»: la pregunta NO sale en la gracia, con «Pagado ✓», la primera vez, en uno de una sola vez, ni con
yrCubre(y) ≤ yrNextYear(y) − 2.

390 × 844, español, de día; Marchamo sin pagar en todos. En cada uno se abre la hoja del gasto desde «Gastos del año» de Tu plata.
  a) en la gracia: Riteve marcado el 28 oct 2026 con «El que pasó» (cubre 2026), relojes 1 oct 2027 y 30 nov 2027 (la gracia del de 2027,
     Y = 2028): la hoja ofrece «Ya lo pagué»; al tocarlo sale «¿De cuál setiembre es este pago?» (6t.2 b) y nada de 6t.6
                                                                     (con la v7.70.1 falla: no tiene la gracia; con la v7.70.2 pasa)
  b) con «Pagado ✓»: Riteve con «El próximo» (next = 1, cubre 2027) el 15 dic 2026 (resta 0), y con «El que pasó» el 15 nov 2026 (en la
     gracia de su cobro: «Pagado ✓»): la hoja no ofrece «Ya lo pagué» sino «Todavía no lo pagué»; tocarlo no trae la pregunta y borra paid
  c) la primera vez (sin paid), 15 dic 2026 y 20 ago 2027: «Ya lo pagué» guarda paid = hoy sin next en el acto, con el aviso de siempre, y la
     hoja dice «Pagado ✓»; nada de 6t.6 ni de 6t.2 b
  d) una sola vez: Lentes (₡90,000, setiembre, una sola vez) pagado el 28 oct 2026, reloj 15 dic 2026 (donde uno de cada año preguntaría):
     «Pagado ✓» con «Todavía no lo pagué»; tocarlo y después «Ya lo pagué» guarda en el acto, sin pregunta
     (uno de una sola vez con paid siempre está «Pagado ✓» y sin paid es la primera vez: la regla no lo alcanza por ningún lado)
  e) yrCubre ≤ yrNextYear − 2: Riteve pagado el 28 oct 2025 sin next (cubre 2025), reloj 15 mar 2027 (Y = 2027); y pagado el 10 set 2025
     (k = 0, cubre 2025), reloj 15 dic 2026 (Y = 2027): «Ya lo pagué» guarda en el acto, sin pregunta
Con la v7.70.1 y la v7.70.2 pasan b, c, d y e (como hoy); a pasa con la v7.70.2.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7703 import (RITEVE, RIT_PASO, RIT_PROX, est_con, reloj, fecha, modelo_pregunta, anual_estado, cubre, anio_siguiente, en_gracia,  # noqa: E402
                    ir, abrir_gasto, hoja, es_otra, es_cual, algo_de_otra, tocar_ya_lo_pague, guardado_js, vaciar_aviso, aviso, tx_app, solo_este)

LENTES = {'id': 'ln', 'name': 'Lentes', 'amount': 90000, 'month': 9, 'once': True, 'paid': '2026-10-28'}


async def abrir(nueva, est, dia, yid):
    ctx, pg, errs = await nueva(est=est, reloj=reloj(dia))
    await ir(pg, 'savings')
    await abrir_gasto(pg, yid)
    return ctx, pg, errs, await hoja(pg)


async def guarda_en_el_acto(R, k, pg, yid, dia, nombre):
    """Toca «Ya lo pagué»: no sale nada de 6t.6 ni de 6t.2 b; queda paid = hoy sin next, el aviso de siempre y la hoja dice «Pagado ✓»."""
    await vaciar_aviso(pg)
    R[f'ok_control_{k}_ofrece_ya_lo_pague'] = await tocar_ya_lo_pague(pg, yid)
    h = await hoja(pg)
    R[f'ok_{k}_sin_pregunta'] = not algo_de_otra(h)
    R[f'ok_{k}_sin_la_de_la_gracia'] = not es_cual(h)
    g = await pg.evaluate(guardado_js(yid))
    R[f'info_{k}_guardado'] = g
    R[f'ok_{k}_guardado_en_el_acto'] = bool(g) and g.get('paid') == dia and 'next' not in g
    esp = await tx_app(pg, 'yv_paid_toast', name=nombre)
    R[f'ok_{k}_aviso_de_siempre'] = bool(esp) and await aviso(pg) == esp
    pagado = await tx_app(pg, 'yv_row_paid')
    R[f'ok_{k}_hoja_dice_pagado'] = bool(h) and h['todavia_no'] and pagado in h['texto']


async def caso(nueva):
    R = {}
    # a) en la gracia
    for k, dia in (('a_gracia_1oct27', '2027-10-01'), ('a_gracia_30nov27', '2027-11-30')):
        est = est_con(RIT_PASO); hoy = fecha(reloj(dia)); y = est['yearly'][1]
        R[f'ok_control_{k}_modelo'] = (en_gracia(y, hoy) and anual_estado(y, hoy) is None and cubre(y) == anio_siguiente(y, hoy) - 2
                                       and not modelo_pregunta(y, hoy))
        ctx, pg, errs, h0 = await abrir(nueva, est, dia, 'rv')
        R[f'ok_control_{k}_ofrece_ya_lo_pague'] = bool(h0) and h0['ya_lo_pague']
        await tocar_ya_lo_pague(pg, 'rv')
        h = await hoja(pg)
        R[f'info_{k}_hoja'] = h and h['texto'][:200]
        R[f'ok_{k}_sale_la_de_la_gracia'] = es_cual(h)
        R[f'ok_{k}_sin_pregunta'] = not algo_de_otra(h)
        R[f'errores_{k}'] = errs
        await ctx.close()
    # b) con «Pagado ✓»
    for k, dia, y0 in (('b_pagado_next_15dic26', '2026-12-15', RIT_PROX), ('b_pagado_gracia_15nov26', '2026-11-15', RIT_PASO)):
        est = est_con(y0); hoy = fecha(reloj(dia))
        R[f'ok_control_{k}_modelo'] = anual_estado(est['yearly'][1], hoy) is not None
        ctx, pg, errs, h0 = await abrir(nueva, est, dia, 'rv')
        R[f'ok_{k}_ofrece_todavia_no'] = bool(h0) and h0['todavia_no'] and not h0['ya_lo_pague']
        R[f'ok_{k}_sin_pregunta_al_abrir'] = bool(h0) and not algo_de_otra(h0)
        b = pg.locator('#sheet [data-action=yearly-unpaid][data-id="rv"]')
        if await b.count():
            await b.click(); await pg.wait_for_timeout(500)
        h = await hoja(pg)
        R[f'ok_{k}_todavia_no_sin_pregunta'] = not algo_de_otra(h)
        g = await pg.evaluate(guardado_js('rv'))
        R[f'ok_{k}_todavia_no_borra_paid'] = bool(g) and not g.get('paid') and 'next' not in g
        R[f'errores_{k}'] = errs
        await ctx.close()
    # c) la primera vez
    for k, dia in (('c_primera_15dic26', '2026-12-15'), ('c_primera_20ago27', '2027-08-20')):
        est = est_con(RITEVE); hoy = fecha(reloj(dia))
        R[f'ok_control_{k}_modelo'] = not modelo_pregunta(est['yearly'][1], hoy) and not en_gracia(est['yearly'][1], hoy)
        ctx, pg, errs, h0 = await abrir(nueva, est, dia, 'rv')
        await guarda_en_el_acto(R, k, pg, 'rv', dia, 'Riteve')
        R[f'errores_{k}'] = errs
        await ctx.close()
    # d) una sola vez
    k, dia = 'd_una_vez_15dic26', '2026-12-15'
    est = est_con(LENTES); hoy = fecha(reloj(dia))
    R[f'ok_control_{k}_modelo'] = anual_estado(est['yearly'][1], hoy) == 'resta0' and not modelo_pregunta(est['yearly'][1], hoy)
    ctx, pg, errs, h0 = await abrir(nueva, est, dia, 'ln')
    R[f'ok_{k}_ofrece_todavia_no'] = bool(h0) and h0['todavia_no'] and not h0['ya_lo_pague']
    R[f'ok_{k}_sin_pregunta_al_abrir'] = bool(h0) and not algo_de_otra(h0)
    b = pg.locator('#sheet [data-action=yearly-unpaid][data-id="ln"]')
    if await b.count():
        await b.click(); await pg.wait_for_timeout(500)
    R[f'ok_{k}_todavia_no_sin_pregunta'] = not algo_de_otra(await hoja(pg))
    await guarda_en_el_acto(R, k, pg, 'ln', dia, 'Lentes')
    R[f'errores_{k}'] = errs
    await ctx.close()
    # e) yrCubre ≤ yrNextYear − 2
    for k, dia, y0 in (('e_viejo_15mar27', '2027-03-15', dict(RITEVE, paid='2025-10-28')),
                       ('e_viejo_15dic26', '2026-12-15', dict(RITEVE, paid='2025-09-10'))):
        est = est_con(y0); hoy = fecha(reloj(dia)); y = est['yearly'][1]
        R[f'ok_control_{k}_modelo'] = (cubre(y) <= anio_siguiente(y, hoy) - 2 and anual_estado(y, hoy) is None and not en_gracia(y, hoy)
                                       and not modelo_pregunta(y, hoy))
        ctx, pg, errs, h0 = await abrir(nueva, est, dia, 'rv')
        await guarda_en_el_acto(R, k, pg, 'rv', dia, 'Riteve')
        R[f'errores_{k}'] = errs
        await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t04-no-sale', caso)
