# Dona con 5 deudas (ejemplo inventado) en la hoja «Debés en total» de maq-H2: afuera/adentro × día/noche, 390×844.
import asyncio
from playwright.async_api import async_playwright
SP='/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad'
DEUDAS="""[
 {id:'d1',name:'Carro',type:'loan',balance:5000000,apr:11.5,min:150000,due:20,ins:18000},
 {id:'d2',name:'Préstamo Popular',type:'loan',balance:3500000,apr:18,min:110000,due:15,ins:0},
 {id:'d3',name:'Tarjeta BAC',type:'card',balance:2500000,apr:36,min:200000,due:5,ins:0},
 {id:'d4',name:'Préstamo de la cooperativa',type:'loan',balance:1800000,apr:20,min:70000,due:10,ins:0},
 {id:'d5',name:'Tarjeta de la tienda',type:'card',balance:1200000,apr:36,min:96000,due:25,ins:0}]"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
        for tema in ('light','dark'):
            for modo in ('afuera','adentro'):
                ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='es-CR',color_scheme=tema)
                pg=await ctx.new_page(); errs=[]
                pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
                await pg.clock.set_fixed_time('2026-10-05T15:00:00'); await pg.goto('file://'+SP+'/maq-H2/app/index.html'); await pg.wait_for_timeout(400)
                await pg.evaluate("loadDemo('base');S.debts=%s;S.lang='es';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';save();applyTheme();tab='debts';render()"%(DEUDAS,tema))
                if modo=='adentro': await pg.evaluate("document.body.classList.add('dona-adentro')")
                await pg.evaluate("shTotal()"); await pg.wait_for_timeout(2200)
                info=await pg.evaluate("""(()=>{const s=document.querySelector('svg.ring');const r=s.getBoundingClientRect();
                   const labs=[...s.querySelectorAll('text')].filter(t=>getComputedStyle(t).display!=='none'&&t.textContent.includes('%')).map(t=>t.textContent+(t.classList.contains('ring-i')?'·adentro':'·afuera'));
                   return {aro:[Math.round(r.left),Math.round(r.top),Math.round(r.width)],labs,sw:document.documentElement.scrollWidth}})()""")
                await pg.screenshot(path=f'{SP}/dona5/{modo}-{tema}.png')
                print(tema,modo,info,'errores:',errs[:2])
                await ctx.close()
        await b.close()
asyncio.run(main())
