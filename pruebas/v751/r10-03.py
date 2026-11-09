import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R10-03 · el aviso (toast) se anuncia al lector de pantalla (role=status, aria-live=polite) y al irse
# sale del árbol de accesibilidad (visibility:hidden), como .sheet:not(.open). Sin cambio visible.
# c1, c2 y c4 fallan con v7.50; c3 es el control. SOLO=c1 corre uno.
import asyncio,json
from playwright.async_api import async_playwright
SOLO=_os.environ.get('SOLO')

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,H=844,clock='2026-09-30T10:00:00-06:00'):
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,locale='es-CR'); pg=await ctx.new_page(); errs=[]
      await pg.clock.install(time=clock)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400); return ctx,pg,errs
    async def ejemplo(pg):
      await pg.evaluate("loadDemo('base');S.toured=true;save();render()"); await pg.wait_for_timeout(300)
    async def sin_logros(pg):
      # spec 6at.1: un aviso que no es de logro no tapa al de logro; este vuelve a la fila y se muestra después.
      # loadDemo('base') muestra «Logro nuevo: Tu plan armado»; se deja pasar entero (reloj falso) antes de medir lo del test.
      for _ in range(20):
        await pg.clock.run_for(1000); await pg.wait_for_timeout(60)
        if await pg.evaluate("!$('toast').classList.contains('on')&&!achLater.length"): break
      await pg.clock.run_for(1000); await pg.wait_for_timeout(600)  # deja terminar el fundido (CSS, tiempo real)
      hid=await pg.evaluate("[$('toast').className,getComputedStyle($('toast')).visibility,achLater.length]")
      # v7.111 · spec 6cb.1: el aviso de logro lleva el tarrito (clase «ach»); la clase se queda hasta el aviso siguiente que no es de logro, pero ya sin «on»
      assert set(hid[0].split()) in ({'toast'},{'toast','ach'}) and hid[1]=='hidden' and hid[2]==0,hid
    async def estado(pg):
      cs="getComputedStyle($('toast'))"
      return await pg.evaluate(f"[$('toast').className,{cs}.visibility,{cs}.opacity,$('toast').textContent]")
    async def en_arbol(ctx,pg,txt):
      aria=await pg.locator('body').aria_snapshot()
      cdp=await ctx.new_cdp_session(pg); tree=await cdp.send('Accessibility.getFullAXTree'); await cdp.detach()
      n=[x for x in tree['nodes'] if txt in str(x.get('name',{}).get('value','')) and not x.get('ignored')]
      return {'aria_snapshot':txt in aria,'nodos_cdp':len(n)}
    def quiero(k): return not SOLO or SOLO==k
    allerr=[]

    # c1 · el aviso es una región viva: role=status y aria-live=polite desde el HTML
    if quiero('c1'):
      ctx,pg,errs=await nueva()
      R['c1']=await pg.evaluate("[$('toast').getAttribute('role'),$('toast').getAttribute('aria-live')]")
      assert R['c1']==['status','polite'],R['c1']
      allerr+=errs; await ctx.close()

    # c2 · Progreso → «Historial de pagos» → «Deshacer el último pago» → «Deshacer»: sale «Último pago deshecho.»; 3,5 s después está escondido y fuera del árbol
    if quiero('c2'):
      ctx,pg,errs=await nueva(); await ejemplo(pg); await sin_logros(pg)
      await pg.evaluate("tab='progress';render()"); await pg.wait_for_timeout(300)
      # v7.111 · spec 6cb: «Deshacer el último pago» va al final de la hoja «Historial de pagos» (la abre la fila de Progreso), con la misma confirmación
      await pg.click('#view [data-action=pays]'); await pg.wait_for_timeout(300)
      await pg.click('#sheet.open [data-action=undo-pay]'); await pg.wait_for_timeout(200); await pg.click('#confirmYes'); await pg.wait_for_timeout(150)
      msg=await pg.evaluate("t('undo_done')"); on=await estado(pg)
      await pg.clock.run_for(3500); await pg.wait_for_timeout(500)
      off=await estado(pg); arbol=await en_arbol(ctx,pg,msg[:12])
      await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(300); arbol_hoy=await en_arbol(ctx,pg,msg[:12])
      R['c2']={'msg':msg,'on':on,'off':off,'arbol':arbol,'arbol_hoy':arbol_hoy}
      assert on[0]=='toast on' and on[1]=='visible' and on[3]==msg,R['c2']
      assert off[0]=='toast' and off[1]=='hidden' and off[2]=='0',R['c2']
      assert arbol=={'aria_snapshot':False,'nodos_cdp':0} and arbol_hoy==arbol,R['c2']
      allerr+=errs; await ctx.close()

    # c3 · control: mientras se ve, el aviso sigue visible, opaco y en el árbol (el arreglo no lo calla ni lo esconde antes de tiempo)
    if quiero('c3'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      await pg.evaluate("toast('Aviso de prueba R10-03')"); await pg.wait_for_timeout(400)
      on=await estado(pg); arbol=await en_arbol(ctx,pg,'Aviso de prueba R10-03')
      await pg.clock.run_for(1500); aun=await estado(pg)
      R['c3']={'on':on,'arbol':arbol,'a_1_5s':aun}
      assert on[1]=='visible' and on[2]=='1' and arbol['aria_snapshot'] and arbol['nodos_cdp']>=1,R['c3']
      assert aun[0]=='toast on' and aun[1]=='visible',R['c3']
      allerr+=errs; await ctx.close()

    # c4 · dos avisos seguidos: el segundo vuelve a mostrarse (visible) y luego los dos quedan escondidos; con el tema de noche igual
    if quiero('c4'):
      ctx,pg,errs=await nueva(); await ejemplo(pg); await sin_logros(pg)
      await pg.evaluate("toast('Primero')"); await pg.clock.run_for(3500); await pg.wait_for_timeout(500); a=await estado(pg)
      await pg.evaluate("toast('Segundo')"); await pg.wait_for_timeout(400); b2=await estado(pg)
      await pg.evaluate("S.theme='dark';applyTheme()"); await pg.wait_for_timeout(100); c=await estado(pg)
      await pg.clock.run_for(3500); await pg.wait_for_timeout(500); d=await estado(pg)
      R['c4']={'primero_ido':a,'segundo':b2,'segundo_noche':c,'segundo_ido':d}
      assert a[1]=='hidden' and b2[1]=='visible' and b2[2]=='1' and c[1]=='visible' and d[1]=='hidden' and d[2]=='0',R['c4']
      allerr+=errs; await ctx.close()

    R['errores_consola']=allerr
    assert not allerr,allerr
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
