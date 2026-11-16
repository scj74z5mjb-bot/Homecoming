# PM-v · DEUDA_EN_CERO (6t.7 punto 6, 6y.2) con un pago con céntimos e «Intereses incluidos» en 0: Banco Azul queda en menos de ₡1 (la app la deja en ₡0 y guarda cero).
# La app no pide nada (fin ? 0). El arreglo propuesto agrega el término de c sin esa precedencia.
from casos import *
def casos():
    C = {}
    ds = [deuda(0, 'Tarjeta Roja', 'card', 50000, 36, 5000), deuda(1, 'Banco Azul', 'card', 0, 24, 12000.90)]
    ps = [dict(id='p1', debt='d1', date='2026-10-05', total=12000.50, interest=0, ins=0, extra=False, cero=0.30)]
    C['cero_sin_interes'] = estado(ds, ps, 27001, 'avalanche')
    # el mismo, con la hoja: interés del mes anotado (240.02 sobre 12,000.80) → la deuda queda en ₡0.30 igual
    ps2 = [dict(id='p1', debt='d1', date='2026-10-05', total=12000.50, interest=240.02, ins=0, extra=False, cero=0.30)]
    ds2 = [dict(d) for d in ds]
    C['cero_con_interes'] = estado(ds2, ps2, 27001, 'avalanche')
    return C
