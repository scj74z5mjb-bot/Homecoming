# M29, M50 y M53: tres mutaciones de dA (la parte de las deudas en la primera quincena, N6).
#  M29: sin mín(debt, …): ¿la suma de las partes de las filas que vencen el 15 o antes puede pasar de debt?
#  M50: la excepción «sin deudas con saldo, dA = 0» (la letra de R10, pro-reglas l. 191). Desde la versión 5 del borrador
#       dA sale de las filas siempre; la excepción es la mutación.
#  M53: la parte del plan también sin deudas con saldo. Desde la versión 6, sin deudas con saldo una deuda ya pagada pesa
#       con lo que le pagaste (K5, T10 A); con deudas con saldo, con su parte del plan.
# Corre sobre una copia de la app (solo lectura). La ruta sale de APP_HTML, siempre:
#   APP_HTML=/ruta/a/app/index.html CHROME=/ruta/al/chrome python m29.py
# Probado con proto/v764 @ f4a47a6 (caché homecoming-v7.64), 20 oct (versión 6 del borrador).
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
# Pagar la última cuando lo pagado desde el día de pago NO es el pago al mes (S4 y S5 de la revisión de la versión 5):
#  6. S4: una sola deuda de ₡80,000 (mínimo ₡50,000, vence el 10). Hoy el 10, la liquidás con ₡80,000. free baja ₡30,000.
#     Antes ₡50,000 / ₡500,000; después ₡20,000 / ₡500,000. Con M53, ₡50,000 / ₡470,000; con M50, ₡100,000 / ₡420,000.
#  7. S5: el Celular (₡40,000, mínimo ₡30,000, vence el 5) liquidado el 5 con ₡40,000; la Tarjeta (₡20,000, vence el 20)
#     es la última. Hoy el 20, la pagás con ₡20,000, lo que pide su fila. free baja ₡10,000.
#     Antes ₡70,000 / ₡480,000; después ₡60,000 / ₡480,000. Con M53, ₡70,000 / ₡470,000; con M50, ₡100,000 / ₡440,000.
#  En los dos, lo de más cae en la quincena en que vence la deuda que lo recibió (la primera) y la otra cajita no se mueve.
#
# La cajita de la quincena no existe en la app todavía: q1 y q2 salen de la cuenta de N6 con las filas que da la app.
# La parte del plan de cada deuda no la expone la app (K5). En las filas sin pagar, amount + part ya es la parte del plan.
# En las pagadas: una deuda quitada (y el pago de la bienvenida) pesa con lo pagado (paidTotal), como pide T10 A; sin
# deudas con saldo, toda fila pagada pesa con lo pagado (paidTotal); con deudas con saldo, una deuda viva pagada pesa con
# su parte del plan. Esa parte se saca como la revisión (sondas_v5.py): la fila del mismo mes sin pagos y con los saldos
# de inicio (monthPayments reparte con los saldos de inicio, :1739–1742; con interés 0, el capital es el total pagado).
# Supuesto: el campo de K5 da lo mismo que esa fila. Si se arma de otra forma, los números de S5 antes pueden cambiar.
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
# Pagar la última: (nombre, hoy, deudas al inicio del mes, deudas, pagos, a cuál, monto, fecha)
S1_D = {"id": "d1", "name": "Préstamo", "type": "loan", "balance": 50000, "apr": 0, "min": 50000, "due": 10, "ins": 0}
S3_C = {"id": "d1", "name": "Celular", "type": "loan", "balance": 0, "apr": 0, "min": 30000, "due": 5, "ins": 0}
S3_T = {"id": "d2", "name": "Tarjeta", "type": "loan", "balance": 20000, "apr": 0, "min": 20000, "due": 20, "ins": 0}
S3_P = {"id": "p1", "debt": "d1", "date": "2026-10-05", "total": 30000, "interest": 0, "ins": 0}
S4_D = {"id": "d1", "name": "Préstamo", "type": "loan", "balance": 80000, "apr": 0, "min": 50000, "due": 10, "ins": 0}
S5_C = {"id": "d1", "name": "Celular", "type": "loan", "balance": 40000, "apr": 0, "min": 30000, "due": 5, "ins": 0}
S5_P = {"id": "p1", "debt": "d1", "date": "2026-10-05", "total": 40000, "interest": 0, "ins": 0}
PAGAR = (('S1', '2026-10-10T10:00:00-06:00', [S1_D], [S1_D], [], 'd1', 50000, '2026-10-10'),
         ('S3', '2026-10-20T10:00:00-06:00', [dict(S3_C, balance=30000), S3_T], [S3_C, S3_T], [S3_P], 'd2', 20000, '2026-10-20'),
         ('S4', '2026-10-10T10:00:00-06:00', [S4_D], [S4_D], [], 'd1', 80000, '2026-10-10'),
         ('S5', '2026-10-20T10:00:00-06:00', [S5_C, S3_T], [dict(S5_C, balance=0), S3_T], [S5_P], 'd2', 20000, '2026-10-20'))
