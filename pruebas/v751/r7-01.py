import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R7-01 (y R3-05): recargar mientras se edita una deuda en Armá tu plan ya no deja «Editá esta deuda» con el
# formulario vacío y en «Tarjeta». Al retomar el borrador se vuelve a llenar el formulario con esa deuda; si la deuda
# ya no está, se sale de la edición. Falla con v7.50. SOLO=c1 corre uno.
import asyncio,json
from playwright.async_api import async_playwright
SOLO=_os.environ.get('SOLO')

FORM="({h:document.querySelector('h1').textContent,type:(document.querySelector('#wType .on')||{dataset:{}}).dataset.v,name:wName.value,bal:wBal.value,apr:wApr.value,aprOff:wApr.disabled,unk:wUnk.checked,unkH:wUnkH.style.display!=='none',min:wMin.value,due:wDue.value,ins:wIns.value,insWrap:wInsWrap.style.display!=='none',edit:wiz.edit,step:wiz.step,on:[...document.querySelectorAll('.wz-item')].map((e,i)=>e.classList.contains('on')?i:-1).filter(i=>i>=0),cancel:!!document.querySelector('[data-action=wiz-cancel-edit]')})"
DEBT="(d=>({name:d.name,type:d.type,balance:d.balance,apr:d.apr,aprUnknown:!!d.aprUnknown,min:d.min,due:d.due,ins:d.ins||0}))"

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,H=844,clock='2026-09-30T10:00:00-06:00'):
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,locale='es-CR'); pg=await ctx.new_page(); errs=[]
      await pg.clock.install(time=clock)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400); return ctx,pg,errs
    async def paso1(pg):
      await pg.evaluate("loadDemo('base');S.toured=true;save();render()"); await pg.wait_for_timeout(300)
      await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(250); await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(250)
    async def editar(pg,i):
      await pg.click(f'[data-action=wiz-edit][data-i="{i}"]'); await pg.wait_for_timeout(250)
    async def recargar(pg):
      await pg.reload(); await pg.wait_for_timeout(600)
    def quiero(k): return not SOLO or SOLO==k
    allerr=[]

    # c1 · préstamo del ejemplo: editar → recargar → el formulario vuelve lleno; «Guardar cambios» sin tocar nada deja la deuda igual
    if quiero('c1'):
      ctx,pg,errs=await nueva(); await paso1(pg)
      i=await pg.evaluate("wiz.debts.findIndex(d=>d.type==='loan')"); assert i>=0,'el ejemplo base no trae préstamo'
      orig=await pg.evaluate(f"{DEBT}(wiz.debts[{i}])"); n0=await pg.evaluate("wiz.debts.length")
      await editar(pg,i); antes=await pg.evaluate(FORM)
      await recargar(pg); despues=await pg.evaluate(FORM)
      await pg.click('[data-action=wiz-add]'); await pg.wait_for_timeout(300)
      guardada=await pg.evaluate(f"{DEBT}(wiz.debts[{i}])"); n=await pg.evaluate("wiz.debts.length")
      R['c1']={'orig':orig,'antes':antes,'despues':despues,'guardada':guardada,'n0':n0,'n':n}
      assert despues['h']==antes['h'] and despues['cancel'] and despues['edit']==i and despues['on']==[i],R['c1']
      for k in ('type','name','bal','apr','aprOff','unk','unkH','min','due','ins','insWrap'): assert despues[k]==antes[k],(k,R['c1'])
      assert despues['type']=='loan' and despues['insWrap'] and despues['bal'].replace(',','')==str(orig['balance']),R['c1']
      assert guardada==orig and n==n0,R['c1']
      allerr+=errs; await ctx.close()

    # c2 · préstamo con «No la sé» y póliza, anotado en esta sesión: recargar conserva la casilla, la tasa apagada y la póliza; cambiar solo el nombre no lo vuelve tarjeta
    if quiero('c2'):
      ctx,pg,errs=await nueva(); await paso1(pg)
      await pg.click('#wType [data-v=loan]'); await pg.fill('#wName','Préstamo Coope'); await pg.fill('#wBal','2000000'); await pg.check('#wUnk'); await pg.click('#sheet.open [data-action=close]'); await pg.wait_for_timeout(800)
      await pg.fill('#wMin','90000'); await pg.select_option('#wDue','20'); await pg.fill('#wIns','20000'); await pg.click('[data-action=wiz-add]'); await pg.wait_for_timeout(300)
      i=await pg.evaluate("wiz.debts.length-1"); orig=await pg.evaluate(f"{DEBT}(wiz.debts[{i}])"); tope=await pg.evaluate("capRate()")
      await editar(pg,i); antes=await pg.evaluate(FORM)
      await recargar(pg); despues=await pg.evaluate(FORM)
      await pg.fill('#wName','Préstamo Coope Ande'); await pg.click('[data-action=wiz-add]'); await pg.wait_for_timeout(300)
      guardada=await pg.evaluate(f"{DEBT}(wiz.debts[{i}])")
      R['c2']={'orig':orig,'antes':antes,'despues':despues,'guardada':guardada,'tope':tope}
      assert orig['type']=='loan' and orig['aprUnknown'] and orig['apr']==tope and orig['ins']==20000,R['c2']
      assert despues['cancel'] and despues['edit']==i and despues['type']=='loan' and despues['unk'] and despues['aprOff'] and despues['apr']=='' and despues['unkH'] and despues['ins']=='20,000' and despues['insWrap'],R['c2']
      for k in ('type','name','bal','apr','aprOff','unk','unkH','min','due','ins','insWrap'): assert despues[k]==antes[k],(k,R['c2'])
      assert guardada=={**orig,'name':'Préstamo Coope Ande'},R['c2']
      allerr+=errs; await ctx.close()

    # c3 · tarjeta: lo escrito y no guardado no vuelve (el borrador no lo guarda), pero el formulario trae la tarjeta tal como está anotada, sin póliza
    if quiero('c3'):
      ctx,pg,errs=await nueva(); await paso1(pg)
      i=await pg.evaluate("wiz.debts.findIndex(d=>d.type==='card')"); assert i>=0,'el ejemplo base no trae tarjeta'
      orig=await pg.evaluate(f"{DEBT}(wiz.debts[{i}])")
      await editar(pg,i); antes=await pg.evaluate(FORM); await pg.fill('#wBal','123456')
      await recargar(pg); despues=await pg.evaluate(FORM)
      R['c3']={'orig':orig,'antes':antes,'despues':despues}
      assert despues==antes and despues['type']=='card' and not despues['insWrap'] and despues['bal'].replace(',','')==str(orig['balance']) and despues['on']==[i],R['c3']
      allerr+=errs; await ctx.close()

    # c4 · borrador con una edición que ya no cuadra (deuda que no existe, o edición fuera del paso 1): se sale de la edición sin errores
    if quiero('c4'):
      ctx,pg,errs=await nueva(); await paso1(pg)
      await editar(pg,0); normal=await pg.evaluate("t('wz1_h',{n:wiz.debts.length+1})")
      raro={}
      for k,js in (('deuda_que_no_esta',"wiz.edit=99;wizDraft()"),('paso_2_con_edit',"wiz.step=2;wiz.edit=0;wizDraft()"),('sin_deudas',"wiz.debts=[];wiz.edit=0;wizDraft()")):
        await pg.evaluate(js); await recargar(pg)
        raro[k]=await pg.evaluate("({edit:wiz.edit,step:wiz.step,h:document.querySelector('h1').textContent,cancel:!!document.querySelector('[data-action=wiz-cancel-edit]'),wiz:!!document.querySelector('.wiz'),errs:0})")
        raro[k]['errs']=len(errs)
        await pg.evaluate("wiz=null;wizDraft()"); await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(250); await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(250)
      R['c4']={'normal':normal,'raro':raro}
      for k,v in raro.items(): assert v['edit'] is None and not v['cancel'] and v['wiz'] and v['errs']==0,(k,R['c4'])
      assert raro['deuda_que_no_esta']['h']==normal and raro['deuda_que_no_esta']['step']==1 and raro['paso_2_con_edit']['step']==2,R['c4']
      allerr+=errs; await ctx.close()

    # c5 · control: recargar en el paso 1 sin editar sigue igual (formulario vacío, título normal), y en la edición el borrador se borra al terminar
    if quiero('c5'):
      ctx,pg,errs=await nueva(); await paso1(pg)
      normal=await pg.evaluate("t('wz1_h',{n:wiz.debts.length+1})"); await pg.fill('#wName','a medio escribir')
      await recargar(pg); control=await pg.evaluate(FORM)
      await editar(pg,0); await recargar(pg); await pg.click('[data-action=wiz-cancel-edit]'); await pg.wait_for_timeout(250); cancel=await pg.evaluate(FORM)
      R['c5']={'normal':normal,'control':control,'cancel':cancel}
      assert control['h']==normal and control['edit'] is None and not control['cancel'] and control['name']=='' and control['bal']=='' and control['type']=='card' and control['on']==[],R['c5']
      assert cancel['h']==normal and cancel['edit'] is None and not cancel['cancel'] and cancel['on']==[],R['c5']
      allerr+=errs; await ctx.close()

    R['errores']=allerr
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
  assert not allerr,allerr

asyncio.run(main())
