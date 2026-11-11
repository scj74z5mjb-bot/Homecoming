"""ref_selftest · la referencia (ref_p006.py) contra los EJEMPLOS ESCRITOS del spec 6bo, sin navegador ni app. Es un CONTROL: pasa con cualquier versión de la app.
Si falla, el que está mal es el modelo (o el spec), no la app. Cada caso cita la regla de donde sale el ejemplo."""
import datetime, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ref_p006 as R

D = datetime.date
V = lambda a, b=None, c=None: None


def ctx(hoy, P, deudas, hoy_filas, sig=None, nudge=None, pagos=(), **fl):
    return R.Ctx(hoy=hoy, P=P, deudas=deudas, filas_hoy=hoy_filas, filas_sig=sig or {}, nudge=nudge or {}, pagos=list(pagos), **fl)


def deu(id, due, bal=100000):
    return {'id': id, 'name': id, 'due': due, 'balance': bal}


R_ = {}
# 6bo.2 regla 1 y 6bo.10: día 31 en noviembre empieza el 30; febrero con el 30 es el 28 (29 en 2028)
assert R.periodo(D(2026, 11, 30), 31) == (D(2026, 11, 30), D(2026, 12, 31))
assert R.periodo(D(2026, 11, 29), 31) == (D(2026, 10, 31), D(2026, 11, 30))
assert R.periodo(D(2027, 2, 28), 30) == (D(2027, 2, 28), D(2027, 3, 30))
assert R.periodo(D(2028, 2, 29), 30) == (D(2028, 2, 29), D(2028, 3, 30))
assert R.periodo(D(2026, 11, 1), 1) == (D(2026, 11, 1), D(2026, 12, 1))     # «te pagan el 1: sale el 1 con las filas reales del mes»
R_['periodos'] = True

# 6bo.2 regla 11: contestó el 30 oct con el 30 (marca 30 nov); el 2 nov pone el 15; no sale hasta el 15 nov y entonces solo con lo que vence del 30 nov al 14 dic
d3 = [deu('p', 5), deu('v', 10), deu('c', 31)]
nd = {'yp': '2026-11-30'}
hoy_n = {'p': {'amt': '₡60,000', 'done': True}, 'v': {'amt': '₡65,000', 'done': True}, 'c': {'amt': '₡90,000', 'done': False}}
assert R.forma_tarjeta(ctx(D(2026, 11, 2), 15, d3, hoy_n, nudge=nd)) is None
assert R.forma_tarjeta(ctx(D(2026, 11, 14), 15, d3, hoy_n, nudge=nd)) is None
c15 = ctx(D(2026, 11, 15), 15, d3, hoy_n, sig={'p': '₡60,000', 'v': '₡65,000', 'c': '₡90,000'}, nudge=nd)
assert R.ventana(c15) == (D(2026, 11, 30), D(2026, 12, 15))
assert [(f['id'], f['ym']) for f in R.filas(c15)] == [('c', '2026-11'), ('p', '2026-12'), ('v', '2026-12')]
assert R.forma_tarjeta(c15) == 'primera'
R_['30_a_15'] = True

