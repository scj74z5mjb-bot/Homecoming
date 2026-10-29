import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · EN-10-T1 (docs/investigacion/2026-09-30/ingles/10-diseno-320-noche.md): una hoja abre con el
# scroll de la anterior y el título queda escondido. Ajustes bajado al fondo → cerrar → «Hasta que te paguen»
# tiene que abrir en scrollTop 0 con el título visible, a 320×568, en ES y en EN. Falla con v7.50.
import asyncio,json
from playwright.async_api import async_playwright
import sys; sys.path.insert(0,_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'..'))
from _pant781 import toca_afuera  # v7.81 · spec 6v.2 d: una pantalla completa no tiene afuera; se cierra con «‹ Atrás»

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=320,H=568,clock='2026-09-30T10:00:00-06:00'):
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,locale='es-CR'); pg=await ctx.new_page(); errs=[]
      await pg.clock.install(time=clock)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400)
      await pg.evaluate("loadDemo('base');S.toured=true;save();render()"); await pg.wait_for_timeout(300)
      return ctx,pg,errs
    async def medir(pg):
      return await pg.evaluate("""(()=>{const sh=$('sheet'),h=sh.querySelector('h3,h2');
        return {scroll:sh.scrollTop,alto:sh.scrollHeight,ventana:sh.clientHeight,tituloY:h?Math.round(h.getBoundingClientRect().top):null,titulo:h?h.textContent.trim().slice(0,40):null}})()""")
    allerr=[]
    for lang in ('es','en'):
      ctx,pg,errs=await nueva()
      await pg.evaluate("S.lang=%r;save();render()"%lang); await pg.wait_for_timeout(200)
      # Ajustes bajado hasta el final, cerrar tocando afuera (16a, 6l Q: Ajustes ya es corto; la hoja larga de esa familia es «Más», detrás de Ajustes)
      await pg.evaluate("shSettings();shMore()"); await pg.wait_for_timeout(350)
      await pg.evaluate("const sh=$('sheet');sh.scrollTop=sh.scrollHeight"); await pg.wait_for_timeout(100)
      fondo=await pg.evaluate("$('sheet').scrollTop")
      await toca_afuera(pg, position={'x':10,'y':10}); await pg.wait_for_timeout(350)
      if await pg.evaluate("sheetOpen()"): await toca_afuera(pg, position={'x':10,'y':10}); await pg.wait_for_timeout(350)   # «Más» vuelve a Ajustes; otro toque la cierra
      cerrada=await pg.evaluate("!sheetOpen()")
      # spec 6l T6: el recibo («Hasta que te paguen», shUntil) se quitó; la hoja larga que se abre después es la de una deuda (con su historial)
      await pg.evaluate("shDebt(S.debts[0].id)"); await pg.wait_for_timeout(350)
      until=await medir(pg)
      # «Más» al fondo → «Debés en total» directo, sin cerrar (una hoja desde otra)
      await pg.evaluate("closeSheet(true);shMore()"); await pg.wait_for_timeout(350)
      await pg.evaluate("const sh=$('sheet');sh.scrollTop=sh.scrollHeight"); await pg.wait_for_timeout(100)
      await pg.evaluate("shTotal()"); await pg.wait_for_timeout(350)
      total=await medir(pg)
      # control: «Cambiar» al campo exacto sigue bajando hasta el campo (v7.29)
      await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(300)
      await pg.evaluate("shSettings('sPay')"); await pg.wait_for_timeout(600)
      campo=await pg.evaluate("[$('sheet').scrollTop,document.activeElement&&document.activeElement.id]")
      R[lang]={'ajustes_fondo':fondo,'cerrada':cerrada,'until':until,'total':total,'cambiar':campo}
      assert fondo>0 and cerrada,R[lang]
      assert until['alto']>until['ventana'],('la hoja cabe entera; la prueba no mide nada',R[lang])
      assert until['scroll']==0 and until['tituloY']>=0,R[lang]
      assert total['scroll']==0 and total['tituloY']>=0,R[lang]
      assert campo[1]=='sPay',R[lang]   # 16a (6l Q): el día de pago está solo en su hoja chica, arriba: no hay que bajar
      allerr+=errs; await ctx.close()
    R['errores_consola']=allerr
    assert not allerr,allerr
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
