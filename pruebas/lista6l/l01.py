"""l01 · arreglo 2 (spec 6l S): «El día que toca pagar es el del mes. En un mes de 30, una deuda del 31 dice 30 en toda la app.»
2 de noviembre de 2026 (noviembre tiene 30). Tres deudas que vencen el 31 (tarjeta, préstamo y compra a cuotas) y el día de pago 31.
Se lee cada pantalla donde sale un día: Hoy, «Pagos de este mes», «Hasta que te paguen», Deudas (Tu plan y las filas), «Debés en total»,
la hoja de cada deuda y Tu plata. Ningún texto dice 31 (fuera de montos); las filas de Deudas y la hoja dicen 30.
(El campo del formulario y la fila «Día de pago» de Ajustes, que sí muestran 31, son el control l03.)"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *

RELOJ = '2026-11-02T10:00:00-06:00'
DEUDAS = [deuda('t31', 'Tarjeta Roja', 'card', 400000, 20000, 31, apr=30),
          deuda('p31', 'Préstamo Azul', 'loan', 1200000, 60000, 31, apr=18),
          deuda('c31', 'Celular', 'cuotas', 240000, 40000, 31)]
# un 31 suelto que no es parte de un monto («₡31,000», «1,231»); «31 de octubre» es una fecha de verdad (octubre tiene 31) y no cuenta
TREINTA_Y_UNO = re.compile(r'(?<![\d.,])31(?!\d|[.,]\d| de (?:enero|marzo|mayo|julio|agosto|octubre|diciembre))')


def con31(s):
    return [s[max(0, m.start() - 30):m.end() + 12] for m in TREINTA_Y_UNO.finditer(s)]


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(reloj=RELOJ, reducir=True)
    await inyectar(pg, estado(DEUDAS, payday=31, budget=150000))
    lugares = {}
    await ir(pg, 'today'); lugares['hoy'] = await txt(pg, '#view')
    # la lista del mes (puerta «Ver los N pagos del mes»)
    if await pg.locator('#view [data-action=month]').count():
        await pg.click('#view [data-action=month]'); await esperar(pg, 500); lugares['pagos_del_mes'] = await hoja(pg); await cerrar_hoja(pg)
    if await pg.locator('#view [data-action=until]').count():
        await pg.click('#view [data-action=until]'); await esperar(pg, 500); lugares['hasta_que_te_paguen'] = await hoja(pg); await cerrar_hoja(pg)
    await ir(pg, 'debts'); lugares['deudas'] = await txt(pg, '#view')
    if await pg.locator('#view [data-action=total]').count():
        await pg.click('#view [data-action=total]'); await esperar(pg, 900); lugares['debes_en_total'] = await hoja(pg); await cerrar_hoja(pg)
    for d in DEUDAS:
        await abrir_deuda(pg, d['id']); lugares['hoja_' + d['id']] = await hoja(pg); await cerrar_hoja(pg)
    await ir(pg, 'savings'); lugares['tu_plata'] = await txt(pg, '#view')
    R['info_lugares_leidos'] = sorted(lugares)
    malos = {k: con31(v) for k, v in lugares.items() if con31(v)}
    R['dicen_31'] = malos
    R['ok_ningun_texto_dice_31'] = not malos
    R['ok_leyo_las_tres_hojas'] = all(lugares.get('hoja_' + d['id']) for d in DEUDAS) and 'pagos_del_mes' in lugares
    # lo que sí tiene que decir: las filas de Deudas y las hojas, «30»
    filas = dict((n, s) for n, s in await filas_deudas(pg))
    R['filas'] = filas
    R['ok_filas_dicen_30'] = all(re.search(r'toca pagar el 30\b', filas.get(d['name'], '')) for d in DEUDAS)   # v7.64 · las filas están en la lista (6m.4 d): filas_deudas la abre
    # v7.64 · spec 6m.4 c: lo que se ve al abrir Deudas es el carrusel; sus tarjetas (las dos que no son compra a cuotas) también dicen 30
    tarjetas = dict((n, s) for n, s, _, _ in await tarjetas_deudas(pg))
    R['tarjetas'] = tarjetas
    R['ok_tarjetas_dicen_30'] = sorted(tarjetas) == ['Préstamo Azul', 'Tarjeta Roja'] and all(re.fullmatch(r'toca pagar el 30', s) for s in tarjetas.values())
    hojas30 = {}
    for d in DEUDAS:
        h = lugares.get('hoja_' + d['id'], '')
        m = re.search(r'Día que toca pagar\D{0,12}(\d+)', h)
        hojas30[d['id']] = m.group(1) if m else None
    R['hoja_dia'] = hojas30
    R['ok_hojas_dicen_30'] = all(v == '30' for v in hojas30.values())
    R['ok_hoy_toca_pagar_el_30'] = bool(re.search(r'Toca pagar el 30\b', lugares['hoy']))
    R['errores'] = errs; await ctx.close(); return R


if __name__ == '__main__':
    correr('l01', caso)
