"""t21 · 6bo.7 regla 10 a (decidido al construir, 11 nov) · «Terminás» no se mueve el día del adelanto TAMBIÉN en modo «cubierto» (pago de la bienvenida que cubre el mes).

Estado: las tres deudas de siempre (`D3`: Préstamo 10, Visa 20, Carro 25), día de pago 30, y un pago de la bienvenida (`pre`, a «Todas mis deudas», ₡400,000 el 5 oct) que cubre el mes:
el motor está en modo «cubierto» (`d1State().mode`). Medido por la regla 10 a con 2a2c7ae4: «Terminás» pasaba de 31 a 30 meses el día del adelanto.
  cubierto_dia_del_adelanto · el 30 oct, antes y después de anotar desde la hoja de «Sí» las filas de noviembre: (1) «Terminás todo en unos N meses» (Deudas) es la misma [falla con 2a2c7ae4:
                              31 → 30]; (2) la fecha quieta y los meses que faltan de Hoy y Progreso («abr. 2027», «en 6 meses») son los mismos (regla 9, F3) [falla también con la app de 46f348d2 y la
                              de 4391d9f6: pasan a «mar. 2027» y «en 5 meses»; es un hallazgo de la app, no se ajusta la prueba]. Además deben existir (al menos 2 pestañas con líneas).
  cubierto_igual_el_dia_1   · el invariante de 6bo.7 regla 8 en modo «cubierto»: anotar el 30 oct el adelanto y mirar el 1 nov deja las mismas líneas de plan que anotar el 1 nov las mismas filas con
                              «Ya pagué» (hoja sin tocar).
Mutante: `planEnd` y `planEndQ` en modo «cubierto» sin `balAdv` (parten del saldo de hoy): el primer caso ve el cambio de meses el día del adelanto (2a2c7ae4).
"""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _p006 import *  # noqa: F401,F403


def estado_cubierto():
    pagos = [pago_mes('o0', 'onb1', '2026-10-05', 400000, pre=1, name='Todas mis deudas')]
    return est(D3(), pagos, payday=30)


def con_lineas(f):
    return sum(1 for v in f['plan'].values() if v) >= 2


async def cubierto_dia_del_adelanto(nueva):
    ctx, pg, errs = await abrir(nueva, estado_cubierto(), '2026-10-30')
    R = {}
    antes = await foto(pg)
    R['ok_hay_lineas_que_comparar'] = con_lineas(antes)
    h = await tocar_si(pg)
    R['ok_hoja_abre'] = bool(h)
    if h:
        hechas = await anotar_en_hoja_abierta(pg)
        R['ok_se_anotaron_las_tres_de_noviembre'] = sorted(hechas) == [('c', '2026-11'), ('p', '2026-11'), ('v', '2026-11')]
        await cerrar(pg); await cerrar(pg)
    despues = await foto(pg)
    # «Terminás todo en unos N meses» (Deudas): la línea de la regla 10 a (con 2a2c7ae4: 31 → 30)
    T = lambda f: [x for x in f['plan']['debts'] if 'Terminás' in x]
    R['info_terminas'] = [T(antes), T(despues)]
    R['ok_hay_linea_terminas'] = bool(T(antes))
    R['ok_terminas_igual_el_dia_del_adelanto'] = T(antes) == T(despues)
    # la fecha quieta y los meses que faltan (Hoy y Progreso; regla 9 y F3): en modo «cubierto» también tienen que quedarse
    R['ok_fecha_quieta_y_meses_igual_el_dia_del_adelanto'] = {k: v for k, v in antes['plan'].items() if k != 'debts'} == {k: v for k, v in despues['plan'].items() if k != 'debts'}
    if antes['plan'] != despues['plan']:
        R['dif_plan'] = {'antes': antes['plan'], 'despues': despues['plan']}
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def cubierto_igual_el_dia_1(nueva):
    R = {}
    ctx, pg, errs = await abrir(nueva, estado_cubierto(), '2026-10-30')
    h = await tocar_si(pg)
    R['ok_a_hoja_abre'] = bool(h)
    if h:
        await anotar_en_hoja_abierta(pg)
        await cerrar(pg); await cerrar(pg)
    await mover(pg, '2026-11-01')
    fa = await foto(pg)
    await ctx.close()
    ctx2, pg2, errs2 = await abrir(nueva, estado_cubierto(), '2026-11-01')
    n = await anotar_filas_sin_pagar(pg2)
    R['info_b_filas_anotadas'] = n
    fb = await foto(pg2)
    await ctx2.close()
    R['ok_hay_lineas_que_comparar'] = con_lineas(fa) and con_lineas(fb)
    R['ok_mismo_terminas_el_1_nov'] = fa['plan'] == fb['plan']
    if fa['plan'] != fb['plan']:
        R['dif_plan'] = {'A_30_oct': fa['plan'], 'B_1_nov': fb['plan']}
    R['errores'] = sin_errores(errs + errs2)
    return R


CASOS = [('cubierto_dia_del_adelanto', cubierto_dia_del_adelanto), ('cubierto_igual_el_dia_1', cubierto_igual_el_dia_1)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 't21_cubierto'))
