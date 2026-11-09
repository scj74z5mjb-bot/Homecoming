import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · V750-8: datos viejos que la app misma guardó ya no traban el respaldo, la clave de rescate ni el archivo.
# - Un pago con el monto, los intereses o la póliza en null (JSON guarda Infinity como null; lo dejaba un monto de más de 300 dígitos
#   hasta v7.49: {total:1e+308, interest:null} o {total:null, interest:null}) se limpia a 0 al abrir y antes de revisar lo que llega.
# - El salario en 0 (lo dejaban versiones viejas al vaciarlo en Ajustes) entra otra vez, como en v7.49.
# v7.50 los rechazaba en okShared: el teléfono quedaba en «No se pudo respaldar», la clave decía «No encontramos datos con esa clave»
# y el archivo «Ese archivo no es un respaldo de Homecoming». Lo negativo, las horas en 0 y las monedas con dígitos se siguen rechazando.
# Falla con v7.50. Usa assert, reloj fijo, imprime JSON (también si falla). Levanta servidor/local.mjs con node en un puerto al azar
# entre 20000 y 59999 (PORT=… lo fija) y lo apaga al final. SOLO=abrir|archivo|clave|telefonos|rango corre uno.
import asyncio,json,random,socket,subprocess,tempfile
from playwright.async_api import async_playwright
RAIZ=_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..'))
def libre():
  for _ in range(50):
    pt=random.randint(20000,59999); s=socket.socket()
    try: s.bind(('127.0.0.1',pt)); return pt
    except OSError: pass
    finally: s.close()
  raise SystemExit('sin puerto libre')
PORT=int(_os.environ.get('PORT') or libre()); API=f'http://127.0.0.1:{PORT}'
RELOJ='2026-09-30T10:00:00-06:00'
RAROS=('NaN','undefined','Infinity','null')
LISTO="S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1}"
# los dos pagos que dejaban las versiones viejas (c6 de la verificación: v7.49 con 308 nueves; censo: v7.44 o antes con 320 nueves)
VIEJOS="[{id:'pv1',debt:'d3',date:'2026-09-02',total:1e308,interest:null,ins:0},{id:'pv2',debt:'d2',date:'2026-09-03',total:null,interest:null,ins:null}]"
LIMPIOS={'pv1':[1e308,0,0],'pv2':[0,0,0]}
AVISO_MAL='Ese archivo no es un respaldo de Homecoming.'
SOLO=_os.environ.get('SOLO')
def quiero(k): return not SOLO or SOLO==k
def pagos(sh): return {p['id']:[p.get('total'),p.get('interest'),p.get('ins')] for p in sh['payments'] if p['id'] in LIMPIOS}

