# Prueba del revisor, v7.70 (K5, N5, T10). 20 oct. Solo lee la app: corre monthPayments(), monthParts() y d1State() en Chromium con reloj fijo.
# Uso: APP_HTML=/ruta/app/index.html CHROME=/ruta/chrome python3 sonda_k5.py
# Estados (hoy 10 oct, 10:00 en Costa Rica):
#  1 cubierta: la Tarjeta viva (₡1,000,000, mínimo ₡20,000, vence el 20), pago al mes ₡50,000, y un pago de la bienvenida (pre:1) de ₡60,000 el 3 a una deuda que ya no está.
#  2 reparto: lo mismo con un pago de la bienvenida de ₡30,000 (no cubre el mes).
#  3 de más: dos deudas (A vence el 10, B el 25), pago al mes ₡100,000; a A se le pagan ₡80,000 el 5 (su parte es menor).
#  4 sin saldo: ninguna deuda con saldo; el único pago, ₡50,000, fue el 30 set (el día de pago). Hoy 10 oct, día de pago 30.
#  5 a medias: A vence el 10 y recibe ₡10,000 el 5 (menos que su parte).
#  6 una deuda quitada con dos pagos (₡10,000 el 20, anotado primero, y ₡30,000 el 5): ¿qué día lleva su fila?
#  7 la Tarjeta vence el 10 y a una deuda quitada se le pagaron ₡300,000 el 18 (el mín del otro lado).
import os, sys, json, threading, tempfile, shutil, http.server, functools
from playwright.sync_api import sync_playwright
APP = os.environ.get('APP_HTML')
if not APP or not os.path.isfile(APP): sys.exit('Falta APP_HTML')
tmp = tempfile.mkdtemp(); shutil.copytree(os.path.dirname(APP), tmp + '/app')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=tmp + '/app'))
threading.Thread(target=srv.serve_forever, daemon=True).start(); URL = 'http://127.0.0.1:%d' % srv.server_address[1]
TARJ = {"id": "d1", "name": "Tarjeta", "type": "card", "balance": 1000000, "apr": 36, "min": 20000, "due": 20, "ins": 0}
DA = {"id": "dA", "name": "A", "type": "card", "balance": 300000, "apr": 30, "min": 15000, "due": 10, "ins": 0}
DB = {"id": "dB", "name": "B", "type": "card", "balance": 500000, "apr": 20, "min": 20000, "due": 25, "ins": 0}
def pay(i, debt, date, total, **kw): return dict({"id": i, "debt": debt, "date": date, "total": total, "interest": 0, "ins": 0}, **kw)
BASE = {"lang": "es", "theme": "light", "cur": "₡", "onboarded": True, "name": "", "nameAsked": True, "salary": 1000000, "hours": 173,
        "essentials": 400000, "payday": 30, "budget": 50000, "method": "snowball", "planDone": True, "fund": {"balance": 0, "monthly": 0, "log": []},
        "yearly": [], "aguinaldo": 0, "payments": [], "debts": [], "toured": True, "tips": {"today": True, "debts": True, "money": True, "progress": True}}
EST = {
 '1 cubierta': dict(debts=[TARJ], payments=[pay('p1', 'onb', '2026-10-03', 60000, pre=1)]),
 '2 reparto': dict(debts=[TARJ], payments=[pay('p1', 'onb', '2026-10-03', 30000, pre=1)]),
 '3 de mas': dict(debts=[DA, dict(DB)], budget=100000, payments=[pay('p1', 'dA', '2026-10-05', 120000)]),
 '6 quitada, dos pagos': dict(debts=[dict(DB, due=12)], budget=100000, payments=[pay('p2', 'dx', '2026-10-20', 10000), pay('p1', 'dx', '2026-10-05', 30000)]),
 '7 quitada el 18, viva el 10': dict(debts=[TARJ | {'due': 10}], payments=[pay('p1', 'dx', '2026-10-18', 300000)]),
 '4 sin saldo': dict(debts=[dict(DA, balance=0)], payments=[pay('p1', 'dA', '2026-09-30', 50000)]),
 '5 a medias': dict(debts=[DA, dict(DB)], budget=100000, payments=[pay('p1', 'dA', '2026-10-05', 10000)]),
 '3b de mas, sin pago': dict(debts=[DA, dict(DB)], budget=100000, payments=[]),
}
JS = '''()=>{const rows=monthPayments(),p=monthParts(),D=d1State(S.debts,S.budget);
 return {mode:D.mode,P:D.P,inc:p.inc,ess:p.ess,debt:p.debt,live:p.live,paid:p.paid,free:freeCash(),
  rows:rows.map(x=>({id:x.d.id,due:x.d.due,gone:!!x.d.gone,amount:x.amount,paid:!!x.paid,paidTotal:x.paidTotal,part:x.part})),
  tusDeudas:(()=>{const d=new DOMParser().parseFromString(moneyTop(),'text/html').querySelector('#payOrder');return d?[...d.querySelectorAll('.row-btn')].map(b=>b.textContent.replace(/\\s+/g,' ').trim()).join(' | '):'';})()};}'''
out = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    for nombre, cambios in EST.items():
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica')
        pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.clock.install(time='2026-10-10T10:00:00-06:00')
        pg.goto(URL + '/manifest.webmanifest')
        pg.evaluate('(s)=>localStorage.setItem("homecoming.v7.proto",JSON.stringify(s))', dict(BASE, **cambios))
        pg.goto(URL + '/index.html'); pg.wait_for_timeout(300)
        pg.evaluate('()=>{const b=document.querySelector(\'[data-tab="money"]\');if(b)b.click();}'); pg.wait_for_timeout(200)
        r = pg.evaluate(JS); r['errores'] = errs
        r['sumaFilas'] = sum(x['amount'] + x['part'] for x in r['rows'])
        out[nombre] = r; ctx.close()
    b.close()
srv.shutdown()
for k, r in out.items():
    td = r.pop('tusDeudas') or ''
    print(k, json.dumps(r, ensure_ascii=False)); print('   Tu mes:', [x for x in td.split(' | ') if 'deuda' in x.lower()])
