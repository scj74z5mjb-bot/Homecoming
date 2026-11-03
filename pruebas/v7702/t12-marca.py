"""t12-marca · spec 6t.5 puntos 1, 2, 6 y 8 (y 6t.4 «La cuenta de B»): la marca all: 1 puesta en los datos, sin pasar por la pregunta.

390 × 844, español, reloj 28 oct 2026. Las deudas de t11 al 0 % (partes del plan: Tarjeta A 30,000, Tarjeta B 45,000, Préstamo C 25,000; D = 100,000).
Para cada deuda viva con un pago all: 1 de este mes: resto = máx(0, round(parte − lo pagado este mes sin «extra»)); D' = D − Σ resto.
6t.1 usa D' («Pagado ✓» −p, «Por pagar» −(D' − p), P ≥ D', debtsDone con D'); lo que te queda = salario − básico − D' − ahorro − año.
  a) una sola: Tarjeta B ₡20,000 all → resto 25,000, D' 75,000: −₡20,000 / −₡55,000; ₡387,500                                    (falla)
  b) dos pagos en el mes a Tarjeta B, ₡10,000 y ₡10,000 (all en el segundo) → lo mismo que a                                     (falla)
  c) dos marcadas: Tarjeta A ₡10,000 all y Tarjeta B ₡20,000 all → restos 20,000 + 25,000, D' 55,000: −₡30,000 / −₡25,000; ₡407,500  (falla)
  d) marca y después el resto: Tarjeta B ₡20,000 all y ₡25,000 → resto 0, D' = D: −₡45,000 / −₡55,000; ₡362,500
                                                                         (falla por las dos filas de 6t.1; lo que te queda ya da)
  e) marca y después quitar la deuda: Tarjeta B quitada con su pago de ₡20,000 all → no resta (no tiene parte): −₡20,000 / −₡80,000
                                                                         (falla por las dos filas de 6t.1; lo que te queda ya da)
  f) marca con fecha del mes pasado (28 set) → no vale: una fila −₡100,000; ₡362,500                                            (como hoy)
  g) todas las filas pagadas con la marca: Tarjeta A 30,000, Préstamo C 25,000, Tarjeta B 20,000 all → debtsDone con D' 75,000: una fila
     «Pagadas este mes ✓» −₡75,000 con ok; ₡387,500                                                                                 (falla)
  a_pro, g_pro) con el PRO: la barra de deudas (--ring-2) llena lo pagado ÷ D': 26.7 % en a, 100 % en g                         (falla)
  i) con el PRO y «Por quincena» ₡450,000: dA = mín(D', partes de lo que vence hasta el 15 = Tarjeta A 30,000), dB = D' − dA = 45,000;
     «Primera» ₡211,250, «Segunda» ₡176,250 (suman ₡387,500)                                                                      (falla)
  h) el mes siguiente vuelve D: el pago de a con reloj 3 nov 2026 → una fila −₡100,000                                         (como hoy)
  k) marca y después de más: Tarjeta B ₡20,000 all y ₡30,000 (50,000 de 45,000) → resto máx(0, −5,000) = 0.
     v7.94 · spec 6ak.1 reemplaza 6y.1: D' = Σ máx(parte, pagado) − resto = 30,000 + 50,000 + 25,000 = 105,000 (antes D' = D = 100,000):
     −₡50,000 / −₡55,000; lo que te queda ₡357,500 (antes −₡50,000 / −₡50,000; ₡362,500)
                                                                         (falla con la v7.92: dos filas −₡50,000 / −₡50,000 y ₡362,500)
  j) validadores (6t.5 punto 6): okShared y okFile aceptan y.next = 1 y p.all = 1, y rechazan next 2, «1» o true y all 2, «1» o true
     (control: el mismo estado sin esos datos pasa)                                                                                 (falla)
"""
import copy, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7702 import (base, deuda, pro, modelo_mes, leer_todo, textos, revisar_mes, fecha, solo_este, RELOJ, num_de, a_num, money, quin_nums)  # noqa: E402

