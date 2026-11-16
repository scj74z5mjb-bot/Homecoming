"""Revisión K038 · casos fijos, leídos en pantalla en la v7.105 y en C2. Imprime lo que se ve."""
import asyncio, json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as H


def deuda(i, nm, tp, b, mn, due, apr=0, **k):
    d = {'id': i, 'onb': False, 'name': nm, 'type': tp, 'balance': b, 'apr': 0 if tp == 'cuotas' else apr, 'min': mn, 'due': due, 'ins': 0}
    d.update(k); return d


def pago(i, debt, date, total, **k):
    p = {'id': i, 'debt': debt, 'date': date, 'total': total, 'interest': 0, 'ins': 0}; p.update(k); return p


def base(debts, pays, budget, **k):
    e = {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': 'Ana', 'nameAsked': True, 'salary': 900000, 'hours': 173,
         'essentials': 400000, 'payday': 30, 'budget': budget, 'method': 'snowball', 'planDone': True, 'debts': debts,
         'fund': {'balance': 80000, 'monthly': 50000}, 'yearly': [], 'payments': pays, 'toured': True,
         'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}, 'pro': {'on': False, 'g': [], 'q': {'on': False, 'a': 0}}}
    e.update(k); return e


TAR = lambda: deuda('t', 'Tarjeta', 'card', 300000, 25000, 15, 42)
CASOS = {
    # el ejemplo de 6bd.3
    'spec': ('2026-10-28', base([TAR(), deuda('a', 'Celular', 'cuotas', 1000, 100.50, 5, n=10), deuda('b', 'Tele', 'cuotas', 2000, 200.50, 10, n=10)],
                                [pago('p1', 'a', '2026-10-05', 100.50), pago('p2', 'b', '2026-10-06', 50.50)], 25302)),
    # solo un pago con fecha futura (de otro teléfono): la deuda va a medias
    'futuro_solo': ('2026-10-28', base([TAR(), deuda('a', 'Celular', 'cuotas', 6140, 614, 20, n=10)], [pago('p1', 't', '2026-10-30', 10000)], 25614)),
    # un pago con fecha futura y uno de hoy de ₡0.40
    'futuro_040': ('2026-10-28', base([TAR(), deuda('a', 'Celular', 'cuotas', 6140, 614, 20, n=10)], [pago('p1', 't', '2026-10-30', 10000), pago('p2', 'a', '2026-10-27', 0.40)], 25614)),
    # todo pagado (A1): ₡100.50 y ₡50.50 + ₡150; lo pagado de verdad es ₡301.00
    'todo': ('2026-10-28', base([deuda('a', 'Celular', 'cuotas', 1000, 100.50, 5, n=10), deuda('b', 'Tele', 'cuotas', 2000, 200.50, 10, n=10)],
                                [pago('p1', 'a', '2026-10-05', 100.50), pago('p2', 'b', '2026-10-06', 50.50), pago('p3', 'b', '2026-10-20', 150)], 301)),
    # dos pagos de ₡50.50 a la misma cuota (₡101) y la tarjeta sin pagar: la fila ✓ ₡101, el historial ₡51 + ₡51
    'dos_pagos': ('2026-10-28', base([TAR(), deuda('a', 'Celular', 'cuotas', 1010, 101, 5, n=10)],
                                     [pago('p1', 'a', '2026-10-03', 50.50), pago('p2', 'a', '2026-10-04', 50.50)], 25101)),
    # cuatro cuotas pagadas exactas con .50 y la tarjeta sin pagar: «Pagado» ₡2 por encima de lo pagado redondeado una vez
    'cuatro050': ('2026-10-28', base([TAR()] + [deuda(f'c{k}', f'Cuota {k}', 'cuotas', 15000.5 * 5, 15000.50, 3 + k, n=5) for k in range(4)],
                                     [pago(f'p{k}', f'c{k}', f'2026-10-0{3 + k}', 15000.50) for k in range(4)], 85002)),
    # seis cuotas de ₡10,000.50 pagadas exactas y la tarjeta sin pagar: «Pagado» ₡3 por encima de lo pagado (₡60,003.00)
    'seis050': ('2026-10-28', base([TAR()] + [deuda(f'c{k}', f'Cuota {k}', 'cuotas', 10000.5 * 5, 10000.50, 3 + k, n=5) for k in range(6)],
                                   [pago(f'p{k}', f'c{k}', f'2026-10-0{3 + k}', 10000.50) for k in range(6)], 85003)),
    # tres cuotas de ₡1,000.49 pagadas exactas (A2)
    'tres049': ('2026-10-28', base([deuda(i, i.upper(), 'cuotas', 9000, 1000.49, 5 + k, n=9) for k, i in enumerate('abc')],
                                   [pago('k' + i, i, f'2026-10-0{5 + k}', 1000.49) for k, i in enumerate('abc')], 3002)),
}


async def main():
    from playwright.async_api import async_playwright
    errs = []
    sel = sys.argv[1:] or list(CASOS)
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=H.CHROME)
        pgs = {k: await H.abrir(br, H.servir(v), errs, k) for k, v in H.VERS.items()}
        for nom in sel:
            hoy, st = CASOS[nom]
            out = {'caso': nom}
            for k, pg in pgs.items():
                await pg.clock.set_fixed_time(hoy + 'T10:00:00-06:00')
                await pg.evaluate(H.SEED_RANDOM)
                await pg.evaluate(H.CARGAR, [H.KEY, json.dumps(st, ensure_ascii=False)])
                await pg.evaluate(H.SEED_RANDOM)
                V = await pg.evaluate(H.LEER)
                L = V['lab']
                out[k] = {'tu_mes_deudas': [(r['sm'], r['amt']) for r in V['tm'] if r['lab'] == L['debts']], 'total': V['tot'],
                          'hoja': (V.get('month') or {}).get('hero'), 'filas': [(r['name'], r['amt'], r['sm'], r['done']) for r in (V.get('month') or {}).get('rows', [])],
                          'hoy': V['hoy']['big'], 'hist': {i: [x['amt'] for x in h.get('rows', [])] for i, h in V['hist'].items()}}
            print(json.dumps(out, ensure_ascii=False))
        await br.close()
    print('errores', errs)


if __name__ == '__main__':
    asyncio.run(main())
