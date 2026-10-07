# El recorrido (startTour) sigue encontrando lo que ilumina en Hoy y Deudas, en las tres maquetas (390×844, 375×667, 320×568), día y noche. Sin errores de consola.
import os, asyncio, json
from playwright.async_api import async_playwright
SP='/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad'; CHROME=os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
async def main():
    out={}; errs=[]; malos=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        for m in ('F1','F2','F3'):
            for (W,H) in ((390,844),(375,667),(320,568)):
              for tema in ('light','dark'):
                ctx=await b.new_context(viewport={'width':W,'height':H},locale='es-CR',color_scheme=tema); pg=await ctx.new_page()
                pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda c:errs.append(c.text) if c.type=='error' else None)
                await pg.clock.set_fixed_time('2026-10-05T15:00:00'); await pg.goto('file://'+f'{SP}/maq-{m}/app/index.html'); await pg.wait_for_timeout(300)
                await pg.evaluate("loadDemo('base');S.lang='es';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';save();applyTheme();tab='today';render()"%tema); await pg.wait_for_timeout(2600)
                for tab in ('today','debts','savings'):
                    await pg.evaluate("tab='%s';render();window.scrollTo(0,0)"%tab); await pg.wait_for_timeout(800)
                    await pg.evaluate("startTour('%s',0)"%tab); await pg.wait_for_timeout(900)
                    pasos=[]
                    for i in range(7):
                        r=await pg.evaluate("(()=>{const e=tourEl();if(!e)return null;const b=e.getBoundingClientRect(),n=document.querySelector('nav.tabs').getBoundingClientRect().top;const m=document.querySelector('.tour-mark,.tour-frame,#tourFrame');return {id:e.id||e.className,top:Math.round(b.top),bottom:Math.round(b.bottom),nav:Math.round(n),entero:b.top>=0&&b.bottom<=n+1}})()")
                        if r is None: pasos.append(None); break
                        pasos.append(r)
                        if await pg.evaluate("tourI>=tourL.length-1"): break
                        await pg.evaluate("tourStep(1)"); await pg.wait_for_timeout(800)
                    out[f'{m} {tab} {W}x{H} {tema}']=[ (x['id'] if x else None) for x in pasos]
                    if any(x is None for x in pasos): malos.append(f'{m} {tab} {W}x{H} {tema}: un paso no encontró lo que ilumina {pasos}')
                    await pg.evaluate("endTour&&endTour(false)"); await pg.wait_for_timeout(300)
                await ctx.close()
        await b.close()
    for k,v in out.items(): print(k,v)
    print('pasos sin elemento:',malos or 'ninguno'); print('errores de consola:',sorted(set(errs)) or 'ninguno')
asyncio.run(main())
