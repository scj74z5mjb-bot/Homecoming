# Guarda el outerHTML de #planCard y de la barra/encabezado para los casos b y g (sin arte), para copiar su estructura
import asyncio, json, sys, re
import os
sys.argv=[sys.argv[0],os.environ.get('APPDIR','/home/user/Homecoming/.claude/worktrees/v760/app'),'/dev/null']  # v7.60
exec(open('casos.py',encoding='utf8').read().split('async def main')[0])
async def main():
    out={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        for k in ('b','g'):
            e=json.loads(json.dumps(CASOS[k][1]))
            ctx=await b.new_context(viewport={'width':390,'height':844},service_workers='block',timezone_id='America/Costa_Rica',reduced_motion='reduce')
            pg=await ctx.new_page(); await pg.clock.install(time=RELOJ)
            await pg.goto(BASE+'/manifest.webmanifest'); await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}",[KEY,json.dumps(e)])
            await pg.goto(BASE+'/index.html'); await pg.wait_for_timeout(700)
            await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(600)
            h=await pg.evaluate("()=>document.getElementById('planCard').outerHTML")
            out[k]=h
            out[k+'_door']=await pg.evaluate("()=>{const d=document.querySelector('#planCard .door');return d?d.outerHTML:''}")
            out[k+'_theme']=await pg.evaluate("()=>[document.documentElement.getAttribute('data-theme'),document.documentElement.className]")
            await ctx.close()
        await b.close()
    json.dump(out,open('../src/plancard.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
asyncio.run(main())