HOY = fecha(RELOJ)
PARTES = {'x': 30000, 'y': 45000, 'z': 25000}
Q_A = 450000


def deudas3():
    return [deuda('x', 'Tarjeta A', 'card', 30000, 5000, 10, apr=0), deuda('y', 'Tarjeta B', 'card', 200000, 10000, 20, apr=0),
            deuda('z', 'Préstamo C', 'loan', 500000, 25000, 25, apr=0)]


def con(*pagos, quitar=(), **k):
    """Estado con las tres deudas y los pagos (deuda, fecha, total, all?) ya anotados: el saldo baja por el total (0 %: todo es capital)."""
    e = base(**k)
    e['debts'] = deudas3()
    e['payments'] = []
    for i, p in enumerate(pagos):
        did, f, tot = p[:3]
        x = {'id': f'mk{i}', 'debt': did, 'date': f, 'total': tot, 'interest': 0, 'ins': 0}
        if len(p) > 3 and p[3]:
            x['all'] = 1
        e['payments'].append(x)
        for d in e['debts']:
            if d['id'] == did:
                d['balance'] = max(0, d['balance'] - tot)
    e['debts'] = [d for d in e['debts'] if d['id'] not in quitar]
    return e


ESC = [   # (clave, estado, todas pagadas, D' esperado, reloj)
    ('a_una', lambda: con(('y', '2026-10-28', 20000, 1)), False, 75000, RELOJ),
    ('b_dos_en_el_mes', lambda: con(('y', '2026-10-05', 10000), ('y', '2026-10-20', 10000, 1)), False, 75000, RELOJ),
    ('c_dos_marcadas', lambda: con(('x', '2026-10-05', 10000, 1), ('y', '2026-10-20', 20000, 1)), False, 55000, RELOJ),
    ('d_marca_y_el_resto', lambda: con(('y', '2026-10-05', 20000, 1), ('y', '2026-10-20', 25000)), False, 100000, RELOJ),
    ('e_marca_y_quitada', lambda: con(('y', '2026-10-20', 20000, 1), quitar=('y',)), False, 100000, RELOJ),
    ('f_marca_mes_pasado', lambda: con(('y', '2026-09-28', 20000, 1)), False, 100000, RELOJ),
    ('g_todas_con_marca', lambda: con(('x', '2026-10-10', 30000), ('z', '2026-10-25', 25000), ('y', '2026-10-20', 20000, 1)), True, 75000, RELOJ),
    ('a_pro', lambda: pro(con(('y', '2026-10-28', 20000, 1))), False, 75000, RELOJ),
    ('g_pro', lambda: pro(con(('x', '2026-10-10', 30000), ('z', '2026-10-25', 25000), ('y', '2026-10-20', 20000, 1))), True, 75000, RELOJ),
    ('h_mes_siguiente', lambda: con(('y', '2026-10-28', 20000, 1)), False, 100000, '2026-11-03T10:00:00-06:00'),
    ('k_marca_y_de_mas', lambda: con(('y', '2026-10-05', 20000, 1), ('y', '2026-10-20', 30000)), False, 105000, RELOJ),   # v7.94 · spec 6ak.1 reemplaza 6y.1: era 100000 (D' = D)
]
BARRA = {'a_pro': 20000 / 75000, 'g_pro': 1.0}


def ancho(p):
    return f'{p * 100:.1f}%'


