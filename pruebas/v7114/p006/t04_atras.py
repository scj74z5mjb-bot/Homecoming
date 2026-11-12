"""t04 · 6bo.13 punto 4 · ALGO ATRÁS (D5 «3 D», 6bo.2 regla 4): si una fila del mes de hoy sin anotar vence antes del inicio de la ventana, la tarjeta ESPERA.

El 30 oct (día de pago 30), con la Visa de octubre (día 20) sin anotar: no sale. Se anota la Visa desde «Pagos de este mes» (hoja sin tocar): sale, con las
filas de noviembre. Si no se anota: el 31 oct sigue sin salir y el 1 nov sale con las filas reales del mes (las de noviembre, con los montos de «Pagos de este mes»:
desde el día 1 la fila de octubre es de un mes que terminó y la app no lleva atrasos).

Casos: espera_y_anota, espera_hasta_el_1, atras_no_cuenta_lo_de_otro_mes (una fila de octubre sin anotar el 1 nov no frena nada; ya es de un mes que terminó).
Mutante: ignorar «atrás» (la tarjeta sale el 30 oct con la Visa sin anotar): `espera_y_anota` falla en «no sale» (con la Visa sin anotar). Otro: «atrás» sin el tope del
día 1 (espera para siempre): `espera_hasta_el_1` falla el 1 nov.
"""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _p006 import *  # noqa: F401,F403


def base():
    # Préstamo (10) y Carro (25) pagados en octubre; la Visa (20) sin anotar. Ninguna deuda tiene pagos de antes de octubre (así no sale el aviso del día 1).
    return est(D3(), [pago_mes('o1', 'p', '2026-10-10'), pago_mes('o3', 'c', '2026-10-25')], payday=30)


async def espera_y_anota(nueva):
    ctx, pg, errs = await abrir(nueva, base(), '2026-10-30')
    R = {}
    R0, c, forma, t = await verificar(pg, None, 'a_', nudge={})
    R.update(R0)
    R['ok_a_modelo_no_sale'] = forma is None
    R['ok_a_visa_sin_anotar'] = any(r['id'] == 'v' and not r['done'] for r in await filas_mes_de_hoy(pg))
    # se anota la Visa desde «Pagos de este mes»: sale
    await pg.evaluate("()=>shMonth()"); await esperar(pg, 500)
    await pg.locator('#sheet #mpPay').first.click(); await esperar(pg, 450)
    await pg.locator('#sheet [data-action=pay-confirm]').first.click(); await esperar(pg, 800)
    await cerrar(pg); await cerrar(pg)
    R1, c1, f1, t1 = await verificar(pg, None, 'b_', nudge={})
    R.update(R1)
    R['ok_b_modelo_sale'] = f1 == 'primera'
    R['ok_b_filas_de_noviembre'] = [r[1] for r in leidas_filas(t1)] == ['2026-11'] * 3
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def espera_hasta_el_1(nueva):
    ctx, pg, errs = await abrir(nueva, base(), '2026-10-30')
    R = {}
    for dia, tag in [('2026-10-30', 'a_'), ('2026-10-31', 'b_')]:
        if dia != '2026-10-30':
            await mover(pg, dia)
        Rk, ck, fk, tk = await verificar(pg, None, tag, nudge={})
        R.update(Rk)
        R[f'ok_{tag}modelo_no_sale'] = fk is None
    await mover(pg, '2026-11-01')
    R2, c2, f2, t2 = await verificar(pg, None, 'c_', nudge={})
    R.update(R2)
    R['ok_c_modelo_sale_el_1'] = f2 == 'primera'
    # las filas reales del mes: las de noviembre, y cada monto igual al de «Pagos de este mes» del día 1
    fh = await filas_mes_de_hoy(pg)
    R['ok_c_montos_de_pagos_de_este_mes'] = t2 is not None and {(r['id']): r['amt'] for r in fh if not r['done']} == {r[0]: r[3] for r in leidas_filas(t2)}
    R['ok_c_tres_filas_de_noviembre'] = t2 is not None and [r[1] for r in leidas_filas(t2)] == ['2026-11'] * 3
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def atras_no_cuenta_lo_de_otro_mes(nueva):
    # día de pago 20: el 21 oct, con el Préstamo (10 oct) sin anotar → atrás (espera). El 1 nov el Préstamo de octubre ya es de un mes que terminó: sale.
    e = est(D3(), [pago_mes('o2', 'v', '2026-10-20'), pago_mes('o3', 'c', '2026-10-25')], payday=20)
    ctx, pg, errs = await abrir(nueva, e, '2026-10-21')
    R = {}
    R0, c, forma, t = await verificar(pg, None, 'a_', nudge={})
    R.update(R0)
    R['ok_a_modelo_no_sale'] = forma is None
    await mover(pg, '2026-11-01')
    R1, c1, f1, t1 = await verificar(pg, None, 'b_', nudge={})
    R.update(R1)
    R['ok_b_modelo_sale'] = f1 == 'primera'
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


CASOS = [('espera_y_anota', espera_y_anota), ('espera_hasta_el_1', espera_hasta_el_1), ('atras_no_cuenta_lo_de_otro_mes', atras_no_cuenta_lo_de_otro_mes)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 't04_atras'))
