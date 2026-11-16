# Prueba del revisor, v7.70 PRO, borrador v4 (38b771e). 20 oct. Solo lee la app: corre funciones de la v7.64 en Chromium.
# Uso: APP_HTML=/ruta/app/index.html CHROME=/ruta/chrome python3 sondas_v4.py
#  1. orden: una deuda quitada con dos pagos (₡10,000 el 20, anotado primero, y ₡30,000 el 5). ¿La fila sigue en el 20
#     después de bajar el respaldo con bkDownload(), restaurarlo por el campo #restoreFile con «Sí» y recargar?
#  2. ultima: pagar la última deuda con saldo por la hoja de pago (shPay + payConfirm). Antes y después: monthParts() y
#     monthPayments(); las cajitas de N6 con la regla de la v4 (sin deudas con saldo, dA = 0) y con las filas (M50).
#  3. m17: d de la app (daysToPayday, con la medianoche) contra M17 (Math.round desde la hora) y Math.ceil, minuto a minuto
#     en octubre de 2026, día de pago 30, con paydays() de la app. El reloj se cambia con un Date propio dentro de la página.
#  4. extras: numS de la app con «1,000,000,000,000»; mergeList (respaldo automático, apagado en la beta) con un pago de cada teléfono.
import os, sys, json, threading, tempfile, shutil, http.server, functools
from playwright.sync_api import sync_playwright
APP = os.environ.get('APP_HTML')
if not APP or not os.path.isfile(APP): sys.exit('Falta APP_HTML')
OUT = os.environ.get('OUT_DIR') or tempfile.mkdtemp()
tmp = tempfile.mkdtemp(); shutil.copytree(os.path.dirname(APP), tmp + '/app')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=tmp + '/app'))
threading.Thread(target=srv.serve_forever, daemon=True).start(); URL = 'http://127.0.0.1:%d' % srv.server_address[1]
KEY = 'homecoming.v7.proto'
def pay(i, debt, date, total, **kw): return dict({"id": i, "debt": debt, "date": date, "total": total, "interest": 0, "ins": 0}, **kw)
BASE = {"lang": "es", "theme": "light", "cur": "₡", "onboarded": True, "name": "", "nameAsked": True, "salary": 1000000, "hours": 173,
        "essentials": 400000, "payday": 30, "budget": 50000, "method": "snowball", "planDone": True, "fund": {"balance": 0, "monthly": 0, "log": []},
        "yearly": [], "aguinaldo": 0, "payments": [], "debts": [], "toured": True, "tips": {"today": True, "debts": True, "money": True, "progress": True}}
LEER = '''()=>{const rows=monthPayments(),p=monthParts();
 return {debt:p.debt,live:p.live,plan:p.plan,paid:p.paid,free:freeCash(),pagos:S.payments.map(x=>x.id+'@'+x.date),
  rows:rows.map(x=>({id:x.d.id,due:x.d.due,gone:!!x.d.gone,amount:x.amount,paid:!!x.paid,paidTotal:x.paidTotal,part:x.part})),
  le15:rows.filter(x=>x.d.due<=15).reduce((a,x)=>a+(x.paid?x.paidTotal:x.amount+x.part),0)};}'''
INC, A115, ESS = 1000000, 300000, 400000
def cajitas(r, regla):
    debt = r['debt']
    if regla == 'v4' and not r['live']: dA = 0
    else: dA = min(debt, r['le15'])
    a1 = min(A115, INC); a2 = INC - a1; e1 = ESS // 2; e2 = ESS - e1
    return a1 - (e1 + dA), a2 - (e2 + debt - dA)

def contexto(b, hora, **kw):
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica', **kw)
    pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    if hora: pg.clock.install(time=hora)
    return ctx, pg, errs

def cargar(pg, estado):
    pg.goto(URL + '/manifest.webmanifest')
    pg.evaluate('([k,s])=>localStorage.setItem(k,JSON.stringify(s))', [KEY, estado])
    pg.goto(URL + '/index.html'); pg.wait_for_timeout(400)

res = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    # 1. orden de los pagos: respaldo y restaurar
    DB = {"id": "dB", "name": "B", "type": "card", "balance": 500000, "apr": 20, "min": 20000, "due": 12, "ins": 0}
    est = dict(BASE, budget=100000, debts=[DB], payments=[pay('p2', 'dx', '2026-10-20', 10000, name='Préstamo'), pay('p1', 'dx', '2026-10-05', 30000, name='Préstamo')])
    ctx, pg, errs = contexto(b, '2026-10-25T10:00:00-06:00', accept_downloads=True)
    cargar(pg, est); o = {'cargado': pg.evaluate(LEER)}
    with pg.expect_download() as dl: pg.evaluate('()=>bkDownload()')
    f = os.path.join(OUT, 'respaldo-orden.json'); dl.value.save_as(f)
    o['archivo_pagos'] = [p['id'] + '@' + p['date'] for p in json.load(open(f, encoding='utf-8'))['payments']]
    cargar(pg, dict(BASE, debts=[DB]))            # otro estado, sin pagos, antes de restaurar
    o['antes_de_restaurar'] = pg.evaluate('()=>S.payments.length')
    pg.set_input_files('#restoreFile', f); pg.wait_for_timeout(300)
    o['pregunta'] = pg.evaluate('()=>document.getElementById("confirmText").textContent')
    pg.click('#confirmYes'); pg.wait_for_timeout(600)
    o['restaurado'] = pg.evaluate(LEER)
    pg.reload(); pg.wait_for_timeout(400); o['recargado'] = pg.evaluate(LEER); o['errores'] = errs
    res['orden'] = o; ctx.close()
    # 2. pagar la última deuda con saldo, por la hoja de pago
    def ultima(nombre, hora, debts, pagos, paga, monto, fecha):
        ctx, pg, errs = contexto(b, hora)
        cargar(pg, dict(BASE, debts=debts, payments=pagos))
        antes = pg.evaluate(LEER)
        pg.evaluate('([id,m,f])=>{shPay(id);const s=(k,v)=>{const e=document.getElementById(k);if(e)e.value=v;};s("pTotal",String(m));s("pInt","0");s("pIns","0");s("pDate",f);payConfirm(id);}', [paga, monto, fecha])
        pg.wait_for_timeout(800)
        despues = pg.evaluate(LEER)
        r = {'antes': antes, 'despues': despues, 'errores': errs}
        for k in ('antes', 'despues'):
            r[k]['cajitas_v4'] = cajitas(r[k], 'v4'); r[k]['cajitas_filas_M50'] = cajitas(r[k], 'filas')
        res[nombre] = r; ctx.close()
    P1 = {"id": "d1", "name": "Préstamo", "type": "loan", "balance": 50000, "apr": 0, "min": 50000, "due": 10, "ins": 0}
    ultima('ultima_S1_hoy10', '2026-10-10T10:00:00-06:00', [P1], [], 'd1', 50000, '2026-10-10')
    D1 = {"id": "d1", "name": "Celular", "type": "loan", "balance": 0, "apr": 0, "min": 30000, "due": 5, "ins": 0}
    D2 = {"id": "d2", "name": "Tarjeta", "type": "loan", "balance": 20000, "apr": 0, "min": 20000, "due": 20, "ins": 0}
    ultima('ultima_S3_hoy20', '2026-10-20T10:00:00-06:00', [D1, D2], [pay('p1', 'd1', '2026-10-05', 30000)], 'd2', 20000, '2026-10-20')
    # 3. M17 minuto a minuto, con paydays() de la app
    ctx, pg, errs = contexto(b, None)
    cargar(pg, dict(BASE, debts=[P1]))
    res['m17'] = pg.evaluate('''()=>{S.payday=30;const RD=Date;let T=0;
      class FD extends RD{constructor(...a){if(a.length)super(...a);else super(T);} static now(){return T;}}
      window.Date=FD;const t0=RD.UTC(2026,9,1,6,0,0),n=31*24*60,difR=[],porD={};let difC=0,primera=null,a1200=null,a1201=null,antes=null;
      for(let i=0;i<n;i++){T=t0+i*6e4;const d=daysToPayday(),x=(paydays().next-new Date())/864e5,mr=Math.max(1,Math.round(x)),mc=Math.max(1,Math.ceil(x));
        const h=new Date().getHours(),m=new Date().getMinutes(),dia=new Date().getDate();
        if(mc!==d)difC++;
        if(mr!==d){difR.push(i);if(mr!==d-1)antes='otra diferencia';const hm=h*60+m;if(primera===null||hm<primera)primera=hm;porD[d]=(porD[d]||0)+1;}
        if(dia===20&&h===12&&m===0)a1200=[d,mr];if(dia===20&&h===12&&m===1)a1201=[d,mr];}
      const vispera=[];for(const hh of [0,12,15,23]){T=RD.UTC(2026,9,29,6+hh,0,0);vispera.push([hh,daysToPayday(),Math.max(1,Math.round((paydays().next-new Date())/864e5))]);}
      window.Date=RD;
      return {minutos:n,difRound:difR.length,difCeil:difC,primeraHoraConDiferencia:primera===null?null:(Math.floor(primera/60)+':'+String(primera%60).padStart(2,'0')),
        siempreUnDiaMenos:antes===null,porD,el20a1200:a1200,el20a1201:a1201,vispera29:vispera};}''')
    res['m17']['errores'] = errs
    # 4. extras
    res['extras'] = pg.evaluate('''()=>({numS_1e12:numS('1,000,000,000,000'),numS_1e12m1:numS('999,999,999,999'),
      mergeList:mergeList([], [{id:'pA',date:'2026-10-20'}], [{id:'pB',date:'2026-10-05'}]).map(x=>x.id+'@'+x.date)})''')
    ctx.close(); b.close()
srv.shutdown()
print(json.dumps(res, ensure_ascii=False, indent=1))
