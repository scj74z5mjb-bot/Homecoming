import asyncio, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import *
from casos import D, hoja_int
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        ctx, pg, errs = await abrir(b)
        # J1 · el ejemplo: sin pagos de noviembre; con un pago vacío (solo para que F exista) = «este mes igual» también sin pagos
        await pg.evaluate("()=>{const s=sample();__set({debts:s.debts,payments:s.payments,budget:s.budget,method:s.method})}")
        v0=await pg.evaluate("()=>minVsPlan()")
        v1=await pg.evaluate("()=>{S.payments.push({id:'zz',debt:'zz',date:'2026-11-01',total:0,interest:0,ins:0,extra:true});const v=minVsPlan();S.payments.pop();return v}")
        # pagar la parte de la tarjeta y deshacer
        await pg.evaluate("()=>{const x=__part('d1');__pay('d1',x.amount,'2026-11-03','reg')}")
        v2=await pg.evaluate("()=>minVsPlan()")
        cmp=await pg.evaluate("()=>{const A=simulate(S.debts,S.budget,'avalanche'),Sn=simulate(S.debts,S.budget,'snowball');const m0=S.method;S.method='avalanche';const va=minVsPlan();S.method='snowball';const vs=minVsPlan();S.method=m0;return {cmp_diff:Math.round(Sn.interest-A.interest),sheet_snow:vs.A,sheet_aval:va.A,sheet_diff:vs.A-va.A}}")
        print('J1 sin pagos',v0);print('J1 mismo mes (F forzado)',v1);print('J1 con el pago de la tarjeta',v2);print('CMP',cmp)
        # H1 · Historial «Intereses» contra la hoja del año (céntimos)
        st={'debts':[D('t','Tarjeta','card',300000,20000,36)],'budget':30000,'method':'snowball','payments':[
            {'id':'a1','debt':'t','date':'2026-08-10','total':1000.5,'interest':10.5,'ins':0},{'id':'a2','debt':'t','date':'2026-09-10','total':1000.5,'interest':10.5,'ins':0},
            {'id':'a3','debt':'t','date':'2026-10-10','total':1000.5,'interest':10.5,'ins':0}]}
        await pg.evaluate("(o)=>__set(o)",st)
        row,txt=await hoja_int(pg)
        await pg.evaluate("()=>{save();shPays()}");await pg.wait_for_timeout(300)
        tp=await pg.evaluate("()=>document.getElementById('sheetBody').innerText.replace(/\\s+/g,' ')")
        print('H1 hoja año:',txt[:60],'| historial:',re.findall(r'Intereses[^₡]*₡[\d,]+',tp))
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}")
        # P1 · póliza = cuota, tasa 0: «no termina: los intereses le ganan»
        st={'debts':[D('l','Préstamo','loan',300000,18000,0,18000),D('t','Tarjeta','card',100000,10000,30)],'budget':60000,'method':'snowball','payments':[]}
        await pg.evaluate("(o)=>__set(o)",st);row,txt=await hoja_int(pg);print('P1',await pg.evaluate("()=>minVsPlan()"),'|',txt[txt.find('Lo que te'):][:160])
        # L1 · más de 1200 meses con el mínimo
        st={'debts':[D('t','Tarjeta','card',1000000,30010,36)],'budget':60000,'method':'snowball','payments':[]}
        await pg.evaluate("(o)=>__set(o)",st);row,txt=await hoja_int(pg);print('L1',await pg.evaluate("()=>minVsPlan()"),'|',txt[txt.find('Lo que te'):][:160])
        # C1 · compra a cuotas con un pago que pasa el saldo por ₡0.40 (payCommit lo deja como «intereses»)
        st={'debts':[D('c','Cuotas tele','cuotas',30000,30000),D('t','Tarjeta','card',100000,10000,30)],'budget':60000,'method':'snowball','payments':[]}
        await pg.evaluate("(o)=>__set(o)",st)
        await pg.evaluate("()=>__pay('c',30000.4,'2026-11-02','reg')")
        print('C1 pago guardado',await pg.evaluate("()=>S.payments.slice(-1)"),'yearInt',await pg.evaluate("()=>yearInt().rows"))
        row,txt=await hoja_int(pg);print('C1 hoja',txt[:120])
        # A1 · la deuda de la bienvenida sola (tasa supuesta 20 %) antes de armar el plan
        st={'debts':[{'id':'o','onb':True,'name':'Todas mis deudas','type':'loan','balance':2500000,'apr':20,'aprAssumed':True,'min':150000,'due':15,'ins':0}],'budget':150000,'method':'snowball','payments':[],'planDone':False}
        await pg.evaluate("(o)=>__set(o)",st);row,txt=await hoja_int(pg);print('A1',row,'|',txt[:400])
        print('errs',errs[:3])
        await b.close()
asyncio.run(main())
