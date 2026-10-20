# M29: ¿la suma de las partes de las filas que vencen el 15 o antes puede pasar de debt?
# Corre sobre una copia de la app (solo lectura). La ruta sale de APP_HTML, siempre:
#   APP_HTML=/ruta/a/app/index.html CHROME=/ruta/al/chrome python m29.py
# Probado con proto/v764 @ f4a47a6 (caché homecoming-v7.64), 20 oct.
#
# El caso: hoy 10 oct; ₡1,000,000 al mes, ₡300,000 del 1 al 15; lo básico ₡400,000; sin ahorro ni gastos del año;
# la Tarjeta activa (₡1,000,000, mínimo ₡20,000, vence el 20) con pago al mes de ₡50,000;
# y una deuda ya quitada a la que se le pagaron ₡300,000 el 5.
# Sin la Tarjeta, el mín(debt, …) no muerde: debt pasa a ser lo pagado y la mutación no falla (se corre también, como control).
#
# La cajita de la quincena no existe en la app todavía: q1 y q2 salen de la cuenta de N6 con las filas que da la app.
# La parte del plan de cada deuda no la expone la app (K5): para la fila de la deuda quitada se usa lo pagado (T10 A).
import os, sys, json, datetime
from playwright.sync_api import sync_playwright

APP = os.environ.get('APP_HTML')
if not APP or not os.path.isfile(APP):
    sys.exit('Falta APP_HTML: poné la ruta a un app/index.html (por ejemplo, el de proto/v764). '
             'Valor actual: %r' % APP)

TARJETA = {"id": "d1", "name": "Tarjeta", "type": "card", "balance": 1000000, "apr": 36, "min": 20000, "due": 20, "ins": 0}
BASE = {"lang": "es", "theme": "light", "cur": "₡", "salary": 1000000, "hours": 173, "essentials": 400000, "payday": 30,
        "budget": 50000, "method": "snowball", "planDone": True,
        "fund": {"balance": 0, "monthly": 0, "log": []}, "yearly": [], "aguinaldo": 0,
        "payments": [{"id": "p1", "debt": "dx", "name": "Préstamo", "date": "2026-10-05", "total": 300000, "interest": 0, "ins": 0}]}
A_1_15 = 300000

def quincenas(inc, a, ess, fund, yr, debt, dA):
    a1 = min(a, inc); a2 = inc - a1
    e1 = ess // 2; e2 = ess - e1; y1 = yr // 2; y2 = yr - y1
    dB = debt - dA
    return a1 - (e1 + dA + y1), a2 - (e2 + dB + y2 + fund)

def correr(pg, debts):
    st = dict(BASE, debts=debts)
    return pg.evaluate('''(st)=>{S=Object.assign(sample(),st);const rows=monthPayments(),p=monthParts();
      const le15=rows.filter(x=>x.d.due<=15);
      return {inc:p.inc,ess:p.ess,debt:p.debt,fund:p.fund,yr:p.yr,free:freeCash(),
        rows:rows.map(x=>({id:x.d.id,due:x.d.due,gone:!!x.d.gone,amount:x.amount,paid:!!x.paid,paidTotal:x.paidTotal,part:x.part})),
        sumLe15:le15.reduce((a,x)=>a+(x.paid?x.paidTotal:x.amount+x.part),0)};}''', st)

out = {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME'))
    pg = b.new_page()
    pg.clock.set_fixed_time(datetime.datetime(2026, 10, 10, 10, 0, 0))
    pg.goto('file://' + APP)
    for nombre, debts in (('con_tarjeta', [TARJETA]), ('sin_tarjeta', [])):
        r = correr(pg, debts)
        bien = quincenas(r['inc'], A_1_15, r['ess'], r['fund'], r['yr'], r['debt'], min(r['debt'], r['sumLe15']))
        mutada = quincenas(r['inc'], A_1_15, r['ess'], r['fund'], r['yr'], r['debt'], r['sumLe15'])  # M29: sin mín
        r.update(q_bien=bien, q_mutada=mutada, suma_bien=sum(bien), suma_mutada=sum(mutada),
                 m29_falla=(bien != mutada))
        out[nombre] = r
    b.close()
print(json.dumps(out, ensure_ascii=False, indent=1))

c, s = out['con_tarjeta'], out['sin_tarjeta']
# Lo que tiene que dar con la Tarjeta (N6 y C6 del borrador)
assert c['debt'] == 50000 and c['free'] == 550000 and c['sumLe15'] == 300000, c
assert tuple(c['q_bien']) == (50000, 500000), c['q_bien']
assert tuple(c['q_mutada']) == (-200000, 750000), c['q_mutada']
assert c['suma_bien'] == c['suma_mutada'] == c['free']  # el invariante q1 + q2 = free no la agarra
assert c['m29_falla']                                     # la comparación de cada cajita sí
# Control: sin la Tarjeta, la mutación no se nota
assert not s['m29_falla'], s
print('M29: con la Tarjeta la mutación falla; sin la Tarjeta no (control).')
