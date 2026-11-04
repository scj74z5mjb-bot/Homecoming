import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R4-03 (docs/investigacion/2026-09-30/revision-codigo/R4.md; R8-04): A tiene abierta una hoja («Ya pagué», la deuda, un gasto
# del año) de algo que B ya quitó. A vuelve a la app (sincroniza) y toca guardar, o «Quitar» en la hoja de la deuda. Antes: un error
# de consola y la hoja quedaba abierta con el botón muerto. Ahora: la hoja se cierra, sin error y sin preguntar, y no se guarda nada
# (nada vuelve a los otros teléfonos).
# Dos teléfonos de verdad con servidor/local.mjs (node) en un puerto al azar, reloj fijo, usa assert e imprime JSON. Falla con v7.50.
import asyncio,json,subprocess,random
from playwright.async_api import async_playwright
RAIZ=_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..'))
PUERTO=random.randint(20000,59999)
RELOJ='2026-09-30T10:00:00-06:00'
ERRS=[]
IGNORAR=('Failed to load resource','ERR_INTERNET_DISCONNECTED','ERR_FAILED')
FZ=r"""window.FZ={wait:ms=>new Promise(r=>setTimeout(r,ms)),
 clean(){try{if(askOpen())answer(false);}catch(e){}try{closeSheet(true);}catch(e){}},
 async sync(){while(syncBusy)await FZ.wait(10);await syncNow();while(syncBusy)await FZ.wait(10);return{msg:syncMsg,on:!!SY,ver:SY&&SY.ver};},
 abierta(){return $('sheet').classList.contains('open');},
 state(){return JSON.stringify(shared());}};"""
LISTO="S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,progress2:1,money:1,pro:1};save(true)"

class Tel:
  def __init__(s,ctx,pg): s.ctx,s.pg=ctx,pg
  async def ev(s,js): return await s.pg.evaluate(js)
  async def sync(s): return await s.pg.evaluate('FZ.sync()')

async def tel(b,api,seed):
  ctx=await b.new_context(viewport={'width':390,'height':844},locale='es-CR',timezone_id='America/Costa_Rica')
  prng="(()=>{let s=%d>>>0;Math.random=function(){s=(s+0x6D2B79F5)|0;let t=Math.imul(s^(s>>>15),1|s);t=(t+Math.imul(t^(t>>>7),61|t))^t;return((t^(t>>>14))>>>0)/4294967296;};})();"%seed
  await ctx.add_init_script(f"window.HC_RESPALDO=true;window.HC_API='{api}';"+prng+FZ)  # v7.62 · U1: respaldo encendido
  pg=await ctx.new_page(); await pg.clock.install(time=RELOJ)
  pg.on('pageerror',lambda e:ERRS.append('pageerror: '+str(e)))
  pg.on('console',lambda m:ERRS.append(m.text) if m.type=='error' and not any(x in m.text for x in IGNORAR) else None)
  await pg.goto(APP); await pg.wait_for_timeout(250)
  await pg.evaluate("syncSoon=function(){}")   # la prueba decide cuándo se sincroniza
  return Tel(ctx,pg)

async def par(b,api):
  A=await tel(b,api,11); await A.ev("S=sample();S.onboarded=true;"+LISTO+";render()")
  key=await A.ev("(async()=>{SY={r:b32(rnd(20)),ver:null,base:null};syncSave();await FZ.sync();return SY.r})()")
  B=await tel(b,api,12); await B.ev("FZ.clean();shSyncJoin()"); await B.pg.fill('#syIn',key)
  await B.ev("(async()=>{let fin=false;syncJoin().then(()=>fin=true);while(!fin){if(askOpen())answer(true);await FZ.wait(20);}})()")
  await B.ev(LISTO+";FZ.clean();syncSoon=function(){}")
  assert await B.ev("!!SY") and await A.ev("FZ.state()")==await B.ev("FZ.state()"),'B no se unió'
  return A,B

async def quitar_deuda(B,id):
  await B.ev(f"void debtRemove('{id}')"); await B.pg.wait_for_timeout(50); await B.ev("answer(true)"); await B.pg.wait_for_timeout(100); await B.sync()

async def guardar(A,boton):
  """A vuelve a la app (sincroniza) y toca el botón de la hoja. Devuelve los errores nuevos y si la hoja quedó abierta."""
  await A.sync(); n0=len(ERRS)
  await A.pg.click(boton); await A.pg.wait_for_timeout(400)
  return {'errores':ERRS[n0:],'hoja_abierta':await A.ev("FZ.abierta()")}

async def main():
  R={}
  srv=subprocess.Popen(['node',_os.path.join(RAIZ,'servidor','local.mjs'),str(PUERTO)],stdout=subprocess.PIPE,text=True); srv.stdout.readline()
  try:
    async with async_playwright() as p:
      b=await p.chromium.launch(executable_path=CHROME)
      api=f'http://127.0.0.1:{PUERTO}'
      A,B=await par(b,api)
      pagos0=await A.ev("S.payments.length")

      # 1 · «Ya pagué» de d1 abierta en A con 40.000 escritos; B quita d1
      await A.ev("FZ.clean();shPay('d1',0)"); await A.pg.wait_for_timeout(300); await A.pg.fill('#pTotal','40000')
      await quitar_deuda(B,'d1')
      r=await guardar(A,'[data-action=pay-confirm]')
      r.update({'pagos':await A.ev("S.payments.length"),'d1_volvio':await A.ev("S.debts.some(d=>d.id==='d1')")})
      R['pago']=r

      # 2 · la hoja de la deuda d2 abierta en A con otro nombre; B quita d2
      await A.ev("FZ.clean();shDebt('d2')"); await A.pg.wait_for_timeout(300); await A.pg.fill('#dName','Popular nuevo')
      await quitar_deuda(B,'d2')
      r=await guardar(A,'[data-action=debt-save]')
      r.update({'d2_volvio':await A.ev("S.debts.some(d=>d.id==='d2'||d.name==='Popular nuevo')"),'deudas':await A.ev("S.debts.length")})
      R['deuda']=r

      # 3 · el gasto del año y1 abierto en A con otro nombre; B lo quita con el botón real de su hoja
      await A.ev("FZ.clean();shYearly('y1')"); await A.pg.wait_for_timeout(300); await A.pg.fill('#yName','Marchamo 2027')
      await B.ev("FZ.clean();shYearly('y1')"); await B.pg.wait_for_timeout(300); await B.pg.click('[data-action=yearly-remove]'); await B.pg.wait_for_timeout(200); await B.sync()
      r=await guardar(A,'[data-action=yearly-save]')
      r.update({'y1_volvio':await A.ev("S.yearly.some(y=>y.id==='y1'||y.name==='Marchamo 2027')"),'gastos':await A.ev("S.yearly.length")})
      R['gasto']=r

      # nada vuelve al otro teléfono
      await A.sync(); await B.sync()
      R['mismo_plan']=await A.ev("FZ.state()")==await B.ev("FZ.state()")
      R['B']={'deudas':await B.ev("S.debts.map(d=>d.id)"),'gastos':await B.ev("S.yearly.map(y=>y.id)"),'pagos':await B.ev("S.payments.length")}

      # control · con la deuda o el gasto vivos, guardar sigue guardando y cerrando
      await A.ev("FZ.clean();shPay('d3',0)"); await A.pg.wait_for_timeout(300); await A.pg.fill('#pTotal','40000'); await A.pg.evaluate("document.querySelectorAll('#sheet details').forEach(x=>x.open=true)"); await A.pg.fill('#pInt','0')   # v7.59 (U2): «Intereses incluidos» trae el interés del mes; aquí se quiere solo póliza y capital
      bal0=await A.ev("S.debts.find(d=>d.id==='d3').balance"); ins0=await A.ev("S.debts.find(d=>d.id==='d3').ins||0")   # d3 es préstamo: la hoja trae la póliza
      r=await guardar(A,'[data-action=pay-confirm]')
      r.update({'pagos':await A.ev("S.payments.length"),'baja':bal0-await A.ev("S.debts.find(d=>d.id==='d3').balance"),'poliza':ins0})
      R['control_pago']=r
      await A.ev("FZ.clean();shDebt('d3')"); await A.pg.wait_for_timeout(300); await A.pg.fill('#dName','Popular nuevo')
      r=await guardar(A,'[data-action=debt-save]'); r['nombre']=await A.ev("S.debts.find(d=>d.id==='d3').name"); R['control_deuda']=r
      await A.ev("FZ.clean();shYearly('y2')"); await A.pg.wait_for_timeout(300); await A.pg.fill('#yName','Marchamo 2027')
      r=await guardar(A,'[data-action=yearly-save]'); r['nombre']=await A.ev("S.yearly.find(y=>y.id==='y2').name"); R['control_gasto']=r

      # 4 · «Quitar» en la hoja de la deuda d3 abierta en A; B quita d3 antes (adversario, ronda 1)
      await A.sync(); await B.sync(); pagosQ=await A.ev("S.payments.length")
      await A.ev("FZ.clean();shDebt('d3')"); await A.pg.wait_for_timeout(300)
      await quitar_deuda(B,'d3')
      r=await guardar(A,'[data-action=debt-remove]')
      r.update({'pregunta':await A.ev("askOpen()"),'d3_volvio':await A.ev("S.debts.some(d=>d.id==='d3')"),'pagos':await A.ev("S.payments.length"),'pagos_antes':pagosQ})
      await A.ev("FZ.clean()"); await A.sync(); await B.sync()
      r['mismo_plan']=await A.ev("FZ.state()")==await B.ev("FZ.state()"); r['B_deudas']=await B.ev("S.debts.map(d=>d.id)")
      R['quitar']=r
      await b.close()
  finally:
    srv.kill()
  R['errores']=ERRS
  print(json.dumps(R,ensure_ascii=False,indent=1))
  assert not ERRS,ERRS
  for k in ('pago','deuda','gasto','quitar'):
    x=R[k]; assert x['errores']==[] and not x['hoja_abierta'],(k,x)
  assert R['pago']['pagos']==pagos0 and not R['pago']['d1_volvio'],R['pago']
  assert not R['deuda']['d2_volvio'] and R['deuda']['deudas']==1,R['deuda']
  assert not R['gasto']['y1_volvio'],R['gasto']
  assert R['mismo_plan'] and R['B']['deudas']==['d3'] and 'y1' not in R['B']['gastos'] and R['B']['pagos']==pagos0,R['B']
  c=R['control_pago']; assert not c['hoja_abierta'] and c['pagos']==pagos0+1 and c['baja']==40000-c['poliza'],c
  assert not R['control_deuda']['hoja_abierta'] and R['control_deuda']['nombre']=='Popular nuevo',R['control_deuda']
  assert not R['control_gasto']['hoja_abierta'] and R['control_gasto']['nombre']=='Marchamo 2027',R['control_gasto']
  q=R['quitar']; assert not q['pregunta'] and not q['d3_volvio'] and q['pagos']==q['pagos_antes'] and q['mismo_plan'] and q['B_deudas']==[],q

asyncio.run(main())
