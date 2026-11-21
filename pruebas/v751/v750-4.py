import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · V750-4 (rc-02 de la verificación de v7.50): con 21 dígitos justos el campo se llenaba con «1e+21»
# (String(1e21)) y num() lo leía como 121. Guardar sin tocar dejaba 121 en Lo básico, Pago al mes, la bienvenida,
# los pasos 2 y 3 de Armá tu plan y el total de «Ya pagué»; en Lo básico eso regalaba fund1–fund3 para siempre.
# a9 (v7.50) solo lo había arreglado en wizFill y el aguinaldo. Esta prueba falla con v7.50 y pasa con v7.51.
# Control: los números de siempre se ven igual que antes en todos los campos. Usa assert, reloj fijo e imprime JSON.
# SOLO=basico corre un caso.
# Unión con el prototipo (spec 6l F2): la bienvenida ya no tiene el paso del nombre («Omitir»); la primera pregunta (la deuda)
# es el paso 1 y la del pago el 2.
import asyncio,json,re
from playwright.async_api import async_playwright
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes
SOLO=_os.environ.get('SOLO')
N21='9'*21   # Number('999…9') con 21 nueves es 1e21, y String(1e21) es «1e+21»
MODOS=('fill','type','paste')
ANCHOS=(390,320)
FUND=['fund1','fund2','fund3']
NUM_BIG='Ese monto es demasiado grande. Revisalo.'   # v7.116 · 6bu.11 (`num_big`, Wil 06:16:45Z): el texto exacto
TOAST="()=>{const e=document.getElementById('toast');return e&&e.classList.contains('on')?e.textContent.trim():null}"   # v7.116 · 6bu.2 c: el aviso que frena, en el `toast`
ABIERTA="()=>!!(document.getElementById('sheet')&&document.getElementById('sheet').classList.contains('open'))"

def sin_e(v):
  """El campo trae solo dígitos (y a lo sumo un punto): nada de «1e+21»."""
  return isinstance(v,str) and v!='' and 'e' not in v.lower() and re.fullmatch(r'\d+(,\d{3})*(\.\d+)?',v) is not None   # 6l M (v7.60): dígitos con coma de miles y a lo sumo un punto

