# cero_onb.py · regla 6y.2 (un pago que deja menos de ₡1 deja la deuda en 0) con «Faltan de anotar»: ¿dropOnb le devuelve los céntimos?
import asyncio, json, sys
from h import *
def est():
    pays = [{'id': 'p0', 'debt': 'onb1', 'date': '2026-10-10', 'total': 49833, 'interest': 833, 'ins': 0}]
    onb = deuda('onb1', 'Faltan de anotar', 'loan', 1000, 1000, 15, apr=20, onb=True, aprAssumed=True, o0=850000, m0=60000)
    return estado([onb, deuda('v', 'Visa', 'card', 300000, 35000, 20, apr=30, b0=300000), deuda('c', 'Carro', 'loan', 500000, 40000, 25, apr=20, b0=500000)], pays, budget=76000)
async def corre(cual):
    out = {}
    async def fn(new):
        s = new(); await s.open(est())
        out['antes'] = await s.ev(ONB)
        await s.ev("async()=>{shPay('onb1',1016.5);await new Promise(r=>setTimeout(r,80));document.querySelectorAll('#sheet details').forEach(x=>x.open=true);}")
        await s.pg.fill('#pTotal', '1016.5'); await s.pg.fill('#pInt', '17')
        await s.ev("async()=>{payConfirm('onb1');await new Promise(r=>setTimeout(r,500));}")
        out['pago'] = await s.ev("()=>S.payments.slice(-1)[0]"); out['tras_pagar'] = await s.ev(ONB)
        await s.pg.clock.set_fixed_time(reloj('2026-12-11')); await s.pg.reload(); await s.pg.wait_for_timeout(600)
        out['mes_siguiente'] = await s.ev(ONB); out['filas_mes_siguiente'] = await s.ev(FILAS)
        out['deudas_texto'] = await s.ev("()=>{tab='debts';render(true);return document.getElementById('view').innerText.replace(/\\s+/g,' ').slice(0,400)}")
        out['errs'] = s.errs; await s.close()
    await con_navegador(fn, cual); return out
print(json.dumps({c: asyncio.run(corre(c)) for c in (sys.argv[1:] or ['vieja', 'nueva'])}, ensure_ascii=False, indent=1))
