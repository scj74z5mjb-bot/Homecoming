import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R10-08: con «reducir movimiento», los accesos con data-scroll («Gastos del año» desde el recibo,
# «Aguinaldo», la lista del mes) ya no se desplazan suave; sin reducir movimiento siguen suaves (control).
# Falla con v7.50. Usa assert, reloj fijo, imprime JSON.
import asyncio,json
from playwright.async_api import async_playwright

ESPIA="""(()=>{window.__sc=[];const o=Element.prototype.scrollIntoView;
Element.prototype.scrollIntoView=function(a){window.__sc.push({id:this.id,b:a&&typeof a==='object'?(a.behavior===undefined?'(sin behavior)':a.behavior):String(a)});return o.apply(this,arguments)};})()"""

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(rm):
      ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='es-CR',reduced_motion=rm); pg=await ctx.new_page(); errs=[]
      await pg.clock.install(time='2026-09-30T10:00:00-06:00')
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400)
      await pg.evaluate("loadDemo('base');S.toured=true;save();render()"); await pg.wait_for_timeout(300)
      await pg.evaluate(ESPIA); return ctx,pg,errs
    async def toques(pg):
      out=[]
      # 1 · spec 6l T6: el recibo se quitó; «Ver de dónde sale ›» de Hoy baja a «Tu mes» (data-scroll=payOrder). Antes: la fila «Gastos del año» del recibo
      assert await pg.evaluate("document.querySelector('#view [data-action=until][data-scroll=payOrder]')!==null"),'Hoy no tiene «Ver de dónde sale ›» hacia «Tu mes»'
      await pg.evaluate("window.__sc=[]"); await pg.click('#view [data-action=until]'); await pg.wait_for_timeout(400)
      out.append(await pg.evaluate("window.__sc"))
      # y desde «Tu mes», la fila «Gastos del año» (data-scroll=yearlyCard)
      await pg.evaluate("window.__sc=[]"); await pg.click('#payOrder [data-scroll=yearlyCard]'); await pg.wait_for_timeout(400)
      out.append(await pg.evaluate("window.__sc"))
      # 2 · los otros accesos con data-scroll, si están a la vista en Hoy
      for sel in ('[data-scroll=payList]','[data-scroll=agui]'):
        await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(200)
        if await pg.evaluate(f"!!document.querySelector('#view {sel}')"):
          await pg.evaluate("window.__sc=[]"); await pg.click(f'#view {sel}'); await pg.wait_for_timeout(400)
          out.append(await pg.evaluate("window.__sc"))
      return out
    allerr=[]
    ctx,pg,errs=await nueva('reduce')
    assert await pg.evaluate("matchMedia('(prefers-reduced-motion:reduce)').matches"),'el navegador no está en reducir movimiento'
    R['reducir']=await toques(pg); allerr+=errs; await ctx.close()
    ctx,pg,errs=await nueva('no-preference')
    R['normal']=await toques(pg); allerr+=errs; await ctx.close()
    R['errores']=allerr
    print(json.dumps(R,ensure_ascii=False,indent=1))
    assert R['reducir'] and all(c and c[0]['id'] for c in R['reducir']),('ningún scrollIntoView registrado',R['reducir'])
    assert all(c[0]['b']!='smooth' for c in R['reducir']),('con reducir movimiento el desplazamiento sigue suave',R['reducir'])
    assert all(c[0]['b']=='smooth' for c in R['normal']),('sin reducir movimiento tiene que seguir suave',R['normal'])
    assert not allerr,allerr
    await b.close()
  print('OK r10-08')
asyncio.run(main())
