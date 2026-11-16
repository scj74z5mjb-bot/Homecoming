# PM-v · caso N2 (6by.2): el mínimo no cubre el interés; pago con céntimos casi igual a c. La fila pasa de ✓ (regla de siempre) a «Faltan ₡1» (6bh.3),
# y el final del mes sale por la otra rama de fin_mes1_b (la de «algo que falta», 8e.1 B) en vez de la de N2 con la fila pagada.
from casos import *
def casos():
    C = {}
    b = [deuda(0, 'Tarjeta Roja', 'card', 50000, 12, 5000), deuda(1, 'Banco Azul', 'card', 100000, 36, 2000.90)]
    C['n2_casi'] = armar(b, {1: 2000.50}, 17001, 'snowball')
    C['n2_medio'] = armar(b, {1: 1000.50}, 17001, 'snowball')
    return C
