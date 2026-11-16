"""gone_mut.py · el mutante GONE (w no resta los pagos de prev en la fila de una deuda quitada) contra la app, en un estado con deuda quitada."""
import asyncio, json, h, modelo6bw as M
V, P_, E = h.deuda, h.pago, h.estado
# la deuda «Vieja» (id g) ya no está: le pagaste ₡50,000 el 3 nov y, antes, ₡150,000 el 31 oct como adelanto de noviembre; Préstamo (vence el 20) ₡100,000 el 8 nov
e = E([V('v','Visa',0,20000,5), V('p','Préstamo',0,50000,20,type='loan')],
      [P_('g2','g','2026-11-03',50000,name='Vieja'), P_('g1','g','2026-10-31',150000,mes='2026-11',name='Vieja'), P_('a1','p','2026-11-08',100000)])
async def main():
    async with h.Apps({'v116': h.APP116, 'GONE': h.V + '/wf/6bw/mut/GONE', 'v115': h.APP115}) as A:
        for nm in ('v116','GONE','v115'):
            r = await A.medir(nm, e, '2026-11-10'); q = r['q']
            print(nm, 'dA', q['dA'], 'dB', q['dB'], 'Queda1', q['q1p'], 'Queda2', q['q2p'], 'Pasá', q['move'], 'filas', [(x['id'], x['due'], x['paidTotal']) for x in r['mp']])
        print('modelo 6bw.3', M.cuenta(e, '2026-11-10'))
        print(A.errs)
asyncio.run(main())
