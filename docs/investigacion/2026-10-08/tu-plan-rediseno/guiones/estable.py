# ¿Salta la fecha de fin al pagar lo del mes? Paso 5 real (Revisar mi plan) y la alternativa: simular desde los saldos del inicio del mes.
import asyncio, json, sys
exec(open('meta.py',encoding='utf8').read().split('JS=r"""')[0])
JS=r"""()=>{const st=monthStart(),R0=simulate(st,S.budget,S.method),tg=targetDebt(),i=S.debts.indexOf(tg);
 const lab=m=>monthsLabel(m,0);
 return {inicio_fin:R0.ok?lab(R0.months):null,inicio_meta:tg&&R0.payoff[st[i].id]?lab(R0.payoff[st[i].id]):null,
   por_deuda:st.filter(d=>d.balance>.005).map(d=>d.name+' '+lab(R0.payoff[d.id]))};}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        for k,e in ESC.items():
            ctx=await b.new_context(viewport={'width':390,'height':844},service_workers='block',timezone_id='America/Costa_Rica')
            pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda x:errs.append(str(x)))
            await pg.clock.install(time=RELOJ)
            await pg.goto(BASE+'/manifest.webmanifest'); await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}",[KEY,json.dumps(e)])
            await pg.goto(BASE+'/index.html'); await pg.wait_for_timeout(600)
            alt=await pg.evaluate(JS)
            await pg.evaluate("()=>{wizOpen();}"); await pg.wait_for_timeout(400)
            await pg.evaluate("()=>{wiz.step=5;renderWiz();}"); await pg.wait_for_timeout(600)
            t=await pg.evaluate("()=>{const s=document.querySelector('section.wiz');return s?s.innerText:''}")
            fin=[l for l in t.split('\n') if 'Terminás todo' in l or 'queda en cero' in l]
            print(f'{k:38s} PASO5: {fin}\n{"":38s} INICIO DEL MES: {json.dumps(alt,ensure_ascii=False)} {errs}')
            await ctx.close()
        await b.close()
asyncio.run(main())
