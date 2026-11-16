import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.42 · arreglos del respaldo cifrado (spec 6j) que salieron de la revisión con agentes (usa assert).
# Fase 2: Armá tu plan junta lo que llegó mientras estaba abierto, las hojas guardan solo lo que cambiaste, y una sincronización
# no borra lo que estás escribiendo en Armá tu plan, y lo borrado en un teléfono no vuelve con el saldo viejo.
# Cada caso falló con v7.41 y tiene que pasar ahora: la cuenta cuadra con red mala, un 404 que no es de la bóveda no desconecta,
# al unirse no se suben logros propios, un logro deshecho no vuelve, rotar la clave con un respaldo en camino no lo apaga,
# y el service worker baja la app una sola vez y nunca guarda un error encima de ella.
# Levanta servidor/local.mjs (bóveda) y un servidor estático de app/ (service worker); cada caso con teléfonos y servidor nuevos.
import asyncio,json,subprocess,random,threading,hashlib,http.server,socketserver,time
from playwright.async_api import async_playwright
RAIZ=_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..'))
PUERTO=8840
ERRS=[]   # errores de consola de todos los teléfonos

# ayudas dentro de cada teléfono: sincronizar esperando, pagar y el ahorro por las hojas reales
FZ=r"""window.FZ={wait:ms=>new Promise(r=>setTimeout(r,ms)),
 clean(){try{if(askOpen())answer(false);}catch(e){}try{closeSheet(true);}catch(e){}},
 async sync(){while(syncBusy)await FZ.wait(10);await syncNow();while(syncBusy)await FZ.wait(10);return{msg:syncMsg,on:!!SY,ver:SY&&SY.ver};},
 async pay(id,amt){FZ.clean();shPay(id);$('pTotal').value=amt;$('pInt').value=0;if($('pIns'))$('pIns').value=0;payConfirm(id);await FZ.wait(290);FZ.clean();return S.debts.find(d=>d.id===id).balance;},
 async fund(v){FZ.clean();shFund('add');$('fAmt').value=v;FZ.click('[data-action=fund-save]');FZ.clean();return S.fund.balance;},
 click(sel){const b=document.querySelector(sel);if(!b)throw new Error('falta '+sel);b.click();},
 fake(action,data){const b=document.createElement('button');b.dataset.action=action;Object.assign(b.dataset,data||{});b.style.display='none';document.body.appendChild(b);b.click();b.remove();},
 async undo(){FZ.clean();FZ.fake('undo-pay');await FZ.wait(5);answer(true);await FZ.wait(20);FZ.clean();},
 async add(name,bal,apr,min,due){FZ.clean();shDebt('');$('dName').value=name;$('dBal').value=bal;$('dApr').value=apr;$('dMin').value=min;$('dDue').value=due;FZ.click('[data-action=debt-save]');FZ.clean();return S.debts[S.debts.length-1].id;},
 async ess(v){FZ.clean();shEss();$('eEss').value=v;FZ.click('[data-action=ess-save]');FZ.clean();return S.essentials;},
 state(){return JSON.stringify(shared());}};"""
LISTO="S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};save(true)"
NUEVO="onbData.debt=500000;onbData.pay=30000;onbData.sal=800000;onbData.name='';S.onboarded=false;onbFinish();"+LISTO+";FZ.clean();if(tourI>=0)endTour();render()"
IGNORAR=('Failed to load resource','ERR_INTERNET_DISCONNECTED','ERR_FAILED')

class Tel:
  """Un teléfono: contexto separado y fallas de red a pedido (cortar el PUT, un 404 falso, respuestas lentas)."""
  def __init__(s,ctx,pg,errs): s.ctx,s.pg,s.errs=ctx,pg,errs; s.f={'put_abort':False,'put_lost':False,'force404':0,'body404':None,'hold':0}
  async def ev(s,js): return await s.pg.evaluate(js)
  async def sync(s): return await s.pg.evaluate('FZ.sync()')

