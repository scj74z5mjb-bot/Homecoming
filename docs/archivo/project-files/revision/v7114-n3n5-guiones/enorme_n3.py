"""enorme_n3.py · Revisión, 12 nov · una compra a cuotas con muchísimas cuotas (V750-4) y el último pago más corto (6bs.3 punto 5): ¿el aviso aparte
cae en una fecha que existe? python3 enorme_n3.py <app>"""
import asyncio, json, re, sys
sys.path.insert(0, '/tmp/claude-0/wn3/pruebas/v7114/p006')
from _p006 import abrir, est, deuda, async_playwright, CHROME, hacer_nueva  # noqa
CASOS = [(1e6, 0.03), (123456789, 7), (1e21, 3), (5e9, 0.07), (1000000.5, 1)]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        ctx, pg, errs = await abrir(nueva, est([deuda('t', 'Tele', 'cuotas', 100000, 20000, 15, apr=0)], [], payday=10, budget=20000), '2026-11-11')
        for bal, mn in CASOS:
            r = await pg.evaluate("([b,m])=>{S.debts[0].balance=b;S.debts[0].min=m;S.payments=[];let ics,sub;try{ics=remindersICS();sub=remindersICS(true)}catch(e){return {err:String(e)}};const ev=x=>x.replace(/\\r\\n /g,'').split('BEGIN:VEVENT').slice(1).filter(e=>e.includes('UID:homecoming-t')).map(e=>e.split('\\r\\n').filter(l=>/^(UID|DTSTART|RRULE|DESCRIPTION):/.test(l)).join(' | '));return {faltan:cuoLeft(S.debts[0]),archivo:ev(ics),sub:ev(sub)}}", [bal, mn])
            print(json.dumps({'saldo': bal, 'cuota': mn, **r}, ensure_ascii=False))
        print('errores', [e for e in errs if 'favicon' not in e][:5])
        await ctx.close(); await b.close()
asyncio.run(main())