async def main(R):
  srv=subprocess.Popen(['node',_os.path.join(RAIZ,'servidor','local.mjs'),str(PORT)],stdout=subprocess.PIPE,text=True)
  srv.stdout.readline()
  try:
   async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    errs=[]; http=[]   # «Failed to load resource» es el navegador avisando de un 4xx del servidor (como en synctest); cada 4xx queda en http_4xx
    async def tel():
      ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='es-CR',timezone_id='America/Costa_Rica')
      await ctx.add_init_script(f"window.HC_RESPALDO=true;window.HC_API='{API}'")  # v7.62 · U1: respaldo encendido
      pg=await ctx.new_page(); await pg.clock.install(time=RELOJ)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' and 'Failed to load resource' not in m.text else None)
      pg.on('response',lambda r:http.append(f"{r.request.method} {r.url.replace(API+'/api/sync','')[:3]}… {r.status}") if r.status>=400 else None)
      await pg.goto(APP); await pg.wait_for_timeout(400); return ctx,pg
    async def w(pg,ms=300): await pg.wait_for_timeout(ms)
    async def hasta(pg,js,ms=20000):
      for _ in range(ms//100):
        if await pg.evaluate(js): return True
        await asyncio.sleep(.1)
      return False
    async def ajustes(pg,puerta=None):
      await pg.evaluate("closeSheet(true);shSettings()"); await w(pg)
      # unión con el prototipo (spec 6l F5, Ajustes B): el respaldo está detrás de la fila-puerta «Tu respaldo ›»
      if puerta: await pg.click(f'#view [data-action={puerta}]'); await w(pg)   # spec 6l T4d: las filas de Ajustes van en la pantalla
    async def plan(pg,js):   # un teléfono con el plan de ejemplo ya armado (sin bienvenida ni recorrido) y lo que diga js
      await pg.evaluate(f"S=sample();S.onboarded=true;{LISTO};{js};save(true);render()"); await w(pg)
    async def ronda(pg):     # una vuelta de respaldo completa; devuelve syncMsg ('' bien, 'err' no se pudo)
      return await pg.evaluate("(async()=>{clearTimeout(syncT);while(syncBusy)await new Promise(r=>setTimeout(r,20));await syncNow();while(syncBusy)await new Promise(r=>setTimeout(r,20));return syncMsg;})()")
    async def activar(pg):   # Ajustes → Activar el respaldo → clave de rescate → confirmar los últimos 4
      await ajustes(pg,'sync-sheet'); await pg.click('[data-action=sync-on]'); await w(pg); key=await pg.inner_text('#syncKey')
      await pg.click('[data-action=sync-saved]'); await w(pg); await pg.fill('#syConf',key[-4:]); await pg.click('[data-action=sync-confirm]')
      assert await hasta(pg,"!!SY&&SY.ver!=null&&!syncBusy"),'no se activó el respaldo'
      await pg.evaluate("closeSheet(true)"); return key
    async def unir(pg,key):  # teléfono nuevo: bienvenida → «Ya uso Homecoming en otro teléfono» → clave de rescate
      await pg.click('.linkbtn[data-action=sync-join]'); await w(pg); await pg.fill('#syIn',key); await pg.click('[data-action=sync-join-go]')
      await hasta(pg,"!!SY||(($('syErr')||{}).textContent||'')!==''")
      await w(pg,300)
      return {'unido':await pg.evaluate("!onb()&&!!SY"),'error':await pg.evaluate("($('syErr')||{}).textContent||''")}
    async def restaurar(pg,d):
      f=tempfile.NamedTemporaryFile('w',suffix='.json',delete=False); json.dump(d,f); f.close()
      await ajustes(pg); await pg.set_input_files('#restoreFile',f.name); await w(pg,500)
      pregunta=await pg.evaluate("document.getElementById('confirm').classList.contains('open')")
      if pregunta: await pg.click('#confirmYes'); await w(pg,500)
      _os.unlink(f.name)
      return {'pregunta':pregunta,'aviso':await pg.inner_text('#toast')}
    async def sh(pg): return json.loads(await pg.evaluate("JSON.stringify(shared())"))
    async def pantallas(pg):  # lo que se ve: las 4 pestañas y la hoja de cada deuda con un pago viejo
      out={}
      for tb in ('today','debts','savings','progress'):
        await pg.evaluate(f"closeSheet(true);tab='{tb}';render()"); await w(pg,250); out[tb]=await pg.inner_text('#view')
      for d in ('d2','d3'):
        await pg.evaluate(f"closeSheet(true);shHist('{d}')"); await w(pg,350); out['hoja_'+d]=await pg.inner_text('#sheet')
      await pg.evaluate("closeSheet(true)"); return out
    raros=lambda txt:[x for x in RAROS if x in txt]

    # 1 · abrir: un teléfono que trae los pagos viejos guardados se actualiza; al abrir quedan en 0 y en pantalla se ve igual que antes
    if quiero('abrir'):
      ca,A=await tel(); await plan(A,f"S.payments.push(...{VIEJOS})")
      antes=await pantallas(A)
      await A.reload(); await w(A,500)
      despues=await pantallas(A)
      r={'guardado_viejo':json.loads(await A.evaluate("JSON.stringify(JSON.parse(localStorage.getItem(KEY)).payments.filter(p=>p.id[0]==='p'&&p.id[1]==='v'))")),
         'pagos_al_abrir':pagos(await sh(A)),'pantalla_igual':{k:antes[k]==despues[k] for k in antes},
         'raros':{k:raros(v) for k,v in despues.items() if raros(v)},'csv_con_null':'"null"' in await A.evaluate("csv()")}
      R['1_abrir']=r
      assert r['pagos_al_abrir']==LIMPIOS,r
      assert all(r['pantalla_igual'].values()),r   # sin cambio visible: ₡0 antes (null) y ₡0 después (0)
      assert not r['raros'] and not r['csv_con_null'],r
      await ca.close()

    # 2 · archivo: el respaldo de un teléfono con pagos viejos o salario 0 se restaura; los pagos quedan en 0
    if quiero('archivo'):
      ca,A=await tel(); await plan(A,"")
      d=await A.evaluate(f"(()=>{{const d=JSON.parse(JSON.stringify(S));d.payments.push(...{VIEJOS});return d;}})()")
      r=await restaurar(A,d); r['pagos']=pagos(await sh(A)); r['mismo_largo']=len((await sh(A))['payments'])==len(d['payments'])
      R['2_archivo_pagos']=r
      assert r['pregunta'] and r['aviso']=='Respaldo restaurado.' and r['pagos']==LIMPIOS and r['mismo_largo'],r
      d=await A.evaluate("(()=>{const d=JSON.parse(JSON.stringify(S));d.salary=0;return d;})()")
      r=await restaurar(A,d); r['salario']=await A.evaluate("S.salary"); r['raros']=[]
      for tb in ('today','debts','savings','progress'):
        await A.evaluate(f"closeSheet(true);tab='{tb}';render()"); await w(A,250); r['raros']+=[tb+':'+x for x in raros(await A.inner_text('#view'))]
      R['2_archivo_salario_0']=r
      assert r['pregunta'] and r['aviso']=='Respaldo restaurado.' and r['salario']==0 and not r['raros'],r
      await ca.close()

    # 3 · clave de rescate: lo que subió un teléfono con datos viejos se puede bajar en uno nuevo
    if quiero('clave'):
      ca,A=await tel(); await plan(A,""); key=await activar(A)
      await A.evaluate(f"S.payments.push(...{VIEJOS});save(true)")   # como un teléfono v7.49: su propio plan no se revisa y sube con null
      R['3_A_sube']=await ronda(A); assert R['3_A_sube']=='',R['3_A_sube']
      cd,D=await tel(); r=await unir(D,key)
      if r['unido']: r['pagos']=pagos(await sh(D))
      R['3_clave_pagos_viejos']=r
      assert r['unido'] and r['error']=='' and r['pagos']==LIMPIOS,r
      cf,F=await tel(); await plan(F,"S.salary=0"); key2=await activar(F)
      ce,E=await tel(); r=await unir(E,key2)
      if r['unido']: r['salario']=await E.evaluate("S.salary")
      R['3_clave_salario_0']=r
      assert r['unido'] and r['error']=='' and r['salario']==0,r
      for c in (ca,cd,cf,ce): await c.close()

    # 4 · dos teléfonos ya conectados: C (con datos de una versión vieja) sube pagos con null; A no se traba, deshace uno y siguen juntos
    if quiero('telefonos'):
      ca,A=await tel(); await plan(A,""); key=await activar(A)
      cc,C=await tel(); r=await unir(C,key); assert r['unido'],r
      await C.evaluate(f"S.payments.push(...{VIEJOS});save(true)")
      m=[await ronda(C),await ronda(A)]
      r={'vueltas':m,'A_recibe_limpio':pagos(await sh(A))}
      # A deshace el último pago (el viejo de ₡0) desde Progreso, como c6b de la verificación
      # v7.111 · spec 6cb: «Deshacer el último pago» va al final de la hoja «Historial de pagos», que abre la fila de Progreso; la misma confirmación
      await A.evaluate("closeSheet(true);tab='progress';render()"); await w(A,400)
      r['ultimo_de_A']=await A.evaluate("S.payments[S.payments.length-1].id")
      await A.click('#view [data-action=pays]'); await w(A)
      await A.click('#sheet.open [data-action=undo-pay]'); await w(A); await A.click('#confirmYes'); await w(A,500)
      # A anota un pago normal y C un gasto del año
      await A.evaluate("closeSheet(true);shPay('d1',0)"); await w(A); await A.fill('#pTotal','50000'); await A.click('[data-action=pay-confirm]'); await w(A,700)
      await C.evaluate("S.yearly.push({id:'yc',name:'Útiles',amount:60000,month:2});save(true)")
      for pg in (A,C,A,C): m.append(await ronda(pg))
      sa,sc=await sh(A),await sh(C)
      await ajustes(A,'sync-sheet'); estA=await A.inner_text('#syncSt'); await ajustes(C,'sync-sheet'); estC=await C.inner_text('#syncSt')
      r.update({'vueltas':m,'iguales':sa==sc,'pv2_borrado_en_los_dos':not any(p['id']=='pv2' for p in sa['payments']+sc['payments']),
        'pv1_limpio_en_los_dos':[pagos(sa).get('pv1'),pagos(sc).get('pv1')],'pago_de_A_llega':any(p['debt']=='d1' and p['total']==50000 for p in sc['payments']),
        'gasto_de_C_llega':any(y['id']=='yc' for y in sa['yearly']),'null_en_alguno':'null' in json.dumps(sa['payments']+sc['payments']),'estado':[estA,estC]})
      R['4_telefonos']=r
      assert all(x=='' for x in m),r
      assert r['A_recibe_limpio']==LIMPIOS and r['ultimo_de_A']=='pv2',r
      assert r['iguales'] and r['pv2_borrado_en_los_dos'] and r['pv1_limpio_en_los_dos']==[[1e308,0,0]]*2,r
      assert r['pago_de_A_llega'] and r['gasto_de_C_llega'] and not r['null_en_alguno'],r
      assert all(e=='Respaldado hace un momento.' for e in r['estado']),r
      await ca.close(); await cc.close()

    # 5 · el rango sigue: limpiar no deja entrar lo negativo, lo que no es número, las horas en 0 ni monedas con dígitos
    if quiero('rango'):
      ca,A=await tel(); await plan(A,"")
      base=await A.evaluate("JSON.stringify(S)")
      casos={'pagos_null':f"d.payments.push(...{VIEJOS})",'salario_0':"d.salary=0",'salario_null':"d.salary=null",
             'pago_negativo':"d.payments[0].total=-5",'interes_negativo':"d.payments[0].interest=-1",'interes_texto':"d.payments[0].interest='abc'",
             'poliza_texto':"d.payments[0].ins='0'",'salario_negativo':"d.salary=-1",'horas_0':"d.hours=0",'saldo_negativo':"d.debts[0].balance=-500000",'moneda_9':"d.cur='9'"}
      rg={}
      for k,js in casos.items():   # como lo usa la app: se limpia y después se revisa (syncNow, syncJoin, restoreFromFile)
        rg[k]=await A.evaluate("(()=>{const C=x=>typeof cleanPays==='function'?cleanPays(x):x,j=x=>JSON.parse(JSON.stringify(x));const d=j(S);"+js+";return [okShared(C(j(d))),okFile(C(j(d)))];})()")
      R['5_rango']=rg
      esperado={k:[True,True] for k in ('pagos_null','salario_0','salario_null')}
      esperado.update({k:[False,False] for k in casos if k not in esperado})
      assert rg==esperado,rg
      d=await A.evaluate("(()=>{const d=JSON.parse(JSON.stringify(S));d.payments[0].total=-5;return d;})()")
      r=await restaurar(A,d); r['igual']=(await A.evaluate("JSON.stringify(S)"))==base
      R['5_pago_negativo_archivo']=r
      assert not r['pregunta'] and r['aviso']==AVISO_MAL and r['igual'],r
      await ca.close()

    R['http_4xx']=http
    R['errores_consola']=errs
    assert not errs,errs
    await b.close()
  finally: srv.kill(); srv.wait()

R={}
try: asyncio.run(main(R))
finally: print(json.dumps(R,ensure_ascii=False,indent=1))
