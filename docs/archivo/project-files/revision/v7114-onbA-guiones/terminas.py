# terminas.py · punto 4: cuánto se mueve «Terminás» y la lista del plan con A (nueva) frente a la anterior, en 3 casos con «Faltan de anotar» a la que ya le pagaste.
# Lee lo que la app muestra: Deudas (Tu plan y «Cuánto va a cada deuda»), Hoy, Tu plata, el pago al mes y su pago en su hoja.
import asyncio, json, sys
from h import *

def pago(id, debt, date, total, interest, **k):
    p = {'id': id, 'debt': debt, 'date': date, 'total': total, 'interest': interest, 'ins': 0}; p.update(k); return p

def caso1():   # el del adversario: le pagaste su fila este mes
    onb = deuda('onb1', 'Faltan de anotar', 'loan', 47304, 3529, 15, apr=20, onb=True, aprAssumed=True, o0=850000, m0=60000)
    return estado([onb, deuda('v', 'Visa', 'card', 300000, 35000, 20, apr=30, b0=300000), deuda('c', 'Carro', 'loan', 500000, 40000, 25, apr=20, b0=500000)],
                  [pago('p1', 'onb1', '2026-11-05', 3529, 833)], budget=78529, method='snowball'), None

def caso2():   # tres meses de «Ya pagué» a «Todas mis deudas» y después Armá tu plan con dos deudas; el paso 2 guarda los mínimos + ₡20,000
    pays = [pago('a', 'onb1', '2026-08-20', 80000, 20000, pre=1), pago('b', 'onb1', '2026-09-20', 80000, 19000, pre=1), pago('c', 'onb1', '2026-10-20', 80000, 17983, pre=1)]
    onb = deuda('onb1', 'Faltan de anotar', 'loan', 1, 1, 15, apr=20, onb=True, aprAssumed=True, o0=1200000, m0=80000)
    return estado([onb, deuda('t', 'Tarjeta', 'card', 400000, 24000, 10, apr=36, b0=400000), deuda('p', 'Préstamo', 'loan', 300000, 15000, 25, apr=24, b0=300000)],
                  pays, budget=0, method='snowball'), 20000

def caso2b():  # el mismo caso 2, con el pago al mes que ya tenías (₡92,333) en las dos versiones: solo cambia el pago de «Faltan de anotar»
    st, _ = caso2(); st['budget'] = 92333; return st, None

def caso3():   # dólares con céntimos: dos pagos a la de la bienvenida, después anotaste dos deudas desde Deudas; pago al mes de antes $150
    pays = [pago('a', 'onb1', '2026-09-28', 150.00, 40.00, pre=1), pago('b', 'onb1', '2026-10-28', 150.00, 38.17, pre=1)]
    onb = deuda('onb1', 'Faltan de anotar', 'loan', 1, 1, 28, apr=20, onb=True, aprAssumed=True, o0=2400.00, m0=150.00)
    return estado([onb, deuda('v', 'Visa', 'card', 1000.00, 45.00, 12, apr=30, b0=1000.00), deuda('l', 'Préstamo', 'loan', 700.00, 35.50, 20, apr=18, b0=700.00)],
                  pays, budget=245.50, method='avalanche', cur='$', salary=1800, essentials=600), None

def caso4():   # plan armado en julio con ₡700,000 anotados; «Faltan de anotar» quedó con ₡500,000 y ₡33,333; le pagaste su fila agosto, setiembre y octubre (después del plan, sin pre)
    pays = [pago('a', 'onb1', '2026-08-15', 33333, 8333), pago('b', 'onb1', '2026-09-15', 33333, 7917), pago('c', 'onb1', '2026-10-15', 33333, 7493)]
    onb = deuda('onb1', 'Faltan de anotar', 'loan', 1, 1, 15, apr=20, onb=True, aprAssumed=True, o0=1200000, m0=80000)
    return estado([onb, deuda('t', 'Tarjeta', 'card', 400000, 24000, 10, apr=36, b0=400000), deuda('p', 'Préstamo', 'loan', 300000, 15000, 25, apr=24, b0=300000)],
                  pays, budget=92333, method='snowball'), None

