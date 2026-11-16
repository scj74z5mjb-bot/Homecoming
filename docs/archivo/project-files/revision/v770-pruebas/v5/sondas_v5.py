# Prueba del revisor, v7.70 PRO, borrador v5 (370930f). 20 oct. Solo lee la app: corre funciones de la v7.64 en Chromium.
# Uso: APP_HTML=/ruta/app/index.html CHROME=/ruta/chrome python3 sondas_v5.py
# Pagar la última deuda por la hoja de pago (shPay + payConfirm) cuando lo pagado desde el día de pago NO es el pago al mes:
#  S4: una sola deuda de ₡80,000 (mínimo ₡50,000, vence el 10), pago al mes ₡50,000. Hoy el 10, la pagás entera: ₡80,000.
#  S5: el Celular (₡40,000, mínimo ₡30,000, vence el 5) liquidado el 5 con ₡40,000; la Tarjeta (₡20,000, vence el 20) es la última.
#      Hoy el 20, la pagás con ₡20,000, lo que pide su fila.
# La parte del plan de cada deuda (el campo nuevo de K5) no existe: sale de la fila sin pagar del mismo mes sin pagos
# (mismos saldos de inicio, así que el mismo reparto). Tres lecturas de las filas pagadas:
#  F: la parte del plan (el campo de K5) siempre;  P: con deudas con saldo la parte del plan, sin deudas con saldo lo pagado;
#  E: la excepción de la v4 (sin deudas con saldo, dA = 0), con la parte del plan con saldo.
import os, sys, json, threading, tempfile, shutil, http.server, functools
from playwright.sync_api import sync_playwright
APP = os.environ.get('APP_HTML')
if not APP or not os.path.isfile(APP): sys.exit('Falta APP_HTML')
tmp = tempfile.mkdtemp(); shutil.copytree(os.path.dirname(APP), tmp + '/app')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=tmp + '/app'))
threading.Thread(target=srv.serve_forever, daemon=True).start(); URL = 'http://127.0.0.1:%d' % srv.server_address[1]
KEY = 'homecoming.v7.proto'
def pay(i, debt, date, total): return {"id": i, "debt": debt, "date": date, "total": total, "interest": 0, "ins": 0}
BASE = {"lang": "es", "theme": "light", "cur": "₡", "onboarded": True, "name": "", "nameAsked": True, "salary": 1000000, "hours": 173,
        "essentials": 400000, "payday": 30, "budget": 50000, "method": "snowball", "planDone": True, "fund": {"balance": 0, "monthly": 0, "log": []},
        "yearly": [], "aguinaldo": 0, "payments": [], "debts": [], "toured": True, "tips": {"today": True, "debts": True, "money": True, "progress": True}}
LEER = '''()=>{const rows=monthPayments(),p=monthParts();
 return {debt:p.debt,live:p.live,plan:p.plan,paid:p.paid,free:freeCash(),
  rows:rows.map(x=>({id:x.d.id,due:x.d.due,gone:!!x.d.gone,amount:x.amount,paid:!!x.paid,paidTotal:x.paidTotal,part:x.part}))};}'''
INC, A115, ESS = 1000000, 300000, 400000
def cajitas(r, partes, lectura):
    if lectura == 'E' and not r['live']: dA = 0
    else:
        s = 0
        for x in r['rows']:
            if x['due'] > 15: continue
            if not x['paid']: s += x['amount'] + x['part']
            elif x['gone'] or (lectura == 'P' and not r['live']): s += x['paidTotal']
            else: s += partes[x['id']]
        dA = min(r['debt'], s)
    return (A115 - ESS // 2 - dA, INC - A115 - (ESS - ESS // 2) - (r['debt'] - dA))

def correr(b, hora, estado):
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica')
    pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.clock.install(time=hora); pg.goto(URL + '/manifest.webmanifest')
    pg.evaluate('([k,s])=>localStorage.setItem(k,JSON.stringify(s))', [KEY, estado])
    pg.goto(URL + '/index.html'); pg.wait_for_timeout(400)
    return ctx, pg, errs

res = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    def caso(nombre, hora, debts_ini, debts, pagos, paga, monto, fecha):
        ctx, pg, errs = correr(b, hora, dict(BASE, debts=debts_ini, payments=[]))     # el mismo mes sin pagos: la parte del plan
        partes = {x['id']: x['amount'] + x['part'] for x in pg.evaluate(LEER)['rows']}; ctx.close()
        ctx, pg, errs = correr(b, hora, dict(BASE, debts=debts, payments=pagos))
        antes = pg.evaluate(LEER)
        pg.evaluate('([id,m,f])=>{shPay(id);const s=(k,v)=>{const e=document.getElementById(k);if(e)e.value=v;};s("pTotal",String(m));s("pInt","0");s("pIns","0");s("pDate",f);payConfirm(id);}', [paga, monto, fecha])
        pg.wait_for_timeout(800); despues = pg.evaluate(LEER); despues['pagos'] = pg.evaluate('()=>S.payments.map(x=>[x.debt,x.date,x.total])')
        r = {'partes_del_plan': partes, 'antes': antes, 'despues': despues, 'errores': errs}
        for k in ('antes', 'despues'):
            for L in 'FPE': r[k]['cajitas_' + L] = cajitas(r[k], partes, L)
        res[nombre] = r; ctx.close()
    D = {"id": "d1", "name": "Préstamo", "type": "loan", "balance": 80000, "apr": 0, "min": 50000, "due": 10, "ins": 0}
    caso('S4', '2026-10-10T10:00:00-06:00', [D], [D], [], 'd1', 80000, '2026-10-10')
    C = {"id": "d1", "name": "Celular", "type": "loan", "balance": 40000, "apr": 0, "min": 30000, "due": 5, "ins": 0}
    T = {"id": "d2", "name": "Tarjeta", "type": "loan", "balance": 20000, "apr": 0, "min": 20000, "due": 20, "ins": 0}
    caso('S5', '2026-10-20T10:00:00-06:00', [C, T], [dict(C, balance=0), T], [pay('p1', 'd1', '2026-10-05', 40000)], 'd2', 20000, '2026-10-20')
    b.close()
srv.shutdown()
print(json.dumps(res, ensure_ascii=False, indent=1))
