# PM · busca, solo con los modelos, un saldo de Moto Verde donde «Lo de más va a» (nombres_b) cambia entre el modelo viejo y el arreglado.
# Mínimos sin céntimos (así el mes 1 no deja céntimos de K064 que nombren a otra, 116-Q50) y el pago a medias de Banco Azul con ,50.
import casos as K
def st_de(s2, mn1=12000):
    b = [K.deuda(0, 'Tarjeta Roja', 'card', 50000, 36, 5000), K.deuda(1, 'Banco Azul', 'card', 300000, 24, mn1), K.deuda(2, 'Moto Verde', 'loan', s2, 24, 12000)]
    return K.armar(b, {0: 51500, 1: 8000.50}, 49000, 'snowball')
def nom(M, s2): st = st_de(s2); ds = [dict(d) for d in st['debts']]; return [ds[i]['name'] for i in M.nombres_b(ds, st['payments'], K.YM, st['budget'], st['method'])]
if __name__ == '__main__':
    for s in range(299990, 300010):
        v, f = nom(K.VIEJO, s), nom(K.FIX, s)
        print(s, 'viejo', v, 'fix', f, '<-- cambia' if v != f else '')
