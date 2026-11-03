"""t70-r10 · spec 6q.2 R10 y 6q.3 N6 (PF3 A, T9 A, T10 A): las dos cajitas de la quincena, el plan.

Casos fijos del spec N6 (₡1,000,000 al mes, ₡300,000 del 1 al 15, lo básico ₡400,000, día de pago 30, pago al mes ₡50,000), los mismos números
de m29.py (versión 6 del borrador):
  con_tarjeta (Tarjeta activa y una deuda quitada con ₡300,000 el 5) ₡50,000 / ₡500,000; cubierta (pago de la bienvenida de ₡60,000 el 3)
  ₡50,000 / ₡500,000; sin_tarjeta −₡200,000 / ₡500,000.
  S1 y S3: pagar la última deuda por la hoja de pago (shPay + payConfirm) no mueve las cajitas; S4 ₡50,000 / ₡500,000 → ₡20,000 / ₡500,000;
  S5 ₡70,000 / ₡480,000 → ₡60,000 / ₡480,000.
  v7.94 · spec 6ak.1 reemplaza 6y.1: en S5 el Celular (parte ₡30,000, vence el 5) terminó pagando ₡40,000, y una fila sin marca pagada de más pesa lo pagado:
  antes de pagar la Tarjeta ya es dA = 40,000 + 0 → q1 = 300,000 − (200,000 + 40,000) = ₡60,000, q2 = 700,000 − (200,000 + 20,000) = ₡480,000; después de pagar la Tarjeta
  (₡20,000, su parte) sigue igual: ₡60,000 / ₡480,000. Con la v7.92 (y 6y.1) «antes» era ₡70,000 / ₡480,000.
Más: sin cajitas con a = 0, a = inc, a > inc, q apagada, inc = 0; a con céntimos (redondeo); y 150 al azar contra pro_ref.quincena.
6ad.1 y 6ad.4 (1 A, v7.87: «La quincena es gratis»): con el PRO apagado y la quincena prendida, las cajitas salen con el mismo plan (antes: sin cajitas).
Invariante: q1 + q2 = free.
Al día con 6u (v7.80): el plan de la quincena no cambia (6u.2 B9 solo toca la cajita de hoy, que prueba t70-r10b: «Las cajitas de la quincena salen de q1 y q2 del
plan»); el caso se corre igual y PASA con la v7.70.4 y con la v7.80 (control: el plan no se movió). El estado de los fijos no guarda grupos y el del azar sí
(B0 y B1: no cambian q1 ni q2). Falla con la v7.66 (no hay proQuin). Mutantes: M29 (sin el mín), M50 (dA = 0 sin deudas con saldo), M53 (la parte del plan sin deudas con saldo).
De la revisión de la matemática del 21 oct (C1): M28c (y1 = ⌈yr ÷ 2⌉, yr_impar).
"""
import datetime
from _v770 import solo_este, leer_con, filas_peso, reloj_de, poner, M
from _azar import al_azar

D = datetime.date
TARJETA = {"id": "d1", "name": "Tarjeta", "type": "card", "balance": 1000000, "apr": 36, "min": 20000, "due": 20, "ins": 0}
QUITADA = {"id": "p1", "debt": "dx", "name": "Préstamo", "date": "2026-10-05", "total": 300000, "interest": 0, "ins": 0}
BIENVENIDA = {"id": "p1", "debt": "onb", "date": "2026-10-03", "total": 60000, "interest": 0, "ins": 0, "pre": 1}
BASE = {"lang": "es", "theme": "light", "cur": "₡", "salary": 1000000, "hours": 173, "essentials": 400000, "payday": 30,
        "budget": 50000, "method": "snowball", "planDone": True, "fund": {"balance": 0, "monthly": 0, "log": []}, "yearly": [], "aguinaldo": 0,
        "onboarded": True, "name": "", "nameAsked": True, "toured": True,
        "tips": {"today": True, "debts": True, "money": True, "savings": True, "progress": True}}
Q = {'on': True, 'a': 300000}


def est(debts, payments, q=Q, on=True, **k):
    e = dict(BASE, debts=debts, payments=payments, **k)
    e['pro'] = {'on': on, 'g': [], 'q': dict(q)}
    return e


# v7.82.1 · spec 6y.1 (K003 A, «los tres casos raros»): la parte de deudas es la suma de las filas de «Pagos de este mes» aunque pase del
# pago al mes. con_tarjeta: la quitada (₡300,000, vence el 5) + la Tarjeta (₡20,000, el 20) = ₡320,000 → −₡200,000 / ₡480,000 (antes
# ₡50,000 / ₡500,000, con el pago al mes). cubierta: la fila del pago de la bienvenida, ₡60,000 el 3 → ₡40,000 / ₡500,000 (antes ₡50,000 / ₡500,000).
FIJOS = [('con_tarjeta', est([TARJETA], [QUITADA]), (-200000, 480000)),
         ('cubierta', est([TARJETA], [BIENVENIDA]), (40000, 500000)),
         ('sin_tarjeta', est([], [QUITADA]), (-200000, 500000)),
         ('a_centimos', est([TARJETA], [], q={'on': True, 'a': 300000.5}), (300001 - 200000, 1000000 - 300001 - 200000 - 50000)),
         ('a0', est([TARJETA], [], q={'on': True, 'a': 0}), None),
         ('a_inc', est([TARJETA], [], q={'on': True, 'a': 1000000}), None),
         ('a_mas', est([TARJETA], [], q={'on': True, 'a': 1200000}), None),
         ('a_texto', est([TARJETA], [], q={'on': True, 'a': '300000'}), None),
         ('q_off', est([TARJETA], [], q={'on': False, 'a': 300000}), None),
         # 6ad.1 (la quincena es gratis; antes None, sin cajitas): el plan de a = ₡300,000 con la Tarjeta (vence el 20, dA = 0, dB = ₡50,000):
         # q1 = 300,000 − 200,000 = ₡100,000; q2 = 700,000 − 200,000 − 50,000 = ₡450,000
         ('pro_off', est([TARJETA], [], on=False), (100000, 450000)),
         ('inc0', est([TARJETA], [], salary=0), None),
         # (C1, M28c) gastos del año de ₡1,001 al mes: y1 = ⌊1,001 ÷ 2⌋ = 500 y y2 = 501 (con ⌈ ⌉, 501 y 500)
         ('yr_impar', est([], [], salary=1000001, essentials=400001, budget=0, yearly=[{'id': 'y', 'name': 'Marchamo', 'amount': 12012, 'month': 3}]),
          (300000 - 200000 - 500, 700001 - 200001 - 501))]
