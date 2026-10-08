# ¿La fecha de cada compra a cuotas de la opción 3 (simulación desde el inicio del mes) coincide con «La próxima termina en» y con la hoja «Tus cuotas»?
import asyncio, json, sys
exec(open('meta.py',encoding='utf8').read().split('def C(')[0])
JS=r"""()=>{const st=monthStart(),R=simulate(st,S.budget,S.method);const cu=S.debts.filter(d=>d.type==='cuotas');const ne=cuoNextEnd(cu);
 return {simulacion:st.filter(d=>d.type==='cuotas').map(d=>d.name+' '+monthsLabel(R.payoff[d.id],0)),proxima:ne?t('cuo_next',{month:cuoMonthText(ne)}):null,
 fila:[...document.querySelectorAll('#cuoGroup, #view .row-btn')].map(e=>e.innerText.replace(/\n/g,' | ')).filter(x=>/Tus cuotas|Ropa|Tele/.test(x))};}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        for k in ('d','e','g','h'):
            e=CASOS[k][1]
            ctx=await b.new_context(viewport={'width':390,'height':844},service_workers='block',timezone_id='America/Costa_Rica')
            pg=await ctx.new_page(); await pg.clock.install(time=RELOJ)
            await pg.goto(BASE+'/manifest.webmanifest'); await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}",[KEY,json.dumps(e)])
            await pg.goto(BASE+'/index.html'); await pg.wait_for_timeout(600)
            await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(500)
            print(k, json.dumps(await pg.evaluate(JS),ensure_ascii=False))
            await ctx.close()
        await b.close()
asyncio.run(main())
