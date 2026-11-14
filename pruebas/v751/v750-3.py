import os as _os
_RAIZ=_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app'))
APP=_os.environ.get('APP') or 'file://'+_os.path.join(_RAIZ,'index.html')
PRES=_os.environ.get('PRES') or 'file://'+_os.path.join(_RAIZ,'..','borradores','presupuesto.html')
CHROME=_os.environ.get('CHROME') or None
# v7.51 · V750-3 · un invisible pegado junto a un monto (U+200E de WhatsApp, U+202A/202C de Android, U+200B, U+2066/2069, U+00AD)
# ya no divide entre mil. Antes «₡950.000» + U+200E de salario daba ₡950, «a ₡5 la hora», y regalaba h40–h2076 para siempre.
# Cada caso falla con v7.50. SOLO=num|salario|pago|presupuesto corre uno. Usa assert, reloj fijo; imprime JSON.
import asyncio,json
from playwright.async_api import async_playwright
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes
SOLO=_os.environ.get('SOLO')
INVISIBLES={'U+00AD':'\u00ad','U+200B':'\u200b','U+200C':'\u200c','U+200D':'\u200d','U+200E':'\u200e','U+200F':'\u200f',
 'U+202A':'\u202a','U+202B':'\u202b','U+202C':'\u202c','U+202D':'\u202d','U+202E':'\u202e','U+2060':'\u2060',
 'U+2066':'\u2066','U+2067':'\u2067','U+2068':'\u2068','U+2069':'\u2069','U+FEFF':'\ufeff'}
