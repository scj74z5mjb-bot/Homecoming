# Caso del revisor: 3a B, día 15. ¿C (P1 sin lo de atrás) y D (P1 completo) dan distinto cuando la deuda que quedó atrás es la pequeña?
import os, json, asyncio
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath(os.environ['APP_HTML']); CHROME=os.environ.get('CHROME')
SETUP="""([debts,budget,method,payday])=>{S.lang='es';S.cur='₡';S.onboarded=true;S.toured=true;S.planDone=true;S.demo=undefined;S.debts=debts.map(d=>({...d}));
  S.budget=budget;S.method=method;S.payday=payday;S.salary=650000;S.essentials=300000;S.fund={balance:0,monthly:0};S.yearly=[];S.payments=[];S.aguinaldo=0;save(true);return true;}"""
ROWS="()=>monthPayments().map(x=>[x.d.name,x.amount,!!x.paid])"
P1PAR="""(atras)=>{const ym=localISO().slice(0,7),mp=monthPayments(),F1=monthBase(S.debts),row={};mp.forEach(x=>{if(!x.d.gone)row[x.d.id]=x;});
  const bal=S.debts.map((d,i)=>{const regs=monthRegular(d,ym),rec=cents(regs.reduce((t,p)=>t+(+p.interest||0),0)),x=row[d.id];if(atras.includes(d.name)||(x&&x.paid))return d.balance;
    const pi=d.balance>.005||F1[i].balance>.005?Math.max(0,cents(Math.max(F1[i].balance,0)*d.apr/1200)-rec):0;if(!x)return cents(d.balance+pi);
    const a=x.amount,pf=insLeft(d,ym);return x.clears?0:cents(Math.max(0,d.balance-(a-pi-pf)));});
  const ds=S.debts.map((d,i)=>({...d,balance:bal[i],xc:0})),sp=monthSplit(ds,S.budget,S.method);return S.debts.map((d,i)=>[d.name,sp.amount[i]]).filter(x=>x[1]>0);}"""
PAY="""([name,amount])=>{const d=S.debts.find(x=>x.name===name);shPay(d.id,amount);payConfirm(d.id);const p=S.payments[S.payments.length-1];return [p.date,p.total,p.interest,d.balance];}"""
async def main():
    debts=[{'id':'t1','name':'Tienda','type':'card','balance':50000,'apr':24,'min':10000,'due':10,'ins':0},
           {'id':'p1','name':'Préstamo','type':'loan','balance':800000,'apr':24,'min':35000,'due':20,'ins':0}]
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME); ctx=await b.new_context(locale='es-CR',timezone_id='America/Costa_Rica'); pg=await ctx.new_page(); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.clock.set_fixed_time('2026-10-15T10:00:00-06:00'); await pg.goto(APP); await pg.wait_for_timeout(300)
        await pg.evaluate(SETUP,[debts,80000,'snowball',15])
        out={'15_oct_filas_octubre':await pg.evaluate(ROWS),
             'C_P1_sin_lo_de_atras_Tienda':await pg.evaluate(P1PAR,['Tienda']),
             'D_P1_completo':await pg.evaluate(P1PAR,[])}
        # el 20 de octubre anota el Préstamo (la fila de la tarjeta); la Tienda (atrás) nunca
        await pg.clock.set_fixed_time('2026-10-20T10:00:00-06:00'); await pg.wait_for_timeout(50)
        amt=next(r[1] for r in out['15_oct_filas_octubre'] if r[0]=='Préstamo')
        out['prestamo_oct_el_20']=await pg.evaluate(PAY,['Préstamo',amt]); await pg.wait_for_timeout(300)
        await pg.clock.set_fixed_time('2026-11-01T10:00:00-06:00'); await pg.wait_for_timeout(50)
        out['1_nov_sin_anotar_la_Tienda']=await pg.evaluate(ROWS)
        out['errores']=errs
        print(json.dumps(out,ensure_ascii=False,indent=1)); await b.close()
asyncio.run(main())
