# Sonda del revisor · 6t.1 deudas: día de pago 15, un pago el 10 · 28 oct 2026. Solo lee la app.
# Uso: APP_HTML=/ruta/app/index.html CHROME=/ruta/chrome python3 -I sonda_dia15.py
import os, json
from playwright.sync_api import sync_playwright
APP = os.environ['APP_HTML']
ST = {'cur': '₡', 'lang': 'es', 'salary': 650000, 'essentials': 300000, 'method': 'snowball', 'payday': 15, 'budget': 60000,
      'debts': [{'id': 'd0', 'name': 'Tarjeta', 'type': 'card', 'balance': 800000, 'apr': 0, 'min': 30000, 'due': 20, 'ins': 0},
                {'id': 'd1', 'name': 'Préstamo', 'type': 'loan', 'balance': 1200000, 'apr': 0, 'min': 30000, 'due': 28, 'ins': 0}],
      'payments': [{'id': 'p1', 'debt': 'd0', 'date': '2026-10-10', 'total': 10000, 'interest': 0, 'ins': 0}],
      'fund': {'balance': 0, 'monthly': 0, 'log': []}, 'yearly': [], 'pro': None}
SET = """([s])=>{Object.assign(S,{onboarded:true,toured:true,planDone:true,demo:undefined,aguinaldo:0,hours:173,earned:[]},JSON.parse(JSON.stringify(s)));delete S.pro;save(true);tab='savings';render(true);
  const p=monthParts(),mp=monthPayments();return {L:localISO(paydays().last),P_6t1:p.paid,D:p.plan,filas:mp.map(x=>[x.d.name,x.paid?'pagada':'falta',x.paid?x.paidTotal:x.amount,x.part||0])};}"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    pg = b.new_context(timezone_id='America/Costa_Rica', locale='es-CR').new_page()
    pg.clock.set_fixed_time('2026-10-14T12:00:00-06:00'); pg.goto('file://' + os.path.abspath(APP)); pg.wait_for_timeout(400)
    out = {}
    for d in ('2026-10-14', '2026-10-15', '2026-10-31', '2026-11-03'):
        pg.clock.set_fixed_time(d + 'T12:00:00-06:00'); out[d] = pg.evaluate(SET, [ST])
    print(json.dumps(out, ensure_ascii=False, indent=1)); b.close()
