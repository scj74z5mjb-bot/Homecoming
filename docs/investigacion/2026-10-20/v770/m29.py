# M29 y M50: dos mutaciones de dA (la parte de las deudas en la primera quincena, N6).
#  M29: sin mín(debt, …): ¿la suma de las partes de las filas que vencen el 15 o antes puede pasar de debt?
#  M50: la excepción «sin deudas con saldo, dA = 0» (la letra de R10, pro-reglas l. 191). Desde la versión 5 del borrador
#       dA sale de las filas siempre; la excepción es la mutación.
# Corre sobre una copia de la app (solo lectura). La ruta sale de APP_HTML, siempre:
#   APP_HTML=/ruta/a/app/index.html CHROME=/ruta/al/chrome python m29.py
# Probado con proto/v764 @ f4a47a6 (caché homecoming-v7.64), 20 oct (versión 5 del borrador).
#
# Todos: ₡1,000,000 al mes, ₡300,000 del 1 al 15; lo básico ₡400,000; sin ahorro ni gastos del año; pago al mes de ₡50,000.
# Hoy 10 oct, con el estado puesto a mano:
#  1. con_tarjeta: la Tarjeta activa (₡1,000,000, mínimo ₡20,000, vence el 20) y una deuda ya quitada
#     a la que se le pagaron ₡300,000 el 5. M29 falla.
#  2. cubierta: la Tarjeta activa y un pago de la bienvenida de ₡60,000 el 3 que cubre su mes (d1State «covered»).
#     La app lo devuelve como una fila de deuda quitada (vence el 3, ₡60,000). M29 falla.
#  3. sin_tarjeta: solo la deuda quitada. No hay deudas con saldo: debt es lo pagado (₡300,000) y la fila vence el 5.
#     Con las filas, −₡200,000 / ₡500,000. M29 no se nota (control); M50 sí: ₡100,000 / ₡200,000.
# Pagar la última deuda por la hoja de pago de la app (shPay + payConfirm, como sondas_v4.py de la revisión), antes y después:
#  4. S1: una sola deuda, ₡50,000, vence el 10. Hoy el 10, la pagás el 10. Antes y después ₡50,000 / ₡500,000.
#     Con M50, después ₡100,000 / ₡450,000.
#  5. S3: el Celular (₡30,000, vence el 5) ya pagado el 5; la Tarjeta (₡20,000, vence el 20) es la última.
#     Hoy el 20, la pagás el 20. Antes y después ₡70,000 / ₡480,000. Con M50, después ₡100,000 / ₡450,000.
#
# La cajita de la quincena no existe en la app todavía: q1 y q2 salen de la cuenta de N6 con las filas que da la app.
# La parte del plan de cada deuda no la expone la app (K5). En las filas sin pagar, amount + part ya es la parte del plan.
# En las pagadas se usa paidTotal: para una deuda quitada (y para el pago de la bienvenida) es lo que pide T10 A
# (pesa con lo pagado); para una deuda viva pagada de más NO es la parte del plan (K5). Ningún caso de aquí la tiene:
# en S1 y S3 cada deuda se paga con lo que pide el plan, así que paidTotal = la parte del plan.
import os, sys, json, datetime
from playwright.sync_api import sync_playwright

APP = os.environ.get('APP_HTML')
if not APP or not os.path.isfile(APP):
    sys.exit('Falta APP_HTML: poné la ruta a un app/index.html (por ejemplo, el de proto/v764). '
             'Valor actual: %r' % APP)

KEY = 'homecoming.v7.proto'
TARJETA = {"id": "d1", "name": "Tarjeta", "type": "card", "balance": 1000000, "apr": 36, "min": 20000, "due": 20, "ins": 0}
QUITADA = {"id": "p1", "debt": "dx", "name": "Préstamo", "date": "2026-10-05", "total": 300000, "interest": 0, "ins": 0}
BIENVENIDA = {"id": "p1", "debt": "onb", "date": "2026-10-03", "total": 60000, "interest": 0, "ins": 0, "pre": 1}
BASE = {"lang": "es", "theme": "light", "cur": "₡", "salary": 1000000, "hours": 173, "essentials": 400000, "payday": 30,
        "budget": 50000, "method": "snowball", "planDone": True,
        "fund": {"balance": 0, "monthly": 0, "log": []}, "yearly": [], "aguinaldo": 0}
