import asyncio, json
import harness as H, fijos as F
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=H.CHROME); errs=[]
        for ver in ('base','c2'):
            pg = await H.abrir(br, H.servir(H.VERS[ver]), errs, ver)
            hoy, st = F.CASOS['spec']
            await pg.clock.set_fixed_time(hoy + 'T10:00:00-06:00')
            await pg.evaluate(H.CARGAR, [H.KEY, json.dumps(st)])
            r = await pg.evaluate("""()=>{const pre=monthPayments().map(x=>[x.d.name,x.plan,x.d.min,dueMin(x.d),x.amount,!!x.paid]);
              const x=monthPayments().find(z=>z.d.id==='b'),tot=Math.round(x.amount);payCommit('b',tot,0,0,localISO(),false);
              const y=monthPayments().find(z=>z.d.id==='b');const paid=S.payments.filter(p=>p.debt==='b').reduce((a,p)=>a+p.total,0);
              return {antes:pre,ya_pague_trae:tot,fila_tele_pagada:!!y.paid,pagado_a_tele:paid,cuota:200.5};}""")
            print(ver, json.dumps(r, ensure_ascii=False))
        await br.close()
asyncio.run(main())
