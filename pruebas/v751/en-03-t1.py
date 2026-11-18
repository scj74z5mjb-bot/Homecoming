import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · EN-03-T1 (docs/investigacion/2026-09-30/ingles/03-deudas-plan.md, T1; LEEME sección 4).
# Después de «Ya pagué», la tarjeta «Lo que sigue» (con «Me cayó plata extra») volvía solo al recargar: justPaid nunca
# bajaba. Ahora:
#  · justo después del pago, sin tarjeta y con consejo (spec 6b, línea 81), y el consejo se queda mientras no cambiés
#    de pestaña (tocar el tema o un render(true), como el del respaldo, no lo borra);
#  · al volver a Hoy desde otra pestaña, la tarjeta vuelve con «Ya pagué» y «Me cayó plata extra», sin consejo;
#  · el tarrito de Progreso rueda después de cada pago (spec 6h, línea 613), aunque hayás vuelto a Hoy antes de abrirlo,
#    y rueda una vez por pago, no en cada visita.
# Falla con v7.50. Usa assert y reloj fijo.
# Unión con el prototipo (spec 6l F4, Hoy A): la tarjeta grande del pago ya no se esconde después de «Ya pagué» (es el único
# lugar de Hoy con el pago que sigue) y «¿Te cayó plata extra?» es una fila-puerta aparte, siempre a la vista. Lo que este
# arreglo cuida sigue igual: el consejo sale después del pago y se queda en Hoy, se va al volver de otra pestaña, y Progreso
# rueda una vez por pago. La lista del mes vive en su hoja: «pendientes» se cuenta ahí y «Ya pagué» se toca en la tarjeta
# grande, que paga lo mismo que la primera fila pendiente de la lista.
# v7.64 (spec P23, L32 5c): en la lista del mes ya no hay un «Ya pagué» por fila (hay uno solo, #mpPay, que anota la fila elegida); «pendientes» cuenta las filas pendientes (.mp-row sin .done).
import asyncio,json
from playwright.async_api import async_playwright

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(lang='es',W=390,H=844,clock='2026-10-02T10:00:00-06:00'):
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,locale='es-CR'); pg=await ctx.new_page(); errs=[]
      await pg.clock.install(time=clock)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400)
      await pg.evaluate("loadDemo('base');S.toured=true;S.lang=%s;save();render()"%json.dumps(lang)); await pg.wait_for_timeout(300)
      return ctx,pg,errs
    async def mira(pg):
      return await pg.evaluate("""({tab,justPaid,
        extra:document.querySelectorAll('#view [data-action=extra]').length,
        focus:document.querySelectorAll('#view .focus-card:not(.pila-out)').length,   /* v7.91 · spec 6ai.2.2: la copia que sale (.pila-out, inerte y aria-hidden) vive 700 ms y no cuenta */
        focusPay:document.querySelectorAll('#view .focus-card [data-action=pay]').length,
        pendientes:(()=>{if(document.querySelector('#payList'))return document.querySelectorAll('#payList .mp-row:not(.done)').length;if(sheetOpen())return -1;shMonth();const n=document.querySelectorAll('#sheet #payList .mp-row:not(.done)').length;closeSheet(true);return n;})(),
        tip:!!document.getElementById('tipCard'),
        reels:document.querySelectorAll('#view .reel').length})""")
    async def ir(pg,tb,espera=120):
      # toque real en la barra de pestañas; se mide antes de que los carretes terminen (1,9 s)
      await pg.click('#nav [data-tab=%s]'%tb); await pg.wait_for_timeout(espera); return await mira(pg)
    async def pagar(pg):
      await pg.click('#view .focus-card [data-action=pay]'); await pg.wait_for_timeout(300)
      await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(700); return await mira(pg)
    # v7.114 · spec 6bq.5b 3 (M3): con las pestañas ya no hay botón del tema arriba; el tema se cambia en Ajustes › Tema. Mismo cambio (claro ↔ oscuro), con toques, y de vuelta a la pestaña.
    async def tema_por_ajustes(pg):
      assert await pg.evaluate("(e=>!e||e.getClientRects().length===0)(document.querySelector('header [data-action=theme]'))"),'con las pestañas el botón del tema no se ve (6bq.5b 3)'
      a=await pg.evaluate("isDark()")
      await pg.click('[data-action=settings]'); await pg.wait_for_timeout(400)
      await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=app] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla app (fila 45, 6v8.40)');b.click()})()"); await pg.click('#sheet.open [data-action=set-f][data-k=theme]'); await pg.wait_for_timeout(400)
      await pg.click('#sheet [data-action=theme-set][data-t=%s]'%('light' if a else 'dark')); await pg.wait_for_timeout(300)
      await pg.click('#sheet [data-action=set-back]'); await pg.wait_for_timeout(400)
      await pg.click('#sheet.open .set-back [data-action=sheet-back]'); await pg.wait_for_timeout(400)   # fila 45 (6v8.40): la hoja del tema vuelve a «Preferencias»; su «Atrás», a Ajustes
      await pg.click('[data-action=set-close]'); await pg.wait_for_timeout(500)
      assert await pg.evaluate("isDark()")!=a and not await pg.evaluate("sheetOpen()||!!setScr"),'el tema no cambió o Ajustes sigue abierto'
    calma=lambda pg: pg.wait_for_timeout(2100)  # deja aterrizar los carretes
    allerr=[]
    for lang in ('es','en'):
      ctx,pg,errs=await nueva(lang); r={}
      # Progreso y Hoy ya abiertos en la sesión: sin pago no volverían a rodar
      await ir(pg,'progress'); await calma(pg); await ir(pg,'today'); await calma(pg)
      r['antes']=antes=await mira(pg)
      assert antes['tab']=='today' and antes['extra']==1 and antes['focusPay']==1 and antes['pendientes']>=2 and not antes['tip'],antes
      # 1 · «Ya pagué» en la primera fila del mes: tarjeta fuera, consejo, Hoy rueda
      r['recien']=x=await pagar(pg)
      assert x['tip'] and x['focus']==1 and x['focusPay']==1 and x['extra']==1 and x['reels']>0 and x['pendientes']==antes['pendientes']-1>=1,x   # v7.64: la fila pagada queda con ✓ (.done) y ya no cuenta como pendiente
      # 2 · tocar el tema y un render(true) (como el del respaldo) no cambian de pestaña: el consejo se queda
      await tema_por_ajustes(pg); r['tema']=x=await mira(pg)   # v7.114 · spec 6bq.5b 3 (antes: toque en el botón del tema de arriba)
      assert x['tip'] and x['focus']==1,x
      await pg.evaluate("render(true)"); await pg.wait_for_timeout(200); r['render_true']=x=await mira(pg)
      assert x['tip'] and x['focus']==1,x
      await calma(pg)
      # 3 · el tarrito de Progreso rueda después del pago (spec 6h)
      r['progreso']=x=await ir(pg,'progress'); assert x['reels']>0,x
      await calma(pg)
      # 4 · de vuelta en Hoy: tarjeta con «Ya pagué» y «Me cayó plata extra», sin consejo
      r['vuelta']=x=await ir(pg,'today')
      assert x['focus']==1 and x['focusPay']==1 and x['extra']==1 and not x['tip'] and x['justPaid'] is False,x
      r['extra_en_app']=await pg.evaluate("document.querySelectorAll('[data-action=extra]').length"); assert r['extra_en_app']==1,r
      await calma(pg)
      # 5 · segundo pago: el consejo sale otra vez, una vez
      r['pago2']=x=await pagar(pg); assert x['tip'] and x['focus']==1 and x['reels']>0,x
      await calma(pg); await ir(pg,'debts'); await calma(pg)
      r['vuelta2']=x=await ir(pg,'today'); assert not x['tip'] and x['extra']==1 and x['focus']==1,x
      await calma(pg)
      # 6 · Progreso rueda aunque se haya vuelto a Hoy antes de abrirlo, y una sola vez por pago
      r['progreso2']=x=await ir(pg,'progress'); assert x['reels']>0,x
      await calma(pg); await ir(pg,'debts'); await calma(pg)
      r['progreso2_otra_vez']=x=await ir(pg,'progress'); assert x['reels']==0,x
      # 7 · recargar en Hoy: igual que al volver
      await ir(pg,'today'); await pg.reload(); await pg.wait_for_timeout(600)
      r['recarga']=x=await mira(pg); assert x['extra']==1 and x['focus']==1 and not x['tip'],x
      R[lang]=r; allerr+=errs; await ctx.close()
    R['errores']=allerr
    assert not allerr,allerr
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
