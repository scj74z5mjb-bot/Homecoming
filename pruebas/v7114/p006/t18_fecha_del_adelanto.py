"""t18 · 6bo.6 regla 3 y 6bo.7 reglas 3 y 7 · 6bo.13 puntos 17 y 21 · la fecha en la hoja de un adelanto, el `mes` escrito a mano y una fecha futura sin `mes`.

  fecha_en_la_hoja     · (17, 6bo.6 regla 3) el 30 oct, «Sí», la fila de noviembre de una deuda, «Ya pagué»: el campo de fecha (#pDate) tiene `min` = 2026-10-01 y `max` = 2026-10-30
                         (`REF.rango_fecha_adelanto`). Una fecha antes del día 1 (30 sep) o después de hoy (31 oct) no se guarda (`okDate`: no hay pago nuevo); el 1 oct y hoy sí, con `mes` 2026-11
                         y la fecha elegida. Mutante: sin `min` en el campo (o `okDate` sin el rango): el 30 sep se guarda con `mes` 2026-11 y al recargar `cleanPays` lo borra (el pago queda de
                         septiembre y la fila de noviembre sigue por pagar).
  mes_escrito_a_mano   · (17) un pago `{date: '2026-09-28', mes: '2026-11'}` escrito a mano en los datos (el mes de su fecha es septiembre: el siguiente es octubre, no noviembre) pierde `mes` al
                         recargar y cuenta por su fecha; uno `{date: '2026-10-30', mes: '2026-11'}` lo conserva. Mutante: `cleanPays` que no valida (`mes` sigue y el pago cuenta en noviembre).
  ctrl_fecha_futura_sin_mes · (21, 6bo.7 regla 3; A6) CONTROL: un pago de fecha futura (20 nov) sin `mes` en un estado del 30 oct cuenta solo en su mes: «Pagos de este mes» de hoy (monto y ✓ de cada fila)
                         y las líneas del plan de Hoy, Deudas y Tu plata son las del mismo estado sin ese pago (la base del mes de hoy da lo mismo que F1: el saldo de hoy más el capital de los
                         pagos con fecha de este mes). Y un pago con fecha de hoy SÍ las mueve (para que la comparación pueda fallar). Pasa con la v7.114; el mutante es el que cuenta lo futuro
                         en la base (`mesDe >= M` sin `mes`): las filas cambian.
"""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _p006 import *  # noqa: F401,F403


def estado_oct(extra_pagos=()):
    d = D3()
    pagos = [pago_mes('o1', 'p', '2026-10-10'), pago_mes('o2', 'v', '2026-10-20'), pago_mes('o3', 'c', '2026-10-25')] + list(extra_pagos)
    return est(d, pagos, payday=30, budget=260000)


CAMPO = """()=>{const e=document.getElementById('pDate');return e?{min:e.getAttribute('min'),max:e.getAttribute('max'),v:e.value}:null}"""
PONER = """(v)=>{const e=document.getElementById('pDate');e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}"""


async def abrir_pago_de_noviembre(pg, id_='p'):
    await pg.locator(f'#sheet .mp-row[data-id="{id_}"][data-mes="2026-11"] .mp-pick').first.click(force=True); await esperar(pg, 300)
    await pg.locator('#sheet #mpPay').first.click(); await esperar(pg, 500)
    det = pg.locator('#sheet details.yp-more summary')
    if await det.count():
        await det.first.click(); await esperar(pg, 300)


