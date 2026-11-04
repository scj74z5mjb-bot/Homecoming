"""v796/at1c.py · spec 6at.1 (última frase): si el recorrido empieza con un aviso de logro a la vista o esperando en la fila,
ese aviso sale al terminar el recorrido COMO aviso de logro (_ach = su texto) y, si lo tapan, vuelve una sola vez.
Casos:
  a) logro tapado por toast('X') y esperando en la fila; empieza el recorrido (startTour('debts')) y termina (endTour(true)):
     el logro sale, achVuelve queda vacío al terminar, y si se gana de nuevo y lo tapa toast('Y') vuelve exactamente una vez.
  b) logro a la vista (sin tapar) cuando empieza el recorrido: después sale como logro (_ach == texto) y, si lo tapa un aviso común, vuelve una vez.
  c) control: un aviso común a la vista cuando empieza el recorrido sale después, como aviso común (_ach null), una vez.
Falla en a y/o b con 1e3660c9 (el recorrido lo convertía en aviso común y quedaba marcado en achVuelve).
Uso: cd pruebas; APP=file:///ruta/index.html python v796/at1c.py
"""
import os as _os, asyncio, json
from playwright.async_api import async_playwright
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
A='Logro nuevo: Prueba A'

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva():
      ctx=await b.new_context(viewport={'width':390,'height':844},locale='es-CR'); pg=await ctx.new_page(); errs=[]
      await pg.clock.install(time='2026-09-30T10:00:00-06:00')
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400)
      await pg.evaluate("loadDemo('base');S.toured=true;S.tips={today:1,debts:1,savings:1,money:1,pro:1,progress:1,progress2:1};save();render()"); await pg.wait_for_timeout(300)
      for _ in range(20):  # que pasen los avisos propios del ejemplo
        await pg.clock.run_for(1000); await pg.wait_for_timeout(40)
        if await pg.evaluate("!$('toast').classList.contains('on')&&!achLater.length"): break
      await pg.clock.run_for(1000); await pg.wait_for_timeout(600)
      assert await pg.evaluate("!$('toast').classList.contains('on')&&!achLater.length&&!toastLater.length&&tourI<0")
      return ctx,pg,errs
    async def ver(pg): return await pg.evaluate("[$('toast').textContent,$('toast').classList.contains('on'),$('toast')._ach]")
    async def correr(pg,ms,texto,paso=100):
      """veces que `texto` pasó a mostrarse (flanco de subida) y con qué _ach"""
      veces=0; achs=[]; antes=False
      for _ in range(ms//paso):
        await pg.clock.run_for(paso); a=await ver(pg); ahora=a[0]==texto and a[1]
        if ahora and not antes: veces+=1; achs.append(a[2])
        antes=ahora
      return veces,achs
    async def vuelve(pg): return await pg.evaluate("[achVuelve.size,achLater.length,toastLater.length,tourI]")
    async def tour(pg):
      await pg.evaluate("startTour('debts')"); await pg.wait_for_timeout(200)
      st=await pg.evaluate("tourI")
      await pg.clock.run_for(3000)           # nada sale durante el recorrido
      dur=await ver(pg)
      await pg.evaluate("endTour(true)"); await pg.wait_for_timeout(100)
      return st,dur

    # a) el caso del revisor
    ctx,pg,errs=await nueva()
    await pg.evaluate(f"achToast({A!r})"); await pg.clock.run_for(500); assert (await ver(pg))[:2]==[A,True]
    await pg.evaluate("toast('X')"); await pg.clock.run_for(50)
    assert (await ver(pg))[:2]==['X',True]
    st,dur=await tour(pg); assert st>=0
    v,achs=await correr(pg,12000,A); fin=await vuelve(pg)
    R['a1']={'durante_recorrido':dur,'veces':v,'_ach':achs,'achVuelve,achLater,toastLater,tourI':fin}
    assert dur[1] is False or dur[0]!=A,R['a1']
    assert 1<=v<=2 and all(x==A for x in achs),R['a1']       # sale como logro; a lo sumo una vez por aparición esperada
    assert fin[0]==0 and fin[1]==0 and fin[2]==0 and fin[3]<0,R['a1']
    # se gana de nuevo, lo tapa Y: vuelve exactamente una vez
    await pg.evaluate(f"achToast({A!r})"); await pg.clock.run_for(500); assert (await ver(pg))[:2]==[A,True]
    await pg.evaluate("toast('Y')")
    v2,achs2=await correr(pg,12000,A); fin2=await vuelve(pg)
    R['a2']={'veces':v2,'_ach':achs2,'final':fin2}
    assert v2==1 and achs2==[A] and fin2[0]==0 and fin2[1]==0,R['a2']
    R['a_errores']=errs[:]; assert not errs,errs
    await ctx.close()

    # b) logro a la vista cuando empieza el recorrido
    ctx,pg,errs=await nueva()
    await pg.evaluate(f"achToast({A!r})"); await pg.clock.run_for(300); assert (await ver(pg))[:2]==[A,True]
    st,dur=await tour(pg); assert st>=0
    v,achs=await correr(pg,12000,A); fin=await vuelve(pg)
    R['b1']={'durante_recorrido':dur,'veces':v,'_ach':achs,'final':fin}
    assert v==1 and achs==[A] and fin[0]==0 and fin[1]==0 and fin[2]==0,R['b1']
    await pg.evaluate(f"achToast({A!r})"); await pg.clock.run_for(500); assert (await ver(pg))[:2]==[A,True]
    await pg.evaluate("toast('Z')")
    v2,achs2=await correr(pg,12000,A); fin2=await vuelve(pg)
    R['b2']={'veces':v2,'_ach':achs2,'final':fin2}
    assert v2==1 and achs2==[A] and fin2[0]==0,R['b2']
    R['b_errores']=errs[:]; assert not errs,errs
    await ctx.close()

    # c) control: aviso común
    ctx,pg,errs=await nueva()
    await pg.evaluate("toast('Común')"); await pg.clock.run_for(300); assert (await ver(pg))[:2]==['Común',True]
    st,dur=await tour(pg); assert st>=0
    v,achs=await correr(pg,12000,'Común'); fin=await vuelve(pg)
    R['c']={'veces':v,'_ach':achs,'final':fin}
    assert v==1 and achs==[None] and fin[0]==0 and fin[1]==0 and fin[2]==0,R['c']
    R['c_errores']=errs[:]; assert not errs,errs
    await ctx.close(); await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
