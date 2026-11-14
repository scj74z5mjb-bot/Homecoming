import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · V750-5 (rc-03 de la verificación de v7.50, «a2 incompleto»).
# Un pago de 20 dígitos o más no se guarda (spec, nota v7.50 a2), tampoco si los intereses o la póliza
# también tienen 20 dígitos o más. Antes se guardaba {total:1e22, interest:1e22} con capital 0,
# regalaba pay1 y ontime1 y Hoy marcaba el mes como pagado. Un IBAN pegado solo en Total podía saldar la
# deuda entera. Falla con v7.50; pasa con el arreglo.
# SOLO=bienvenida | poliza | iban | control corre uno.
import asyncio,json
from playwright.async_api import async_playwright
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes
SOLO=_os.environ.get('SOLO')

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,H=844,clock='2026-09-30T10:00:00-06:00'):
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,locale='es-CR',timezone_id='America/Costa_Rica'); pg=await ctx.new_page(); errs=[]
      await pg.clock.install(time=clock)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400); return ctx,pg,errs
    async def bienvenida(pg):
      await pg.evaluate("onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;onbStep=6;render()")   # v7.66 · spec 6o.3 b: la revelación es el paso 6 (el 5 es la pregunta de horas)
      await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(150); await pg.click('#tourSkip'); await pg.wait_for_timeout(300)
    async def ejemplo(pg):
      await pg.evaluate("loadDemo('base');S.toured=true;save();render()"); await pg.wait_for_timeout(300)
    async def estado(pg,did):
      return await pg.evaluate("""did=>{const d=S.debts.find(x=>x.id===did);return {n:S.payments.length,bal:d.balance,
        earned:JSON.stringify((S.earned||[]).slice().sort()),pagos:JSON.stringify(S.payments.filter(p=>p.debt===did))}}""",did)
    async def pagar(pg,did,campos):
      # abre «Ya pagué» como el botón de la app (data-action=pay → shPay), llena los campos y toca Confirmar
      await pg.evaluate("did=>{closeSheet(true);shPay(did,0);document.querySelectorAll('#sheet details').forEach(x=>x.open=true)}",did); await pg.wait_for_timeout(300)   # v7.65 · 6n.10: intereses y fecha van en «Cambiar intereses o fecha»; se abre como lo haría la persona
      for k,v in campos.items(): await pg.fill('#'+k,v)
      await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(700)
      return await pg.evaluate("document.documentElement.scrollWidth<=innerWidth")
    def quiero(k): return not SOLO or SOLO==k
    allerr=[]

    # 1 · recién salido de la bienvenida: total e intereses de 22 dígitos (el repro del hallazgo), y de 20
    if quiero('bienvenida'):
      for W in (390,320):
        ctx,pg,errs=await nueva(W=W); await bienvenida(pg)
        did=await pg.evaluate("S.debts[0].id")
        antes=await estado(pg,did)
        casos={}
        for nombre,campos in (('22_y_22',{'pTotal':'9'*22,'pInt':'9'*22}),('20_y_20',{'pTotal':'9'*20,'pInt':'9'*20}),
                              ('22_y_21',{'pTotal':'9'*22,'pInt':'9'*21}),('iban_y_iban',{'pTotal':'CR05015202001026284066','pInt':'CR05015202001026284066'})):
          w=await pagar(pg,did,campos)
          casos[nombre]=dict(await estado(pg,did),ancho=w)
        await pg.evaluate("closeSheet(true);tab='today';render()"); await pg.wait_for_timeout(400)
        hoy=await pg.evaluate("document.getElementById('view').innerText")
        await pg.reload(); await pg.wait_for_timeout(500)
        recarga=await estado(pg,did)
        R[f'bienvenida_{W}']={'antes':antes,'casos':casos,'recargar':recarga,'hoy_dice_pagado':'pagado el' in hoy}
        for k,m in casos.items():
          assert m['n']==antes['n'] and m['bal']==antes['bal'] and m['earned']==antes['earned'] and m['ancho'],(W,k,m,antes)
        assert recarga==antes and 'pagado el' not in hoy,R[f'bienvenida_{W}']
        assert 'pay1' not in recarga['earned'] and 'ontime1' not in recarga['earned'],recarga
        allerr+=errs; await ctx.close()

    # 2 · préstamo con póliza: total y póliza (o intereses y póliza) de 20 dígitos o más tampoco se guardan
    if quiero('poliza'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      did=await pg.evaluate("S.debts.find(d=>d.type==='loan').id")
      antes=await estado(pg,did)
      casos={}
      for nombre,campos in (('total_22_poliza_22',{'pTotal':'9'*22,'pInt':'0','pIns':'9'*22}),
                            ('total_22_int_11_poliza_22',{'pTotal':'9'*22,'pInt':'9'*11,'pIns':'9'*22}),
                            ('total_25_int_25_poliza_0',{'pTotal':'9'*25,'pInt':'9'*25,'pIns':'0'})):
        w=await pagar(pg,did,campos)
        casos[nombre]=dict(await estado(pg,did),ancho=w)
      R['poliza']={'antes':antes,'casos':casos}
      for k,m in casos.items():
        assert m['n']==antes['n'] and m['bal']==antes['bal'] and m['earned']==antes['earned'] and m['ancho'],(k,m,antes)
      allerr+=errs; await ctx.close()

    # 3 · IBAN pegado solo en Total (spec a2: «o un IBAN pegado»). Sin «CR» empieza con 0 y vale 5e18: con saldos
    #     múltiplos de 128.000 la resta sale exacta y v7.50 lo guardaba saldando la deuda entera (debt1, debtall).
    if quiero('iban'):
      iban='CR05015202001026284066'
      for origen in ('bienvenida_512000','ejemplo_prestamo'):
        ctx,pg,errs=await nueva()
        if origen=='bienvenida_512000':
          await pg.evaluate("onbData.debt=512000;onbData.pay=60000;onbData.sal=950000;onbStep=6;render()")   # v7.66 · spec 6o.3 b: la revelación es el paso 6 (el 5 es la pregunta de horas)
          await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(150); await pg.click('#tourSkip'); await pg.wait_for_timeout(300)
          did=await pg.evaluate("S.debts[0].id")
        else:
          await ejemplo(pg); did=await pg.evaluate("S.debts.find(d=>d.balance%128000===0&&d.balance>0).id")
        antes=await estado(pg,did)
        casos={}
        for nombre,campos in (('iban_total',{'pTotal':iban}),('iban_total_con_espacios',{'pTotal':'CR05 0152 0200 1026 2840 66'})):
          w=await pagar(pg,did,campos)
          casos[nombre]=dict(await estado(pg,did),ancho=w)
        await pg.reload(); await pg.wait_for_timeout(500); recarga=await estado(pg,did)
        R[f'iban_{origen}']={'antes':antes,'casos':casos,'recargar':recarga}
        for k,m in casos.items():
          assert m['n']==antes['n'] and m['bal']==antes['bal'] and m['earned']==antes['earned'] and m['ancho'],(origen,k,m,antes)
        assert recarga==antes,R[f'iban_{origen}']
        allerr+=errs; await ctx.close()

    # 4 · control: los pagos normales se guardan igual que antes (con intereses y con póliza)
    if quiero('control'):
      ctx,pg,errs=await nueva(); await bienvenida(pg)
      did=await pg.evaluate("S.debts[0].id"); antes=await estado(pg,did)
      await pagar(pg,did,{'pTotal':'180.000','pInt':'60.000'})
      con_int=await pg.evaluate("did=>{const d=S.debts.find(x=>x.id===did),p=S.payments[S.payments.length-1];return {n:S.payments.length,bal:d.balance,total:p.total,interest:p.interest,ins:p.ins,earned:(S.earned||[]).slice().sort()}}",did)
      R['control_intereses']={'antes':antes['bal'],**con_int}
      assert con_int['n']==antes['n']+1 and con_int['bal']==antes['bal']-120000 and con_int['total']==180000 and con_int['interest']==60000 and con_int['ins']==0,R['control_intereses']
      assert 'pay1' in con_int['earned'],con_int
      allerr+=errs; await ctx.close()
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      did=await pg.evaluate("S.debts.find(d=>d.type==='loan'&&d.ins>0).id"); antes=await estado(pg,did)
      await pagar(pg,did,{'pTotal':'215000','pInt':'80000','pIns':'18000'})
      con_ins=await pg.evaluate("did=>{const d=S.debts.find(x=>x.id===did),p=S.payments[S.payments.length-1];return {n:S.payments.length,bal:d.balance,total:p.total,interest:p.interest,ins:p.ins}}",did)
      R['control_poliza']={'antes':antes['bal'],**con_ins}
      assert con_ins['n']==antes['n']+1 and con_ins['bal']==antes['bal']-117000 and con_ins['interest']==80000 and con_ins['ins']==18000,R['control_poliza']
      allerr+=errs; await ctx.close()

    R['errores_consola']=allerr
    assert not allerr,allerr
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
