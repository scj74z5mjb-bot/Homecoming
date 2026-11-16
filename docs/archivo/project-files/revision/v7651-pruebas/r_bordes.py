# Prueba del revisor · v7.65.1 · bordes de R2, R3, R4 y plural(), en la v7.65 y la v7.65.1. Solo lee. Imprime lo que se ve.
# Uso: V765=… V7651=… CHROME=… python3 r_bordes.py
import os, json
from playwright.sync_api import sync_playwright
V = {'v765': os.environ['V765'], 'v7651': os.environ['V7651']}
SETUP = """([s])=>{Object.assign(S,{lang:'es',cur:'₡',onboarded:true,toured:true,planDone:true,demo:undefined,yearly:[],aguinaldo:0,method:'snowball',payday:30,salary:650000,hours:173,earned:[]},s);
  S.debts=(s.debts||[]).map(d=>({...d}));S.payments=(s.payments||[]).map(p=>({...p}));S.fund={balance:0,monthly:0,...(s.fund||{}),log:((s.fund||{}).log||[]).map(x=>({...x}))};save(true);render(true);return true;}"""
LEER = """()=>{const tx=e=>e?e.textContent.replace(/\\s+/g,' ').trim():null,div=document.createElement('div');div.innerHTML=moneyTop();
  const rows=[...div.querySelectorAll('.row-btn')].map(b=>{const n=b.querySelector('.name'),sm=n&&n.querySelector('small');return [tx(n.firstChild),tx(sm),tx(b.querySelector('.amt')),b.classList.contains('ok')];}).filter(r=>/deudas|ahorro|debts|savings/i.test(r[0]||''));
  const sn=savNext(),d2=document.createElement('div');d2.innerHTML=stkCardHTML();const strip=[...d2.querySelectorAll('figure')].filter(f=>f.querySelector('.slot-wm')).map(f=>[f.querySelector('[data-id]').dataset.id,tx(f.querySelector('figcaption span'))]);
  const d3=document.createElement('div');d3.innerHTML=vProgress();const jar=[...d3.querySelectorAll('p.body')].map(tx).find(x=>/ para | for /.test(x)&&/\\bh\\b/.test(x))||null;
  const d4=document.createElement('div');d4.innerHTML=vSavings();const c=d4.querySelector('#savNext');
  const L=achievements(),f3=L.find(a=>a.id==='fund3');
  return {rows,mp:S.debts.some(d=>d.balance>.005)?monthPayments().map(x=>[x.d.name,x.amount,!!x.paid,x.paidTotal||0,x.part||0]):[],savNext:{amt:sn.amt,done:sn.done,sub:sn.sub===undefined?null:sn.sub,cajita:c?tx(c):null},jar,strip,
    fund3:{ok:f3.ok,prog:f3.prog(),album:achProgText(f3)},fm:fundMonths(),hf:hoursFloor()};}"""
