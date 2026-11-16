"""Aguinaldo con una sola deuda que el plan termina este mes: ¿a quién nombra «A {name}»? Lee la hoja y las funciones de la app."""
import asyncio, json, sys, os
src = open(os.path.join(os.path.dirname(__file__), 'dif6bn2.py')).read().split('async def main')[0]
exec(compile(src, 'dif6bn2', 'exec'))
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        for app in sys.argv[1:]:
            base = servir(app)
            ctx = await br.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', service_workers='block', timezone_id='America/Costa_Rica', reduced_motion='reduce')
            pg = await ctx.new_page(); await pg.clock.install(time='2026-12-05T10:00:00-06:00')
            for apr, bud in ((20, 200000), (25, 200000), (25, 7000)):   # el último es el control: el plan del mes NO la termina
                est = estado([deuda('c', 'Chica', 'card', 99928.03, 6798.80, 20, apr=apr)], [], budget=bud, salary=3500000, aguinaldo=2000000, aguiYear=2026)
                await pg.goto(base + '/manifest.webmanifest')
                await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(est)])
                await pg.goto(base + '/index.html'); await pg.wait_for_timeout(500)
                o = await pg.evaluate("()=>{const pl={};monthPayments().forEach(x=>{pl[x.d.id]=x;});const d=S.debts[0],x=pl[d.id];return {fila:x?{amount:x.amount,clears:!!x.clears}:null,wiNeed:wiNeed(d,pl),extraTarget:(extraTarget()||{}).name||null,moreNobody:moreNobody(),targetDebt:(targetDebt()||{}).name||null}}")
                await pg.evaluate("()=>shIng(false)"); await pg.wait_for_timeout(200)
                o['hoja'] = await pg.evaluate(TXT, '#ingSug')
                await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(150)
                await pg.evaluate("()=>{try{shExtra()}catch(e){}}"); await pg.wait_for_timeout(150)
                o['anotar_extra_marca'] = await pg.evaluate("()=>{const s=document.querySelector('#xDebt');return s&&s.selectedOptions[0]?s.selectedOptions[0].textContent.trim():null}")
                await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(150)
                await pg.evaluate("()=>{try{shWhatIf('extra')}catch(e){}}"); await pg.wait_for_timeout(150)
                o['ysi_botones'] = await pg.evaluate("()=>[...document.querySelectorAll('#sheet [data-action=whatif][data-k]')].map(b=>b.dataset.k)")
                print(json.dumps({'app': app.split('/')[-2], 'tasa_chica': apr, 'pago_al_mes': bud, **o}, ensure_ascii=False))
            await ctx.close()
        await br.close()
asyncio.run(main())
