"""t05 · 6bo.13 punto 5 · LAS FILAS (D5 «4 B», 6bo.3): por cada deuda con saldo, el pago que vence DENTRO de la ventana, con `min(día de la deuda, días de ese mes)`.

Casos fijos (cada uno con lo que el spec dice, escrito a mano además del modelo):
  dia15       · día de pago 15, hoy 15 oct: Visa del 20 oct y Préstamo del 10 nov (el ejemplo del spec); el Préstamo del 10 oct ya está anotado.
  dia30       · día 30, hoy 30 oct: una deuda del 30 (Agua) con su fila de octubre (30 oct, dentro) y las de noviembre (10, 20, 25); la del 30 nov no (es el siguiente día de pago).
  dia1        · día 1, hoy 1 nov: las filas reales de noviembre; una deuda del 31 dice «30 de noviembre» (Choques A).
  dia31_nov   · día 31 en noviembre: el período empieza el 30 nov; sale el 30; la deuda del 31 tiene su fila del 30 nov y NO una del 30 dic (el 31 dic es el siguiente día de pago).
  febrero     · día 30, hoy 28 feb 2027: dos filas de la misma deuda (28 feb y 28 mar), y una deuda del 29 con 28 feb y 29 mar.
  azar        · 24 combinaciones (día de pago, fecha y días de las deudas con semilla fija 7114): cada fila contra el modelo.
Cada fila trae su fecha (`date_dm`) y el monto del oráculo (nuevo) o de «Pagos de este mes».
Mutante: `dueThisMonth` con el mes de hoy para las filas del mes siguiente (en vez de `dueIn(d, M)`): `febrero` falla (dice 28 de marzo en vez de 29 de marzo, 31 y 30 con `dia31_nov`:
una fila «30 de diciembre» que no existe). Otro mutante: filas de meses anteriores (sin el tope «no hay atrasos»): `dia15` trae el Préstamo del 10 oct.
"""
import asyncio, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _p006 import *  # noqa: F401,F403


def a_mano(t, esperado):
    """Compara (id, mes, fecha) de las filas leídas con lo escrito a mano, en el mismo orden de fecha (a igual fecha, sin orden fijo)."""
    got = [(r[0], r[1], r[2]) for r in leidas_filas(t)]
    return sorted(got) == sorted(esperado)


def orden_de_fecha(t):
    """Las filas van en orden de fecha (mes y día del texto)."""
    import re as _re
    meses = {m: i for i, m in enumerate(MESES_ES)}
    k = []
    for r in leidas_filas(t):
        m = _re.match(r'(\d+) de (\w+)', r[2] or '')
        k.append((r[1], int(m.group(1))) if m else (r[1], 0))
    return k == sorted(k)


async def uno(nueva, e, iso, esperado, tag='', nudge=None):
    ctx, pg, errs = await abrir(nueva, e, iso)
    R, c, forma, t = await verificar(pg, None, tag, nudge=nudge if nudge is not None else {})
    R[f'ok_{tag}modelo_sale'] = forma == 'primera'
    R[f'ok_{tag}a_mano'] = t is not None and a_mano(t, esperado)
    R[f'ok_{tag}orden_de_fecha'] = t is not None and orden_de_fecha(t)
    if t is not None:
        R[f'info_{tag}filas'] = leidas_filas(t)
    R[f'errores{tag}'] = sin_errores(errs)
    await ctx.close()
    return R


async def dia15(nueva):
    d = [deuda('v', 'Visa', 'card', 300000, 25000, 20, apr=36), deuda('p', 'Préstamo', 'loan', 1200000, 60000, 10, apr=20)]
    e = est(d, [pago_mes('o1', 'p', '2026-10-10')], payday=15)
    return await uno(nueva, e, '2026-10-15', [('v', '2026-10', '20 de octubre'), ('p', '2026-11', '10 de noviembre')])


async def dia30(nueva):
    d = D3() + [deuda('a', 'Agua', 'cuotas', 60000, 6000, 30, apr=0, n=10)]
    pagos = [pago_mes('o1', 'p', '2026-10-10'), pago_mes('o2', 'v', '2026-10-20'), pago_mes('o3', 'c', '2026-10-25')]
    e = est(d, pagos, payday=30)
    return await uno(nueva, e, '2026-10-30', [('a', '2026-10', '30 de octubre'), ('p', '2026-11', '10 de noviembre'), ('v', '2026-11', '20 de noviembre'),
                                              ('c', '2026-11', '25 de noviembre')])


