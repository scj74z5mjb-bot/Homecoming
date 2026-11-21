# Recalcula el ejemplo del caso 25 con el modelo independiente de Homecoming (fechaquieta_ref.py, f368f892)
import sys, json
sys.path.insert(0, '<tmp>')
import fechaquieta_ref as FQ
from decimal import Decimal as D

def mes_abs(ym, m): y, mm = map(int, ym.split('-')); k = mm - 1 + m - 1; return '%04d-%02d' % (y + k // 12, k % 12 + 1)
ini = dict(d0=(587000, 36.48, 18000), d1=(291000, 36.48, 9000), d2=(172000, 36, 17000))
BUD, MET = 44000, 'avalanche'
def deudas(bals): return [FQ.deuda(i, bals[i], ini[i][1], ini[i][2]) for i in ('d0', 'd1', 'd2')]

# Estado viejo (lo que guardó la app con el guion viejo, datos/extras_r5.json k=25)
viejo_bal = dict(d0=555933, d1=290846, d2=172000)
viejo_pagos = [FQ.pago_normal('d1', '2026-10-14', 9000, 8846), FQ.pago_normal('d0', '2026-10-14', 30000, 0, extra=True), FQ.pago_normal('d0', '2026-10-14', 18000, 16933)]
# chequeo de saldos desde el inicio
print('saldos viejos desde el inicio: d0', 587000 - 30000 - (18000 - 16933), 'd1', 291000 - (9000 - 8846), 'd2', 172000)
for flags in (dict(), dict(h4=True, h8=True)):
    o = FQ.terminas(deudas(viejo_bal), viejo_pagos, '2026-10-14', BUD, MET, **flags); print('octubre viejo', flags, o['N'], o['fin'])
    n = FQ.terminas(deudas(viejo_bal), [], '2026-11-03', BUD, MET, **flags); print('noviembre viejo', flags, n['N'], n['fin'])
# partes del mes de octubre (lo que pide «Cuánto va») desde la base
base = FQ.base_del_mes(deudas(viejo_bal), viejo_pagos, '2026-10-14')
partes, _ = FQ.partes_del_mes(base, BUD, MET)
print('partes octubre (viejo, base):', {k: str(v) for k, v in partes.items()})
# Mes 1 de noviembre desde los saldos viejos
r = FQ.simular(deudas(viejo_bal), BUD, MET)
print('noviembre mes 1: meses', r['meses'])
for i in ('d0', 'd1', 'd2'):
    it = FQ.interes_mes(viejo_bal[i], ini[i][1]); pg = r['pagos'][0][i] if isinstance(r['pagos'][0], dict) else None
    print(' ', i, 'saldo', viejo_bal[i], 'interes', it, 'pago', pg, 'final', r['saldos'][0][i] if isinstance(r['saldos'][0], dict) else None)

# Estado corregido: orden de la prueba (paso 2 normales, paso 3 extras, F3)
# d2: normal 17000 con interés de 172000 al 36 % = 5160, después extra 5000
i_d2 = FQ.interes_mes(172000, 36)
print('interés d2 sobre 172000:', i_d2, '| sobre 167000:', FQ.interes_mes(167000, 36))
d2_orden_prueba = 172000 - (17000 - int(i_d2)) - 5000
d2_orden_kimi = 172000 - 5000 + 5010 - 17000
print('d2 con el orden de la prueba (normal y después extra):', d2_orden_prueba, '| fórmula del informe 172,000 − 5,000 + 5,010 − 17,000 =', d2_orden_kimi)
corr_bal = dict(d0=555933, d1=290846, d2=155160)
corr_pagos = [FQ.pago_normal('d1', '2026-10-14', 9000, 8846), FQ.pago_normal('d2', '2026-10-14', 17000, 5160),
              FQ.pago_normal('d0', '2026-10-14', 30000, 0, extra=True), FQ.pago_normal('d2', '2026-10-14', 5000, 0, extra=True),
              FQ.pago_normal('d0', '2026-10-14', 18000, 16933)]
for flags in (dict(), dict(h4=True, h8=True)):
    o = FQ.terminas(deudas(corr_bal), corr_pagos, '2026-10-14', BUD, MET, **flags); print('octubre corregido', flags, o['N'], o['fin'])
    n = FQ.terminas(deudas(corr_bal), [], '2026-11-03', BUD, MET, **flags); print('noviembre corregido', flags, n['N'], n['fin'], 'calendario', FQ.n_calendario(n))
rr, _b = FQ.terminas(deudas(corr_bal), corr_pagos, '2026-10-14', BUD, MET, detalle=True)
print('final del mes 1 (octubre, corregido):', {k: str(v) for k, v in (rr.get('mes1') or {}).items()})
print('mes_abs nov 40 =', mes_abs('2026-11', 40), '| nov 41 =', mes_abs('2026-11', 41), '| oct 41 =', mes_abs('2026-10', 41))
