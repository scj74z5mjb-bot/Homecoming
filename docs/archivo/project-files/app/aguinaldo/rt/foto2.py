import asyncio, os, sys, json
sys.path.insert(0, '/tmp/claude-0/w7114a/pruebas/v7114'); sys.path.insert(0, '/tmp/claude-0/w7114a/pruebas/v766')
import aguinaldo as A
D = lambda n, nm, bal, mn, apr=30: (n, nm, bal, mn, apr)
sc = A.sc_simple(agu=60000000, ess=30000000, fund=0, nom='Tarjeta', deb=[D('t', 'Tarjeta', 15000000, 3000000, 36)], budget=6000000)
LET = "(m)=>{document.querySelectorAll('#toast,.toast').forEach(e=>e.style.display='none');const L=document.createElement('div');L.textContent=m;L.style.cssText='position:fixed;right:18px;top:18px;z-index:99999;font:800 96px/1 system-ui;color:#d33;text-shadow:0 0 6px #fff';document.body.appendChild(L)}"
async def main():
    async with A.async_playwright() as pw:
        br = await pw.chromium.launch(executable_path=A.CHROME); nueva = A.hacer_nueva(br)
        for m in ['R','T']:
            for tema in ['light','dark']:
                ctx, pg, errs = await nueva(440, 956, reloj=A.reloj_de(A.fecha('2026-12-05')))
                await A.poner(pg, A.a_estado(sc, 'es', tema), espera=300); await A.abrir_hoja(pg, 'es'); await pg.wait_for_timeout(600)
                if m == 'T': await pg.click('[data-action=agui-sobra][data-v=fund]'); await pg.wait_for_timeout(300)
                await pg.evaluate("document.getElementById('ingSug').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(300)
                await pg.evaluate(LET, m); await pg.wait_for_timeout(150)
                await pg.screenshot(path=f'/tmp/claude-0/sp-rt/rt2-{m}-{"dia" if tema=="light" else "noche"}.png'); print(m, tema, errs); await ctx.close()
        await br.close()
asyncio.run(main())
