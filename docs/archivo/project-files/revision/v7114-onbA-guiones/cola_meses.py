# cola_meses.py · «la cola» mes a mes: le quedan ₡5,000 a «Faltan de anotar» (su pago ₡3,529). Cada mes, el 11, se paga cada fila con lo que pide
# (la de «Faltan de anotar» primero) y se mira: su saldo y su pago, la parte de cada fila antes y después de pagarla, y la suma contra el pago del mes.
# ¿Termina? ¿Las filas suman el pago del mes? Con la vieja, la nueva y los arreglos candidatos (rutas por argumento).
import asyncio, json, sys
from h import *

def est():
    pays = [{'id': 'p0', 'debt': 'onb1', 'date': '2026-10-10', 'total': 45833, 'interest': 833, 'ins': 0}]
    onb = deuda('onb1', 'Faltan de anotar', 'loan', 5000, 3529, 5, apr=20, onb=True, aprAssumed=True, o0=850000, m0=60000)
    return estado([onb, deuda('v', 'Visa', 'card', 300000, 35000, 20, apr=30, b0=300000), deuda('c', 'Carro', 'loan', 500000, 40000, 25, apr=20, b0=500000)], pays, budget=78529)

MESES = ['2026-11-11', '2026-12-11', '2027-01-11', '2027-02-11', '2027-03-11']

async def corre(cual):
    out = []
    async def fn(new):
        s = new(); await s.open(est(), iso=MESES[0])
        for k, dia in enumerate(MESES):
            if k: await s.pg.clock.set_fixed_time(reloj(dia)); await s.pg.reload(); await s.pg.wait_for_timeout(500)
            antes = await s.ev(FILAS); onb0 = await s.ev(ONB)
            for row in sorted([r for r in antes if not r[6] and not r[7] and r[2] > 0], key=lambda r: r[0] != 'onb1'):
                cur = [r for r in await s.ev(FILAS) if r[0] == row[0]]
                if cur and not cur[0][6] and cur[0][2] > 0: await s.ev(PAGAR, [row[0], cur[0][2]])
            desp = await s.ev(FILAS); onb1 = await s.ev(ONB)
            out.append({'mes': dia[:7], 'onb_al_abrir': [(o['balance'], o['min']) for o in onb0], 'partes_al_abrir': {r[0]: r[5] for r in antes},
                        'onb_tras_pagar': [(o['balance'], o['min']) for o in onb1], 'partes_tras_pagar': {r[0]: r[5] for r in desp},
                        'pagado': {r[0]: r[4] if r[6] else None for r in desp}, 'suma_filas': sum((r[4] if r[6] else r[2] + r[3]) for r in desp),
                        'pago_del_mes': await s.ev("()=>S.budget"), 'termina': await s.ev("()=>{try{const Q=planEndQ(S.debts,S.budget,S.method,plan(),monthPayments());return monthsLabel(Q.m,Q.sh)}catch(e){return String(e)}}")})
        out.append({'errs': s.errs}); await s.close()
    await con_navegador(fn, cual)
    return out

res = {c.split('/')[-1]: asyncio.run(corre(c)) for c in (sys.argv[1:] or ['vieja', 'nueva'])}
print(json.dumps(res, ensure_ascii=False, indent=1))
