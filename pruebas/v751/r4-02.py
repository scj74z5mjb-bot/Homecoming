import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R4-02 (docs/investigacion/2026-09-30/revision-codigo/R4.md): «Sacar a los otros teléfonos» borraba la bóveda vieja sin traer
# antes lo último que el otro teléfono ya había respaldado. Un pago que B subió y A no había bajado se perdía para siempre en la clave nueva.
# Ahora, antes del DELETE, A trae la bóveda vieja y la junta (fusión de tres vías); lo que B nunca subió sí se queda en B (spec 6j).
# Levanta servidor/local.mjs con node en un puerto al azar; tres teléfonos (contextos) por caso; reloj fijo; usa assert. SOLO=caso corre uno.
import asyncio,json,subprocess,random,time
from playwright.async_api import async_playwright
RAIZ=_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..'))
PUERTO=random.randint(20000,59999); API=f'http://127.0.0.1:{PUERTO}'
RELOJ='2026-09-30T10:00:00-06:00'
SOLO=_os.environ.get('SOLO')
IGNORAR=('Failed to load resource','ERR_INTERNET_DISCONNECTED','ERR_FAILED')
LISTO="S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,progress2:1,money:1,pro:1};save(true)"
FZ=r"""window.FZ={wait:ms=>new Promise(r=>setTimeout(r,ms)),
 clean(){try{if(askOpen())answer(false);}catch(e){}try{closeSheet(true);}catch(e){}},
 async sync(){while(syncBusy)await FZ.wait(10);await syncNow();while(syncBusy)await FZ.wait(10);return{msg:syncMsg,on:!!SY,ver:SY&&SY.ver};},
 async pay(id,amt){FZ.clean();shPay(id);$('pTotal').value=amt;$('pInt').value=0;if($('pIns'))$('pIns').value=0;payConfirm(id);await FZ.wait(290);FZ.clean();return S.debts.find(d=>d.id===id).balance;},
 bal(id){return S.debts.find(d=>d.id===id).balance;},
 state(){return JSON.stringify(shared());},
 async vault(r){const K=await syncKeys(r);return (await syncReq('GET','/v/'+K.vid,null,K.tok)).s;}};"""
BAL="FZ.bal('%s')"

