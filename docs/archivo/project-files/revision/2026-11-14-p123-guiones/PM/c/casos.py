# PM · estados de la sonda: deudas y pagos como los guarda la app (spec 6bh.3 «Pago a medias» con céntimos). Sin abrir la app.
import importlib.util, os
from decimal import Decimal as D
AQUI = os.path.dirname(os.path.abspath(__file__))
def cargar(nombre):
    s = importlib.util.spec_from_file_location('modelo_' + nombre, os.path.join(AQUI, nombre, 'modelo.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
VIEJO, VIEJO_V, FIX = cargar('viejo'), cargar('viejo_v'), cargar('fix')
HOY, YM = '2026-10-14', '2026-10'

def deuda(i, nombre, tipo, saldo, apr, mn, ins=0):
    return dict(id='d%d' % i, onb=False, name=nombre, type=tipo, balance=saldo, apr=apr, min=mn, due=15, ins=ins)

def pago_hoja(d, total, fecha='2026-10-05', pid=None):
    """«Ya pagué» como la hoja: primero la póliza, después el interés del mes (de la base), el resto es capital. Devuelve el pago y el saldo de hoy."""
    M = FIX; base = D(str(d['balance'])); it = M.interes(base, d['apr']); ins = D(str(d.get('ins', 0)))
    ir = max(D(0), min(it, D(str(total)) - ins)); cap = max(D(0), D(str(total)) - ir - ins)
    p = dict(id=pid or 'p' + d['id'], debt=d['id'], date=fecha, total=float(D(str(total))), interest=float(ir), ins=float(ins), extra=False)
    return p, float(base - cap)

def estado(debts, pagos, bud, met):
    return {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000, 'payday': 30,
            'budget': bud, 'method': met, 'planDone': True, 'debts': debts, 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': pagos,
            'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}

def armar(base, pagos_por, bud, met):
    """base: deudas al inicio del mes; pagos_por: {indice: total}. Devuelve el estado de hoy."""
    hoy = [dict(d) for d in base]; ps = []
    for i, tot in pagos_por.items():
        p, s = pago_hoja(base[i], tot); ps.append(p); hoy[i]['balance'] = s
    return estado(hoy, ps, bud, met)

def gone_de(st):
    """8d.1: lo pagado este mes a deudas quitadas (pagos normales), cada deuda redondeada a colones (como g_de de quitadas_azar.py)"""
    ids = {d['id'] for d in st['debts']}; por = {}
    for p in st['payments']:
        if not p.get('extra') and p['date'].startswith(YM) and p['debt'] not in ids: por[p['debt']] = por.get(p['debt'], D(0)) + D(str(p['total']))
    return sum((v.quantize(D(1), rounding='ROUND_HALF_UP') for v in por.values()), D(0))

def modelo(M, st):
    ds = [dict(d) for d in st['debts']]; ps = st['payments']; b = st['budget']; m = st['method']; g = gone_de(st)
    fin = M.fin_mes1_b(ds, ps, YM, b, m, gone=g)
    return dict(fin=[str(x) for x in fin] if fin is not None else None, terminas=M.terminas_b(ds, ps, YM, b, m, gone=g), nombres=[ds[i]['name'] for i in M.nombres_b(ds, ps, YM, b, m, gone=g)])

def casos():
    C = {}
    # 1 · «medio»: Banco Azul con mínimo ₡12,000.90 recibe solo su mínimo (bola de nieve: lo de más va a Tarjeta Roja); pago a medias de ₡8,000.50
    b1 = [deuda(0, 'Tarjeta Roja', 'card', 100000, 36, 5000), deuda(1, 'Banco Azul', 'card', 300000, 24, 12000.90)]
    C['medio'] = armar(b1, {1: 8000.50}, 37001, 'snowball')
    # 2 · «entero»: lo mismo con un mínimo sin céntimos (₡12,000): basta que lo pagado tenga ,50 o más
    b2 = [deuda(0, 'Tarjeta Roja', 'card', 100000, 36, 5000), deuda(1, 'Banco Azul', 'card', 300000, 24, 12000)]
    C['entero'] = armar(b2, {1: 8000.50}, 37000, 'snowball')
    # 3 · «casi»: pagó ₡12,000.50 de una fila de ₡12,001 con c = ₡12,000.90: al colón está completa, pero el banco no recibe c
    C['casi'] = armar(b1, {1: 12000.50}, 37001, 'snowball')
    # 4 · «borde»: como «medio», con Tarjeta Roja en ₡116,440 (hallado con buscar_borde.py): el ₡1 de Banco Azul decide el mes en que termina el plan
    b4 = [deuda(0, 'Tarjeta Roja', 'card', 116440, 36, 5000), deuda(1, 'Banco Azul', 'card', 300000, 24, 12000.90)]
    C['borde'] = armar(b4, {1: 8000.50}, 37001, 'snowball')
    # 5 · «nombre»: Tarjeta Roja pagada entera (₡0 hoy); Banco Azul y Moto Verde arrancaron el mes con ₡300,000 cada una (hallado con buscar_nombre.py).
    #     Mínimos sin céntimos para que el mes 1 no deje céntimos de K064 (116-Q50); el pago a medias de Banco Azul tiene ,50
    b5 = [deuda(0, 'Tarjeta Roja', 'card', 50000, 36, 5000), deuda(1, 'Banco Azul', 'card', 300000, 24, 12000), deuda(2, 'Moto Verde', 'loan', 300000, 24, 12000)]
    C['nombre'] = armar(b5, {0: 51500, 1: 8000.50}, 49000, 'snowball')
    # 6 · «corto»: ₡5,000 a una deuda quitada dejan el pago del mes bajo los mínimos (6bh.3 «Modo corto»: cada fila pide su mínimo hacia arriba y Faltan usa c)
    st = armar(b1, {1: 8000.50}, 20001, 'snowball'); st['payments'].append(dict(id='g0', debt='q0', name='Quitada 1', date='2026-10-04', total=5000, interest=0, ins=0, extra=False))
    C['corto'] = st
    return C
