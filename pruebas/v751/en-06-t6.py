import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · EN-06-T6 (docs/investigacion/2026-09-30/ingles/06-hojas-formularios.md): en «Cambiar» de una deuda,
# el día de cobro (dDue) abría el teclado decimal porque field() ponía inputmode="decimal" antes del
# inputmode="numeric" que se le pasa, y el navegador se queda con el primero. Falla con v7.50.
# v8 (16 nov; spec 6v8.23, la rueda del día, Wil 14 nov 16:37:28Z): el día de cobro ya no es un campo con teclado sino una lista del 1 al 31
# (<select class="v8-rueda">, con una fila vacía primero), así que no puede abrir el teclado decimal. La prueba pide eso: dDue es esa lista,
# sin inputmode, con «» y del 1 al 31 en orden, en «Cambiar» y en una deuda nueva; elegir 15 guarda 15 (el redondeo de «15,5» a 16 era del
# campo de texto y ya no se puede escribir). Los otros cuatro campos siguen con un solo inputmode="decimal".
# SABOTAJE=1 apaga la rueda (window.__v8Rueda=false): tiene que fallar.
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
      if _os.environ.get('SABOTAJE')=='1': await pg.evaluate("window.__v8Rueda=false")
      # «Cambiar» de una deuda ya anotada
      await pg.evaluate("shDebt(S.debts[0].id)"); await pg.wait_for_timeout(300)
      LISTA="""(id=>{const e=document.getElementById(id);return e?{tag:e.tagName,inputmode:e.getAttribute('inputmode'),veces:(e.outerHTML.match(/inputmode=/g)||[]).length,
        opciones:e.tagName==='SELECT'?[...e.options].map(o=>o.value).join(','):null}:null})"""
      r=await pg.evaluate("""(()=>{const g=id=>{const e=document.getElementById(id);return e?{inputmode:e.getAttribute('inputmode'),veces:(e.outerHTML.match(/inputmode=/g)||[]).length}:null};
        return {dMin:g('dMin'),dBal:g('dBal'),dApr:g('dApr'),dIns:g('dIns')}})()""")
      r['dDue']=await pg.evaluate(LISTA+"('dDue')")
      # La lista nativa de la v8 ofrece solo días válidos: elegir 15 guarda 15.
      if r['dDue'] and r['dDue']['tag']=='SELECT': await pg.select_option('#dDue','15')
      await pg.click('[data-action=debt-save]'); await pg.wait_for_timeout(300)
      r['due_guardado']=await pg.evaluate("S.debts[0].due")
      # deuda nueva desde Deudas: la misma lista
      await pg.evaluate("shDebt('')"); await pg.wait_for_timeout(300)
      r['nueva_dDue']=await pg.evaluate(LISTA+"('dDue')")
      R[loc]=r
      DIAS=','+','.join(str(i) for i in range(1,32))
      for k in ('dDue','nueva_dDue'): assert r[k] and r[k]['tag']=='SELECT' and r[k]['veces']==0 and r[k]['opciones']==DIAS,(k,r)
      for k in ('dMin','dBal','dApr','dIns'): assert r[k]['inputmode']=='decimal' and r[k]['veces']==1,r
      assert r['due_guardado']==15,r
      allerr+=errs; await ctx.close()
    R['errores_consola']=allerr
    assert not allerr,allerr
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
