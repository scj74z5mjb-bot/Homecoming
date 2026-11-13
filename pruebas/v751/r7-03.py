import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R7-03 (docs/investigacion/2026-09-30/revision-codigo/R7.md): en la bienvenida, «Ya uso Homecoming en otro teléfono»
# abre una hoja sin entrada en el historial y atrás saca de la app. Con el arreglo, atrás cierra la hoja (o la confirmación)
# y deja a la persona en la bienvenida, como en el resto de hojas (spec 6e7 A). Falla con v7.50. Usa assert, reloj fijo, imprime JSON.
import asyncio,json,random
from playwright.async_api import async_playwright
PORT=random.randint(20000,59999) # solo para que API sea http y salga el botón: no se levanta servidor ni se toca la red
ST="(()=>({onb:onb()?onbStep:null,sheet:sheetOpen(),ask:askOpen(),h:NAV.h,state:history.state&&history.state.h,tab}))()"

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,H=844,clock='2026-09-30T10:00:00-06:00'):
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,locale='es-CR'); errs=[]
      await ctx.add_init_script(f"window.HC_RESPALDO=true;window.HC_API='http://127.0.0.1:{PORT}'")  # v7.62 · U1: respaldo encendido
      pg=await ctx.new_page(); await pg.clock.install(time=clock)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400); return ctx,pg,errs
    async def atras(pg):
      await pg.go_back(); await pg.wait_for_timeout(300)
      u=pg.url
      return {'url_igual':u==APP,'url':u,**(await pg.evaluate(ST) if u==APP else {})}
    allerr=[]

    # 1 · la hoja «Ya uso Homecoming en otro teléfono» en el paso 0: atrás la cierra y no saca de la app
    ctx,pg,errs=await nueva()
    R['inicio']=await pg.evaluate(ST)
    assert R['inicio']['onb']==0 and R['inicio']['h']==0,R['inicio']
    boton=await pg.evaluate("(()=>{const b=document.querySelector('#view [data-action=sync-join]');return b?b.textContent:null})()")
    assert boton==await pg.evaluate("t('ob_join')"),('falta el botón de la bienvenida',boton)
    await pg.click('#view [data-action=sync-join]'); await pg.wait_for_timeout(400)
    R['hoja_abierta']=await pg.evaluate(ST)
    assert R['hoja_abierta']['sheet'] and R['hoja_abierta']['onb']==0,R['hoja_abierta']
    assert R['hoja_abierta']['h']==1 and R['hoja_abierta']['state']==1,('la hoja no creó su entrada en el historial',R['hoja_abierta'])
    R['atras_1']=await atras(pg)
    assert R['atras_1']['url_igual'],('atrás sacó de la app',R['atras_1'])
    assert not R['atras_1']['sheet'] and R['atras_1']['onb']==0 and R['atras_1']['h']==0 and (R['atras_1']['state'] or 0)==0,R['atras_1']

    # 2 · cerrarla sin atrás (arrastrando, X o al conectar) baja el historial en silencio: no queda una entrada de más
    await pg.click('#view [data-action=sync-join]'); await pg.wait_for_timeout(400)
    assert (await pg.evaluate(ST))['state']==1
    await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(400)
    R['cerrar_baja_historial']=await pg.evaluate(ST)
    assert not R['cerrar_baja_historial']['sheet'] and R['cerrar_baja_historial']['h']==0 and (R['cerrar_baja_historial']['state'] or 0)==0 and R['cerrar_baja_historial']['onb']==0,R['cerrar_baja_historial']

    # 3 · lo mismo en el paso 1 (ya hay una entrada del paso): atrás cierra la hoja y deja el paso donde estaba
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(300)
    await pg.evaluate("shSyncJoin()"); await pg.wait_for_timeout(400)
    R['paso1_hoja']=await pg.evaluate(ST)
    assert R['paso1_hoja']['onb']==1 and R['paso1_hoja']['sheet'] and R['paso1_hoja']['h']==2,R['paso1_hoja']
    R['paso1_atras']=await atras(pg)
    assert R['paso1_atras']['url_igual'] and not R['paso1_atras']['sheet'] and R['paso1_atras']['onb']==1 and R['paso1_atras']['h']==1,R['paso1_atras']
    R['paso1_atras_2']=await atras(pg)
    assert R['paso1_atras_2']['url_igual'] and R['paso1_atras_2']['onb']==0 and R['paso1_atras_2']['h']==0,R['paso1_atras_2']

    # 4 · una confirmación durante la bienvenida (hoy ninguna ruta real la abre; guarda el mismo término del arreglo): atrás la cancela y se queda
    await pg.evaluate("window.__r=null;void ask('¿Seguro?','Sí').then(v=>{window.__r=v})"); await pg.wait_for_timeout(300) # void: que evaluate no espere la promesa
    R['confirm_abierta']=await pg.evaluate(ST)
    assert R['confirm_abierta']['ask'] and R['confirm_abierta']['h']==1,R['confirm_abierta']
    R['confirm_atras']=await atras(pg)
    assert R['confirm_atras']['url_igual'] and not R['confirm_atras']['ask'] and R['confirm_atras']['onb']==0 and R['confirm_atras']['h']==0,R['confirm_atras']
    assert await pg.evaluate("window.__r")==False,'la confirmación no devolvió «no»'

    # 5 · control: fuera de la bienvenida, la misma hoja («Tengo un código o una clave», desde Ajustes) se sigue cerrando con atrás como antes
    await pg.evaluate("S=sample();S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};save();tab='today';render()"); await pg.wait_for_timeout(300)
    # unión con el prototipo (spec 6l F5, Ajustes B): «Tengo un código o una clave» está en la hoja «Tu respaldo ›»
    await pg.evaluate("shSettings()"); await pg.wait_for_timeout(300); await pg.click('#view [data-action=sync-sheet]'); await pg.wait_for_timeout(300); await pg.click('#sheet [data-action=sync-join]'); await pg.wait_for_timeout(400)
    R['control_hoja']=await pg.evaluate(ST)
    assert R['control_hoja']['sheet'] and R['control_hoja']['onb'] is None and R['control_hoja']['h']>=1 and await pg.evaluate("!!document.querySelector('#syIn')"),R['control_hoja']
    R['control_atras']=await atras(pg)
    assert R['control_atras']['url_igual'] and R['control_atras']['h']==R['control_hoja']['h']-1 and not await pg.evaluate("!!document.querySelector('#syIn')&&sheetOpen()"),R['control_atras']
    while R['control_atras']['h']>0: R['control_atras']=await atras(pg)
    assert R['control_atras']['url_igual'] and not R['control_atras']['sheet'] and R['control_atras']['h']==0 and R['control_atras']['tab']=='today',R['control_atras']
    allerr+=errs; await ctx.close()

    R['errores_consola']=allerr
    assert not allerr,allerr
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
