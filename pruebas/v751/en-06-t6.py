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
      # v7.116 · 6bu.19 (b1-3): «15,5» ya no se guarda como 16: sale wz_err_due en dErr, la hoja sigue abierta y el día queda como estaba
      r['due_antes']=await pg.evaluate("S.debts[0].due")
      await pg.fill('#dDue','15,5'); await pg.click('[data-action=debt-save]'); await pg.wait_for_timeout(300)
      r['due_guardado']=await pg.evaluate("S.debts[0].due")
      r['due_aviso']=await pg.evaluate("[S.lang,(()=>{const e=document.getElementById('dErr');return e&&e.style.display!=='none'?e.textContent.trim():null})(),sheetOpen()]")
      if await pg.evaluate("sheetOpen()"): await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(300)
      # deuda nueva desde Deudas: mismo campo
      await pg.evaluate("shDebt('')"); await pg.wait_for_timeout(300)
      r['nueva_dDue']=await pg.evaluate("document.getElementById('dDue').getAttribute('inputmode')")
      R[loc]=r
      assert r['dDue']['inputmode']=='numeric' and r['dDue']['veces']==1,r
      assert r['nueva_dDue']=='numeric',r
      for k in ('dMin','dBal','dApr','dIns'): assert r[k]['inputmode']=='decimal' and r[k]['veces']==1,r
      # v7.116 · 6bu.19: el día no cambia y el aviso es wz_err_due, el texto exacto de cada idioma
      WZ_ERR_DUE={'es':'El día que toca pagar va del 1 al 31.','en':'The day the payment is due goes from 1 to 31.'}
      assert r['due_antes']!=16 and r['due_guardado']==r['due_antes'],r
      assert r['due_aviso'][0] in WZ_ERR_DUE and r['due_aviso'][1:]==[WZ_ERR_DUE[r['due_aviso'][0]],True],r
      allerr+=errs; await ctx.close()
    R['errores_consola']=allerr
    assert not allerr,allerr
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