D = lambda i, n, bal, mn, due=10, ty='card', apr=0: {'id': i, 'name': n, 'type': ty, 'balance': bal, 'apr': apr, 'min': mn, 'due': due, 'ins': 0}
P = lambda i, d, date, tot, it=0, **k: {'id': i, 'debt': d, 'date': date, 'total': tot, 'interest': it, 'ins': 0, **k}
CASOS = {
  'B1 ahorro = 3 × lo básico con céntimos (10,107.04 × 3)': {'essentials': 10107.04, 'fund': {'balance': 30321.12, 'monthly': 1000}, 'debts': [D('d0', 'Tarjeta', 50000, 5000)], 'budget': 5000},
  'B1b ahorro = 3 × lo básico con céntimos (50,014.62 × 3)': {'essentials': 50014.62, 'fund': {'balance': 150043.86, 'monthly': 1000}, 'debts': [D('d0', 'Tarjeta', 50000, 5000)], 'budget': 5000},
  'B1c lo mismo con lo básico entero (300,000 × 3)': {'essentials': 300000, 'fund': {'balance': 900000, 'monthly': 1000}, 'debts': [D('d0', 'Tarjeta', 50000, 5000)], 'budget': 5000},
  'B2 «Pagadas 2 de 2» sin ✓: una quedó en 0 con menos de su parte': {'essentials': 300000, 'debts': [D('d0', 'Tarjeta', 0, 10000, 5), D('d1', 'Préstamo', 80000, 10000, 15)], 'budget': 20000,
      'payments': [P('p0', 'd0', '2026-10-05', 4000), P('p1', 'd1', '2026-10-06', 10000)]},
  'B3 deudas con saldo y pago al mes 0 (sin filas)': {'essentials': 300000, 'debts': [D('d0', 'Tarjeta', 80000, 10000)], 'budget': 0},
  'B4 solo un pago a medias': {'essentials': 300000, 'debts': [D('d0', 'Tarjeta', 80000, 10000, 5), D('d1', 'Préstamo', 80000, 10000, 15)], 'budget': 20000, 'payments': [P('p0', 'd0', '2026-10-05', 3000)]},
  'B5 una quitada con pago de este mes y una entera': {'essentials': 300000, 'debts': [D('d1', 'Préstamo', 80000, 10000, 15), D('d2', 'Moto', 90000, 10000, 20)], 'budget': 30000,
      'payments': [P('p0', 'zz', '2026-10-03', 10000, name='Vieja'), P('p1', 'd1', '2026-10-06', 10000)]},
  'B6a ahorro: apartado a medias (₡30,000 de ₡60,000)': {'essentials': 300000, 'debts': [D('d0', 'Tarjeta', 80000, 10000)], 'budget': 10000, 'fund': {'balance': 30000, 'monthly': 60000, 'log': [{'date': '2026-10-05', 'amount': 30000}]}},
  'B6b ahorro: 0 al mes y ₡1 apartado': {'essentials': 300000, 'debts': [D('d0', 'Tarjeta', 80000, 10000)], 'budget': 10000, 'fund': {'balance': 1, 'monthly': 0, 'log': [{'date': '2026-10-05', 'amount': 1}]}},
  'B6c ahorro: 0 al mes y nada': {'essentials': 300000, 'debts': [D('d0', 'Tarjeta', 80000, 10000)], 'budget': 10000, 'fund': {'balance': 0, 'monthly': 0}},
  'B6d ahorro: solo «Usé»': {'essentials': 300000, 'debts': [D('d0', 'Tarjeta', 80000, 10000)], 'budget': 10000, 'fund': {'balance': 50000, 'monthly': 60000, 'log': [{'date': '2026-10-05', 'amount': -5000}]}},
  'B7 ahorro: 600 meses justos (₡1 al mes, faltan ₡600)': {'essentials': 2600, 'fund': {'balance': 0, 'monthly': 1}, 'debts': [D('d0', 'Tarjeta', 50000, 5000)], 'budget': 5000},
  'B7b ahorro: más de 600 meses (faltan ₡602)': {'essentials': 2604.34, 'fund': {'balance': 0, 'monthly': 1}, 'debts': [D('d0', 'Tarjeta', 50000, 5000)], 'budget': 5000},
  'B8 horas: 7 h (falta 1 h al tarrito, y 1,031 h a h1038)': {'essentials': 300000, 'debts': [D('d0', 'Tarjeta', 500000, 10000)], 'budget': 10000,
      'payments': [P('p0', 'd0', '2026-09-05', round(7.5 * 650000 / 173, 2))]},
}
PLURAL = ['faltan 1,031 h', 'faltan 1 pago', 'faltan 1.5 meses', 'faltan 10 meses', 'faltan 1', 'faltan 1.', 'Faltan 1 h', 'te faltan 1 mes', 'faltan 1,5', 'faltan 1.031 h', 'faltan 1 meses']
out = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    for kv, path in V.items():
        pg = b.new_page(locale='es-CR', timezone_id='America/Costa_Rica'); pg.clock.set_fixed_time('2026-10-20T10:00:00-06:00'); pg.goto('file://' + os.path.abspath(path)); pg.wait_for_timeout(300)
        for nom, s in CASOS.items():
            pg.evaluate(SETUP, [s]); out.setdefault(nom, {})[kv] = pg.evaluate(LEER)
        out.setdefault('plural', {})[kv] = pg.evaluate("(L)=>{S.lang='es';return L.map(x=>[x,plural(x)]);}", PLURAL)
    b.close()
print(json.dumps(out, ensure_ascii=False, indent=1))