async def fecha_en_la_hoja(nueva):
    ctx, pg, errs = await abrir(nueva, estado_oct(), '2026-10-30')
    R = {}
    lo, hi = REF.rango_fecha_adelanto(fecha('2026-10-30'))
    h = await tocar_si(pg)
    R['ok_hoja_abre'] = bool(h)
    if not h:
        await ctx.close(); return R
    await abrir_pago_de_noviembre(pg)
    c = await pg.evaluate(CAMPO)
    R['info_campo'] = c
    R['ok_min_es_el_dia_1_del_mes_de_hoy_y_max_es_hoy'] = bool(c) and c['min'] == lo.isoformat() and c['max'] == hi.isoformat()
    antes = len((await estado_app(pg))['payments'])
    for malo in ('2026-09-30', '2026-10-31'):
        await pg.evaluate(PONER, malo); await esperar(pg, 300)
        conf = pg.locator('#sheet [data-action=pay-confirm]')
        if await conf.count():
            await conf.first.click(); await esperar(pg, 700)
        n = len((await estado_app(pg))['payments'])
        R[f'ok_no_guarda_con_{malo}'] = n == antes
        # si la app avanzó (mutante) se deja de probar este camino: cada fecha mala se prueba sola
        if n != antes:
            break
    else:
        if not await pg.evaluate("()=>!!document.getElementById('pDate')"):     # la hoja se cerró sola: se vuelve a abrir
            h = await hoja(pg)
            await abrir_pago_de_noviembre(pg)
        await pg.evaluate(PONER, '2026-10-01'); await esperar(pg, 300)
        await pg.locator('#sheet [data-action=pay-confirm]').first.click(); await esperar(pg, 900)
        si = pg.locator('#sheet [data-action=pay-all][data-v="1"]')
        if await si.count():
            await si.first.click(); await esperar(pg, 800)
        s = await estado_app(pg)
        nuevos = [p for p in s['payments'] if p['debt'] == 'p' and p['id'] != 'o1']
        R['ok_el_1_oct_se_guarda_con_mes_noviembre'] = len(nuevos) == 1 and nuevos[0]['date'] == '2026-10-01' and nuevos[0].get('mes') == '2026-11'
        await recargar(pg)
        s2 = await estado_app(pg)
        R['ok_y_al_recargar_conserva_mes'] = any(p['debt'] == 'p' and p.get('mes') == '2026-11' for p in s2['payments'])
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def mes_escrito_a_mano(nueva):
    pagos = [pago_mes('x1', 'v', '2026-09-28', 30000, mes='2026-11'),          # el siguiente al de su fecha es octubre: se borra
             pago_mes('x2', 'p', '2026-10-30', 30000, mes='2026-11'),          # vale
             pago_mes('x3', 'c', '2026-10-29', 30000, mes='2026-12'),          # dos meses después: se borra
             pago_mes('x4', 'v', '2026-10-28', 30000, mes='nov')]              # mal formado: se borra
    ctx, pg, errs = await abrir(nueva, estado_oct(pagos), '2026-10-30')
    R = {}
    s = await estado_app(pg)
    por_id = {p['id']: p for p in s['payments']}
    R['info_mes_por_pago'] = {i: p.get('mes') for i, p in por_id.items() if i.startswith('x')}
    R['ok_x1_pierde_mes'] = 'x1' in por_id and 'mes' not in por_id['x1']
    R['ok_x2_conserva_mes'] = 'x2' in por_id and por_id['x2'].get('mes') == '2026-11'
    R['ok_x3_y_x4_pierden_mes'] = all(i in por_id and 'mes' not in por_id[i] for i in ('x3', 'x4'))
    R['ok_no_se_pierde_ningun_pago'] = all(i in por_id for i in ('x1', 'x2', 'x3', 'x4'))
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def lectura(nueva, e):
    ctx, pg, errs = await abrir(nueva, e, '2026-10-30')
    mes = await abrir_mes(pg); await cerrar(pg)
    tx = await textos_pestanas(pg)
    out = {'filas': [(r['id'], r['amt'], r['done']) for r in (mes or {}).get('rows', [])], 'plan': {k: lineas_plan(v) for k, v in tx.items()}}
    await ctx.close()
    return out, errs


async def ctrl_fecha_futura_sin_mes(nueva):
    R = {}
    x, e1 = await lectura(nueva, estado_oct())
    y, e2 = await lectura(nueva, estado_oct([pago_mes('f1', 'v', '2026-11-20', 40000)]))
    z, e3 = await lectura(nueva, estado_oct([pago_mes('f2', 'v', '2026-10-30', 40000)]))
    R['ok_con_el_pago_futuro_todo_igual_que_sin_el'] = x == y
    if x != y:
        R['dif'] = {'sin': x, 'con_futuro': y}
    R['ok_control_un_pago_de_hoy_si_mueve_algo'] = x != z
    R['errores'] = sin_errores(e1 + e2 + e3)
    return R


CASOS = [('fecha_en_la_hoja', fecha_en_la_hoja), ('mes_escrito_a_mano', mes_escrito_a_mano), ('ctrl_fecha_futura_sin_mes', ctrl_fecha_futura_sin_mes)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 't18_fecha_del_adelanto'))
