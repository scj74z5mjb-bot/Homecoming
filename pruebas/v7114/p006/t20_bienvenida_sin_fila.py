"""t20 · 6bo.3 regla 7 (Revisión A5) · 6bo.13 punto 20 · la deuda de la bienvenida sin plan armado (`onb`, la que guarda pagos con `pre`) no tiene fila del mes siguiente.

Estado: el 30 oct (día de pago 30; la ventana va del 30 oct al 29 nov), la deuda de la bienvenida vence el 5 (su única fila posible en la ventana es la del 5 nov), una Visa vence el 10 (fila del 10 nov);
lo de octubre está pagado (la tarjeta sale).
  onb_sin_fila_sig            · la tarjeta trae solo la fila de la Visa; la hoja de «Sí» tampoco trae fila de la deuda de la bienvenida. Mutante: la fila del mes siguiente de la deuda `onb` sale.
  con_deuda_normal_si_sale    · la misma deuda SIN la marca `onb` sí tiene su fila del 5 nov (para que el caso de arriba pueda fallar de verdad).
  onb_con_pre_sin_mes         · con un pago `pre` de la bienvenida en el estado, se anota todo lo de la hoja de «Sí»: ningún pago `pre` ni ninguno de la deuda de la bienvenida lleva `mes`
                                (así `wizFinish` y F2 no cambian). Mutante: un pago `pre` con `mes`.
No comprobado aquí: armar el plan el 3 nov (la prueba de Armá tu plan de punta a punta) da lo mismo que sin P006: este archivo no maneja el recorrido de Armá tu plan; queda para wiztest.py.
"""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _p006 import *  # noqa: F401,F403


def estado(onb=True, pre=False):
    b = deuda('b', 'Lo que falta anotar', 'loan', 500000, 20000, 5, apr=36)
    if onb:
        b['onb'] = True; b['aprAssumed'] = True
    v = deuda('v', 'Visa', 'card', 300000, 25000, 10, apr=36)
    pagos = [pago_mes('ob', 'b', '2026-10-05'), pago_mes('ov', 'v', '2026-10-10')]      # completos: uno a medias frena la tarjeta (6bo.2 regla 4)
    if pre:
        pagos.append({'id': 'pre1', 'debt': 'gone1', 'date': '2026-10-02', 'total': 15000, 'interest': 0, 'ins': 0, 'pre': True, 'to': 'b'})
    # `planDone: False` en los casos con `onb`: la deuda de la bienvenida está «sin plan armado» (6bo.3 regla 7); `est()` pone True
    return est([b, v], pagos, payday=30, budget=90000, planDone=not onb)


async def onb_sin_fila_sig(nueva):
    ctx, pg, errs = await abrir(nueva, estado(), '2026-10-30')
    R = {}
    t = await tarjeta_espera(pg)
    R['ok_hay_tarjeta'] = bool(t)
    ids = [(r['id'], r['mes']) for r in (t or {}).get('rows', [])]
    R['info_filas_tarjeta'] = ids
    R['ok_solo_la_fila_de_la_visa'] = ids == [('v', '2026-11')]
    h = await tocar_si(pg)
    hid = [(r['id'], r['mes']) for r in (h or {}).get('rows', [])]
    R['info_filas_hoja'] = hid
    R['ok_la_hoja_tampoco_trae_la_de_bienvenida'] = bool(h) and hid == [('v', '2026-11')]
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def con_deuda_normal_si_sale(nueva):
    ctx, pg, errs = await abrir(nueva, estado(onb=False), '2026-10-30')
    R = {}
    t = await tarjeta_espera(pg)
    ids = [(r['id'], r['mes']) for r in (t or {}).get('rows', [])]
    R['info_filas_tarjeta'] = ids
    R['ok_salen_las_dos_filas_de_noviembre_en_orden_de_fecha'] = ids == [('b', '2026-11'), ('v', '2026-11')]
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def onb_con_pre_sin_mes(nueva):
    ctx, pg, errs = await abrir(nueva, estado(pre=True), '2026-10-30')
    R = {}
    h = await tocar_si(pg)
    R['ok_hoja_abre'] = bool(h)
    if h:
        R['info_anotadas'] = await anotar_en_hoja_abierta(pg)
        await cerrar(pg); await cerrar(pg)
    s = await estado_app(pg)
    raros = [p['id'] for p in s['payments'] if p.get('mes') and (p.get('pre') or p['debt'] == 'b')]
    R['ok_ningun_pago_de_la_bienvenida_lleva_mes'] = not raros
    R['info_pagos_con_mes'] = [(p['id'], p['debt'], p.get('mes')) for p in s['payments'] if p.get('mes')]
    R['ok_el_pago_pre_sigue_igual'] = any(p['id'] == 'pre1' and p.get('pre') and p['total'] == 15000 and 'mes' not in p for p in s['payments'])
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


CASOS = [('onb_sin_fila_sig', onb_sin_fila_sig), ('con_deuda_normal_si_sale', con_deuda_normal_si_sale), ('onb_con_pre_sin_mes', onb_con_pre_sin_mes)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 't20_bienvenida_sin_fila'))
