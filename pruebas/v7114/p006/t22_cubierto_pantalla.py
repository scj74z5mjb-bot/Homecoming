"""t22 · 6bo.7 regla 9 en la PANTALLA, en modo «cubierto» o con pago de la bienvenida (Revisión, informe del 11 nov, K1, K2b y K3).

Cada caso compara tres momentos del mismo estado: ANTES del adelanto (el 30), el MISMO DÍA después de anotar desde la hoja de «Sí» las filas del mes que viene, y el
DÍA 1 (recargando con el reloj en el día 1; el estado guardado es el del adelanto). Las cifras que la regla 9 dice que no se mueven (y la regla 8, que el 1 vuelve a lo mismo):
  K1  · Progreso, «Con tu plan te ahorrás», las fechas de la lista y la fila «La próxima» de «Tu lista» (la deuda que se va primero: nombre, cuánto falta y fecha).
        Hasta la v7.113 esa fecha se leía también en Hoy, «Se va primero»; 6bq.5b 2 (M2) quitó esa cajita de Hoy («las cifras quitadas siguen en Progreso») y
        6bq.5b 7 manda poner al día la prueba: es el mismo dato (`tlData().live[0]`), leído donde sigue. Casos a56 (préstamo con pago de la bienvenida de ₡900,000) y cub_300000 (dos deudas con un
        pago de la bienvenida de ₡300,000). Con 4391d9f6: ₡153,878 → ₡5,673 → ₡153,878 (a56); «jul. 2027» → «jun. 2027» → «jul. 2027» (cub_300000).
  K2b · Deudas, «La próxima termina en …» de las cuotas (caso a19, sin pago de la bienvenida: cuota de ₡290,667 con 5 pagos hasta abril, el 30 de noviembre). Con 4391d9f6: abril → marzo → abril.
  K3  · cub_cero: el pago de la bienvenida de ₡300,000 cubre octubre y el adelanto deja la Tarjeta A en ₡0. Hoy no pide otra fila de este mes («Tu próximo pago», «Toca pagar») y «Hasta tu día
        de pago» no baja; Tu plata no pierde «Pagadas este mes». (El día 1 es información: se arregla solo.)
Cada caso falla con 4391d9f6 y pasa con 74f4c561.
Medido el 11 nov con la v7.114 (138b78d0): 4 de 4. Mutante K1 (tlData con el plan del saldo de hoy y minVsPlan sin `balAdv`): fallan k1_a56 y k1_cub_300000
(en cub_300000 «La próxima» pasa de «Tarjeta A · en 9 meses · jul. 2027» a «en 8 meses · jun. 2027» el día del adelanto; se mueven también «te ahorrás» y las fechas de la lista).
Mutante: los lectores de la pantalla con el saldo de hoy (tlData y minVsPlan sin `balAdv`, cuoEndOf sin `balAdv`, d1State filtrando con el saldo de hoy): el caso de su hallazgo falla.
"""
import asyncio, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _p006 import *  # noqa: F401,F403

MES_CORTO = re.compile(r'^(ene|feb|mar|abr|may|jun|jul|ago|set|sep|oct|nov|dic)\.? 20\d\d$', re.I)


def _lin(tx, tab):
    return [re.sub(r'\s+', ' ', x).strip() for x in (tx.get(tab) or '').split('\n') if x.strip()]


def _tras(L, clave):
    """cada línea que trae la clave, con la línea que le sigue (el monto o la fecha va debajo)"""
    return [(x, L[k + 1] if k + 1 < len(L) else None) for k, x in enumerate(L) if clave in x]


def _proxima(pro):
    """La fila «La próxima» de «Tu lista» (Progreso): [nombre, «en N meses», «jul. 2027»]. Vacío si no está."""
    if 'La próxima' not in pro:
        return []
    k = pro.index('La próxima')
    fila = pro[k + 1:k + 4]
    return fila if len(fila) == 3 and MES_CORTO.match(fila[2]) else []


def _sin_cuenta(v):
    """De «La próxima», el nombre y la fecha: «en N meses» baja el día 1 (pasa un mes del calendario); la fecha no."""
    return [v[0], v[2]] if len(v) == 3 else v


def claves(tx):
    hoy, deu, sav, pro = _lin(tx, 'today'), _lin(tx, 'debts'), _lin(tx, 'savings'), _lin(tx, 'progress')
    return {
        'ahorras': _tras(pro, 'te ahorrás'),
        'la_proxima': _proxima(pro),          # 6bq.5b 2 y 7: lo que Hoy decía en «Se va primero», donde sigue (Progreso, «Tu lista»)
        'fechas_progreso': [x for x in pro if MES_CORTO.match(x)],
        'proxima_termina': [x for x in deu if 'La próxima termina en' in x],
        'hoy_pagos': [x for x in hoy if re.search(r'Toca pagar|Ver los \d+ pagos|Todo lo de este mes|Faltan \d+ pagos', x)],
        'proximo_pago': _tras(hoy, 'Tu próximo pago'),
        'hasta_dia_de_pago': _tras(hoy, 'Hasta tu día de pago'),
        'pagadas_este_mes': [x for x in sav if 'Pagadas ✓' in x],   # v7.116 · 6bw.4 (opción 13): el rótulo es «Pagadas ✓» (antes «Pagadas este mes ✓»)
    }


async def tres_momentos(nueva, e, hoy, d1):
    """(antes, mismo día, día 1, errores): las claves de la pantalla en los tres momentos"""
    ctx, pg, errs = await abrir(nueva, e, hoy)
    antes = claves(await textos_pestanas(pg))
    h = await tocar_si(pg)
    hechas = []
    if h:
        hechas = await anotar_en_hoja_abierta(pg)
        await cerrar(pg); await cerrar(pg)
    despues = claves(await textos_pestanas(pg))
    await mover(pg, d1)
    dia1 = claves(await textos_pestanas(pg))
    await ctx.close()
    return antes, despues, dia1, bool(h), hechas, errs


