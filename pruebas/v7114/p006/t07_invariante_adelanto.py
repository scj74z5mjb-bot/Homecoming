"""t07 · 6bo.13 punto 7 · INVARIANTE DEL ADELANTO (solo con T; 6bo.7 regla 8; cifras 5 y 6): anotar el 30 oct lo de noviembre (desde la hoja de «Sí») deja el 1 de noviembre
los MISMOS saldos, filas de «Pagos de este mes», «Terminás», meses que faltan, horas, «Tu lista», «Cuánto del camino llevás» y logros (menos los tres logros sorpresa de la regla 6:
«Madrugador» `s_early`, «Dos de un solo» `s_double` y «Diciembre con plan» `s_dec`, que van por la fecha) que anotarlo el 1 de noviembre con «Ya pagué». Solo cambian la fecha
guardada y el campo `mes`. Vale con las tres condiciones de 6bo.7 regla 8 (Revisión A3): a) el mismo pago en los dos caminos (aquí: la hoja de «Ya pagué» sin tocar en los dos y
se compara lo que trae cada fila al abrirse: `ok_hoja_ya_pague_igual_en_cada_fila`); b) nada más a esa deuda entre el adelanto y el día 1 (aquí no cae «Me cayó plata extra»;
el caso con extra es `t19` `extra_a_la_misma_deuda`); c) las demás filas del mes de hoy se anotan como dice la tarjeta (aquí lo de octubre está pagado; el caso con una fila sin
pagar es `t19` `cambio_de_meta`).

Dos mundos con el mismo estado inicial (día de pago 30; Préstamo 10, Visa 20, Carro 25, lo de octubre pagado):
  A: 30 oct, «Sí» en la tarjeta, se anotan las tres filas de noviembre desde la hoja (con la hoja de «Ya pagué» sin tocar); se pasa al 1 nov.
  B: se pasa al 1 nov; desde «Pagos de este mes» se anotan las tres filas (hoja sin tocar).
Se compara: lo que trae la hoja «Ya pagué» de cada fila al abrirse (monto, intereses incluidos, póliza, «Bajó la deuda», «Horas a casa»: cifra 5); los saldos; los pagos (sin
fecha ni `mes`); las filas de «Pagos de este mes» el 1 nov; el texto de Hoy, Deudas, Tu plata y Progreso sin fechas; los logros. El pago de A lleva `mes: '2026-11'` y fecha
30 oct; el de B, fecha 1 nov y nada de `mes`; solo B gana «Madrugador» (un pago del 30 no lo gana: Choques A).
Casos: a_igual_a_b (el principal), con_polizas_y_cuotas (un préstamo con póliza y una compra a cuotas), avalancha.
Mutantes: (1) el pago cuenta por su fecha (sin `mesDe`): A el 1 nov dejaría las filas de noviembre sin pagar y los saldos iguales pero «Pagos de este mes» distinto; (2) la base sin los
adelantados: los montos/«Terminás» del 1 nov cambian; (3) `payInt` con el mes solo al abrir la hoja (E19): los intereses que trae la hoja de la 2.ª y 3.ª fila difieren de B.
"""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _p006 import *  # noqa: F401,F403


def estado_base(deudas, **k):
    pagos = [pago_mes(f'o{i}', d['id'], f'2026-10-{min(d["due"], 28):02d}', 500000) for i, d in enumerate(deudas)]
    return est(deudas, pagos, payday=30, **k)


async def mundos(nueva, deudas, **k):
    R = {}
    # ---- A: se anota el 30 oct desde la hoja de «Sí»
    ctx, pg, errs = await abrir(nueva, estado_base(deudas, **k), '2026-10-30')
    Ra, c, forma, t = await verificar(pg, None, 'a_', nudge={})
    R.update(Ra)
    antes = await foto(pg)      # antes de abrir la hoja de «Sí»: foto() cierra la hoja que esté abierta (error de la prueba, corregido el 11 nov)
    h = await tocar_si(pg)
    R['ok_a_hoja'] = bool(h)
    cap_a = await anotar_capturando(pg) if h else []
    await cerrar(pg); await cerrar(pg)
    despues = await foto(pg)
    sa = await estado_app(pg)
    nuevos = [p for p in sa['payments'] if p['date'] >= '2026-10-30']
    R['ok_a_pagos_con_mes_y_fecha_de_hoy'] = len(nuevos) == len(deudas) and all(p.get('mes') == '2026-11' and p['date'] == '2026-10-30' for p in nuevos)
    # E8c / punto 8: el día del adelanto «Terminás», la fecha quieta y los meses que faltan no se mueven
    R['ok_a_plan_igual_antes_y_despues_del_adelanto'] = antes['plan'] == despues['plan']
    if antes['plan'] != despues['plan']:
        R['dif_a_plan'] = {'antes': antes['plan'], 'despues': despues['plan']}
    await mover(pg, '2026-11-01')
    fa = await foto(pg)
    await ctx.close()
    # ---- B: se anota el 1 nov desde «Pagos de este mes»
    ctx2, pg2, errs2 = await abrir(nueva, estado_base(deudas, **k), '2026-11-01')
    await pg2.evaluate("()=>shMonth()"); await esperar(pg2, 500)
    cap_b = await anotar_capturando(pg2)
    await cerrar(pg2)
    fb = await foto(pg2)
    sb = await estado_app(pg2)
    await ctx2.close()
    # ---- lo que se compara
    R['ok_misma_cantidad_de_filas'] = len(cap_a) == len(cap_b) == len(deudas)
    sin_f = lambda L: [{k_: v for k_, v in x.items() if k_ not in ('fecha',)} for x in L]
    R['ok_hoja_ya_pague_igual_en_cada_fila'] = sin_f(cap_a) == sin_f(cap_b)
    if sin_f(cap_a) != sin_f(cap_b):
        R['dif_hoja_ya_pague'] = {'A': cap_a, 'B': cap_b}
    d = diferencias(fa, fb)
    R['ok_saldos_pagos_filas_textos_iguales'] = not d
    if d:
        R['dif_mundos'] = d
    SORPRESA = ('s_early', 's_double', 's_dec')     # 6bo.7 regla 6: van por la fecha
    la = [x for x in fa['logros'] if x not in SORPRESA]; lb = [x for x in fb['logros'] if x not in SORPRESA]
    R['ok_logros_iguales_menos_los_tres_sorpresa'] = la == lb
    R['ok_solo_B_gana_madrugador'] = 's_early' in fb['logros'] and 's_early' not in fa['logros']
    R['ok_B_sin_campo_mes'] = all('mes' not in p for p in sb['payments'])
    R['errores'] = sin_errores(errs) + sin_errores(errs2)
    return R


async def a_igual_a_b(nueva):
    return await mundos(nueva, D3())


async def con_polizas_y_cuotas(nueva):
    d = [deuda('p', 'Préstamo', 'loan', 1200000, 60000, 10, apr=20, ins=9000.5), deuda('v', 'Visa', 'card', 300000.4, 25000.5, 20, apr=36),
         deuda('c', 'Celular', 'cuotas', 240000, 20000, 25, apr=0, n=12)]
    return await mundos(nueva, d)


async def avalancha(nueva):
    return await mundos(nueva, D3(), method='avalanche', budget=230000.5)


CASOS = [('a_igual_a_b', a_igual_a_b), ('con_polizas_y_cuotas', con_polizas_y_cuotas), ('avalancha', avalancha)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 't07_invariante_adelanto'))