# Lo que se espera de cada uno: cajitas antes, cajitas después, free antes y después, y con M53 y M50 después
ESPERA = {'S1': ((50000, 500000), (50000, 500000), 550000, 550000, (50000, 500000), (100000, 450000)),
          'S3': ((70000, 480000), (70000, 480000), 550000, 550000, (70000, 480000), (100000, 450000)),
          'S4': ((50000, 500000), (20000, 500000), 550000, 520000, (50000, 470000), (100000, 420000)),
          'S5': ((70000, 480000), (60000, 480000), 550000, 540000, (70000, 470000), (100000, 440000))}
ARRANQUE = {"onboarded": True, "name": "", "nameAsked": True, "toured": True,
            "tips": {"today": True, "debts": True, "money": True, "progress": True}}

def quincenas(inc, a, ess, fund, yr, debt, dA):
    a1 = min(a, inc); a2 = inc - a1
    e1 = ess // 2; e2 = ess - e1; y1 = yr // 2; y2 = yr - y1
    dB = debt - dA
    return a1 - (e1 + dA + y1), a2 - (e2 + dB + y2 + fund)

def peso(x, r, mut=None):
    if not x['paid']:
        return x['amount'] + x['part']             # sin pagar: amount + part ya es la parte del plan
    if x['gone']:
        return x['paidTotal']                      # deuda quitada o pago de la bienvenida: lo pagado (T10 A)
    if not r['live'] and mut != 'M53':
        return x['paidTotal']                      # sin deudas con saldo: lo pagado (K5, versión 6). M53: la parte del plan
    return r['partes'][x['id']]                    # con deudas con saldo: la parte del plan (el campo de K5)

def dA_de(r, mut=None):
    if mut == 'M50' and not r['live']:
        return 0                                   # M50: la excepción de la letra de R10 (sin deudas con saldo, dA = 0)
    s = sum(peso(x, r, mut) for x in r['rows'] if x['due'] <= 15)
    if mut == 'M29':
        return s                                   # M29: sin mín(debt, …)
    return min(r['debt'], s)                       # la cuenta buena: de las filas, siempre

LEER = '''()=>{const rows=monthPayments(),p=monthParts(),D=d1State(S.debts,S.budget);
  return {mode:D.mode,inc:p.inc,ess:p.ess,debt:p.debt,plan:p.plan,paid:p.paid,live:p.live,fund:p.fund,yr:p.yr,free:freeCash(),
    rows:rows.map(x=>({id:x.d.id,due:x.d.due,gone:!!x.d.gone,amount:x.amount,paid:!!x.paid,paidTotal:x.paidTotal,part:x.part}))};}'''
# La parte del plan de cada deuda viva: la fila del mismo mes, sin pagos, con los saldos de inicio. Se restaura S después.
PARTES = '''(di)=>{const s0=S;S=Object.assign({},s0,{debts:di,payments:[]});
  try{return Object.fromEntries(monthPayments().filter(x=>!x.d.gone).map(x=>[x.d.id,x.amount+x.part]));}finally{S=s0;}}'''