def d_cub():
    return [deuda('a', 'Tarjeta A', 'card', 400000, 20000, 10, apr=36), deuda('b', 'Préstamo B', 'loan', 900000, 45000, 20, apr=24, ins=3500)]


def pre(total, iso='2026-10-05'):
    return pago_mes('pre1', 'onb0', iso, total, pre=1, name='Vieja')


async def _caso(nueva, e, hoy, d1, claves_k, exige):
    R = {}
    antes, despues, dia1, hoja_ok, hechas, errs = await tres_momentos(nueva, e, hoy, d1)
    R['ok_hoja_abre'] = hoja_ok
    R['ok_se_anoto_algo_del_mes_que_viene'] = bool(hechas)
    for k in claves_k:
        R[f'ok_hay_{k}_para_comparar'] = bool(antes[k]) if k in exige else True
        R[f'ok_{k}_igual_el_dia_del_adelanto'] = antes[k] == despues[k]
        if antes[k] != despues[k]:
            R[f'dif_{k}_dia_del_adelanto'] = {'antes': antes[k], 'despues': despues[k]}
    R['info_dia_1'] = {k: dia1[k] for k in claves_k}
    R['errores'] = sin_errores(errs)
    return R, antes, despues, dia1


async def k1_a56(nueva):
    # a56 de Revisión: un préstamo al 45 % con pago de la bienvenida de ₡900,000 que cubre octubre
    e = est([deuda('d0', 'Préstamo 0', 'loan', 2873000, 347154, 3, apr=45)], [pre(900000)], payday=30, budget=447154)
    ks = ['ahorras', 'la_proxima', 'fechas_progreso']
    R, a, d, u = await _caso(nueva, e, '2026-10-30', '2026-11-01', ks, ['ahorras'])
    R['ok_el_1_vuelve_a_lo_de_antes'] = all(a[k] == u[k] for k in ks if k != 'la_proxima') and _sin_cuenta(a['la_proxima']) == _sin_cuenta(u['la_proxima'])
    return R


async def k1_cub_300000(nueva):
    e = est(d_cub(), [pre(300000)], payday=30, budget=100000)
    ks = ['ahorras', 'la_proxima', 'fechas_progreso']
    R, a, d, u = await _caso(nueva, e, '2026-10-30', '2026-11-01', ks, ['ahorras', 'la_proxima', 'fechas_progreso'])
    R['info_antes'] = {k: a[k] for k in ks}
    R['ok_la_proxima_es_Tarjeta_A_en_julio_de_2027'] = _sin_cuenta(a['la_proxima']) == ['Tarjeta A', 'jul. 2027']          # el valor de antes del adelanto (docstring, K1)
    R['ok_el_1_vuelve_a_lo_de_antes'] = all(a[k] == u[k] for k in ks if k != 'la_proxima') and _sin_cuenta(a['la_proxima']) == _sin_cuenta(u['la_proxima'])
    return R


async def k2b_cuotas(nueva):
    # a19 de Revisión, sin su pago de la bienvenida: el 30 nov, Noviembre ya pagado (los mínimos): quedan 5 pagos de la cuota (dic. a abr.)
    cuota = deuda('d1', 'Deuda 1', 'cuotas', 1393333, 290667, 29, apr=0)
    prest = deuda('d0', 'Préstamo 0', 'loan', 1241167, 54833, 15, apr=0, ins=3500)
    cuo2 = deuda('d2', 'Deuda 2', 'cuotas', 344667, 31333, 25, apr=0)
    pagos = [pago_mes('n1', 'd1', '2026-11-29', 290667), pago_mes('n0', 'd0', '2026-11-15', 58333), pago_mes('n2', 'd2', '2026-11-25', 31333)]
    e = est([prest, cuota, cuo2], pagos, payday=30, budget=380333, method='avalanche')
    ks = ['proxima_termina']
    R, a, d, u = await _caso(nueva, e, '2026-11-30', '2026-12-01', ks, ['proxima_termina'])
    R['ok_el_1_vuelve_a_lo_de_antes'] = a['proxima_termina'] == u['proxima_termina']
    return R


async def k3_cub_cero(nueva):
    d = [deuda('a', 'Tarjeta A', 'card', 30000, 20000, 10, apr=36), deuda('b', 'Préstamo B', 'loan', 900000, 45000, 20, apr=24)]
    e = est(d, [pre(300000)], payday=30, budget=100000)
    ks = ['hoy_pagos', 'proximo_pago', 'hasta_dia_de_pago', 'pagadas_este_mes']
    R, a, des, u = await _caso(nueva, e, '2026-10-30', '2026-11-01', ks, ['hoy_pagos', 'proximo_pago', 'hasta_dia_de_pago', 'pagadas_este_mes'])   # v7.116 · 6bw.4: la fila «Pagadas ✓» tiene que estar antes, si no la comparación no mira nada
    R['ok_hoy_no_pide_otra_fila'] = not any(re.search(r'Toca pagar|Ver los', x) for x in des['hoy_pagos']) and all((y or '').startswith('Todo lo de este mes') for _, y in des['proximo_pago'])
    return R


CASOS = [('k1_a56', k1_a56), ('k1_cub_300000', k1_cub_300000), ('k2b_cuotas_a19', k2b_cuotas), ('k3_cub_cero', k3_cub_cero)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 't22_cubierto_pantalla'))
