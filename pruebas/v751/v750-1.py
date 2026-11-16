import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
PRES=_os.environ.get('PRES') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','borradores','presupuesto.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · V750-1: los emojis compuestos (familia, persona con compu, corazón en llamas, bandera arcoíris) llevan U+200D, el «pegamento» que los une.
# v7.50 lo borraba en cleanName e icsEsc (app/index.html) y en cleanName de app/presupuesto.html, y el emoji se partía
# en tu nombre, las deudas, los gastos del año, el .ics y el CSV. Esta prueba falla con v7.50 y pasa con v7.51.
# También revisa que lo de v7.50 se siga quitando: caracteres de control, U+202E, U+200B, U+200C, U+200E y U+200F.
# Usa assert, reloj fijo e imprime JSON. SOLO=bienvenida corre un caso.
# Unión con el prototipo (spec 6l F2): «¿Cómo te gustaría que te llame?» ya no es un paso de la bienvenida; es la tarjeta
# chica de Hoy (#hName, Enter guarda), que sale una vez al llegar. El caso «bienvenida» escribe ahí el nombre con el emoji.
import asyncio,json
from playwright.async_api import async_playwright
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes
SOLO=_os.environ.get('SOLO')
NOMBRE='Vale 👩\u200D👧'; DEUDA='Préstamo 👨\u200D👩\u200D👧'; ANUAL='Cumple de 👩\u200D💻'
EMOJIS=['👨\u200D👩\u200D👧','👩\u200D💻','❤\uFE0F\u200D🔥','🏳\uFE0F\u200D🌈']
cp=lambda s:' '.join('U+%04X'%ord(c) for c in s if ord(c)>0x2000)

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,H=844,url=APP,clock='2026-10-01T10:00:00-06:00'):
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,locale='es-CR',accept_downloads=True); pg=await ctx.new_page(); errs=[]
      await pg.clock.install(time=clock)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(url); await pg.wait_for_timeout(400); return ctx,pg,errs
    async def con_emojis(pg):
      # datos que ya traen el emoji entero (un respaldo de v7.49 o el otro teléfono), después de la bienvenida
      await pg.evaluate("onbData.debt=900000;onbData.pay=60000;onbData.sal=700000;onbStep=6;render()")   # v7.66 · spec 6o.3 b: la revelación es el paso 6 (el 5 es la pregunta de horas)
      await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(150); await pg.click('#tourSkip'); await pg.wait_for_timeout(300)
      await pg.evaluate("(a)=>{S.name=a[0];S.debts=[{id:'dz',name:a[1],type:'loan',onb:false,balance:900000,apr:20,min:45000,due:12,ins:0}];S.yearly=[{id:'yz',name:a[2],amount:60000,month:5}];S.planDone=true;S.budget=60000;S.toured=true;save();render();}",[NOMBRE,DEUDA,ANUAL])
      await pg.wait_for_timeout(300)
    async def hasta_final(pg):
      for _ in range(10):
        acts=await pg.evaluate("[...document.querySelectorAll('#view [data-action]')].map(e=>e.dataset.action)")
        if 'wiz-finish' in acts: await pg.click('[data-action=wiz-finish]'); await pg.wait_for_timeout(500); return
        if 'wiz-choose' in acts:
          if await pg.evaluate("!!document.querySelector('.wz-opt.sel')"): await pg.click('.wz-opt.sel .wz-opt-t')
          else: pass   # v7.58 · D5: ya no hay fila-puerta; el botón de abajo elige
          await pg.click('[data-action=wiz-choose]')
        elif 'wiz-next' in acts: await pg.click('#view [data-action=wiz-next]')
        else: raise AssertionError(('wizard sin salida',acts,await pg.evaluate("wiz&&wiz.step")))
        await pg.wait_for_timeout(250)
      raise AssertionError('wizard no termina')
    def quiero(k): return not SOLO or SOLO==k
    allerr=[]

    # 1 · bienvenida: «¿Cómo te gustaría que te llame?» con un emoji compuesto, a 390 y 320 px
    if quiero('bienvenida'):
      for W in (390,320):
        ctx,pg,errs=await nueva(W=W)
        await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(300); await pg.click('#onbName'); await pg.keyboard.insert_text(NOMBRE); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(400)
        for v in ('4.000.000','150.000','700.000'):
          await pg.fill('#onbIn',v); await pg.select_option('#onbDay', '15') if await pg.locator('#onbDay').count() else None; await pg.keyboard.press('Enter'); await pg.wait_for_timeout(350)
        await pg.click('[data-action=onb-h-skip]'); await pg.wait_for_timeout(350)   # v7.66 · spec 6o.3 (U6): la pregunta de horas; «No sé» = 40 h (173 al mes)
        await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(300)
        if await pg.evaluate("tourI>=0"): await pg.evaluate("endTour()")
        await pg.wait_for_timeout(200)
        await pg.wait_for_timeout(300)
        r=R['bienvenida_%d'%W]={'nombre':cp(await pg.evaluate("S.name")),'saludo':await pg.evaluate("document.querySelector('#view h1').innerText"),
          'sin_desborde':await pg.evaluate("document.documentElement.scrollWidth<=innerWidth")}
        await pg.reload(); await pg.wait_for_timeout(500)
        r['saludo_al_recargar']=await pg.evaluate("document.querySelector('#view h1').innerText")
        assert r['nombre']==cp(NOMBRE) and r['saludo']=='Hola, '+NOMBRE and r['saludo_al_recargar']=='Hola, '+NOMBRE and r['sin_desborde'],r
        allerr+=errs; await ctx.close()

    # 2 · Ajustes: cambiar solo el día de pago no toca tu nombre
    if quiero('ajustes'):
      ctx,pg,errs=await nueva(); await con_emojis(pg)
      await pg.click('[data-action=settings]'); await pg.wait_for_timeout(300); await pg.click('#view .door[data-k=pay]'); await pg.wait_for_timeout(400)   # 16a (6l Q): la hoja chica del día de pago
      await pg.select_option('#sPay','20'); await pg.click('[data-action=set-save]'); await pg.wait_for_timeout(400); await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(300)
      r=R['ajustes_solo_dia']={'nombre':cp(await pg.evaluate("S.name")),'dia':await pg.evaluate("S.payday"),'saludo':await pg.evaluate("document.querySelector('#view h1').innerText")}
      assert r['nombre']==cp(NOMBRE) and r['dia']==20 and r['saludo']=='Hola, '+NOMBRE,r
      allerr+=errs; await ctx.close()

    # 3 · Armá tu plan: cambiar solo la cuota de una deuda no le parte el nombre (y eso es lo que viaja al otro teléfono)
    if quiero('arma'):
      ctx,pg,errs=await nueva(); await con_emojis(pg)
      await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(300); await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(300)
      await pg.click('[data-action=wiz-edit][data-i="0"]'); await pg.wait_for_timeout(200); await pg.fill('#wMin','46.000'); await pg.click('[data-action=wiz-add]'); await pg.wait_for_timeout(300)
      r=R['arma_solo_cuota']={'en_el_paso':cp(await pg.evaluate("wiz.debts[0].name"))}
      await hasta_final(pg)
      r['guardado']=cp(await pg.evaluate("S.debts.find(d=>d.id==='dz').name")); r['cuota']=await pg.evaluate("S.debts.find(d=>d.id==='dz').min")
      await pg.click('#nav [data-tab=today]'); await pg.wait_for_timeout(400)
      r['hoy_lo_muestra_entero']=await pg.evaluate("(n)=>document.querySelector('#view').innerText.includes(n)",DEUDA)
      assert r['en_el_paso']==cp(DEUDA) and r['guardado']==cp(DEUDA) and r['cuota']==46000 and r['hoy_lo_muestra_entero'],r
      allerr+=errs; await ctx.close()

    # 4 · Deudas: una deuda nueva y un gasto del año nuevo escritos con el emoji
    if quiero('nuevas'):
      ctx,pg,errs=await nueva(); await con_emojis(pg)
      await pg.evaluate("shDebt('')"); await pg.wait_for_timeout(300)
      await pg.fill('#dName',DEUDA); await pg.fill('#dBal','100.000'); await pg.fill('#dApr','10'); await pg.fill('#dMin','10.000'); await pg.select_option('#dDue','3')
      await pg.click('[data-action=debt-save]'); await pg.wait_for_timeout(400)
      await pg.evaluate("shYearly('')"); await pg.wait_for_timeout(300)
      await pg.fill('#yName',ANUAL); await pg.fill('#yAmt','80.000'); await pg.click('[data-action=yearly-save]'); await pg.wait_for_timeout(400)
      r=R['nuevas']={'deuda':cp(await pg.evaluate("S.debts[S.debts.length-1].name")),'anual':cp(await pg.evaluate("S.yearly[S.yearly.length-1].name"))}
      assert r['deuda']==cp(DEUDA) and r['anual']==cp(ANUAL),r
      allerr+=errs; await ctx.close()

    # 5 · calendario (.ics) y CSV con datos que ya traen el emoji
    if quiero('ics_csv'):
      ctx,pg,errs=await nueva(); await con_emojis(pg)
      await pg.evaluate("S.payments=[{id:'pz',debt:'dz',date:'2026-10-01',total:45000,interest:15000,ins:0}];save()")
      r=R['ics_csv']={'ics':await pg.evaluate("(n)=>(remindersICS()||'').replace(/\\r\\n /g,'').includes(n)",DEUDA),'csv':await pg.evaluate("(n)=>csv().includes(n)",DEUDA)}
      assert r['ics'] and r['csv'],r
      allerr+=errs; await ctx.close()

    # 6 · lo que v7.50 quitaba y se sigue quitando; los emojis compuestos quedan enteros
    if quiero('limpieza'):
      ctx,pg,errs=await nueva()
      r=R['limpieza']=await pg.evaluate(r"""(E)=>{const malo='\u202EAna\u0000\u0007\u200B\u200C\u200E\u200F\u2066\u202A';
        const ics=icsEsc(malo);
        return {cleanName_quita:cleanName(malo)==='Ana',ics_quita:!/[\u0000-\u0008\u000B-\u001F\u007F\u200B\u200C\u200E\u200F\u202A-\u202E\u2066-\u2069]/.test(ics)&&ics.includes('Ana'),
          cleanName_emojis:E.map(e=>cleanName('x '+e)==='x '+e),icsEsc_emojis:E.map(e=>icsEsc('x '+e)==='x '+e)};}""",EMOJIS)
      assert r['cleanName_quita'] and r['ics_quita'] and all(r['cleanName_emojis']) and all(r['icsEsc_emojis']),r
      allerr+=errs; await ctx.close()

    # 7 · borrador del presupuesto (app/presupuesto.html): nombre, concepto y CSV
    if quiero('presupuesto'):
      ctx,pg,errs=await nueva(url=PRES)
      await pg.click('[data-a=example]'); await pg.click('[data-a=tab][data-t=build]'); await pg.wait_for_timeout(150)
      await pg.evaluate("OPEN=D.g.casa[0].id;render()"); await pg.wait_for_timeout(150)
      await pg.fill('#n1',NOMBRE); await pg.press('#n1','Tab'); await pg.wait_for_timeout(150)
      await pg.evaluate("OPEN=D.g.casa[0].id;render()"); await pg.wait_for_timeout(150)
      await pg.fill('.row[data-id="'+await pg.evaluate("D.g.casa[0].id")+'"] input[data-f=nombre]',DEUDA); await pg.keyboard.press('Tab'); await pg.wait_for_timeout(150)
      r=R['presupuesto']={'n1':cp(await pg.evaluate("D.n1")),'concepto':cp(await pg.evaluate("D.g.casa[0].nombre")),
        'funciones':await pg.evaluate(r"""(E)=>[...E.map(e=>cleanName('x '+e)==='x '+e),cut('Vale \u{1F469}\u200D\u{1F467}',20)==='Vale \u{1F469}\u200D\u{1F467}',cleanName('\u202EAna\u0000\u200B\u200F')==='Ana']""",EMOJIS)}
      await pg.click('[data-a=tab][data-t=result]'); await pg.wait_for_timeout(200)
      async with pg.expect_download() as d: await pg.click('[data-a=csv]')
      raw=open(await (await d.value).path(),'rb').read().decode('utf-8-sig')
      r['csv_nombre']=NOMBRE in raw; r['csv_concepto']=DEUDA in raw
      assert r['n1']==cp(NOMBRE) and r['concepto']==cp(DEUDA) and all(r['funciones']) and r['csv_nombre'] and r['csv_concepto'],r
      allerr+=errs; await ctx.close()

    R['errores_consola']=allerr
    assert not allerr,allerr
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
