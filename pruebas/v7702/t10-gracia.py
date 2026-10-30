"""t10-gracia · spec 6t.2 b (F1, G = 2, opción A «la app pregunta») y 6t.5 punto 5 (el dato y.next).

390 × 844, español. Riteve ₡14,500, mes de cobro setiembre (round(14,500 ÷ 12) = ₡1,208), y Marchamo ₡210,000 (diciembre) sin pagar.
  a) reloj 28 oct 2026 (k = 1, en la gracia): «Ya lo pagué» → la hoja pregunta «¿De cuál … es este pago?» con «El que pasó» (Set. 2026,
     «Seguís apartando», marcada con ✓) y «El próximo» (Set. 2027, «Dejás de apartar») y «Guardar»; todavía no se guardó nada.
     «Guardar» con lo marcado → y.paid = 2026-10-28, sin next; la cuenta sigue restando ₡1,208 (Gastos del año −₡18,708); la lista dice
     «Pagado ✓» y CONSERVA «₡1,208 al mes»; la hoja dice «Apartá al mes» ₡1,208          (falla la pregunta; los montos ya dan con la v7.70.1)
  b) «Todavía no lo pagué» (borra paid y next); «Ya lo pagué» otra vez → «El próximo» → «Guardar» → y.next = 1; resta ₡0
     (Gastos del año −₡17,500); la lista «Pagado ✓» sin «al mes»; la hoja ₡0                                                      (falla)
  i) estado con paid y next = 1: «Todavía no lo pagué» borra paid y next, y vuelve a restar ₡1,208                (falla: la v7.70.1 deja next)
  c) estado con Riteve pagado el 28 oct 2026 sin next, reloj 30 nov 2026 (todavía en la gracia) → resta ₡1,208 y la lista «Pagado ✓» con
     «al mes»                                                (pasa con la v7.70.1, que nunca deja de restar; falla si se construye 6t.2 sin b)
  d) lo mismo, reloj 1 dic 2026 (se acabó la gracia) → resta ₡1,208; la lista dice el mes, no «Pagado ✓»                 (falla la lista)
  e) estado con Riteve pagado el 28 oct 2026 CON next = 1: reloj 1 dic 2026 y 30 set 2027 → ₡0, la lista «Pagado ✓» sin «al mes», la hoja ₡0
                                                                                                                             (falla)
  j) lo mismo después de su cobro (spec 0eb7d84): 1 oct y 30 nov 2027 → resta ₡1,208 y dice «Pagado ✓» (con «al mes»; la hoja con
     «Todavía no lo pagué»); 1 dic 2027 → la lista dice el mes y la hoja vuelve a «Ya lo pagué»        (falla el 1 oct y el 30 nov)
  l) Regalos de diciembre pagado el 28 oct 2026: 1 ene 2027 → resta ₡10,000 y dice «Pagado ✓» (con «al mes»); 1 mar 2027 → el mes y
     «Ya lo pagué»                                                                                (falla el 1 ene; el 1 mar pasa)
  En c, d, e, j y l la hoja ofrece «Todavía no lo pagué» mientras dice «Pagado ✓» y «Ya lo pagué» cuando no.
  f) Regalos de diciembre (₡120,000), reloj 1 ene 2027 (k = 1): la pregunta dice «Dic. 2026» y «Dic. 2027»; «Guardar» con lo marcado
     → sigue restando ₡10,000                                                                         (falla la pregunta; los montos ya dan)
  g) fuera de la gracia: reloj 15 ene 2027 (k = 4), Riteve sin pagar con un next = 1 viejo → «Ya lo pagué» guarda sin preguntar, borra
     next y resta ₡0 (cuenta para setiembre 2027)                                                                                  (falla)
  h) en su mes de cobro: reloj 20 set 2026 (k = 0), sin pagos de deudas → «Ya lo pagué» guarda sin preguntar y resta ₡0
                                                                         (falla por 6t.2, no por la gracia: la v7.70.1 sigue restando)
  En a y b, después de «Guardar» (revisor F1): se ve la hoja del gasto al día («Pagado ✓»), no la pregunta; UN toque al fondo no deja ninguna
  hoja (ni trae la pregunta otra vez) y no cambia paid ni next.                         (falla con 6dab6eb: el toque trae la pregunta)
Los textos de la pregunta (A) son los de 6t.2 b, en español; el inglés, a 320 y de noche, en t13-hojas.
"""
import copy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7702 import (base, modelo_mes, leer_todo, textos, revisar_mes, fecha, solo_este, abrir_gasto, hoja_apartar, cerrar_hoja, money,  # noqa: E402
                    jsround, anual_pagado, anual_estado, boton_de_hoja, un_toque_al_fondo, tx_app, pregunta, tocar_texto_hoja, guardado_js, hoja_abierta, ir, en_la_lista_anual)
