# pantallas.py · punto 1: ¿las filas del mes suman el pago del mes en todas las pantallas? Después de pagar la fila de «Faltan de anotar».
# Caso «adversario» (le quedan ₡50,000; su pago ₡3,529) y caso «cola» (le quedan ₡5,000: menos de dos pagos). Vieja y nueva.
# Lee lo que se ve: Deudas («Cuánto va a cada deuda»), Hoy (la hoja «Pagos del mes»), Tu plata («Tus deudas»: pagado y por pagar), y el pago del mes.
import asyncio, json, re, sys
from h import *

def est(saldo):
    pagado = 50000 - saldo
    pays = [{'id': 'p0', 'debt': 'onb1', 'date': '2026-10-10', 'total': pagado + 833, 'interest': 833, 'ins': 0}] if pagado > 0 else []
    onb = deuda('onb1', 'Faltan de anotar', 'loan', saldo, 3529, 15, apr=20, onb=True, aprAssumed=True, o0=850000, m0=60000)
    return estado([onb, deuda('v', 'Visa', 'card', 300000, 35000, 20, apr=30, b0=300000), deuda('c', 'Carro', 'loan', 500000, 40000, 25, apr=20, b0=500000)], pays, budget=78529)
M = "(t)=>{const m=String(t).replace(/[^0-9.\\-−]/g,'').replace('−','-');return Number(m)}"

async def corre(cual):
    out = {}
    async def fn(new):
        for nombre, saldo in [('adversario', 50000), ('cola', 5000)]:
            s = new(); await s.open(est(saldo))
            x = [r for r in await s.ev(FILAS) if r[0] == 'onb1'][0]
            await s.ev(PAGAR, ['onb1', x[2]])
            r = {'pago_del_mes': await s.ev("()=>S.budget")}
            await s.ev("()=>{tab='debts';render(true)}"); await s.pg.wait_for_timeout(400)
            r['deudas_cuanto_va'] = await s.ev(f"()=>{{const m={M};return [...document.querySelectorAll('#splitCard .wz-row')].map(e=>{{const t=e.innerText.replace(/\\s+/g,' ');const a=t.match(/[₡$][0-9,.]+(?=\\s*›?\\s*$)/);return [t.slice(0,60),a?m(a[0]):null]}})}}")
            r['deudas_tu_plan'] = await s.ev("()=>{const t=(document.getElementById('planCard')||{}).innerText||'';return t.replace(/\\s+/g,' ').slice(0,260)}")
            await s.ev("()=>{tab='today';render(true)}"); await s.pg.wait_for_timeout(400)
            await s.ev("()=>shMonth()"); await s.pg.wait_for_timeout(400)
            r['hoy_pagos_del_mes'] = await s.ev(f"()=>{{const m={M};return [...document.querySelectorAll('#payList .mp-row')].map(e=>[e.innerText.replace(/\\s+/g,' ').slice(0,50),m((e.querySelector('.amt')||{{}}).textContent||'')])}}")
            await s.ev("()=>closeSheet(true)"); await s.pg.wait_for_timeout(300)
            await s.ev("()=>{tab='savings';render(true)}"); await s.pg.wait_for_timeout(400)
            txt = await s.ev("()=>document.getElementById('view').innerText.replace(/\\s+/g,' ')")
            pag = re.search(r'Tus deudas Pagado ✓ −₡([0-9,]+)', txt); por = re.search(r'Tus deudas Por pagar −₡([0-9,]+)', txt)
            r['tu_plata'] = {'pagado': int(pag.group(1).replace(',', '')) if pag else 0, 'por_pagar': int(por.group(1).replace(',', '')) if por else 0,
                             'queda': re.search(r'Lo que te queda ₡([0-9,]+)', txt).group(1)}
            sums = {'deudas': sum(a for _, a in r['deudas_cuanto_va'] if a), 'hoy_hoja': sum(a for _, a in r['hoy_pagos_del_mes'] if a),
                    'tu_plata': r['tu_plata']['pagado'] + r['tu_plata']['por_pagar']}
            r['sumas'] = sums; r['cuadra'] = {k: v == r['pago_del_mes'] for k, v in sums.items()}
            r['errs'] = s.errs; out[nombre] = r; await s.close()
    await con_navegador(fn, cual)
    return out

res = {c: asyncio.run(corre(c)) for c in (sys.argv[1:] or ['vieja', 'nueva'])}
print(json.dumps(res, ensure_ascii=False, indent=1))
