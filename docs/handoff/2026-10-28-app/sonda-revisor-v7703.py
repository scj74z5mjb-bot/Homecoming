"""Sonda del revisor (no es prueba del repo): casos de 6t.7 que nadie probó. Imprime JSON; no asserta."""
import asyncio, json, os, sys
sys.path.insert(0, os.path.join(os.environ['W7703'], 'pruebas', 'lista6l'))
from _comun import estado, deuda, pago, inyectar, esperar, APP
from playwright.async_api import async_playwright
CHROME = os.environ.get('CHROME')
D3 = lambda vb, **k: [deuda('a', 'Tarjeta BAC', 'card', 310000, 15000, 5, apr=36), deuda('b', 'Préstamo', 'loan', 900000, 40000, 15, apr=20),
                      deuda('c', 'Visa', 'card', vb, 8000, 25, apr=40, **k)]
JS = """()=>({rows:monthPayments().map(x=>({id:x.d.id,amount:x.amount,paid:!!x.paid,part:x.part,rest:x.rest,all:!!x.all,fin:!!x.fin,plan:x.plan})),
  parts:monthParts(),free:freeCash(),live:S.debts.map(d=>[d.id,d.balance,liveName(d)]),
  pagos:[...document.querySelectorAll('#view .row-btn, #view .mn-row, #view .brk-row')].map(e=>e.innerText.replace(/\\s+/g,' ').trim()).filter(t=>/Visa|Tarjeta|Préstamo/.test(t)).slice(0,6)})"""
CASOS = {
 # (reloj, estado)
 'A_nov_visa_0.60_sin_pagos': ('2026-11-02T10:00:00-06:00', estado(D3(0.60), [pago('p1','c','2026-10-10',30000)])),
 'B_nov_visa_0.40_sin_pagos': ('2026-11-02T10:00:00-06:00', estado(D3(0.40), [pago('p1','c','2026-10-10',30000)])),
 'C_oct_visa_0.50_solo_extra': ('2026-10-12T10:00:00-06:00', estado(D3(0.50), [dict(pago('p1','c','2026-10-10',30000), extra=True)])),
 'D_oct_visa_0.50_regular': ('2026-10-12T10:00:00-06:00', estado(D3(0.50), [pago('p1','c','2026-10-10',30000)])),
 'E_oct_visa_0_pagada_corta_X29': ('2026-10-12T10:00:00-06:00', estado(D3(0), [pago('p1','c','2026-10-10',1000)])),
 'F_dolares_visa_0.99_regular': ('2026-10-12T10:00:00-06:00', estado([deuda('u1','Card','card',0.99,150,5,apr=30),deuda('u2','Loan','loan',8000,200,15,apr=18)], [pago('p1','u1','2026-10-10',300)], cur='$', salary=2500, essentials=1200, budget=600)),
 'G_oct_visa_0_pago_cubre_tras_deshacer_sin_pago': ('2026-10-12T10:00:00-06:00', estado(D3(1000), [])),
 'H_oct_visa_0_pagada_corta_quincena_sin_pro': ('2026-10-12T10:00:00-06:00', estado(D3(0), [pago('p1','c','2026-10-10',1000), pago('p2','a','2026-10-05',58967), pago('p3','b','2026-10-06',40000)])),
}
async def main():
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for k, (reloj, est) in CASOS.items():
            ctx = await b.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', service_workers='block')
            pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('console', lambda m: errs.append(m.text[:150]) if m.type == 'error' else None)
            await pg.clock.install(time=reloj)
            await pg.goto(APP); await esperar(pg, 500)
            await inyectar(pg, est)
            r = await pg.evaluate(JS); r['errores'] = errs
            out[k] = r
            await ctx.close()
        await b.close()
    print(json.dumps(out, ensure_ascii=False, indent=1))
asyncio.run(main())
