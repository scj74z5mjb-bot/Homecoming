# casos_p0.py · la versión 5cb675c4 (p0 = lo pagado a «Faltan de anotar» cuando se anotó la primera deuda propia; L = o0 − p0).
# Lo que pidió el coordinador, por la pantalla o con las funciones de la app (merge3/applyShared, como el respaldo), en vieja, A2 (98e321b6), nueva (5cb675c4) y el arreglo f6:
# K1 el ejemplo del spec: bienvenida ₡850,000/₡60,000, «Ya pagué» ₡60,000, anotás Visa ₡300,000 y Carro ₡500,000 desde Deudas (plan sin armar). Spec: ₡4,167 y ₡311.
# K2 Deshacer ese pago (es anterior a la captura). Lo correcto (como si no lo hubieras hecho): ₡50,000 y 60,000 × 50,000 ÷ 850,000 = ₡3,529.
# K3 después de K1, el mes que viene, plan sin armar: pagás la fila de «Faltan de anotar». ¿Su pago se queda y las filas suman el pago del mes?
# K5 onbGone/onbBack con p0: bienvenida ₡100,000/₡20,000; pagás ₡10,000; anotás Préstamo ₡5,000 (captura, p0 = ₡10,000); pagás ₡10,000 más;
#    anotás Tarjeta ₡300,000 (se va); corregís la Tarjeta a ₡30,000 (vuelve). Spec: falta 100,000 − 20,000 − 35,000 = ₡45,000; pago 20,000 × (90,000 − 35,000) ÷ 90,000 = ₡12,222.
# K6 dos teléfonos: B le paga ₡60,000 (todavía sin deudas propias); A, sin ver ese pago, anota Visa y Carro (captura p0 = 0); se juntan.
#    Con un solo teléfono (K1) da ₡311. K6b: lo mismo, pero A ya tenía o0 sin p0 (lo capturó una versión anterior).
import asyncio, json, sys
from h import *

ADD = """async([nm,bal,mn,due])=>{tab='debts';render(true);await new Promise(r=>setTimeout(r,300));const b=[...document.querySelectorAll('#view [data-action=edit]')].find(e=>!e.dataset.id);if(!b)return 'sin botón';b.click();await new Promise(r=>setTimeout(r,300));
  const f=(i,v)=>{const e=document.getElementById(i);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));};f('dName',nm);f('dBal',String(bal));f('dApr','30');f('dMin',String(mn));f('dDue',String(due));
  document.querySelector('#sheet [data-action=debt-save]').click();await new Promise(r=>setTimeout(r,500));return 'ok'}"""
UNDO = """async()=>{const b=document.createElement('button');b.dataset.action='undo-pay';document.getElementById('view').appendChild(b);b.click();
  await new Promise(r=>setTimeout(r,150));const y=document.getElementById('confirmYes');if(y)y.click();await new Promise(r=>setTimeout(r,400));return S.payments.length}"""
SUMA = "()=>{const r=monthPayments();return [r.reduce((a,x)=>a+(x.paid?x.paidTotal:x.amount+(x.part||0)),0),S.budget]}"
ONBP = "()=>S.debts.filter(isOnbDebt).map(d=>({balance:d.balance,min:d.min,o0:d.o0,m0:d.m0,p0:d.p0}))"
CLOSE = "()=>{try{closeSheet(true)}catch(e){};render(true)}"

def bienv(bal, mn):
    return deuda('onb1', 'Todas mis deudas', 'loan', bal, mn, 15, apr=20, onb=True, aprAssumed=True)

