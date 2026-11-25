import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R2-04 · «vence el 31» en meses de 30 días y «vence el 29/30» en febrero (docs/investigacion/2026-09-30/revision-codigo/R2.md).
# Con v7.50 falla: el 10 de setiembre Hoy decía «vence el 31» y el 10 de febrero «vence el 29», «30» y «31».
# El día se acota al último del mes de hoy, como ya hacía el día de pago (spec 6e7 E). El dato guardado no cambia.
# Reloj fijo, zona America/Costa_Rica, datos de ejemplo sin pagos. Imprime JSON; usa assert.
# Unión con el prototipo (spec 6l): «vence el» ahora dice «toca pagar el» (G0) y «Día que toca pagar» en Deudas; en Hoy A el
# pago grande lleva el día en su línea (.focus-card .linea, después del nombre) y la lista del mes vive en su hoja (shMonth,
# #payList). Los mismos días, el mismo acotado y el mismo dato guardado.
# v7.93 · spec 6ak.3: el texto de la tarjeta de Hoy (.focus-card .linea) lleva el mes; las filas de la lista ("toca pagar el 30") no cambian.
# v7.64 (spec P23, 6m.4 c y d): las filas de «Pagos de este mes» son .mp-row (el día va en .mp-l small); «Tus deudas» arranca en carrusel (.dcar-sub) y la lista (.row-btn) está en «Ver todas en lista».
import asyncio,json
from playwright.async_api import async_playwright

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    allerr=[]
    async def nueva(clock,dues,lang='es'):
      ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='es-CR',timezone_id='America/Costa_Rica'); pg=await ctx.new_page(); errs=[]
      await pg.clock.install(time=clock)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400)
      # ejemplo «base» sin pagos: todo el mes queda por pagar, con los días de vencimiento que pide cada caso
      await pg.evaluate("([dues,lang])=>{loadDemo('base');S.payments=[];S.debts=S.debts.slice(0,dues.length);S.debts.forEach((d,i)=>d.due=dues[i]);S.lang=lang;S.toured=true;save();tab='today';render()}",[list(dues),lang])
      await pg.wait_for_timeout(300); return ctx,pg,errs
    async def hoy(pg):
      return await pg.evaluate("({focus:(e=>e?e.lastChild.textContent:'')(document.querySelector('.focus-card .linea')),filas:(()=>{shMonth();const f=[...document.querySelectorAll('#sheet #payList .mp-row .mp-l small')].map(e=>e.textContent);closeSheet(true);return f;})(),dues:S.debts.map(d=>d.due),lead:(document.querySelector('.lead')||{}).textContent||'',ancho:document.documentElement.scrollWidth<=innerWidth})")

    # 1 · setiembre (30 días): días 31, 30 y 29 → la lista dice 29, 30 y 30; nunca «31»
    ctx,pg,errs=await nueva('2026-09-10T10:00:00-06:00',(31,30,29))
    R['sep']=await hoy(pg)
    assert R['sep']['filas']==['toca pagar el 29','toca pagar el 30','toca pagar el 30'],R['sep']
    assert R['sep']['dues']==[31,30,29] and R['sep']['ancho'],R['sep']
    # el dato guardado no cambia (dues, y recargar tampoco lo toca). Spec 6l S (2, v7.56): Deudas y la hoja de la deuda también dicen el día del mes, 30 (antes decían el dato, 31)
    await pg.evaluate("tab='debts';render()"); await pg.wait_for_timeout(200)
    # v7.114 · spec 6bq.5b 1 (M1): «Tus deudas» es solo la lista, sin carrusel ni «Ver todas en lista»: el día se lee en las filas de #dList tal como abre la pestaña (antes, además, en '.dcar-card .dcar-sub' del carrusel)
    # spec 6v8.1 fila 31 («El camino a casa»): cada parada de #dList guarda su línea chica vieja escondida (small.rc-fuera) y muestra la copiada
    # de «Cuánto va a cada deuda este mes» («Este mes {monto} · … · toca pagar el 30»); se lee solo la que se ve. Sin el camino no hay .rc-fuera: igual que antes
    R['sep_deudas']=await pg.evaluate("({carrusel:document.querySelectorAll('#view .dcar-card').length,lista:[...document.querySelectorAll('#view #dList .row-btn .name small:not(.rc-fuera)')].map(e=>e.textContent)})")
    assert R['sep_deudas']['carrusel']==0 and len(R['sep_deudas']['lista'])==3,R['sep_deudas']
    R['sep_deudas_lista']=R['sep_deudas']['lista']
    assert not any(s.endswith('toca pagar el 31') for s in R['sep_deudas_lista']) and sum(s.endswith('toca pagar el 30') for s in R['sep_deudas_lista'])==2 and any(s.endswith('toca pagar el 29') for s in R['sep_deudas_lista']),R['sep_deudas_lista']
    # «Cuánto va a cada deuda» (Tu plan) es la tercera pantalla que dice «vence el»: también acotado
    R['sep_reparto']=await pg.evaluate("[...document.querySelectorAll('#view .wz-row small')].map(e=>e.textContent.split(' · ').pop())")
    assert R['sep_reparto']==['cuota\xa0· toca pagar el 29','cuota\xa0· toca pagar el 30','mínimo ₡55,500 + ₡84,500\xa0· toca pagar el 30'],R['sep_reparto']
    await pg.evaluate("shHist('d1')"); await pg.wait_for_timeout(300)
    R['sep_hoja']=await pg.evaluate("[...document.querySelectorAll('.sheet .dv *')].map(e=>e.textContent).filter(s=>/^\\d+$/.test(s.trim()))")
    assert '30' in R['sep_hoja'] and '31' not in R['sep_hoja'],R['sep_hoja']
    await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(200)
    # el calendario ya ponía el recordatorio el 30 (control): sigue igual; el cuarto es el día de pago del ejemplo (24)
    R['sep_ics']=await pg.evaluate("(remindersICS()||'').match(/DTSTART:\\d{8}/g)")
    assert R['sep_ics']==['DTSTART:20260930','DTSTART:20260930','DTSTART:20260929','DTSTART:20260924'],R['sep_ics']
    await pg.reload(); await pg.wait_for_timeout(500); await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(300)
    R['sep_recarga']=await hoy(pg)
    assert R['sep_recarga']['dues']==[31,30,29] and R['sep_recarga']['filas']==R['sep']['filas'],R['sep_recarga']
    allerr+=errs; await ctx.close()

    # 2 · «Lo que sigue» también: una sola deuda con día 31, el 10 y el 30 de setiembre → «Vence el 30.»
    for k,clock in (('sep_sigue','2026-09-10T10:00:00-06:00'),('sep30_sigue','2026-09-30T21:30:00-06:00')):
      ctx,pg,errs=await nueva(clock,(31,))
      R[k]=await hoy(pg)
      assert R[k]['focus'].startswith('Toca pagar el 30 de setiembre.') and R[k]['filas']==['toca pagar el 30'] and R[k]['dues']==[31],R[k]   # v7.93 · spec 6ak.3
      allerr+=errs; await ctx.close()

    # 3 · febrero de 2027 (28 días): 31, 30 y 29 → todo «vence el 28»; el 29 de febrero de 2028 sí existe
    ctx,pg,errs=await nueva('2027-02-10T10:00:00-06:00',(31,30,29))
    R['feb']=await hoy(pg)
    assert R['feb']['filas']==['toca pagar el 28']*3 and R['feb']['focus'].startswith('Toca pagar el 28 de febrero.') and R['feb']['dues']==[31,30,29],R['feb']   # v7.93 · spec 6ak.3
    allerr+=errs; await ctx.close()
    ctx,pg,errs=await nueva('2028-02-10T10:00:00-06:00',(30,29))
    R['feb_bisiesto']=await hoy(pg)
    assert R['feb_bisiesto']['filas']==['toca pagar el 29','toca pagar el 29'] and R['feb_bisiesto']['focus'].startswith('Toca pagar el 29 de febrero.'),R['feb_bisiesto']   # v7.93 · spec 6ak.3
    allerr+=errs; await ctx.close()

    # 4 · en inglés el ordinal sale del día acotado: «due the 28th», no «31st»
    ctx,pg,errs=await nueva('2027-02-10T10:00:00-06:00',(31,),lang='en')
    R['feb_en']=await hoy(pg)
    assert R['feb_en']['filas']==['due the 28th'] and R['feb_en']['focus'].startswith('Due on February 28th.'),R['feb_en']   # v7.93 · spec 6ak.3
    allerr+=errs; await ctx.close()

    # 5 · control: en un mes de 31 días no se recorta nada, y los días del 1 al 28 siguen igual
    ctx,pg,errs=await nueva('2026-10-10T10:00:00-06:00',(31,30,29))
    R['oct']=await hoy(pg)
    assert R['oct']['filas']==['toca pagar el 29','toca pagar el 30','toca pagar el 31'] and R['oct']['focus'].startswith('Toca pagar el 29 de octubre.'),R['oct']   # v7.93 · spec 6ak.3
    allerr+=errs; await ctx.close()
    ctx,pg,errs=await nueva('2026-09-10T10:00:00-06:00',(5,28))
    R['sep_control']=await hoy(pg)
    assert R['sep_control']['filas']==['toca pagar el 5','toca pagar el 28'] and R['sep_control']['focus'].startswith('Tocaba pagar el 5 de setiembre.'),R['sep_control']   # fila 38: el día 5 ya pasó
    allerr+=errs; await ctx.close()

    R['errores_consola']=allerr
    assert not allerr,allerr
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
