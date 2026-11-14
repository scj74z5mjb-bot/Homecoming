import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · V750-2: un teléfono con salario 0 (lo dejaban v7.17–v7.24 al vaciar el salario en Ajustes o con «1.250.000»;
# ninguna versión lo migra y v7.49 lo abre bien) se puede restaurar desde su archivo y conectar con un código.
# v7.50 lo rechazaba en okShared («Ese archivo no es un respaldo…», «Ese código no existe o ya venció…»).
# Las horas en 0 y el salario negativo se siguen rechazando. Falla con v7.50. Usa assert, reloj fijo, imprime JSON (también si falla).
# Levanta servidor/local.mjs con node en un puerto al azar (PORT=… lo fija). SOLO=restaurar|conectar|rango corre uno.
import asyncio,json,random,socket,subprocess,tempfile
from playwright.async_api import async_playwright
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes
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
TIPS="S.tips={today:1,debts:1,savings:1,progress:1,money:1}"
SOLO=_os.environ.get('SOLO')
def quiero(k): return not SOLO or SOLO==k

async def main(R):
  srv=subprocess.Popen(['node',_os.path.join(RAIZ,'servidor','local.mjs'),str(PORT)],stdout=subprocess.PIPE,text=True)
  srv.stdout.readline()
  try:
   async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    errs=[]; http=[]   # «Failed to load resource» es el navegador avisando de un 4xx del servidor (como en synctest); cada 4xx queda en http_4xx para leerlo
    async def tel():
      ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='es-CR',timezone_id='America/Costa_Rica',accept_downloads=True)
      await ctx.add_init_script(f"window.HC_RESPALDO=true;window.HC_API='{API}'")  # v7.62 · U1: respaldo encendido
      pg=await ctx.new_page(); await pg.clock.install(time=RELOJ)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' and 'Failed to load resource' not in m.text else None)
      pg.on('response',lambda r:http.append(f"{r.request.method} {r.url.replace(API+'/api/sync','')[:3]}… {r.status}") if r.status>=400 else None)
      await pg.goto(APP); await pg.wait_for_timeout(400); return ctx,pg
    async def w(pg,ms=300): await pg.wait_for_timeout(ms)
    async def ajustes(pg,puerta=None):
      await pg.evaluate("closeSheet(true);shSettings()"); await w(pg)
      # unión con el prototipo (spec 6l F5, Ajustes B): el respaldo está detrás de «Tu respaldo ›» y los archivos, de «Más ›»
      if puerta: await pg.click(f'#view [data-action={puerta}]'); await w(pg)   # spec 6l T4d: las filas de Ajustes van en la pantalla
    async def bienvenida(pg):
      await pg.evaluate("onbData.debt=900000;onbData.pay=50000;onbData.sal=700000;onbStep=6;render()")   # v7.66 · spec 6o.3 b: la revelación es el paso 6 (el 5 es la pregunta de horas)
      await pg.evaluate(V8_ENTRAR); await w(pg,150); await pg.click('#tourSkip'); await w(pg)
    async def restaurar(pg,f):
      await ajustes(pg); await pg.set_input_files('#restoreFile',f); await w(pg,500)
      pregunta=await pg.evaluate("document.getElementById('confirm').classList.contains('open')")
      if pregunta: await pg.click('#confirmYes'); await w(pg,500)
      return {'pregunta':pregunta,'aviso':await pg.inner_text('#toast')}
    shared="JSON.stringify(shared())"
    raros=lambda txt:[x for x in RAROS if x in txt]

    # 0 · el teléfono A trae salario 0 de v7.20 y se actualiza: la app abre normal (las horas dicen «—»)
    ca,A=await tel()
    await A.evaluate(f"S=sample();S.onboarded=true;S.toured=true;S.name='Ana';{TIPS};S.salary=0;save()")
    await A.reload(); await w(A,500)
    R['0_abre']={'onb':await A.evaluate("onb()"),'salario':await A.evaluate("S.salary"),'raros':raros(await A.inner_text('#view'))}
    assert R['0_abre']=={'onb':False,'salario':0,'raros':[]},R['0_abre']

    # 1 · su respaldo (Ajustes → Descargar respaldo) se restaura en otro teléfono
    if quiero('restaurar'):
      await ajustes(A,'more')
      async with A.expect_download() as dl: await A.click('[data-action=backup]')
      f=tempfile.NamedTemporaryFile('w',suffix='.json',delete=False); f.close(); await (await dl.value).save_as(f.name)
      R['1_archivo_salario']=json.load(open(f.name))['salary']
      assert R['1_archivo_salario']==0,R['1_archivo_salario']
      cb,B=await tel(); await bienvenida(B)
      r=await restaurar(B,f.name); _os.unlink(f.name)
      r['salario']=await B.evaluate("S.salary"); r['mismo_plan']=(await B.evaluate(shared))==(await A.evaluate(shared))
      r['raros']=[]
      for tb in ('today','debts','savings','progress'):   # las 4 pestañas con la hora en 0: nada de NaN ni Infinity
        await B.evaluate(f"closeSheet(true);tab='{tb}';render()"); await w(B); r['raros']+=[tb+':'+x for x in raros(await B.inner_text('#view'))]
      R['1_restaurar']=r
      assert r['pregunta'] and r['aviso']=='Respaldo restaurado.' and r['salario']==0 and r['mismo_plan'] and not r['raros'],r
      await cb.close()

    if quiero('conectar'):
      # 2 · A activa el respaldo y da un código; C entra por la bienvenida con «Ya uso Homecoming en otro teléfono»
      await ajustes(A,'sync-sheet'); await A.click('[data-action=sync-on]'); await w(A); key=await A.inner_text('#syncKey')
      await A.click('[data-action=sync-saved]'); await w(A); await A.fill('#syConf',key[-4:]); await A.click('[data-action=sync-confirm]'); await w(A,1500)
      R['2_A_activado']=await A.evaluate("!!SY"); assert R['2_A_activado']
      await ajustes(A,'sync-sheet'); await A.click('[data-action=sync-pair]'); await w(A,2500); code=await A.inner_text('#syncCode')
      cc,C=await tel()
      await C.click('.linkbtn[data-action=sync-join]'); await w(C); await C.fill('#syIn',code); await C.click('[data-action=sync-join-go]'); await w(C,3500)
      r={'conectado':await C.evaluate("!onb()&&!!SY"),'error':await C.evaluate("($('syErr')||{}).textContent||''"),'salario':await C.evaluate("S.salary"),
         'mismo_plan':(await C.evaluate(shared))==(await A.evaluate(shared))}
      R['2_conectar']=r
      assert r['conectado'] and r['error']=='' and r['salario']==0 and r['mismo_plan'],r

      # 3 · ya conectados: un pago en A llega a C y un gasto del año de C llega a A (syncNow no rechaza el salario 0)
      await A.evaluate("closeSheet(true);clearTimeout(syncT)"); await C.evaluate("closeSheet(true);clearTimeout(syncT)")
      await A.evaluate("shPay('d1',0)"); await w(A); await A.fill('#pTotal','50000'); await A.click('[data-action=pay-confirm]'); await w(A,700)
      await C.evaluate("S.yearly.push({id:'yc',name:'Útiles',amount:60000,month:2});save(true)")
      for pg in (A,C,A): await pg.evaluate("syncNow()"); await w(pg,1500)
      sa,sc=json.loads(await A.evaluate(shared)),json.loads(await C.evaluate(shared))
      await ajustes(A,'sync-sheet'); estA=await A.inner_text('#syncSt'); await ajustes(C,'sync-sheet'); estC=await C.inner_text('#syncSt')
      r={'iguales':sa==sc,'pago_llega':len(sc['payments'])==len(sa['payments']) and sa['payments'][-1]['total']==50000,
         'gasto_llega':any(y['id']=='yc' for y in sa['yearly']),'salario':[sa['salary'],sc['salary']],'estado':[estA,estC]}
      R['3_ya_conectados']=r
      assert r['iguales'] and r['pago_llega'] and r['gasto_llega'] and r['salario']==[0,0] and all(e=='Respaldado hace un momento.' for e in r['estado']),r
      await cc.close()

    if quiero('rango'):
      # 4 · el rango sigue: horas en 0 y salario negativo no entran; salario 0 o sin salario sí
      base=await A.evaluate("JSON.stringify(S)")
      rg={}
      for k,js in (('salario_0',"d.salary=0"),('salario_null',"d.salary=null"),('salario_negativo',"d.salary=-1"),('horas_0',"d.hours=0")):
        rg[k]=await A.evaluate("(()=>{const d=JSON.parse(JSON.stringify(S));"+js+";return [okShared(d),okFile(d)];})()")
      R['4_rango']=rg
      assert rg=={'salario_0':[True,True],'salario_null':[True,True],'salario_negativo':[False,False],'horas_0':[False,False]},rg
      d=await A.evaluate("(()=>{const d=JSON.parse(JSON.stringify(S));d.hours=0;return d;})()")
      f=tempfile.NamedTemporaryFile('w',suffix='.json',delete=False); json.dump(d,f); f.close()
      r=await restaurar(A,f.name); _os.unlink(f.name); r['igual']=(await A.evaluate("JSON.stringify(S)"))==base
      R['4_horas_0_archivo']=r
      assert not r['pregunta'] and r['aviso']=='Ese archivo no es un respaldo de Homecoming.' and r['igual'],r
    await ca.close()

    R['http_4xx']=http
    R['errores_consola']=errs
    assert not errs,errs
    await b.close()
  finally: srv.kill()

R={}
try: asyncio.run(main(R))
finally: print(json.dumps(R,ensure_ascii=False,indent=1))