import importlib.util  # noqa: E402
_s = importlib.util.spec_from_file_location('t03', os.path.join(os.path.dirname(os.path.abspath(__file__)), 't03-anio.py'))
t03 = importlib.util.module_from_spec(_s); _s.loader.exec_module(t03)

MARCHAMO = {'id': 'y1', 'name': 'Marchamo', 'amount': 210000, 'month': 12}
RITEVE = {'id': 'rv', 'name': 'Riteve', 'amount': 14500, 'month': 9}
REGALOS = {'id': 'r1', 'name': 'Regalos de diciembre', 'amount': 120000, 'month': 12}
R28 = '2026-10-28T10:00:00-06:00'


def est_con(*ys):
    return base(yearly=[dict(MARCHAMO)] + [copy.deepcopy(y) for y in ys])


async def todo(R, k, pg, est, hoy, TX):
    await cerrar_hoja(pg)
    t03.HOY = hoy
    L = await leer_todo(pg)
    M = modelo_mes(est, hoy)
    revisar_mes(R, k, L, M, TX)
    await t03.revisar_filas_anio(R, k, pg, L, est, TX)
    return M


async def hoja_cajita(R, k, pg, y, hoy):
    await abrir_gasto(pg, y['id'])
    v = await hoja_apartar(pg)
    R[f'info_{k}_hoja_apartar'] = v
    R[f'ok_{k}_hoja_apartar'] = v == money(0 if anual_pagado(y, hoy) else jsround(y['amount'] / 12))
    await cerrar_hoja(pg)


async def ya_lo_pague(pg, yid):
    """Abre la hoja del gasto y toca «Ya lo pagué». Devuelve lo que la hoja muestra después (pregunta() o None)."""
    await abrir_gasto(pg, yid)
    b = pg.locator(f'#sheet [data-action=yearly-paid][data-id="{yid}"]')
    if not await b.count():
        return None
    await b.click()
    await pg.wait_for_timeout(450)
    return await pregunta(pg)


async def pila_tras_guardar(R, k, pg, yid):
    """Revisor F1 (6e8, «una hoja abierta desde otra vuelve a ella»): después de «Guardar» se ve la hoja del gasto, ya al día («Pagado ✓», con
    «Todavía no lo pagué»), no la pregunta; UN toque al fondo la cierra (aquí la hoja del gasto se abrió desde la lista de Tu plata, no desde otra
    hoja, así que no queda ninguna) y nunca trae la pregunta otra vez; lo guardado (paid, next) no cambia con ese toque."""
    pagado = await tx_app(pg, 'yv_row_paid')
    q = await pregunta(pg)
    gasto = await hoja_abierta(pg) and await pg.locator(f'#sheet [data-action=yearly-unpaid][data-id="{yid}"]').count() == 1
    R[f'ok_{k}_tras_guardar_la_hoja_del_gasto'] = gasto and not es_pregunta(q)
    R[f'ok_{k}_tras_guardar_dice_pagado'] = gasto and bool(pagado) and pagado in (q or {}).get('texto', '')
    antes = await pg.evaluate(guardado_js(yid))
    await un_toque_al_fondo(pg)
    q2 = await pregunta(pg)
    abierta = await hoja_abierta(pg)
    despues = await pg.evaluate(guardado_js(yid))
    R[f'info_{k}_un_toque'] = {'hoja_abierta': abierta, 'texto': (q2 or {}).get('texto', '')[:120], 'antes': antes, 'despues': despues}
    R[f'ok_{k}_un_toque_no_trae_la_pregunta'] = not es_pregunta(q2)
    # v7.82 · spec 6w.7 y 6e8: la hoja del gasto se abre desde la lista de los gastos del año (#yrSee), así que UN toque vuelve a esa lista
    # (no a la pregunta ni a la hoja del gasto); un segundo toque deja Tu plata sin hojas.
    lista = abierta and await en_la_lista_anual(pg)
    await un_toque_al_fondo(pg)
    R[f'ok_{k}_un_toque_cierra'] = lista and not await hoja_abierta(pg)
    R[f'ok_{k}_un_toque_no_cambia_lo_guardado'] = bool(antes) and bool(despues) and (antes.get('paid'), antes.get('next')) == (despues.get('paid'), despues.get('next'))


def es_pregunta(q):
    return bool(q) and '¿De cuál' in q['texto'] and 'es este pago?' in q['texto'] and len(q['opciones']) == 2


