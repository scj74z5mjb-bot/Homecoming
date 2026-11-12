import asyncio, json, sys
import os
sys.argv=[sys.argv[0],os.environ.get('APPDIR','/home/user/Homecoming/.claude/worktrees/v760/app'),'/dev/null']  # v7.60
src=open('casos.py',encoding='utf8').read().split('async def main')[0]
exec(src)
EXTRA={
 'k1':('Meta que queda en cero este mes', estado([deuda('t','Tarjeta','card',30000,5000,5,apr=36), deuda('p','Préstamo','loan',450000,25000,15,apr=18)],120000)),
 'k2':('Una deuda que termina este mes', estado([deuda('t','Tarjeta','card',30000,5000,5,apr=36)],60000)),
 'k3':('Tarjeta+Préstamo+Ropa (cuota más pequeña), la más pequeña', estado([deuda('t','Tarjeta','card',900000,45000,5,apr=36), deuda('p','Préstamo','loan',450000,25000,15,apr=18), deuda('ropa','Ropa','cuotas',60000,20000,10)],140000)),
}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        for k,(n,e) in EXTRA.items():
            ctx=await b.new_context(viewport={'width':390,'height':844},service_workers='block',timezone_id='America/Costa_Rica',reduced_motion='reduce')
            pg=await ctx.new_page(); await pg.clock.install(time=RELOJ)
            await pg.goto(BASE+'/manifest.webmanifest'); await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}",[KEY,json.dumps(e)])
            await pg.goto(BASE+'/index.html'); await pg.wait_for_timeout(700)
            await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(600)
            t=await pg.evaluate("()=>{const e=document.getElementById('planCard');return e.innerText}")
            m=await pg.evaluate(MOTOR_JS)
            print('=====',k,n); print(json.dumps({x:m[x] for x in ('payoff','target','end','hits','rankSnow','rankAval')},ensure_ascii=False)); print(t.split('CUÁNTO VA')[0])
            await ctx.close()
        await b.close()
asyncio.run(main())