def cerca(a,b):
  return a is not None and b is not None and abs(a-b)<=abs(b)*1e-12

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,H=844,clock='2026-09-30T10:00:00-06:00'):
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,locale='es-CR',timezone_id='America/Costa_Rica'); pg=await ctx.new_page(); errs=[]
      try: await ctx.grant_permissions(['clipboard-read','clipboard-write'])
      except Exception: pass
      await pg.clock.install(time=clock)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400); return ctx,pg,errs
    async def poner(pg,sel,v,modo):
      if modo=='fill': await pg.fill(sel,v)
      elif modo=='type':
        await pg.click(sel); await pg.keyboard.press('Control+A'); await pg.keyboard.press('Delete'); await pg.keyboard.type(v)
      else:
        await pg.evaluate("v=>navigator.clipboard.writeText(v)",v)
        await pg.click(sel); await pg.keyboard.press('Control+A'); await pg.keyboard.press('Control+V')
      await pg.wait_for_timeout(60)
      assert (await pg.evaluate("s=>document.querySelector(s).value",sel)).replace(',','')==v,(sel,modo)   # 6l M (v7.60): el campo trae los mismos dígitos con coma de miles
    async def bienvenida(pg):
      await pg.evaluate("onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;onbStep=6;render()")   # v7.66 · spec 6o.3 b: la revelación es el paso 6 (el 5 es la pregunta de horas)
      await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(150); await pg.click('#tourSkip'); await pg.wait_for_timeout(300)
    async def ejemplo(pg):
      await pg.evaluate("loadDemo('base');S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};save();render()"); await pg.wait_for_timeout(300)
    async def al_paso(pg,n):
      await pg.evaluate("closeSheet(true);wizOpen()"); await pg.wait_for_timeout(250)
      for _ in range(n):
        await pg.click('#view [data-action=wiz-next]'); await pg.wait_for_timeout(280)
      assert await pg.evaluate("wiz.step")==n
    def quiero(k): return not SOLO or SOLO==k
    allerr=[]

    # 1 · Lo básico: Ajustes = 21 nueves → Guardar; la hoja «Lo básico» → Guardar sin tocar. 3 modos × 390/320.
    if quiero('basico'):
      res={}
      for modo in MODOS:
        for W in ANCHOS:
          ctx,pg,errs=await nueva(W=W); await bienvenida(pg)
          await pg.evaluate("S.essentials=650000;save();render()"); await pg.wait_for_timeout(200)   # v7.116 · 6bu.4: la bienvenida deja lo básico en 0 y la hoja muestra 0 como campo vacío; con un número guardado, el campo tiene que mostrarlo (sin «e») y no perderlo
          await pg.evaluate("shSettings('sEss')"); await pg.wait_for_timeout(300)   # 16a (6l Q): la hoja chica de lo básico
          antes=await pg.evaluate("S.essentials")   # v7.116 · 6bu.4: 21 nueves pasan el tope al mes (₡50,000,000): no se guarda y queda lo de antes
          await poner(pg,'#sEss',N21,modo); await pg.click('[data-action=set-save]'); await pg.wait_for_timeout(400)
          e0=await pg.evaluate("S.essentials"); aviso=await pg.evaluate(TOAST); sigue=await pg.evaluate(ABIERTA)   # v7.116 · 6bu.2 c: `num_big` en el `toast` y la hoja sigue abierta
          await pg.evaluate("closeSheet(true);shSettings('sEss')"); await pg.wait_for_timeout(300)
          campo_aj=await pg.evaluate("$('sEss').value")
          await pg.evaluate("closeSheet(true);shEss()"); await pg.wait_for_timeout(400)
          campo=await pg.evaluate("$('eEss').value")
          await pg.click('[data-action=ess-save]'); await pg.wait_for_timeout(500)
          e1=await pg.evaluate("S.essentials")
          await pg.reload(); await pg.wait_for_timeout(500)
          e2=await pg.evaluate("S.essentials")
          r={'antes':antes,'guardado':e0,'aviso':aviso,'hoja_abierta':sigue,'campo_ajustes':campo_aj,'campo_hoja':campo,'tras_guardar_sin_tocar':e1,'tras_recargar':e2,'errores':errs}
          res[f'{modo}_{W}']=r
          assert e0==antes and aviso==NUM_BIG and sigue,r   # v7.116 · 6bu.4 y 6bu.2 c (antes: e0==1e21)
          assert sin_e(campo_aj) and sin_e(campo),r
          assert antes==650000 and campo_aj.replace(',','')=='650000' and campo.replace(',','')=='650000',r   # v7.116 · 6bu.4: los dos campos muestran lo guardado (no vacío, no los 21 nueves)
          assert e1==antes and e2==antes,r   # v7.116 · 6bu.4: lo de antes se queda (antes: 1e21)
          allerr+=errs; await ctx.close()
      R['basico']=res

    # 2 · El sticker regalado: después de la bienvenida, Lo básico de 21 nueves, «Agregué» ₡50.000 al ahorro
    #     y Guardar en Lo básico sin tocar. Antes daba fund1, fund2 y fund3, y se quedaban al corregir y recargar.
    if quiero('stickers'):
      res={}
      for W in ANCHOS:
        ctx,pg,errs=await nueva(W=W); await bienvenida(pg)
        await pg.evaluate("shSettings('sEss')"); await pg.wait_for_timeout(300)
        await pg.fill('#sEss',N21); await pg.click('[data-action=set-save]'); await pg.wait_for_timeout(400)
        # el consejo de Tu plata (6l G) se abre a los 700 ms y con un paso abierto los paños no dejan tocar afuera:
        # con la máquina cargada el toque de abajo llegaba después y se lo comía el recorrido. Se da por visto.
        await pg.evaluate("closeSheet(true);S.tips=S.tips||{};S.tips[tipKey('savings')]=true;S.tips[tipKey('progress')]=true;tab='progress';render()"); await pg.wait_for_timeout(300)  # v7.83 · spec 6z.1: «Agregué» y «Usé» están en la tarjeta del ahorro de Progreso
        await pg.click('[data-action=fund][data-k=add]'); await pg.wait_for_timeout(350)
        await pg.fill('#fAmt','50000'); await pg.click('[data-action=fund-save]'); await pg.wait_for_timeout(600)
        e1=await pg.evaluate("(S.earned||[]).slice()")
        await pg.evaluate("closeSheet(true);shEss()"); await pg.wait_for_timeout(400)
        await pg.click('[data-action=ess-save]'); await pg.wait_for_timeout(600)
        e2=await pg.evaluate("(S.earned||[]).slice()")
        await pg.evaluate("closeSheet(true);shSettings('sEss')"); await pg.wait_for_timeout(300)
        await pg.fill('#sEss','800000'); await pg.click('[data-action=set-save]'); await pg.wait_for_timeout(400)
        await pg.reload(); await pg.wait_for_timeout(500)
        e3=await pg.evaluate("(S.earned||[]).slice()")
        r={'tras_ahorro':e1,'tras_lo_basico_sin_tocar':e2,'tras_corregir_y_recargar':e3,'esenciales':await pg.evaluate("S.essentials"),'errores':errs}
        res[str(W)]=r
        assert not any(k in e2 for k in FUND),r
        assert not any(k in e3 for k in FUND),r
        allerr+=errs; await ctx.close()
      R['stickers']=res

    # 3 · Pago al mes (bAmt): 21 nueves → Guardar → reabrir → Guardar sin tocar. 3 modos × 390/320.
    if quiero('pago_al_mes'):
      res={}
      for modo in MODOS:
        for W in ANCHOS:
          ctx,pg,errs=await nueva(W=W); await ejemplo(pg)
          await pg.evaluate("closeSheet(true);shBudget()"); await pg.wait_for_timeout(300)
          antes=await pg.evaluate("S.budget")   # v7.116 · 6bu.4 (116-Q15): lo de más lleva el tope al mes; 21 nueves no se guardan
          await poner(pg,'#bAmt',N21,modo); await pg.click('[data-action=budget-save]'); await pg.wait_for_timeout(400)
          b1=await pg.evaluate("S.budget"); aviso=await pg.evaluate(TOAST); sigue=await pg.evaluate(ABIERTA)   # v7.116 · 6bu.2 c: `num_big` en el `toast`, la hoja sigue abierta
          await pg.evaluate("closeSheet(true);shBudget()"); await pg.wait_for_timeout(300)
          campo=await pg.evaluate("$('bAmt').value")
          await pg.click('[data-action=budget-save]'); await pg.wait_for_timeout(400)
          b2=await pg.evaluate("S.budget")
          r={'antes':antes,'guardado':b1,'aviso':aviso,'hoja_abierta':sigue,'campo':campo,'tras_guardar_sin_tocar':b2,'errores':errs}
          res[f'{modo}_{W}']=r
          assert b1==antes and aviso==NUM_BIG and sigue,r   # v7.116 · 6bu.4 y 6bu.2 c (antes: b1>=1e21)
          assert sin_e(campo) and cerca(b2,b1),r
          allerr+=errs; await ctx.close()
      R['pago_al_mes']=res

    # 4 · Bienvenida (onbIn): deuda = 21 nueves → Siguiente → Atrás → Siguiente sin tocar. 3 modos × 390/320.
    if quiero('bienvenida'):
      res={}
      for modo in MODOS:
        for W in ANCHOS:
          ctx,pg,errs=await nueva(W=W)
          await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(300); await pg.click('[data-action=onb-skip]'); await pg.wait_for_timeout(300)
          # v7.116 · 6bu.4: «Lo que debés» es un saldo, con tope de ₡5,000,000,000; 21 nueves no pasan: `num_big` en onbErr, no avanza y onbData.debt queda como estaba
          antes=await pg.evaluate("[onbStep,onbData.debt]")
          await poner(pg,'#onbIn',N21,modo); await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(300)
          a=await pg.evaluate("onbData.debt")
          r={'antes':antes,'guardado':a,'paso_tras_siguiente':await pg.evaluate("onbStep"),'aviso':await pg.evaluate("($('onbErr')||{}).textContent||''"),'campo':await pg.evaluate("$('onbIn').value")}
          await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(300)   # «Siguiente» otra vez sin tocar: tampoco pasa
          r.update({'tras_siguiente_sin_tocar':await pg.evaluate("onbData.debt"),'paso':await pg.evaluate("onbStep"),'sigue_en_la_bienvenida':await pg.evaluate("onb()&&!(S.debts||[]).some(d=>d.balance>=1e21)"),'errores':errs})
          res[f'{modo}_{W}']=r
          # v7.116 · 6bu.4 y 6bu.2 c: «Siguiente» no avanza, avisa `num_big` en onbErr y el campo no trae «e» (antes: avanzaba). onbData.debt no se mira:
          # es el borrador de lo que dice el campo (R7-04, v7.51: recargar en la bienvenida retoma las respuestas), lo llena el oyente `input` en cada tecla
          # igual que en la v7.115, y solo llega a S por onbNext, que es lo que frena 6bu.4 (tabla de 6bu.3: «onbNext → onbData.debt»)
          assert r['paso_tras_siguiente']==antes[0] and r['aviso'].strip()==NUM_BIG and sin_e(r['campo']),r
          assert r['paso']==antes[0] and r['sigue_en_la_bienvenida'],r   # v7.116 · 6bu.4: «Siguiente» sin tocar tampoco pasa y nada llega a S (antes: paso 3)
          allerr+=errs; await ctx.close()
      R['bienvenida']=res

    # 5 · Armá tu plan, paso 2 (wBudget) y paso 3 (wFund): 21 nueves, adelante, atrás, adelante sin tocar. 3 modos × 390/320.
    if quiero('arma'):
      res={}
      for modo in MODOS:
        for W in ANCHOS:
          ctx,pg,errs=await nueva(W=W); await ejemplo(pg)
          # v7.116 · 6bu.4 (116-Q15) y 6bu.3 «Atrás no guarda lo que no pasa»: 21 nueves en lo de más (paso 2) y en el ahorro (paso 3) pasan el tope al mes.
          # «Siguiente» no avanza y avisa `num_big` (wErr en el paso 2, `toast` en el 3); «Atrás» se queda con lo de antes; al volver, el campo dice lo de antes.
          await al_paso(pg,2)
          mas0=await pg.evaluate("wiz.more")
          await poner(pg,'#wBudget',N21,modo); await pg.click('#view [data-action=wiz-next]'); await pg.wait_for_timeout(300)
          m1=await pg.evaluate("wiz.more"); pm=await pg.evaluate("wiz.step"); am=await pg.evaluate("($('wErr')||{}).textContent||''")
          await pg.click('#view [data-action=wiz-back]'); await pg.wait_for_timeout(300)
          mb=await pg.evaluate("wiz.more")
          await pg.click('#view [data-action=wiz-next]'); await pg.wait_for_timeout(300)
          cm=await pg.evaluate("$('wBudget')?$('wBudget').value:null")
          await pg.click('#view [data-action=wiz-next]'); await pg.wait_for_timeout(300)
          m2=await pg.evaluate("wiz.more")
          await al_paso(pg,3)
          fund0=await pg.evaluate("wiz.fund")
          await poner(pg,'#wFund',N21,modo); await pg.click('#view [data-action=wiz-next]'); await pg.wait_for_timeout(300)
          f1=await pg.evaluate("wiz.fund"); pf=await pg.evaluate("wiz.step"); af=await pg.evaluate(TOAST)
          await pg.click('#view [data-action=wiz-back]'); await pg.wait_for_timeout(300)
          fb=await pg.evaluate("wiz.fund")
          await pg.click('#view [data-action=wiz-next]'); await pg.wait_for_timeout(300)
          cf=await pg.evaluate("$('wFund')?$('wFund').value:null")
          await pg.click('#view [data-action=wiz-next]'); await pg.wait_for_timeout(300)
          f2=await pg.evaluate("wiz.fund")
          r={'mas':[mas0,m1,pm,am,mb,cm,m2],'ahorro':[fund0,f1,pf,af,fb,cf,f2],'errores':errs}
          res[f'{modo}_{W}']=r
          assert m1==mas0 and pm==2 and am.strip()==NUM_BIG and mb==mas0 and sin_e(cm) and m2==mas0,r   # v7.116 · 6bu.4, 6bu.3 (antes: m1==m2==1e21)
          assert f1==fund0 and pf==3 and af==NUM_BIG and fb==fund0 and sin_e(cf) and f2==fund0,r   # v7.116 · 6bu.4, 6bu.3 (antes: f1==f2==1e21)
          allerr+=errs; await ctx.close()
      R['arma']=res

    # 6 · «Usar ₡…» del paso 3 (wiz-fund-max) con un salario de 22 dígitos: el botón también escribía «5e+21» en wFund.
    if quiero('arma_max'):
      res={}
      for W in ANCHOS:
        ctx,pg,errs=await nueva(W=W); await ejemplo(pg)
        await pg.evaluate("S.salary=5e21;S.essentials=400000;save()")
        await al_paso(pg,3)
        await pg.fill('#wFund','9'*23); await pg.dispatch_event('#wFund','input'); await pg.wait_for_timeout(200)
        await pg.evaluate("wizFundPreview()"); await pg.wait_for_timeout(150)
        dv=await pg.evaluate("(document.querySelector('[data-action=wiz-fund-max]')||{dataset:{}}).dataset.v")
        await pg.click('[data-action=wiz-fund-max]'); await pg.wait_for_timeout(200)
        campo=await pg.evaluate("$('wFund').value")
        fund0=await pg.evaluate("wiz.fund")
        await pg.click('#view [data-action=wiz-next]'); await pg.wait_for_timeout(300)
        f=await pg.evaluate("wiz.fund"); paso=await pg.evaluate("wiz.step"); aviso=await pg.evaluate(TOAST)
        r={'data_v':dv,'campo':campo,'ahorro_antes':fund0,'ahorro':f,'paso':paso,'aviso':aviso,'errores':errs}
        res[str(W)]=r
        assert sin_e(dv) and sin_e(campo),r
        assert f==fund0 and paso==3 and aviso==NUM_BIG,r   # v7.116 · 6bu.4 (6bu.15, v750-4 l. 185): el ahorro al mes de ~5e21 pasa el tope al mes: `num_big` y no se guarda (antes: f>4.9e21)
        allerr+=errs; await ctx.close()
      R['arma_max']=res

    # 7 · «Ya pagué» con un mínimo de 1e21 ya guardado: el botón de Hoy trae data-amount «1e+21» y pTotal venía igual.
    #     Antes se guardaba un pago de ₡121. Ahora el campo dice el número entero y nunca se guarda ₡121.
    if quiero('pago'):
      res={}
      for W in ANCHOS:
        ctx,pg,errs=await nueva(W=W); await ejemplo(pg)
        # la deuda que todavía tiene «Ya pagué» este mes en Hoy (en el ejemplo, el Carro)
        did=await pg.evaluate("(document.querySelector('#view [data-action=pay]')||{dataset:{}}).dataset.id")
        assert did,'sin botón «Ya pagué» en Hoy'
        await pg.evaluate("id=>{const d=S.debts.find(x=>x.id===id);d.balance=5e21;d.min=1e21;S.debts.forEach(x=>{if(x.id!==id)x.balance=0;});S.payments=[];S.budget=mins()+100000;save();closeSheet(true);tab='today';render();}",did); await pg.wait_for_timeout(300)   # v7.59 (P6 a): con los pagos del ejemplo la tarjeta queda pendiente por lo que falta y su botón va antes; aquí solo importa el de la deuda de 1e21
        btn=await pg.evaluate("id=>{const b=[...document.querySelectorAll('#view [data-action=pay]')].find(x=>x.dataset.id===id);if(!b)return null;b.click();return b.dataset.amount;}",did)
        await pg.wait_for_timeout(400)
        assert btn is not None,'el botón «Ya pagué» desapareció con el mínimo de 1e21'
        campo=await pg.evaluate("$('pTotal').value"); n0=await pg.evaluate("S.payments.length")
        monto=await pg.evaluate("v=>Number(v)",btn)
        await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(700)
        nuevos=await pg.evaluate("S.payments.slice(%d).map(p=>p.total)"%n0)
        r={'data_amount':btn,'campo':campo,'pagos_nuevos':nuevos,'errores':errs}
        res[str(W)]=r
        # el repro de la verificación: una tarjeta (sin póliza) con el mínimo justo (1e21) → antes guardaba un pago de ₡121
        await pg.evaluate("()=>{const d=S.debts.find(x=>debtType(x)==='card');d.balance=5e21;d.min=1e21;save();closeSheet(true);shPay(d.id,dueMin(d));}"); await pg.wait_for_timeout(400)
        campo2=await pg.evaluate("$('pTotal').value"); n1=await pg.evaluate("S.payments.length")
        await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(700)
        nuevos2=await pg.evaluate("S.payments.slice(%d).map(p=>p.total)"%n1)
        r['tarjeta_minimo_justo']={'campo':campo2,'pagos_nuevos':nuevos2}
        assert monto>=1e21,r
        assert sin_e(campo) and await pg.evaluate("v=>Number(v.replace(/,/g,''))",campo)==monto,r
        assert all(x==monto for x in nuevos),r   # se guarda el número que se ve, o no se guarda; nunca ₡121
        assert sin_e(campo2) and await pg.evaluate("v=>Number(v.replace(/,/g,''))",campo2)==1e21,r
        assert all(x==1e21 for x in nuevos2),r
        allerr+=errs; await ctx.close()
      R['pago']=res

    # 8 · Control: los números de siempre se ven igual que en v7.50 (String(v)) en todos los campos que se llenan solos,
    #     también con 3 decimales (36,485): el arreglo no redondea nada que no viniera con «e».
    if quiero('normales'):
      ctx,pg,errs=await nueva(); await bienvenida(pg)
      await pg.evaluate("S.salary=950000;S.hours=173;S.essentials=400000.125;S.payday=15;S.fund.monthly=25000;S.fund.balance=0;S.debts=[{id:'dn',name:'Tarjeta',type:'loan',onb:false,balance:620000.5,apr:36.485,min:45000,due:10,ins:1250.25}];S.yearly=[{id:'yn',name:'Marchamo',amount:210000,month:12}];S.budget=60000;S.planDone=true;save();render()")
      await pg.wait_for_timeout(300)
      vistos={}
      async def campos(abrir,ids):
        await pg.evaluate("closeSheet(true);"+abrir); await pg.wait_for_timeout(350)
        for i in ids: vistos[i]=await pg.evaluate("i=>$(i)?$(i).value:null",i)
      for i in ['sSal','sHrs','sEss','sPay','sFund']: await campos("shIng(true)" if i=='sSal' else f"shSettings('{i}')",[i])   # 16a (6l Q): cada dato en su hoja chica; v7.66 · spec 6o.2 b: el del ingreso, detrás de «Cambiar» (shIng(true))
      await campos("shEss()",['eEss'])
      # con más de 2 decimales tampoco cambia nada: se ve igual y Guardar sin tocar no lo redondea
      await pg.click('[data-action=ess-save]'); await pg.wait_for_timeout(400)
      vistos['ess_guardado_sin_tocar']=await pg.evaluate("S.essentials")
      await campos("shBudget()",['bAmt'])
      await campos("shDebt('dn')",['dBal','dApr','dMin','dDue','dIns'])
      await campos("shPay('dn','45000')",['pTotal','pInt','pIns'])
      await campos("shYearly('yn')",['yAmt'])
      await campos("shFund('add')",['fAmt'])
      # v7.59 (U2): «Intereses incluidos» trae el interés del mes: ₡620,000.5 al 36,485 % = 18850,6 → ₡18,851 (Math.round); el resto de los campos, igual que antes
      espera={'sSal':'950,000','sHrs':'40','sEss':'400,000.125','sPay':'15','sFund':'25,000','eEss':'400,000.125','bAmt':'15,000','dBal':'620,000.5','dApr':'36.485','dMin':'45,000','dDue':'10','dIns':'1,250.25','pTotal':'45,000','pInt':'18,851','pIns':'1,250.25','yAmt':'210,000','fAmt':'','ess_guardado_sin_tocar':400000.125}   # 6l M (v7.60): los montos con coma de miles; las tasas y los días, como siempre
      # Armá tu plan: lo de más y el ahorro al mes, como vienen de lo guardado
      await al_paso(pg,2); vistos['wBudget']=await pg.evaluate("$('wBudget').value"); espera['wBudget']=await pg.evaluate("amtIn(wiz.more)")
      await al_paso(pg,3); vistos['wFund']=await pg.evaluate("$('wFund').value"); espera['wFund']='25,000'
      await pg.evaluate("closeSheet(true);wiz=null;render()"); await pg.wait_for_timeout(200)
      # bienvenida: el monto que ya habías puesto, al volver con Atrás
      ctx2,pg2,e2=await nueva()
      await pg2.click('[data-action=onb-next]'); await pg2.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg2.wait_for_timeout(300); await pg2.click('[data-action=onb-skip]'); await pg2.wait_for_timeout(300)
      await pg2.fill('#onbIn','3.500.000'); await pg2.click('[data-action=onb-next]'); await pg2.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg2.wait_for_timeout(300)
      await pg2.click('[data-action=onb-back]'); await pg2.wait_for_timeout(300)
      vistos['onbIn']=await pg2.evaluate("$('onbIn').value"); espera['onbIn']='3,500,000'
      # y si todavía no habías puesto nada, el campo sale vacío (no «0»)
      await pg2.evaluate("onbData.debt=0;render()"); await pg2.wait_for_timeout(250)
      vistos['onbIn_vacio']=await pg2.evaluate("$('onbIn').value"); espera['onbIn_vacio']=''
      R['normales']={'vistos':vistos,'espera':espera,'errores':errs+e2}
      assert vistos==espera,{k:(vistos.get(k),espera[k]) for k in espera if vistos.get(k)!=espera[k]}
      allerr+=errs+e2; await ctx.close(); await ctx2.close()

    # 9 · unión con el prototipo (spec 6l, compra a cuotas): «cuántas cuotas quedan» es un campo nuevo que también se llena solo,
    #     al editar en Armá tu plan (wizFill, #wLeft) y en la hoja de la deuda (#dLeft). Con 1e21 cuotas tampoco «1e+21»;
    #     y una compra normal sigue diciendo «6», como String().
    if quiero('cuotas'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      res={}
      for nom,bal,mn,esp in (('grande',1e21,1,1e21),('normal',60000,10000,6)):
        await pg.evaluate("([b,m])=>{S.debts=S.debts.filter(d=>d.id!=='dq');S.debts.push({id:'dq',name:'Tele',type:'cuotas',onb:false,balance:b,apr:0,min:m,due:5,ins:0});save();closeSheet(true);wiz=null;render();}",[bal,mn]); await pg.wait_for_timeout(250)
        await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(250); await pg.click('#view [data-action=wiz-next]'); await pg.wait_for_timeout(300)
        i=await pg.evaluate("wiz.debts.findIndex(d=>d.id==='dq')"); assert i>=0,'la compra a cuotas no está en Armá tu plan'
        await pg.click(f'#view .wz-item [data-action=wiz-edit][data-i="{i}"]'); await pg.wait_for_timeout(300)
        wl=await pg.evaluate("$('wLeft').value")
        await pg.evaluate("closeSheet(true);wiz=null;render();shDebt('dq')"); await pg.wait_for_timeout(350)
        dl=await pg.evaluate("$('dLeft').value")
        res[nom]={'wLeft':wl,'dLeft':dl}
        assert sin_e(wl) and sin_e(dl) and cerca(await pg.evaluate("v=>Number(v.replace(/,/g,''))",wl),esp) and cerca(await pg.evaluate("v=>Number(v.replace(/,/g,''))",dl),esp),(nom,res[nom])
        if nom=='normal': assert wl=='6' and dl=='6',(nom,res[nom])
        await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(200)
      R['cuotas']=res; res['errores']=errs
      allerr+=errs; await ctx.close()

    R['errores']=allerr
    assert not allerr,allerr
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
