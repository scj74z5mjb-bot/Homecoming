# caso_adv.py · el caso del adversario: bienvenida ₡850,000 con pago ₡60,000; anotadas ₡800,000; «Faltan de anotar» ₡50,000 paga ₡3,529.
# Se paga su fila desde la hoja de pagar y se mira: su pago al mes, las filas del mes y la suma contra el pago del mes. Con la vieja y con la nueva.
import asyncio, json, sys
from h import *

def est():
    onb = deuda('onb1', 'Faltan de anotar', 'loan', 50000, 3529, 15, apr=20, onb=True, aprAssumed=True, o0=850000, m0=60000)
    visa = deuda('v', 'Visa', 'card', 300000, 35000, 20, apr=30, b0=300000)
    carro = deuda('c', 'Carro', 'loan', 500000, 40000, 25, apr=20, b0=500000)
    return estado([onb, visa, carro], budget=78529, method='snowball')

async def main(cual):
    async def fn(new):
        s = new(); await s.open(est())
        out = {'app': cual, 'onb_antes': await s.ev(ONB), 'filas_antes': await s.ev(FILAS), 'budget': await s.ev("()=>S.budget")}
        await s.ev(PAGAR, ['onb1', 3529])
        out['pagos'] = await s.ev("()=>S.payments.map(p=>[p.debt,p.total,p.interest,p.ins])")
        out['onb_despues'] = await s.ev(ONB); out['filas_despues'] = await s.ev(FILAS)
        out['suma_despues'] = sum(r[2] + r[3] for r in out['filas_despues'])
        out['errs'] = s.errs
        print(json.dumps(out, ensure_ascii=False))
        await s.close()
    await con_navegador(fn, cual)

for c in sys.argv[1:] or ['vieja', 'nueva']: asyncio.run(main(c))
