import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R10-04 · hojas, confirmación y recorrido con nombre para el lector de pantalla
# (docs/investigacion/2026-09-30/revision-codigo/R10.md). Falla con v7.50: los diálogos salen sin nombre
# en el árbol de accesibilidad de Chromium. Mira el árbol con CDP (Accessibility.getFullAXTree).
# Unión con el prototipo (spec 6l): las dos hojas de método (shMethod) son ahora una sola, «¿Cuál me conviene?» (shWhy, D3-A),
# y el prototipo trae hojas nuevas que también tienen que llamarse como su título: la lista del mes (shMonth), «Cuánto del
# camino llevás» (shWay), los pagos (shPays), el álbum (shAlbum), «Tu respaldo» (shSync) y «Más» (shMore).
import asyncio,json
from playwright.async_api import async_playwright

HOJAS=[('shTotal','shTotal()'),  # spec 6l T6: sin shUntil (el recibo se quitó)
('shFundLog','shFundLog()'),('shExtra','shExtra()'),
 ('shWhy','shWhy()'),('shBudget','shBudget()'),('shWhatIf','shWhatIf()'),('shSetField',"shSettings();shSetField('sal')"),   # spec 6l T4d: Ajustes es una pantalla; su hoja chica sí es hoja
 
 ('shStk','shStk(achievements()[0].id)'),('shHist','shHist(S.debts[0].id)'),('shPay','shPay(S.debts[0].id)'),
 ('shDebt','shDebt(S.debts[0].id)'),('shDebtNew','shDebt()'),('shYearlyView','shYearlyView(S.yearly[0].id)'),('shYearly','shYearly()'),
 ('shEss','shEss()'),('shFund','shFund("add")'),('shSyncConf','shSyncConf()'),('shSyncJoin','shSyncJoin()'),
 ('shMonth','shMonth()'),('shWay','shWay()'),('shPays','shPays()'),('shAlbum','shAlbum()'),('shSync','shSync()'),('shMore','shMore()')]

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(lang='es',W=390,H=844,clock='2026-09-30T10:00:00-06:00'):
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,locale='es-CR'); await ctx.add_init_script("window.HC_RESPALDO=true"); pg=await ctx.new_page(); errs=[]  # v7.62 · U1: respaldo encendido (shSync)
      await pg.clock.install(time=clock)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400)
      await pg.evaluate("loadDemo('base');S.toured=true;S.lang=%r;save();render()"%lang); await pg.wait_for_timeout(300)
      cdp=await ctx.new_cdp_session(pg); await cdp.send('Accessibility.enable')
      return ctx,pg,errs,cdp
    async def dialogos(cdp,sel):
      # [{role,name,desc}] del nodo que pide sel (un solo nodo, sin parientes: el árbol entero tarda minutos con el arte en base64)
      doc=await cdp.send('DOM.getDocument',{'depth':0})
      nid=(await cdp.send('DOM.querySelector',{'nodeId':doc['root']['nodeId'],'selector':sel}))['nodeId']
      tree=await cdp.send('Accessibility.getPartialAXTree',{'nodeId':nid,'fetchRelatives':False})
      out=[]
      for n in tree['nodes']:
        if n.get('ignored'): continue
        role=(n.get('role') or {}).get('value')
        if role in ('dialog','alertdialog'):
          out.append({'role':role,'name':((n.get('name') or {}).get('value') or '').strip(),'desc':((n.get('description') or {}).get('value') or '').strip()})
      return out
    allerr=[]
    for lang in ('es','en'):
      ctx,pg,errs,cdp=await nueva(lang)
      # hojas: el diálogo se llama como el primer h3 de la hoja
      for k,js in HOJAS:
        await pg.evaluate("closeSheet(true)"); await pg.evaluate(js); await pg.wait_for_timeout(350)
        assert await pg.evaluate("sheetOpen()"),('hoja no abrió',k,lang)
        h3=(await pg.evaluate("(document.querySelector('#sheetBody h3')||{}).textContent||''")).strip()
        labelled=await pg.evaluate("$('sheet').getAttribute('aria-labelledby')")
        ds=[d for d in await dialogos(cdp,'#sheet') if d['role']=='dialog']
        R[lang+'_'+k]={'h3':h3,'labelledby':labelled,'ax':ds}
        assert h3,R[lang+'_'+k]
        assert ds and ds[0]['name']==h3,R[lang+'_'+k]
        assert labelled and await pg.evaluate("(function(i){const e=document.getElementById(i);return !!e&&!!e.closest('#sheetBody');})(%r)"%labelled),R[lang+'_'+k]
      await pg.evaluate("closeSheet(true)")
      # una hoja tras otra: el nombre es el de la hoja de ahora, no el de la anterior
      await pg.evaluate("shTotal()"); await pg.wait_for_timeout(300); await pg.evaluate("shEss()"); await pg.wait_for_timeout(300)
      ds=[d for d in await dialogos(cdp,'#sheet') if d['role']=='dialog']; h3=(await pg.evaluate("document.querySelector('#sheetBody h3').textContent")).strip()
      R[lang+'_encadena']={'h3':h3,'ax':ds}; assert ds and ds[0]['name']==h3,R[lang+'_encadena']
      await pg.evaluate("closeSheet(true)")
      # confirmación: la pregunta va unida al alertdialog y el foco cae en «Cancelar»
      await pg.evaluate("ask(t('sy_del_confirm'));0"); await pg.wait_for_timeout(300)
      q=(await pg.evaluate("$('confirmText').textContent")).strip()
      foco=await pg.evaluate("document.activeElement&&document.activeElement.id")
      ads=[d for d in await dialogos(cdp,'#confirm') if d['role']=='alertdialog']
      R[lang+'_confirm']={'pregunta':q,'foco':foco,'ax':ads}
      assert q and foco=='confirmNo',R[lang+'_confirm']
      assert ads and (ads[0]['desc']==q or ads[0]['name']==q),R[lang+'_confirm']
      await pg.click('#confirmNo'); await pg.wait_for_timeout(200)
      # recorrido: nombre = título, descripción = texto
      await pg.evaluate("S.toured=false;save();render();startTour()"); await pg.wait_for_timeout(500)
      vis=await pg.evaluate("!$('tour').hidden")
      tt=(await pg.evaluate("$('tourT').textContent")).strip(); tb=(await pg.evaluate("$('tourB').textContent")).strip()
      ds=[d for d in await dialogos(cdp,'#tour') if d['role']=='dialog']
      R[lang+'_tour']={'visible':vis,'t':tt,'b':tb,'ax':ds}
      assert vis and tt and tb,R[lang+'_tour']
      assert ds and ds[0]['name']==tt and ds[0]['desc']==tb,R[lang+'_tour']
      await pg.click('#tourSkip'); await pg.wait_for_timeout(200)
      allerr+=errs; await ctx.close()
    R['errores_consola']=allerr
    assert not allerr,allerr
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
