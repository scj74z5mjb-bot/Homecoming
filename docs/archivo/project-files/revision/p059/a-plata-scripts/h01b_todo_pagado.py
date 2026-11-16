"""H01b · las dos pagadas, una de más: Hoy dice el total pagado y «Tu mes» dice otro."""
import asyncio, json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _h import *
RELOJ_ = '2026-11-10T10:00:00-06:00'
async def pagar(pg, did, tot):
    await pg.evaluate("([d,t])=>{shPay(d,t)}", [did, tot]); await esperar(pg, 200)
    await pg.fill('#pTotal', str(tot)); await esperar(pg, 100)
    await pg.click('[data-action=pay-confirm]'); await esperar(pg, 900)
    await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}}")
async def main(nueva):
    dA = deuda('a', 'Tarjeta A', 'card', 200000, 10000, 5, apr=30)
    dB = deuda('b', 'Tarjeta B', 'card', 500000, 20000, 20, apr=30)
    e = estado([dA, dB], salary=1000000, essentials=400000, payday=30, budget=30000, fund={'balance': 0, 'monthly': 0})
    ctx, pg, errs = await nueva(est=e, reloj=RELOJ_)
    await pagar(pg, 'a', 40000); await pagar(pg, 'b', 20000)
    o = await leer_todo(pg)
    await pg.evaluate("()=>{tab='today';render(true)}"); await esperar(pg, 200)
    foco = await pg.evaluate("()=>{const e=document.querySelector('.focus-card');return e?e.innerText.replace(/\\s+/g,' ').trim():null}")
    print('Hoy, tarjeta del pago:', foco)
    print('Hoy, Hasta tu día de pago:', o['hoy_until'])
    print('Tu mes:', [(f['n'], f['a']) for f in o['filas']], '| total', o['tot'])
    print('Pagos de este mes:', o['hoja_mes'])
    print('errores', errs)
    await ctx.close()
asyncio.run(con_nav(main))
