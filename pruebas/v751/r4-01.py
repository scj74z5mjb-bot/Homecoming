import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R4-01 (docs/investigacion/2026-09-30/revision-codigo/R4.md): «Deshacer» del ahorro con la pregunta abierta.
# A agrega 100.000 al ahorro y los dos teléfonos sincronizan. A toca «Deshacer» y deja la pregunta abierta (se va a WhatsApp).
# Mientras, B agrega 70.000 y respalda. A vuelve (sincroniza: le llegan los 70.000) y confirma.
# Antes: se quitaba el último movimiento de la copia vieja y los 70.000 de B desaparecían de «Entradas y salidas» en los dos
# teléfonos (se disfrazaban de «Lo que ya tenías»). Ahora: se va solo el movimiento que se eligió; los 70.000 de B se quedan.
# También: si ese movimiento ya no está cuando se confirma, no se descuenta nada (no se resta dos veces).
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
 async fund(v){FZ.clean();shFund('add');$('fAmt').value=v;document.querySelector('[data-action=fund-save]').click();FZ.clean();return S.fund.balance;},
 log(){return S.fund.log.map(x=>x.amount);},
 yaTenias(){return S.fund.balance-S.fund.log.reduce((a,x)=>a+x.amount,0);},
 state(){return JSON.stringify(shared());}};"""
LISTO="S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,progress2:1,money:1,pro:1};save(true)"

class Tel:
  def __init__(s,ctx,pg): s.ctx,s.pg=ctx,pg
  async def ev(s,js,arg=None): return await s.pg.evaluate(js,arg)
  async def sync(s): return await s.pg.evaluate('FZ.sync()')
  async def foto(s): return await s.ev("({saldo:S.fund.balance,log:FZ.log(),ya_tenias:FZ.yaTenias()})")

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

async def deshacer(T):
  """Abre «Entradas y salidas» y toca el botón real «Deshacer»: la pregunta queda abierta. Devuelve lo que dice la pregunta."""
  await T.ev("FZ.clean();shFundLog()"); await T.pg.wait_for_timeout(200)
  await T.pg.click('[data-action=fund-undo]'); await T.pg.wait_for_timeout(100)
  assert await T.ev("askOpen()"),'la pregunta no se abrió'
  return await T.ev("$('confirmText').textContent")

async def main():
  R={}
  srv=subprocess.Popen(['node',_os.path.join(RAIZ,'servidor','local.mjs'),str(PUERTO)],stdout=subprocess.PIPE,text=True); srv.stdout.readline()
  try:
    async with async_playwright() as p:
      b=await p.chromium.launch(executable_path=CHROME)
      api=f'http://127.0.0.1:{PUERTO}'
      A,B=await par(b,api)
      f0=await A.foto(); R['inicio']=f0

      # 1 · A agrega 100.000 y los dos sincronizan
      await A.ev("FZ.fund(100000)"); await A.sync(); await B.sync()
      R['tras_100k']={'A':await A.foto(),'B':await B.foto()}
      assert R['tras_100k']['A']==R['tras_100k']['B'] and R['tras_100k']['A']['saldo']==f0['saldo']+100000 and R['tras_100k']['A']['log']==f0['log']+[100000],R['tras_100k']

      # 2 · A toca «Deshacer» y deja la pregunta abierta; B agrega 70.000 y respalda; A vuelve (sincroniza) y confirma
      pregunta=await deshacer(A)
      dice_100k=await A.ev("(t)=>t.includes(money(100000))",pregunta)
      await B.ev("FZ.fund(70000)"); await B.sync()
      await A.sync()   # volver a la app: visibilitychange sincroniza
      R['A_con_pregunta_abierta']={'pregunta_sigue':await A.ev("askOpen()"),'foto':await A.foto(),'pregunta_dice_100k':dice_100k}
      assert R['A_con_pregunta_abierta']['pregunta_sigue'] and len(R['A_con_pregunta_abierta']['foto']['log'])==6,R['A_con_pregunta_abierta']
      await A.ev("answer(true)"); await A.pg.wait_for_timeout(150)
      R['hoja_tras_confirmar_dice_70k']=await A.ev("$('sheet').classList.contains('open')&&$('sheet').textContent.includes(money(70000))")
      await A.sync(); await B.sync(); await A.sync()
      R['deshecho']={'A':await A.foto(),'B':await B.foto(),'mismo_plan':await A.ev("FZ.state()")==await B.ev("FZ.state()")}
      esperado={'saldo':f0['saldo']+70000,'log':f0['log']+[70000],'ya_tenias':f0['ya_tenias']}
      R['deshecho']['esperado']=esperado

      # 3 · control: sin nadie en medio, «Deshacer» sigue quitando el último movimiento
      await A.ev("FZ.fund(50000)"); await deshacer(A); await A.ev("answer(true)"); await A.pg.wait_for_timeout(150)
      R['control']=await A.foto()

      # 4 · el movimiento elegido ya no está al confirmar (B lo deshizo mientras la pregunta estaba abierta): no se descuenta nada
      await A.ev("FZ.clean()"); await A.sync(); await B.sync()
      await deshacer(A)   # A quiere deshacer los 70.000 de B
      await deshacer(B); await B.ev("answer(true)"); await B.pg.wait_for_timeout(150); await B.sync()
      await A.sync(); assert await A.ev("askOpen()"),'la pregunta de A se cerró'
      await A.ev("answer(true)"); await A.pg.wait_for_timeout(150)
      await A.sync(); await B.sync(); await A.sync()
      R['ya_no_estaba']={'A':await A.foto(),'B':await B.foto(),'mismo_plan':await A.ev("FZ.state()")==await B.ev("FZ.state()")}
      await A.ev("FZ.clean()"); await B.ev("FZ.clean()")
      await b.close()
  finally:
    srv.kill()
  R['errores']=ERRS
  print(json.dumps(R,ensure_ascii=False,indent=1))
  assert not ERRS,ERRS
  d=R['deshecho']
  for n in ('A','B'):
    assert d[n]['saldo']==esperado['saldo'],(n,'saldo',d[n],esperado)
    assert 70000 in d[n]['log'] and 100000 not in d[n]['log'],(n,'los 70.000 de B se perdieron o los 100.000 siguen',d[n])
    assert d[n]['log']==esperado['log'],(n,'log',d[n],esperado)
    assert abs(d[n]['ya_tenias']-esperado['ya_tenias'])<.005,(n,'lo que ya tenías cambió',d[n],esperado)
  assert d['mismo_plan'],d
  assert R['A_con_pregunta_abierta']['pregunta_dice_100k'],R['A_con_pregunta_abierta']
  assert R['hoja_tras_confirmar_dice_70k'],'la hoja de Entradas y salidas no muestra los 70.000 de B'
  assert R['control']['saldo']==esperado['saldo'] and R['control']['log']==esperado['log'],R['control']
  y=R['ya_no_estaba']
  for n in ('A','B'):
    assert y[n]['saldo']==f0['saldo'] and y[n]['log']==f0['log'],(n,'se descontó dos veces',y[n],f0)
  assert y['mismo_plan'],y

asyncio.run(main())