async def tel(b,api,seed):
  ctx=await b.new_context(viewport={'width':390,'height':844},locale='es-CR',timezone_id='America/Costa_Rica')
  # Math.random con semilla: ids repetibles y distintos en cada teléfono
  prng="(()=>{let s=%d>>>0;Math.random=function(){s=(s+0x6D2B79F5)|0;let t=Math.imul(s^(s>>>15),1|s);t=(t+Math.imul(t^(t>>>7),61|t))^t;return((t^(t>>>14))>>>0)/4294967296;};})();"%seed
  await ctx.add_init_script(f"window.HC_RESPALDO=true;window.HC_API='{api}';Object.defineProperty(window,'__v8DobleClic',{{get:()=>false,set:()=>{{}},configurable:true}});"+prng+FZ)  # v7.62 · U1: respaldo encendido. v8 (6v8.19): seguro del doble clic apagado; syn06 guarda seguido más rápido que una persona; el seguro lo prueban v8/dobleclic.cjs y v8/pagomedias.cjs
  pg=await ctx.new_page(); errs=ERRS
  pg.on('pageerror',lambda e:errs.append('pageerror: '+str(e)))
  pg.on('console',lambda m:errs.append(m.text) if m.type=='error' and not any(x in m.text for x in IGNORAR) else None)
  T=Tel(ctx,pg,errs)
  async def h(route,req):
    f=T.f
    if '/v/' in req.url:
      if req.method=='GET' and f['force404']>0:
        f['force404']-=1
        if f['body404']: await route.fulfill(status=404,content_type='application/json',body=f['body404'])
        else: await route.fulfill(status=404,content_type='text/html',body='<h1>Page not found</h1>')
        return
      if req.method=='PUT' and f['put_abort']: await route.abort(); return
      if req.method=='PUT' and f['put_lost']: await route.fetch(); await route.abort(); return
      if f['hold'] and req.method in ('GET','PUT'):
        r=await route.fetch(); await asyncio.sleep(f['hold']/1000); await route.fulfill(response=r); return
    await route.continue_()
  await ctx.route(api+'/**',h)
  await pg.goto(APP); await pg.wait_for_timeout(250)
  await pg.evaluate("syncSoon=function(){}")   # la prueba decide cuándo se sincroniza
  return T

async def activar(T,estado="S=sample();S.onboarded=true;"+LISTO+";render()"):
  if estado: await T.ev(estado)
  return await T.ev("(async()=>{SY={r:b32(rnd(20)),ver:null,base:null};syncSave();await FZ.sync();return SY.r})()")

async def unir(T,key):
  await T.ev("FZ.clean();shSyncJoin()"); await T.pg.fill('#syIn',key)
  await T.ev("(async()=>{let fin=false;syncJoin().then(()=>fin=true);while(!fin){if(askOpen())answer(true);await FZ.wait(20);}})()")   # la pregunta puede tardar en salir
  await T.ev(LISTO+";FZ.clean();syncSoon=function(){}")
  return await T.ev("!!SY")

async def par(b,api,seed=1):
  A=await tel(b,api,seed*10+1); key=await activar(A)
  B=await tel(b,api,seed*10+2); assert await unir(B,key)
  return key,A,B

BAL="S.debts.find(d=>d.id==='%s').balance"

async def put_cortado(b,api):
  """syn-01: A y B pagan la misma deuda; B sincroniza; el PUT de A se corta después del GET; A reintenta. Lo mismo con el ahorro."""
  key,A,B=await par(b,api)
  await A.ev("FZ.pay('d1',40000)"); await B.ev("FZ.pay('d1',30000)"); await B.sync()
  A.f['put_abort']=True; r1=await A.sync(); A.f['put_abort']=False
  await A.sync(); await B.sync()
  sa,sb=await A.ev(BAL%'d1'),await B.ev(BAL%'d1')
  f0=await A.ev("S.fund.balance")
  await A.ev("FZ.fund(100000)"); await B.ev("FZ.fund(70000)"); await B.sync()
  A.f['put_abort']=True; await A.sync(); A.f['put_abort']=False; await A.sync(); await B.sync()
  fa,fb=await A.ev("S.fund.balance"),await B.ev("S.fund.balance")
  return {'put_cortado_da_error':r1['msg']=='err' and r1['on'],'saldo_A':sa,'saldo_B':sb,'saldo_cuadra':sa==sb==620000-70000,
          'ahorro_cuadra':fa==fb==f0+170000,'mismo_plan':await A.ev("FZ.state()")==await B.ev("FZ.state()")}

