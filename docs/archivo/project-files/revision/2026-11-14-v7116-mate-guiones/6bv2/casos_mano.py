import json, sys
sys.path.insert(0, '<revisor>/v116/tree/pruebas/v7116')
import _c116 as C
D, P = C.deuda, C.pago
Q = lambda tot, dia='2026-10-03', id='gq': P(id, 'q0', dia, tot, name='Quitada 1', extra=False)
def E(debts, ps, bud, met='snowball'):
    return C.estado(debts, ps, budget=bud, method=met, salary=900000, essentials=400000, payday=30)
casos = {}
# E1: more0 y el plan termina en el mes 1 (las dos se pagan con sus mínimos)
casos['E1_termina_mes1'] = E([D('a','Tarjeta Roja','card',3000.30,5000,15,apr=24), D('b','Banco Azul','loan',4000,5000,15,apr=30)], [Q(20000)], 25000)
# E2: more0, el plan termina en el mes 2 con los mínimos; el mes 1 solo deja céntimos a Tarjeta Roja
casos['E2_termina_mes2_minimos'] = E([D('a','Tarjeta Roja','card',8000,5000.45,15,apr=24), D('b','Banco Azul','loan',9000,6000,15,apr=24)], [Q(30000)], 35000)
# E3: more0; los céntimos de K064 terminan Tarjeta Roja en el mes 1 (saldo + interés − mínimo = ₡0.30)
casos['E3_centimos_terminan'] = E([D('a','Tarjeta Roja','card',5000.30,5000,15,apr=0), D('b','Banco Azul','loan',300000,15000.45,15,apr=24), D('c','Casa Gris','card',400000,20000,15,apr=30)], [Q(40000)], 60000)
# E4: sin more0 por el interés anotado (8e.5): Tarjeta Roja pagó su mínimo (₡9,000 de interés) y después ₡290,000 de plata extra
e4d = lambda bmin: [D('a','Tarjeta Roja','card',4000,15000,15,apr=36), D('b','Banco Azul','loan',400000,bmin,15,apr=24), D('c','Casa Gris','card',200000,10000,15,apr=30)]
e4p = [P('p1','a','2026-10-05',15000,interest=9000,extra=False), P('p2','a','2026-10-08',290000,interest=0,extra=True), Q(30000)]
casos['E4_int1_centimos'] = E(e4d(20000.45), e4p, 72000)
casos['E4b_int1_sin_centimos'] = E(e4d(20000), e4p, 72000)
casos['E4c_int1_short'] = E(e4d(20000.45), e4p, 44000)
# E5: modo «cubierto» (D1): un pago de la bienvenida de ₡60,000 a la deuda de la bienvenida, ya quitada; Casa Gris chica
pre = P('pp','onb0','2026-10-03',60000,pre=1,extra=False)
casos['E5_cubierto'] = E([D('a','Tarjeta Roja','card',300000,15000.45,15,apr=36), D('b','Banco Azul','loan',500000,20000,15,apr=24), D('c','Casa Gris','card',20000,5000,15,apr=30)], [pre], 55000)
# E5b: modo «repartir» (share) con more0
e5d = lambda: [D('a','Tarjeta Roja','card',300000,15000.45,15,apr=36), D('b','Banco Azul','loan',500000,20000,15,apr=24), D('c','Casa Gris','card',20000,5000,15,apr=30)]
casos['E5b_share'] = E(e5d(), [P('pp','onb0','2026-10-03',14999,pre=1,extra=False)], 55000)
casos['E5c_ask'] = E(e5d(), [P('pp','onb0','2026-10-03',20000,pre=1,extra=False)], 55000)
json.dump(casos, open('casos_mano.json','w'), ensure_ascii=False, indent=1)
print(list(casos))
