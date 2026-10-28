"""t03-anio · spec 6t.2: un gasto de cada año pagado deja de restar; «Todavía no lo pagué» lo devuelve en el acto.

390 × 844, reloj 28 oct 2026 (el día del ejemplo de 6t.2). Gastos del año: Regalos de diciembre ₡120,000 (cada año, diciembre), Seguro ₡60,000
(cada año, marzo) y Matrícula ₡90,000 (una sola vez, febrero, pagada el 10 feb 2026: ya no suma, como desde la v7.29).
Al empezar: ₡10,000 + ₡5,000 = ₡15,000 al mes; lo que te queda 900,000 − 400,000 − 100,000 − 20,000 − 15,000 = ₡365,000.
Todo con los botones de la hoja del gasto (data-action=yearly-paid / yearly-unpaid), sin recargar:
  a) al empezar                                  → «Gastos del año» −₡15,000; la cajita «Apartá al mes» ₡15,000              (como hoy: pasa)
  b) «Ya lo pagué» en Regalos                     → −₡5,000 en «Tu mes» y en la cajita; lo que te queda ₡375,000 (+₡10,000) en Tu mes,
                                                    y la cajita «Apartá al mes» de la hoja ₡0 (F6; antes de tocar, ₡10,000),
                                                    arriba y en Hoy; la fila de Regalos dice «Pagado ✓» y SIN «₡10,000 al mes» debajo  (falla)
  c) «Ya lo pagué» también en Seguro              → todos pagados: la fila «Gastos del año» de «Tu mes» no sale; cajita ₡0;
                                                    lo que te queda ₡380,000                                                      (falla)
  d) «Todavía no lo pagué» en Seguro              → vuelve a −₡5,000 en el acto                                                  (falla)
  e) «Todavía no lo pagué» en Regalos             → vuelve a −₡15,000; la fila de Regalos con «₡10,000 al mes»                   (como hoy)
  f) en inglés, «I already paid it» en Regalos    → −₡5,000; la fila dice «Paid ✓» y sin «₡10,000 a month»                       (falla)
En cada paso: filas = modelo, suma exacta, «Lo que te queda», arriba y Hoy. Matrícula sigue con «Una sola vez».
"""
import copy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7702 import (base, modelo_mes, leer_todo, textos, revisar_mes, fecha, RELOJ, solo_este, ir, cerrar_hoja, tx_app, money, jsround,  # noqa: E402
                    anual_pagado, anual_estado, guardado_js, hoja_apartar)

HOY = fecha(RELOJ)
ANUAL = [{'id': 'r1', 'name': 'Regalos de diciembre', 'amount': 120000, 'month': 12},
         {'id': 's1', 'name': 'Seguro', 'amount': 60000, 'month': 3},
         {'id': 'm1', 'name': 'Matrícula', 'amount': 90000, 'month': 2, 'once': True, 'paid': '2026-02-10'}]


async def tocar_en_hoja(pg, yid, accion):
    """Abre la hoja del gasto desde su fila en «Gastos del año» (en Tu plata) y toca «Ya lo pagué» o «Todavía no lo pagué». Deja la hoja abierta."""
    if not await pg.locator('#yearlyCard').count():
        await ir(pg, 'savings')
    await pg.locator(f'#yearlyCard [data-action=yearly-view][data-id="{yid}"]').scroll_into_view_if_needed()
    await pg.click(f'#yearlyCard [data-action=yearly-view][data-id="{yid}"]')
    await pg.wait_for_timeout(500)
    antes = await hoja_apartar(pg)
    b = pg.locator(f'#sheet [data-action={accion}][data-id="{yid}"]')
    ok = await b.count() == 1
    if ok:
        await b.click()
        await pg.wait_for_timeout(400)
    return ok, antes, await hoja_apartar(pg)


async def toca(R, k, pg, yid, accion, monto):
    """Toca el botón de la hoja y mira la cajita «Apartá al mes» de la hoja antes y después (6t.2, F6: ₡0 si quedó pagado en este ciclo)."""
    ok, antes, despues = await tocar_en_hoja(pg, yid, accion)
    R[f'ok_{k}_toca'] = ok
    pag = accion == 'yearly-paid'
    R[f'info_{k}_hoja_apartar'] = {'antes': antes, 'despues': despues}
    R[f'ok_{k}_hoja_apartar_antes'] = antes == (money(0) if not pag else money(jsround(monto / 12)))
    R[f'ok_{k}_hoja_apartar_despues'] = despues == (money(0) if pag else money(jsround(monto / 12)))


