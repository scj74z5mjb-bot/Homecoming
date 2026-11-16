# PM · busca, solo con los modelos, un saldo de Tarjeta Roja (al céntimo) donde «Terminás» (terminas_b) cambia entre el modelo viejo y el arreglado.
import casos as K
from decimal import Decimal as D
def st_de(s0, mn1=12000.90, pago=8000.50, bud=37001):
    b = [K.deuda(0, 'Tarjeta Roja', 'card', s0, 36, 5000), K.deuda(1, 'Banco Azul', 'card', 300000, 24, mn1)]
    return K.armar(b, {1: pago}, bud, 'snowball')
def ter(M, s0): st = st_de(s0); return M.terminas_b([dict(d) for d in st['debts']], st['payments'], K.YM, st['budget'], st['method'])
if __name__ == '__main__':
    lo, hi = 100000.00, 160000.00
    n_lo = ter(K.VIEJO, lo)
    # primer salto de meses del modelo viejo por encima de lo
    x = lo
    while ter(K.VIEJO, x) == n_lo: x += 2000
    a, b = x - 2000, x                      # ter(a) = n_lo, ter(b) > n_lo
    a, b = int(round(a * 100)), int(round(b * 100))
    while b - a > 1:
        m = (a + b) // 2
        if ter(K.VIEJO, m / 100) == n_lo: a = m
        else: b = m
    for c in range(a - 300, b + 300, 25):
        s = c / 100; v, f = ter(K.VIEJO, s), ter(K.FIX, s)
        if v != f: print('borde', s, 'viejo', v, 'fix', f)
    print('umbral viejo entre', a / 100, b / 100, 'meses', ter(K.VIEJO, a / 100), ter(K.VIEJO, b / 100), '· fix', ter(K.FIX, a / 100), ter(K.FIX, b / 100))
