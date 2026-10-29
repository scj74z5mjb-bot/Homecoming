"""t01-ahorro · spec 6t.1, «Ahorro de emergencia»: la fila del ahorro en «Tu mes» con 0, a medias, justo y de más.

390 × 844, español, de día. Ahorro al mes fm = ₡20,000; corte del ciclo: 30 de setiembre (día de pago 30, reloj 28 oct). A = las entradas
positivas de S.fund.log con fecha ≥ el corte (la entrada de ₡150,000 del 10 de setiembre no cuenta; un «Usé» no resta de A).
  a) fm = 0                       → una fila «Ahorro de emergencia · Por apartar, lo que puedas», sin monto            (como hoy: pasa con la v7.70.1)
  b) A = 0 (y un «Usé» de ₡5,000) → una fila «Por apartar» −₡20,000                                                   (como hoy: pasa con la v7.70.1)
  c) A = ₡8,000 (el 15 oct; y un «Usé» de ₡3,000 el 20) → DOS filas: «Ahorro de emergencia · Apartado ✓» −₡8,000 con ok, y
     «Ahorro de emergencia · Por apartar» −₡12,000 sin ok                                                             (falla con la v7.70.1)
  d) A = ₡8,000 en dos entradas, una el mismo día de pago (30 set, «≥ el último día de pago») y otra el 2 oct → igual que c   (falla)
  e) A = ₡20,000 justo (12,000 + 8,000) → una fila «Apartado ✓» −₡20,000                                            (como hoy)
  f) A = ₡35,000 (de más)          → una fila «Apartado ✓» −₡20,000; la fila no dice lo de más                      (como hoy)
  h) fm = 0 con ₡5,000 apartados → una fila «Apartado ✓», sin monto, con ok (6t.1 después de Revisión 1: «como hoy, sin monto») (como hoy)
  g) c con el PRO: la barra del ahorro (--ring-3) sale UNA vez, debajo de la segunda fila (no dentro de la primera)  (falla)
En todos: las filas que se ven, «Te llega al mes» menos las filas = «Lo que te queda» (el modelo), el número de arriba y Hoy iguales.
Las dos filas abren lo mismo que la fila única de b (data-action, data-tab, data-scroll).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7702 import base, con_ahorro, pro, modelo_mes, leer_todo, textos, revisar_mes, fecha, RELOJ, solo_este  # noqa: E402

HOY = fecha(RELOJ)

ESC = [
    ('a_fm_cero', lambda: base(fund={'balance': 150000, 'monthly': 0, 'log': [{'id': 'f1', 'date': '2026-09-10', 'amount': 150000}]})),
    ('b_cero', lambda: con_ahorro(base(), ('2026-10-12', -5000))),
    ('c_a_medias', lambda: con_ahorro(base(), ('2026-10-15', 8000), ('2026-10-20', -3000))),
    ('d_a_medias_dia_de_pago', lambda: con_ahorro(base(), ('2026-09-30', 5000), ('2026-10-02', 3000))),
    ('e_justo', lambda: con_ahorro(base(), ('2026-10-01', 12000), ('2026-10-16', 8000))),
    ('f_de_mas', lambda: con_ahorro(base(), ('2026-10-01', 35000))),
    ('h_fm_cero_con_algo', lambda: con_ahorro(base(fund={'balance': 150000, 'monthly': 0, 'log': [{'id': 'f1', 'date': '2026-09-10', 'amount': 150000}]}), ('2026-10-15', 5000))),
    ('g_a_medias_pro', lambda: pro(con_ahorro(base(), ('2026-10-15', 8000), ('2026-10-20', -3000)))),
]


def filas_ahorro(L, TX):
    return [f for f in ((L['mes'] or {}).get('filas') or []) if f['titulo'] == TX['mn_o_fund']]


async def caso(nueva):
    R = {}
    abre_uno = None
    for k, mk in ESC:
        est = mk()
        ctx, pg, errs = await nueva(est=est)
        TX = await textos(pg)
        L = await leer_todo(pg)
        M = modelo_mes(est, HOY)
        revisar_mes(R, k, L, M, TX)
        fa = filas_ahorro(L, TX)
        if k == 'b_cero' and len(fa) == 1:
            abre_uno = fa[0]['abre']
            R['info_abre_fila_unica'] = abre_uno
        if k in ('c_a_medias', 'd_a_medias_dia_de_pago', 'g_a_medias_pro'):
            R[f'ok_{k}_dos_filas'] = len(fa) == 2
            R[f'ok_{k}_dos_filas_seguidas'] = len(fa) == 2 and abs(fa[0]['r'][3] - fa[1]['r'][1]) <= 16 and fa[0]['r'][1] < fa[1]['r'][1]
            R[f'ok_{k}_las_dos_abren_lo_mismo'] = len(fa) == 2 and abre_uno is not None and fa[0]['abre'] == abre_uno and fa[1]['abre'] == abre_uno
            if len(fa) == 2:
                R[f'info_{k}_abren'] = [fa[0]['abre'], fa[1]['abre']]
        if k == 'f_de_mas':
            R[f'ok_{k}_no_dice_lo_de_mas'] = len(fa) == 1 and '35,000' not in (fa[0]['monto'] + (fa[0]['linea'] or '')) and '15,000' not in (fa[0]['monto'] + (fa[0]['linea'] or ''))
        if k == 'g_a_medias_pro':
            bs = [b for b in (L['mes'] or {}).get('barras', []) if b['c'] == '--ring-3']
            R[f'info_{k}_barras_ahorro'] = bs
            # v7.80, spec 6u.3 (1A, Wilmer 29 oct 00:27:32Z): las barras de «Tu mes» salen; «lo que 6t dice de la barra del PRO ya no se dibuja.
            # Las filas y sus montos de 6t no cambian». Antes (v7.70.2): una barra debajo de la segunda fila.
            R[f'ok_{k}_sin_barras_v780'] = len((L['mes'] or {}).get('barras', [])) == 0
            R[f'ok_{k}_control_mes_leido'] = bool(L['mes']) and len(fa) == 2
        R[f'errores_{k}'] = errs
        await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t01-ahorro', caso)