async def corre(cual):
    R = {}
    async def fn(new):
        # K1 + K2
        s = new(); await s.open(estado([bienv(850000, 60000)], budget=60000, planDone=False, essentials=300000))
        await s.ev(PAGAR, ['onb1', 60000]); await s.ev(CLOSE)
        await s.ev(ADD, ['Visa', 300000, 35000, 20]); await s.ev(ADD, ['Carro', 500000, 40000, 25])
        r = {'K1': await s.ev(ONBP), 'K1_suma': await s.ev(SUMA)}
        await s.ev(UNDO); r['K2_deshacer'] = await s.ev(ONBP); r['K2_suma'] = await s.ev(SUMA); r['K2_pagos'] = await s.ev("()=>S.payments.length")
        await s.pg.reload(); await s.pg.wait_for_timeout(500); r['K2_tras_recargar'] = await s.ev(ONBP)
        r['errs'] = list(s.errs); R['K1_K2'] = r; await s.close()
        # K3
        s = new(); await s.open(estado([bienv(850000, 60000)], budget=60000, planDone=False, essentials=300000))
        await s.ev(PAGAR, ['onb1', 60000]); await s.ev(CLOSE)
        await s.ev(ADD, ['Visa', 300000, 35000, 20]); await s.ev(ADD, ['Carro', 500000, 40000, 25])
        await s.pg.clock.set_fixed_time(reloj('2026-12-11')); await s.pg.reload(); await s.pg.wait_for_timeout(600)
        f0 = await s.ev(FILAS); o0 = await s.ev(ONBP); x = [q for q in f0 if q[0] == 'onb1']
        if x and not x[0][6] and x[0][2] > 0: await s.ev(PAGAR, ['onb1', x[0][2]]); await s.ev(CLOSE)
        R['K3_mes_siguiente'] = {'antes': o0, 'filas_antes': f0, 'despues': await s.ev(ONBP), 'filas_despues': await s.ev(FILAS), 'suma': await s.ev(SUMA), 'errs': list(s.errs)}
        await s.close()
        # K5
        s = new(); await s.open(estado([bienv(100000, 20000)], budget=20000, planDone=False, essentials=300000))
        await s.ev(PAGAR, ['onb1', 10000]); await s.ev(CLOSE)
        # el pago trae intereses del mes; para que la cuenta sea redonda se anota todo a capital, como en q08
        await s.ev("()=>{const p=S.payments[S.payments.length-1];p.interest=0;save(true);dropOnb();render(true)}")
        await s.ev(ADD, ['Préstamo', 5000, 1000, 10])
        k = {'tras_prestamo': await s.ev(ONBP)}
        await s.ev(PAGAR, ['onb1', 10000]); await s.ev(CLOSE)
        await s.ev("()=>{const p=S.payments[S.payments.length-1];p.interest=0;save(true);dropOnb();render(true)}")
        k['tras_2do_pago'] = await s.ev(ONBP)
        await s.ev(ADD, ['Tarjeta', 300000, 15000, 20])
        k['se_fue'] = await s.ev(ONBP); k['onbGone'] = await s.ev("()=>S.onbGone?{o0:S.onbGone.o0,m0:S.onbGone.m0,p0:S.onbGone.p0}:null")
        tid = await s.ev("()=>S.debts.find(d=>d.name==='Tarjeta').id")
        await s.ev(f"()=>{{shDebt('{tid}')}}"); await s.pg.wait_for_timeout(300)
        await s.pg.fill('#dBal', '30000'); await s.pg.wait_for_timeout(100)
        await s.pg.click('#sheet [data-action=debt-save]'); await s.pg.wait_for_timeout(600)
        k['aviso'] = await s.ev("()=>{const t=document.getElementById('toast');return t?t.innerText:''}")
        k['vuelve'] = await s.ev(ONBP); k['suma'] = await s.ev(SUMA); k['errs'] = list(s.errs); R['K5_dedo'] = k; await s.close()
        # K6 / K6b
        for nombre, o0_previo in [('K6_dos_telefonos', False), ('K6b_A_con_o0_viejo', True)]:
            s = new(); await s.open(estado([bienv(850000, 60000)], budget=60000, planDone=False, essentials=300000))
            b = await s.ev("()=>JSON.parse(JSON.stringify(shared()))")
            rB = await s.ev("""()=>{const keep=S;try{S=JSON.parse(JSON.stringify(keep));S.payments.push({id:'pb1',debt:'onb1',date:'2026-11-05',total:60000,interest:14167,ins:0,pre:1});
                const o=S.debts.find(isOnbDebt);o.balance=cents(o.balance-45833);dropOnb();return JSON.parse(JSON.stringify(shared()))}finally{S=keep}}""")
            lA = await s.ev("""(viejo)=>{const keep=S;try{S=JSON.parse(JSON.stringify(keep));if(viejo){const o=S.debts.find(isOnbDebt);o.o0=850000;o.m0=60000;}
                for(const nd of [{id:'v',onb:false,name:'Visa',type:'card',balance:300000,apr:30,min:35000,due:20,ins:0,b0:300000},{id:'c',onb:false,name:'Carro',type:'loan',balance:500000,apr:20,min:40000,due:25,ins:0,b0:500000}]){const nb=budgetAfterAdd(nd);S.debts.push(nd);dropOnb();if(nb>S.budget)S.budget=nb;}
                return JSON.parse(JSON.stringify(shared()))}finally{S=keep}}""", o0_previo)
            m = await s.ev("([b,l,r])=>{const M=merge3(b,l,r);applyShared(M);dropOnb();save(true);render(true);return 1}", [b, lA, rB])
            R[nombre] = {'A_antes': [d for d in lA['debts'] if d.get('onb')], 'B_antes': [d for d in rB['debts'] if d.get('onb')], 'juntos': await s.ev(ONBP),
                         'suma': await s.ev(SUMA), 'pagos': await s.ev("()=>S.payments.map(p=>[p.debt,p.total,p.pre||0])"), 'errs': list(s.errs)}
            await s.close()
    await con_navegador(fn, cual)
    return R

out = {c.split('/')[-1]: asyncio.run(corre(c)) for c in (sys.argv[1:] or ['vieja', 'A2', 'nueva'])}
print(json.dumps(out, ensure_ascii=False, indent=1))