async def un_404(b,api):
  """syn-11: un 404 que no es de la bóveda no desconecta; un «no existe» suelto se confirma con otro GET; si la bóveda se borró de verdad, sí."""
  key,A,B=await par(b,api)
  A.f['force404']=1; r=await A.sync()
  html=r['on'] and await A.ev("!!localStorage.getItem(KEY+'.sync')")
  A.f['force404']=1; A.f['body404']='{"error":"no"}'; r2=await A.sync(); A.f['body404']=None
  suelto=r2['on'] and r2['msg']==''
  await B.ev("(async()=>{const K=await syncKeys(SY.r);await syncReq('DELETE','/v/'+K.vid,null,K.tok)})()")
  r3=await A.sync()
  borrada=(not r3['on']) and 'ya no está conectado' in await A.ev("$('toast').textContent")
  return {'html_404_sigue_conectado':html,'no_existe_suelto_se_confirma':suelto,'borrada_de_verdad_desconecta':borrada}

async def unirse_sin_logros_propios(b,api):
  """syn-07: B tiene logros y consejos cerrados propios; se une al plan de A (sin logros); no los sube."""
  A=await tel(b,api,11); await A.ev(NUEVO); await A.pg.wait_for_timeout(200)
  key=await activar(A,None)
  a0=await A.ev("JSON.stringify(S.earned||null)")
  B=await tel(b,api,12)
  await B.ev("S=sample();S.onboarded=true;S.dismissed={yearly:true};"+LISTO+";render()"); await B.pg.wait_for_timeout(200)
  propios=await B.ev("(S.earned||[]).length")
  assert await unir(B,key)
  b1=await B.ev("JSON.stringify([S.earned||null,S.dismissed||null])")
  await B.sync(); await A.sync()
  return {'B_tenia_logros':propios>0,'B_queda_como_el_plan':b1=='[%s,null]'%a0,
          'A_no_recibe_logros_de_B':await A.ev("JSON.stringify(S.earned||null)")==a0,'A_no_recibe_consejos_de_B':await A.ev("S.dismissed===undefined")}

async def logro_deshecho(b,api):
  """syn-08: A paga (gana «Primer pago»), sincronizan; A deshace sin internet mientras B gana otro logro; al juntarse, el deshecho no vuelve."""
  A=await tel(b,api,21); await A.ev(NUEVO); await A.pg.wait_for_timeout(200)
  key=await activar(A,None)
  B=await tel(b,api,22); assert await unir(B,key)
  did=await A.ev("S.debts[0].id")
  await A.ev(f"FZ.pay('{did}',30000)"); await A.ev("render()")
  gano=await A.ev("S.earned.includes('pay1')")
  await A.sync(); await B.sync(); await B.ev("render()"); await B.sync(); await A.sync()
  await A.ctx.set_offline(True)
  await A.ev("FZ.undo()"); await A.ev("render()")
  deshecho=await A.ev("!S.earned.includes('pay1')&&S.payments.length===0")
  await B.ev("FZ.ess(400000)"); await B.ev("render()"); await B.sync()
  otro=await B.ev("S.earned.includes('ess')")
  await A.ctx.set_offline(False); await A.pg.wait_for_timeout(30); await A.sync(); await B.sync()
  fin=json.loads(await A.ev("FZ.state()"))
  return {'gano_primer_pago':gano,'deshacer_lo_quita':deshecho,'B_gano_otro':otro,
          'no_vuelve':'pay1' not in fin.get('earned',[]) and len(fin['payments'])==0,'se_queda_el_de_B':'ess' in fin.get('earned',[]),
          'mismo_plan':await A.ev("FZ.state()")==await B.ev("FZ.state()")}

async def rotar_en_camino(b,api,cambio):
  """syn-10: con un respaldo en camino (red lenta), confirmar la clave nueva no apaga el respaldo."""
  key,A,B=await par(b,api,3 if cambio else 4)
  if cambio: await A.ev("S.salary=1600000;save(true)")
  A.f['hold']=600
  t1=asyncio.ensure_future(A.ev("syncNow()")); await asyncio.sleep(0.3)
  nueva=await A.ev("(()=>{syncPend={r:b32(rnd(20)),old:SY.r};shSyncConf();$('syConf').value=syncPend.r.slice(-4);return syncPend.r})()")
  t2=asyncio.ensure_future(A.ev("syncConfirm()"))
  await t1; await t2; A.f['hold']=0
  sig=await A.sync()
  guardada=await A.ev(f"(async()=>{{const K=await syncKeys('{nueva}');return (await syncReq('GET','/v/'+K.vid,null,K.tok)).s}})()")
  rB=await B.sync()
  return {'sigue_encendido':sig['on'] and sig['msg']=='','clave_nueva_en_el_telefono':await A.ev(f"!!SY&&SY.r==='{nueva}'"),
          'boveda_nueva_existe':guardada==200,'toast_listo':'Listo: tu respaldo está activado.' in await A.ev("$('toast').textContent"),
          'el_otro_queda_fuera':not rB['on'],'lleva_el_salario':(await A.ev("S.salary"))==(1600000 if cambio else 1450000)}