MODOS=('fill','type','paste'); ANCHOS=(390,320)
LRM='\u200e'

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,H=844,url=APP,clock='2026-09-30T10:00:00-06:00'):
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,locale='es-CR',timezone_id='America/Costa_Rica')
      await ctx.grant_permissions(['clipboard-read','clipboard-write'])
      pg=await ctx.new_page(); errs=[]
      await pg.clock.install(time=clock)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(url); await pg.wait_for_timeout(400); return ctx,pg,errs
    async def bienvenida(pg):
      await pg.evaluate("onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;onbStep=6;render()")   # v7.66 · spec 6o.3 b: la revelación es el paso 6 (el 5 es la pregunta de horas)
      await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(150); await pg.click('#tourSkip'); await pg.wait_for_timeout(300)
    async def ejemplo(pg):
      await pg.evaluate("loadDemo('base');S.toured=true;save();render()"); await pg.wait_for_timeout(300)
    async def poner(pg,sel,v,modo):
      if modo=='fill': await pg.fill(sel,v)
      elif modo=='type':
        await pg.click(sel); await pg.keyboard.press('Control+A'); await pg.keyboard.press('Delete'); await pg.keyboard.type(v)
      else:
        await pg.evaluate("v=>navigator.clipboard.writeText(v)",v)
        await pg.click(sel); await pg.keyboard.press('Control+A'); await pg.keyboard.press('Control+V')
      await pg.wait_for_timeout(60)
    async def hora(pg):
      # v7.64 (spec 6m.1 g): «a ₡X la hora de trabajo» (hours_sub) se fue de Hoy con la tarjeta de horas. La hora de trabajo se lee de dos lados: las horas de la deuda en la cajita de Hoy
      # (el número final del carrete, data-roll: deuda ÷ hora) y la hora misma (salario ÷ 173, redondeada). Con ₡950 en vez de ₡950.000 la hora sería ₡5 y las horas se multiplicarían por 1000
      return await pg.evaluate("[(document.querySelector('#hoursCard [data-roll]')||{dataset:{}}).dataset.roll||'',String(Math.round(hourly()))]")
    def quiero(k): return not SOLO or SOLO==k
    allerr=[]

    # num(): cada invisible antes, después, alrededor y en medio del monto da lo mismo que sin él; lo que ya leía bien sigue igual (a4, v7.25)
    if quiero('num'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      LEER="v=>{const i=document.createElement('input');i.id='tNum';i.value=v;document.body.appendChild(i);const r=num('tNum');i.remove();return r;}"
      malos={}
      for nombre,ch in INVISIBLES.items():
        for forma,v in (('despues','₡950.000'+ch),('antes',ch+'150.000'),('alrededor',ch+'¢150.000'+ch),('en_medio','1'+ch+'.450.000'),('decimal','₡60.000,50'+ch)):
          r=await pg.evaluate(LEER,v); esp={'despues':950000,'decimal':60000.5,'en_medio':1450000}.get(forma,150000)
          if r!=esp: malos[nombre+'_'+forma]=r
      R['num_invisibles_malos']=malos
      assert not malos,malos
      # Android: «150.000» entre U+202A y U+202C; WhatsApp: «₡150.000» + U+200E; aislamiento: U+2066 … U+2069; guion suave U+00AD
      R['num_reales']=[await pg.evaluate(LEER,v) for v in ('\u202a150.000\u202c','₡150.000'+LRM,'\u2066150.000\u2069','150.000\u00ad')]
      assert R['num_reales']==[150000]*4,R['num_reales']
      control={}
      for v,esp in (('¢150.000',150000),('₡150.000',150000),('150.000',150000),('₡60.000,50',60000.5),('36,48',36.48),('36.48',36.48),('¢ 50.000',50000),('150 000',150000),('¢150.000\ufeff',150000),('1.450.000',1450000),('127,500.00',127500),('',0),('abc',0)):
        control[v]=await pg.evaluate(LEER,v)
        assert control[v]==esp,(v,control[v],esp)
      R['num_control']=control
      allerr+=errs; await ctx.close()

    # Ajustes → Salario: «₡950.000» + U+200E no baja el salario a ₡950 ni regala stickers de horas (fill, type y pegar; 390 y 320)
    if quiero('salario'):
      R['salario']={}
      for W in ANCHOS:
        for modo in MODOS:
          ctx,pg,errs=await nueva(W=W); await bienvenida(pg)
          did=await pg.evaluate("S.debts[0].id")
          await pg.evaluate("d=>shPay(d,0)",did); await pg.wait_for_timeout(300); await pg.fill('#pTotal','180000'); await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(700)
          await pg.evaluate("closeSheet(true);tab='today';render()"); await pg.wait_for_timeout(400)
          h0=await hora(pg); e0=await pg.evaluate("(S.earned||[]).slice()")
          await pg.evaluate("shSettings('sSal')"); await pg.wait_for_timeout(300)   # 16a (6l Q)
          await pg.click('[data-action=ing-edit]'); await pg.wait_for_timeout(350)   # v7.66 · spec 6o.2 b: el campo, detrás de «Cambiar»
          await poner(pg,'#sSal','₡950.000'+LRM,modo)
          campo=await pg.evaluate("$('sSal').value")
          await pg.click('[data-action=ing-save]'); await pg.wait_for_timeout(600)   # v7.66 · «Guardar» de la hoja del ingreso
          await pg.evaluate("closeSheet(true);tab='today';render()"); await pg.wait_for_timeout(400)
          sal=await pg.evaluate("S.salary"); h1=await hora(pg); e1=await pg.evaluate("(S.earned||[]).slice()")
          await pg.reload(); await pg.wait_for_timeout(500)
          e2=await pg.evaluate("(S.earned||[]).slice()"); sal2=await pg.evaluate("S.salary")
          r={'campo':repr(campo),'salario':sal,'hoy_antes':h0,'hoy_despues':h1,'stickers_antes':e0,'stickers_despues':e1,'recargar':e2,'salario_recargar':sal2}
          R['salario'][f'{W}_{modo}']=r
          assert campo=='950,000',r   # 6l M (v7.60): el campo ya no guarda el invisible pegado; lo muestra con coma de miles y la app lo lee entero (el salario de abajo)
          assert sal==950000 and sal2==950000,r
          assert h0[0] and h1==h0 and int(h1[1])==round(950000/173) and int(h1[1])>5000,r   # v7.64: la hora sigue en ₡5,491 y las horas de la cajita no cambian
          assert e1==e0 and e2==e0 and not any(x in e1 for x in ('h40','h173','h346','h519','h1038','h2076')),r
          allerr+=errs; await ctx.close()

    # Ya pagué: «₡150.000» + U+200E guarda 150.000, no 150 (fill, type y pegar; 390 y 320)
    if quiero('pago'):
      R['pago']={}
      for W in ANCHOS:
        for modo in MODOS:
          ctx,pg,errs=await nueva(W=W); await ejemplo(pg)
          bal0=await pg.evaluate("S.debts.find(d=>d.id==='d1').balance")
          await pg.evaluate("shPay('d1',0)"); await pg.wait_for_timeout(300)
          await poner(pg,'#pTotal','₡150.000'+LRM,modo)
          campo=await pg.evaluate("$('pTotal').value")
          await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(700)
          r=await pg.evaluate("({n:S.payments.length,total:S.payments[S.payments.length-1].total,bal:S.debts.find(d=>d.id==='d1').balance})")
          r['campo']=repr(campo); r['bal_antes']=bal0
          R['pago'][f'{W}_{modo}']=r
          assert r['campo']==repr('150,000') and r['total']==150000,r   # 6l M (v7.60): el campo se ve con coma y sin el invisible
          allerr+=errs; await ctx.close()

    # Presupuesto (borrador): numD lee igual; y escribir el monto en una fila guarda 400.000, no 400
    if quiero('presupuesto'):
      ctx,pg,errs=await nueva(url=PRES)
      vals=['₡150.000'+LRM,'150.000\u200b','\u2066150.000\u2069','\u202a150.000\u202c','150.000\u00ad','¢150.000\u2060']
      R['presupuesto_numD']=await pg.evaluate("vs=>vs.map(v=>numD(v))",vals)
      assert R['presupuesto_numD']==[150000]*len(vals),R['presupuesto_numD']
      R['presupuesto_control']=await pg.evaluate("[num('45000,50'),num('127,500.00'),num('60.000'),num('1.450.000'),num('₡ 215,000'),num(''),numD('33,5')]")
      assert R['presupuesto_control']==[45001,127500,60000,1450000,215000,0,33.5],R['presupuesto_control']
      await pg.click('[data-a=example]'); await pg.click('[data-a=tab][data-t=build]'); await pg.wait_for_timeout(150)
      await pg.click('button.line >> nth=2'); await pg.wait_for_timeout(150)
      await pg.fill('.row input[data-f=monto]','₡400.000'+LRM); await pg.click('.row [data-a=open]'); await pg.wait_for_timeout(150)
      R['presupuesto_fila']=await pg.evaluate("D.g.casa[0].monto")
      assert R['presupuesto_fila']==400000,R['presupuesto_fila']
      allerr+=errs; await ctx.close()

    R['errores_consola']=allerr
    assert not allerr,allerr
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
