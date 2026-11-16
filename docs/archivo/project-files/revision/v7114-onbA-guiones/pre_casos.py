# pre_casos.py · la versión 98e321b6 (L = o0 − lo pagado a ella con pre:1). Casos por la pantalla, en vieja (67c168a5), A1 (6053024f) y nueva (98e321b6):
# P1 el ejemplo del spec: antes de armar el plan pagás ₡60,000 con «Ya pagué» (pre:1) y después anotás ₡800,000 desde Deudas.
# P2 lo mismo, pero el pago a «Todas mis deudas» va con «Me cayó plata extra» (¿lleva pre?).
# P3 antes de armar el plan, con tus deudas ya anotadas desde Deudas: pagás la fila de «Faltan de anotar» (pre:1). ¿Se mueve la fila de Visa?
# P4 un pago viejo sin pre (antes de la v7.59) hecho antes de armar el plan.
# P5 Deshacer el pago de P3.
import asyncio, json, sys
from h import *

def onb(bal=850000, mn=60000, name='Todas mis deudas'):
    return deuda('onb1', name, 'loan', bal, mn, 15, apr=20, onb=True, aprAssumed=True)
ADD = """async([nm,bal,mn,due])=>{const b=[...document.querySelectorAll('#view [data-action=edit]')].find(e=>!e.dataset.id);if(!b)return 'sin botón';b.click();await new Promise(r=>setTimeout(r,300));
  const f=(i,v)=>{const e=document.getElementById(i);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));};f('dName',nm);f('dBal',String(bal));f('dApr','30');f('dMin',String(mn));f('dDue',String(due));
  document.querySelector('#sheet [data-action=debt-save]').click();await new Promise(r=>setTimeout(r,500));return 'ok'}"""
EXTRA = """async([id,amt])=>{shExtra();await new Promise(r=>setTimeout(r,250));const s=document.getElementById('xDebt');s.value=id;s.dispatchEvent(new Event('change',{bubbles:true}));
  const a=document.getElementById('xAmt');a.value=String(amt);a.dispatchEvent(new Event('input',{bubbles:true}));await new Promise(r=>setTimeout(r,150));extraConfirm();await new Promise(r=>setTimeout(r,500));return S.payments.slice(-1)[0]}"""
SUMA = "()=>{const r=monthPayments();return [r.reduce((a,x)=>a+(x.paid?x.paidTotal:x.amount+(x.part||0)),0),S.budget]}"
UNDO = """async()=>{const b=document.createElement('button');b.dataset.action='undo-pay';document.getElementById('view').appendChild(b);b.click();
  await new Promise(r=>setTimeout(r,150));document.getElementById('confirmYes').click();await new Promise(r=>setTimeout(r,400));return S.payments.length}"""
PAGOS = "()=>S.payments.map(p=>[p.debt,p.total,p.interest,p.pre||0,p.extra||false])"