async def arma_tu_plan(b,api):
  """syn-05: A abre Armá tu plan y le cambia el nombre a una deuda; B paga, agrega una deuda y sube el pago al mes; A termina el plan."""
  key,A,B=await par(b,api,7)
  await A.ev("wizOpen()")
  await A.ev("wiz.debts.find(d=>d.id==='d2').name='Préstamo (Ana)';wiz.method='avalanche'")
  await B.ev("FZ.pay('d1',30000)"); nueva=await B.ev("FZ.add('Nueva de B',300000,20,15000,10)")
  await B.ev("S.budget=S.budget+10000;save(true)"); pres=await B.ev("S.budget")
  await B.sync(); await A.sync()
  await A.ev("wizFinish()"); await A.sync(); await B.sync(); await A.sync()
  st=json.loads(await B.ev("FZ.state()")); D={d['id']:d for d in st['debts']}
  return {'deuda_nueva_de_B_sigue':nueva in D,'pago_de_B_baja_el_saldo':D.get('d1',{}).get('balance')==620000-30000,
          'pago_de_B_en_el_historial':any(p['debt']=='d1' and p['total']==30000 for p in st['payments']),
          'nombre_de_A_se_aplica':D.get('d2',{}).get('name')=='Préstamo (Ana)','camino_de_A_se_aplica':st['method']=='avalanche',
          'pago_al_mes_de_B_se_queda':st['budget']==pres,'mismo_plan':await A.ev("FZ.state()")==await B.ev("FZ.state()")}

async def arma_tu_plan_quita(b,api):
  """syn-05 (control): quitar una deuda y cambiar el pago al mes dentro de Armá tu plan sigue funcionando con el respaldo encendido."""
  key,A,B=await par(b,api,8)
  await A.ev("wizOpen();wiz.debts=wiz.debts.filter(d=>d.id!=='d3');wiz.budget=wiz.budget+50000")
  quiero=await A.ev("wiz.budget")
  await A.ev("wizFinish()"); await A.sync(); await B.sync()
  st=json.loads(await B.ev("FZ.state()"))
  return {'deuda_quitada':not any(d['id']=='d3' for d in st['debts']),'pago_al_mes_nuevo':st['budget']==quiero,'plan_hecho':st['planDone'] is True}

