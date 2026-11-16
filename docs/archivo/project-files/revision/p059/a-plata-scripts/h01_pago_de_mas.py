"""H01 · «Ya pagué» de más a una deuda: «Tu mes» dice «Por pagar» un monto distinto del que pide «Pagos de este mes»."""
import asyncio, json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _h import *

RELOJ_ = '2026-11-10T10:00:00-06:00'
async def main(nueva):
    out = {}
    for nombre, totalA in [('A pagada justa', None), ('A pagada de más 25k', 25000), ('A pagada de más 40k', 40000)]:
        dA = deuda('a', 'Tarjeta A', 'card', 200000, 10000, 5, apr=30)
        dB = deuda('b', 'Tarjeta B', 'card', 500000, 20000, 20, apr=30)
        e = estado([dA, dB], salary=1000000, essentials=400000, payday=30, budget=30000, fund={'balance': 0, 'monthly': 0})
        ctx, pg, errs = await nueva(est=e, reloj=RELOJ_)
        mp = await pg.evaluate("()=>monthPayments().map(x=>({n:x.d.name,amount:x.amount,plan:x.plan}))")
        planA = [x for x in mp if x['n'] == 'Tarjeta A'][0]['plan']
        tot = totalA if totalA else planA
        # «Ya pagué» con clics: el botón de la deuda A en Hoy
        await pg.evaluate("([t])=>{shPay('a',t)}", [tot]); await esperar(pg, 200)
        await pg.fill('#pTotal', str(tot)); await esperar(pg, 100)
        await pg.click('[data-action=pay-confirm]'); await esperar(pg, 900)
        await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}}")
        o = await leer_todo(pg)
        await pg.evaluate("()=>{tab='debts';render(true)}"); await esperar(pg, 200)
        deudas = await pg.evaluate("()=>{const e=document.getElementById('splitCard');return e?e.innerText.replace(/\\s+/g,' ').trim():null}")
        out[nombre] = {'pagado_A': tot, 'plan': mp, 'tu_mes_filas': o['filas'], 'tu_mes_total': o['tot'], 'hoy': o['hoy_until'],
                       'pagos_de_este_mes': o['hoja_mes'], 'deudas_cuanto_va': deudas, 'monthParts': {k: o['js']['p'][k] for k in ('debt', 'sumP', 'pm', 'plan')}, 'errores': errs}
        await ctx.close()
    for k,v in out.items():
        print('==', k, '| pagado A', v['pagado_A'])
        print('  Tu mes:', [(f['n'], f['a']) for f in v['tu_mes_filas'] if 'deudas' in f['n']], '| total', v['tu_mes_total']['a'], '| Hoy', v['hoy'])
        print('  Pagos de este mes:', v['pagos_de_este_mes'])
        print('  Deudas › Cuánto va a cada deuda:', v['deudas_cuanto_va'])
        print('  monthParts:', v['monthParts'], 'errores', v['errores'])
asyncio.run(con_nav(main))
