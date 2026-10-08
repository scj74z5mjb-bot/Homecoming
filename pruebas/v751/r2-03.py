import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R2-03: si el día cambia con la app abierta, Hoy se vuelve a dibujar al volver a la app
# (visibilitychange, pageshow) y al pasar la medianoche, sin cerrar una hoja abierta ni perder lo escrito.
# Falla con v7.50 (docs/investigacion/2026-09-30/revision-codigo/R2.md). Reloj fijo. Imprime JSON.
import asyncio,json
from playwright.async_api import async_playwright

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(clock):
      ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='es-CR',timezone_id='America/Costa_Rica'); pg=await ctx.new_page(); errs=[]
      await pg.clock.install(time=clock)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400)
      await pg.evaluate("loadDemo('base');S.toured=true;save();render()"); await pg.wait_for_timeout(300)
      return ctx,pg,errs
    lead=lambda pg:pg.evaluate("(document.querySelector('#view .lead')||{}).textContent||''")
    vis="document.dispatchEvent(new Event('visibilitychange'))"
    allerr=[]

    # 1 · vuelve a la app al día siguiente: la fecha y la lista del mes cambian
    ctx,pg,errs=await nueva('2026-09-30T23:58:00-06:00')
    antes=await lead(pg); assert '30 de septiembre' in antes,antes
    await pg.clock.set_system_time('2026-10-01T00:05:00-06:00'); await pg.evaluate(vis); await pg.wait_for_timeout(200)
    despues=await lead(pg)
    R['1_visibilitychange']={'antes':antes,'despues':despues}
    assert '1 de octubre' in despues,R['1_visibilitychange']
    # pageshow también (Safari al volver atrás/adelante)
    await pg.clock.set_system_time('2026-10-02T09:00:00-06:00'); await pg.evaluate("dispatchEvent(new Event('pageshow'))"); await pg.wait_for_timeout(200)
    R['1_pageshow']=await lead(pg); assert '2 de octubre' in R['1_pageshow'],R['1_pageshow']
    # sin cambio de día no se vuelve a dibujar (los carretes y el scroll se quedan quietos)
    await pg.evaluate("window.__m=0;const o=render;render=function(k){window.__m++;return o(k);};0"); await pg.evaluate(vis); await pg.wait_for_timeout(200)
    R['1_mismo_dia_renders']=await pg.evaluate("window.__m"); assert R['1_mismo_dia_renders']==0,R['1_mismo_dia_renders']
    allerr+=errs; await ctx.close()

    # 2 · con una hoja abierta y algo escrito: la hoja sigue, lo escrito sigue; al cerrarla, Hoy se pone al día
    ctx,pg,errs=await nueva('2026-09-30T23:58:00-06:00')
    await pg.evaluate("shPay(S.debts[0].id)"); await pg.wait_for_timeout(350)
    await pg.fill('#pTotal','12345')
    await pg.clock.set_system_time('2026-10-01T00:05:00-06:00'); await pg.evaluate(vis); await pg.wait_for_timeout(200)
    R['2_hoja']={'abierta':await pg.evaluate("sheetOpen()"),'escrito':await pg.input_value('#pTotal'),'lead':await lead(pg)}
    assert R['2_hoja']['abierta'] and R['2_hoja']['escrito']=='12,345',R['2_hoja']
    await pg.evaluate("closeSheet(true)"); await pg.clock.run_for(40000); await pg.wait_for_timeout(200)
    R['2_cerrada']=await lead(pg); assert '1 de octubre' in R['2_cerrada'],R['2_cerrada']
    allerr+=errs; await ctx.close()

    # 3 · la app queda abierta y pasa la medianoche: Hoy cambia sola
    ctx,pg,errs=await nueva('2026-09-30T23:59:30-06:00')
    assert '30 de septiembre' in await lead(pg)
    await pg.clock.run_for(45000); await pg.wait_for_timeout(200)
    R['3_medianoche']=await lead(pg); assert '1 de octubre' in R['3_medianoche'],R['3_medianoche']
    allerr+=errs; await ctx.close()

    # 4 · en Armá tu plan no se toca (lo escrito se queda)
    ctx,pg,errs=await nueva('2026-09-30T23:58:00-06:00')
    await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(250); await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(250)
    await pg.fill('#wName','Prueba medianoche')
    await pg.clock.set_system_time('2026-10-01T00:05:00-06:00'); await pg.evaluate(vis); await pg.wait_for_timeout(200)
    R['4_wiz']={'wiz':await pg.evaluate("!!wiz"),'nombre':await pg.input_value('#wName')}
    assert R['4_wiz']['wiz'] and R['4_wiz']['nombre']=='Prueba medianoche',R['4_wiz']
    allerr+=errs; await ctx.close()

    R['errores_consola']=allerr
    assert not allerr,allerr
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
