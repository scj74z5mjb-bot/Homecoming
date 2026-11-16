# armar.py · H5: un estado guardado por una versión anterior a la v7.59 (pago a la de la bienvenida sin pre:1, plan sin armar) — el de iniciotest c2:
# bienvenida ₡100,000 / ₡50,000, ₡20,000 pagados, Tarjeta BAC ₡50,000 anotada. ¿Cuánto paga «Faltan de anotar» al abrir y después de armar el plan
# (S.planDone=true y dropOnb(), lo que hace el final de Armá tu plan)? Spec: 50,000 × 30,000 ÷ 80,000 = 18,750 en los dos momentos.
import asyncio, json, sys
from h import *
def est():
    o = deuda('onb1', 'Todas mis deudas', 'loan', 80000, 50000, 15, apr=20, onb=True, aprAssumed=True)
    t = deuda('t', 'Tarjeta BAC', 'card', 50000, 10000, 20, apr=30, b0=50000)
    return estado([o, t], [{'id': 'p0', 'debt': 'onb1', 'date': '2026-10-15', 'total': 20000, 'interest': 0, 'ins': 0}], budget=60000, planDone=False)
async def corre(cual):
    R = {}
    async def fn(new):
        s = new(); await s.open(est())
        R['al_abrir'] = await s.ev(ONB); R['pre_guardado'] = await s.ev("()=>S.payments.map(p=>p.pre||0)")
        await s.ev("()=>{S.planDone=true;dropOnb();save(true);render(true)}"); await s.pg.wait_for_timeout(300)
        R['plan_armado'] = await s.ev(ONB)
        await s.pg.reload(); await s.pg.wait_for_timeout(500); R['tras_recargar'] = await s.ev(ONB); R['errs'] = s.errs; await s.close()
    await con_navegador(fn, cual); return R
print(json.dumps({c.split('/')[-1]: asyncio.run(corre(c)) for c in (sys.argv[1:] or ['vieja', 'nueva'])}, ensure_ascii=False))
