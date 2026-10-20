# M29: ¿la suma de las partes de las filas que vencen el 15 o antes puede pasar de debt?
# Corre sobre una copia de la app (solo lectura). La ruta sale de APP_HTML, siempre:
#   APP_HTML=/ruta/a/app/index.html CHROME=/ruta/al/chrome python m29.py
# Probado con proto/v764 @ f4a47a6 (caché homecoming-v7.64), 20 oct (versión 4 del borrador).
#
# Tres casos, hoy 10 oct; ₡1,000,000 al mes, ₡300,000 del 1 al 15; lo básico ₡400,000; sin ahorro ni gastos del año;
# pago al mes de ₡50,000:
#  1. con_tarjeta: la Tarjeta activa (₡1,000,000, mínimo ₡20,000, vence el 20) y una deuda ya quitada
#     a la que se le pagaron ₡300,000 el 5.
#  2. cubierta: la Tarjeta activa y un pago de la bienvenida de ₡60,000 el 3 que cubre su mes (d1State «covered»).
#     La app lo devuelve como una fila de deuda quitada (vence el 3, ₡60,000). Lo encontró la revisión de la matemática.
#  3. sin_tarjeta (control): solo la deuda quitada. No hay deudas con saldo: por la letra de R10
#     («Sin deudas con saldo, dA = 0», pro-reglas l. 191) dA = 0 y debt (lo pagado, ₡300,000) va entero a la segunda.
#     Ahí M29 no se nota. Sí se nota M50: sacar dA de las filas aunque no haya deudas con saldo.
#
# La cajita de la quincena no existe en la app todavía: q1 y q2 salen de la cuenta de N6 con las filas que da la app.
# La parte del plan de cada deuda no la expone la app (K5). En las filas sin pagar, amount + part ya es la parte del plan.
# En las pagadas se usa paidTotal: para una deuda quitada (y para el pago de la bienvenida) es lo que pide T10 A
# (pesa con lo pagado); para una deuda viva pagada de más NO es la parte del plan (K5). Ningún caso de aquí la tiene.
import os, sys, json, datetime
from playwright.sync_api import sync_playwright

APP = os.environ.get('APP_HTML')
if not APP or not os.path.isfile(APP):
    sys.exit('Falta APP_HTML: poné la ruta a un app/index.html (por ejemplo, el de proto/v764). '
             'Valor actual: %r' % APP)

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

def quincenas(inc, a, ess, fund, yr, debt, dA):
    a1 = min(a, inc); a2 = inc - a1
    e1 = ess // 2; e2 = ess - e1; y1 = yr // 2; y2 = yr - y1
    dB = debt - dA
    return a1 - (e1 + dA + y1), a2 - (e2 + dB + y2 + fund)

def dA_de(r, mut=None):
    if mut != 'M50' and not r['live']:
        return 0                                   # R10: sin deudas con saldo, dA = 0
    if mut == 'M29':
        return r['sumLe15']                        # M29: sin mín(debt, …)
    return min(r['debt'], r['sumLe15'])

def correr(pg, debts, payments):
    st = dict(BASE, debts=debts, payments=payments)
    return pg.evaluate('''(st)=>{S=Object.assign(sample(),st);const rows=monthPayments(),p=monthParts(),D=d1State(S.debts,S.budget);
      const le15=rows.filter(x=>x.d.due<=15);
      return {mode:D.mode,inc:p.inc,ess:p.ess,debt:p.debt,live:p.live,fund:p.fund,yr:p.yr,free:freeCash(),
        rows:rows.map(x=>({id:x.d.id,due:x.d.due,gone:!!x.d.gone,amount:x.amount,paid:!!x.paid,paidTotal:x.paidTotal,part:x.part})),
        sumLe15:le15.reduce((a,x)=>a+(x.paid?x.paidTotal:x.amount+x.part),0)};}''', st)

out = {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME'))
    pg = b.new_page()
    pg.clock.set_fixed_time(datetime.datetime(2026, 10, 10, 10, 0, 0))
    pg.goto('file://' + APP)
    for nombre, debts, payments in CASOS:
        r = correr(pg, debts, payments)
        q = lambda mut=None: quincenas(r['inc'], A_1_15, r['ess'], r['fund'], r['yr'], r['debt'], dA_de(r, mut))
        r.update(q_bien=q(), q_M29=q('M29'), q_M50=q('M50'))
        r['sumas'] = [sum(r[k]) for k in ('q_bien', 'q_M29', 'q_M50')]
        out[nombre] = r
    b.close()
print(json.dumps(out, ensure_ascii=False, indent=1))

c, k, s = out['con_tarjeta'], out['cubierta'], out['sin_tarjeta']
for r in (c, k, s):  # el invariante q1 + q2 = free no agarra ninguna de las dos mutaciones
    assert r['sumas'] == [r['free']] * 3, r
# 1. La deuda quitada con la Tarjeta: M29 falla
assert c['live'] and c['debt'] == 50000 and c['free'] == 550000 and c['sumLe15'] == 300000, c
assert tuple(c['q_bien']) == (50000, 500000), c['q_bien']
assert tuple(c['q_M29']) == (-200000, 750000), c['q_M29']
# 2. La deuda cubierta por el pago de la bienvenida: una fila de deuda quitada que vence el 3; M29 falla
assert k['mode'] == 'covered' and k['live'] and k['debt'] == 50000 and k['free'] == 550000, k
assert [(x['due'], x['amount'], x['gone']) for x in k['rows']] == [(3, 60000, True)], k['rows']
assert tuple(k['q_bien']) == (50000, 500000), k['q_bien']
assert tuple(k['q_M29']) == (40000, 510000), k['q_M29']
# 3. Control sin la Tarjeta: dA = 0 (R10); M29 no se nota, M50 sí
assert not s['live'] and s['debt'] == 300000 and s['free'] == 300000, s
assert tuple(s['q_bien']) == (100000, 200000), s['q_bien']
assert s['q_M29'] == s['q_bien'], s
assert tuple(s['q_M50']) == (-200000, 500000), s['q_M50']
print('M29: falla con la deuda quitada y con la cubierta; sin la Tarjeta no se nota (control), y ahí M50 sí falla.')