# 6bo.3 regla 4 y 6bo.10: febrero con el 30: dos filas de la misma deuda (28 feb y 28 mar), en orden de fecha
cf = ctx(D(2027, 2, 28), 30, [deu('b', 28)], {'b': {'amt': '₡80,000', 'done': False}}, sig={'b': '₡80,000'})
assert [(f['id'], f['ym'], f['fecha'].day) for f in R.filas(cf)] == [('b', '2027-02', 28), ('b', '2027-03', 28)]
# el 29 de marzo con el mes de febrero de 28 días (`min(29, 28)` = 28 en febrero; 29 en marzo)
cf2 = ctx(D(2027, 2, 28), 30, [deu('v', 29)], {'v': {'amt': '₡65,000', 'done': False}}, sig={'v': '₡65,000'})
assert [(f['ym'], f['fecha'].day) for f in R.filas(cf2)] == [('2027-02', 28), ('2027-03', 29)]
# 6bo.3 regla 1: una deuda del 31 dice 30 en una fila de noviembre (día de pago 1)
c1 = ctx(D(2026, 11, 1), 1, [deu('s', 31)], {'s': {'amt': '₡40,000', 'done': False}})
assert [(f['ym'], f['fecha'].day) for f in R.filas(c1)] == [('2026-11', 30)]
# día de pago 31, hoy 30 nov: la deuda del 31 tiene fila el 30 nov y NO el 30 dic (31 dic es el siguiente día de pago)
c31 = ctx(D(2026, 11, 30), 31, [deu('s', 31)], {'s': {'amt': '₡40,000', 'done': False}}, sig={'s': '₡40,000'})
assert [(f['ym'], f['fecha'].day) for f in R.filas(c31)] == [('2026-11', 30)]
# 6bo.3 regla 3: día de pago 15 (hoy 15 oct): Visa del 20 oct y Préstamo del 10 nov; el Préstamo del 10 oct (anterior al 15) no sale
c15b = ctx(D(2026, 10, 15), 15, [deu('v', 20), deu('p', 10)], {'v': {'amt': '₡65,000', 'done': False}, 'p': {'amt': '₡60,000', 'done': True}}, sig={'v': '₡65,000', 'p': '₡60,000'})
assert [(f['id'], f['ym']) for f in R.filas(c15b)] == [('v', '2026-10'), ('p', '2026-11')]
R_['filas'] = True

# 6bo.2 regla 4: la Visa de octubre sin anotar el 30 → no sale; anotada → sale; sin anotar el 1 nov → sale con las filas reales del mes
dv = [deu('p', 10), deu('v', 20), deu('c', 25)]
filas30 = {'p': {'amt': '₡60,000', 'done': True}, 'v': {'amt': '₡65,000', 'done': False}, 'c': {'amt': '₡90,000', 'done': True}}
sig = {'p': '₡60,000', 'v': '₡65,000', 'c': '₡90,000'}
assert R.forma_tarjeta(ctx(D(2026, 10, 30), 30, dv, filas30, sig)) is None
assert R.forma_tarjeta(ctx(D(2026, 10, 31), 30, dv, filas30, sig)) is None
filas30b = dict(filas30); filas30b['v'] = {'amt': '₡65,000', 'done': True}
assert R.forma_tarjeta(ctx(D(2026, 10, 30), 30, dv, filas30b, sig)) == 'primera'
filas1 = {k: {'amt': v['amt'], 'done': False} for k, v in filas30.items()}
assert R.forma_tarjeta(ctx(D(2026, 11, 1), 30, dv, filas1)) == 'primera'
R_['atras'] = True

# 6bo.5: «Recordame» el 30 oct → ypR 2 nov, ypP 30 nov; el 31 oct y el 1 nov no sale; el 2 nov «última»; «Todavía no» la quita; período nuevo: «primera»
paid = {k: {'amt': v['amt'], 'done': True} for k, v in filas30.items()}
c0 = ctx(D(2026, 10, 30), 30, dv, paid, sig)
assert R.forma_tarjeta(c0) == 'primera'
nd = R.tras_recordame(c0)
assert nd == {'ypR': '2026-11-02', 'ypP': '2026-11-30'}
nov = {k: {'amt': v['amt'], 'done': False} for k, v in filas30.items()}
for dia, esp in [(D(2026, 10, 31), None), (D(2026, 11, 1), None), (D(2026, 11, 2), 'ultima'), (D(2026, 11, 5), 'ultima')]:
    f = nov if dia.month == 11 else paid
    assert R.forma_tarjeta(ctx(dia, 30, dv, f, sig if dia.month == 10 else {}, nudge=nd)) == esp, (dia, esp)
cu = ctx(D(2026, 11, 2), 30, dv, nov, {}, nudge=nd)
nd2 = dict(nd); nd2.update(R.tras_todavia_no(cu))
assert nd2['yp'] == '2026-11-30'
assert R.forma_tarjeta(ctx(D(2026, 11, 20), 30, dv, nov, {}, nudge=nd2)) is None
dic = {k: {'amt': v['amt'], 'done': False} for k, v in filas30.items()}
assert R.forma_tarjeta(ctx(D(2026, 12, 1), 30, dv, dic, {}, nudge=nd2)) == 'primera'      # ypP (30 nov) ≠ siguiente (30 dic): ypR se olvida
R_['recordame'] = True

