"""K013: «Toca pagar el {día}» y el caso sin deudas (R6), en la app de verdad."""
import asyncio, json, os, sys
from playwright.async_api import async_playwright
APP = 'file://' + os.path.abspath(sys.argv[1])
LISTO = "S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};"
FOCO = "()=>{const f=document.querySelector('#view .focus-card');return f?f.innerText.replace(/\\n+/g,' | '):null}"
async def main():
    R = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        casos = [
          ('ejemplo_21oct', '2026-10-21T10:00:00-06:00', "S=sample();"),
          ('ejemplo_21oct_sin_pagos_de_octubre', '2026-10-21T10:00:00-06:00', "S=sample();S.payments=S.payments.filter(p=>p.date<'2026-10-01');"),
          ('ejemplo_2nov_octubre_sin_pagar', '2026-11-02T10:00:00-06:00', "S=sample();S.payments=S.payments.filter(p=>p.date<'2026-10-01');"),
          ('sin_deudas_21oct', '2026-10-21T10:00:00-06:00', "S=sample();S.debts.forEach(d=>d.balance=0);"),
          ('sin_deudas_30oct', '2026-10-30T10:00:00-06:00', "S=sample();S.debts.forEach(d=>d.balance=0);"),
        ]
        for nombre, reloj, js in casos:
            ctx = await b.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR')
            pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
            pg.on('console', lambda m: errs.append('console:' + m.text[:160]) if m.type == 'error' else None)
            await pg.clock.install(time=reloj)
            await pg.goto(APP); await pg.wait_for_timeout(800)
            await pg.evaluate(js + LISTO + "S.lang='es';save(true);tab='today';render()"); await pg.wait_for_timeout(600)
            r = {'hoy_tarjeta': await pg.evaluate(FOCO)}
            r['pagos_del_mes'] = await pg.evaluate("()=>monthPayments().map(x=>({deuda:x.d.name,dia:x.d.due,monto:Math.round(x.amount),pagado:!!x.paid}))")
            await pg.evaluate("tab='savings';render()"); await pg.wait_for_timeout(500)
            r['tu_mes'] = await pg.evaluate("()=>{const e=document.querySelector('#view #mnList, #view .mn-list, #view [id*=mn]');const c=[...document.querySelectorAll('#view .card')].find(c=>/TU MES|Tu mes/i.test(c.innerText));return c?c.innerText.replace(/\\n+/g,' | ').slice(0,600):null}")
            r['errores'] = errs
            R[nombre] = r
            await ctx.close()
        await b.close()
    print(json.dumps(R, ensure_ascii=False, indent=1))
asyncio.run(main())
