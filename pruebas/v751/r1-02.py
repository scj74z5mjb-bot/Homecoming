import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R1-02 (y R3-04, R5-03): un archivo sin fund.monthly (o sin fund.balance) se rechaza al restaurar con
# «Ese archivo no es un respaldo de Homecoming.» (texto que ya existe), igual que un nombre que no es texto o pasa
# de 30, un tema que no es auto/light/dark o un onboarded que no es booleano. Un monto en null sigue entrando y
# cuenta como 0 (spec, v7.45). Nunca «NaN» en Hoy ni en Tu plata, ni con el dato malo ya adentro. Lo que llega del
# otro teléfono pasa por la misma revisión (okShared). Cada caso falla con v7.50.
# Convenciones de campostest.py: APP y CHROME del entorno, reloj fijo, assert, imprime JSON.
import asyncio,json,tempfile
from playwright.async_api import async_playwright

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='es-CR'); pg=await ctx.new_page(); errs=[]
    await pg.clock.install(time='2026-09-30T10:00:00-06:00')
    pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
    await pg.goto(APP); await pg.wait_for_timeout(400)
    await pg.evaluate("loadDemo('base');S.toured=true;S.name='Ana';save();render()"); await pg.wait_for_timeout(400)
    base=await pg.evaluate("JSON.stringify(S)")
    T=await pg.evaluate("({bad:t('restore_bad'),done:t('restore_done')})")

    async def pantallas():
      # Hoy y Tu plata, tal como se ven
      await pg.evaluate("closeSheet(true);tab='today';render()"); await pg.wait_for_timeout(250)
      hoy=await pg.evaluate("document.querySelector('#view').innerText")
      await pg.evaluate("tab='savings';render()"); await pg.wait_for_timeout(250)
      plata=await pg.evaluate("document.querySelector('#view').innerText")
      await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(150)
      return hoy,plata

    def limpio(txt): return not any(x in txt for x in ('NaN','undefined','[object Object]','Infinity'))

    async def volver():
      await pg.evaluate("b=>{closeSheet(true);S=JSON.parse(b);save(true);applyTheme();render()}",base); await pg.wait_for_timeout(200)

    async def restaurar(js,chk='true'):
      d=await pg.evaluate("(()=>{const d=JSON.parse(JSON.stringify(S));"+js+";return d;})()")
      f=tempfile.NamedTemporaryFile('w',suffix='.json',delete=False); json.dump(d,f); f.close()
      await pg.evaluate("closeSheet(true);shSettings()"); await pg.wait_for_timeout(300)
      await pg.set_input_files('#restoreFile',f.name); await pg.wait_for_timeout(400)
      toast=await pg.evaluate("document.getElementById('toast').textContent")
      pregunta=await pg.is_visible('#confirmYes')
      if pregunta: await pg.click('#confirmYes'); await pg.wait_for_timeout(400); toast=await pg.evaluate("document.getElementById('toast').textContent")
      _os.unlink(f.name)
      hoy,plata=await pantallas()
      # La foto inicial se toma después de 400 ms: achWait ya se borró, como manda la regla de 300 ms (línea 6754).
      r={'pregunta':pregunta,'toast':toast,'cambio':await pg.evaluate("JSON.stringify(S)")!=base,'aplicado':await pg.evaluate(chk),'okFile':await pg.evaluate("d=>okFile(d)",d),
         'limpio':limpio(hoy) and limpio(plata),'freeCash_finito':await pg.evaluate("Number.isFinite(freeCash())")}
      await volver(); return r

    # 1 · montos que faltan (undefined: lo que daba NaN) y lo de R5-03: se rechaza con el texto que ya existe y no cambia nada
    malos={'sin_fund_monthly':"delete d.fund.monthly",'sin_fund_balance':"delete d.fund.balance",'fund_vacio':"d.fund={}",
      'nombre_objeto':"d.name={a:1}",'nombre_31':"d.name='A'.repeat(31)",'nombre_numero':"d.name=7",'tema_raro':"d.theme='x'",'tema_objeto':"d.theme={}",'onboarded_texto':"d.onboarded='no'",'onboarded_null':"d.onboarded=null"}
    R['rechazados']={k:await restaurar(js) for k,js in malos.items()}
    for k,r in R['rechazados'].items():
      assert not r['pregunta'] and r['toast']==T['bad'] and not r['cambio'] and not r['okFile'] and r['limpio'],(k,r)

    # 2 · lo bueno sigue entrando (control), y un monto en null entra y cuenta como 0: sin NaN en Hoy ni Tu plata
    buenos={'nombre_30':("d.name='A'.repeat(30);d.salary=2000001","S.name==='A'.repeat(30)&&S.salary===2000001"),
      'nombre_null':("d.name=null;d.salary=2000002","S.salary===2000002"),
      'archivo_viejo':("delete d.name;delete d.theme;delete d.onboarded;delete d.tips;delete d.toured;d.salary=2000003","S.salary===2000003"),
      'tema_noche':("d.theme='dark';d.salary=2000004","S.theme==='dark'&&S.salary===2000004"),
      'tema_dia':("d.theme='light';d.salary=2000005","S.theme==='light'&&S.salary===2000005"),
      'onboarded_true':("d.onboarded=true;d.salary=2000006","S.onboarded===true&&S.salary===2000006"),
      'fund_monthly_0':("d.fund.monthly=0;d.fund.balance=0;d.salary=2000007","S.fund.monthly===0&&S.salary===2000007"),
      'fund_monthly_null':("d.fund.monthly=null","S.fund.monthly===null&&freeCash()===S.salary-S.essentials-S.budget-yearlyMonthly()&&freeCash()===101292"),
      'fund_balance_null':("d.fund.balance=null","S.fund.balance===null"),
      # v7.82.1 · spec 6y.1 (K003 A, «pago al mes menor que los mínimos»): el pago al mes en null cuenta como 0, pero «Tus deudas» resta
      # lo que pide la lista de «Pagos de este mes» (₡435,500 de mínimos en el ejemplo), no 0. Antes de la v7.82.1 esperaba ₡561,292.
      # v7.93 · spec 6ak.1: la parte de deudas es Σ máx(plan, pagado a esa deuda este mes) − rest, no Σ plan − rest. En el ejemplo
      # del 30 de setiembre la Tarjeta BAC lleva ₡140,000 pagados el 5 (p6) y su plan es ₡55,500: cuenta ₡140,000. A mano, del spec:
      # máx(55,500; 140,000) + máx(165,000; 165,000) + máx(215,000; 0) − 0 = 520,000, y 1,450,000 − 800,000 − 60,000 − 28,708 − 520,000 = 41,292.
      # Con la v7.92 daba ₡435,500 y ₡125,792 (Σ plan). El caso sigue probando que un presupuesto en null no rompe la cuenta y que freeCash es finito.
      'pago_null':("d.budget=null","S.budget===null&&monthParts().debt===monthPayments().reduce((a,x)=>a+Math.max(+x.plan||0,+x.paidTotal||0),0)-monthParts().rest&&monthParts().debt===520000&&freeCash()===S.salary-S.essentials-S.fund.monthly-yearlyMonthly()-520000&&freeCash()===41292"),
      'salario_null':("d.salary=null","S.salary===null"),
      'basico_null':("d.essentials=null","S.essentials===null")}
    R['aceptados']={k:await restaurar(js,chk) for k,(js,chk) in buenos.items()}
    for k,r in R['aceptados'].items():
      assert r['pregunta'] and r['toast']==T['done'] and r['aplicado'] and r['okFile'] and r['limpio'] and r['freeCash_finito'],(k,r)

    # 3 · el dato malo ya adentro (restaurado con una versión anterior): Hoy y Tu plata muestran el número correcto, no NaN
    R['adentro']={}
    for k,js in (('sin_monthly',"delete S.fund.monthly"),('monthly_null',"S.fund.monthly=null")):
      await pg.evaluate(js+";save(true)")
      hoy,plata=await pantallas()
      esp=await pg.evaluate("S.salary-S.essentials-S.budget-yearlyMonthly()"); monto=await pg.evaluate("v=>money(v)",esp)
      R['adentro'][k]={'freeCash':await pg.evaluate("freeCash()"),'esperado':esp,'monto':monto,'hoy_limpio':limpio(hoy),'plata_limpio':limpio(plata),'monto_en_hoy':monto in hoy,'monto_en_plata':monto in plata}
      await volver()
    for k,r in R['adentro'].items():
      assert r['hoy_limpio'] and r['plata_limpio'] and r['freeCash']==r['esperado'] and r['monto_en_hoy'] and r['monto_en_plata'],(k,r)

    # 4 · lo que llega del otro teléfono pasa por la misma revisión (okShared): sin alguno de los cinco montos no entra; en null sí (v7.45)
    R['okShared']=await pg.evaluate("""(()=>{const o=shared(),c=x=>JSON.parse(JSON.stringify(x)),r={bueno:okShared(o)};
      for(const k of ['salary','essentials','budget']){const a=c(o);delete a[k];r['sin_'+k]=okShared(a);const b=c(o);b[k]=null;r[k+'_null']=okShared(b);}
      for(const k of ['balance','monthly']){const a=c(o);delete a.fund[k];r['sin_fund_'+k]=okShared(a);const b=c(o);b.fund[k]=null;r['fund_'+k+'_null']=okShared(b);}
      return r;})()""")
    assert R['okShared']['bueno'] and all((not v) if k.startswith('sin_') else v for k,v in R['okShared'].items()),R['okShared']

    R['errores_consola']=errs
    assert not errs,errs
    await ctx.close(); await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
