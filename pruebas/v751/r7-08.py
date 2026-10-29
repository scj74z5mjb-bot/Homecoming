import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R7-08 (docs/investigacion/2026-09-30/revision-codigo/R7.md): con teclado, la hoja atrapa el foco,
# Escape la cierra (igual que arrastrar) y al cerrar el foco vuelve a lo que la abrió. Falla con v7.50.
# Unión con el prototipo (spec 6l F4, puerta única): «Hasta que te paguen» ya no es una tarjeta tocable entera; se abre con su
# fila-puerta (#untilCard [data-action=until], un botón). El foco tiene que volver a esa puerta.
# spec 6l T6: esa puerta ya no abre hoja (lleva a «Tu mes»); la hoja de Hoy que se abre con puerta es «Debés en total» (#hoursCard [data-action=total]).
# v7.64 (spec 6m.1 f 1 y 6m.2 a): #hoursCard es la cajita de las horas y es ella misma el botón (#hoursCard[data-action=total]); abre lo mismo y el foco tiene que volver a la cajita.
import asyncio,json
from playwright.async_api import async_playwright

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='es-CR'); pg=await ctx.new_page(); errs=[]; pg.set_default_timeout(15000)
    await pg.clock.install(time='2026-09-30T10:00:00-06:00')
    pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
    await pg.goto(APP); await pg.wait_for_timeout(400)
    await pg.evaluate("loadDemo('base');S.toured=true;save();render()"); await pg.wait_for_timeout(300)
    assert await pg.evaluate("!!document.querySelector('button#hoursCard[data-action=total]')"),'falta la puerta de «Debés en total»'
    PUERTA='button#hoursCard[data-action=total]'
    vuelve="(a=>a&&a.closest&&a.closest('#hoursCard')&&a.dataset.action==='total'?'hoursCard':(a&&(a.id||a.tagName)))(document.activeElement)"
    donde="(()=>{const a=document.activeElement;if(!a||a===document.body)return 'BODY';if(document.getElementById('sheet').contains(a))return 'sheet';if(a.closest('.app')||a.closest('.tabs'))return 'fondo:'+(a.id||a.dataset.action||a.tagName);return a.id||a.tagName})()"

    # 1 · abrir con Enter: el foco entra a la hoja
    await pg.focus(PUERTA); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(450)
    R['abre']=await pg.evaluate("sheetOpen()"); R['foco_al_abrir']=await pg.evaluate(donde)
    assert R['abre'],R
    assert R['foco_al_abrir']=='sheet',R

    # 2 · Tab ×20 no sale de la hoja (nunca cae en Hoy ni en las pestañas)
    vistos=[]
    for _ in range(20):
      await pg.keyboard.press('Tab'); await pg.wait_for_timeout(30); vistos.append(await pg.evaluate(donde))
    R['tab']=vistos
    assert not any(v.startswith('fondo:') for v in vistos),R
    assert 'sheet' in vistos,R
    # nada de atrás cambió: la pestaña sigue en Hoy y la hoja abierta
    R['tab_sigue']=await pg.evaluate("tab"); assert R['tab_sigue']=='today',R
    assert await pg.evaluate("sheetOpen()"),R

    # 3 · Escape cierra y el foco vuelve a la tarjeta que la abrió
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(350)
    R['esc_cierra']=not await pg.evaluate("sheetOpen()"); R['foco_al_cerrar']=await pg.evaluate(vuelve)
    assert R['esc_cierra'],R
    assert R['foco_al_cerrar']=='hoursCard',R
    R['historial_ok']=await pg.evaluate("navLevels()===0"); assert R['historial_ok'],R

    # 4 · abierta con el dedo y cerrada tocando el fondo: el foco también vuelve
    # v7.81 · spec 6v.2 d: «Debés en total» (total) es pantalla completa y no tiene afuera: tocar arriba no la cierra, «‹ Atrás» sí, y el foco vuelve a la cajita.
    # Lo de tocar el fondo se prueba con una hoja que NO está en PANT: «Ya pagué» (#view [data-action=pay]); el foco vuelve a ese botón.
    await pg.click(PUERTA); await pg.wait_for_timeout(450)
    assert await pg.evaluate("sheetOpen()"),'no abrió con clic'
    R['total_es_pantalla']=await pg.evaluate("$('sheet').classList.contains('full')"); assert R['total_es_pantalla'],R
    await pg.mouse.click(195,30); await pg.wait_for_timeout(350)
    R['pantalla_no_cierra_arriba']=await pg.evaluate("sheetOpen()"); assert R['pantalla_no_cierra_arriba'],R
    await pg.click('#fullBar button'); await pg.wait_for_timeout(350)
    R['atras_cierra_pantalla']=not await pg.evaluate("sheetOpen()"); R['foco_tras_atras']=await pg.evaluate(vuelve)
    assert R['atras_cierra_pantalla'] and R['foco_tras_atras']=='hoursCard',R
    vuelve_pay="(a=>a&&a.dataset&&a.dataset.action==='pay'&&a.closest('#view')?'pay':(a&&(a.id||a.tagName)))(document.activeElement)"
    await pg.click('#view [data-action=pay]'); await pg.wait_for_timeout(450)
    assert await pg.evaluate("sheetOpen()&&!$('sheet').classList.contains('full')"),'«Ya pagué» tiene que ser hoja, no pantalla'
    await pg.mouse.click(195,30); await pg.wait_for_timeout(350)
    R['fondo_cierra']=not await pg.evaluate("sheetOpen()"); R['foco_tras_fondo']=await pg.evaluate(vuelve_pay)
    assert R['fondo_cierra'] and R['foco_tras_fondo']=='pay',R

    # 5 · hoja con campo: el foco termina en el campo, y Escape también la cierra y devuelve el foco (Ajustes).
    # 16a (6l Q): Ajustes ya no tiene campos (una fila por dato); el campo está en la hoja chica que abre cada fila, con el teclado; Escape vuelve a Ajustes y otro Escape la cierra
    await pg.focus('[data-action=settings]'); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(450)
    # spec 6l T4d: Ajustes es una pantalla dentro de la página: el foco va a su «‹ Atrás» (en la página, no en una hoja)
    R['ajustes_foco']=await pg.evaluate(donde); assert R['ajustes_foco']=='fondo:set-close',R
    await pg.focus('#view .door[data-k=name]'); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(450)
    R['ajustes_en_campo']=await pg.evaluate("document.activeElement&&document.activeElement.tagName==='INPUT'&&document.getElementById('sheet').contains(document.activeElement)")
    assert R['ajustes_en_campo'],R
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(350)
    R['hoja_chica_vuelve']=await pg.evaluate("!sheetOpen()&&!!setScr&&(document.querySelector('#view h1')||{}).textContent==='Ajustes'"); assert R['hoja_chica_vuelve'],R
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(350)
    R['ajustes_cierra']=not await pg.evaluate("sheetOpen()||!!setScr"); R['ajustes_vuelve']=await pg.evaluate("document.activeElement&&document.activeElement.dataset.action")
    assert R['ajustes_cierra'] and R['ajustes_vuelve']=='settings',R

    # 6 · Escape con una confirmación abierta responde «no» (como atrás)
    await pg.evaluate("window.__r=null;ask('¿Seguro?','Sí').then(v=>{window.__r=v});0"); await pg.wait_for_timeout(200)  # el ;0 evita esperar la promesa
    assert await pg.evaluate("askOpen()"),'no abrió la confirmación'
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200)
    R['esc_confirm']=await pg.evaluate("[askOpen(),window.__r]"); assert R['esc_confirm']==[False,False],R

    # 7 · Escape durante el recorrido lo cierra
    await pg.evaluate("S.toured=false;save();startTour('today')"); await pg.wait_for_timeout(400)
    assert await pg.evaluate("tourI>=0"),'no arrancó el recorrido'
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
    R['esc_tour']=await pg.evaluate("tourI<0&&document.getElementById('tour').hidden"); assert R['esc_tour'],R

    # 8 · sin hoja, Escape no hace nada raro
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(100)
    R['sin_hoja']=await pg.evaluate("[tab,sheetOpen(),askOpen()]"); assert R['sin_hoja']==['today',False,False],R

    R['errores']=errs; assert not errs,errs
    await ctx.close(); await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))

asyncio.run(main())
