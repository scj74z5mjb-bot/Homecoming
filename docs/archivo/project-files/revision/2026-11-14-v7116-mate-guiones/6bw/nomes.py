"""nomes.py · mutante NOMES (w resta los pagos de prev aunque no sean de este mes) en un estado real: Visa (vence el 5) ₡200,000 el 31 oct
(la de octubre) y ₡100,000 el 3 nov (la deja en 0); hoy 5 nov, día de pago 30."""
import asyncio, h, modelo6bw as M
V, P_, E = h.deuda, h.pago, h.estado
e = E([V('v','Visa',0,20000,5)], [P_('a1','v','2026-10-31',200000), P_('a2','v','2026-11-03',100000)])
async def main():
    async with h.Apps({'v116': h.APP116, 'NOMES': h.V + '/wf/6bw/mut/NOMES', 'v115': h.APP115}) as A:
        for nm in ('v116','NOMES','v115'):
            q = (await A.medir(nm, e, '2026-11-05'))['q']
            print(nm, 'dA', q['dA'], 'dB', q['dB'], 'Queda1', q['q1p'], 'Queda2', q['q2p'], 'Pasá', q['move'])
        print('modelo 6bw.3', M.cuenta(e, '2026-11-05'))
asyncio.run(main())
