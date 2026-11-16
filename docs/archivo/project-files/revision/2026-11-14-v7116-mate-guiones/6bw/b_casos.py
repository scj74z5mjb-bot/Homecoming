"""b_casos.py · (b) y (c): ¿algún pago cuenta dos veces? adelantos, pagos de la bienvenida, deudas quitadas, varias deudas, céntimos,
fin de año, día de pago 31 y 15. Compara la app v7.116 con modelo6bw (spec 6bw.3) y con la v7.115. Imprime JSON."""
import asyncio, json, sys
import h, modelo6bw as M

V, P_, E = h.deuda, h.pago, h.estado
visa = lambda due=5, bal=0: V('v', 'Visa', bal, 20000, due)
pres = lambda due=20, bal=0: V('p', 'Préstamo', bal, 50000, due, type='loan')

C = []  # (nombre, estado, días)
# adelanto de noviembre con fecha del 31 oct y un pago normal de noviembre en la MISMA fila (vence el 5): todo en la primera
C.append(('adel+nov misma fila vence5', E([visa(5)], [P_('a1', 'v', '2026-10-31', 100000, mes='2026-11'), P_('a2', 'v', '2026-11-03', 50000)]), ['2026-11-02', '2026-11-05', '2026-11-10', '2026-11-20']))
C.append(('adel+nov misma fila vence20', E([visa(20)], [P_('a1', 'v', '2026-10-31', 100000, mes='2026-11'), P_('a2', 'v', '2026-11-03', 50000)]), ['2026-11-05', '2026-11-20']))
# dos adelantos a la misma fila y un pago de octubre a otra
C.append(('dos adelantos + oct otra', E([visa(5), pres(10)], [P_('a1', 'v', '2026-10-30', 60000, mes='2026-11'), P_('a2', 'v', '2026-10-31', 40000, mes='2026-11'),
                                                        P_('a3', 'p', '2026-10-31', 200000), P_('a4', 'p', '2026-11-04', 50000)]), ['2026-11-05']))
# varias deudas, una del 20 con adelanto y fila de noviembre, otra del 5 con pago de noviembre, y un pago del 20 en la segunda
C.append(('tres deudas', E([visa(5), pres(20), V('t', 'Tienda', 0, 10000, 12)],
                            [P_('a1', 'p', '2026-10-31', 120000, mes='2026-11'), P_('a2', 'p', '2026-11-18', 30000), P_('a3', 'v', '2026-11-03', 70000),
                             P_('a4', 't', '2026-10-30', 25000)]), ['2026-11-05', '2026-11-19']))
# deuda quitada (no está en debts): pago del 31 oct sin mes y pago de noviembre de la Visa
C.append(('quitada oct + visa nov', E([visa(5)], [P_('g1', 'g', '2026-10-31', 150000, name='Vieja'), P_('a1', 'v', '2026-11-03', 100000)]), ['2026-11-05']))
# deuda quitada con adelanto de noviembre y pago de noviembre, en los dos órdenes, y un Préstamo del 20 en la segunda
for orden in ('adel primero', 'nov primero'):
    g = [P_('g1', 'g', '2026-10-31', 150000, mes='2026-11', name='Vieja'), P_('g2', 'g', '2026-11-03', 50000, name='Vieja')]
    if orden == 'nov primero':
        g = g[::-1]
    C.append((f'quitada adel+nov ({orden})', E([visa(5), pres(20)], g + [P_('a1', 'p', '2026-11-08', 100000)]), ['2026-11-10']))
# pago de la bienvenida (pre) del 31 oct con `to` a la Visa: no es de noviembre
C.append(('bienvenida 31oct to visa', E([visa(5)], [P_('b1', 'o', '2026-10-31', 300000, pre=1, to='v')]), ['2026-11-02']))
# pago de la bienvenida del 1 nov con `to` (fila de la Visa) y uno del 31 oct
C.append(('bienvenida 1nov + 31oct', E([visa(5), pres(20)], [P_('b1', 'o', '2026-11-01', 100000, pre=1, to='v'), P_('a1', 'p', '2026-10-31', 200000)]), ['2026-11-02', '2026-11-16']))
# céntimos: adelanto y pago de noviembre en la misma fila; y prev en otra fila con .30
C.append(('centimos misma fila', E([visa(5)], [P_('a1', 'v', '2026-10-31', 100000.40, mes='2026-11'), P_('a2', 'v', '2026-11-03', 50000.40)]), ['2026-11-05']))
C.append(('centimos .30 dos filas', E([visa(20), pres(5)], [P_('a1', 'v', '2026-10-31', 100000.30), P_('a2', 'p', '2026-11-03', 50000.30)]), ['2026-11-05']))
C.append(('centimos .50 dos filas', E([visa(20), pres(5)], [P_('a1', 'v', '2026-10-31', 100000.50), P_('a2', 'p', '2026-11-03', 50000.50)]), ['2026-11-05']))
# fin de año: pago del 31 dic con mes 2027-01 y sin mes
for mes in (None, '2027-01'):
    k = {'mes': mes} if mes else {}
    C.append((f'fin de año mes={mes}', E([visa(5)], [P_('a1', 'v', '2026-12-31', 300000, **k)]), ['2027-01-02', '2027-01-16']))
