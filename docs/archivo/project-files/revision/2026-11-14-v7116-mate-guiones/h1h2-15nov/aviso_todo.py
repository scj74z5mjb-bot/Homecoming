"""Revisión, 15 nov · 6bu.9: si la app dice «Con ese monto pagás todas tus deudas de una vez» (wz_budget_all), con lo que guarda
el plan de este mes tiene que dejar TODAS las deudas en cero: cada fila de «Cuánto va a cada deuda» con saldo dice «con esto queda
en cero» (clears) y Tu plan dice «este mes». Uso: CASO=W|Wc|Q|Qc python3 aviso_todo.py  (APPS por omisión: v7.116 y v7.115).
W  = Armá tu plan, paso 2, con un pago normal este mes (H1).  Wc = lo mismo sin el pago (control: tiene que pasar).
Q  = «Cuánto pago al mes» con una deuda quitada que tuvo un pago este mes (H2).  Qc = lo mismo sin el pago a la quitada (control)."""
import asyncio, json, os, sys
PR = os.environ['PRUEBAS']; sys.path.insert(0, os.path.join(PR, 'v7116')); sys.argv = sys.argv[:1]
import _c116 as C  # noqa
import _campos as K  # noqa
from playwright.async_api import async_playwright
CASO = os.environ.get('CASO', 'W'); APPS = json.loads(os.environ['APPS'])
LEE = r"""()=>{const mp=monthPayments();const e=planEndQ(S.debts,S.budget,S.method,plan(),mp);
 return {budget:S.budget,termina:monthsLabel(e.m,e.sh),m:e.m,filas:mp.filter(x=>!x.d.gone).map(x=>({n:x.d.name,saldo:x.d.balance,amount:x.amount,clears:!!x.clears,paid:!!x.paid}))};}"""
def estado(c):
    if c in ('W', 'Wc'):
        pagos = [C.pago('p1', 'a', '2026-11-03', 20000, interest=12000)] if c == 'W' else []
        return C.estado([C.deuda('a', 'Tarjeta Roja', 'card', 392000 if c == 'W' else 400000, 20000, 5, apr=36),
                         C.deuda('b', 'Préstamo del banco', 'loan', 720000, 36000, 20, apr=24, ins=5000)], pagos, budget=100000, salary=1500000, planDone=True)
    pagos = [C.pago('p1', 'gone1', '2026-11-03', 50000, interest=0, name='Tarjeta Vieja')] if c == 'Q' else []
    return C.estado([C.deuda('b', 'Préstamo Verde', 'loan', 100000, 10000, 20, apr=24)], pagos, budget=60000, salary=1500000, planDone=True)
async def uno(b, app):
    ctx, pg, errs = await C.abrir(b, estado(CASO), carpeta=app)
    t0 = await C.ahora(pg)
    if CASO.startswith('W'):
        await K.wiz_al(pg, 2); await pg.fill('#wBudget', '5,000,000'); await C.esperar(pg, 250)
        aviso = C.tx('wz_budget_all') in C.norm(await pg.evaluate("()=>{const r=document.getElementById('wBudgetR');return r?r.innerText:''}"))
        await K.clic(pg, '.wiz [data-action=wiz-next]', 450)
        for _ in range(6):
            st = await pg.evaluate("()=>wiz&&wiz.step")
            if st is None or st == 5: break
            if st == 4 and await pg.locator('.wiz [data-action=wiz-choose]').count():
                await pg.locator('.wiz [data-action=wiz-choose]').first.click(); await C.esperar(pg, 400); continue
            await K.clic(pg, '.wiz [data-action=wiz-next]', 450)
        await K.clic(pg, '.wiz [data-action=wiz-finish]', 900)
    else:
        await K.ev(pg, "()=>{closeSheet(true);shBudget()}", 500); await pg.fill('#bAmt', '5,000,000')
        await K.clic(pg, '#sheet [data-action=budget-save]', 700)
        aviso = C.tx('wz_budget_all') in ' '.join(await C.toasts(pg, t0))
    d = await pg.evaluate(LEE); await ctx.close()
    todas = all(f['clears'] or f['paid'] or not (f['saldo'] > .005) for f in d['filas'])
    return dict(aviso=aviso, todas_en_cero_este_mes=todas, ok=(not aviso) or todas, **d, errores=errs[:2])
async def main():
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        for k, app in APPS.items(): out[k] = await uno(b, app)
        await b.close()
    print(json.dumps({'caso': CASO, **out}, ensure_ascii=False))
    assert all(v['ok'] for v in out.values()), 'el aviso dice que pagás todo y el plan de este mes no deja todo en cero'
asyncio.run(main())
