# bordes.py · punto 5: casos borde de «Faltan de anotar» con A, en la vieja y en la nueva, contra la referencia (ref.py).
# a) se va sola al pagarle todo y Deshacer la trae igual; b) error de dedo (6l Q) con lo que ya le pagaste; c) minFix en la cola y Deshacer;
# d) dos teléfonos: uno le paga, el otro anota una deuda; se juntan (merge3 + applyShared, como syncNow) y después dropOnb (como al abrir).
import asyncio, json, sys
from h import *
import ref

def pago(id, debt, date, total, interest, **k):
    p = {'id': id, 'debt': debt, 'date': date, 'total': total, 'interest': interest, 'ins': 0}; p.update(k); return p
def base(onb_pays=(), onb_bal=50000, carro=500000, **k):
    onb = deuda('onb1', 'Faltan de anotar', 'loan', onb_bal, 3529, 15, apr=20, onb=True, aprAssumed=True, o0=850000, m0=60000); onb.update(k)
    return estado([onb, deuda('v', 'Visa', 'card', 300000, 35000, 20, apr=30, b0=300000), deuda('c', 'Carro', 'loan', carro, 40000, 25, apr=20, b0=carro)], list(onb_pays), budget=78529)
SUMA = "()=>{const r=monthPayments();return [r.reduce((a,x)=>a+(x.paid?x.paidTotal:x.amount+(x.part||0)),0),S.budget]}"
UNDO = """async()=>{const b=document.createElement('button');b.dataset.action='undo-pay';document.getElementById('view').appendChild(b);b.click();
  await new Promise(r=>setTimeout(r,150));document.getElementById('confirmYes').click();await new Promise(r=>setTimeout(r,400));return S.payments.length}"""
def refde(S, f): return ref.ref_onb({'debts': S['debts'], 'payments': S['payments'], 'cur': S.get('cur', '₡')}, f)[0]
SNAP = "()=>JSON.parse(JSON.stringify({debts:S.debts,payments:S.payments,cur:S.cur,onbGone:S.onbGone||null}))"

async def corre(cual):
    F = 'A' if cual == 'nueva' else 'vieja'; R = {}
    async def fn(new):
        # a) le pagás todo lo que le falta: se va; Deshacer la trae con el mismo saldo y pago
        s = new(); await s.open(base())
        o0 = await s.ev(ONB); f0 = await s.ev(FILAS)
        await s.ev(PAGAR, ['onb1', 50833])
        o1 = await s.ev(ONB); f1 = await s.ev(FILAS); suma1 = await s.ev(SUMA)
        await s.ev(UNDO); o2 = await s.ev(ONB); f2 = await s.ev(FILAS)
        R['a_se_va_y_vuelve'] = {'antes': o0, 'pagada': o1, 'filas_pagada': f1, 'suma_pagada': suma1, 'deshacer': o2, 'igual': o0 == o2 and f0 == f2}
        await s.close()
        # b) error de dedo: ya le pagaste ₡20,000 de capital en octubre; anotaste Visa 300,000 y Carro 550,000 (se fue); corregís Carro a 500,000
        g = deuda('onb1', 'Faltan de anotar', 'loan', 0, 3529, 15, apr=20, onb=True, aprAssumed=True, o0=850000, m0=60000)
        st = estado([deuda('v', 'Visa', 'card', 300000, 35000, 20, apr=30, b0=300000), deuda('c', 'Carro', 'loan', 550000, 40000, 25, apr=20, b0=550000)],
                    [pago('p0', 'onb1', '2026-10-05', 20833, 833, name='Faltan de anotar')], budget=78529, onbGone=g)
        s = new(); await s.open(st)
        await s.ev("()=>{shDebt('c')}"); await s.pg.wait_for_timeout(300)
        await s.pg.fill('#dBal', '500000'); await s.pg.wait_for_timeout(100)
        await s.pg.click('#sheet [data-action=debt-save]'); await s.pg.wait_for_timeout(600)
        ob = await s.ev(ONB); toast = await s.ev("()=>{const t=document.getElementById('toast');return t?t.innerText:''}")
        Sx = await s.ev(SNAP)
        R['b_error_de_dedo'] = {'vuelve': ob, 'aviso': toast, 'ref_A': refde(Sx, 'A'), 'ref_vieja': refde(Sx, 'vieja'), 'suma': await s.ev(SUMA)}
        await s.close()
        # c) minFix: pusiste ₡3,000 en su hoja; en la cola (le quedan ₡5,000) pagás la fila; Deshacer
        s = new(); await s.open(base([pago('p0', 'onb1', '2026-10-10', 45833, 833)], onb_bal=5000, minFix=True, min=3000))
        await s.ev("()=>{const o=S.debts.find(isOnbDebt);o.min=3000;o.minFix=true;save();render(true)}")
        c0 = await s.ev(ONB); f0 = await s.ev(FILAS)
        x = [r for r in f0 if r[0] == 'onb1'][0]
        await s.ev(PAGAR, ['onb1', x[2]]); c1 = await s.ev(ONB); f1 = await s.ev(FILAS); suma1 = await s.ev(SUMA)
        await s.ev(UNDO); c2 = await s.ev(ONB)
        R['c_minFix_cola'] = {'antes': c0, 'filas_antes': f0, 'pagada': c1, 'filas_pagada': f1, 'suma_pagada': suma1, 'deshacer': c2}
        await s.close()
        # d) dos teléfonos: base; L le paga su fila; R anota BAC ₡20,000; se juntan
        s = new(); await s.open(base())
        b = await s.ev("()=>JSON.parse(JSON.stringify(shared()))")
        r = await s.ev("""()=>{const keep=S;try{S=JSON.parse(JSON.stringify(keep));const nd={id:'bac',onb:false,name:'BAC',type:'card',balance:20000,apr:30,min:2000,due:5,ins:0,b0:20000},nb=budgetAfterAdd(nd);S.debts.push(nd);dropOnb();if(nb>S.budget)S.budget=nb;return JSON.parse(JSON.stringify(shared()))}finally{S=keep}}""")
        await s.ev(PAGAR, ['onb1', 3529]); l = await s.ev("()=>JSON.parse(JSON.stringify(shared()))")
        m = await s.ev("([b,l,r])=>{const M=merge3(b,l,r);applyShared(M);save();render(true);return M.debts.filter(d=>d.onb).map(d=>({balance:d.balance,min:d.min}))}", [b, l, r])
        fil_m = await s.ev(FILAS); suma_m = await s.ev(SUMA)
        Sx = await s.ev(SNAP)
        await s.ev("()=>{dropOnb();render(true)}"); m2 = await s.ev(ONB); suma_m2 = await s.ev(SUMA)
        R['d_dos_telefonos'] = {'budget_R': r.get('budget'), 'R_onb': [d for d in r['debts'] if d.get('onb')], 'L_onb': [d for d in l['debts'] if d.get('onb')], 'juntos_sin_dropOnb': m, 'filas': fil_m, 'suma': suma_m,
                                'ref_A': refde(Sx, 'A'), 'ref_vieja': refde(Sx, 'vieja'), 'despues_de_dropOnb': m2, 'suma_despues': suma_m2}
        R['errs'] = s.errs; await s.close()
    await con_navegador(fn, cual)
    return R

out = {c: asyncio.run(corre(c)) for c in (sys.argv[1:] or ['vieja', 'nueva'])}
print(json.dumps(out, ensure_ascii=False, indent=1))
