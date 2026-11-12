"""t18 · (regla 10 c y f: casos `fecha_fila_de_este_mes` y `mes_en_extra_y_pre`, al final de este texto) 6bo.6 regla 3 y 6bo.7 reglas 3 y 7 · 6bo.13 puntos 17 y 21 · la fecha en la hoja de un adelanto, el `mes` escrito a mano y una fecha futura sin `mes`.

  fecha_en_la_hoja     · (17, 6bo.6 regla 3 + decisión de App del 11 nov) el 30 oct, «Sí», la fila de noviembre de una deuda, «Ya pagué»: el campo de fecha (#pDate) tiene `min` = 2026-10-01 y
                         `max` = 2026-10-30 (`REF.rango_fecha_adelanto`). Una fecha dentro del rango (1 oct, hoy) se guarda tal cual; una fuera (30 sep, 31 oct) `okDate` la cambia por la de HOY (30 oct)
                         y se guarda, sin texto nuevo. En los cuatro casos el pago lleva `mes` 2026-11 y lo conserva al recargar. Mutante: sin el rango (`okDate` deja pasar el 30 sep): se guarda
                         con fecha 30 sep y `mes` 2026-11 y al recargar `cleanPays` borra el `mes` (el pago queda de septiembre y la fila de noviembre sigue por pagar).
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


async def guardar_con_fecha(nueva, f):
    """El 30 oct, «Sí», la fila de noviembre del Préstamo, «Ya pagué» con la fecha `f` en el campo; devuelve (campo antes de escribir, pago nuevo, errores)."""
    ctx, pg, errs = await abrir(nueva, estado_oct(), '2026-10-30')
    h = await tocar_si(pg)
    if not h:
        await ctx.close(); return None, None, errs
    await abrir_pago_de_noviembre(pg)
    campo = await pg.evaluate(CAMPO)
    await pg.evaluate(PONER, f); await esperar(pg, 300)
    await pg.locator('#sheet [data-action=pay-confirm]').first.click(); await esperar(pg, 900)
    si = pg.locator('#sheet [data-action=pay-all][data-v="1"]')
    if await si.count():
        await si.first.click(); await esperar(pg, 800)
    s = await estado_app(pg)
    nuevos = [p for p in s['payments'] if p['debt'] == 'p' and p['id'] != 'o1']
    await recargar(pg)
    s2 = await estado_app(pg)
    despues = [p for p in s2['payments'] if p['debt'] == 'p' and p['id'] != 'o1']
    await ctx.close()
    return campo, (nuevos, despues), errs


async def fecha_en_la_hoja(nueva):
    """Decisión de App (11 nov): una fecha fuera de rango se trata como todo lo demás en `okDate`: la cambia por la de hoy y se guarda (no hay texto nuevo). Lo que vale:
    el campo trae min = día 1 del mes de hoy y max = hoy; con una fecha dentro del rango se guarda esa; con una fuera (30 sep, 31 oct) se guarda la de HOY (30 oct); en los tres casos
    el pago lleva `mes` 2026-11 y al recargar lo conserva (así `cleanPays` nunca lo borra: la fecha y el mes son consistentes)."""
    R = {}
    lo, hi = REF.rango_fecha_adelanto(fecha('2026-10-30'))
    errs_todos = []
    for f, esperada, nombre in (('2026-10-01', '2026-10-01', 'dentro_1_oct'), ('2026-10-30', '2026-10-30', 'dentro_hoy'),
                                ('2026-09-30', '2026-10-30', 'antes_30_sep'), ('2026-10-31', '2026-10-30', 'despues_31_oct')):
        campo, pagos, errs = await guardar_con_fecha(nueva, f)
        errs_todos += errs
        if campo is None:
            R[f'ok_{nombre}_hoja_abre'] = False
            continue
        nuevos, despues = pagos
        R[f'info_{nombre}'] = {'campo': campo, 'guardado': [(p['date'], p.get('mes')) for p in nuevos], 'tras_recargar': [(p['date'], p.get('mes')) for p in despues]}
        R[f'ok_{nombre}_campo_min_y_max'] = campo['min'] == lo.isoformat() and campo['max'] == hi.isoformat()
        R[f'ok_{nombre}_guarda_un_pago_con_la_fecha_{esperada}_y_mes_noviembre'] = len(nuevos) == 1 and nuevos[0]['date'] == esperada and nuevos[0].get('mes') == '2026-11'
        R[f'ok_{nombre}_conserva_mes_al_recargar'] = len(despues) == 1 and despues[0].get('mes') == '2026-11' and despues[0]['date'] == esperada
    R['errores'] = sin_errores(errs_todos)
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


def dos_deudas_oct():
    """Agua vence el 31 (su fila de octubre está en la ventana del 30 oct); Banco vence el 5 (octubre pagado; su fila de noviembre está en la ventana)."""
    d = [deuda('a', 'Agua', 'loan', 500000, 30000, 31, apr=18), deuda('b', 'Banco', 'card', 300000, 25000, 5, apr=36)]
    return est(d, [pago_mes('ob', 'b', '2026-10-05')], payday=30, budget=90000)


async def fecha_fila_de_este_mes(nueva):
    """6bo.7 regla 10 c: en la hoja de «¿Ya pagaste?», la fecha de una fila de ESTE mes también va del día 1 a hoy (así ninguna fila cuenta para un mes que no es el suyo). Con la regla 10 d, una fecha
    fuera de rango se cambia por la de hoy y se guarda; la fila de octubre queda sin `mes` y con la fecha de hoy. Mutante (2a2c7ae4): la fila de este mes sin `min` ni `max`."""
    R = {}
    lo, hi = REF.rango_fecha_adelanto(fecha('2026-10-30'))
    for f, esperada, nombre in (('2026-10-01', '2026-10-01', 'dentro'), ('2026-09-15', '2026-10-30', 'antes_del_dia_1'), ('2026-10-31', '2026-10-30', 'despues_de_hoy')):
        ctx, pg, errs = await abrir(nueva, dos_deudas_oct(), '2026-10-30')
        h = await tocar_si(pg)
        if not h:
            R[f'ok_{nombre}_hoja_abre'] = False
            await ctx.close(); continue
        await pg.locator('#sheet .mp-row[data-id="a"][data-mes="2026-10"] .mp-pick').first.click(force=True); await esperar(pg, 300)
        await pg.locator('#sheet #mpPay').first.click(); await esperar(pg, 500)
        det = pg.locator('#sheet details.yp-more summary')
        if await det.count():
            await det.first.click(); await esperar(pg, 300)
        campo = await pg.evaluate(CAMPO)
        await pg.evaluate(PONER, f); await esperar(pg, 300)
        await pg.locator('#sheet [data-action=pay-confirm]').first.click(); await esperar(pg, 900)
        si = pg.locator('#sheet [data-action=pay-all][data-v="1"]')
        if await si.count():
            await si.first.click(); await esperar(pg, 800)
        s = await estado_app(pg)
        nuevos = [p for p in s['payments'] if p['debt'] == 'a']
        R[f'info_{nombre}'] = {'campo': campo, 'guardado': [(p['date'], p.get('mes')) for p in nuevos]}
        R[f'ok_{nombre}_campo_min_y_max'] = bool(campo) and campo['min'] == lo.isoformat() and campo['max'] == hi.isoformat()
        R[f'ok_{nombre}_guarda_con_fecha_{esperada}_y_sin_mes'] = len(nuevos) == 1 and nuevos[0]['date'] == esperada and 'mes' not in nuevos[0]
        R[f'errores_{nombre}'] = sin_errores(errs)
        await ctx.close()
    return R


async def mes_en_extra_y_pre(nueva):
    """6bo.7 regla 10 f: un pago «Me cayó plata extra» (`extra`) o de la bienvenida (`pre`) que llega con `mes` (de un archivo o de un estado) lo pierde: nunca llevan `mes` (6bo.3 regla 7; `xcOf` va por
    la fecha). Uno normal con el mismo `mes` válido lo conserva (para que la prueba pueda fallar). Mutante (2a2c7ae4): `cleanPays` solo mira el formato y el mes siguiente."""
    pagos = [pago_mes('x1', 'v', '2026-10-30', 30000, mes='2026-11', extra=True),
             pago_mes('x2', 'p', '2026-10-30', 30000, mes='2026-11', pre=1, name='Todas mis deudas'),
             pago_mes('x3', 'c', '2026-10-30', 30000, mes='2026-11')]
    ctx, pg, errs = await abrir(nueva, estado_oct(pagos), '2026-10-30')
    R = {}
    s = await estado_app(pg)
    por_id = {p['id']: p for p in s['payments']}
    R['info_mes_por_pago'] = {i: p.get('mes') for i, p in por_id.items() if i.startswith('x')}
    R['ok_el_extra_pierde_mes'] = 'x1' in por_id and 'mes' not in por_id['x1']
    R['ok_el_pre_pierde_mes'] = 'x2' in por_id and 'mes' not in por_id['x2']
    R['ok_el_normal_conserva_mes'] = 'x3' in por_id and por_id['x3'].get('mes') == '2026-11'
    R['ok_no_se_pierde_ningun_pago'] = all(i in por_id for i in ('x1', 'x2', 'x3'))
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


CASOS = [('fecha_en_la_hoja', fecha_en_la_hoja), ('fecha_fila_de_este_mes', fecha_fila_de_este_mes), ('mes_escrito_a_mano', mes_escrito_a_mano), ('mes_en_extra_y_pre', mes_en_extra_y_pre),
         ('ctrl_fecha_futura_sin_mes', ctrl_fecha_futura_sin_mes)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 't18_fecha_del_adelanto'))
