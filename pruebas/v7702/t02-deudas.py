"""t02-deudas · spec 6t.1, «Tus deudas»: la fila de las deudas en «Tu mes» sin pagar, a medias, toda pagada y con la última deuda pagada.

390 × 844, español, de día. Tres deudas (Tarjeta BAC mín. 15,000, Préstamo 40,000, Visa 8,000; con bola de nieve lo de más va a Visa: 45,000),
pago al mes D = ₡100,000. P = los pagos sin «extra» desde el corte (30 set). Los pagos de setiembre (5 y 15) no cuentan.
  a) P = 0                                   → una fila «Tus deudas · Por pagar» −₡100,000                                (como hoy: pasa)
  b) una pagada de varias (Tarjeta 15,000)   → DOS filas «Tus deudas · Pagado ✓» −₡15,000 (ok) y «Tus deudas · Por pagar» −₡85,000   (falla)
  c) un pago parcial (Préstamo 25,000 de 40,000) → «Pagado ✓» −₡25,000 y «Por pagar» −₡75,000                            (falla)
  d) b + c, y un pago «extra» de ₡30,000 a Visa (no cuenta en P) → «Pagado ✓» −₡40,000 y «Por pagar» −₡60,000            (falla)
  e) todas pagadas (15,000 + 40,000 + 45,000) → una fila «Pagadas este mes ✓» −₡100,000 con ok                         (como hoy)
  f) P ≥ D sin todas pagadas (Tarjeta 100,000) → una fila −₡100,000, con su línea de hoy (no se mira cuál)             (como hoy)
     v7.94 · spec 6ak.1 reemplaza 6y.1: D = Σ máx(parte, pagado) = máx(15,000, 100,000) + 40,000 + 45,000 = 185,000 y P = 100,000 < D:
     DOS filas, «Pagado ✓» −₡100,000 y «Por pagar» −₡85,000; lo que te queda 900,000 − 400,000 − 185,000 − 20,000 − 17,500 = ₡277,500
     (con la v7.92: una fila −₡100,000 y ₡362,500, falla)
  g) una de las tres queda en ₡0 este mes (Tarjeta con saldo 15,000, paga 15,000) → «Pagado ✓» −₡15,000 y «Por pagar» −₡85,000   (falla)
     v7.70.3 (spec 6t.7, 4 A): su parte es 15,000 × 1.03 = ₡15,450 (36 % al año); terminó con ₡450 menos, cuenta como pagada y el resto sale:
     «Por pagar» −₡84,550 y lo que te queda ₡450 más (modelo_67 de pruebas/v7703/_v7703.py)
  h) la última deuda pagada: solo Visa (saldo 50,000) que se paga entera el 10 oct, pago al mes 60,000 → sin deudas con saldo, como hoy:
     una fila «Tus deudas · Tus pagos de este mes» −₡50,000, sin ✓ y sin «Por pagar» (6t: «sin deudas con saldo queda como hoy»)   (como hoy)
  i) b con el PRO: la barra de las deudas (--ring-2) sale UNA vez, debajo de la segunda fila                           (falla)
En todos: filas = modelo, suma exacta, «Lo que te queda», número de arriba y Hoy iguales al modelo.
Las dos filas abren lo mismo que la fila única de a (data-action="month").
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7702 import base, con_pagos, pro, deuda, modelo_mes, leer_todo, textos, revisar_mes, fecha, RELOJ, solo_este  # noqa: E402

HOY = fecha(RELOJ)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v7703'))
from _v7703 import modelo_67  # noqa: E402  (v7.70.3, 6t.7: solo para g)
PARTES_F = {'a': 15000, 'b': 40000, 'c': 45000}   # v7.94 · spec 6ak.1: las partes del plan de f (bola de nieve, ₡100,000), para lo pagado de más
PARTES_G = {'a': 15450}   # la parte de la Tarjeta este mes: saldo de inicio 15,000 al 36 % (3 % al mes)


def una_en_cero():
    e = base()
    e['debts'][0]['balance'] = 15000
    return con_pagos(e, ('a', '2026-10-05', 15000))


def ultima():
    e = base(budget=60000)
    e['debts'] = [deuda('c', 'Visa', 'card', 50000, 8000, 25, apr=40)]
    e['payments'] = []
    return con_pagos(e, ('c', '2026-10-10', 50000))


ESC = [   # (clave, estado, todas pagadas, dos filas)
    ('a_sin_pagar', lambda: base(), False, False),
    ('b_una_de_varias', lambda: con_pagos(base(), ('a', '2026-10-05', 15000)), False, True),
    ('c_parcial', lambda: con_pagos(base(), ('b', '2026-10-15', 25000)), False, True),
    ('d_las_dos_y_extra', lambda: con_pagos(base(), ('a', '2026-10-05', 15000), ('b', '2026-10-15', 25000), ('c', '2026-10-20', 30000, True)), False, True),
    ('e_todas', lambda: con_pagos(base(), ('a', '2026-10-05', 15000), ('b', '2026-10-15', 40000), ('c', '2026-10-25', 45000)), True, False),
    ('f_p_mayor_que_d', lambda: con_pagos(base(), ('a', '2026-10-05', 100000)), False, True),   # v7.94 · spec 6ak.1 reemplaza 6y.1: dos filas (era una)
    ('g_una_en_cero', una_en_cero, False, True),
    ('h_ultima_deuda', ultima, False, False),
    ('i_una_de_varias_pro', lambda: pro(con_pagos(base(), ('a', '2026-10-05', 15000))), False, True),
]


async def caso(nueva):
    R = {}
    abre_uno = None
    for k, mk, todas, dos in ESC:
        est = mk()
        ctx, pg, errs = await nueva(est=est)
        TX = await textos(pg)
        L = await leer_todo(pg)
        M = modelo_67(est, HOY, PARTES_G, todas_pagadas=todas, umbral='1') if k == 'g_una_en_cero' else modelo_mes(est, HOY, todas_pagadas=todas, partes=PARTES_F if k == 'f_p_mayor_que_d' else None)   # v7.70.3, 6t.7; v7.94 · spec 6ak.1 reemplaza 6y.1 (f)
        revisar_mes(R, k, L, M, TX)
        if k == 'f_p_mayor_que_d':   # v7.94 · spec 6ak.1: los números del spec a mano, no del modelo: D = 185,000 y lo que te queda 277,500
            R['ok_control_f_modelo_a_mano'] = M['D'] == 185000 and M['queda'] == 277500
        fd = [f for f in ((L['mes'] or {}).get('filas') or []) if f['titulo'] == TX['mn_o_debts']]
        if k == 'a_sin_pagar' and len(fd) == 1:
            abre_uno = fd[0]['abre']
            R['info_abre_fila_unica'] = abre_uno
        if dos:
            R[f'ok_{k}_dos_filas'] = len(fd) == 2
            R[f'ok_{k}_dos_filas_seguidas'] = len(fd) == 2 and abs(fd[0]['r'][3] - fd[1]['r'][1]) <= 16 and fd[0]['r'][1] < fd[1]['r'][1]
            R[f'ok_{k}_las_dos_abren_lo_mismo'] = len(fd) == 2 and abre_uno is not None and fd[0]['abre'] == abre_uno and fd[1]['abre'] == abre_uno
            if len(fd) == 2:
                R[f'info_{k}_abren'] = [fd[0]['abre'], fd[1]['abre']]
        else:
            R[f'ok_{k}_una_fila'] = len(fd) == 1
        if k == 'h_ultima_deuda':
            R[f'ok_{k}_sin_por_pagar'] = all(f['linea'] != TX['mp_to_pay'] for f in fd)
        if k == 'i_una_de_varias_pro':
            bs = [b for b in (L['mes'] or {}).get('barras', []) if b['c'] == '--ring-2']
            R[f'info_{k}_barras_deudas'] = bs
            # v7.80, spec 6u.3 (1A, Wilmer 29 oct 00:27:32Z): las barras de «Tu mes» salen; «lo que 6t dice de la barra del PRO ya no se dibuja.
            # Las filas y sus montos de 6t no cambian». Antes (v7.70.2): una barra debajo de la segunda fila.
            R[f'ok_{k}_sin_barras_v780'] = len((L['mes'] or {}).get('barras', [])) == 0
            R[f'ok_{k}_control_mes_leido'] = bool(L['mes']) and len(fd) == 2
        R[f'errores_{k}'] = errs
        await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t02-deudas', caso)
