"""t02 · 6bo.13 punto 2 · CAMBIAR EL DÍA DE PAGO DESPUÉS DE CONTESTAR (6bo.2 regla 11): no pregunta dos veces lo mismo ni salta un pago.

Caso 1 (el del spec): contesta el 30 oct con el día 30 (marca 30 nov); el 2 nov pone el 15; no sale hasta el 15 nov, y entonces solo con lo que vence del
30 nov al 14 dic. Deudas: Préstamo (5), Visa (10) y Carro (31). El 30 oct la ventana es 30 oct–29 nov: Carro (31 oct, octubre), Préstamo (5 nov), Visa (10 nov);
se contestan «Sí» y se anotan las tres desde la hoja. El 15 nov la ventana es 30 nov–14 dic: Carro (30 nov, la fila que la primera ventana no tenía) y
Préstamo (5 dic) y Visa (10 dic): ninguna de las tres primeras se repite.
Caso 2 (al revés): contesta el 15 oct con el día 15 (marca 15 nov), el 20 oct pone el 30; el 30 oct sale solo con lo que vence del 15 al 29 nov.

Mutante: la marca comparada con «no es» (`yp !== next`): el 2 nov, con día 15, la marca (30 nov) es distinta del siguiente día de pago (15 nov) y la tarjeta
sale de nuevo (pregunta dos veces lo mismo). Otro mutante: ignorar la marca al calcular el inicio de la ventana (siempre `paydays().last`): el 15 nov la
ventana empezaría el 15 y volvería a preguntar lo de la primera ventana (se repite el Carro del 30 nov y, con ellos, los adelantados).
"""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _p006 import *  # noqa: F401,F403


def deudas_a():
    return [deuda('p', 'Préstamo', 'loan', 1200000, 60000, 5, apr=20), deuda('v', 'Visa', 'card', 300000, 25000, 10, apr=36),
            deuda('c', 'Carro', 'loan', 4000000, 90000, 31, apr=12)]


async def de30a15(nueva):
    e = est(deudas_a(), [pago_mes('o1', 'p', '2026-10-05'), pago_mes('o2', 'v', '2026-10-10')], payday=30, nudge={'yp': '2026-10-30'})
    ctx, pg, errs = await abrir(nueva, e, '2026-10-30')
    R = {}
    nd = {'yp': '2026-10-30'}
    R0, c, forma, t = await verificar(pg, None, 'a_', nudge=nd)
    R.update(R0)
    R['ok_a_ids_primera_ventana'] = [r[0] for r in leidas_filas(t)] == ['c', 'p', 'v'] and [r[1] for r in leidas_filas(t)] == ['2026-10', '2026-11', '2026-11']
    pregunto = {(r[0], r[1]) for r in leidas_filas(t)}
    h = await tocar_si(pg)
    nd.update(REF.tras_si(c))
    R['ok_a_hoja_abre'] = bool(h)
    hechas = await anotar_en_hoja_abierta(pg)
    R['ok_a_anota_las_tres'] = len(hechas) == 3
    await cerrar(pg); await cerrar(pg)
    R['ok_a_marca_30_nov'] = (await nudge(pg)).get('yp') == '2026-11-30'
    # 2 nov: pone el día 15 (Ajustes lo guarda así; aquí se escribe en el estado, como lo hace «Guardar»)
    await mover(pg, '2026-11-02')
    await poner_estado(pg, "S.payday=15")
    await recargar(pg)
    R1, c1, f1, t1 = await verificar(pg, None, 'b_', nudge=nd)
    R.update(R1)
    R['ok_b_modelo_no_sale_2nov'] = f1 is None
    # 14 nov: sigue sin salir
    await mover(pg, '2026-11-14')
    R2, c2, f2, t2 = await verificar(pg, None, 'c_', nudge=nd)
    R.update(R2)
    R['ok_c_modelo_no_sale_14nov'] = f2 is None
    # 15 nov: sale, solo con lo que vence del 30 nov al 14 dic
    await mover(pg, '2026-11-15')
    R3, c3, f3, t3 = await verificar(pg, None, 'd_', nudge=nd)
    R.update(R3)
    R['ok_d_modelo_sale_15nov'] = f3 == 'primera'
    filas = leidas_filas(t3)
    R['ok_d_ventana_30nov_a_14dic'] = [(r[0], r[1]) for r in filas] == [('c', '2026-11'), ('p', '2026-12'), ('v', '2026-12')]
    R['ok_d_no_repite_lo_ya_preguntado'] = not (pregunto & {(r[0], r[1]) for r in filas})
    R['ok_d_no_salta_ninguno'] = {('c', '2026-11')} <= {(r[0], r[1]) for r in filas}   # el Carro del 30 nov no estaba en la primera ventana
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def de15a30(nueva):
    deudas = [deuda('p', 'Préstamo', 'loan', 1200000, 60000, 10, apr=20), deuda('v', 'Visa', 'card', 300000, 25000, 20, apr=36),
              deuda('c', 'Carro', 'loan', 4000000, 90000, 25, apr=12)]
    e = est(deudas, [pago_mes('o1', 'p', '2026-10-10')], payday=15, nudge={'yp': '2026-10-15'})
    ctx, pg, errs = await abrir(nueva, e, '2026-10-15')
    R = {}
    nd = {'yp': '2026-10-15'}
    R0, c, forma, t = await verificar(pg, None, 'a_', nudge=nd)
    R.update(R0)
    R['ok_a_filas'] = [(r[0], r[1]) for r in leidas_filas(t)] == [('v', '2026-10'), ('c', '2026-10'), ('p', '2026-11')]
    pregunto = {(r[0], r[1]) for r in leidas_filas(t)}
    h = await tocar_si(pg)
    nd.update(REF.tras_si(c))
    await anotar_en_hoja_abierta(pg)
    await cerrar(pg); await cerrar(pg)
    await mover(pg, '2026-10-20')
    await poner_estado(pg, "S.payday=30")
    await recargar(pg)
    R1, c1, f1, t1 = await verificar(pg, None, 'b_', nudge=nd)
    R.update(R1)
    R['ok_b_modelo_no_sale_20oct'] = f1 is None
    await mover(pg, '2026-10-30')
    R2, c2, f2, t2 = await verificar(pg, None, 'c_', nudge=nd)
    R.update(R2)
    filas = leidas_filas(t2)
    R['ok_c_modelo_sale_30oct'] = f2 == 'primera'
    R['ok_c_solo_15_a_29_nov'] = [(r[0], r[1]) for r in filas] == [('v', '2026-11'), ('c', '2026-11')]
    R['ok_c_no_repite'] = not (pregunto & {(r[0], r[1]) for r in filas})
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


CASOS = [('de30a15', de30a15), ('de15a30', de15a30)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 't02_cambiar_dia'))
