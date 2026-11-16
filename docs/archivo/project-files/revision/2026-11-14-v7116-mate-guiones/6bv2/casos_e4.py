import json, sys
sys.path.insert(0, '<revisor>/v116/tree/pruebas/v7116')
import _c116 as C
D, P = C.deuda, C.pago
Q = lambda tot: P('gq', 'q0', '2026-10-03', tot, name='Quitada 1', extra=False)
def E(debts, ps, bud, met='snowball'):
    return C.estado(debts, ps, budget=bud, method=met, salary=900000, essentials=400000, payday=30)
e4d = lambda bmin, cbal: [D('a','Tarjeta Roja','card',4000,15000,15,apr=36), D('b','Banco Azul','loan',400000,bmin,15,apr=24), D('c','Casa Gris','card',cbal,10000,15,apr=30)]
e4p = [P('p1','a','2026-10-05',15000,interest=9000,extra=False), P('p2','a','2026-10-08',290000,interest=0,extra=True), Q(30000)]
casos = {}
casos['E4d_int1_centimos'] = E(e4d(20000.45, 30000), e4p, 72000)
casos['E4e_int1_sin_centimos'] = E(e4d(20000, 30000), e4p, 72000)
# control: sin el pago extra de Tarjeta Roja (sin interés anotado de más) -> el mes 1 queda en los mínimos y more0 es verdadero
e4p2 = [P('p1','a','2026-10-05',15000,interest=9000,extra=False), Q(30000)]
casos['E4f_sin_extra'] = E([D('a','Tarjeta Roja','card',294000,15000,15,apr=36), D('b','Banco Azul','loan',400000,20000.45,15,apr=24), D('c','Casa Gris','card',30000,10000,15,apr=30)], e4p2, 72000)
json.dump(casos, open('casos_e4.json','w'), ensure_ascii=False, indent=1)