async def main():
  R={}; errs=[]
  srv=subprocess.Popen(['node',_os.path.join(RAIZ,'servidor','local.mjs'),str(PUERTO)],stdout=subprocess.PIPE,text=True); srv.stdout.readline()
  try:
   async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def tel(seed):
      ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='es-CR',timezone_id='America/Costa_Rica')
      prng="(()=>{let s=%d>>>0;Math.random=function(){s=(s+0x6D2B79F5)|0;let t=Math.imul(s^(s>>>15),1|s);t=(t+Math.imul(t^(t>>>7),61|t))^t;return((t^(t>>>14))>>>0)/4294967296;};})();"%seed
      await ctx.add_init_script(f"window.HC_RESPALDO=true;window.HC_API='{API}';"+prng+FZ)  # v7.62 · U1: respaldo encendido
      pg=await ctx.new_page(); await pg.clock.install(time=RELOJ)
      pg.on('pageerror',lambda e:errs.append('pageerror: '+str(e)))
      pg.on('console',lambda m:errs.append(m.text) if m.type=='error' and not any(x in m.text for x in IGNORAR) else None)
      await pg.goto(APP); await pg.wait_for_timeout(300)
      await pg.evaluate("syncSoon=function(){}")   # la prueba decide cuándo se sincroniza
      return ctx,pg
    async def hasta(pg,cond,ms=15000):
      t0=time.time()
      while time.time()-t0<ms/1000:
        if await pg.evaluate(cond): return True
        await pg.wait_for_timeout(100)
      return False
    async def unir(pg,key):
      await pg.evaluate("FZ.clean();shSyncJoin()"); await pg.fill('#syIn',key); await pg.click('[data-action=sync-join-go]')
      assert await hasta(pg,"!!SY&&!sheetOpen()"),'no se conectó'
      await pg.evaluate(LISTO+";FZ.clean();syncSoon=function(){}")
    async def par(seed):
      """A con datos de ejemplo y respaldo encendido; B conectado con la clave por la hoja real."""
      ca,A=await tel(seed*10+1)
      await A.evaluate("S=sample();S.onboarded=true;"+LISTO+";render()")
      key=await A.evaluate("(async()=>{SY={r:b32(rnd(20)),ver:null,base:null};syncSave();await FZ.sync();return SY.r})()")
      cb,B=await tel(seed*10+2)
      await unir(B,key)
      return key,A,B
    async def rotar(pg):
      """El camino real: Ajustes → «Tu respaldo ›» → «Sacar a los otros teléfonos» → confirmar → «Ya la guardé» → últimos 4 → «Confirmar».
      Unión con el prototipo (spec 6l F5, Ajustes B): el respaldo vive en su hoja, detrás de la fila-puerta «Tu respaldo ›»."""
      await pg.evaluate("FZ.clean();tab='debts';render();shSettings()"); await pg.wait_for_timeout(200)
      await pg.click('#view [data-action=sync-sheet]'); await pg.wait_for_timeout(200)
      await pg.click('[data-action=sync-rot]'); await pg.wait_for_timeout(150); await pg.click('#confirmYes'); await pg.wait_for_timeout(200)
      k2=await pg.evaluate("syncPend.r")
      await pg.click('[data-action=sync-saved]'); await pg.wait_for_timeout(200)
      await pg.fill('#syConf',k2[-4:]); await pg.click('[data-action=sync-confirm]')
      fin=await hasta(pg,"!syncBusy&&!sheetOpen()&&!!SY&&SY.ver!=null")
      return k2,fin
    async def cierre(r,A,B,C,key,k2,fin):
      """Lo que se revisa en todos los casos: la hoja cerró con «Listo», la bóveda vieja ya no está, la nueva sí, B queda fuera y C ve lo mismo que A."""
      r['termino']=fin
      r['toast_listo']='Listo: tu respaldo está activado.' in await A.evaluate("$('toast').textContent")
      r['clave_nueva']=await A.evaluate(f"!!SY&&SY.r==='{k2}'&&SY.ver===1")
      r['boveda_vieja_borrada']=await C.evaluate(f"FZ.vault('{key}')")==404
      r['boveda_nueva_existe']=await C.evaluate(f"FZ.vault('{k2}')")==200
      rB=await B.evaluate("FZ.sync()")
      r['B_queda_fuera']=(not rB['on']) and 'ya no está conectado' in await B.evaluate("$('toast').textContent")
      await unir(C,k2)
      r['C_ve_lo_mismo_que_A']=await C.evaluate("FZ.state()")==await A.evaluate("FZ.state()")
    def quiero(k): return not SOLO or SOLO==k

    # r1 · el pago que B ya respaldó no se pierde: A no sincronizó y toca «Sacar a los otros teléfonos» (falla con v7.50: 620.000 y 5 pagos)
    if quiero('r1'):
      key,A,B=await par(1); cc,C=await tel(13)
      n0=await A.evaluate("S.payments.length")
      await B.evaluate("FZ.pay('d1',30000)"); rb=await B.evaluate("FZ.sync()")
      k2,fin=await rotar(A)
      r={'B_respaldo':rb['msg']=='' and rb['on'],'A_saldo_d1':await A.evaluate(BAL%'d1'),'A_pagos':await A.evaluate("S.payments.length"),'pagos_antes':n0}
      r['A_tiene_el_pago_de_B']=await A.evaluate("S.payments.some(p=>p.debt==='d1'&&p.total===30000)")
      r['pantalla_al_dia']=await A.evaluate("(setScr&&setClose(),tab==='debts'&&$('view').textContent.includes(money(590000))&&!$('view').textContent.includes(money(620000)))")   # spec 6l T4d: al terminar se queda en Ajustes (pantalla); «‹ Atrás» vuelve a Deudas, al día
      await cierre(r,A,B,C,key,k2,fin)
      r['C_saldo_d1']=await C.evaluate(BAL%'d1'); r['C_pagos']=await C.evaluate("S.payments.length")
      R['r1']=r
      assert r['A_saldo_d1']==590000 and r['A_pagos']==n0+1 and r['C_saldo_d1']==590000 and r['C_pagos']==n0+1,r
      assert all(v is not False for v in r.values()),r
      for c in list(b.contexts): await c.close()

    # r2 · con un cambio propio sin subir: A pagó d2 sin internet y B respaldó un pago a d1; al rotar quedan los dos (fusión con la versión común)
    if quiero('r2'):
      key,A,B=await par(2); cc,C=await tel(23)
      n0=await A.evaluate("S.payments.length")
      await B.evaluate("FZ.pay('d1',30000)"); await B.evaluate("FZ.sync()")
      await A.evaluate("FZ.pay('d2',20000)")
      k2,fin=await rotar(A)
      r={'A_saldo_d1':await A.evaluate(BAL%'d1'),'A_saldo_d2':await A.evaluate(BAL%'d2'),'A_pagos':await A.evaluate("S.payments.length"),'pagos_antes':n0}
      r['los_dos_pagos']=await A.evaluate("S.payments.some(p=>p.debt==='d1'&&p.total===30000)&&S.payments.some(p=>p.debt==='d2'&&p.total===20000)")
      await cierre(r,A,B,C,key,k2,fin)
      r['C_saldos']=[await C.evaluate(BAL%'d1'),await C.evaluate(BAL%'d2')]
      R['r2']=r
      assert r['A_saldo_d1']==590000 and r['A_saldo_d2']==6380000 and r['A_pagos']==n0+2 and r['C_saldos']==[590000,6380000],r
      assert all(v is not False for v in r.values()),r
      for c in list(b.contexts): await c.close()

    # r3 · control de la regla: lo que B anotó pero nunca subió se queda en B (spec 6j: «lo que ya tienen se queda en esos teléfonos»)
    if quiero('r3'):
      key,A,B=await par(3); cc,C=await tel(33)
      n0=await A.evaluate("S.payments.length")
      await B.evaluate("FZ.pay('d1',30000)")   # sin sincronizar
      k2,fin=await rotar(A)
      r={'A_saldo_d1':await A.evaluate(BAL%'d1'),'A_pagos':await A.evaluate("S.payments.length"),'pagos_antes':n0}
      await cierre(r,A,B,C,key,k2,fin)
      r['B_conserva_su_pago']=await B.evaluate("FZ.bal('d1')===590000&&S.payments.length===%d"%(n0+1))
      R['r3']=r
      assert r['A_saldo_d1']==620000 and r['A_pagos']==n0,r
      assert all(v is not False for v in r.values()),r
      for c in list(b.contexts): await c.close()

    # r4 · control: sin cambios en ningún lado, rotar deja el plan idéntico
    if quiero('r4'):
      key,A,B=await par(4); cc,C=await tel(43)
      antes=await A.evaluate("FZ.state()")
      k2,fin=await rotar(A)
      r={'plan_igual':await A.evaluate("FZ.state()")==antes}
      await cierre(r,A,B,C,key,k2,fin)
      R['r4']=r
      assert all(v is not False for v in r.values()),r
      for c in list(b.contexts): await c.close()

    R['errores_consola']=errs
    assert not errs,errs
    await b.close()
  finally:
    srv.kill()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
