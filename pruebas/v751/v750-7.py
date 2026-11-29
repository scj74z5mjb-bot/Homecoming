import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · V750-7 (rc-06 de la verificación de v7.50, «a3 incompleto»): una clave que falta pasaba donde null no pasa.
# Un archivo o el otro teléfono con un pago sin `interest` o sin `ins`, una deuda sin `balance`, `min`, `apr` o `due`,
# un gasto del año sin `amount` o `month`, o el ahorro sin `balance` entraban y ponían «NaN h» y «NaN de 3 meses».
# Ahora no entran, con los mismos avisos que ya existen; los estados que hace la app siguen entrando.
# Integración v7.51: un monto en null (saldo, mínimo, tasa, gasto del año, ahorro) sigue entrando como en v7.45 y R1-02.
# Falla con v7.50. Usa assert, reloj fijo, imprime JSON (también si falla).
# Levanta servidor/local.mjs con node en un puerto al azar entre 20000 y 59999 (PORT=… lo fija) y lo apaga al final.
# SOLO=archivo|telefono|buenos corre uno.
import asyncio,json,random,socket,subprocess,tempfile
from playwright.async_api import async_playwright
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes
RAIZ=_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..'))
SOLO=_os.environ.get('SOLO')
def quiero(k): return not SOLO or SOLO==k
def libre():
  for _ in range(50):
    pt=random.randint(20000,59999); s=socket.socket()
    try: s.bind(('127.0.0.1',pt)); return pt
    except OSError: pass
    finally: s.close()
  raise SystemExit('sin puerto libre')
PORT=int(_os.environ.get('PORT') or libre()); API=f'http://127.0.0.1:{PORT}'
RELOJ='2026-09-30T10:00:00-06:00'
RAROS=('NaN','undefined','Infinity')
TIPS="S.tips={today:1,debts:1,savings:1,progress:1,money:1}"
PLAN=f"S=sample();S.onboarded=true;S.toured=true;S.name='Ana';{TIPS};save(true)"   # un plan de verdad (no de ejemplo: con ejemplo no se respalda igual)
# lo que falta (rc-06). Los cuatro primeros se ven como NaN en pantalla; los demás dañan el plan por dentro.
FALTAN={'pago_sin_interest':"delete d.payments[0].interest",'pago_sin_ins':"delete d.payments[0].ins",
        'deuda_sin_balance':"delete d.debts[0].balance",'ahorro_sin_balance':"delete d.fund.balance",
        'deuda_sin_min':"delete d.debts[0].min",'deuda_sin_apr':"delete d.debts[0].apr",'deuda_sin_due':"delete d.debts[0].due",
        'gasto_sin_amount':"delete d.yearly[0].amount",'gasto_sin_month':"delete d.yearly[0].month"}