# 6bo.6 regla 5: «Sí» y cerrar sin anotar: vuelve una vez, el día siguiente, solo «Anotar»; con un pago anotado desde «Sí», no; nunca después del fin del período
cs = ctx(D(2026, 10, 30), 30, dv, paid, sig)
nds = R.tras_si(cs)
assert nds == {'yp': '2026-11-30', 'ypS': '2026-10-30'}
assert R.forma_tarjeta(ctx(D(2026, 10, 30), 30, dv, paid, sig, nudge=nds)) is None
assert R.forma_tarjeta(ctx(D(2026, 10, 31), 30, dv, paid, sig, nudge=nds)) == 'anotar'
assert R.forma_tarjeta(ctx(D(2026, 10, 31), 30, dv, paid, sig, nudge=nds, anotar_cerrada=True)) is None
anot = [{'debt': 'p', 'date': '2026-10-30', 'total': 60000, 'mes': '2026-11'}]
assert R.forma_tarjeta(ctx(D(2026, 10, 31), 30, dv, paid, sig, nudge=nds, pagos=anot)) is None
assert R.forma_tarjeta(ctx(D(2026, 12, 1), 30, dv, dic, {}, nudge=nds)) == 'primera'      # el período nuevo: la de siempre, no «Anotar»
R_['si_y_cerrar'] = True

# 6bo.2 regla 3 e/f, regla 5: lo que frena
base = ctx(D(2026, 10, 30), 30, dv, paid, sig)
for k in ('onb', 'wiz', 'tour', 'demo', 'aviso1', 'te_pagan'):
    c = ctx(D(2026, 10, 30), 30, dv, paid, sig, **{k: True})
    assert R.forma_tarjeta(c) is None, k
assert R.forma_tarjeta(ctx(D(2026, 10, 30), 30, [deu('v', 20, 0.4)], {}, {})) is None       # ninguna con ₡1 o más
assert R.forma_tarjeta(ctx(D(2026, 10, 30), 30, [], {}, {})) is None
R_['frena'] = True

# 6bo.8 a: el día de la bienvenida
for v, esp in [('', None), ('0', None), ('32', None), ('-5', None), ('1e1', None), ('15,5', None), (' 7 ', None), ('07', 7), ('1', 1), ('15', 15), ('31', 31), ('30', 30), ('3 1', None)]:
    assert R.dia_valido(v) == esp, (v, esp)
assert R.tras_bienvenida(D(2026, 11, 11), 15) == {'yp': '2026-11-15'}        # el 11 nov, con el 15: el período es 15 oct–14 nov; el siguiente día de pago es el 15 nov
R_['bienvenida'] = True

# 6bo.7 regla 7: `mes` de un archivo
for f, m, esp in [('2026-10-30', '2026-11', '2026-11'), ('2026-12-31', '2027-01', '2027-01'), ('2026-12-31', '2026-12', None), ('2026-10-30', '2026-12', None),
                  ('2026-10-30', '2025-11', None), ('2026-10-30', 'basura', None), ('2026-10-30', 2026, None), ('2026-10-30', '2026-13', None), ('2026-10-30', '2026-1', None)]:
    assert R.mes_de_archivo(f, m) == esp, (f, m, esp)
assert R.mes_de({'date': '2026-10-30', 'mes': '2026-11'}) == '2026-11' and R.mes_de({'date': '2026-10-30'}) == '2026-10'
R_['archivo'] = True

# 6bo.4 regla 5: «hasta el {date}» = el día antes del siguiente día de pago
assert R.hasta_el(ctx(D(2026, 10, 30), 30, dv, paid)) == D(2026, 11, 29)
assert R.hasta_el(ctx(D(2027, 2, 28), 30, dv, paid)) == D(2027, 3, 29)
# 6bo.6 regla 2: «Por pagar» y «Pagaste» juntas dan el total de las filas
pp, pg = R.por_pagar_y_pagaste([('₡60,000', False), ('₡65,000', False), ('₡55,000', True)])
assert (pp, pg) == (125000, 55000)
R_['hoja'] = True

