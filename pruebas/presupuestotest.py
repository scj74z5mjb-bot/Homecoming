import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','presupuesto.html'))
CHROME=_os.environ.get('CHROME') or None
# Borrador del presupuesto (spec 6k): los arreglos sin decisión de la revisión del 2026-09-29 (usa assert).
# Montos con decimales como la app; el primer toque después de escribir funciona; un solo porcentaje; «Empezar con mis números» como la app;
# opción elegida visible y anunciada; a 320 px en una columna; etiquetas; abrir trae a la vista; CSV sin fórmulas; borrador viejo.
import asyncio,json
from playwright.async_api import async_playwright

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,tema='light'):
      ctx=await b.new_context(viewport={'width':W,'height':700},color_scheme=tema,accept_downloads=True)
      pg=await ctx.new_page();errs=[]
      pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.clock.set_fixed_time('2026-09-29T10:00:00-06:00');await pg.goto(APP);await pg.wait_for_timeout(200)
      return ctx,pg,errs
    ctx,pg,errs=await nueva()
    # montos como la app
    R['num']=await pg.evaluate("[num('45000,50'),num('127,500.00'),num('60.000'),num('1.450.000'),num('₡ 215,000'),num(''),numD('33,5')]")==[45001,127500,60000,1450000,215000,0,33.5]
    # el primer toque después de escribir funciona («Listo» cierra y guarda)
    await pg.click('[data-a=example]');await pg.click('[data-a=tab][data-t=build]');await pg.wait_for_timeout(150)
    await pg.click('button.line >> nth=2');await pg.wait_for_timeout(150)
    await pg.fill('.row input[data-f=monto]','400.000,50');await pg.click('.row [data-a=open]');await pg.wait_for_timeout(150)
    R['first_tap']=await pg.evaluate("[D.g.casa[0].monto,document.querySelectorAll('.row').length]")==[400001,0]
    await pg.click('button.line >> nth=2');await pg.wait_for_timeout(150)
    await pg.fill('.row input[data-f=monto]','350000');await pg.click('[data-a=tab][data-t=result]');await pg.wait_for_timeout(150)
    R['first_tap_tab']=await pg.evaluate("tab")=='result'
    # un solo porcentaje con «Según lo que gana»
    R['one_pct']=(await pg.evaluate("(()=>{D.ing=[{id:'a',quien:1,nombre:'S',monto:350000,cada:'mes',dia:30},{id:'b',quien:2,nombre:'S',monto:650000,cada:'mes',dia:30}];Object.keys(D.g).forEach(k=>D.g[k]=[]);D.anuales=[];D.g.casa=[{id:'c',nombre:'Casa',monto:365000,de:0,paga:1,q:'1'}];D.reparto='ingreso';return splitLine(calc())})()")).startswith('Cada uno pone el 37 %')
    # «Otro» con decimales y el campo sin perder el toque
    await pg.evaluate("D=example();D.reparto='otro';save();tab='result';render()");await pg.wait_for_timeout(150)
    await pg.fill('#pct1','33,5');await pg.wait_for_timeout(100)
    R['pct_decimal_live']=await pg.evaluate("D.pct1===33.5&&document.getElementById('pairLine').textContent.includes('Ana pone el')")
    # la opción elegida se anuncia y se ve de noche
    R['aria_pressed']=await pg.evaluate("document.querySelector('[data-a=tab][data-t=result]').getAttribute('aria-pressed')==='true'&&document.querySelector('[data-a=rep-other]').getAttribute('aria-pressed')==='true'")
    # CSV: un nombre con = no se ejecuta como fórmula
    await pg.evaluate("D.g.casa[0].nombre='=HYPERLINK(1)';save();render()")
    async with pg.expect_download() as d: await pg.click('[data-a=csv]')
    raw=open(await (await d.value).path(),'rb').read().decode('utf-8-sig')
    R['csv_no_formula']="'=HYPERLINK(1)" in raw and ';=HYPERLINK' not in raw
    # etiquetas: cada campo abierto tiene su etiqueta
    await pg.evaluate("tab='build';OPEN=D.g.casa[0].id;render()");await pg.wait_for_timeout(100)
    R['labels']=await pg.evaluate("[...document.querySelectorAll('#view input:not([disabled]),#view select')].every(e=>e.id&&document.querySelector('label[for=\"'+e.id+'\"]'))")
    R['add_aria']=await pg.evaluate("[...document.querySelectorAll('[data-a=add]')].every(b=>b.getAttribute('aria-label').startsWith('Agregar en '))")
    R['errors']=errs;await ctx.close()
    # «Empezar con mis números» como la app: gastos del año de cada año pagados siguen; mínimo como lo cobra el banco
    ctx,pg,errs=await nueva()
    await pg.evaluate("""localStorage.setItem('homecoming.v7.proto',JSON.stringify({onboarded:true,salary:900000,payday:30,essentials:300000,budget:200000,
      debts:[{id:'d',name:'Tarjeta',balance:10000,apr:36,min:55500,due:5,ins:0},{id:'e',name:'Préstamo',balance:900000,apr:18,min:100000,due:20,ins:0}],
      fund:{balance:0,monthly:20000},yearly:[{id:'y1',name:'Marchamo',amount:210000,month:1,paid:true},{id:'y2',name:'Viaje',amount:120000,month:3,once:true,paid:true}],aguinaldo:900000}))""")
    await pg.goto(APP);await pg.wait_for_timeout(200);await pg.click('[data-a=mine]');await pg.wait_for_timeout(150)
    R['from_app']=await pg.evaluate("[D.anuales.map(a=>a.nombre).join(),yearMonthly(),D.g.deudas.map(r=>r.monto)]")==['Marchamo',17500,[10300,100000,89700]]
    R['errors_app']=errs;await ctx.close()
    # a 320 px: los campos de una fila en una columna, nada fuera; abrir trae la fila a la vista
    ctx,pg,errs=await nueva(320,'dark')
    await pg.click('[data-a=example]');await pg.click('[data-a=tab][data-t=build]');await pg.wait_for_timeout(150)
    await pg.evaluate("scrollTo(0,0)");await pg.click('#view .grp[data-grp=ahorro] button.line >> nth=0');await pg.wait_for_timeout(250)
    R['open_in_view']=await pg.evaluate("(()=>{const r=document.querySelector('.row').getBoundingClientRect();return r.top>=-1&&r.top<innerHeight})()")
    R['one_column_320']=await pg.evaluate("(()=>{const t=document.querySelector('.row .top');return getComputedStyle(t).gridTemplateColumns.split(' ').length===1&&document.documentElement.scrollWidth<=innerWidth})()")
    R['seg_night_visible']=await pg.evaluate("(()=>{const on=document.querySelector('.seg button.on'),off=document.querySelector('.seg button:not(.on)');return getComputedStyle(on).color!==getComputedStyle(off).color&&getComputedStyle(on).borderTopWidth==='1px'})()")
    R['errors_320']=errs;await ctx.close()
    # un borrador guardado viejo (sin campos nuevos) se completa y no deja la página en blanco
    ctx,pg,errs=await nueva()
    await pg.evaluate("localStorage.setItem('homecoming.v7.presupuesto-borrador',JSON.stringify({pareja:false,ing:[{id:'a',quien:1,nombre:'S',monto:500000,cada:'mes',dia:30}],g:{casa:[{id:'c',nombre:'Casa',monto:100000,de:1,paga:1,q:'1'}]}}))")
    await pg.goto(APP);await pg.wait_for_timeout(200)
    R['old_draft']=await pg.evaluate("Array.isArray(D.anuales)&&Array.isArray(D.g.ahorro)&&calc().left===400000&&document.querySelectorAll('.tabs button').length===4")
    R['errors_old']=errs;await ctx.close()
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
  bad=[k for k,v in R.items() if v is False or (k.startswith('errors') and v)]
  assert not bad,bad
asyncio.run(main())
