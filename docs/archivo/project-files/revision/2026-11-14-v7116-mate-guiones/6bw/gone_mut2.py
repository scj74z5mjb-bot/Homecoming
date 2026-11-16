"""gone_mut2.py · mutante GONE en el orden natural de los pagos: día de pago 10; a la «Vieja» (ya quitada) le adelantaste ₡150,000 el 12 oct
para noviembre; Préstamo (vence el 20) ₡100,000 el 3 nov; hoy 5 nov."""
import asyncio, h, modelo6bw as M
V, P_, E = h.deuda, h.pago, h.estado
e = E([V('v','Visa',0,20000,5), V('p','Préstamo',0,50000,20,type='loan')],
      [P_('g1','g','2026-10-12',150000,mes='2026-11',name='Vieja'), P_('a1','p','2026-11-03',100000)], P=10)
async def main():
    async with h.Apps({'v116': h.APP116, 'GONE': h.V + '/wf/6bw/mut/GONE', 'v115': h.APP115}) as A:
        for nm in ('v116','GONE','v115'):
            r = await A.medir(nm, e, '2026-11-05'); q = r['q']
            print(nm, 'L', r['L'], 'dA', q['dA'], 'dB', q['dB'], 'Queda1', q['q1p'], 'Queda2', q['q2p'], 'Pasá', q['move'], 'filas', [(x['id'], x['due'], x['paidTotal']) for x in r['mp']])
        print('modelo 6bw.3', M.cuenta(e, '2026-11-05'))
asyncio.run(main())