async def hojas_abiertas(b,api):
  """syn-06: A abre una hoja (deuda, Ajustes, gasto del año) y cambia un solo campo; mientras, llega lo de B; A guarda."""
  key,A,B=await par(b,api,9)
  R={}
  await A.ev("FZ.clean();shDebt('d1')")
  await B.ev("FZ.pay('d1',30000)"); await B.sync(); await A.sync()
  await A.ev("$('dName').value='Tarjeta BAC (Ana)';FZ.click('[data-action=debt-save]');FZ.clean()")
  await A.sync(); await B.sync()
  d1=json.loads(await B.ev("JSON.stringify(S.debts.find(d=>d.id==='d1'))"))
  R['deuda_saldo_de_B_se_queda']=d1['balance']==620000-30000; R['deuda_nombre_de_A']=d1['name']=='Tarjeta BAC (Ana)'
  await A.ev("FZ.clean();shSettings('sEss')")   # 16a (6l Q): la hoja chica de lo básico
  await B.ev("S.salary=1600000;save(true)"); await B.sync(); await A.sync()
  await A.ev("$('sEss').value='700000';FZ.click('[data-action=set-save]');FZ.clean()")
  await A.sync(); await B.sync()
  R['ajustes_salario_de_B_se_queda']=await B.ev("S.salary===1600000"); R['ajustes_lo_basico_de_A']=await B.ev("S.essentials===700000")
  yid=await A.ev("S.yearly[0].id")
  await A.ev(f"FZ.clean();shYearly('{yid}')")
  await B.ev(f"S.yearly.find(y=>y.id==='{yid}').amount=99000;save(true)"); await B.sync(); await A.sync()
  await A.ev("$('yName').value='Marchamo (Ana)';FZ.click('[data-action=yearly-save]');FZ.clean()")
  await A.sync(); await B.sync()
  y=json.loads(await B.ev(f"JSON.stringify(S.yearly.find(y=>y.id==='{yid}'))"))
  R['gasto_monto_de_B_se_queda']=y['amount']==99000; R['gasto_nombre_de_A']=y['name']=='Marchamo (Ana)'
  # lo que sí cambiás se guarda (todos los campos de la deuda)
  await A.ev("FZ.clean();shDebt('d1');$('dBal').value='500000';$('dApr').value='30';$('dMin').value='40000';$('dDue').value='9';document.querySelector('#dType [data-v=loan]').click();$('dIns').value='5000';FZ.click('[data-action=debt-save]');FZ.clean()")
  R['deuda_todo_lo_cambiado']=await A.ev("(d=>d.balance===500000&&d.apr===30&&d.min===40000&&d.due===9&&d.type==='loan'&&d.ins===5000)(S.debts.find(d=>d.id==='d1'))")
  await A.ev("FZ.clean();shDebt('d1');document.querySelector('#dType [data-v=card]').click();FZ.click('[data-action=debt-save]');FZ.clean()")
  R['tarjeta_sin_poliza']=await A.ev("(d=>d.type==='card'&&d.ins===0)(S.debts.find(d=>d.id==='d1'))")
  await A.ev(f"FZ.clean();shYearly('{yid}');$('yMon').value='3';document.querySelector('#yRep [data-v=\"1\"]').click();FZ.click('[data-action=yearly-save]');FZ.clean()")
  R['gasto_mes_y_una_vez']=await A.ev(f"(y=>y.month===3&&y.once===true)(S.yearly.find(y=>y.id==='{yid}'))")
  return R

async def escribir_en_el_plan(b,api):
  """syn-13: A escribe una deuda en Armá tu plan; llega un cambio de B; lo escrito se queda y el cambio de B también."""
  key,A,B=await par(b,api,10)
  await A.ev("wizOpen();wizNext()")
  await A.ev("$('wName').value='Mi tarjeta nueva';$('wBal').value='123456'")
  await B.ev("S.salary=1600000;save(true)"); await B.sync(); await A.sync()
  quedo=await A.ev("!!$('wName')&&$('wName').value==='Mi tarjeta nueva'&&$('wBal').value==='123456'")
  llego=await A.ev("S.salary===1600000")
  await A.ev("wiz=null;render()")
  return {'lo_escrito_se_queda':quedo,'lo_de_B_llega':llego,'al_salir_se_ve':await A.ev("document.body.innerText.length>0")}

async def borrada_no_vuelve(b,api):
  """syn-09: B paga toda la d2 y la borra; A, sin internet, le cambia el nombre. Y: A borra la d3 mientras B deshace un pago de la d3."""
  key,A,B=await par(b,api,11)
  await A.ctx.set_offline(True)
  b0=await B.ev(BAL%'d2'); await B.ev(f"FZ.pay('d2',{int(b0)})"); await B.sync()
  await B.ev("(async()=>{FZ.clean();const p=debtRemove('d2');await FZ.wait(5);answer(true);await p;FZ.clean();})()"); await B.sync()
  await A.ev("FZ.clean();shDebt('d2');$('dName').value='Préstamo (renombrado)';FZ.click('[data-action=debt-save]');FZ.clean()")
  await A.ctx.set_offline(False); await A.pg.wait_for_timeout(30); await A.sync(); await B.sync()
  st=json.loads(await B.ev("FZ.state()"))
  R={'deuda_borrada_no_vuelve':not any(d['id']=='d2' for d in st['debts']),'pago_total_sigue_en_el_historial':any(p['debt']=='d2' and p['total']==int(b0) for p in st['payments'])}
  await B.ev("FZ.pay('d3',20000)"); await B.sync(); await A.sync()
  await A.ctx.set_offline(True)
  await A.ev("(async()=>{FZ.clean();const p=debtRemove('d3');await FZ.wait(5);answer(true);await p;FZ.clean();})()")
  await B.ev("FZ.undo()"); await B.sync()
  await A.ctx.set_offline(False); await A.pg.wait_for_timeout(30); await A.sync(); await B.sync()
  st=json.loads(await B.ev("FZ.state()"))
  R['pago_deshecho_no_revive']=not any(p['debt']=='d3' and p['total']==20000 for p in st['payments'])
  R['d3_quitada']=not any(d['id']=='d3' for d in st['debts'])
  R['mismo_plan']=await A.ev("FZ.state()")==await B.ev("FZ.state()")
  return R

