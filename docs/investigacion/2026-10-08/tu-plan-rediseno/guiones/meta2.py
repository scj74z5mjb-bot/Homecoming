# Regla 2 corregida: la meta del motor (target de monthSplit con los saldos del inicio del mes) contra targetDebt(), en los 10 casos y al pagar.
import asyncio, json, sys
exec(open('meta.py',encoding='utf8').read().split('JS=r"""')[0])
JS=r"""()=>{const st=monthStart(),sp=monthSplit(st,S.budget,S.method),m=sp.target!=null?S.debts[sp.target]:null,tg=targetDebt();
 return {motor:m?m.name:null,motor_saldo_hoy:m?Math.round(m.balance):null,targetDebt:tg?tg.name:null};}"""
TODO=dict((k,v[1]) for k,v in CASOS.items()); TODO.update(ESC)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        for k,e in TODO.items():
            ctx=await b.new_context(viewport={'width':390,'height':844},service_workers='block',timezone_id='America/Costa_Rica')
            pg=await ctx.new_page(); await pg.clock.install(time=RELOJ)
            await pg.goto(BASE+'/manifest.webmanifest'); await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}",[KEY,json.dumps(e)])
            await pg.goto(BASE+'/index.html'); await pg.wait_for_timeout(500)
            print(f'{k:38s}', json.dumps(await pg.evaluate(JS),ensure_ascii=False))
            await ctx.close()
        await b.close()
asyncio.run(main())
