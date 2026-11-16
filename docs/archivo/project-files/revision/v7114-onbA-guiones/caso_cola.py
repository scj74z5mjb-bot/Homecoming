# caso_cola.py · la cola de «Faltan de anotar»: le queda menos que dos pagos. Al pagar su fila, lo que le queda baja de su pago al mes,
# y min(saldo, pago) vuelve a bajar su pago ese mismo mes. ¿Las filas siguen sumando el pago del mes? Con la vieja y con la nueva.
import asyncio, json, sys
from h import *

def est(saldo_onb=5000, extra=False):
    pagado = 50000 - saldo_onb   # lo que ya le pagaste (capital) en meses anteriores
    pays = [{'id': 'p0', 'debt': 'onb1', 'date': '2026-10-10', 'total': pagado + 833, 'interest': 833, 'ins': 0}] if pagado > 0 else []
    if extra:   # el mismo capital, pero anotado como plata extra de este mes («Me cayó plata extra»)
        pays = [{'id': 'p0', 'debt': 'onb1', 'date': '2026-11-02', 'total': pagado, 'interest': 0, 'ins': 0, 'extra': True}]
    onb = deuda('onb1', 'Faltan de anotar', 'loan', saldo_onb, 3529, 15, apr=20, onb=True, aprAssumed=True, o0=850000, m0=60000)
    visa = deuda('v', 'Visa', 'card', 300000, 35000, 20, apr=30, b0=300000)
    carro = deuda('c', 'Carro', 'loan', 500000, 40000, 25, apr=20, b0=500000)
    return estado([onb, visa, carro], pays, budget=78529, method='snowball')

async def main(cual, saldo, extra):
    async def fn(new):
        s = new(); await s.open(est(saldo, extra))
        out = {'app': cual, 'saldo_onb': saldo, 'extra': extra, 'onb_antes': await s.ev(ONB), 'filas_antes': await s.ev(FILAS)}
        fila = [r for r in out['filas_antes'] if r[0] == 'onb1'][0]
        await s.ev(PAGAR, ['onb1', fila[2]])
        out['pago_nuevo'] = await s.ev("()=>{const p=S.payments[S.payments.length-1];return [p.debt,p.total,p.interest]}")
        out['onb_despues'] = await s.ev(ONB); out['filas_despues'] = await s.ev(FILAS)
        out['suma_antes'] = sum(r[2] + r[3] for r in out['filas_antes']); out['suma_despues'] = sum(r[2] + r[3] for r in out['filas_despues'])
        out['budget'] = await s.ev("()=>S.budget"); out['errs'] = s.errs
        print(json.dumps(out, ensure_ascii=False))
        await s.close()
    await con_navegador(fn, cual)

for c in sys.argv[1:] or ['vieja', 'nueva']:
    for saldo, extra in [(5000, False), (6000, False), (5000, True)]:
        asyncio.run(main(c, saldo, extra))