VAULT="(async(r)=>{const K=await syncKeys(r);return (await syncReq('GET','/v/'+K.vid,null,K.tok)).s})"
async def rotar_carreras(b,api):
  """Regresiones de v7.42 halladas en la verificación: con un respaldo en camino, la clave nueva se guarda al tocar; «Apagar» después
  gana; pedir otra clave sin confirmarla no la activa."""
  R={}
  for modo in ('guardar','apagar','otra'):
    key,A,B=await par(b,api,{'guardar':12,'apagar':13,'otra':14}[modo])
    A.f['hold']=2500
    t1=asyncio.ensure_future(A.ev("syncNow()")); await asyncio.sleep(0.3)
    k2=await A.ev("(()=>{syncPend={r:b32(rnd(20)),old:SY.r};shSyncConf();$('syConf').value=syncPend.r.slice(-4);return syncPend.r})()")
    t2=asyncio.ensure_future(A.ev("syncConfirm()")); await asyncio.sleep(0.3)
    if modo=='guardar':
      R['clave_nueva_guardada_al_tocar']=await A.ev(f"(JSON.parse(localStorage.getItem(SYNC_KEY)||'null')||{{}}).r==='{k2}'")
    if modo=='apagar':
      await A.ev("(async()=>{closeSheet(true);FZ.fake('sync-stop');await FZ.wait(30);answer(true);await FZ.wait(30);})()")
    if modo=='otra':
      k3=await A.ev("(async()=>{closeSheet(true);FZ.fake('sync-rot');await FZ.wait(30);answer(true);await FZ.wait(60);return syncPend&&syncPend.r})()")
    await t1; await t2; A.f['hold']=0
    await A.ev("(async()=>{while(syncBusy)await FZ.wait(10)})()"); await A.pg.wait_for_timeout(300)
    if modo=='guardar':
      R['guardar_boveda_nueva']=await A.ev(VAULT+f"('{k2}')")==200
    if modo=='apagar':
      R['apagar_gana']=await A.ev("SY===null&&!localStorage.getItem(SYNC_KEY)")
      R['apagar_no_crea_boveda']=await A.ev(VAULT+f"('{k2}')")==404
    if modo=='otra':
      R['otra_se_queda_la_confirmada']=await A.ev(f"!!SY&&SY.r==='{k2}'")
      R['otra_sin_confirmar_no_existe']=bool(k3) and await A.ev(VAULT+f"('{k3}')")==404
      R['otra_confirmada_existe']=await A.ev(VAULT+f"('{k2}')")==200
    for c in list(b.contexts): await c.close()
  return R

async def control(b,api):
  """Control (ya funcionaba): cambiar algo mientras llega la respuesta, y dos teléfonos a la vez (409)."""
  key,A,B=await par(b,api,5)
  await B.ev("S.salary=1600000;save(true)"); await B.sync()
  A.f['hold']=300; t=asyncio.ensure_future(A.ev("syncNow()")); await asyncio.sleep(0.1)
  await A.ev("FZ.ess(650000)"); await t; A.f['hold']=0
  await A.sync(); await B.sync()
  uno=await A.ev("S.essentials===650000&&S.salary===1600000") and await B.ev("S.essentials===650000&&S.salary===1600000")
  await A.ev("FZ.pay('d1',10000)"); await B.ev("FZ.pay('d2',20000)")
  await asyncio.gather(A.sync(),B.sync()); await A.sync(); await B.sync()
  sa,sb=json.loads(await A.ev("FZ.state()")),json.loads(await B.ev("FZ.state()"))
  return {'cambio_en_medio_se_guarda':uno,'a_la_vez_se_juntan':sa==sb and len(sa['payments'])==7,
          'saldos':[d['balance'] for d in sa['debts'] if d['id'] in ('d1','d2')]==[610000,6380000]}