# día de pago 31: el 30 nov es el día de pago (mes de 30 días); en febrero, el 28
C.append(('P31 nov30', E([visa(5)], [P_('a1', 'v', '2026-11-30', 300000)], P=31), ['2026-11-30', '2026-12-01', '2026-12-15', '2026-12-16']))
C.append(('P31 feb28', E([visa(5)], [P_('a1', 'v', '2027-02-28', 300000)], P=31), ['2027-03-01', '2027-03-02']))
# día de pago 15: el pago del 15 oct (día de pago) entra; el del 14 no
C.append(('P15 15oct y 14oct', E([visa(20)], [P_('a1', 'v', '2026-10-14', 100000), P_('a2', 'v', '2026-10-15', 200000)], P=15), ['2026-11-01', '2026-11-10', '2026-11-14']))
# un «extra» de noviembre en la fila con adelanto
C.append(('adelanto + extra nov', E([visa(5)], [P_('a1', 'v', '2026-10-31', 100000, mes='2026-11'), P_('a2', 'v', '2026-11-03', 50000, extra=True)]), ['2026-11-05']))
# adelanto con fecha ANTES de L (29 oct, día de pago 30): no está en el período; ¿pesa en w?
C.append(('adelanto antes de L + oct31 pres', E([visa(5), pres(20)], [P_('a1', 'v', '2026-10-29', 100000, mes='2026-11'), P_('a2', 'p', '2026-10-31', 200000), P_('a3', 'p', '2026-11-08', 100000)]), ['2026-11-10']))
# pagos a medias: deuda en 0 que terminó este mes con menos que su parte (fin con rest)
C.append(('a medias', E([visa(5)], [P_('a1', 'v', '2026-10-31', 10000, mes='2026-11'), P_('a2', 'v', '2026-11-03', 5000)], budget=100000), ['2026-11-05']))


async def main():
    out = {'casos': [], 'mal_modelo': [], 'suma_no_cuadra': [], 'negativos': [], 'no_entero': []}
    async with h.Apps({'v116': h.APP116, 'v115': h.APP115}) as A:
        for nm, e, ds in C:
            for d in ds:
                a = await A.medir('v116', e, d); v = await A.medir('v115', e, d)
                m = M.cuenta(e, d)
                q = a['q']
                fila = {'caso': nm, 'dia': d, 'L': a['L'], 'debt': a['p']['debt'], 'app': (q['dA'], q['dB'], q['q1p'], q['q2p'], q['move']) if q else None,
                        'v115': (v['q']['dA'], v['q']['dB'], v['q']['q1p'], v['q']['q2p'], v['q']['move']) if v['q'] else None,
                        'modelo': (m['dA'], m['dB'], m['q1'], m['q2']), 'prev': m['prev'], 'w': m['w'], 'free': a['free'], 'free115': v['free']}
                out['casos'].append(fila)
                if not q or (q['dA'], q['dB']) != (m['dA'], m['dB']) or m['debt'] != a['p']['debt']:
                    out['mal_modelo'].append(fila)
                if q and q['dA'] + q['dB'] != a['p']['debt']:
                    out['suma_no_cuadra'].append(fila)
                if q and (q['dA'] < 0 or q['dB'] < 0):
                    out['negativos'].append(fila)
                if q and any(abs(x - round(x)) > 1e-9 for x in (q['dA'], q['dB'], q['q1p'], q['q2p'])):
                    out['no_entero'].append(fila)
                if q and q['q1'] + q['q2'] != a['free']:
                    out.setdefault('invariante_q1_q2', []).append(fila)
        out['errores'] = A.errs
    out['n'] = len(out['casos'])
    print(json.dumps(out, ensure_ascii=False, indent=1))

asyncio.run(main())