A_1_15 = 300000
CASOS = (('con_tarjeta', [TARJETA], [QUITADA]),
         ('cubierta', [TARJETA], [BIENVENIDA]),
         ('sin_tarjeta', [], [QUITADA]))
# Pagar la última: (nombre, hoy, deudas, pagos, a cuál, monto, fecha)
S1_D = {"id": "d1", "name": "Préstamo", "type": "loan", "balance": 50000, "apr": 0, "min": 50000, "due": 10, "ins": 0}
S3_C = {"id": "d1", "name": "Celular", "type": "loan", "balance": 0, "apr": 0, "min": 30000, "due": 5, "ins": 0}
S3_T = {"id": "d2", "name": "Tarjeta", "type": "loan", "balance": 20000, "apr": 0, "min": 20000, "due": 20, "ins": 0}
S3_P = {"id": "p1", "debt": "d1", "date": "2026-10-05", "total": 30000, "interest": 0, "ins": 0}
PAGAR = (('S1', '2026-10-10T10:00:00-06:00', [S1_D], [], 'd1', 50000, '2026-10-10'),
         ('S3', '2026-10-20T10:00:00-06:00', [S3_C, S3_T], [S3_P], 'd2', 20000, '2026-10-20'))
ARRANQUE = {"onboarded": True, "name": "", "nameAsked": True, "toured": True,
            "tips": {"today": True, "debts": True, "money": True, "progress": True}}

def quincenas(inc, a, ess, fund, yr, debt, dA):
    a1 = min(a, inc); a2 = inc - a1
    e1 = ess // 2; e2 = ess - e1; y1 = yr // 2; y2 = yr - y1
    dB = debt - dA
    return a1 - (e1 + dA + y1), a2 - (e2 + dB + y2 + fund)

def dA_de(r, mut=None):
    if mut == 'M50' and not r['live']:
        return 0                                   # M50: la excepción de la letra de R10 (sin deudas con saldo, dA = 0)
    if mut == 'M29':
        return r['sumLe15']                        # M29: sin mín(debt, …)
    return min(r['debt'], r['sumLe15'])            # la cuenta buena: de las filas, siempre

LEER = '''()=>{const rows=monthPayments(),p=monthParts(),D=d1State(S.debts,S.budget);
  const le15=rows.filter(x=>x.d.due<=15);
  return {mode:D.mode,inc:p.inc,ess:p.ess,debt:p.debt,live:p.live,fund:p.fund,yr:p.yr,free:freeCash(),
    rows:rows.map(x=>({id:x.d.id,due:x.d.due,gone:!!x.d.gone,amount:x.amount,paid:!!x.paid,paidTotal:x.paidTotal,part:x.part})),
    sumLe15:le15.reduce((a,x)=>a+(x.paid?x.paidTotal:x.amount+x.part),0)};}'''

def con_cajitas(r):
    q = lambda mut=None: quincenas(r['inc'], A_1_15, r['ess'], r['fund'], r['yr'], r['debt'], dA_de(r, mut))
    r.update(q_bien=q(), q_M29=q('M29'), q_M50=q('M50'))
    r['sumas'] = [sum(r[k]) for k in ('q_bien', 'q_M29', 'q_M50')]
    return r