async def fusion(b,api):
  """merge3 por sí sola: listas simples (logros) con unión de tres vías, y lo que ya estaba bien."""
  A=await tel(b,api,61); await A.ev("S=sample();S.onboarded=true;"+LISTO+";render()")
  return await A.ev(r"""(()=>{const b={earned:['e1','e2']};const eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);return{
    quitado_de_un_lado_no_vuelve:eq(merge3(b,{earned:['e1']},{earned:['e1','e2','e3']}).earned,['e1','e3']),
    nuevo_de_los_dos_lados:eq(merge3(b,{earned:['e1','e2','e4']},{earned:['e1','e2','e5']}).earned.slice().sort(),['e1','e2','e4','e5']),
    quitado_de_los_dos:eq(merge3(b,{earned:['e1']},{earned:['e1']}).earned,['e1']),
    sin_base:eq(merge3({},{earned:['a']},{earned:['b']}).earned.slice().sort(),['a','b']),
    aplicar_quita_lo_que_falta:(()=>{const s0=S.earned,d0=S.dismissed;S.earned=['x'];S.dismissed={a:true};const o=shared();delete o.earned;delete o.dismissed;applyShared(o);const r=S.earned===undefined&&S.dismissed===undefined;S.earned=s0;S.dismissed=d0;return r;})()};})()""")

# ---------- service worker: servidor estático de app/ que cuenta pedidos y puede fallar ----------
class St: modo='ok'; log=[]; redir={}
class H(http.server.BaseHTTPRequestHandler):
  protocol_version='HTTP/1.1'
  def log_message(s,*a): pass
  def do_GET(s):
    ruta=s.path.split('?')[0]; modo=s.headers.get('Sec-Fetch-Mode','')
    if ruta in St.redir:
      s.send_response(301); s.send_header('Location',St.redir[ruta]); s.send_header('Content-Length','0'); s.end_headers(); St.log.append((ruta,301,modo)); return
    if ruta=='/guia': ruta='/guia.html'
    if St.modo=='503' and ruta in ('/','/index.html'):
      c=b'<!doctype html><title>Error</title><h1>Error 503</h1>'; s.send_response(503); s.send_header('Content-Type','text/html'); s.send_header('Content-Length',str(len(c))); s.end_headers(); s.wfile.write(c)
      St.log.append((ruta,503,modo)); return
    f=_os.path.join(RAIZ,'app',(ruta+('index.html' if ruta.endswith('/') else '')).lstrip('/'))
    if not _os.path.isfile(f):
      s.send_response(404); s.send_header('Content-Length','0'); s.end_headers(); St.log.append((ruta,404,modo)); return
    c=open(f,'rb').read(); ext=_os.path.splitext(f)[1]
    s.send_response(200); s.send_header('Content-Type',{'.html':'text/html; charset=utf-8','.js':'text/javascript','.png':'image/png','.webmanifest':'application/manifest+json'}.get(ext,'application/octet-stream'))
    s.send_header('Cache-Control','public, max-age=0, must-revalidate'); s.send_header('Content-Length',str(len(c))); s.end_headers(); s.wfile.write(c)
    St.log.append((ruta,200,modo))
class TS(socketserver.ThreadingMixIn,http.server.HTTPServer): daemon_threads=True; allow_reuse_address=True

