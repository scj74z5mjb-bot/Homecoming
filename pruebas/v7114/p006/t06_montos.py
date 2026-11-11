"""t06 · 6bo.13 punto 6 · MONTOS DEL MES SIGUIENTE (cifra 3, 6bo.4 regla 2): cada monto de una fila del mes siguiente es lo que «Pagos de este mes» pide el día 1 de ese mes si,
antes, cada fila sin pagar del mes de hoy se anota con «Ya pagué» con la hoja sin tocar. El ORÁCULO está en `_p006.oraculo`: abre la app en el mismo estado, anota con clics
cada fila sin pagar de «Pagos de este mes», mueve el reloj al día 1 del mes siguiente y lee «Pagos de este mes». No reimplementa el motor.
Y cifra 2 (6bo.4 regla 1): el monto de una fila del mes de hoy es el de «Pagos de este mes» hoy (con un pago a medias, lo que falta).
`verificar` compara la tarjeta (filas, fechas y montos, texto por texto) con el modelo; el modelo toma los montos del oráculo y de «Pagos de este mes».

Casos:
  azar   · 30 estados con semilla fija 7114 (N_AZAR=n para otro número): bola de nieve y avalancha, tarjetas, préstamos con póliza, compras a cuotas, la deuda de la bienvenida,
           pago de la bienvenida a una deuda (modo cubierto), saldos y mínimos con céntimos, pagos a medias; el día de pago entre el 10 y el 20.
  e13b_redondeo      · saldos y mínimos con céntimos: el redondeo es el de cada pantalla (`money()` por fila); ninguna suma se redondea dos veces.
  e16_tope_hoja      · una deuda cuyo mínimo es más que su saldo: el capital nunca más que el saldo (`payConfirm`); lo que sobra no baja la deuda.
  e17_sin_fila       · una deuda que termina con la fila del mes de hoy no tiene fila el mes siguiente; su parte pasa a las otras, como el día 1.
  e18_pago_redondeado · pago al mes con céntimos (150,000.6): el mes 1 lo redondea una vez.
Cambio por 6bo.3 regla 7 (Revisión A5): la deuda de la bienvenida (`onb`) no tiene fila del mes siguiente aunque el oráculo la traiga el día 1; el modelo (`REF.filas`) la deja fuera y
la tarjeta tiene que dejarla fuera. Mutante nuevo: la fila del mes siguiente de la deuda de la bienvenida sale (`azar` y `t20`).
Mutante: calcular el mes siguiente con el atajo de `monthEnd` (el saldo al final del mes) en vez de correr `monthPayments` con el mes M: los casos con pagos este mes (`azar`, `e17`)
traen montos distintos al oráculo. Otro mutante: la tarjeta suma los montos del mes de hoy con los del mes siguiente (un solo reparto): `azar`.
"""
import asyncio, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _p006 import *  # noqa: F401,F403

N_AZAR = int(os.environ.get('N_AZAR', '30'))


async def un_estado(nueva, e, iso, tag, a_mano=None):
    ctx, pg, errs = await abrir(nueva, e, iso)
    R, c, forma, t = await verificar(pg, None, tag, nudge={})
    R[f'ok_{tag}modelo_sale'] = forma == 'primera'
    if forma:
        R[f'ok_{tag}hay_fila_del_mes_siguiente'] = any(not f['hoy'] for f in REF.filas(c))
        R[f'info_{tag}filas'] = [(f['id'], f['ym'], f['amt']) for f in REF.filas(c)]
    if a_mano:
        for k, v in a_mano(c, t).items():
            R[f'{k}'] = v
    R[f'errores{tag}'] = sin_errores(errs)
    await ctx.close()
    return R


