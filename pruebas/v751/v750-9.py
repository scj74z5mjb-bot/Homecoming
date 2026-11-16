import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · V750-9 · una deuda propia llamada «Todas mis deudas», guardada sin la marca onb (v7.49 o antes),
# ya no se borra al terminar Armá tu plan. Falla con v7.50. SOLO=b corre un caso.
#  b: el respaldo de v7.49 se restaura desde un archivo y se termina Armá tu plan sin cambiar nada.
#  c: el mismo teléfono pasa de v7.49 a v7.50 (mismo localStorage) y termina Armá tu plan.
#  a (control): un archivo recién salido de la bienvenida (onb:true) se sigue reemplazando.
#  d (control): sin plan terminado, una deuda de bienvenida sin marca se sigue reconociendo por el nombre.
import asyncio,json,tempfile
from playwright.async_api import async_playwright
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes
SOLO=_os.environ.get('SOLO')
KEY='homecoming.v7.proto'

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,H=844,clock='2026-10-01T10:00:00-06:00'):
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,locale='es-CR'); pg=await ctx.new_page(); errs=[]
      await pg.clock.install(time=clock)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400); return ctx,pg,errs
    async def bienvenida(pg):
      await pg.evaluate("onbData.debt=900000;onbData.pay=60000;onbData.sal=700000;onbStep=6;render()")   # v7.66 · spec 6o.3 b: la revelación es el paso 6 (el 5 es la pregunta de horas)
      await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(150); await pg.click('#tourSkip'); await pg.wait_for_timeout(300)
    async def hasta_final(pg):
      for _ in range(10):
        acts=await pg.evaluate("[...document.querySelectorAll('#view [data-action]')].map(e=>e.dataset.action)")
        if 'wiz-finish' in acts: await pg.click('[data-action=wiz-finish]'); await pg.wait_for_timeout(500); return
        if 'wiz-choose' in acts:
          if await pg.evaluate("!!document.querySelector('.wz-opt.sel')"): await pg.click('.wz-opt.sel .wz-opt-t')
          elif await pg.evaluate("!!document.querySelector('.wz-opt')"): await pg.click('[data-action=wiz-pick]')
          # unión con el prototipo (Camino C, spec 6l F4): una deuda ya viene elegida; «Dale, por esa» la confirma
          await pg.click('[data-action=wiz-choose]')
        elif 'wiz-next' in acts: await pg.click('#view [data-action=wiz-next]')
        else: raise AssertionError(('wizard sin salida',acts,await pg.evaluate("wiz&&wiz.step")))
        await pg.wait_for_timeout(250)
      raise AssertionError('wizard no termina')
    async def plan_v749(pg):
      """Bienvenida y Armá tu plan con «Todas mis deudas» y «Tarjeta»; después se quita la marca onb como la guardaba v7.49
      (su wizFinish hacía «delete x.onb» en cada deuda). Devuelve el S de ese teléfono, como el archivo de respaldo."""
      await bienvenida(pg)
      await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(250); await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(250)
      for nm,bal in (('Todas mis deudas','620000'),('Tarjeta','300000')):
        await pg.fill('#wName',nm); await pg.fill('#wBal',bal); await pg.fill('#wApr','30'); await pg.fill('#wMin','20000'); await pg.select_option('#wDue','10')
        await pg.click('[data-action=wiz-add]'); await pg.wait_for_timeout(250)
      await hasta_final(pg)
      return await pg.evaluate("(()=>{const x=JSON.parse(JSON.stringify(S));x.debts.forEach(d=>delete d.onb);return x;})()")
    async def restaurar(pg,datos):
      f=tempfile.NamedTemporaryFile('w',suffix='.json',delete=False); f.write(json.dumps(datos,ensure_ascii=False)); f.close()
      try:
        await pg.evaluate("shSettings()"); await pg.wait_for_timeout(300)
        await pg.set_input_files('#restoreFile',f.name); await pg.wait_for_timeout(400)
        await pg.click('#confirmYes'); await pg.wait_for_timeout(400)
        return await pg.evaluate("$('toast').textContent")
      finally: _os.unlink(f.name)
    async def ejemplo(pg):
      await pg.evaluate("loadDemo('base');S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};save();render()"); await pg.wait_for_timeout(300)
    def quiero(k): return not SOLO or SOLO==k
    deudas="S.debts.map(d=>[d.name,d.onb===undefined?'(sin)':d.onb])"
    allerr=[]

    # el teléfono de v7.49: S con las dos deudas sin marca y el plan terminado
    ctx0,pg0,e0=await nueva(); V=await plan_v749(pg0)
    R['v749']={'planDone':V['planDone'],'deudas':[[d['name'],d.get('onb','(sin)')] for d in V['debts']]}
    assert V['planDone'] is True and sorted(d['name'] for d in V['debts'])==['Tarjeta','Todas mis deudas'] and all('onb' not in d for d in V['debts']),R['v749']
    allerr+=e0; await ctx0.close()

    # b · el respaldo de v7.49 se restaura y Armá tu plan se termina sin cambios: las dos deudas siguen
    if quiero('b'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      toast=await restaurar(pg,V)
      al=await pg.evaluate("[needsPlan(),S.debts.map(d=>[d.name,isOnbDebt(d)])]")
      await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(250)
      en_wiz=await pg.evaluate("wiz.debts.map(d=>d.name)")
      await hasta_final(pg)
      tras=await pg.evaluate(deudas)
      await pg.reload(); await pg.wait_for_timeout(500)
      recarga=await pg.evaluate(deudas)
      R['b']={'toast':toast,'al_restaurar':al,'en_arma_tu_plan':en_wiz,'tras_terminar':tras,'tras_recargar':recarga}
      assert toast=='Respaldo restaurado.',R['b']
      assert al[0] is False and all(x[1] is False for x in al[1]),R['b']
      assert sorted(en_wiz)==['Tarjeta','Todas mis deudas'],R['b']
      assert sorted(tras)==[['Tarjeta',False],['Todas mis deudas',False]] and sorted(recarga)==sorted(tras),R['b']
      allerr+=errs; await ctx.close()

    # c · el mismo teléfono pasa de v7.49 a esta versión con su localStorage y termina Armá tu plan
    if quiero('c'):
      ctx,pg,errs=await nueva()
      await pg.evaluate("([k,v])=>{localStorage.setItem(k,v)}",[KEY,json.dumps(V,ensure_ascii=False)])
      await pg.reload(); await pg.wait_for_timeout(500)
      antes=await pg.evaluate("[needsPlan(),"+deudas+"]")
      await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(250); await hasta_final(pg)
      tras=await pg.evaluate(deudas)
      R['c']={'al_abrir':antes,'tras_terminar':tras}
      assert antes[0] is False and sorted(antes[1])==[['Tarjeta','(sin)'],['Todas mis deudas','(sin)']],R['c']
      assert sorted(tras)==[['Tarjeta',False],['Todas mis deudas',False]],R['c']
      allerr+=errs; await ctx.close()

    # a · control: un archivo recién salido de la bienvenida (onb:true) se restaura y Armá tu plan lo reemplaza
    if quiero('a'):
      ctx1,pg1,e1=await nueva(); await bienvenida(pg1)
      F=await pg1.evaluate("JSON.parse(JSON.stringify(S))"); await ctx1.close()
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      toast=await restaurar(pg,F)
      al=await pg.evaluate("[needsPlan(),S.debts.map(d=>[d.name,isOnbDebt(d)])]")
      await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(250); await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(250)
      await pg.fill('#wName','Tarjeta BCR'); await pg.fill('#wBal','950000'); await pg.fill('#wApr','38'); await pg.fill('#wMin','60000'); await pg.select_option('#wDue','8')   # 22 (6l O y P): 950 000 alcanza los 900 000 de la bienvenida; con menos, «Faltan de anotar» se queda al terminar
      await pg.click('[data-action=wiz-add]'); await pg.wait_for_timeout(250); await hasta_final(pg)
      tras=await pg.evaluate(deudas)
      R['a_control']={'toast':toast,'al_restaurar':al,'tras_terminar':tras}
      assert toast=='Respaldo restaurado.' and al==[True,[['Todas mis deudas',True]]],R['a_control']
      assert tras==[['Tarjeta BCR',False]],R['a_control']
      allerr+=e1+errs; await ctx.close()

    # d · control: con el plan sin terminar, una deuda de bienvenida sin marca (versiones viejas) se reconoce por el nombre
    if quiero('d'):
      ctx,pg,errs=await nueva(); await bienvenida(pg)
      await pg.evaluate("S.debts.forEach(d=>delete d.onb);save(true)"); await pg.reload(); await pg.wait_for_timeout(500)
      al=await pg.evaluate("[S.planDone,needsPlan(),S.debts.map(d=>[d.name,isOnbDebt(d)])]")
      await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(250)
      en_wiz=await pg.evaluate("wiz.debts.map(d=>d.name)")
      R['d_control']={'al_abrir':al,'en_arma_tu_plan':en_wiz}
      assert al==[False,True,[['Todas mis deudas',True]]] and en_wiz==[],R['d_control']
      allerr+=errs; await ctx.close()

    R['errores_consola']=allerr
    assert not allerr,allerr
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
