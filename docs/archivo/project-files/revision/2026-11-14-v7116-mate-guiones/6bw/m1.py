"""m1.py · el mutante M1 (prev también con deudas con saldo) en el estado del control 6 (Préstamo vivo, pago del 31 oct a la Visa, 2 nov)."""
import asyncio, h
V, P_, E = h.deuda, h.pago, h.estado
e = E([V('v','Tarjeta Roja',0,20000,5), V('p','Préstamo del banco',1000000,50000,20,type='loan')], [P_('p1','v','2026-10-31',300000)], budget=50000)
async def main():
    async with h.Apps({'v116': h.APP116, 'M1': h.V + '/wf/6bw/mut/M1', 'v115': h.APP115}) as A:
        for nm in ('v116','M1','v115'):
            q = (await A.medir(nm, e, '2026-11-02'))['q']
            print(nm, 'Queda1', q['q1p'], 'Queda2', q['q2p'], 'dA', q['dA'], 'dB', q['dB'])
asyncio.run(main())