def estado_azar(rnd, k):
    P = rnd.randint(10, 20)
    y, m = rnd.choice([(2026, 10), (2026, 11), (2026, 12)])
    hoy = datetime.date(y, m, P)
    n = rnd.randint(2, 5)
    dues = rnd.sample([d for d in range(1, 32) if d != P], n)
    # al menos una con día antes del de pago (fila del mes siguiente) y una después (fila del mes de hoy)
    dues[0] = rnd.randint(1, P - 1)
    dues[1] = rnd.randint(P + 1, 31)
    deudas = []
    for i in range(n):
        tipo = rnd.choice(['card', 'loan', 'cuotas'])
        bal = rnd.randint(80, 3000) * 1000 + (rnd.choice([0, 0.25, 0.5, 0.75, 0.4, 0.99]) if rnd.random() < .5 else 0)
        if tipo == 'cuotas':
            ncu = rnd.randint(6, 24)
            mn = round(bal / ncu, 2) if rnd.random() < .5 else round(bal / ncu)
            d = deuda(f'x{i}', f'Deuda {i + 1}', 'cuotas', bal, max(mn, 1000), dues[i], apr=0, n=ncu)
        elif tipo == 'loan':
            mn = round(bal * rnd.uniform(.02, .06), rnd.choice([0, 2]))
            d = deuda(f'x{i}', f'Préstamo {i + 1}', 'loan', bal, max(mn, 3000), dues[i], apr=rnd.choice([9, 12, 18, 22.5]), ins=rnd.choice([0, 0, 8000, 12500.5]))
        else:
            mn = round(bal * rnd.uniform(.03, .08), rnd.choice([0, 2]))
            d = deuda(f'x{i}', f'Tarjeta {i + 1}', 'card', bal, max(mn, 3000), dues[i], apr=rnd.choice([24, 30, 36, 42.5]))
        deudas.append(d)
    if rnd.random() < .2:
        deudas[-1]['onb'] = True; deudas[-1]['aprAssumed'] = True
    mins = sum(d['min'] for d in deudas)
    extra = rnd.choice([0, 20000, 55000.5, 120000, 250000.6])
    budget = round(mins + extra + 1, 1)
    pagos = []
    for i, d in enumerate(deudas):
        dd = REF.dia_en(d['due'], y, m)
        if dd < P:                                   # lo de antes de la ventana ya está anotado (si no, «atrás» frenaría la tarjeta)
            pagos.append(pago_mes(f'q{i}', d['id'], f'{y}-{m:02d}-01', total=round(budget + 1)))
        elif rnd.random() < .25:                     # un pago a medias en una fila que sí está en la ventana
            pagos.append(pago_mes(f'h{i}', d['id'], f'{y}-{m:02d}-01', total=round(d['min'] * .4)))
    if rnd.random() < .2:                            # el pago de la bienvenida pasado a una deuda (modo cubierto o no)
        pagos.append({'id': 'pre1', 'debt': 'gone1', 'date': f'{y}-{m:02d}-01', 'total': round(budget * rnd.choice([.3, 1.2])), 'interest': 0, 'ins': 0, 'pre': True,
                      'to': deudas[rnd.randrange(n)]['id']})
    return est(deudas, pagos, payday=P, budget=budget, method=rnd.choice(['snowball', 'avalanche'])), hoy.isoformat()


async def azar(nueva):
    rnd = random.Random(7114)
    R = {}
    for k in range(N_AZAR):
        e, iso = estado_azar(rnd, k)
        Rk = await un_estado(nueva, e, iso, f'k{k}_')
        R.update(Rk)
        R[f'info_k{k}_estado'] = f'{iso} P={e["payday"]} {e["method"]} presupuesto={e["budget"]} deudas=' + ','.join(f"{d['type'][:2]}{d['balance']}/{d['min']}/{d['due']}" for d in e['debts'])
    return R


async def e13b_redondeo(nueva):
    d = [deuda('a', 'Alfa', 'loan', 100000.5, 10000.5, 20, apr=24), deuda('b', 'Beta', 'card', 250000.25, 20000.5, 5, apr=30)]
    e = est(d, [pago_mes('o1', 'b', '2026-10-01', 90000)], payday=10, budget=80000.5)
    return await un_estado(nueva, e, '2026-10-10', 'a_')


async def e16_tope_hoja(nueva):
    d = [deuda('t', 'Chica', 'card', 40000, 60000, 25, apr=36), deuda('g', 'Grande', 'loan', 2400000, 90000, 5, apr=18), deuda('m', 'Mediana', 'loan', 900000, 50000, 28, apr=20)]
    e = est(d, [pago_mes('o1', 'g', '2026-10-01', 150000)], payday=10, budget=260000)
    return await un_estado(nueva, e, '2026-10-10', 'a_')


async def e17_sin_fila(nueva):
    d = [deuda('t', 'Chica', 'cuotas', 20000, 20000, 25, apr=0, n=6), deuda('g', 'Grande', 'loan', 2400000, 90000, 5, apr=18), deuda('m', 'Mediana', 'card', 900000, 50000, 28, apr=36)]
    e = est(d, [pago_mes('o1', 'g', '2026-10-01', 150000)], payday=10, budget=260000)

    def a_mano(c, t):
        ids = [r[0] for r in leidas_filas(t)] if t else []
        return {'ok_e17_chica_solo_el_mes_de_hoy': ('t', '2026-11') not in [(r[0], r[1]) for r in leidas_filas(t)] if t else False,
                'ok_e17_hay_chica_este_mes': ('t', '2026-10') in [(r[0], r[1]) for r in leidas_filas(t)] if t else False}
    return await un_estado(nueva, e, '2026-10-10', 'a_', a_mano)


async def e18_pago_redondeado(nueva):
    d = [deuda('g', 'Grande', 'loan', 2400000, 90000.4, 5, apr=18), deuda('m', 'Mediana', 'card', 900000, 50000.3, 28, apr=36), deuda('c', 'Chica', 'card', 300000, 25000.2, 22, apr=40)]
    e = est(d, [pago_mes('o1', 'g', '2026-10-01', 150000)], payday=10, budget=150000.6, method='avalanche')
    return await un_estado(nueva, e, '2026-10-10', 'a_')


CASOS = [('e13b_redondeo', e13b_redondeo), ('e16_tope_hoja', e16_tope_hoja), ('e17_sin_fila', e17_sin_fila), ('e18_pago_redondeado', e18_pago_redondeado), ('azar', azar)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 't06_montos'))
