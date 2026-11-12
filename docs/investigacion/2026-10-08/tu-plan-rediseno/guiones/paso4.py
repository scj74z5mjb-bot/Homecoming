# Texto del paso 4 de Armá tu plan para los casos b, c y j (lo que mostraría la hoja de la opción 4)
import asyncio, json, sys
import os
sys.argv=[sys.argv[0],os.environ.get('APPDIR','/home/user/Homecoming/.claude/worktrees/v760/app'),'/dev/null']  # v7.60
exec(open('casos.py',encoding='utf8').read().split('async def main')[0])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        for k in ('b','c','j'):
          for lang in ('es','en'):
            e=json.loads(json.dumps(CASOS[k][1])); e['lang']=lang
            ctx=await b.new_context(viewport={'width':390,'height':844},service_workers='block',timezone_id='America/Costa_Rica',reduced_motion='reduce')
            pg=await ctx.new_page(); await pg.clock.install(time=RELOJ)
            await pg.goto(BASE+'/manifest.webmanifest'); await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}",[KEY,json.dumps(e)])
            await pg.goto(BASE+'/index.html'); await pg.wait_for_timeout(700)
            await pg.evaluate("()=>{wizOpen();}"); await pg.wait_for_timeout(500)
            await pg.evaluate("()=>{wiz.step=4;renderWiz();}"); await pg.wait_for_timeout(600)
            t=await pg.evaluate("()=>{const s=document.querySelector('section.wiz');return s?s.innerText:document.body.innerText.slice(0,800)}")
            print('=====',k,lang); print(t)
            await ctx.close()
        await b.close()
asyncio.run(main())
