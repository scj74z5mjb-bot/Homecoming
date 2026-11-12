"""v796/at1b.py · spec 6at.1: un aviso que no es de logro tapa al de logro; el de logro vuelve a la fila y se muestra otra vez, pero UNA sola vez.
Casos:
  a) aviso de logro a la vista, toast('X') lo tapa: cuando X se va, el de logro vuelve (visible, con su texto).
  b) mientras sale por segunda vez lo tapa toast('Y'): cuando Y se va, el aviso queda escondido y el logro NO sale una tercera vez (ventana de 12 s de reloj falso).
  c) control: un aviso de logro sin interrupción sale una vez y se esconde.
El aviso de logro se dispara con achToast('Logro nuevo: …') directo (es la función que usa la app al ganar un logro; un camino real
repite lo mismo y arrastra otros avisos). Antes se deja pasar el «Logro nuevo: Tu plan armado» de loadDemo('base').
Falla en b con la v7.96 intermedia 13ff9063 (volvía cada vez). Uso: cd pruebas; APP=file:///ruta/index.html python v796/at1b.py
"""
import os as _os, asyncio, json
from playwright.async_api import async_playwright
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
LOGRO='Logro nuevo: Aviso de prueba'

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva():
      ctx=await b.new_context(viewport={'width':390,'height':844},locale='es-CR'); pg=await ctx.new_page(); errs=[]
      await pg.clock.install(time='2026-09-30T10:00:00-06:00')
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400)
      await pg.evaluate("loadDemo('base');S.toured=true;save();render()"); await pg.wait_for_timeout(300)
      for _ in range(20):  # que pase «Logro nuevo: Tu plan armado» del ejemplo
        await pg.clock.run_for(1000); await pg.wait_for_timeout(40)
        if await pg.evaluate("!$('toast').classList.contains('on')&&!achLater.length"): break
      await pg.clock.run_for(1000); await pg.wait_for_timeout(600)
      assert await pg.evaluate("!$('toast').classList.contains('on')&&!achLater.length")
      return ctx,pg,errs
    async def ver(pg): return await pg.evaluate("[$('toast').textContent,$('toast').classList.contains('on')]")
    async def correr(pg,ms,paso=100):
      """avanza el reloj y devuelve cuántas veces el logro pasó a mostrarse (texto LOGRO con 'on' que antes no estaba así)"""
      veces=0; antes=await ver(pg)==[LOGRO,True]
      for _ in range(ms//paso):
        await pg.clock.run_for(paso); a=await ver(pg); ahora=a==[LOGRO,True]
        if ahora and not antes: veces+=1
        antes=ahora
      return veces
    async def hasta_logro(pg,max_ms=6000):
      for _ in range(max_ms//100):
        await pg.clock.run_for(100)
        if await ver(pg)==[LOGRO,True]: return True
      return False
    async def oculto(pg):
      await pg.wait_for_timeout(600)
      return await pg.evaluate("[$('toast').className,getComputedStyle($('toast')).visibility,achLater.length]")

    # c) control
    ctx,pg,errs=await nueva()
    await pg.evaluate(f"achToast({LOGRO!r})"); v1=await ver(pg); veces=await correr(pg,10000); h=await oculto(pg)
    R['c']={'al_inicio':v1,'veces_despues':veces,'final':h}
    # Puesta al día (12 nov) · spec 6cb.1, v7.111 («El aviso de logro […] lleva el tarrito chico a la izquierda, dentro de la pastilla»): el aviso
    # de logro lleva la clase «ach» y la conserva al esconderse; lo que se mide es que ya no tiene «on» y no se ve. Con el tarrito adentro.
    R['c']['tarrito']=await pg.evaluate("$('toast').querySelectorAll('.ach-jar').length")
    assert v1==[LOGRO,True] and veces==0 and h==['toast ach','hidden',0] and R['c']['tarrito']==1,R['c']
    await ctx.close()

    # a) y b)
    ctx,pg,errs=await nueva()
    await pg.evaluate(f"achToast({LOGRO!r})"); v1=await ver(pg); assert v1==[LOGRO,True],v1
    await pg.clock.run_for(500)
    await pg.evaluate("toast('X')"); vx=await ver(pg)
    await pg.clock.run_for(2700)                     # X (2,6 s) se va
    ido=await ver(pg)
    vuelve=await hasta_logro(pg); v2=await ver(pg); vis2=await pg.evaluate("getComputedStyle($('toast')).visibility")
    R['a']={'tapado_por':vx,'tras_irse_X':ido,'vuelve':vuelve,'segunda_vez':v2,'visibility':vis2}
    assert vx==['X',True] and ido[1] is False,R['a']
    assert vuelve and v2==[LOGRO,True] and vis2=='visible',R['a']
    # b) lo tapa Y mientras sale por segunda vez
    await pg.clock.run_for(400)
    assert await ver(pg)==[LOGRO,True]
    await pg.evaluate("toast('Y')"); vy=await ver(pg)
    muestras=[]; terceras=0; antes=False
    for i in range(120):                              # 12 s de reloj falso
      await pg.clock.run_for(100); a=await ver(pg); ahora=a==[LOGRO,True]
      if ahora and not antes: terceras+=1
      antes=ahora
      if i%20==0: muestras.append(a)
    h=await oculto(pg)
    R['b']={'tapado_por':vy,'muestras_cada_2s':muestras,'terceras_veces':terceras,'final':h}
    assert vy==['Y',True],R['b']
    assert terceras==0 and h==['toast','hidden',0],R['b']
    R['errores_consola']=errs; assert not errs,errs
    await ctx.close(); await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
