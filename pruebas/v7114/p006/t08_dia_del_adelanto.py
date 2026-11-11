"""t08 · 6bo.13 punto 8 · EL DÍA DEL ADELANTO no se mueven «Terminás», la fecha quieta ni los meses que faltan (6bo.7 regla 9, regla 4; E8c; F3 de la v7.61).

El 30 oct (día de pago 30), con el plan hecho, se leen en Hoy, Deudas, Tu plata y Progreso las líneas que dicen cuándo terminás («Terminás todo en unos N meses», «en N meses»,
«mar. 2027», «Se va primero …»). Después se anotan las tres filas de noviembre desde la hoja de «Sí» (adelanto) y se leen otra vez: las líneas son EXACTAMENTE las mismas.
Control de que la prueba mide algo: (1) hay líneas que comparar (al menos dos pestañas con «meses» o una fecha de fin); (2) anotar una fila del mes de HOY (no un adelanto) sí puede
mover otra cosa en pantalla (los saldos bajan), así que el texto de la pestaña cambia: `ok_control_un_pago_normal_mueve_los_saldos`.
Casos: bola_de_nieve, avalancha, con_centimos (saldos y mínimos con céntimos), un_solo_adelanto (solo la primera fila).
Mutante: `monthEnd` que no suma los capitales de los adelantados (6bo.7 regla 4): «Terminás» se movería el día del adelanto (y el plan de Deudas dice otro número de meses).
Otro: la base del mes sin los adelantados (regla 3): lo mismo.
"""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _p006 import *  # noqa: F401,F403


def estado_base(deudas, **k):
    pagos = [pago_mes(f'o{i}', d['id'], f'2026-10-{min(d["due"], 28):02d}', 500000) for i, d in enumerate(deudas)]
    return est(deudas, pagos, payday=30, **k)


async def caso(nueva, deudas, solo_una=False, **k):
    ctx, pg, errs = await abrir(nueva, estado_base(deudas, **k), '2026-10-30')
    R = {}
    Ra, c, forma, t = await verificar(pg, None, 'a_', nudge={})
    R.update(Ra)
    antes = await foto(pg)
    R['ok_hay_lineas_que_comparar'] = sum(1 for v in antes['plan'].values() if v) >= 2
    R['info_lineas'] = antes['plan']
    h = await tocar_si(pg)
    R['ok_hoja'] = bool(h)
    if h:
        await anotar_en_hoja_abierta(pg, tope=1 if solo_una else 14)
    await cerrar(pg); await cerrar(pg)
    despues = await foto(pg)
    R['ok_terminas_fecha_y_meses_no_se_mueven'] = antes['plan'] == despues['plan']
    if antes['plan'] != despues['plan']:
        R['dif_plan'] = {'antes': antes['plan'], 'despues': despues['plan']}
    s = await estado_app(pg)
    R['ok_fue_un_adelanto'] = any(p.get('mes') == '2026-11' for p in s['payments'])
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def bola_de_nieve(nueva):
    return await caso(nueva, D3())


async def avalancha(nueva):
    return await caso(nueva, D3(), method='avalanche')


async def con_centimos(nueva):
    d = [deuda('p', 'Préstamo', 'loan', 1200000.35, 60000.5, 10, apr=20, ins=9000.5), deuda('v', 'Visa', 'card', 300000.4, 25000.5, 20, apr=36),
         deuda('c', 'Carro', 'loan', 4000000.99, 90000.25, 25, apr=12)]
    return await caso(nueva, d, budget=230000.6)


async def un_solo_adelanto(nueva):
    return await caso(nueva, D3(), solo_una=True)


async def control_pago_normal(nueva):
    """Control: un pago NORMAL del mes de hoy (la Visa del 20 oct sin anotar) sí mueve los saldos y el texto. Así «no se mueve» del adelanto no es porque nada se mueva nunca."""
    d = D3()
    e = est(d, [pago_mes('o1', 'p', '2026-10-10'), pago_mes('o3', 'c', '2026-10-25')], payday=30)
    ctx, pg, errs = await abrir(nueva, e, '2026-10-20')
    R = {}
    antes = await foto(pg)
    await pg.evaluate("()=>shMonth()"); await esperar(pg, 500)
    await pg.locator('#sheet #mpPay').first.click(); await esperar(pg, 450)
    await pg.locator('#sheet [data-action=pay-confirm]').first.click(); await esperar(pg, 800)
    await cerrar(pg); await cerrar(pg)
    despues = await foto(pg)
    R['ok_control_un_pago_normal_mueve_los_saldos'] = antes['saldos'] != despues['saldos'] and antes['textos'] != despues['textos']
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


CASOS = [('bola_de_nieve', bola_de_nieve), ('avalancha', avalancha), ('con_centimos', con_centimos), ('un_solo_adelanto', un_solo_adelanto),
         ('ctrl_pago_normal', control_pago_normal)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 't08_dia_del_adelanto'))
