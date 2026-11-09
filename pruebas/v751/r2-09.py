import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R2-09: el historial de Progreso mostraba la fecha cruda «2026-09-15» (docs/investigacion/2026-09-30/revision-codigo/R2.md).
# Falla con v7.50 (la fila lleva esc(p.date)); pasa con fmtLong(p.date), en los dos idiomas, y la fecha cuadra con la hoja de la deuda.
# Unión con el prototipo (spec 6l F4): Progreso B muestra los tres últimos pagos con la fecha en palabras, sin el año si es del año en curso
# («15 de setiembre»; dateWords); la hoja de la deuda sigue con fmtLong («15 de setiembre de 2026»). Mismos casos y mismos assert: cambia lo que
# esperan, y la hoja tiene que decir exactamente el mismo día y mes que Progreso, más el año.
# v7.111 · spec 6cb: los pagos se leen en la hoja «Historial de pagos» (la abre la fila de Progreso); mismas fechas y mismos assert.
import asyncio,json,re
from playwright.async_api import async_playwright

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='es-CR'); pg=await ctx.new_page(); errs=[]
    await pg.clock.install(time='2026-09-30T10:00:00-06:00')
    pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
    await pg.goto(APP); await pg.wait_for_timeout(400)
    await pg.evaluate("loadDemo('base');S.toured=true;save();render()"); await pg.wait_for_timeout(300)
    for lang,esperado,esperado_hoja in (('es','15 de setiembre','15 de setiembre de 2026'),('en','September 15','September 15, 2026')):
      await pg.evaluate(f"S.lang='{lang}';save();tab='progress';render()"); await pg.wait_for_timeout(2300)
      # v7.111 · spec 6cb (7): los pagos ya no están en Progreso: la fila «Historial de pagos ›» abre la hoja de todos los pagos, con la fecha en palabras (payRow, dateWords)
      await pg.click('#view [data-action=pays]'); await pg.wait_for_timeout(600)
      fechas=await pg.evaluate("[...document.querySelectorAll('#sheet.open #paysList [data-action=dhist] .name small')].map(e=>e.textContent)")
      texto=await pg.evaluate("document.querySelector('#view').innerText+'\\n'+document.querySelector('#sheet').innerText")
      crudas=re.findall(r'\d{4}-\d\d-\d\d',texto)
      # la misma fecha en la hoja de la deuda (se abre desde la fila del pago), para comparar
      await pg.click('#sheet.open #paysList [data-action=dhist]'); await pg.wait_for_timeout(500)
      hoja=await pg.evaluate("[...document.querySelectorAll('.dh-on .name')].map(e=>e.firstChild.textContent)")
      await pg.evaluate("history.back()"); await pg.wait_for_timeout(500)
      await pg.evaluate("history.back()"); await pg.wait_for_timeout(500)
      await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(300)
      R[lang]={'fechas_historial':fechas,'crudas':crudas,'primera':fechas[0] if fechas else None,'hoja':hoja}
      assert fechas,R[lang]
      assert not crudas,R[lang]
      assert fechas[0]==esperado,R[lang]
      assert hoja and hoja[0]==esperado_hoja and hoja[0].startswith(fechas[0]),R[lang]
    R['errores_consola']=errs
    assert not errs,errs
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
