# PM-v · casos del escéptico: un pago a medias con céntimos que deja la deuda en menos de ₡1 (DEUDA_EN_CERO, spec 6t.7 punto 6)
from casos import *
import casos as _K
def casos():
    C = {}
    # A · «termina_cero»: Tarjeta Roja termina este mes con lo de más (a = 20,600.72, fila 20,601); pagó 20,600.50: queda en ₡0.22
    bA = [deuda(0, 'Tarjeta Roja', 'card', 20000.70, 36, 5000), deuda(1, 'Banco Azul', 'card', 300000, 24, 12000)]
    C['termina_cero'] = armar(bA, {0: 20600.50}, 40000, 'snowball')
    # B · «termina_medio»: lo mismo pagando 10,000.50: la fila cambia (10,601 contra 10,600) y el final no (₡0 los dos)
    C['termina_medio'] = armar(bA, {0: 10000.50}, 40000, 'snowball')
    # C · «c_cero»: debe menos que su mínimo (c = lo que debe = 4,120.72); pagó 4,120.50: queda en ₡0.22
    bC = [deuda(0, 'Tarjeta Roja', 'card', 4000.70, 36, 5000), deuda(1, 'Banco Azul', 'card', 300000, 24, 12000)]
    C['c_cero'] = armar(bC, {0: 4120.50}, 40000, 'snowball')
    return C