def caso5():   # dólares: plan armado con $1,700 anotados de $2,400; «Faltan de anotar» $700 con $43.75; le pagaste su fila dos meses (después del plan)
    pays = [pago('a', 'onb1', '2026-09-28', 43.75, 11.67), pago('b', 'onb1', '2026-10-28', 43.75, 11.13)]
    onb = deuda('onb1', 'Faltan de anotar', 'loan', 1, 1, 28, apr=20, onb=True, aprAssumed=True, o0=2400.00, m0=150.00)
    return estado([onb, deuda('v', 'Visa', 'card', 1000.00, 45.00, 12, apr=30, b0=1000.00), deuda('l', 'Préstamo', 'loan', 700.00, 35.50, 20, apr=18, b0=700.00)],
                  pays, budget=245.50, method='avalanche', cur='$', salary=1800, essentials=600), None

LEER = """()=>{const n=s=>String(s||'').replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();
  const o=S.debts.find(isOnbDebt);const R=plan();
  return {onb:o?{saldo:o.balance,pago:o.min}:null,mins:mins(),budget:S.budget,meses:R.months,
    planCard:n((document.getElementById('planCard')||{}).innerText),split:[...document.querySelectorAll('#splitCard .wz-row')].map(r=>n(r.innerText)),
    filas:monthPayments().map(x=>[x.d.name,x.amount,x.plan,!!x.paid]),
    fin:(()=>{try{const Q=planEndQ(S.debts,S.budget,S.method,R,monthPayments());return [Q.m,Q.sh,monthsLabel(Q.m,Q.sh)]}catch(e){return String(e)}})(),
    intereses:R.interest,dMin:(()=>{const o=S.debts.find(isOnbDebt);if(!o)return null;shDebt(o.id);const v=($('dMin')||{}).value;closeSheet(true);return v})()}}"""

async def main(cual):
    out = {}
    async def fn(new):
        for nombre, f in [('caso1', caso1), ('caso2', caso2), ('caso2b', caso2b), ('caso3', caso3), ('caso4', caso4), ('caso5', caso5)]:
            st, lomas = f(); s = new(); await s.open(st)
            if lomas is not None:   # el paso 2 de Armá tu plan: mínimos + lo de más
                await s.ev(f"()=>{{S.budget=mins()+{lomas};save();render(true)}}"); await s.pg.wait_for_timeout(300)
            r = {}
            await s.ev("()=>{tab='debts';render(true)}"); await s.pg.wait_for_timeout(500)
            r['deudas'] = await s.ev(LEER)
            r['deudas_texto'] = await s.ev("()=>document.getElementById('view').innerText.replace(/\\s+/g,' ').slice(0,1800)")
            await s.ev("()=>{tab='today';render(true)}"); await s.pg.wait_for_timeout(500)
            r['hoy_texto'] = await s.ev("()=>document.getElementById('view').innerText.replace(/\\s+/g,' ').slice(0,1500)")
            await s.ev("()=>{tab='savings';render(true)}"); await s.pg.wait_for_timeout(500)
            r['tuplata_texto'] = await s.ev("()=>document.getElementById('view').innerText.replace(/\\s+/g,' ').slice(0,1500)")
            await s.ev("()=>{tab='progress';render(true)}"); await s.pg.wait_for_timeout(500)
            r['progreso_texto'] = await s.ev("()=>document.getElementById('view').innerText.replace(/\\s+/g,' ').slice(0,1200)")
            # la hoja de la deuda de la bienvenida (su pago al mes)
            r['hoja_onb'] = await s.ev("async()=>{const o=S.debts.find(isOnbDebt);if(!o)return null;shDebt(o.id);await new Promise(r=>setTimeout(r,300));const t=document.getElementById('sheet').innerText.replace(/\\s+/g,' ').slice(0,600);closeSheet(true);return t}")
            if nombre == 'caso3':   # anotar una tercera deuda desde Deudas: la nota «Tu pago al mes sube a …» (budgetAfterAdd)
                r['nota_al_agregar'] = await s.ev("()=>{const o={id:'~',onb:false,name:'',type:'card',balance:200,apr:30,min:20,due:1,ins:0,b0:200};const nb=budgetAfterAdd(o);return [nb,nb>S.budget+.005?t('sh_debt_budget_up',{amount:money(nb)}):'']}")
            r['errs'] = s.errs; out[nombre] = r; await s.close()
    await con_navegador(fn, cual)
    return out

res = {c: asyncio.run(main(c)) for c in (sys.argv[1:] or ['vieja', 'A1', 'nueva'])}
print(json.dumps(res, ensure_ascii=False, indent=1))
