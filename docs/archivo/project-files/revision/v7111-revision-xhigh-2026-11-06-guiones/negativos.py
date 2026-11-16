"""Revisión v7.111 · los estados de tarjeta.py con ahorro < 0 (tu plan paga más intereses que solo el mínimo): el detalle de minVsPlan paso a paso.
Corre en la versión que se le diga (V111 o V110 por variable). Uso: python negativos.py ESTADOS.json SALIDA.json [110]"""
import asyncio, json, sys
from playwright.async_api import async_playwright
from base import *

DET = r"""()=>{const ds=S.debts,P=plan(),mp=monthPayments(),Q=planEndQ(ds,S.budget,S.method,P,mp),R=Q.R,E=Q.q?Q.E:ds,F=Q.q&&Q.F&&Q.F.ii?Q.F:null;
 const o={P:{ok:P.ok,months:P.months,interest:P.interest},Q:{q:Q.q,m:Q.m,sh:Q.sh,R:R?{ok:R.ok,months:R.months,interest:R.interest,payoff:R.payoff}:null,F:F?{ii:F.ii,int:F.int,bal:F.bal}:null},
   E:E.map(d=>({id:d.id,bal:d.balance,min:d.min,ins:d.ins,apr:d.apr,dueMin:dueMin(d)})),mp:mp.map(x=>({id:x.d.id,paid:!!x.paid,amount:x.amount,plan:x.plan,part:x.part||0})),deb:[]};
 E.forEach((d,i)=>{const x={...d,xc:0};let r,b1=null,b2=null,m1=null;
  if(F){m1=cents(F.ii[i]||0);if(!(x.balance>.005)){o.deb.push({id:d.id,m1,sin:1});return;}b1=cents(x.balance+m1);b2=cents(b1-Math.min(b1,Math.max(0,x.min-(x.ins||0))));
   r=simulate([x],dueMin(x),S.method,{soloMin:1,first:{bal:[b2],int:m1,fee:0,hit:[]}});}
  else{if(!(x.balance>.005))return;r=simulate([x],dueMin(x),S.method,{soloMin:1});}
  o.deb.push({id:d.id,m1,b1,b2,ok:r.ok,months:r.months,interest:r.interest});});
 o.V=minVsPlan();return o;}"""


async def main():
    E = json.load(open(sys.argv[1])); outp = sys.argv[2]
    url = servir(V110 if len(sys.argv) > 3 and sys.argv[3] == '110' else V111)
    sel = [o for o in E if o['fn']['V'] and not o['fn']['V']['never'] and o['fn']['V']['save'] < 0]
    res = []
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CH)
        ctx, pg, errs = await abrir(br, url)
        for o in sel:
            await cargar(pg, o['S'], o['hoy'])
            d = await pg.evaluate(DET)
            d['k'], d['hoy'] = o['k'], o['hoy']
            res.append(d)
        await ctx.close(); await br.close()
    json.dump(res, open(outp, 'w'), ensure_ascii=False, indent=1)
    for d in res:
        print('==', d['k'], d['hoy'], 'V', d['V'])
        print('   P', d['P'], '| Q.m', d['Q']['m'], 'sh', d['Q']['sh'], 'R', {k: d['Q']['R'][k] for k in ('months', 'interest')} if d['Q']['R'] else None, 'F', d['Q']['F'])
        print('   E', d['E']); print('   mp', d['mp']); print('   solo mín', d['deb'])

if __name__ == '__main__':
    asyncio.run(main())
