"""v796/at1d.py · spec 6at.1 (extendido en de7bbe7e): el aviso de logro solo sale si el logro sigue ganado, y el recorrido cuenta como su vuelta.
Casos:
  a) camino real: con el ejemplo, «Ya pagué» el último pago del mes gana «Un mes al día»; «Pago anotado…» lo tapa; antes de que salga,
     Progreso -> «Historial de pagos ›» -> «Deshacer el último pago» (spec 6cb, v7.111: está en la hoja) -> confirmar -> cerrar la hoja. En ~10 s de reloj falso «Logro nuevo: Un mes al día» no sale nunca y el logro no está en S.earned.
  b) control de a): mismo camino sin deshacer: el logro sale una vez, cuando «Pago anotado» se va.
  c) el recorrido corta un aviso de logro a la vista (cuenta como su vuelta): al terminar el recorrido sale otra vez; si luego un aviso común lo tapa, NO vuelve (10 s).
  d) deshacer y volver a pagar con el aviso del logro esperando en la fila (sonda U del revisor): sale una sola vez en ~12 s y el logro queda ganado.
  e) control de d: deshacer, esperar a que la fila de avisos quede vacía y pagar otra vez: el logro, ganado de nuevo, sale una vez (cuenta como nuevo).
Falla en a y c con 46a2a480; falla en d con c0c9189a (e pasa con las dos). Uso: cd pruebas; APP=file:///ruta/index.html python v796/at1d.py
"""
import os as _os, asyncio, json
from playwright.async_api import async_playwright
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
SOLO=_os.environ.get('SOLO')  # a, b, c, d o e
LOGRO='Logro nuevo: Un mes al día'

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva():
      ctx=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,locale='es-CR',timezone_id='America/Costa_Rica',service_workers='block')
      pg=await ctx.new_page(); errs=[]
      await pg.clock.install(time='2026-10-31T10:00:00-06:00')
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400)
      await pg.evaluate("""()=>{loadDemo('base');S.lang='es';S.theme='light';S.onboarded=true;S.toured=true;S.nameAsked=true;S.planDone=true;
        S.tips={today:true,debts:true,money:true,savings:true,progress:true};save(true);try{if(sheetOpen())closeSheet(true)}catch(e){}tab='today';render();window.scrollTo(0,0)}""")
      await pg.wait_for_timeout(300)
      for _ in range(30):  # que pasen los avisos del ejemplo
        await pg.clock.run_for(1000); await pg.wait_for_timeout(40)
        if await pg.evaluate("!$('toast').classList.contains('on')&&!achLater.length"): break
      await pg.clock.run_for(1000); await pg.wait_for_timeout(600)
      assert await pg.evaluate("!$('toast').classList.contains('on')&&!achLater.length&&!toastLater.length")
      assert LOGRO==await pg.evaluate("t('ach_new',{name:t('ach_ontime1')})"),'texto del logro'
      return ctx,pg,errs
    async def ver(pg): return await pg.evaluate("[$('toast').textContent,$('toast').classList.contains('on')]")
    async def pagar(pg):
      await pg.click('.focus-card [data-action=pay]'); await pg.wait_for_selector('#sheet [data-action=pay-confirm]',state='visible')
      await pg.wait_for_timeout(500); await pg.click('#sheet [data-action=pay-confirm]'); await pg.wait_for_timeout(300)
    async def hasta_ultimo(pg):
      """paga hasta el que gana el logro; devuelve con «Pago anotado» a la vista y el logro tapado"""
      for _ in range(8):
        await pagar(pg)
        if await pg.evaluate("(S.earned||[]).includes('ontime1')"): return
        await pg.clock.run_for(8000); await pg.wait_for_timeout(100)
      raise AssertionError('no ganó Un mes al día')
    async def deshacer_en_la_hoja(pg):
      """Puesta al día (12 nov) · spec 6cb, v7.111 («Deshacer el último pago» […] «pasa al final de la hoja "Historial de pagos" (shPays), debajo de
      la lista, con el mismo botón y la misma confirmación»): antes se tocaba en la tarjeta de Progreso. Se comprueba que en Progreso ya no está,
      se abre la hoja desde la fila «Historial de pagos ›» y se deshace ahí. Después se cierra la hoja (6bj.2: queda abierta y al día mientras
      queden pagos): con una hoja abierta los avisos de logro esperan, y la cuenta de «no sale nunca» no mediría nada."""
      await pg.evaluate("tab='progress';render()"); await pg.wait_for_timeout(300)
      assert await pg.locator('[data-action=undo-pay]').count()==0,'6cb: «Deshacer el último pago» ya no va en Progreso'
      await pg.click('#paysRow [data-action=pays]'); await pg.wait_for_selector('#sheet [data-action=undo-pay]',state='visible'); await pg.wait_for_timeout(500)
      n0=await pg.evaluate("S.payments.length")
      await pg.click('#sheet [data-action=undo-pay]'); await pg.wait_for_timeout(300); await pg.click('#confirmYes'); await pg.wait_for_timeout(300)
      assert await pg.evaluate("S.payments.length")==n0-1,'deshacer debía quitar un pago'
      await pg.evaluate("if(sheetOpen())closeSheet(true)"); await pg.wait_for_timeout(400)
      assert not await pg.evaluate("sheetOpen()"),'la hoja del historial tenía que quedar cerrada'
    async def contar(pg,ms,paso=100):
      veces=0; antes=(await ver(pg))==[LOGRO,True]
      for _ in range(ms//paso):
        await pg.clock.run_for(paso); a=await ver(pg); ahora=a==[LOGRO,True]
        if ahora and not antes: veces+=1
        antes=ahora
      return veces

    if SOLO in (None,'a'):
     # a) pagar y deshacer con el logro tapado
     ctx,pg,errs=await nueva()
     await hasta_ultimo(pg)
     cubierto=await ver(pg)
     assert cubierto[1] and cubierto[0]!=LOGRO and 'Logro nuevo' not in cubierto[0],cubierto
     await deshacer_en_la_hoja(pg)
     veces=await contar(pg,10000)
     vio=await ver(pg); ganado=await pg.evaluate("(S.earned||[]).includes('ontime1')")
     R['a']={'cubierto_por':cubierto[0][:40],'veces_logro':veces,'final':vio,'ganado':ganado,'errores':errs}
     assert veces==0 and not ganado and not errs,R['a']
     await ctx.close()

    if SOLO in (None,'b'):
     # b) control: sin deshacer sale una vez
     ctx,pg,errs=await nueva()
     await hasta_ultimo(pg)
     cubierto=await ver(pg); assert cubierto[0]!=LOGRO
     veces=await contar(pg,10000); ganado=await pg.evaluate("(S.earned||[]).includes('ontime1')")
     R['b']={'cubierto_por':cubierto[0][:40],'veces_logro':veces,'ganado':ganado,'errores':errs}
     assert veces==1 and ganado and not errs,R['b']
     await ctx.close()

    if SOLO in (None,'c'):
     # c) el recorrido corta el aviso de logro; vuelve una vez; luego un aviso común lo tapa y no vuelve
     ctx,pg,errs=await nueva()
     await hasta_ultimo(pg)
     await contar(pg,3500)                      # que el logro real salga y quede a la vista
     # un logro a la vista: lo trae el camino real si aún está; si ya salió, se dispara directo con el mismo texto
     if (await ver(pg))!=[LOGRO,True]:
       await pg.clock.run_for(20000); await pg.evaluate(f"achToast({LOGRO!r})")
     assert (await ver(pg))==[LOGRO,True],await ver(pg)
     await pg.clock.run_for(400)   # v7.115 · spec 6bq.3 (300 ms): el logro estuvo a la vista antes de que el recorrido lo corte, así esa salida cuenta
     await pg.evaluate("startTour('today',0)"); await pg.wait_for_timeout(300)
     en_tour=await pg.evaluate("[tourI,toastLater.map(x=>x[0]),$('toast').classList.contains('on')]")
     await pg.evaluate("endTour(true)"); await pg.wait_for_timeout(100)
     # logro 'Un mes al día' sigue ganado: vuelve una vez
     v1=0
     for _ in range(60):                    # espera a que el logro vuelva (visible) y lo tapa en ese momento
       await pg.clock.run_for(100)
       if (await ver(pg))==[LOGRO,True]: v1=1; break
     await pg.clock.run_for(400)   # v7.115 · spec 6bq.3: una vuelta de menos de 300 ms a la vista no cuenta y sale otra vez; aquí la vuelta se ve 400 ms y después la tapa el aviso común
     await pg.evaluate("toast('Y')"); vy=await ver(pg)
     v2=await contar(pg,10000); fin=await ver(pg)
     R['c']={'en_tour':en_tour,'volvio_tras_tour':v1,'tapado_por':vy,'volvio_tras_Y':v2,'final':fin,'errores':errs}
     assert en_tour[0]==0 and en_tour[1]==[LOGRO] and en_tour[2] is False,R['c']
     assert v1==1 and vy==['Y',True] and v2==0 and fin[1] is False and not errs,R['c']
     await ctx.close()

    async def deshacer(pg):
      await deshacer_en_la_hoja(pg)   # spec 6cb (v7.111): Deshacer está en la hoja «Historial de pagos»
      assert not await pg.evaluate("(S.earned||[]).includes('ontime1')"),'deshacer debía quitar el logro'
      await pg.evaluate("tab='today';render();window.scrollTo(0,0)"); await pg.wait_for_timeout(200)

    if SOLO in (None,'d'):
     # d) deshacer y pagar de nuevo en ~1,5 s, con el aviso esperando en la fila
     ctx,pg,errs=await nueva()
     await hasta_ultimo(pg)
     cubierto=await ver(pg); assert cubierto[1] and cubierto[0]!=LOGRO,cubierto
     await deshacer(pg)
     await pagar(pg)
     ganado=await pg.evaluate("(S.earned||[]).includes('ontime1')")
     veces=await contar(pg,12000); fin=await pg.evaluate("(S.earned||[]).includes('ontime1')")
     R['d']={'cubierto_por':cubierto[0][:40],'ganado_tras_pagar':ganado,'veces_logro':veces,'termina_ganado':fin,'errores':errs}
     assert ganado and veces==1 and fin and not errs,R['d']
     await ctx.close()

    if SOLO in (None,'e'):
     # e) control: la fila queda vacía antes de volver a pagar; el logro vuelve a salir una vez
     ctx,pg,errs=await nueva()
     await hasta_ultimo(pg)
     await deshacer(pg)
     for _ in range(40):
       await pg.clock.run_for(500); await pg.wait_for_timeout(30)
       if await pg.evaluate("!$('toast').classList.contains('on')&&!achLater.length&&!toastLater.length"): break
     assert await pg.evaluate("!$('toast').classList.contains('on')&&!achLater.length&&!toastLater.length"),'la fila no quedó vacía'
     await pagar(pg)
     ganado=await pg.evaluate("(S.earned||[]).includes('ontime1')")
     veces=await contar(pg,12000); fin=await pg.evaluate("(S.earned||[]).includes('ontime1')")
     R['e']={'ganado_tras_pagar':ganado,'veces_logro':veces,'termina_ganado':fin,'errores':errs}
     assert ganado and veces==1 and fin and not errs,R['e']
     await ctx.close()
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