async def service_worker(b,_api):
  srv=TS(('127.0.0.1',PUERTO+50),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
  U=f'http://127.0.0.1:{PUERTO+50}/'
  ESTADO="(()=>({app:!!document.getElementById('view')&&!document.title.startsWith('Error'),ctrl:!!(navigator.serviceWorker&&navigator.serviceWorker.controller)}))()"
  CACHE="""caches.keys().then(async ks=>{const o={};for(const k of ks){const c=await caches.open(k);const r=await c.match('./index.html');o[k]={idx:r?r.status:null,claves:(await c.keys()).map(q=>new URL(q.url).pathname)};}return o;})"""
  R={}
  try:
    ctx=await b.new_context(viewport={'width':390,'height':844}); pg=await ctx.new_page()
    await pg.goto(U); await pg.wait_for_function("navigator.serviceWorker&&navigator.serviceWorker.ready.then(()=>true)",timeout=60000)
    await pg.wait_for_timeout(2500)
    app=[x for x in St.log if x[0] in ('/','/index.html') and x[2]!='navigate']
    R['instala_baja_la_app_una_vez']=len(app)==1
    await pg.reload(); await pg.wait_for_timeout(2000)
    c1=await pg.evaluate(CACHE); k=[x for x in c1 if x.startswith('homecoming-')]
    R['cache_con_la_version']=(len(k)==1 and k[0].startswith('homecoming-v'))
    R['guarda_index_una_vez']=len(k)==1 and c1[k[0]]['idx']==200 and c1[k[0]]['claves'].count('/index.html')==1 and '/' not in c1[k[0]]['claves']
    R['con_service_worker']=(await pg.evaluate(ESTADO))['ctrl']
    St.modo='503'
    await pg.goto(U); await pg.wait_for_timeout(1500)
    R['error_503_muestra_la_app']=(await pg.evaluate(ESTADO))['app']
    c2=await pg.evaluate(CACHE)
    R['error_503_no_se_guarda']=all(v['idx']==200 for kk,v in c2.items() if kk.startswith('homecoming-'))
    srv.shutdown(); srv.server_close()
    try: await pg.goto(U)
    except Exception: pass
    await pg.wait_for_timeout(1200)
    R['sin_internet_abre_la_app']=(await pg.evaluate(ESTADO))['app']
    await ctx.close()
  finally:
    try: srv.shutdown()
    except Exception: pass
  return R

async def sw_redireccion(b,_api):
  """v7.43 · el service worker deja que el navegador siga una redirección (Pretty URLs de Netlify): la guía abre con internet y sin él."""
  St.redir={'/guia.html':'/guia'}; St.modo='ok'
  srv=TS(('127.0.0.1',PUERTO+51),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
  U=f'http://127.0.0.1:{PUERTO+51}/'; R={}
  try:
    ctx=await b.new_context(viewport={'width':390,'height':844}); pg=await ctx.new_page()
    await pg.goto(U); await pg.wait_for_function("navigator.serviceWorker&&navigator.serviceWorker.ready.then(()=>true)",timeout=60000)
    await pg.wait_for_timeout(2500); await pg.reload(); await pg.wait_for_timeout(1500)
    await pg.goto(U+'guia.html'); await pg.wait_for_timeout(1200)
    R['guia_con_internet']='guía' in (await pg.title())
    srv.shutdown(); srv.server_close()
    try: await pg.goto(U+'guia.html')
    except Exception: pass
    await pg.wait_for_timeout(1200)
    try: R['guia_sin_internet']='guía' in (await pg.title())
    except Exception: R['guia_sin_internet']=False
    await ctx.close()
  finally:
    St.redir={}
    try: srv.shutdown()
    except Exception: pass
  return R

CASOS=[('syn01_put_cortado',put_cortado),('syn11_un_404',un_404),('syn07_unirse',unirse_sin_logros_propios),('syn08_logro_deshecho',logro_deshecho),
       ('syn10_rotar_solo_get',lambda b,a:rotar_en_camino(b,a,False)),('syn10_rotar_con_put',lambda b,a:rotar_en_camino(b,a,True)),
       ('syn05_arma_tu_plan',arma_tu_plan),('syn05_quitar_en_el_plan',arma_tu_plan_quita),('syn06_hojas_abiertas',hojas_abiertas),('syn13_escribir_en_el_plan',escribir_en_el_plan),('syn09_borrada_no_vuelve',borrada_no_vuelve),('v743_rotar_carreras',rotar_carreras),
       ('control',control),('fusion',fusion),('sw_art04_art05',service_worker),('sw_redireccion',sw_redireccion)]

async def main():
  R={}; errs=[]
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    solo=[x for x in _os.environ.get('SOLO','').split(',') if x]   # SOLO=caso1,caso2 corre solo esos
    for i,(n,f) in enumerate(CASOS):
      if solo and n not in solo: continue
      port=PUERTO+i; srv=subprocess.Popen(['node',_os.path.join(RAIZ,'servidor','local.mjs'),str(port)],stdout=subprocess.PIPE,text=True); srv.stdout.readline()
      t0=time.time()
      try:
        R[n]=await asyncio.wait_for(f(b,f'http://127.0.0.1:{port}'),120)   # un caso colgado cuenta como falla
      except Exception as e:
        R[n]={'excepcion':repr(e)[:400]}
      finally:
        srv.kill()
      R[n]['segundos']=round(time.time()-t0,1)
      for c in list(b.contexts):
        await c.close()
    await b.close()
  R['errores']=ERRS
  print(json.dumps(R,ensure_ascii=False,indent=1))
  assert not ERRS, ERRS
  malos=[f'{n}.{k}' for n,v in R.items() if isinstance(v,dict) for k,x in v.items() if x is False or k=='excepcion']
  assert not malos, malos

asyncio.run(main())