out = {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME'))
    pg = b.new_page()
    pg.clock.set_fixed_time(datetime.datetime(2026, 10, 10, 10, 0, 0))
    pg.goto('file://' + APP)
    for nombre, debts, payments in CASOS:
        st = dict(BASE, debts=debts, payments=payments)
        out[nombre] = con_cajitas(pg.evaluate('(st)=>{S=Object.assign(sample(),st);return (' + LEER + ')();}', st))
    pg.close()
    for nombre, hoy, debts, payments, paga, monto, fecha in PAGAR:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, timezone_id='America/Costa_Rica', service_workers='block')
        pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.clock.set_fixed_time(hoy)
        pg.goto('file://' + APP)
        pg.evaluate('([k,s])=>localStorage.setItem(k,JSON.stringify(s))', [KEY, dict(BASE, **ARRANQUE, debts=debts, payments=payments)])
        pg.reload(); pg.wait_for_timeout(400)
        antes = con_cajitas(pg.evaluate(LEER))
        pg.evaluate('''([id,m,f])=>{shPay(id);const s=(k,v)=>{const e=document.getElementById(k);if(e)e.value=v;};
          s("pTotal",String(m));s("pInt","0");s("pIns","0");s("pDate",f);payConfirm(id);}''', [paga, monto, fecha])
        pg.wait_for_timeout(800)
        despues = con_cajitas(pg.evaluate(LEER))
        despues['pagos'] = pg.evaluate('()=>S.payments.map(x=>[x.debt,x.date,x.total])')
        out[nombre] = {'antes': antes, 'despues': despues, 'errores': errs}
        ctx.close()
    b.close()
print(json.dumps(out, ensure_ascii=False, indent=1))

c, k, s = out['con_tarjeta'], out['cubierta'], out['sin_tarjeta']
for r in (c, k, s, out['S1']['antes'], out['S1']['despues'], out['S3']['antes'], out['S3']['despues']):
    assert r['sumas'] == [r['free']] * 3, r       # el invariante q1 + q2 = free no agarra ninguna de las dos mutaciones
# 1. La deuda quitada con la Tarjeta: M29 falla
assert c['live'] and c['debt'] == 50000 and c['free'] == 550000 and c['sumLe15'] == 300000, c
assert tuple(c['q_bien']) == (50000, 500000), c['q_bien']
assert tuple(c['q_M29']) == (-200000, 750000), c['q_M29']
# 2. La deuda cubierta por el pago de la bienvenida: una fila de deuda quitada que vence el 3; M29 falla
assert k['mode'] == 'covered' and k['live'] and k['debt'] == 50000 and k['free'] == 550000, k
assert [(x['due'], x['amount'], x['gone']) for x in k['rows']] == [(3, 60000, True)], k['rows']
assert tuple(k['q_bien']) == (50000, 500000), k['q_bien']
assert tuple(k['q_M29']) == (40000, 510000), k['q_M29']
# 3. Sin la Tarjeta: de las filas, −₡200,000 / ₡500,000; M29 no se nota, M50 sí
assert not s['live'] and s['debt'] == 300000 and s['free'] == 300000 and s['sumLe15'] == 300000, s
assert tuple(s['q_bien']) == (-200000, 500000), s['q_bien']
assert s['q_M29'] == s['q_bien'], s
assert tuple(s['q_M50']) == (100000, 200000), s['q_M50']
# 4 y 5. Pagar la última por la hoja de pago: con las filas no se mueve ninguna cajita; con M50, sí
for (nombre, _, _, pagos, paga, monto, fecha), cajitas in zip(PAGAR, ((50000, 500000), (70000, 480000))):
    a, d = out[nombre]['antes'], out[nombre]['despues']
    assert not out[nombre]['errores'], out[nombre]['errores']
    assert a['live'] and not d['live'], (nombre, a['live'], d['live'])       # se pagó la última deuda con saldo
    assert len(d['pagos']) == len(pagos) + 1 and d['pagos'][-1] == [paga, fecha, monto], d['pagos']   # el pago entró por la hoja
    assert a['debt'] == d['debt'] == 50000 and a['free'] == d['free'] == 550000, (nombre, a['debt'], d['debt'])
    assert tuple(a['q_bien']) == tuple(d['q_bien']) == cajitas, (nombre, a['q_bien'], d['q_bien'])
    assert tuple(d['q_M50']) == (100000, 450000), (nombre, d['q_M50'])
print('M29 falla con la deuda quitada y con la cubierta; sin la Tarjeta no se nota (control). '
      'M50 (la excepción) falla sin la Tarjeta y al pagar la última deuda (S1 y S3); con las filas, pagar no mueve las cajitas.')
