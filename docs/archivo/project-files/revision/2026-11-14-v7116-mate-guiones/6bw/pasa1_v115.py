"""pasa1_v115.py · la misma clase de ₡1 ya pasaba en la v7.115: dos filas de noviembre que vencen el 5 y el 10, con ₡0.30 cada una."""
import asyncio, h
V, P_, E = h.deuda, h.pago, h.estado
e = E([V('v','Visa',0,20000,5), V('p','Préstamo',0,50000,10,type='loan')],
      [P_('a1','v','2026-11-03',100000.30), P_('a2','p','2026-11-04',50000.30)], fund=300000)
async def main():
    async with h.Apps({'v116': h.APP116, 'v115': h.APP115}) as A:
        for nm in ('v116','v115'):
            q = (await A.medir(nm, e, '2026-11-05'))['q']
            print(nm, 'dA', q['dA'], 'dB', q['dB'], 'Queda1', q['q1p'], 'Queda2', q['q2p'], 'Pasá', q['move'])
asyncio.run(main())
