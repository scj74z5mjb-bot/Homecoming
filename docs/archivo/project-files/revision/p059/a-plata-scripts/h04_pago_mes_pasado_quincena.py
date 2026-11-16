"""H04 (dudoso) · sin deudas con saldo, un pago del 31 oct (dentro del período, día de pago 30) cae en la cajita «Del 16 a fin de mes» de noviembre."""
import asyncio, json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _h import *
async def main(nueva):
    dA = deuda('a', 'Tarjeta A', 'card', 0, 10000, 5, apr=30)
    e = estado([dA], [pago('p1', 'a', '2026-10-31', 300000)], salary=1000000, essentials=400000, payday=30, budget=10000, fund={'balance': 0, 'monthly': 0})
    e['pro'] = {'on': False, 'g': [], 'q': {'on': True, 'a': 500000}}
    ctx, pg, errs = await nueva(est=e, reloj='2026-11-02T10:00:00-06:00')
    o = await leer_todo(pg)
    print('Tu mes:', [(f['n'], f['a']) for f in o['filas']], o['tot'])
    print('Quincena cajitas:', o['q1'], o['q2'], '| frase:', o['frase'])
    print('Hoja de la quincena:', o['hoja_q'])
    print('Pagos de este mes (calendario):', o['hoja_mes'], '| monthPayments', o['js']['mp'])
    print('dA/dB:', o['js']['q']['dA'], o['js']['q']['dB'], 'errores', errs)
    await ctx.close()
asyncio.run(con_nav(main))