# 6bo.3 regla 7 (A5): la deuda de la bienvenida no tiene fila del mes siguiente; sí su fila del mes de hoy
dob = [dict(deu('b', 5), onb=True), deu('v', 5)]
cb = ctx(D(2026, 10, 30), 30, dob, {'b': {'amt': '₡10,000', 'done': False}, 'v': {'amt': '₡20,000', 'done': False}}, {'b': '₡10,000', 'v': '₡20,000'})
assert [(f['id'], f['ym']) for f in R.filas(cb)] == [('v', '2026-11')]
dob2 = [dict(deu('b', 31), onb=True), deu('v', 5)]
cb2 = ctx(D(2026, 10, 30), 30, dob2, {'b': {'amt': '₡10,000', 'done': False}, 'v': {'amt': '₡20,000', 'done': True}}, {'b': '₡10,000', 'v': '₡20,000'})
assert [(f['id'], f['ym']) for f in R.filas(cb2)] == [('b', '2026-10'), ('v', '2026-11')]
R_['bienvenida_sin_fila_sig'] = True

# 6bo.6 regla 3: la fecha de un adelanto va del día 1 del mes de hoy a hoy
assert R.rango_fecha_adelanto(D(2026, 10, 30)) == (D(2026, 10, 1), D(2026, 10, 30))
for f, esp in [('2026-10-01', True), ('2026-10-30', True), ('2026-09-30', False), ('2026-10-31', False), ('2026-11-01', False), ('', False), ('2026-13-01', False), ('basura', False)]:
    assert R.fecha_vale_en_adelanto(f, D(2026, 10, 30)) == esp, f
R_['rango_fecha'] = True

# 6bo.7 regla 3: la base del mes M
adel = {'debt': 'v', 'date': '2026-10-30', 'mes': '2026-11', 'total': 1}
fut = {'debt': 'v', 'date': '2026-11-20', 'total': 1}
assert R.cuenta_en_la_base(adel, '2026-11') and R.cuenta_en_la_base(adel, '2026-10')          # con `mes` posterior a M cuenta en M
assert not R.cuenta_en_la_base(fut, '2026-10') and R.cuenta_en_la_base(fut, '2026-11')          # sin `mes` solo en el mes de su fecha, aunque sea futura (A6)
assert not R.cuenta_en_la_base(dict(adel, extra=True), '2026-11')
assert not R.cuenta_en_la_base({'debt': 'v', 'date': '2026-09-10', 'total': 1}, '2026-10')
R_['base_del_mes'] = True

# 6bo.7 regla 6 (A1): la racha de «Al día» por `mesDe`: Visa con pagos 10 sep y 10 oct y noviembre adelantado el 30 oct: 3 el 15 nov y el 3 dic; anotado el 1 nov: 3 y 3
vi = [{'id': 'v', 'balance': 100000}]
base = [{'debt': 'v', 'date': '2026-09-10'}, {'debt': 'v', 'date': '2026-10-10'}]
for hoy in (D(2026, 11, 15), D(2026, 12, 3)):
    assert R.racha_al_dia(vi, base + [{'debt': 'v', 'date': '2026-10-30', 'mes': '2026-11'}], hoy) == 3, hoy
    assert R.racha_al_dia(vi, base + [{'debt': 'v', 'date': '2026-11-01'}], hoy) == 3, hoy
# lo que da el mismo estado por la fecha (el mutante): 2 y 0
assert R.racha_al_dia(vi, base + [{'debt': 'v', 'date': '2026-10-30'}], D(2026, 11, 15)) == 2
assert R.racha_al_dia(vi, base + [{'debt': 'v', 'date': '2026-10-30'}], D(2026, 12, 3)) == 0
R_['al_dia'] = True

if __name__ == '__main__':
    print(json.dumps({'caso': 'ref_selftest', **R_, '_resultado': 'PASA'}, ensure_ascii=False))