# a_centimos: a = 300,000.5 se redondea a 300,001; la Tarjeta vence el 20 y su parte del plan es ₡50,000: dA = 0, dB = 50,000.

S1_D = {"id": "d1", "name": "Préstamo", "type": "loan", "balance": 50000, "apr": 0, "min": 50000, "due": 10, "ins": 0}
S3_C = {"id": "d1", "name": "Celular", "type": "loan", "balance": 0, "apr": 0, "min": 30000, "due": 5, "ins": 0}
S3_T = {"id": "d2", "name": "Tarjeta", "type": "loan", "balance": 20000, "apr": 0, "min": 20000, "due": 20, "ins": 0}
S3_P = {"id": "p1", "debt": "d1", "date": "2026-10-05", "total": 30000, "interest": 0, "ins": 0}
S4_D = {"id": "d1", "name": "Préstamo", "type": "loan", "balance": 80000, "apr": 0, "min": 50000, "due": 10, "ins": 0}
S5_C = {"id": "d1", "name": "Celular", "type": "loan", "balance": 40000, "apr": 0, "min": 30000, "due": 5, "ins": 0}
S5_P = {"id": "p1", "debt": "d1", "date": "2026-10-05", "total": 40000, "interest": 0, "ins": 0}
# (nombre, hoy, deudas, pagos, a cuál, monto, antes, después)
PAGAR = [('S1', D(2026, 10, 10), [S1_D], [], 'd1', 50000, (50000, 500000), (50000, 500000)),
         ('S3', D(2026, 10, 20), [S3_C, S3_T], [S3_P], 'd2', 20000, (70000, 480000), (70000, 480000)),
         ('S4', D(2026, 10, 10), [S4_D], [], 'd1', 80000, (50000, 500000), (20000, 500000)),
         ('S5', D(2026, 10, 20), [dict(S5_C, balance=0), S3_T], [S5_P], 'd2', 20000, (60000, 480000), (60000, 480000))]   # v7.94 · spec 6ak.1 reemplaza 6y.1: «antes» era (70000, 480000)

QUIN = "()=>{const q=typeof proQuin==='function'?proQuin():'sin proQuin';return {q:q&&q.q1!==undefined?[q.q1,q.q2]:q,free:freeCash()}}"


def comparar(est_, hoy, app):
    if not app['has']:
        return ['sin proQuin']
    m = M.quincena(est_, hoy, app['parts'], filas_peso(app))
    a = app['quin']
    if m is None or a is None:
        return [] if (m is None and a is None) else [{'app': a and [a['q1'], a['q2']], 'modelo': m and [m['q1'], m['q2']]}]
    out = []
    for k in ('a1', 'a2', 'e1', 'e2', 'y1', 'y2', 'dA', 'dB', 's1', 's2', 'q1', 'q2'):
        if a.get(k) != m[k]:
            out.append({k: [a.get(k), m[k]]})
    if a['q1'] + a['q2'] != app['parts']['free']:
        out.append({'invariante': [a['q1'], a['q2'], app['parts']['free']]})
    return out


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844)
    for k, e, want in FIJOS:
        app = await leer_con(pg, e, D(2026, 10, 10))
        q = app['quin'] if app['has'] else 'sin proQuin'
        got = None if q is None else ([q['q1'], q['q2']] if isinstance(q, dict) else q)
        R[f'info_{k}'] = got
        R[f'ok_{k}'] = app['has'] and got == (None if want is None else list(want)) and comparar(e, D(2026, 10, 10), app) == []
    vistos, malos = await al_azar(pg, 7710, comparar)
    R['info_azar'] = {'vistos': vistos, 'malos': malos[:6]}
    R['ok_azar'] = vistos > 0 and not malos
    await ctx.close()
    for k, hoy, debts, pays, cual, monto, antes, despues in PAGAR:
        ctx, pg, e2 = await nueva(390, 844, reloj=reloj_de(hoy))
        await poner(pg, est(debts, pays))
        a = await pg.evaluate(QUIN)
        await pg.evaluate('''([id,m,f])=>{shPay(id);const s=(k,v)=>{const e=document.getElementById(k);if(e)e.value=v;};
          s("pTotal",String(m));s("pInt","0");s("pIns","0");s("pDate",f);payConfirm(id);}''', [cual, monto, hoy.isoformat()])
        await pg.wait_for_timeout(800)
        d = await pg.evaluate(QUIN)
        n = await pg.evaluate('()=>S.payments.length')
        R[f'info_{k}'] = {'antes': a, 'despues': d, 'pagos': n}
        R[f'ok_{k}'] = a['q'] == list(antes) and d['q'] == list(despues) and n == len(pays) + 1 and sum(d['q']) == d['free']
        errs += e2
        await ctx.close()
    R['errores'] = errs
    return R


if __name__ == '__main__':
    solo_este('t70-r10', caso)