async def caso(nueva):
    R = {}
    hoy = fecha(R28)
    # a y b: Riteve, en la gracia, con los botones
    est = est_con(RITEVE)
    ctx, pg, errs = await nueva(est=est, reloj=R28)
    TX = await textos(pg)
    await ir(pg, 'savings')
    q = await ya_lo_pague(pg, 'rv')
    R['info_a_pregunta'] = q
    R['ok_a_pregunta_sale'] = es_pregunta(q)
    if es_pregunta(q):
        o1, o2 = q['opciones']
        R['ok_a_el_que_paso'] = 'El que pasó' in o1['texto'] and 'Set. 2026' in o1['texto'] and 'Seguís apartando' in o1['texto']
        R['ok_a_el_proximo'] = 'El próximo' in o2['texto'] and 'Set. 2027' in o2['texto'] and 'Dejás de apartar' in o2['texto']
        R['ok_a_marcada_el_que_paso'] = o1['marcada'] and not o2['marcada']
        R['ok_a_boton_guardar'] = 'Guardar' in q['botones']
    else:
        for x in ('el_que_paso', 'el_proximo', 'marcada_el_que_paso', 'boton_guardar'):
            R[f'ok_a_{x}'] = False
    g = await pg.evaluate(guardado_js('rv'))
    R['ok_a_nada_guardado_antes_de_guardar'] = bool(g) and not g.get('paid') and 'next' not in g if es_pregunta(q) else False
    R['ok_a_guardar'] = es_pregunta(q) and await tocar_texto_hoja(pg, 'Guardar')
    g = await pg.evaluate(guardado_js('rv'))
    R['info_a_guardado'] = g
    R['ok_a_guardado_paid_sin_next'] = bool(g) and g.get('paid') == '2026-10-28' and 'next' not in g
    await pila_tras_guardar(R, 'a', pg, 'rv')
    est['yearly'][1].update(paid='2026-10-28')
    await todo(R, 'a_el_que_paso', pg, est, hoy, TX)
    await hoja_cajita(R, 'a_el_que_paso', pg, est['yearly'][1], hoy)
    # b: Todavía no lo pagué y otra vez, ahora «El próximo»
    await abrir_gasto(pg, 'rv')
    ub = pg.locator('#sheet [data-action=yearly-unpaid][data-id="rv"]')
    R['ok_b_todavia_no'] = await ub.count() == 1
    if await ub.count():
        await ub.click(); await pg.wait_for_timeout(450)
    await cerrar_hoja(pg)
    q = await ya_lo_pague(pg, 'rv')
    R['ok_b_pregunta_sale'] = es_pregunta(q)
    R['ok_b_toca_el_proximo'] = es_pregunta(q) and await tocar_texto_hoja(pg, 'El próximo')
    R['info_b_pregunta_despues_de_elegir'] = await pregunta(pg)
    R['ok_b_guardar'] = es_pregunta(q) and await tocar_texto_hoja(pg, 'Guardar')
    g = await pg.evaluate(guardado_js('rv'))
    R['info_b_guardado'] = g
    R['ok_b_guardado_next_1'] = bool(g) and g.get('paid') == '2026-10-28' and g.get('next') == 1
    await pila_tras_guardar(R, 'b', pg, 'rv')
    est['yearly'][1].update(paid='2026-10-28', next=1)
    await todo(R, 'b_el_proximo', pg, est, hoy, TX)
    await hoja_cajita(R, 'b_el_proximo', pg, est['yearly'][1], hoy)
    R['errores_ab'] = errs
    await ctx.close()

    # i: «Todavía no lo pagué» borra next (estado puesto con paid y next = 1, sin depender de b)
    est = est_con(dict(RITEVE, paid='2026-10-28', next=1))
    ctx, pg, errs = await nueva(est=est, reloj=R28)
    TX = await textos(pg)
    await ir(pg, 'savings')
    await abrir_gasto(pg, 'rv')
    ub = pg.locator('#sheet [data-action=yearly-unpaid][data-id="rv"]')
    R['ok_i_todavia_no'] = await ub.count() == 1
    if await ub.count():
        await ub.click(); await pg.wait_for_timeout(450)
    g = await pg.evaluate(guardado_js('rv'))
    R['info_i_guardado'] = g
    R['ok_i_todavia_no_borra_paid_y_next'] = bool(g) and not g.get('paid') and 'next' not in g
    est['yearly'][1] = dict(RITEVE)
    await todo(R, 'i_de_vuelta', pg, est, hoy, TX)
    R['errores_i'] = errs
    await ctx.close()

    # c, d, e, j, l: relojes con el estado puesto (pagado el 28 oct 2026). La hoja ofrece «Todavía no lo pagué» mientras dice «Pagado ✓» y
    # «Ya lo pagué» cuando ya no (spec 0eb7d84, 6t.2 b: «desde el 1 dic 2027 vuelve a «Ya lo pagué»»).
    RIT, RIT_N, REG = dict(RITEVE, paid='2026-10-28'), dict(RITEVE, paid='2026-10-28', next=1), dict(REGALOS, paid='2026-10-28')
    for k, reloj, y, yr, boton in (('c_30nov', '2026-11-30T10:00:00-06:00', RIT, 18708, 'todavia_no'),
                                   ('d_1dic', '2026-12-01T10:00:00-06:00', RIT, 18708, 'ya_lo_pague'),
                                   ('e_next_1dic', '2026-12-01T10:00:00-06:00', RIT_N, 17500, 'todavia_no'),
                                   ('e_next_30set27', '2027-09-30T10:00:00-06:00', RIT_N, 17500, 'todavia_no'),
                                   ('j_next_1oct27', '2027-10-01T10:00:00-06:00', RIT_N, 18708, 'todavia_no'),
                                   ('j_next_30nov27', '2027-11-30T10:00:00-06:00', RIT_N, 18708, 'todavia_no'),
                                   ('j_next_1dic27', '2027-12-01T10:00:00-06:00', RIT_N, 18708, 'ya_lo_pague'),
                                   ('l_regalos_1ene27', '2027-01-01T10:00:00-06:00', REG, 27500, 'todavia_no'),
                                   ('l_regalos_1mar27', '2027-03-01T10:00:00-06:00', REG, 27500, 'ya_lo_pague')):
        est = est_con(dict(y))
        h = fecha(reloj)
        M = modelo_mes(est, h)
        R[f'info_{k}_yr'] = M['yr']
        R[f'ok_control_{k}_modelo'] = M['yr'] == yr and (anual_estado(est['yearly'][1], h) is not None) == (boton == 'todavia_no')
        ctx, pg, errs = await nueva(est=est, reloj=reloj)
        TX = await textos(pg)
        await todo(R, k, pg, est, h, TX)
        await hoja_cajita(R, k, pg, est['yearly'][1], h)
        await abrir_gasto(pg, est['yearly'][1]['id'])
        v = await boton_de_hoja(pg, est['yearly'][1]['id'])
        R[f'info_{k}_hoja_boton'] = v
        R[f'ok_{k}_hoja_boton'] = v == boton
        await cerrar_hoja(pg)
        R[f'errores_{k}'] = errs
        await ctx.close()

    # f: Regalos, 1 ene 2027
    reloj = '2027-01-01T10:00:00-06:00'; h = fecha(reloj)
    est = est_con(REGALOS)
    ctx, pg, errs = await nueva(est=est, reloj=reloj)
    TX = await textos(pg)
    await ir(pg, 'savings')
    q = await ya_lo_pague(pg, 'r1')
    R['info_f_pregunta'] = q
    R['ok_f_pregunta_sale'] = es_pregunta(q)
    R['ok_f_anios'] = es_pregunta(q) and 'Dic. 2026' in q['opciones'][0]['texto'] and 'Dic. 2027' in q['opciones'][1]['texto']
    R['ok_f_guardar'] = es_pregunta(q) and await tocar_texto_hoja(pg, 'Guardar')
    est['yearly'][1].update(paid='2027-01-01')
    M = await todo(R, 'f_regalos_1ene', pg, est, h, TX)
    R['ok_control_f_modelo'] = M['yr'] == 27500
    R['errores_f'] = errs
    await ctx.close()

    # g: fuera de la gracia, con un next viejo; h: en su mes de cobro
    for k, reloj, y0, yr in (('g_fuera_15ene', '2027-01-15T10:00:00-06:00', dict(RITEVE, next=1), 17500),
                             ('h_su_mes_20set', '2026-09-20T10:00:00-06:00', dict(RITEVE), 17500)):
        h = fecha(reloj)
        est = est_con(y0)
        est['payments'] = []   # los pagos de setiembre de base() caerían en el mes de h y mezclarían 6t.1 con lo que se prueba aquí
        ctx, pg, errs = await nueva(est=est, reloj=reloj)
        TX = await textos(pg)
        await ir(pg, 'savings')
        q = await ya_lo_pague(pg, 'rv')
        R[f'ok_{k}_sin_pregunta'] = not es_pregunta(q)
        g = await pg.evaluate(guardado_js('rv'))
        R[f'info_{k}_guardado'] = g
        R[f'ok_{k}_guardado_sin_next'] = bool(g) and g.get('paid') == reloj[:10] and 'next' not in g
        est['yearly'][1] = dict(RITEVE, paid=reloj[:10])
        M = await todo(R, k, pg, est, h, TX)
        R[f'ok_control_{k}_modelo'] = M['yr'] == yr
        R[f'errores_{k}'] = errs
        await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t10-gracia', caso)
