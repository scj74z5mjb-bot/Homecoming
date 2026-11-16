# Ronda 7 (17 oct): cazatest 5026 con modelo.py (escrito desde el spec), con y sin 8e.5 (el interés ya anotado este mes).
# Estado: el W de la salida de App (/mnt/project-files/app/caza5026/caza5000-despues.json, pasos 15 y 16) y sus pagos normales del mes.
from decimal import Decimal as D
import modelo as M
YM = '2026-10'
def W(t2, onb_bal, onb_min):
    return [dict(id='f', name='Faltan de anotar', type='loan', onb=True, balance=onb_bal, apr=20, min=onb_min, ins=0),
            dict(id='t2', name='Tarjeta 2', type='card', onb=False, balance=t2, apr=0, min=3000, ins=0),
            dict(id='p3', name='Préstamo 3', type='loan', onb=False, balance=29000, apr=31.5, min=20000, ins=0),
            dict(id='c4', name='Compra 4', type='cuotas', onb=False, balance=182000, apr=0, min=14000, ins=0)]
ps = [dict(id='a', debt='p3', date='2026-10-05', total=162000, interest=0, ins=0, extra=False),
      dict(id='b', debt='p3', date='2026-10-05', total=1000, interest=0, ins=0, extra=False),
      dict(id='c', debt='t2', date='2026-10-06', total=1000, interest=200, ins=0, extra=False)]
for t2, ob, om, bud in [(1000, 216200, 19283, 68283), (1500, 215700, 19238, 68738)]:
    ds = W(t2, ob, om); B = M.base_f1(ds, ps, YM)
    con = M.partes_mes(B, bud, 'snowball', int1=M.anotado(ds, ps, YM), orden1=M.orden1_de(ds, ps, YM))
    sin = M.partes_mes(B, bud, 'snowball')
    pag = [sum(p['total'] for p in ps if p['debt'] == d['id']) for d in ds]
    print('Tarjeta 2 hoy', t2, '| base', [float(b['balance']) for b in B])
    print('   partes con 8e.5', [int(x) for x in con], '-> fila Tarjeta 2', int(con[1]) - pag[1], '| este mes', sum(max(int(x), p) for x, p in zip(con, pag)))
    print('   partes sin 8e.5', [int(x) for x in sin], '-> fila Tarjeta 2', int(sin[1]) - pag[1], '| este mes', sum(max(int(x), p) for x, p in zip(sin, pag)))
