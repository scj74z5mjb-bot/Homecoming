import asyncio, json, os, sys
sys.argv=[sys.argv[0],'/tmp/claude-0/w795/app']
sys.path.insert(0,'/tmp/claude-0/w795/pruebas/v780'); sys.path.insert(0,'/tmp/claude-0/w795/pruebas/lista6l')
from _v780 import hacer_nueva, est_base, gasto, async_playwright
exec(open('/tmp/claude-0/v787s/rev6an4/sonda.py').read().split("def num(")[0].split("LEE = ")[1].join(["LEE = ",""]) if False else "")
from importlib import util
src=open('/tmp/claude-0/v787s/rev6an4/sonda.py').read()
LEE=src.split('LEE = r"""')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
        nueva=hacer_nueva(b)
        for nombre,hoy,a1,gs,lang in [('d10_segunda_corta','2026-11-10',600000,[(50000,'2026-11-05')],'es')]:
            e=est_base(gastos=[gasto(i+1,d,m,'otros') for i,(m,d) in enumerate(gs)],on=False,q={'on':True,'a':a1}); e['payday']=30; e['lang']=lang; e['debts']=[{'id':'d1','onb':False,'name':'Préstamo','type':'prestamo','balance':3000000,'apr':30,'min':350000,'due':20,'ins':0}]; e['budget']=350000
            ctx,pg,errs=await nueva(W=390,H=844,est=e,reloj=hoy+'T10:00:00-06:00',lang=lang)
            await pg.click('.tabs [data-tab=savings]'); await pg.wait_for_timeout(500)
            await pg.locator('#pfQNow').scroll_into_view_if_needed(); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'shot_{nombre}.png')
            r=await pg.evaluate('()=>'+LEE+'()') if False else await pg.evaluate(LEE)
            await pg.click('#pfQNow'); await pg.wait_for_timeout(800)
            await pg.screenshot(path=f'shot_{nombre}_hoja.png')
            print(json.dumps({'caso':nombre,**{k:r[k] for k in ('top_eb','top','tot_n','tot','c_eb','c_num','c_sub','b1','b2')},'hoja':r['hoja'],'err':errs},ensure_ascii=False))
            await ctx.close()
        await b.close()
asyncio.run(main())