def con_cajitas(r, partes=None):
    r['partes'] = partes or {}
    r['sumLe15'] = sum(peso(x, r) for x in r['rows'] if x['due'] <= 15)
    q = lambda mut=None: quincenas(r['inc'], A_1_15, r['ess'], r['fund'], r['yr'], r['debt'], dA_de(r, mut))
    r.update(q_bien=q(), q_M29=q('M29'), q_M50=q('M50'), q_M53=q('M53'))
    r['sumas'] = [sum(r[k]) for k in ('q_bien', 'q_M29', 'q_M50', 'q_M53')]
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
    for nombre, hoy, ini, debts, payments, paga, monto, fecha in PAGAR:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, timezone_id='America/Costa_Rica', service_workers='block')
        pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.clock.set_fixed_time(hoy)
        pg.goto('file://' + APP)
        pg.evaluate('([k,s])=>localStorage.setItem(k,JSON.stringify(s))', [KEY, dict(BASE, **ARRANQUE, debts=debts, payments=payments)])
        pg.reload(); pg.wait_for_timeout(400)
        partes = pg.evaluate(PARTES, ini)
        antes = con_cajitas(pg.evaluate(LEER), partes)
        pg.evaluate('''([id,m,f])=>{shPay(id);const s=(k,v)=>{const e=document.getElementById(k);if(e)e.value=v;};
          s("pTotal",String(m));s("pInt","0");s("pIns","0");s("pDate",f);payConfirm(id);}''', [paga, monto, fecha])
        pg.wait_for_timeout(800)
        despues = con_cajitas(pg.evaluate(LEER), partes)
        despues['pagos'] = pg.evaluate('()=>S.payments.map(x=>[x.debt,x.date,x.total])')
        out[nombre] = {'partes_del_plan': partes, 'antes': antes, 'despues': despues, 'errores': errs}
        ctx.close()
    b.close()
print(json.dumps(out, ensure_ascii=False, indent=1))

c, k, s = out['con_tarjeta'], out['cubierta'], out['sin_tarjeta']
for r in [c, k, s] + [out[n][t] for n in ESPERA for t in ('antes', 'despues')]:
    assert r['sumas'] == [r['free']] * 4, r       # el invariante q1 + q2 = free no agarra ninguna de las tres mutaciones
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
assert s['q_M53'] == s['q_bien'], s                # la fila es de una deuda quitada: M53 no la toca
# 4 a 7. Pagar la última por la hoja de pago. El invariante con su condición: si lo pagado desde el día de pago es el pago
# al mes, ninguna cajita se mueve (S1, S3); si no, free cambia y la diferencia cae en la quincena en que vence la deuda que
# recibió de más (en S4 y S5, la primera) y la otra no se mueve. M50 falla en los cuatro; M53, en S4 y S5.
for nombre, hoy, ini, debts, pagos, paga, monto, fecha in PAGAR:
    a, d = out[nombre]['antes'], out[nombre]['despues']
    q_a, q_d, f_a, f_d, q_53, q_50 = ESPERA[nombre]
    assert not out[nombre]['errores'], out[nombre]['errores']
    assert a['live'] and not d['live'], (nombre, a['live'], d['live'])       # se pagó la última deuda con saldo
    assert len(d['pagos']) == len(pagos) + 1 and d['pagos'][-1] == [paga, fecha, monto], d['pagos']   # el pago entró por la hoja
    assert a['debt'] == a['plan'] == 50000 and d['debt'] == d['paid'], (nombre, a['debt'], d['debt'], d['paid'])
    assert (a['free'], d['free']) == (f_a, f_d), (nombre, a['free'], d['free'])
    assert tuple(a['q_bien']) == q_a and tuple(d['q_bien']) == q_d, (nombre, a['q_bien'], d['q_bien'])
    if d['paid'] == d['plan']:
        assert a['q_bien'] == d['q_bien'], nombre                           # pagar lo que pide el plan no mueve las cajitas
    else:
        assert d['q_bien'][0] - a['q_bien'][0] == d['free'] - a['free'] and d['q_bien'][1] == a['q_bien'][1], nombre
    assert tuple(d['q_M53']) == q_53, (nombre, d['q_M53'])
    assert tuple(d['q_M50']) == q_50, (nombre, d['q_M50'])
assert out['S5']['partes_del_plan'] == {'d1': 30000, 'd2': 20000}, out['S5']['partes_del_plan']
print('M29 falla con la deuda quitada y con la cubierta; sin la Tarjeta no se nota (control). '
      'M50 (la excepción) falla sin la Tarjeta y al pagar la última deuda (S1, S3, S4 y S5). '
      'M53 (la parte del plan sin deudas con saldo) falla en S4 y S5. Con lo pagado desde el día de pago igual al pago al mes, '
      'pagar no mueve las cajitas; si no, lo de más cae en la quincena en que vence la deuda que lo recibió.')
