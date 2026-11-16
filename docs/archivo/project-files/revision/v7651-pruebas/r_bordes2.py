# Prueba del revisor · v7.65.1 · más bordes de R2 y R3: «Pagadas 2 de 2» sin ✓, modo «covered», saldo de céntimos y la frase larga de B1. Solo lee.
# Uso: V765=… V7651=… CHROME=… python3 r_bordes2.py
import os, json
from playwright.sync_api import sync_playwright
V = {'v765': os.environ['V765'], 'v7651': os.environ['V7651']}
SETUP = """([s])=>{Object.assign(S,{lang:'es',cur:'₡',onboarded:true,toured:true,planDone:true,demo:undefined,yearly:[],aguinaldo:0,method:'snowball',payday:30,salary:650000,hours:173,earned:[]},s);
  S.debts=(s.debts||[]).map(d=>({...d}));S.payments=(s.payments||[]).map(p=>({...p}));S.fund={balance:0,monthly:0,...(s.fund||{}),log:((s.fund||{}).log||[]).map(x=>({...x}))};
  if(s.pagar_su_parte){const r=monthPayments().find(x=>x.d.id===s.pagar_su_parte);S.payments.push({id:'pz',debt:s.pagar_su_parte,date:'2026-10-06',total:r.amount,interest:0,ins:0});}
  save(true);render(true);return true;}"""
LEER = """()=>{const tx=e=>e?e.textContent.replace(/\\s+/g,' ').trim():null,div=document.createElement('div');div.innerHTML=moneyTop();
  const rows=[...div.querySelectorAll('.row-btn')].map(b=>{const n=b.querySelector('.name'),sm=n&&n.querySelector('small');return [tx(n.firstChild),tx(sm),tx(b.querySelector('.amt')),b.classList.contains('ok')];}).filter(r=>/deudas|ahorro|debts|savings/i.test(r[0]||''));
  const live=S.debts.some(d=>d.balance>.005),mp=live?monthPayments():[],sn=savNext();
  return {rows,mp:mp.map(x=>[x.d.name,x.amount,!!x.paid,x.paidTotal||0,x.part||0,!!x.d.gone]),cubiertas:mp.covered?[...mp.covered]:[],pagado:mp.reduce((a,x)=>a+(x.paidTotal||0),0),budget:S.budget,
    savNext:{amt:sn.amt,done:sn.done,key:sn.key,line:sn.line,sub:sn.sub===undefined?null:sn.sub},fm:fundMonths()};}"""
D = lambda i, n, bal, mn, due=10, ty='card', apr=0: {'id': i, 'name': n, 'type': ty, 'balance': bal, 'apr': apr, 'min': mn, 'due': due, 'ins': 0}
P = lambda i, d, date, tot, it=0, **k: {'id': i, 'debt': d, 'date': date, 'total': tot, 'interest': it, 'ins': 0, **k}
C1 = {'essentials': 300000, 'debts': [D('d0', 'Tarjeta', 0, 10000, 5, apr=36), D('d1', 'Préstamo', 80000, 10000, 15)], 'budget': 30000,
      'payments': [P('p0', 'd0', '2026-10-05', 4000)], 'pagar_su_parte': 'd1'}
CASOS = {
  'C1 «Pagadas 2 de 2» sin ✓: la tarjeta quedó en 0 con ₡4,000 y su parte llevaba el interés del mes': C1,
  'C1-en lo mismo en inglés': {**C1, 'lang': 'en'},
  'C2 modo covered: un pago de antes del plan (₡50,000) cubre el mes': {'essentials': 300000, 'debts': [D('d1', 'Préstamo', 80000, 10000, 15)], 'budget': 40000,
      'payments': [P('p0', 'w0', '2026-10-03', 50000, pre=1)]},
  'C2b modo covered con una compra a cuotas pagada': {'essentials': 300000, 'debts': [D('d1', 'Préstamo', 80000, 10000, 15), D('c1', 'Refri', 60000, 15000, 20, ty='cuotas')], 'budget': 40000,
      'payments': [P('p0', 'w0', '2026-10-03', 30000, pre=1), P('p1', 'c1', '2026-10-04', 15000)]},
  'C3 deuda viva de ₡0.30 sin pagos (¿sin filas?)': {'essentials': 300000, 'debts': [D('d0', 'Tarjeta', 0.3, 0, 5)], 'budget': 5000},
  'C4 B1 otra vez: la frase larga de «Siguiente paso»': {'essentials': 10107.04, 'fund': {'balance': 30321.12, 'monthly': 1000}, 'debts': [D('d0', 'Tarjeta', 50000, 5000)], 'budget': 5000},
  'C4b B1 con ₡0.01 más': {'essentials': 10107.04, 'fund': {'balance': 30321.13, 'monthly': 1000}, 'debts': [D('d0', 'Tarjeta', 50000, 5000)], 'budget': 5000},
}
out = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    for kv, path in V.items():
        pg = b.new_page(locale='es-CR', timezone_id='America/Costa_Rica'); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
        pg.clock.set_fixed_time('2026-10-20T10:00:00-06:00'); pg.goto('file://' + os.path.abspath(path)); pg.wait_for_timeout(300)
        for nom, s in CASOS.items():
            pg.evaluate(SETUP, [s]); out.setdefault(nom, {})[kv] = pg.evaluate(LEER)
        out.setdefault('errores', {})[kv] = errs
    b.close()
print(json.dumps(out, ensure_ascii=False, indent=1))
