import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.50 · campos con letras y números raros (docs/investigacion/2026-09-30/campos/PLAN.md, lista a).
# Cada caso lleva el id del arreglo y falla con v7.49. SOLO=a1 corre uno.
import asyncio,json,tempfile
from playwright.async_api import async_playwright
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes
SOLO=_os.environ.get('SOLO')

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,H=844,clock='2026-09-30T10:00:00-06:00'):
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,locale='es-CR'); await ctx.add_init_script("window.HC_RESPALDO=true;Object.defineProperty(window,'__v8DobleClic',{get:()=>false,set:()=>{},configurable:true});"); pg=await ctx.new_page(); errs=[]  # v7.62 · U1: respaldo encendido (pegar la clave). v8 (6v8.19): seguro del doble clic apagado; a9 guarda dos deudas más rápido que una persona; el seguro lo prueban v8/dobleclic.cjs y v8/pagomedias.cjs
      await pg.clock.install(time=clock)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400); return ctx,pg,errs
    async def bienvenida(pg):
      await pg.evaluate("onbData.debt=500000;onbData.pay=180000;onbData.sal=950000;onbStep=6;render()")   # 22 (6l O y P): con 3 500 000, lo anotado aquí (850 000 o 920 000) dejaba «Faltan de anotar» al terminar Armá tu plan; estos casos no son de eso   # v7.66 · spec 6o.3 b: la revelación es el paso 6 (el 5 es la pregunta de horas)
      await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(150); await pg.click('#tourSkip'); await pg.wait_for_timeout(300)
    async def ejemplo(pg):
      await pg.evaluate("loadDemo('base');S.toured=true;save();render()"); await pg.wait_for_timeout(300)
    async def hasta_final(pg):
      for _ in range(10):
        acts=await pg.evaluate("[...document.querySelectorAll('#view [data-action]')].map(e=>e.dataset.action)")
        if 'wiz-finish' in acts:
          await pg.click('[data-action=wiz-finish]'); await pg.wait_for_timeout(500)
          q54=await pg.locator('#sheet.open #q54Save').count()>0
          if q54: await pg.click('#q54Save'); await pg.wait_for_timeout(300)
          return q54
        if 'wiz-choose' in acts:
          # Camino C (spec 6l): la fila-puerta cambia la deuda de arriba (no sale si los dos órdenes son el mismo); el botón confirma
          if await pg.evaluate("!!document.querySelector('[data-action=wiz-pick]')"): await pg.click('[data-action=wiz-pick]'); await pg.wait_for_timeout(250)
          await pg.click('[data-action=wiz-choose]')
        elif 'wiz-next' in acts: await pg.click('#view [data-action=wiz-next]')
        else: raise AssertionError(('wizard sin salida',acts,await pg.evaluate("wiz&&wiz.step")))
        await pg.wait_for_timeout(250)
      raise AssertionError('wizard no termina')
    def quiero(k): return not SOLO or SOLO==k
    allerr=[]

    # a1 · una deuda llamada «Todas mis deudas» no se borra al revisar el plan (g2-A2)
    if quiero('a1'):
      ctx,pg,errs=await nueva(); await bienvenida(pg)
      await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(250); await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(250)
      for nm,bal in (('Todas mis deudas','620000'),('  All my debts  ','300000')):
        await pg.fill('#wName',nm); await pg.fill('#wBal',bal); await pg.fill('#wApr','30'); await pg.fill('#wMin','40000'); await pg.select_option('#wDue','10')
        await pg.click('[data-action=wiz-add]'); await pg.wait_for_timeout(250)
      R['q54_a1_sale']=await hasta_final(pg)
      primero=await pg.evaluate("S.debts.map(d=>d.name)")
      await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(250); R['q54_revisar_no_sale']=not await hasta_final(pg)
      await pg.reload(); await pg.wait_for_timeout(500)
      despues=await pg.evaluate("S.debts.map(d=>d.name)")
      R['a1']={'primero':primero,'despues':despues}
      assert sorted(despues)==['All my debts','Todas mis deudas'],R['a1']
      # control: la deuda de la bienvenida se sigue reemplazando
      ctx2,pg2,e2=await nueva(); await bienvenida(pg2)
      await pg2.evaluate("wizOpen()"); await pg2.wait_for_timeout(250); await pg2.click('[data-action=wiz-next]'); await pg2.wait_for_timeout(250)
      await pg2.fill('#wName','Tarjeta BCR'); await pg2.fill('#wBal','850000'); await pg2.fill('#wApr','38'); await pg2.fill('#wMin','60000'); await pg2.select_option('#wDue','8')
      await pg2.click('[data-action=wiz-add]'); await pg2.wait_for_timeout(250); R['q54_control_sale']=await hasta_final(pg2)
      R['a1_control']=await pg2.evaluate("S.debts.map(d=>d.name)")
      assert R['a1_control']==['Tarjeta BCR'],R['a1_control']
      assert R['q54_a1_sale'] and R['q54_control_sale'] and R['q54_revisar_no_sale'],R
      allerr+=errs+e2; await ctx.close(); await ctx2.close()

    # a2 · pagos imposibles no se guardan y Deshacer devuelve el saldo exacto (g3-X1, g8-A4)
    if quiero('a2'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      antes=await pg.evaluate("({n:S.payments.length,bal:S.debts[0].balance,earned:JSON.stringify(S.earned||[])})")
      malos={}
      for nombre,v in (('22_nueves','9'*22),('308_nueves','9'*308),('iban','CR05015202001026284066')):
        await pg.evaluate("shPay('d1',0)"); await pg.wait_for_timeout(300); await pg.fill('#pTotal',v); await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(600)
        malos[nombre]=await pg.evaluate("({n:S.payments.length,bal:S.debts[0].balance,earned:JSON.stringify(S.earned||[]),w:document.documentElement.scrollWidth<=innerWidth})")
        await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(200)
      R['a2_malos']=malos
      for k,m in malos.items(): assert m['n']==antes['n'] and m['bal']==antes['bal'] and m['earned']==antes['earned'] and m['w'],(k,m,antes)
      await pg.evaluate("shPay('d1',0)"); await pg.wait_for_timeout(300); await pg.fill('#pTotal','100000'); await pg.evaluate("document.querySelectorAll('#sheet details').forEach(x=>x.open=true)"); await pg.fill('#pInt','0'); await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(700)   # v7.59 (U2): «Intereses incluidos» trae el interés del mes; aquí se quiere todo a capital
      pagado=await pg.evaluate("S.debts[0].balance")
      await pg.evaluate("tab='progress';render()"); await pg.wait_for_timeout(400)
      # v7.111 · spec 6cb: «Deshacer el último pago» pasa al final de la hoja «Historial de pagos» (shPays); antes estaba en la tarjeta de Progreso
      await pg.evaluate("(()=>{const b=document.querySelector('#view [data-action=pays]');if(b&&!document.querySelector('#view [data-action=undo-pay]'))b.click()})()"); await pg.wait_for_timeout(400)
      await pg.click('[data-action=undo-pay]'); await pg.wait_for_timeout(300); await pg.click('#confirmYes'); await pg.wait_for_timeout(500)
      vuelta=await pg.evaluate("S.debts[0].balance"); await pg.reload(); await pg.wait_for_timeout(500); recarga=await pg.evaluate("S.debts[0].balance")
      R['a2_normal']={'antes':antes['bal'],'pagado':pagado,'deshacer':vuelta,'recargar':recarga}
      assert pagado==antes['bal']-100000 and vuelta==antes['bal'] and recarga==antes['bal'],R['a2_normal']
      # saldo de 308 nueves en «Cambiar»: no se guarda, y un pago después no deja la deuda en Infinity
      bal308=await pg.evaluate("S.debts[1].balance")   # v7.116 · 6bu.4: el saldo de antes, que se queda
      await pg.evaluate("shDebt('d2','dBal')"); await pg.wait_for_timeout(300); await pg.fill('#dBal','9'*308); await pg.click('[data-action=debt-save]'); await pg.wait_for_timeout(400)
      R['a2_saldo308']=await pg.evaluate("[S.debts[1].balance,isFinite(S.debts[1].balance),JSON.parse(localStorage.getItem(KEY)).debts[1].balance,($('dErr')||{}).textContent||'']")
      assert R['a2_saldo308'][1] and R['a2_saldo308'][2] is not None,R['a2_saldo308']
      # v7.116 · 6bu.4 y 6bu.3 (dBal: tope de saldos, aviso en dErr): no se guardaba en silencio (6bk.5); ahora sale `num_big` y el saldo queda igual
      assert R['a2_saldo308'][0]==bal308 and R['a2_saldo308'][3].strip()=='Ese monto es demasiado grande. Revisalo.',(bal308,R['a2_saldo308'])
      allerr+=errs; await ctx.close()

    # a3 · lo que llega de un archivo o del otro teléfono se revisa por rango (g5-A1, g5-A2)
    if quiero('a3'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      # corpus de estados buenos: los 6 ejemplos, la bienvenida, pagos, extras y salidas del ahorro (montos negativos en el log)
      buenos=await pg.evaluate("""()=>{const out={};const keep=S;
        for(const k of DEMOS){S=demoData(k);out['demo_'+k]=[okShared(shared()),okFile(JSON.parse(JSON.stringify(S)))];}
        S=sample();out.sample=[okShared(shared()),okFile(JSON.parse(JSON.stringify(S)))];
        S=keep;return out;}""")
      await pg.evaluate("shPay('d1',0)"); await pg.wait_for_timeout(300); await pg.fill('#pTotal','60000'); await pg.evaluate("document.querySelectorAll('#sheet details').forEach(x=>x.open=true)"); await pg.fill('#pInt','12345.67'); await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(700)
      await pg.evaluate("S.fund.balance=500000;S.fund.log=[{id:'x1',date:'2026-09-01',amount:500000},{id:'x2',date:'2026-09-20',amount:-120000}];S.fund.balance=380000;S.cur='MX$';save()")
      buenos['uso_real']=await pg.evaluate("[okShared(shared()),okFile(JSON.parse(JSON.stringify(S)))]")
      await pg.evaluate("S.cur='₡';save()")
      # v7.51 · V750-2: el salario en 0 (lo dejaban v7.17–v7.24 y v7.49 lo restauraba) entra; las horas en 0, no
      buenos['salario_0']=await pg.evaluate("(()=>{const d=JSON.parse(JSON.stringify(S));d.salary=0;return [okShared(d),okFile(d)];})()")
      # v7.51 · V750-8: los pagos con null que la app misma guardó entran limpios a 0 (cleanPays antes de revisar, como en load, syncNow, syncJoin y restoreFromFile)
      buenos['interes_null_limpio']=await pg.evaluate("(()=>{const d=JSON.parse(JSON.stringify(S));d.payments[0].interest=null;d.payments[0].total=null;d.payments[0].ins=null;cleanPays(d);return [okShared(d),okFile(d)];})()")
      R['a3_buenos']=buenos
      assert all(v==[True,True] for v in buenos.values()),buenos
      base=await pg.evaluate("JSON.stringify(S)")
      malos={}
      casos={'saldo_negativo':"d.debts[0].balance=-500000",'horas_0':"d.hours=0",'moneda_9':"d.cur='9'",'interes_negativo':"d.payments[0].interest=-1",'ahorro_negativo':"d.fund.balance=-1",'gasto_negativo':"d.yearly[0].amount=-5"}
      for k,js in casos.items():
        d=await pg.evaluate("(()=>{const d=JSON.parse(JSON.stringify(S));"+js+";return d;})()")
        f=tempfile.NamedTemporaryFile('w',suffix='.json',delete=False); json.dump(d,f); f.close()
        await pg.evaluate("shSettings()"); await pg.wait_for_timeout(300)
        await pg.set_input_files('#restoreFile',f.name); await pg.wait_for_timeout(400)
        if await pg.is_visible('#confirmYes'): await pg.click('#confirmYes'); await pg.wait_for_timeout(400)
        malos[k]={'igual':await pg.evaluate("JSON.stringify(S)")==base,'okShared':await pg.evaluate("d=>okShared(d)",d)}
        _os.unlink(f.name); await pg.evaluate("b=>{closeSheet(true);S=JSON.parse(b);save(true);render()}",base); await pg.wait_for_timeout(200)
      d=await pg.evaluate("(()=>{const d=JSON.parse(JSON.stringify(S));d.salary=2000000;return d;})()")
      f=tempfile.NamedTemporaryFile('w',suffix='.json',delete=False); json.dump(d,f); f.close()
      await pg.evaluate("shSettings()"); await pg.wait_for_timeout(300); await pg.set_input_files('#restoreFile',f.name); await pg.wait_for_timeout(400)
      if await pg.is_visible('#confirmYes'): await pg.click('#confirmYes'); await pg.wait_for_timeout(400)
      _os.unlink(f.name); R['a3_bueno_se_aplica']=await pg.evaluate("S.salary")==2000000
      assert R['a3_bueno_se_aplica']
      R['a3_malos']=malos
      assert all(m['igual'] and not m['okShared'] for m in malos.values()),malos
      allerr+=errs; await ctx.close()

    # a4 · «¢» se lee igual que «₡» (R8-01)
    if quiero('a4'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      tabla={}
      for v,esp in (('¢150.000',150000),('₡150.000',150000),('150.000',150000),('₡60.000,50',60000.5),('36,48',36.48),('¢ 50.000',50000),('150 000',150000)):
        tabla[v]=await pg.evaluate("v=>{const i=document.createElement('input');i.id='tNum';i.value=v;document.body.appendChild(i);const r=num('tNum');i.remove();return r;}",v)
        assert tabla[v]==esp,(v,tabla[v],esp)
      await pg.evaluate("shPay('d1',0)"); await pg.wait_for_timeout(300); await pg.fill('#pTotal','¢50.000'); await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(700)
      tabla['pago_con_¢']=await pg.evaluate("S.payments[S.payments.length-1].total")
      R['a4']=tabla; assert tabla['pago_con_¢']==50000,tabla
      allerr+=errs; await ctx.close()

    # a5 · nada de «undefined NaN» ni años de 5 cifras en el ahorro (g4-A4, g5-A4, g8-A5)
    if quiero('a5'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      vistos={}
      for campo,v in (('sFund','0,01'),('sFund','0,1'),('sFund','1'),('sEss','9'*13)):
        ess0=await pg.evaluate("S.essentials")   # v7.116 · 6bu.4: lo básico de antes
        await pg.evaluate(f"shSettings('{campo}')"); await pg.wait_for_timeout(300); await pg.fill('#'+campo,v); await pg.click('[data-action=set-save]'); await pg.wait_for_timeout(400)   # 16a (6l Q): la hoja chica de ese dato (revisión de v7.55, indep 5: el comentario ya no se come la espera)
        if campo=='sEss':   # v7.116 · 6bu.4 y 6bu.2 c: 13 nueves en lo básico pasan el tope al mes (₡50,000,000): `num_big` en el `toast` y no se guarda
          vistos['sEss_tope']={'antes':ess0,'despues':await pg.evaluate("S.essentials"),'aviso':await pg.evaluate("(()=>{const e=document.getElementById('toast');return e&&e.classList.contains('on')?e.textContent.trim():null})()")}
          assert vistos['sEss_tope']['despues']==ess0 and vistos['sEss_tope']['aviso']=='Ese monto es demasiado grande. Revisalo.',vistos['sEss_tope']
        await pg.evaluate("tab='savings';render()"); await pg.wait_for_timeout(400)
        txt=await pg.evaluate("document.getElementById('view').textContent")
        await pg.reload(); await pg.wait_for_timeout(500); await pg.evaluate("tab='savings';render()"); await pg.wait_for_timeout(300)
        txt2=await pg.evaluate("document.getElementById('view').textContent")
        import re as _re
        malo=lambda x:('undefined' in x) or ('NaN' in x) or bool(_re.search(r'\b\d{5,}\b(?!,)',x.replace(',','')) and _re.search(r'(enero|febrero|marzo|abril|mayo|junio|julio|agosto|setiembre|octubre|noviembre|diciembre) \d{5,}',x))
        vistos[campo+'='+v]={'malo':malo(txt) or malo(txt2),'mensual':await pg.evaluate("S.fund.monthly")}
      R['a5']=vistos; assert not any(x.get('malo') for x in vistos.values()),vistos   # v7.116 · 6bu.4: sEss_tope no lleva «malo»
      allerr+=errs; await ctx.close()

    # a6 · nunca «₡-0» (g5-A8)
    if quiero('a6'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      R['a6_money']=await pg.evaluate("[money(-0.3),money(-0),money(0.4),money(-1.6)]")
      # K265 (2 dic): el estado se abre como lo abre la app (guardado y recarga, que pasa por load() y ceroFix), no escrito en S directo
      await pg.evaluate("S.debts[0].min=0;S.debts[0].balance=0.3;save()"); await pg.reload(); await pg.wait_for_timeout(500)
      R['a6_saldo_al_abrir']=await pg.evaluate("S.debts[0].balance")
      vistos=[]
      for tb in ('today','debts','savings','progress'):
        await pg.evaluate(f"tab='{tb}';render()"); await pg.wait_for_timeout(300)
        if '₡-0' in (await pg.evaluate("document.getElementById('view').textContent")).replace('−','-'): vistos.append(tb)
      R['a6_pestanas_con_menos0']=vistos
      assert R['a6_money'][:2]==['₡0','₡0'] and not vistos,(R['a6_money'],vistos)
      allerr+=errs; await ctx.close()

    # a7 · nombres sin caracteres de control ni U+202E (g1-A3, g2-A8, g3-A5, g5-A9)
    if quiero('a7'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      RLO='\u202e'; malo=RLO+'Tar\u0000je\u0007ta\u200b BAC'
      pone="([id,v])=>{const e=$(id);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));}"
      await pg.evaluate("shSettings('sName')"); await pg.wait_for_timeout(300); await pg.evaluate(pone,['sName',RLO+'Ana\u0000']); await pg.click('[data-action=set-save]'); await pg.wait_for_timeout(300)
      await pg.evaluate("shDebt('d1','dName')"); await pg.wait_for_timeout(300); await pg.evaluate(pone,['dName',malo]); await pg.click('[data-action=debt-save]'); await pg.wait_for_timeout(300)
      await pg.evaluate("shYearly(S.yearly[0].id)"); await pg.wait_for_timeout(300); await pg.evaluate(pone,['yName',malo]); await pg.click('[data-action=yearly-save]'); await pg.wait_for_timeout(300)
      await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(250); await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(250)
      await pg.evaluate(pone,['wName',malo]); await pg.fill('#wBal','300000'); await pg.fill('#wApr','30'); await pg.fill('#wMin','20000'); await pg.select_option('#wDue','9')
      await pg.click('[data-action=wiz-add]'); await pg.wait_for_timeout(250); await hasta_final(pg)
      g=await pg.evaluate(r"""()=>{const bad=/[\u0000-\u001F\u007F\u200B-\u200F\u202A-\u202E\u2066-\u2069]/;
        return {nombre:S.name,deudas:S.debts.map(d=>d.name),anual:S.yearly[0].name,
        guardado_limpio:!bad.test(localStorage.getItem(KEY)),ics_limpio:!/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u202E]/.test(remindersICS()||''),csv_limpio:!bad.test(csv().replace(/\r?\n/g,''))};}""")
      R['a7']=g
      assert g['nombre']=='Ana' and 'Tarjeta BAC' in g['deudas'] and g['deudas'].count('Tarjeta BAC')==2 and g['anual']=='Tarjeta BAC' and g['guardado_limpio'] and g['ics_limpio'] and g['csv_limpio'],g
      # datos viejos que ya traen el carácter: el .ics y el CSV salen limpios igual
      await pg.evaluate(r"S.debts[0].name='\u202eVieja\u0007';save()")
      R['a7_viejos']=await pg.evaluate(r"[!/[\u0007\u202E]/.test(remindersICS()||''),!/[\u0007\u202E]/.test(csv())]")
      assert R['a7_viejos']==[True,True],R['a7_viejos']
      allerr+=errs; await ctx.close()

    # a8 · un nombre con {llaves} o «1 horas» no cambia la frase (g8-A7)
    if quiero('a8'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      res={}
      for nm in ('Tarjeta {hours} {amount}','Tarjeta 1 horas','Tarjeta {name}'):
        await pg.evaluate("n=>{S.debts[0].name=n;save();}",nm)
        await pg.evaluate("shPay('d1',0)"); await pg.wait_for_timeout(300); await pg.fill('#pTotal','50000'); await pg.dispatch_event('#pTotal','input'); await pg.wait_for_timeout(150)
        prev=await pg.evaluate("document.getElementById('sheet').textContent"); await pg.evaluate("closeSheet(true)")  # v7.65 · 6n.10: el nombre va arriba de la hoja (pay_preview salió de «Ya pagué»)
        ics=await pg.evaluate("remindersICS()||''")
        res[nm]={'vista_previa':nm in prev,'ics':('Pagar '+nm.replace(',','\\,')) in ics.replace('\r\n ','')}
      R['a8']=res; assert all(x['vista_previa'] and x['ics'] for x in res.values()),res
      allerr+=errs; await ctx.close()

    # a9 · editar una deuda en Armá tu plan no la corrompe, y se puede editar una ya pagada (g2-A6, g2-A7)
    if quiero('a9'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      await pg.evaluate("S.debts[0].balance=1e25;S.debts[1].balance=0;save()")
      await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(250); await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(250)
      campos={}
      for i,nm in ((0,'Tarjeta grande'),(1,'Préstamo pagado')):
        await pg.click(f'[data-action=wiz-edit][data-i="{i}"]'); await pg.wait_for_timeout(250)
        campos[nm]=await pg.evaluate("$('wBal').value")
        await pg.fill('#wName',nm); await pg.click('[data-action=wiz-add]'); await pg.wait_for_timeout(250)
        campos[nm+' error']=await pg.evaluate("(document.querySelector('#view .onb-err,#wErr')||{}).textContent||''")
      R['a9']={'campos':campos,'deudas':await pg.evaluate("wiz.debts.map(d=>[d.name,d.balance])")}
      d=dict(R['a9']['deudas'])
      assert 'e' not in campos['Tarjeta grande'] and d.get('Tarjeta grande')==1e25 and d.get('Préstamo pagado')==0 and not campos['Préstamo pagado error'],R['a9']
      allerr+=errs; await ctx.close()

    # a10 · la clave y el código se pegan como los da la app (g5-A5, g5-X1, g5-A6, g5-A7)
    if quiero('a10'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      r=await pg.evaluate(r"""()=>{const key='0123456789ABCDEFGHJKMNPQRSTVWXYZ',g=groups(key,4);return {
        raya:normKey('TXC7A\u2014WAM8N'),ancho:normKey('\uFF24\uFF24\uFF10\uFF34\uFF33\uFF26\uFF2E\uFF18\uFF2A\uFF2A'),invisible:normKey('TXC7A\u200BWAM8N'),
        comillas:normKey('«TXC7A-WAM8N»'),punto:normKey('TXC7A.WAM8N'),clave_en_grupos:normKey(g)===key,letras_confusas:normKey('oil')};}""")
      R['a10_normKey']=r
      assert r['raya']=='TXC7AWAM8N' and r['ancho']=='DD0TSFN8JJ' and r['invisible']=='TXC7AWAM8N' and r['comillas']=='TXC7AWAM8N' and r['punto']=='TXC7AWAM8N' and r['clave_en_grupos'] and r['letras_confusas']=='011',r
      # confirmar la clave: pegar la clave entera sirve, y un error viejo se borra
      await pg.evaluate("syncPend={r:'0123456789ABCDEFGHJKMNPQRSTVWXYZ'};shSyncConf()"); await pg.wait_for_timeout(300)
      await pg.fill('#syConf','ZZZZ'); await pg.evaluate("syncConfirm()"); await pg.wait_for_timeout(200)
      e1=await pg.evaluate("$('syErr').textContent")
      await pg.fill('#syConf','0123-4567-89AB-CDEF-GHJK-MNPQ-RSTV-WXYZ'); await pg.evaluate("syncConfirm().catch(()=>{})"); await pg.wait_for_timeout(300)
      e2=await pg.evaluate("($('syErr')||{textContent:''}).textContent")
      R['a10_confirmar']={'con_error':e1,'despues':e2}
      assert e1 and not e2,R['a10_confirmar']
      allerr+=[x for x in errs if 'Failed to fetch' not in x and 'ERR_' not in x]; await ctx.close()

    # a11 · el paso 5 no dice «ya anotaste pagos» cuando no hay (g2-A3)
    if quiero('a11'):
      ctx,pg,errs=await nueva(); await bienvenida(pg)
      await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(250); await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(250)
      for nm,bal in (('Tarjeta A','300000'),('Tarjeta B','200000')):
        await pg.fill('#wName',nm); await pg.fill('#wBal',bal); await pg.fill('#wApr','30'); await pg.fill('#wMin','20000'); await pg.select_option('#wDue','10')
        await pg.click('[data-action=wiz-add]'); await pg.wait_for_timeout(250)
      await pg.click('#view [data-action=wiz-next]'); await pg.wait_for_timeout(250)
      await pg.fill('#wBudget','5.000.000'); await pg.dispatch_event('#wBudget','input')
      for _ in range(6):
        acts=await pg.evaluate("[...document.querySelectorAll('#view [data-action]')].map(e=>e.dataset.action)")
        if 'wiz-finish' in acts: break
        if 'wiz-choose' in acts:
          if await pg.evaluate("!!document.querySelector('[data-action=wiz-pick]')"): await pg.click('[data-action=wiz-pick]'); await pg.wait_for_timeout(250)
          await pg.click('[data-action=wiz-choose]')
        else: await pg.click('#view [data-action=wiz-next]')
        await pg.wait_for_timeout(250)
      txt=await pg.evaluate("document.getElementById('view').textContent")
      R['a11']={'dice_ya_anotaste':'ya anotaste' in txt,'pagos':await pg.evaluate("S.payments.length")}
      assert not R['a11']['dice_ya_anotaste'] and R['a11']['pagos']==0,R['a11']
      # control: con un pago del mes distinto del plan, la frase sí sale
      ctx2,pg2,e2=await nueva(); await ejemplo(pg2)
      await pg2.evaluate("S.payments=S.payments.filter(p=>!p.date.startsWith(localISO().slice(0,7)));S.payments.push({id:'px',debt:'d1',date:localISO(),total:400000,interest:0,ins:0});S.debts[0].balance-=400000;save();wizOpen();wiz.step=5;renderWiz()"); await pg2.wait_for_timeout(300)
      R['a11_control']=await pg2.evaluate("[document.getElementById('view').textContent.includes('ya anotaste'),Math.round(monthPayments(wiz.debts,wiz.budget,wiz.method).reduce((a,x)=>a+x.amount,0)),wiz.budget]")
      assert R['a11_control'][0] and R['a11_control'][1]!=R['a11_control'][2],R['a11_control']
      allerr+=e2; await ctx2.close()
      allerr+=errs; await ctx.close()

    # a12 · Deshacer en el ahorro quita solo los stickers que dio ese movimiento (g4-A3)
    if quiero('a12'):
      ctx,pg,errs=await nueva(); await bienvenida(pg)
      # los consejos de cada pestaña no son de este caso: el de Tu plata sale a los 700 ms y, con la máquina cargada, su capa (spec 6l A) atajaba un clic (como wiztest en 579a08d)
      await pg.evaluate("S.essentials=800000;S.tips={debts:true,money:true,progress:true};save();tab='progress';render()"); await pg.wait_for_timeout(300)  # v7.83 · spec 6z.1: «Agregué» y «Usé» están en la tarjeta del ahorro de Progreso
      antes=await pg.evaluate("JSON.stringify((S.earned||[]).slice().sort())")
      await pg.click('[data-action=fund][data-k=add]'); await pg.wait_for_timeout(350)
      await pg.fill('#fAmt','2400000'); await pg.click('[data-action=fund-save]'); await pg.wait_for_timeout(500)
      con=await pg.evaluate("(S.earned||[]).slice().sort()")
      await pg.evaluate("tab='progress';render()"); await pg.wait_for_timeout(400)   # v7.82 · spec 6w.7: «Entradas y salidas» está en la tarjeta del ahorro de Progreso
      await pg.click('[data-action=fund-log]'); await pg.wait_for_timeout(400)
      await pg.click('[data-action=fund-undo]'); await pg.wait_for_timeout(300); await pg.click('#confirmYes'); await pg.wait_for_timeout(500)
      despues=await pg.evaluate("JSON.stringify((S.earned||[]).slice().sort())")
      await pg.reload(); await pg.wait_for_timeout(500); recarga=await pg.evaluate("JSON.stringify((S.earned||[]).slice().sort())")
      R['a12']={'antes':antes,'con_ahorro':con,'deshacer':despues,'recargar':recarga}
      assert any(x.startswith('fund') for x in con) and despues==antes and recarga==antes,R['a12']
      allerr+=errs; await ctx.close()

    # a14 · el día de pago con decimales se redondea igual en todas partes (R8-05)
    # v8 · spec 6v8.23: la lista nativa de 1 a 31 impide escribir un día inválido; el elegido (16) queda igual en lo guardado, el próximo pago y el calendario.
    if quiero('a14'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      await pg.evaluate("shSettings('sPay')"); await pg.wait_for_timeout(300)
      assert await pg.evaluate("[...document.getElementById('sPay').options].filter(o=>o.value).map(o=>+o.value).join()")==','.join(str(d) for d in range(1,32))
      await pg.select_option('#sPay','16'); await pg.click('[data-action=set-save]'); await pg.wait_for_timeout(300)
      R['a14']=await pg.evaluate("[S.payday,paydays().next.getDate(),/DTSTART:\\d{6}16T080000/.test(remindersICS()||'')]")
      assert R['a14'][0]==16 and R['a14'][1]==16 and R['a14'][2],R['a14']
      allerr+=errs; await ctx.close()

    R['errores_consola']=allerr
    assert not allerr,allerr
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
