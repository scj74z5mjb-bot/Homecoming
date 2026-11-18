"""t18 · (regla 10 c y f: casos `fecha_fila_de_este_mes` y `mes_en_extra_y_pre`, al final de este texto) 6bo.6 regla 3 y 6bo.7 reglas 3 y 7 · 6bo.13 puntos 17 y 21 · la fecha en la hoja de un adelanto, el `mes` escrito a mano y una fecha futura sin `mes`.

  fecha_en_la_hoja     · (17, 6bo.6 regla 3 + decisión de App del 11 nov) el 30 oct, «Sí», la fila de noviembre de una deuda, «Ya pagué»: el campo de fecha (#pDate) tiene `min` = 2026-10-01 y
                         `max` = 2026-10-30 (`REF.rango_fecha_adelanto`). Una fecha dentro del rango (1 oct, hoy) se guarda tal cual; una fuera que no es de antes del inicio del plan (31 oct;
                         30 sep con `S.startAt` en agosto) `okDate` la cambia por la de HOY (30 oct) y se guarda, sin texto nuevo. En esos casos el pago lleva `mes` 2026-11 y lo conserva al recargar.
                         v7.116 (6bu.18, 116-Q19): sin `S.startAt` el inicio del plan es el 1 del mes del pago más viejo (10 oct → 1 oct), así que el 30 sep es de antes del inicio: no se anota,
                         la hoja sigue abierta con el 30 sep en el campo y el foco en él, y sale `date_before_start` con «1 de octubre de 2026» (nunca se cambia callada a hoy). Con `S.startAt`
                         en agosto el `min` sigue en el 1 oct (vale el más tardío). Mutantes: sin el rango (`okDate` deja pasar el 30 sep con inicio en agosto): se guarda con fecha 30 sep;
                         sin `dateEarly` (la v7.115): el 30 sep sin `startAt` se anota con la fecha de hoy.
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


def estado_oct(extra_pagos=(), inicio=None):
    d = D3()
    pagos = [pago_mes('o1', 'p', '2026-10-10'), pago_mes('o2', 'v', '2026-10-20'), pago_mes('o3', 'c', '2026-10-25')] + list(extra_pagos)
    e = est(d, pagos, payday=30, budget=260000)
    if inicio:
        e['startAt'] = inicio
    return e


CAMPO = """()=>{const e=document.getElementById('pDate');return e?{min:e.getAttribute('min'),max:e.getAttribute('max'),v:e.value}:null}"""
PONER = """(v)=>{const e=document.getElementById('pDate');e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}"""
# lo que se ve después de «Ya pagué»: el aviso (toast), dónde quedó el foco, si la hoja sigue abierta y qué quedó escrito en la fecha
AVISO = """()=>{const t=document.getElementById('toast'),a=document.activeElement,s=document.getElementById('sheet'),f=document.getElementById('pDate');
 return {toast:t?t.textContent.replace(/\\u00a0/g,' ').trim():null,foco:a?a.id:null,hoja:!!(s&&s.classList.contains('open')),fecha:f?f.value:null}}"""
INICIO_1_OCT = '1 de octubre de 2026'   # 6bu.18: el inicio sale del pago más viejo (10 oct) → 1 oct; así lo escribe el ejemplo del spec


async def aviso_esperado(pg):
    """`date_before_start` con {date} = «1 de octubre de 2026» (6bu.11 y 6bu.18)."""
    t = (await textos_app(pg, 'date_before_start'))[0]
    return t.replace('{date}', INICIO_1_OCT).replace(' ', ' ') if t else None


def no_se_anota(nombre, f, aviso, esperado, nuevos, despues=None):
    """6bu.18: una fecha de antes del inicio no se anota, la hoja sigue abierta con lo escrito, el foco en la fecha y sale `date_before_start`."""
    return {f'ok_{nombre}_no_se_anota': nuevos == [] and (despues is None or despues == []),
            f'ok_{nombre}_avisa_date_before_start_con_el_1_oct': bool(esperado) and aviso['toast'] == esperado,
            f'ok_{nombre}_hoja_abierta_con_{f}_y_foco_en_la_fecha': aviso['hoja'] and aviso['fecha'] == f and aviso['foco'] == 'pDate'}


async def abrir_pago_de_noviembre(pg, id_='p'):
    await pg.locator(f'#sheet .mp-row[data-id="{id_}"][data-mes="2026-11"] .mp-pick').first.click(force=True); await esperar(pg, 300)
    await pg.locator('#sheet #mpPay').first.click(); await esperar(pg, 500)
    det = pg.locator('#sheet details.yp-more summary')
    if await det.count():
        await det.first.click(); await esperar(pg, 300)


async def guardar_con_fecha(nueva, f, inicio=None):
    """El 30 oct, «Sí», la fila de noviembre del Préstamo, «Ya pagué» con la fecha `f` en el campo; devuelve (campo antes de escribir, pago nuevo, errores, aviso y texto esperado)."""
    ctx, pg, errs = await abrir(nueva, estado_oct(inicio=inicio), '2026-10-30')
    h = await tocar_si(pg)
    if not h:
        await ctx.close(); return None, None, errs, None
    await abrir_pago_de_noviembre(pg)
    campo = await pg.evaluate(CAMPO)
    await pg.evaluate(PONER, f); await esperar(pg, 300)
    await pg.locator('#sheet [data-action=pay-confirm]').first.click(); await esperar(pg, 900)
    aviso = await pg.evaluate(AVISO)
    esperado = await aviso_esperado(pg)
    si = pg.locator('#sheet [data-action=pay-all][data-v="1"]')
    if await si.count():
        await si.first.click(); await esperar(pg, 800)
    s = await estado_app(pg)
    nuevos = [p for p in s['payments'] if p['debt'] == 'p' and p['id'] != 'o1']
    await recargar(pg)
    s2 = await estado_app(pg)
    despues = [p for p in s2['payments'] if p['debt'] == 'p' and p['id'] != 'o1']
    await ctx.close()
    return campo, (nuevos, despues), errs, (aviso, esperado)


async def fecha_en_la_hoja(nueva):
    """Decisión de App (11 nov): una fecha fuera de rango se trata como todo lo demás en `okDate`: la cambia por la de hoy y se guarda (no hay texto nuevo). Lo que vale:
    el campo trae min = día 1 del mes de hoy y max = hoy; con una fecha dentro del rango se guarda esa; con una fuera (31 oct; 30 sep con el plan empezado en agosto) se guarda la de
    HOY (30 oct); en esos casos el pago lleva `mes` 2026-11 y al recargar lo conserva (así `cleanPays` nunca lo borra: la fecha y el mes son consistentes).
    v7.116 (6bu.18): sin `S.startAt` y con el pago más viejo del 10 oct el inicio del plan es el 1 oct; el 30 sep es de antes del inicio: no se anota y sale `date_before_start`."""
    R = {}
    lo, hi = REF.rango_fecha_adelanto(fecha('2026-10-30'))
    errs_todos = []
    for f, esperada, nombre, inicio in (('2026-10-01', '2026-10-01', 'dentro_1_oct', None), ('2026-10-30', '2026-10-30', 'dentro_hoy', None),
                                        ('2026-09-30', None, 'antes_30_sep', None),
                                        ('2026-09-30', '2026-10-30', 'antes_30_sep_con_inicio_en_agosto', '2026-08-20'),
                                        ('2026-10-31', '2026-10-30', 'despues_31_oct', None)):
        campo, pagos, errs, av = await guardar_con_fecha(nueva, f, inicio)
        errs_todos += errs
        if campo is None:
            R[f'ok_{nombre}_hoja_abre'] = False
            continue
        nuevos, despues = pagos
        aviso, esperado = av
        R[f'info_{nombre}'] = {'campo': campo, 'guardado': [(p['date'], p.get('mes')) for p in nuevos], 'tras_recargar': [(p['date'], p.get('mes')) for p in despues], 'aviso': aviso}
        R[f'ok_{nombre}_campo_min_y_max'] = campo['min'] == lo.isoformat() and campo['max'] == hi.isoformat()
        if esperada is None:
            R.update(no_se_anota(nombre, f, aviso, esperado, nuevos, despues))
            continue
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


def dos_deudas_oct(inicio=None):
    """Agua vence el 31 (su fila de octubre está en la ventana del 30 oct); Banco vence el 5 (octubre pagado; su fila de noviembre está en la ventana).
    Sin `inicio` (`S.startAt`), el inicio del plan sale del pago más viejo (5 oct → 1 oct, 6bu.18)."""
    d = [deuda('a', 'Agua', 'loan', 500000, 30000, 31, apr=18), deuda('b', 'Banco', 'card', 300000, 25000, 5, apr=36)]
    e = est(d, [pago_mes('ob', 'b', '2026-10-05')], payday=30, budget=90000)
    if inicio:
        e['startAt'] = inicio
    return e


async def fecha_fila_de_este_mes(nueva):
    """6bo.7 regla 10 c: en la hoja de «¿Ya pagaste?», la fecha de una fila de ESTE mes también va del día 1 a hoy (así ninguna fila cuenta para un mes que no es el suyo). Con la regla 10 d, una fecha
    fuera de rango se cambia por la de hoy y se guarda; la fila de octubre queda sin `mes` y con la fecha de hoy. Mutante (2a2c7ae4): la fila de este mes sin `min` ni `max` (el 15 sep con el
    plan empezado en agosto se guarda con esa fecha).
    v7.116 (6bu.18, 116-Q19): sin `S.startAt` el inicio del plan es el 1 oct (pago más viejo del 5 oct); el 15 sep es de antes del inicio: no se anota, la hoja sigue abierta con el 15 sep
    y el foco en la fecha, y sale `date_before_start` con «1 de octubre de 2026» (la v7.115 lo anota con la fecha de hoy). Con `S.startAt` en agosto sigue la regla 10 d: se guarda con la de hoy."""
    R = {}
    lo, hi = REF.rango_fecha_adelanto(fecha('2026-10-30'))
    for f, esperada, nombre, inicio in (('2026-10-01', '2026-10-01', 'dentro', None), ('2026-09-15', None, 'antes_del_dia_1', None),
                                        ('2026-09-15', '2026-10-30', 'antes_del_dia_1_con_inicio_en_agosto', '2026-08-20'), ('2026-10-31', '2026-10-30', 'despues_de_hoy', None)):
        ctx, pg, errs = await abrir(nueva, dos_deudas_oct(inicio), '2026-10-30')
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
        aviso = await pg.evaluate(AVISO)
        esperado = await aviso_esperado(pg)
        si = pg.locator('#sheet [data-action=pay-all][data-v="1"]')
        if await si.count():
            await si.first.click(); await esperar(pg, 800)
        s = await estado_app(pg)
        nuevos = [p for p in s['payments'] if p['debt'] == 'a']
        R[f'info_{nombre}'] = {'campo': campo, 'guardado': [(p['date'], p.get('mes')) for p in nuevos], 'aviso': aviso}
        R[f'ok_{nombre}_campo_min_y_max'] = bool(campo) and campo['min'] == lo.isoformat() and campo['max'] == hi.isoformat()
        if esperada is None:
            R.update(no_se_anota(nombre, f, aviso, esperado, nuevos))
        else:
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
