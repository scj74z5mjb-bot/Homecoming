import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R2-08 · el paso «Tu aguinaldo» (1 de noviembre al 20 de diciembre) salía solo si el monto era 0: anotado en 2026, en 2027 no salía.
# Ahora el monto queda con su año (S.aguiYear) y el paso vuelve al año siguiente. Si el aguinaldo es el mismo, tocar el paso lo cierra
# (mirar el plan del aguinaldo cuenta como revisarlo): el campo no dispara «change» con el mismo monto.
# Falla con v7.50 (caso 2) y con el parche de la ronda 1 (caso 3).
# v7.114 (spec 6bn.3, Revisión P2): el caso 3 sigue la regla nueva: tocar el paso abre «Cambiar» con el campo vacío, el año queda el viejo hasta guardar y con «Atrás» nada cambia
# (con la v7.113 el toque marcaba 2027 y traía ₡1,500,000: el caso 3 falla ahí). Antes el assert de ese caso cortaba la prueba y los casos 4 a 8 no corrían con la v7.114. Reloj fijo, zona CR, blur real (sin dispatch_event), assert, JSON.
# v7.64 (spec L32 7c-a y 7c-b): el aguinaldo ya no está en Tu plata; vive en la hoja «Lo que te llega al mes» (#agui, debajo del ingreso). El paso «Tu aguinaldo» de Hoy abre esa hoja con el foco en el campo
# (antes llevaba a Tu plata); el monto se guarda al salir del campo; «Atrás» (set-back) cierra la hoja. El caso 4 abre la hoja desde la fila «Te llega al mes» de Tu plata.
# v7.66 (spec 6o.2 b y 66-Q4; Wilmer 20 oct, «2A»): la hoja es de cajitas con «Cambiar»; el campo es #sAgui y se guarda con «Guardar» (ya no al salir del campo);
# el paso abre la hoja con los campos abiertos y el foco en #sAgui; «Atrás» con los campos abiertos vuelve a las cajitas y el de las cajitas cierra la hoja.
# Lo que mide esta prueba (el año del aguinaldo y el paso) no cambia: solo cómo se escribe y cómo se sale.
import asyncio,json
from playwright.async_api import async_playwright

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(clock,W=390,dark=False):
      ctx=await b.new_context(viewport={'width':W,'height':844},device_scale_factor=2,locale='es-CR',timezone_id='America/Costa_Rica',color_scheme='dark' if dark else 'light'); pg=await ctx.new_page(); errs=[]
      await pg.clock.install(time=clock)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400); return ctx,pg,errs
    async def recargar(pg,clock):
      await pg.clock.set_fixed_time(clock); await pg.reload(); await pg.wait_for_timeout(500)
    pasos="stepsList().map(s=>s.k)"
    estado="({pasos:"+pasos+",monto:S.aguinaldo,year:S.aguiYear===undefined?null:S.aguiYear,dom:document.querySelectorAll('[data-step=agui]').length})"
    async def tocar_paso(pg):
      await pg.click('[data-step=agui] .step'); await pg.wait_for_timeout(400)
    async def escribir(pg,monto):   # v7.66: «Cambiar» si hace falta, escribir y «Guardar» (antes: salir del campo con Tab)
      if not await pg.locator('#sAgui').count(): await pg.click('#sheet [data-action=ing-edit]'); await pg.wait_for_timeout(350)
      await pg.fill('#sAgui',monto); await pg.click('#sheet [data-action=ing-save]'); await pg.wait_for_timeout(400)
    async def a_hoy(pg):
      for _ in range(2):   # v7.66: «Atrás» de los campos vuelve a las cajitas; el de las cajitas cierra la hoja
        if await pg.evaluate("sheetOpen()"): await pg.click('#sheet .set-back button'); await pg.wait_for_timeout(450)
      await pg.click('.tabs [data-tab=today]'); await pg.wait_for_timeout(400)

    # 1 · ejemplo (aguinaldo ya anotado) el 15 de noviembre de 2026: el paso no sale; con 0 sí; al anotarlo se va y queda con el año
    ctx,pg,errs=await nueva('2026-11-15T10:00:00-06:00')
    await pg.evaluate("loadDemo('base');S.aguinaldo=1450000;S.toured=true;save();render()"); await pg.wait_for_timeout(300)   # spec 6l R (R7): los ejemplos traen el aguinaldo en 0; aquí se anota para probar lo mismo que antes
    R['1_ejemplo_2026']=await pg.evaluate(pasos)
    assert 'agui' not in R['1_ejemplo_2026'],R
    await pg.evaluate("S.aguinaldo=0;save();render()"); await pg.wait_for_timeout(300)
    R['1_con_cero']=await pg.evaluate(estado)
    assert 'agui' in R['1_con_cero']['pasos'] and R['1_con_cero']['dom']==1,R
    # con 0, tocar el paso sin escribir nada no lo cierra (como en v7.50: falta el monto)
    await tocar_paso(pg); await a_hoy(pg)
    R['1_cero_solo_tocar']=await pg.evaluate(estado)
    assert 'agui' in R['1_cero_solo_tocar']['pasos'] and R['1_cero_solo_tocar']['dom']==1,R
    await tocar_paso(pg); await escribir(pg,'1500000'); await a_hoy(pg)
    R['1_anotado']=await pg.evaluate(estado)
    assert 'agui' not in R['1_anotado']['pasos'] and R['1_anotado']['dom']==0 and R['1_anotado']['monto']==1500000,R   # el año (2026) se revisa en el caso 7

    # 2 · el 15 de noviembre de 2027, con el monto de 2026 guardado: el paso VUELVE (con v7.50 no salía)
    await recargar(pg,'2027-11-15T10:00:00-06:00')
    R['2_nov_2027']=await pg.evaluate(estado)
    assert 'agui' in R['2_nov_2027']['pasos'] and R['2_nov_2027']['dom']==1 and R['2_nov_2027']['monto']==1500000,R

    # 3 · (v7.114, spec 6bn.3) tocar el paso con el monto de 2026 en 2027 abre «Cambiar» con el campo VACÍO y no cuenta el monto viejo como de este año:
    #     el año queda en 2026 hasta guardar; con «Atrás» nada cambia y el paso sigue en Hoy; solo guardar un monto (aunque sea el mismo) lo cierra
    await tocar_paso(pg)
    R['3_hoja']=await pg.evaluate("({tab:tab,abierta:sheetOpen(),foco:document.activeElement&&document.activeElement.id,campo:document.getElementById('sAgui')?document.getElementById('sAgui').value:null,monto:S.aguinaldo,year:S.aguiYear})")
    assert R['3_hoja']['tab']=='today' and R['3_hoja']['abierta'] and R['3_hoja']['campo']=='' and R['3_hoja']['monto']==1500000 and R['3_hoja']['year']==2026,R
    await a_hoy(pg)                                                                           # «Atrás» sin guardar: nada cambia
    R['3_atras']=await pg.evaluate(estado)
    assert 'agui' in R['3_atras']['pasos'] and R['3_atras']['dom']==1 and R['3_atras']['monto']==1500000 and R['3_atras']['year']==2026,R
    await tocar_paso(pg)
    await pg.focus('#sAgui'); await pg.press('#sAgui','Tab'); await pg.wait_for_timeout(300)   # solo entrar y salir del campo vacío: tampoco cuenta
    R['3_tab_vacio']=await pg.evaluate(estado)
    assert R['3_tab_vacio']['monto']==1500000 and R['3_tab_vacio']['year']==2026,R
    await escribir(pg,'1500000')                                                             # escribir el mismo monto y guardar: sí cuenta como de 2027
    await a_hoy(pg)
    R['3_mismo_monto']=await pg.evaluate(estado)
    assert 'agui' not in R['3_mismo_monto']['pasos'] and R['3_mismo_monto']['dom']==0 and R['3_mismo_monto']['monto']==1500000 and R['3_mismo_monto']['year']==2027,R
    await recargar(pg,'2027-12-20T10:00:00-06:00')
    R['3_dic20_2027']=await pg.evaluate(pasos); assert 'agui' not in R['3_dic20_2027'],R

    # 4 · si se anota otro monto desde Tu plata (sin pasar por el paso), también se va
    await pg.evaluate("S.aguiYear=2027;save()"); await recargar(pg,'2028-11-10T10:00:00-06:00')
    R['4_nov_2028']=await pg.evaluate(pasos); assert 'agui' in R['4_nov_2028'],R
    await pg.click('.tabs [data-tab=savings]'); await pg.wait_for_timeout(400)
    assert await pg.evaluate("!document.getElementById('agui')&&!document.getElementById('sAgui')"),'Tu plata ya no trae el aguinaldo'
    await pg.click('#payOrder [data-f=sSal]'); await pg.wait_for_timeout(500); await escribir(pg,'1600000'); await a_hoy(pg)
    R['4_otro_monto']=await pg.evaluate(estado)
    assert 'agui' not in R['4_otro_monto']['pasos'] and R['4_otro_monto']['monto']==1600000 and R['4_otro_monto']['year']==2028,R

    # 5 · la ventana sigue igual: fuera del 1 de noviembre al 20 de diciembre no sale aunque falte el del año
    await recargar(pg,'2029-10-31T10:00:00-06:00'); R['5_oct31_2029']=await pg.evaluate(pasos); assert 'agui' not in R['5_oct31_2029'],R
    await recargar(pg,'2029-12-21T10:00:00-06:00'); R['5_dic21_2029']=await pg.evaluate(pasos); assert 'agui' not in R['5_dic21_2029'],R
    await recargar(pg,'2029-11-01T10:00:00-06:00'); R['5_nov1_2029']=await pg.evaluate(pasos); assert 'agui' in R['5_nov1_2029'],R
    await recargar(pg,'2029-12-01T10:00:00-06:00'); R['5_dic1_2029']=await pg.evaluate(pasos); assert 'agui' in R['5_dic1_2029'],R

    # 6 · datos de antes de v7.51 (monto sin año): cuentan como de este año, no lo vuelve a pedir este año; al siguiente sí
    await pg.evaluate("delete S.aguiYear;save()"); await recargar(pg,'2026-11-20T10:00:00-06:00')
    R['6_viejo_2026']=await pg.evaluate(estado)
    assert 'agui' not in R['6_viejo_2026']['pasos'] and R['6_viejo_2026']['year']==2026,R
    await recargar(pg,'2027-11-20T10:00:00-06:00')
    R['6_viejo_2027']=await pg.evaluate(pasos); assert 'agui' in R['6_viejo_2027'],R

    # 7 · el año viaja con el plan compartido y lo compartido se sigue aceptando
    R['7_shared']=await pg.evaluate("({tiene:'aguiYear' in shared(),year:shared().aguiYear,ok:okShared(shared()),okFile:okFile(Object.assign({},shared(),{lang:'es'}))})")
    assert R['7_shared']['tiene'] and R['7_shared']['year']==2026 and R['1_anotado']['year']==2026 and R['7_shared']['ok'] and R['7_shared']['okFile'],R
    R['errors']=list(errs); assert not errs,errs
    await ctx.close()

    # 8 · bienvenida nueva (nada guardado) a 320 px de noche en noviembre: no se guarda nada ni se marca el año
    ctx,pg,errs=await nueva('2026-11-15T10:00:00-06:00',320,True)
    R['8_bienvenida']=await pg.evaluate("({year:S.aguiYear===undefined?null:S.aguiYear,onb:S.onboarded,guardado:!!localStorage.getItem(KEY)})")
    assert R['8_bienvenida']=={'year':None,'onb':False,'guardado':False},R
    R['8_errors']=list(errs); assert not errs,errs
    await ctx.close(); await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))

asyncio.run(main())