async def dia1(nueva):
    d = D3() + [deuda('s', 'Seguro', 'loan', 800000, 40000, 31, apr=15)]
    pagos = [pago_mes('o1', 'p', '2026-10-10'), pago_mes('o2', 'v', '2026-10-20'), pago_mes('o3', 'c', '2026-10-25'), pago_mes('o4', 's', '2026-10-31')]
    e = est(d, pagos, payday=1)
    return await uno(nueva, e, '2026-11-01', [('p', '2026-11', '10 de noviembre'), ('v', '2026-11', '20 de noviembre'), ('c', '2026-11', '25 de noviembre'),
                                              ('s', '2026-11', '30 de noviembre')])


async def dia31_nov(nueva):
    d = D3(due1=20, due2=10, due3=25) + [deuda('s', 'Seguro', 'loan', 800000, 40000, 31, apr=15)]
    pagos = [pago_mes('o1', 'p', '2026-11-10'), pago_mes('o2', 'v', '2026-11-20'), pago_mes('o3', 'c', '2026-11-25')]
    e = est(d, pagos, payday=31)
    # el período empieza el 30 nov (noviembre no tiene 31); la ventana es 30 nov–30 dic: Seguro (30 nov) y las de diciembre (10, 20, 25); Seguro del 31 dic NO (es el siguiente día de pago)
    return await uno(nueva, e, '2026-11-30', [('s', '2026-11', '30 de noviembre'), ('p', '2026-12', '10 de diciembre'), ('v', '2026-12', '20 de diciembre'),
                                              ('c', '2026-12', '25 de diciembre')])


async def febrero(nueva):
    d = [deuda('p', 'Préstamo', 'loan', 1200000, 60000, 10, apr=20), deuda('b', 'Banco', 'loan', 2000000, 80000, 28, apr=18),
         deuda('v', 'Visa', 'card', 300000, 25000, 29, apr=36)]
    e = est(d, [pago_mes('o1', 'p', '2027-02-10')], payday=30)
    return await uno(nueva, e, '2027-02-28', [('b', '2027-02', '28 de febrero'), ('v', '2027-02', '28 de febrero'), ('p', '2027-03', '10 de marzo'),
                                              ('b', '2027-03', '28 de marzo'), ('v', '2027-03', '29 de marzo')])


async def azar(nueva):
    rnd = random.Random(7114)
    R = {}
    for k in range(int(os.environ.get('N_FILAS', '24'))):
        P = rnd.choice([1, 5, 10, 15, 20, 25, 28, 29, 30, 31])
        y, m = rnd.choice([(2026, 10), (2026, 11), (2026, 12), (2027, 1), (2027, 2), (2027, 3), (2028, 2)])
        hoy = datetime.date(y, m, min(P, REF.dim(y, m)))
        n = rnd.choice([2, 3, 4])
        dues = [rnd.choice([1, 3, 7, 10, 14, 15, 16, 20, 25, 28, 29, 30, 31]) for _ in range(n)]
        deudas = [deuda(f'x{i}', f'Deuda {i + 1}', rnd.choice(['card', 'loan']), 200000 + 50000 * i, 20000 + 3000 * i, dues[i], apr=rnd.choice([0, 18, 30, 36]))
                  for i in range(n)]
        # lo anterior a la ventana ya está anotado (no hay «atrás»): un pago grande este mes por cada deuda cuyo día del mes de hoy es anterior a hoy
        pagos = [pago_mes(f'q{i}', f'x{i}', f'{y}-{m:02d}-01') for i, d in enumerate(deudas) if REF.dia_en(d['due'], y, m) < hoy.day and hoy.day > 1]
        e = est(deudas, pagos, payday=P)
        ctx, pg, errs = await abrir(nueva, e, hoy.isoformat())
        Rk, c, forma, t = await verificar(pg, None, f'k{k}_', nudge={})
        R.update(Rk)
        R[f'info_k{k}'] = f'P={P} hoy={hoy} dues={dues} modelo={forma} filas={len(REF.filas(c)) if forma else 0}'
        R[f'errores{k}'] = sin_errores(errs)
        await ctx.close()
    return R


CASOS = [('dia15', dia15), ('dia30', dia30), ('dia1', dia1), ('dia31_nov', dia31_nov), ('febrero', febrero), ('azar', azar)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 't05_filas'))
