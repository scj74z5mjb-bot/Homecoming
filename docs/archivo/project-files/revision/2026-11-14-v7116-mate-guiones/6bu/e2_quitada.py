"""E2 · 6bu.9 con una deuda quitada que tuvo un pago este mes (8d.1) y con un pago normal este mes en Armá tu plan.
Caso Q (bAmt): solo queda «Préstamo Verde» ₡100,000 al 24% (cuota ₡10,000); se pagaron ₡50,000 el 3 nov a «Tarjeta Vieja», que se quitó.
  S.budget ₡60,000. En «Cuánto pago al mes» se escribe ₡5,000,000 de más y se guarda.
Caso W (Armá tu plan): el ejemplo de dos deudas de 6bu.9, con un pago normal de ₡20,000 a la Tarjeta Roja el 3 nov (₡12,000 de intereses).
  Paso 2: ₡5,000,000 de más. Se termina el plan.
Por cada app (v7.116 y v7.115): S.budget, avisos, «Terminás» (planEndQ como Tu plan), las filas de «Cuánto va a cada deuda» y si
simulate(base, S.budget, {firstLess}) termina en el mes 1.
"""
import asyncio, json, sys
sys.path.insert(0, '<revisor>/v116/tree/pruebas/v7116')
import _c116 as C  # noqa
import _campos as K  # noqa
from playwright.async_api import async_playwright

R = '<revisor>/v116/'
APPS = {'v116': R + 'tree/app', 'v115': R + 'v115/app'}

LEE = r"""()=>{const mp=monthPayments();const e=planEndQ(S.debts,S.budget,S.method,plan(),mp);const g=goneSum(S.debts,S.budget);
  const B=monthBase(S.debts),sim=simulate(B,S.budget,S.method,{int1:recInt(S.debts)}).months,simG=simulate(B,S.budget,S.method,{int1:recInt(S.debts),firstLess:g}).months;
  return {budget:S.budget,mins:mins(),termina:monthsLabel(e.m,e.sh),m:e.m,sh:e.sh,goneSum:g,sim_sin_firstLess:sim,sim_con_firstLess:simG,
    filas:mp.map(x=>({n:x.d.name,amount:x.amount,part:x.part,paid:!!x.paid,clears:!!x.clears})),suma_filas:mp.reduce((a,x)=>a+(x.amount||0)+(x.part||0),0)};}"""


def caso_q():
    return C.estado([C.deuda('b', 'Préstamo Verde', 'loan', 100000, 10000, 20, apr=24)],
                    [C.pago('p1', 'gone1', '2026-11-03', 50000, interest=0, name='Tarjeta Vieja')], budget=60000, salary=1500000, planDone=True)


def caso_w():
    return C.estado([C.deuda('a', 'Tarjeta Roja', 'card', 392000, 20000, 5, apr=36),
                     C.deuda('b', 'Préstamo del banco', 'loan', 720000, 36000, 20, apr=24, ins=5000)],
                    [C.pago('p1', 'a', '2026-11-03', 20000, interest=12000)], budget=100000, salary=1500000, planDone=True)


async def q(b, app):
    ctx, pg, errs = await C.abrir(b, caso_q(), carpeta=app)
    antes = await pg.evaluate(LEE)
    await K.ev(pg, "()=>{closeSheet(true);shBudget()}", 500)
    await pg.fill('#bAmt', '5,000,000')
    t0 = await C.ahora(pg)
    await K.clic(pg, '#sheet [data-action=budget-save]', 700)
    av = await C.toasts(pg, t0)
    desp = await pg.evaluate(LEE)
    await C.ir(pg, 'debts')
    txt = C.norm(await pg.evaluate("()=>document.getElementById('view').innerText"))
    i = txt.find('Termin')
    await ctx.close()
    return {'antes': antes, 'toasts': av, 'despues': desp, 'deudas_terminas': txt[max(0, i - 60):i + 80], 'errores': errs[:3]}


async def w(b, app):
    ctx, pg, errs = await C.abrir(b, caso_w(), carpeta=app)
    await K.wiz_al(pg, 2)
    await pg.fill('#wBudget', '5,000,000'); await C.esperar(pg, 250)
    res = C.norm(await pg.evaluate("()=>{const r=document.getElementById('wBudgetR');return r?r.innerText:''}"))
    await K.clic(pg, '.wiz [data-action=wiz-next]', 450)
    for _ in range(6):
        st = await pg.evaluate("()=>wiz&&wiz.step")
        if st is None or st == 5:
            break
        if st == 4 and await pg.locator('.wiz [data-action=wiz-choose]').count():
            await pg.locator('.wiz [data-action=wiz-choose]').first.click(); await C.esperar(pg, 400); continue
        await K.clic(pg, '.wiz [data-action=wiz-next]', 450)
    p5 = C.norm(await pg.evaluate("()=>document.querySelector('.wiz')?document.querySelector('.wiz').innerText:''"))
    wz = await pg.evaluate("()=>({more:wiz.more,mins:wizMins(),simW:simulate(wizAll(),wizMins()+wiz.more,wiz.method||S.method).months})")
    await K.clic(pg, '.wiz [data-action=wiz-finish]', 900)
    desp = await pg.evaluate(LEE)
    await ctx.close()
    i = p5.find('Termin')
    return {'wBudgetR': res, 'paso5_terminas': p5[max(0, i - 40):i + 60], 'wiz': wz, 'despues': desp, 'errores': errs[:3]}


async def main():
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        for k, app in APPS.items():
            out[k] = {'Q_bAmt_quitada': await q(b, app), 'W_wiz_pago_este_mes': await w(b, app)}
        await b.close()
    print(json.dumps(out, ensure_ascii=False, indent=1))


asyncio.run(main())
