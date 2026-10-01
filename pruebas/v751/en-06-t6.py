import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · EN-06-T6 (docs/investigacion/2026-09-30/ingles/06-hojas-formularios.md): en «Cambiar» de una deuda,
# el día de cobro (dDue) abría el teclado decimal porque field() ponía inputmode="decimal" antes del
# inputmode="numeric" que se le pasa, y el navegador se queda con el primero. Falla con v7.50.
import asyncio,json
from playwright.async_api import async_playwright

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    allerr=[]
    for loc in ('es-CR','en-US'):
      ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale=loc); pg=await ctx.new_page(); errs=[]
      await pg.clock.install(time='2026-09-30T10:00:00-06:00')
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400)
      await pg.evaluate("loadDemo('base');S.toured=true;save();render()"); await pg.wait_for_timeout(300)
      # «Cambiar» de una deuda ya anotada
      await pg.evaluate("shDebt(S.debts[0].id)"); await pg.wait_for_timeout(300)
      r=await pg.evaluate("""(()=>{const g=id=>{const e=document.getElementById(id);return e?{inputmode:e.getAttribute('inputmode'),veces:(e.outerHTML.match(/inputmode=/g)||[]).length}:null};
        return {dDue:g('dDue'),dMin:g('dMin'),dBal:g('dBal'),dApr:g('dApr'),dIns:g('dIns')}})()""")
      # guardar sigue redondeando el día (R8-05 no se toca)
      await pg.fill('#dDue','15,5'); await pg.click('[data-action=debt-save]'); await pg.wait_for_timeout(300)
      r['due_guardado']=await pg.evaluate("S.debts[0].due")
      # deuda nueva desde Deudas: mismo campo
      await pg.evaluate("shDebt('')"); await pg.wait_for_timeout(300)
      r['nueva_dDue']=await pg.evaluate("document.getElementById('dDue').getAttribute('inputmode')")
      R[loc]=r
      assert r['dDue']['inputmode']=='numeric' and r['dDue']['veces']==1,r
      assert r['nueva_dDue']=='numeric',r
      for k in ('dMin','dBal','dApr','dIns'): assert r[k]['inputmode']=='decimal' and r[k]['veces']==1,r
      assert r['due_guardado']==16,r
      allerr+=errs; await ctx.close()
    R['errores_consola']=allerr
    assert not allerr,allerr
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