async def revisar_filas_anio(R, k, pg, L, est, TX):
    """La lista de «Gastos del año» dice lo mismo que la cuenta (6t.2): uno de cada año pagado en este ciclo, «Pagado ✓» y sin «{monto} al mes»;
    uno de una sola vez pagado, «Una sola vez»; los demás, su «{monto} al mes»."""
    filas = {f['id']: f for f in ((L['anual'] or {}).get('filas') or [])}
    pagado = await tx_app(pg, 'yv_row_paid')
    mes_corto = await tx_app(pg, 'per_mo_short')
    bien, info = True, {}
    for y in est['yearly']:
        f = filas.get(y['id'])
        info[y['name']] = f and {'linea': f['linea'], 'monto': f['monto'], 'debajo': f['debajo']}
        if not f:
            bien = False; continue
        hecho = anual_pagado(y, HOY)
        if f['monto'] != money(y['amount']):
            bien = False
        if hecho and not y.get('once'):
            if f['linea'] != pagado or mes_corto in f['debajo'] or money(y['amount'] / 12) in f['debajo']:
                bien = False
        elif hecho and y.get('once'):
            if f['debajo'] != TX['yv_once']:
                bien = False
        else:   # resta: con «{monto} al mes»; la línea dice el mes, o «Pagado ✓» en la gracia (6t.2 b), o cualquiera de las dos si es ambiguo
            est_y = anual_estado(y, HOY)
            if f['debajo'] != await tx_app(pg, 'per_mo_amt', amount=money(jsround(y['amount'] / 12))):
                bien = False
            if est_y == 'gracia' and f['linea'] != pagado:
                bien = False
            if est_y is None and f['linea'] == pagado:
                bien = False
    R[f'info_{k}_lista_anual'] = info
    R[f'ok_{k}_lista_anual_como_la_cuenta'] = bien


async def paso(R, k, pg, est, TX):
    await cerrar_hoja(pg)
    L = await leer_todo(pg)
    M = modelo_mes(est, HOY)
    revisar_mes(R, k, L, M, TX)
    await revisar_filas_anio(R, k, pg, L, est, TX)
    fy = [f for f in ((L['mes'] or {}).get('filas') or []) if f['titulo'] == TX['mn_o_year']]
    R[f'ok_{k}_fila_gastos_del_anio'] = (len(fy) == 1) if M['yr'] > 0 else (len(fy) == 0)
    return L


async def caso(nueva):
    R = {}
    # español, paso a paso
    est = base(yearly=copy.deepcopy(ANUAL))
    ctx, pg, errs = await nueva(est=est)
    TX = await textos(pg)
    Y = {y['id']: y for y in est['yearly']}
    await paso(R, 'a_al_empezar', pg, est, TX)
    await toca(R, 'b_hoja', pg, 'r1', 'yearly-paid', 120000)
    Y['r1']['paid'] = '2026-10-28'
    R['info_b_guardado_r1'] = await pg.evaluate(guardado_js('r1'))
    await paso(R, 'b_regalos_pagado', pg, est, TX)
    await toca(R, 'c_hoja', pg, 's1', 'yearly-paid', 60000)
    Y['s1']['paid'] = '2026-10-28'
    await paso(R, 'c_todos_pagados', pg, est, TX)
    await toca(R, 'd_hoja', pg, 's1', 'yearly-unpaid', 60000)
    Y['s1'].pop('paid', None)
    await paso(R, 'd_seguro_de_vuelta', pg, est, TX)
    await toca(R, 'e_hoja', pg, 'r1', 'yearly-unpaid', 120000)
    Y['r1'].pop('paid', None)
    await paso(R, 'e_regalos_de_vuelta', pg, est, TX)
    R['errores_es'] = errs
    await ctx.close()
    # inglés
    est = base(yearly=copy.deepcopy(ANUAL), lang='en')
    ctx, pg, errs = await nueva(est=est)
    TX = await textos(pg)
    R['ok_control_f_ingles'] = TX['mn_o_year'] == 'Yearly costs'
    await toca(R, 'f_hoja', pg, 'r1', 'yearly-paid', 120000)
    est['yearly'][0]['paid'] = '2026-10-28'
    await paso(R, 'f_ingles_regalos_pagado', pg, est, TX)
    R['errores_en'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t03-anio', caso)
