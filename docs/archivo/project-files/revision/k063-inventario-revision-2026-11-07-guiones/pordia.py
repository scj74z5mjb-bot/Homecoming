"""Los 4 escenarios de t66-dia que fallan con la v7.111: lo que dicen v7.107, v7.110 y v7.111 con el mismo estado y el mismo reloj.
Uso: python pordia.py"""
import asyncio, json, os, sys
SP = '<trabajo>'
sys.path.insert(0, SP + '/k33/g')
sys.path.insert(0, SP + '/k35/v112/pruebas/v766')
os.chdir(SP + '/k35/v112/pruebas/v766')
import importlib.util
spec = importlib.util.spec_from_file_location('t66dia', SP + '/k35/v112/pruebas/v766/t66-dia.py'); T = importlib.util.module_from_spec(spec); spec.loader.exec_module(T)
from playwright.async_api import async_playwright
from base import abrir, cargar, servir, CH

QUE = ['r246', 'r261', 'r321', 'r348']
VERS = {'v7.107': SP + '/k35/v107/app', 'v7.110': SP + '/k35/v110d', 'v7.111': SP + '/k35/v112/app'}
JS = r"""()=>{const p=monthParts(),mp=monthPayments();return {left:leftNow(),day:typeof dayAmount==='function'?dayAmount():null,inc:p.inc,ess:p.ess,debt:p.debt,fund:p.fund,yr:p.yr,
 pm:p.pm,live:p.live,mp:mp.map(x=>({n:x.d.name,amount:x.amount,paid:x.paid,paidTotal:x.paidTotal,part:x.part})),pays:S.payments.map(q=>[q.date,q.total]),
 debts:S.debts.map(d=>[d.name,d.balance,d.min]),budget:S.budget,payday:S.payday}}"""


async def main():
    esc = {n: (e, h) for n, e, h in T.al_azar(400) if n in QUE}
    out = {}
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CH)
        for v, d in VERS.items():
            url = servir(d)
            for n, (e, hoy) in esc.items():
                ctx, pg, errs = await abrir(br, url, hoy=hoy)
                await cargar(pg, e, hoy)
                out.setdefault(n, {})[v] = await pg.evaluate(JS)
                await ctx.close()
        await br.close()
    for n in QUE:
        e, hoy = esc[n]
        mod = T.esperado(e, T.fecha(hoy)) if hasattr(T, 'esperado') else None
        print('==', n, 'hoy', hoy, 'payday', e['payday'], 'budget', e['budget'], 'salario', e['salary'], 'básico', e['essentials'], 'pagos', [(q['date'], q['total']) for q in e['payments']], 'deudas', [(d['name'], d['balance'], d['min']) for d in e['debts']])
        for v in VERS:
            o = out[n][v]
            print(f"   {v}: left {o['left']:.2f} día {o['day']} | inc {o['inc']} ess {o['ess']} debt {o['debt']} fund {o['fund']} yr {o['yr']} pm {o.get('pm')} live {o.get('live')} | mp {json.dumps(o['mp'], ensure_ascii=False)[:300]}")
    json.dump(out, open(SP + '/k35/pordia.json', 'w'), ensure_ascii=False, indent=1)

asyncio.run(main())