async def caso(nueva):
    R = {}
    for k, mk, todas, Desp, reloj in ESC:
        est = mk()
        hoy = fecha(reloj)
        partes = None if k == 'e_marca_y_quitada' else PARTES
        M = modelo_mes(est, hoy, todas_pagadas=todas, partes=partes)
        R[f'ok_control_{k}_modelo'] = M['D'] == Desp
        ctx, pg, errs = await nueva(est=est, reloj=reloj)
        TX = await textos(pg)
        R[f'info_{k}_partes_app'] = await pg.evaluate("()=>monthPayments().map(x=>[x.d.id,x.plan,x.amount,!!x.paid,x.paidTotal,x.part])")
        L = await leer_todo(pg)
        revisar_mes(R, k, L, M, TX)
        if k in BARRA:
            bs = [b for b in (L['mes'] or {}).get('barras', []) if b['c'] == '--ring-2']
            R[f'info_{k}_barra'] = [b.get('w') for b in bs]
            R[f'info_{k}_barra_esperada'] = ancho(BARRA[k])
            # v7.80, spec 6u.3 (1A, Wilmer 29 oct 00:27:32Z): las barras de «Tu mes» salen; lo que 6t dice de la barra del PRO ya no se dibuja.
            # Las filas y sus montos de 6t no cambian (los mide revisar_mes). Antes (v7.70.2): una barra de deudas de BARRA[k] de ancho.
            R[f'ok_{k}_sin_barras_v780'] = len((L['mes'] or {}).get('barras', [])) == 0
            R[f'ok_{k}_control_mes_leido'] = bool(L['mes']) and len((L['mes'] or {}).get('filas', [])) > 0
        R[f'errores_{k}'] = errs
        await ctx.close()

    # i) la quincena del PRO con D'
    est = con(('y', '2026-10-28', 20000, 1))
    est['pro'] = {'on': True, 'g': [], 'q': {'on': True, 'a': Q_A}}
    M = modelo_mes(est, HOY, partes=PARTES)
    a1 = min(Q_A, M['inc']); a2 = M['inc'] - a1
    e1 = M['ess'] // 2; e2 = M['ess'] - e1
    y1 = M['yr'] // 2; y2 = M['yr'] - y1
    dA = min(M['D'], PARTES['x']); dB = M['D'] - dA
    q1, q2 = a1 - (e1 + dA + y1), a2 - (e2 + dB + y2 + M['fm'])
    R['ok_control_i_modelo'] = (q1, q2) == (211250, 176250) and q1 + q2 == M['queda']
    ctx, pg, errs = await nueva(est=est)
    TX = await textos(pg)
    L = await leer_todo(pg)
    revisar_mes(R, 'i_quincena', L, M, TX)
    v1, v2 = await quin_nums(pg)   # v7.95 · spec 6an: las dos quincenas, de la hoja de la quincena (antes #pfQ1 y #pfQ2)
    R['info_i_quincena'] = {'vista': [v1, v2], 'modelo': [money(q1), money(q2)]}
    R['ok_i_quincena_como_el_modelo'] = [v1, v2] == [money(q1), money(q2)]
    R['ok_i_quincena_suma_lo_que_te_queda'] = None not in (a_num(v1), a_num(v2)) and a_num(v1) + a_num(v2) == M['queda']
    R['errores_i'] = errs

    # j) validadores (en la misma página: una copia del estado de la app, sin tocar S)
    def variante(campo, valor):
        e = con(('y', '2026-10-28', 20000))
        if campo == 'next':
            e['yearly'][0].update(paid='2026-10-28', next=valor)
        elif campo == 'all':
            e['payments'][0]['all'] = valor
        return e
    pruebas = [('control_sin_nada', con(('y', '2026-10-28', 20000)), True), ('next_1', variante('next', 1), True), ('all_1', variante('all', 1), True),
               ('next_2', variante('next', 2), False), ('next_texto', variante('next', '1'), False), ('next_true', variante('next', True), False),
               ('all_2', variante('all', 2), False), ('all_texto', variante('all', '1'), False), ('all_true', variante('all', True), False)]
    for nombre, e, esp in pruebas:
        v = await pg.evaluate("(e)=>{const c=x=>JSON.parse(JSON.stringify(x));let a,b;try{a=!!okShared(c(e))}catch(x){a='error: '+x.message}try{b=!!okFile(c(e))}catch(x){b='error: '+x.message}return [a,b]}", e)
        R[f'info_j_{nombre}'] = v
        key = f'ok_control_j_{nombre}' if nombre.startswith('control') else f'ok_j_{nombre}'
        R[key] = v == [esp, esp]
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t12-marca', caso)