async def corre(cual):
    R = {}
    async def fn(new):
        # P1 / P2
        for nombre, como in [('P1_ya_pague', 'pay'), ('P2_plata_extra', 'extra')]:
            s = new(); await s.open(estado([onb()], budget=60000, planDone=False, essentials=300000))
            await s.ev("()=>{tab='debts';render(true)}"); await s.pg.wait_for_timeout(300)
            if como == 'pay': await s.ev(PAGAR, ['onb1', 60000])
            else: await s.ev(EXTRA, ['onb1', 45833])
            r = {'pagos': await s.ev(PAGOS), 'onb_tras_pagar': await s.ev(ONB)}
            await s.ev("()=>{tab='debts';render(true)}"); await s.pg.wait_for_timeout(300)
            r['add1'] = await s.ev(ADD, ['Visa', 300000, 35000, 20]); r['add2'] = await s.ev(ADD, ['Carro', 500000, 40000, 25])
            r['onb'] = await s.ev(ONB); r['budget'] = await s.ev("()=>S.budget"); r['planDone'] = await s.ev("()=>S.planDone")
            if como == 'pay':   # P6: sigue sin armar el plan y le pagás la fila del mes a «Faltan de anotar» (el flujo real de P3)
                await s.pg.clock.set_fixed_time(reloj('2026-12-11')); await s.pg.reload(); await s.pg.wait_for_timeout(600)   # el mes que viene, todavía sin armar el plan
                f0 = await s.ev(FILAS); x = [q for q in f0 if q[0] == 'onb1']
                if x and not x[0][6] and x[0][2] > 0:
                    await s.ev(PAGAR, ['onb1', x[0][2]])
                    r['P6'] = {'filas_antes': f0, 'filas_despues': await s.ev(FILAS), 'onb': await s.ev(ONB), 'suma': await s.ev(SUMA), 'pago': await s.ev(PAGOS)}
                else: r['P6'] = {'filas_antes': f0, 'nota': 'la fila ya estaba pagada'}
            r['errs'] = s.errs
            R[nombre] = r; await s.close()
        # P3 / P5: antes de armar el plan, con Visa y Carro anotadas desde Deudas (planDone false); pagás la fila de «Faltan de anotar»
        o = onb(50000, 3529, 'Faltan de anotar'); o.update(o0=850000, m0=60000)
        st = estado([o, deuda('v', 'Visa', 'card', 300000, 35000, 20, apr=30, b0=300000), deuda('c', 'Carro', 'loan', 500000, 40000, 25, apr=20, b0=500000)], budget=78529, planDone=False)
        s = new(); await s.open(st)
        f0 = await s.ev(FILAS); o0 = await s.ev(ONB)
        await s.ev(PAGAR, ['onb1', 3529])
        r = {'onb_antes': o0, 'filas_antes': f0, 'pagos': await s.ev(PAGOS), 'onb_despues': await s.ev(ONB), 'filas_despues': await s.ev(FILAS), 'suma': await s.ev(SUMA),
             'needsPlan': await s.ev("()=>needsPlan()")}
        await s.ev("()=>{tab='savings';render(true)}"); await s.pg.wait_for_timeout(300)
        r['tu_plata'] = await s.ev("()=>{const t=document.getElementById('view').innerText.replace(/\\s+/g,' ');const m=t.match(/Tus deudas[^›]*›[^›]*›/g);return m}")
        await s.ev(UNDO); r['deshacer_onb'] = await s.ev(ONB); r['deshacer_filas'] = await s.ev(FILAS)
        r['errs'] = s.errs; R['P3_P5_pre_con_deudas_anotadas'] = r; await s.close()
        # P4: pago viejo sin pre a la de la bienvenida (agosto), plan armado después; anotado ₡800,000
        o = onb(4167, 311, 'Faltan de anotar'); o.update(o0=850000, m0=60000)
        st = estado([o, deuda('v', 'Visa', 'card', 300000, 35000, 20, apr=30, b0=300000), deuda('c', 'Carro', 'loan', 500000, 40000, 25, apr=20, b0=500000)],
                    [{'id': 'p0', 'debt': 'onb1', 'date': '2026-08-15', 'total': 60000, 'interest': 14167, 'ins': 0}], budget=75311)
        s = new(); await s.open(st)
        r = {'onb_sin_pre': await s.ev(ONB)}
        st['payments'][0]['pre'] = 1
        await s.ev("([k,v])=>{localStorage.setItem(k,v)}", [KEY, json.dumps(st)]); await s.pg.reload(); await s.pg.wait_for_timeout(500)
        r['onb_con_pre'] = await s.ev(ONB); r['errs'] = s.errs; R['P4_pago_viejo_sin_pre'] = r; await s.close()
    await con_navegador(fn, cual)
    return R

out = {c: asyncio.run(corre(c)) for c in (sys.argv[1:] or ['vieja', 'A1', 'nueva'])}
print(json.dumps(out, ensure_ascii=False, indent=1))
