# Mira por dentro un caso del barrido donde la fecha quieta se movió al anotar el monto exacto de la fila.
import asyncio, json, os, sys
PRUEBAS = os.environ['PRUEBAS']
sys.path.insert(0, os.path.join(PRUEBAS, 'v765')); sys.path.insert(0, os.path.join(PRUEBAS, 'v764')); sys.path.insert(0, os.path.join(PRUEBAS, 'lista6l'))
from _v765 import deuda, estado  # noqa
from _v764 import hacer_nueva, CHROME  # noqa
from playwright.async_api import async_playwright  # noqa
CASO = json.loads(sys.argv[2]); PAGADA = sys.argv[3]
JS = r"""([id])=>{const ym=localISO().slice(0,7);const mira=()=>{const mp=monthPayments(),P=plan(),e=planEndQ(S.debts,S.budget,S.method,P,mp),g=goneSum(S.debts,S.budget),E=f5Base(S.debts,S.budget,S.method,g),F=monthEnd(S.debts,S.budget,S.method,undefined,E,g);
  return {filas:mp.map(x=>({id:x.d.id,amount:x.amount,paid:!!x.paid,clears:!!x.clears,part:x.part})),E:E.map(d=>[d.id,d.balance,d.xc]),F:F?{bal:F.bal,int:F.int,fee:F.fee}:null,q:e.q,m:e.m,payoff:e.q?e.R.payoff:null,saldos:S.debts.map(d=>[d.id,d.balance])}};
 const a=mira();const x=monthPayments().find(r=>r.d.id===id),d=S.debts.find(z=>z.id===id),T=Math.round(x.amount),ins=d.type==='loan'?insLeft(d,ym):0,pi=payInt(d,T,ins,ym);
 const pr=T-pi.field-ins,k=Math.min(pr,d.balance);S.payments.push({id:'zz9',debt:id,date:localISO(),total:T,interest:cents(pi.field+pr-k),ins});d.balance=cents(Math.max(0,d.balance-k));
 const b=mira();return {antes:a,pago:{T,ins,interes:pi.field,est:pi.est,pend:pi.pend,principal:k},despues:b}}"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        ds = [deuda(i, 'Deuda ' + i, t, bal, mn, 5, apr=apr, ins=ins) for (i, t, bal, apr, mn, ins) in CASO['debts']]
        pagos = [{'id': 'p%d' % j, 'debt': q[0], 'date': ('2026-10-01' if q[0] == 'zz' else '2026-10-02'), 'total': q[1], 'interest': q[2], 'ins': q[3], **({'all': 1} if q[4] else {}), **({'name': 'Vieja'} if q[0] == 'zz' else {})} for j, q in enumerate(CASO['pagos'])]
        e = estado(ds, pagos, budget=CASO['budget'], method=CASO['method'], fund={'balance': 0, 'monthly': 0})
        ctx, pg, errs = await nueva(390, 844, est=e)
        print(json.dumps(await pg.evaluate(JS, [PAGADA]), indent=0)[:6000]); print(errs)
        await ctx.close(); await b.close()
asyncio.run(main())
