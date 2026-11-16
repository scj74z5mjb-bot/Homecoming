import asyncio, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import *
ALT="""()=>{const P=plan(),mp=monthPayments(),Q=planEndQ(S.debts,S.budget,S.method,P,mp);if(!Q.q)return null;let I=0,M=0,nv=0;
 Q.E.forEach(d=>{if(!(d.balance>.005))return;const x={...d,xc:0},r=simulate([x],dueMin(x),S.method);if(!r.ok){nv++;return;}I=cents(I+r.interest);M=Math.max(M,r.months);});
 return {A:Math.round(Q.R.interest),B_ii:Math.round(I),save_ii:Math.round(I)-Math.round(Q.R.interest),mB_ii:M,never:nv,V:minVsPlan()};}"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        ctx, pg, errs = await abrir(b)
        await pg.evaluate("()=>{const s=sample();__set({debts:s.debts,payments:s.payments,budget:s.budget,method:s.method})}")
        print('sin pagos', await pg.evaluate(ALT))
        for did in ('d1','d2','d3'):
            await pg.evaluate("(id)=>{const x=__part(id);__pay(id,x.amount,'2026-11-03','reg')}",did)
            print('pagó',did, await pg.evaluate(ALT))
        await pg.evaluate("()=>__pay('d1',100000,'2026-11-04','extra')")
        print('extra 100k', await pg.evaluate(ALT))
        await b.close()
asyncio.run(main())