# null en el día de la deuda o el mes del gasto no es un monto: no entra (el mes en null decía «Marchamo undefined»)
NULOS={'deuda_due_null':"d.debts[0].due=null",'gasto_month_null':"d.yearly[0].month=null"}
# un monto en null sí entra y cuenta como 0 (v7.45; R1-02 lo decidió igual para el ahorro): así guardaron 20 versiones
# viejas un monto de 309 dígitos (montos_grandes, con saldo, mínimo y tasa de la deuda en null). Sin NaN en pantalla.
MONTOS_NULL={'deuda_balance_null':"d.debts[0].balance=null",'deuda_min_null':"d.debts[0].min=null",'deuda_apr_null':"d.debts[0].apr=null",
             'gasto_amount_null':"d.yearly[0].amount=null",'ahorro_balance_null':"d.fund.balance=null"}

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
      pg.on('response',lambda r:http.append(f"{r.request.method} {r.url.replace(API+'/api/sync','')[:3]}… {r.status}") if r.status>=400 else None)   # el GET /v/ 404 al activar es esperado: pregunta si la bóveda existe
      await pg.goto(APP); await pg.wait_for_timeout(400); return ctx,pg
    async def w(pg,ms=300): await pg.wait_for_timeout(ms)
    async def ajustes(pg,puerta=None):
      await pg.evaluate("closeSheet(true);shSettings()"); await w(pg)
      # unión con el prototipo (spec 6l F5, Ajustes B): el respaldo está detrás de la fila-puerta «Tu respaldo ›»
      if puerta:   # v8 · spec 6v8.1 fila 24: la fila va en un grupo que entra cerrado; se abre tocando su rótulo, como una persona
        cab=await pg.evaluate("a=>{const b=document.querySelector('#view [data-action='+a+']'),c=b&&b.closest('.aj-cuerpo');return c&&c.hidden?'#'+c.id.replace('ajCuerpo-','ajCab-'):null}",puerta)
        if cab: await pg.click(cab); await w(pg,150)
        # v8 · spec 6v8.40 (fila 45): la fila vive en la pantalla de su grupo («Tus datos», «Ayuda»…), que se abre con la fila del grupo; sin la capa 67, en el grupo mismo
        pant=await pg.evaluate("a=>{const b=document.querySelector('#view .aj-grupo [data-action='+a+']'),g=b&&b.closest('.aj-grupo'),ir=g&&g.querySelector('.reac-ir');if(!ir)return false;ir.click();return true}",puerta)
        if pant: await w(pg,500); await pg.click(f'#sheet.open [data-action={puerta}]'); await w(pg)
        else: await pg.click(f'#view [data-action={puerta}]'); await w(pg)   # spec 6l T4d: las filas de Ajustes van en la pantalla
    async def raros(pg):
      out=[]
      for tb in ('today','debts','savings','progress'):
        await pg.evaluate(f"closeSheet(true);tab='{tb}';render()"); await w(pg,250)
        txt=await pg.inner_text('#view'); out+=[tb+': …'+txt[max(0,txt.find(x)-40):txt.find(x)+20].replace('\n',' ')+'…' for x in RAROS if x in txt]
      return out
    def roto(base,js): return "(()=>{const d=JSON.parse("+json.dumps(base)+");"+js+";return d;})()"
    async def restaurar(pg,d):
      f=tempfile.NamedTemporaryFile('w',suffix='.json',delete=False); json.dump(d,f); f.close()
      await ajustes(pg); await pg.set_input_files('#restoreFile',f.name); await w(pg,500)
      pregunta=await pg.evaluate("document.getElementById('confirm').classList.contains('open')")
      if pregunta: await pg.click('#confirmYes'); await w(pg,500)
      _os.unlink(f.name)
      return {'pregunta':pregunta,'aviso':await pg.inner_text('#toast')}
    async def activar(pg):   # Ajustes → Activar el respaldo → confirmar la clave → «Conectar otro teléfono» → código
      await ajustes(pg,'sync-sheet'); await pg.click('[data-action=sync-on]'); await w(pg); key=await pg.inner_text('#syncKey')
      await pg.click('[data-action=sync-saved]'); await w(pg); await pg.fill('#syConf',key[-4:]); await pg.click('[data-action=sync-confirm]'); await w(pg,1500)
      assert await pg.evaluate("!!SY"),'no se activó el respaldo'
    async def codigo(pg):
      await ajustes(pg,'sync-sheet'); await pg.click('[data-action=sync-pair]'); await w(pg,2500); return await pg.inner_text('#syncCode')
    async def unirse(pg,code):   # bienvenida → «Ya uso Homecoming en otro teléfono» → código
      await pg.click('.linkbtn[data-action=sync-join]'); await w(pg); await pg.fill('#syIn',code); await pg.click('[data-action=sync-join-go]'); await w(pg,3500)
      return {'conectado':await pg.evaluate("!onb()&&!!SY"),'error':await pg.evaluate("($('syErr')||{}).textContent||''")}

    # 1 · archivo: Ajustes → «Restaurar un respaldo» con cada clave que falta (y null en esos campos). No entra, sale el aviso de siempre y nada cambia.
    if quiero('archivo'):
      ca,A=await tel(); await A.evaluate(PLAN); await A.reload(); await w(A,500)
      base=await A.evaluate("JSON.stringify(S)"); malo=await A.evaluate("t('restore_bad')")
      R['1_raros_antes']=await raros(A); assert R['1_raros_antes']==[],R['1_raros_antes']
      r1={}
      for k,js in {**FALTAN,**NULOS}.items():
        await A.evaluate("b=>{closeSheet(true);S=JSON.parse(b);save(true);render()}",base); await w(A,200)
        d=await A.evaluate(roto(base,js))
        x={'revisa':await A.evaluate("d=>[okShared(d),okFile(d)]",d)}
        x.update(await restaurar(A,d))
        x['igual']=(await A.evaluate("JSON.stringify(S)"))==base; x['raros']=await raros(A)
        r1[k]=x
      R['1_archivo']=r1
      mal={k:x for k,x in r1.items() if not(x['revisa']==[False,False] and not x['pregunta'] and x['aviso']==malo and x['igual'] and not x['raros'])}
      R['1_archivo_entra']=sorted(mal)
      # control: el mismo archivo sin tocar (salvo el salario) sí se restaura, y el null en pagos sigue sin entrar (a3, v7.50)
      await A.evaluate("b=>{closeSheet(true);S=JSON.parse(b);save(true);render()}",base); await w(A,200)
      r=await restaurar(A,await A.evaluate(roto(base,"d.salary=2000000")))
      r['salario']=await A.evaluate("S.salary"); r['raros']=await raros(A); R['1_control_bueno']=r
      R['1_control_pago_null']=await A.evaluate("d=>[okShared(d),okFile(d)]",await A.evaluate(roto(base,"d.payments[0].interest=null")))
      assert not mal,mal
      assert r['pregunta'] and r['aviso']==await A.evaluate("t('restore_done')") and r['salario']==2000000 and not r['raros'],r
      assert R['1_control_pago_null']==[False,False],R['1_control_pago_null']
      rm={}
      for k,js in MONTOS_NULL.items():
        await A.evaluate("b=>{closeSheet(true);S=JSON.parse(b);save(true);render()}",base); await w(A,200)
        d=await A.evaluate(roto(base,js)); x={'revisa':await A.evaluate("d=>[okShared(d),okFile(d)]",d)}
        x.update(await restaurar(A,d)); x['raros']=await raros(A); rm[k]=x
      R['1_control_monto_null']=rm
      hecho=await A.evaluate("t('restore_done')")
      assert all(x['revisa']==[True,True] and x['pregunta'] and x['aviso']==hecho and not x['raros'] for x in rm.values()),rm
      await ca.close()

    # 2 · el otro teléfono: ya conectados, A manda un pago sin `ins` (y después una deuda sin `balance`); C no lo aplica y su plan queda igual.
    #     Después A da un código y D entra desde la bienvenida: no se conecta y sale el aviso de siempre.
    if quiero('telefono'):
      ca,A=await tel(); await A.evaluate(PLAN); await A.reload(); await w(A,500)
      await activar(A); code=await codigo(A)
      cc,C=await tel(); j=await unirse(C,code); R['2_conecta_bueno']=j
      assert j['conectado'] and j['error']=='',j
      for pg in (A,C): await pg.evaluate("closeSheet(true);clearTimeout(syncT)")
      r2={}
      for k,js in (('pago_sin_ins',"delete S.payments[0].ins"),('deuda_sin_balance',"delete S.debts[0].balance")):
        antes=await C.evaluate("JSON.stringify(shared())")
        await A.evaluate(js+";save(true)"); await A.evaluate("syncNow()"); await w(A,1500)
        await C.evaluate("syncNow()"); await w(C,1500)
        x={'C_igual':(await C.evaluate("JSON.stringify(shared())"))==antes,'C_estado':await C.evaluate("syncMsg"),'C_raros':await raros(C)}
        r2[k]=x
        await A.evaluate("clearTimeout(syncT)"); await C.evaluate("clearTimeout(syncT)")
      R['2_ya_conectados']=r2
      code=await codigo(A)
      cd,D=await tel(); j=await unirse(D,code); j['aviso_de_siempre']=j['error']==await D.evaluate("t('sy_err_code')"); j['raros']=await raros(D) if j['conectado'] else []
      R['2_conectar_con_datos_rotos']=j
      assert all(x['C_igual'] and x['C_estado']=='err' and not x['C_raros'] for x in r2.values()),r2
      assert not j['conectado'] and j['aviso_de_siempre'] and not j['raros'],j
      await ca.close(); await cc.close(); await cd.close()

    # 3 · lo que hace la app sigue entrando: los 6 ejemplos, la bienvenida, Armá tu plan, una deuda nueva sin día de pago,
    #     pagos de tarjeta y de préstamo con póliza, plata extra, entrar y sacar del ahorro, un gasto del año.
    if quiero('buenos'):
      ca,A=await tel(); ok="[okShared(shared()),okFile(JSON.parse(JSON.stringify(S)))]"
      bu=await A.evaluate("""()=>{const out={},keep=S;for(const k of DEMOS){S=demoData(k);out['demo_'+k]=[okShared(shared()),okFile(JSON.parse(JSON.stringify(S)))];}
        S=sample();out.sample=[okShared(shared()),okFile(JSON.parse(JSON.stringify(S)))];S=keep;return out;}""")
      await A.evaluate("onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;onbStep=6;render()")   # v7.66 · spec 6o.3 b: la revelación es el paso 6 (el 5 es la pregunta de horas)
      await A.evaluate(V8_ENTRAR); await w(A,150); await A.click('#tourSkip'); await w(A); await A.evaluate(TIPS+";save(true)")
      bu['bienvenida']=await A.evaluate(ok)
      await A.evaluate("wizOpen()"); await w(A,250); await A.click('[data-action=wiz-next]'); await w(A,250)
      await A.fill('#wName','Tarjeta BCR'); await A.fill('#wBal','850000'); await A.fill('#wApr','38'); await A.fill('#wMin','60000'); await A.select_option('#wDue','8')
      await A.click('[data-action=wiz-add]'); await w(A,250)
      for _ in range(10):
        acts=await A.evaluate("[...document.querySelectorAll('#view [data-action]')].map(e=>e.dataset.action)")
        if 'wiz-finish' in acts: await A.click('[data-action=wiz-finish]'); await w(A,500); break
        if 'wiz-choose' in acts:
          if await A.evaluate("!!document.querySelector('.wz-opt.sel')"): await A.click('.wz-opt.sel .wz-opt-t')
          elif await A.evaluate("!!document.querySelector('.wz-opt')"): await A.click('[data-action=wiz-pick]')
          # unión con el prototipo (Camino C, spec 6l F4): una deuda ya viene elegida; «Dale, por esa» la confirma
          await A.click('[data-action=wiz-choose]')
        elif 'wiz-next' in acts: await A.click('#view [data-action=wiz-next]')
        else: raise AssertionError(('Armá tu plan sin salida',acts))
        await w(A,250)
      bu['arma_tu_plan']=await A.evaluate(ok)
      await A.evaluate("closeSheet(true);shDebt('')"); await w(A)
      await A.fill('#dName','Préstamo del carro'); await A.click('#dType [data-v=loan]'); await A.fill('#dBal','4200000'); await A.fill('#dApr','14'); await A.fill('#dMin','95000'); await A.select_option('#dDue','')
      if await A.is_visible('#dIns'): await A.fill('#dIns','12000')
      await A.click('[data-action=debt-save]'); await w(A,400)
      # v7.116 · 6bu.19 (b1-3): con el día vacío la hoja de la deuda ya no guarda el día 1: sale wz_err_due en dErr, no se anota y la hoja
      # sigue abierta; con «1» (lo que guardaba la v7.115) se anota y lo de abajo sigue igual
      WZ_ERR_DUE={'es':'El día que toca pagar va del 1 al 31.','en':'The day the payment is due goes from 1 to 31.'}
      R['3_dia_vacio']=await A.evaluate("()=>{const e=document.getElementById('dErr');return [S.lang,e&&e.style.display!=='none'?e.textContent.trim():null,S.debts.some(d=>d.name==='Préstamo del carro'),sheetOpen()]}")
      assert R['3_dia_vacio'][0] in WZ_ERR_DUE and R['3_dia_vacio'][1:]==[WZ_ERR_DUE[R['3_dia_vacio'][0]],False,True],R['3_dia_vacio']
      await A.fill('#dDue','1'); await A.click('[data-action=debt-save]'); await w(A,400)
      bu['deuda_nueva']=await A.evaluate(ok)
      for nm,ins in (('Tarjeta BCR',None),('Préstamo del carro','12000')):
        did=await A.evaluate("n=>S.debts.find(d=>d.name===n).id",nm)
        await A.evaluate("i=>{closeSheet(true);shPay(i,0)}",did); await w(A)
        await A.fill('#pTotal','100000'); await A.evaluate("document.querySelectorAll('#sheet details').forEach(x=>x.open=true)"); await A.fill('#pInt','12345,67')
        if ins and await A.is_visible('#pIns'): await A.fill('#pIns',ins)
        await A.click('[data-action=pay-confirm]'); await w(A,700)
        if await A.locator('[data-action=pay-all][data-v="0"]').count(): await A.click('[data-action=pay-all][data-v="0"]'); await w(A,700)  # v7.70.2 · spec 6t.4 B: el pago a medias pregunta «¿Pagaste todo?»; «No, me falta pagar» es lo de antes
      await A.evaluate("closeSheet(true);shExtra()"); await w(A); await A.fill('#xAmt','25000'); await A.evaluate("()=>{const b=document.querySelector('#sheet.open #xFromSeg [data-v=otro]');if(b)b.click();}"); await A.click('[data-action=extra-confirm]'); await w(A,700)  # 6v8.78 (P210): «¿De dónde salió esta plata?» → «De otro lado», el pago extra de siempre (K175, 29 nov)
      bu['pagos_y_extra']=await A.evaluate(ok)
      for k,v in (('add','80000'),('use','15000')):
        await A.evaluate(f"closeSheet(true);shFund('{k}')"); await w(A); await A.fill('#fAmt',v); await A.click('[data-action=fund-save]'); await w(A,500)
      await A.evaluate("closeSheet(true);shYearly()"); await w(A); await A.fill('#yName','Marchamo'); await A.fill('#yAmt','210000'); await A.select_option('#yMon','12'); await A.click('[data-action=yearly-save]'); await w(A,400)
      bu['ahorro_y_gasto']=await A.evaluate(ok)
      R['3_hechos_en_la_app']=await A.evaluate("({pagos:S.payments.length,extra:S.payments.filter(p=>p.extra).length,ahorro:S.fund.balance,log:(S.fund.log||[]).length,gastos:S.yearly.length,deudas:S.debts.map(d=>[d.name,d.due])})")
      R['3_buenos']=bu
      assert R['3_hechos_en_la_app']['pagos']==3 and R['3_hechos_en_la_app']['extra']==1 and R['3_hechos_en_la_app']['log']==2 and R['3_hechos_en_la_app']['gastos']==1,R['3_hechos_en_la_app']
      assert all(v==[True,True] for v in bu.values()),bu
      await ca.close()

    R['http_4xx']=http
    R['errores_consola']=errs
    assert not errs,errs
    await b.close()
  finally: srv.kill()

R={}
try: asyncio.run(main(R))
finally: print(json.dumps(R,ensure_ascii=False,indent=1))
