# Inventario: cada pantalla y hoja de v7.57 que falta adaptar, 390×844 de día (maq-v757, sin tocar).
import asyncio, json
from playwright.async_api import async_playwright
SP='/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad'
INIT="loadDemo('base');S.lang='es';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1,today:1};save();tab='today';render()"
ITEMS=[('ya-pague',"shPay('d1',140000)"),('pagos-mes',"shMonth()"),('deuda',"shDebt('d1')"),('historial',"shHist('d1')"),('plata-extra',"shExtra()"),
 ('tu-mes',"shBudget()"),('lo-basico',"shEss()"),('ahorro',"shFund('add')"),('ahorro-log',"shFundLog()"),('camino',"shWay()"),('y-si',"shWhatIf()"),
 ('gasto-anio',"shYearlyView((S.yearly||S.annual||[])[0]&&(S.yearly||S.annual)[0].id)"),('album',"shAlbum()"),('por-que',"shWhy()"),('mas',"shMore()"),('pagos',"shPays()"),
 ('ajustes',"shSettings()"),('respaldo',"shSync()")]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
        res={}
        async def nueva():
            ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1,locale='es-CR'); pg=await ctx.new_page(); errs=[]
            pg.on('pageerror',lambda e:errs.append(str(e)[:120]))
            await pg.clock.set_fixed_time('2026-10-05T15:00:00'); await pg.goto('file://'+SP+'/maq-v757/app/index.html'); await pg.wait_for_timeout(300)
            await pg.add_style_tag(content='.toast{display:none!important}')
            await pg.evaluate(INIT); await pg.wait_for_timeout(500); return ctx,pg,errs
        for n,js in ITEMS:
            ctx,pg,errs=await nueva()
            try: await pg.evaluate(js); await pg.wait_for_timeout(1500); await pg.screenshot(path=f'{SP}/inventario/{n}.png'); res[n]='ok' if not errs else errs[:1]
            except Exception as e: res[n]='FALLA '+str(e)[:100]
            await ctx.close()
        # Armá tu plan: inicio y pasos
        ctx,pg,errs=await nueva(); await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(1000); await pg.screenshot(path=f'{SP}/inventario/plan-0.png')
        for k in range(1,7):
            try:
                await pg.evaluate("wizNext()"); await pg.wait_for_timeout(900); await pg.screenshot(path=f'{SP}/inventario/plan-{k}.png')
            except Exception as e: res[f'plan-{k}']='FALLA '+str(e)[:80]; break
        res['plan']=errs[:1] or 'ok'; await ctx.close()
        # Bienvenida y primeras preguntas
        ctx,pg,errs=await nueva(); await pg.evaluate("S.onboarded=false;save();render()"); await pg.wait_for_timeout(1500); await pg.screenshot(path=f'{SP}/inventario/bienvenida-0.png')
        for k in range(1,5):
            try: await pg.evaluate("onbNext()"); await pg.wait_for_timeout(900); await pg.screenshot(path=f'{SP}/inventario/bienvenida-{k}.png')
            except Exception as e: res[f'bienv-{k}']='FALLA '+str(e)[:80]; break
        res['bienvenida']=errs[:1] or 'ok'; await ctx.close()
        print(json.dumps(res,ensure_ascii=False))
        await b.close()
asyncio.run(main())
