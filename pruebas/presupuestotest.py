import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','presupuesto.html'))
if not _os.path.exists(APP[7:]):
    print('SALTADO presupuestotest: no hay app/presupuesto.html (se quitó de la beta, spec 6l U1)'); raise SystemExit(0)
CHROME=_os.environ.get('CHROME') or None
# Borrador del presupuesto (spec 6k): los arreglos sin decisión de la revisión del 2026-09-29 (usa assert).
# Montos con decimales como la app; el primer toque después de escribir funciona; un solo porcentaje; «Empezar con mis números» como la app;
# opción elegida visible y anunciada; a 320 px en una columna; etiquetas; abrir trae a la vista; CSV sin fórmulas; borrador viejo.
# Tanda 2 (ronda de cierre): al salir de un campo todo queda al día sin re-dibujar (R1–R4), la parte de cada uno en pareja se redondea
# una vez (Y1), porcentajes de «Otro» (N1–N3), etiqueta del campo gris (B4), fila abierta o nueva a la vista (N5, Y2), total del grupo (N6).
import asyncio,json
from playwright.async_api import async_playwright

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,tema='light',H=700):
      ctx=await b.new_context(viewport={'width':W,'height':H},color_scheme=tema,accept_downloads=True)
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
    # tanda 2: al salir de un campo, lo que depende de él queda al día sin re-dibujar
    ctx,pg,errs=await nueva()
    await pg.click('[data-a=example]');await pg.wait_for_timeout(150)
    await pg.evaluate("D.reparto='otro';D.pct1=50;save();tab='result';render()");await pg.wait_for_timeout(100)
    await pg.fill('#pct1','30');await pg.press('#pct1','Tab');await pg.wait_for_timeout(100)
    R['r1_otro_se_pone_al_dia']=await pg.evaluate("$('pct2').value")=='70'
    R['b4_campo_gris_con_etiqueta']=await pg.evaluate("(()=>{const l=document.querySelector('label[for=pct2]');return !!l&&l.textContent.includes('Luis')})()")
    await pg.evaluate("D.pct1=64.1;save();render()")
    R['n1_sin_basura_de_coma']=await pg.evaluate("$('pct2').value")=='35.9'
    await pg.evaluate("D.pct1=33.5;save();render()")
    R['n2_porcentajes_suman_100']=sum(await pg.evaluate("[...document.querySelectorAll('#pairOut .pp .card tr:nth-child(3) td:first-child')].map(td=>+td.textContent.match(/(\\d+) %/)[1])"))==100
    await pg.evaluate("D.pct1=70;save();render()")
    await pg.click('#pct1');await pg.press('#pct1','End');await pg.press('#pct1','Backspace');await pg.press('#pct1','Backspace');await pg.press('#pct1','Tab');await pg.wait_for_timeout(100)
    R['n3_vacio_no_cambia']=await pg.evaluate("[D.pct1,$('pct1').value]")==[70,'70']
    # Y1: mitad y mitad de ₡44,399 entre dos que ganan ₡100,000: nada se va por ₡1
    R['y1_partes_enteras']=await pg.evaluate("""(()=>{D.pareja=true;D.n1='Ana';D.n2='Luis';D.ing=[{id:'a',quien:1,nombre:'A',monto:100000,cada:'mes',dia:30},{id:'b',quien:2,nombre:'B',monto:100000,cada:'mes',dia:30}];
      Object.keys(D.g).forEach(k=>D.g[k]=[]);D.anuales=[];D.g.casa=[{id:'c',nombre:'Alquiler',monto:44399,de:0,paga:1,q:'1'}];D.reparto='mitad';save();tab='result';render();
      const C=calc(),n=e=>+e.textContent.replace(/[^0-9-]/g,''),queda=[...document.querySelectorAll('#pairOut .pp tr.total td:last-child')].map(n),parte=[...document.querySelectorAll('#pairOut .pp .card tr:nth-child(3) td:last-child')].map(n).map(Math.abs);
      return C.part.join()==='22200,22199'&&parte.join()==='22200,22199'&&queda.join()==='77800,77801'&&queda[0]+queda[1]===C.left&&$('pairLine').textContent.includes('Ana ₡22,200 y Luis ₡22,199');})()""")
    # R2: cambiar un gasto del año pone al día la fila automática y el total de Ahorro
    await pg.evaluate("D=example();tab='build';OPEN=D.anuales[2].id;save();render()")
    fid=await pg.evaluate("'#f-'+D.anuales[2].id+'-m'")
    await pg.fill(fid,'240000');await pg.press(fid,'Tab');await pg.wait_for_timeout(100)
    R['r2_fila_automatica_y_total']=await pg.evaluate("""(()=>{const g=document.querySelector('.grp[data-grp=ahorro]'),n=e=>+e.textContent.replace(/[^0-9]/g,''),tot=n(g.querySelector('.grp-h .hint')),filas=[...g.querySelectorAll('.line .amt')].map(n);
      return tot===filas.reduce((a,b)=>a+b,0)&&n(document.querySelector('[data-auto] .amt'))===yearMonthly();})()""")
    # R3: cambiar un nombre lo cambia en etiquetas, subtítulos y menús
    await pg.evaluate("OPEN=D.g.casa[0].id;render()")
    await pg.fill('#n1','Sofía');await pg.press('#n1','Tab');await pg.wait_for_timeout(100)
    R['r3_nombre_en_todos_lados']=await pg.evaluate("""document.querySelector('label[for=agui1]').textContent==='Sofía'&&![...document.querySelectorAll('#view small')].some(s=>s.textContent.includes('Ana'))&&[...document.querySelectorAll('select[data-f=de] option[value="1"]')].every(o=>o.textContent==='Sofía')""")
    # R4: el campo muestra lo que se guardó
    mid=await pg.evaluate("'#f-'+D.g.casa[0].id+'-m'")
    await pg.fill(mid,'45000,50');await pg.press(mid,'Tab');await pg.wait_for_timeout(100)
    R['r4_campo_muestra_lo_guardado']=await pg.evaluate(f"[D.g.casa[0].monto,document.querySelector('{mid}').value]")==[45001,'45,001']
    # N6: el total del grupo suma las filas ya redondeadas
    await pg.evaluate("D.g.deudas=[{id:'x',nombre:'a',monto:20000.5,de:1,paga:1,q:'m'},{id:'y',nombre:'b',monto:15000.5,de:1,paga:1,q:'m'}];OPEN='';save();render()")
    R['n6_total_del_grupo']=await pg.evaluate("+document.querySelector('.grp[data-grp=deudas] .grp-h .hint').textContent.replace(/[^0-9]/g,'')===calc().d")
    R['errors_tanda2']=errs;await ctx.close()
    # N5 e Y2 a 320×568: una fila abierta o nueva queda debajo de las pestañas y con «Listo» a la vista
    ctx,pg,errs=await nueva(320,'light',568)
    await pg.click('[data-a=example]');await pg.click('[data-a=tab][data-t=build]');await pg.wait_for_timeout(150)
    await pg.click('.grp[data-grp=casa] button.line >> nth=0');await pg.wait_for_timeout(200)
    y=await pg.evaluate("(()=>{const b=document.querySelector('.grp[data-grp=comida] button.line'),t=document.querySelector('.tabs').getBoundingClientRect().bottom;scrollBy(0,b.getBoundingClientRect().top-t-2);return b.getBoundingClientRect().top})()")
    await pg.click('.grp[data-grp=comida] button.line >> nth=0');await pg.wait_for_timeout(250)
    R['n5_fila_abierta_bajo_las_pestanas']=await pg.evaluate("(()=>{const r=document.querySelector('.row').getBoundingClientRect(),t=document.querySelector('.tabs').getBoundingClientRect().bottom;return r.top>=t-1})()")
    await pg.evaluate("OPEN='';render();scrollTo(0,document.body.scrollHeight)");await pg.wait_for_timeout(100)
    await pg.evaluate("(()=>{const b=document.querySelector('[data-a=add][data-g=ahorro]');scrollBy(0,b.getBoundingClientRect().bottom-innerHeight+4)})()")
    await pg.click('[data-a=add][data-g=ahorro]');await pg.wait_for_timeout(250)
    R['y2_listo_a_la_vista']=await pg.evaluate("(()=>{const d=document.querySelector('.row .done').getBoundingClientRect(),r=document.querySelector('.row').getBoundingClientRect(),t=document.querySelector('.tabs').getBoundingClientRect().bottom;return d.bottom<=innerHeight&&r.top>=t-1})()")
    R['errors_n5']=errs;await ctx.close()
    # v7.50 · campos con letras y números raros (docs/investigacion/2026-09-30/campos, a13)
    ctx,pg,errs=await nueva(W=320)
    await pg.click('[data-a=example]');await pg.click('[data-a=tab][data-t=build]');await pg.wait_for_timeout(150)
    await pg.click('button.line >> nth=2');await pg.wait_for_timeout(150)
    antes=await pg.evaluate("D.g.casa[0].monto")
    await pg.fill('.row input[data-f=monto]','9'*400);await pg.click('[data-a=tab][data-t=result]');await pg.wait_for_timeout(200)
    R['a13_400_digitos_conserva']=await pg.evaluate("D.g.casa[0].monto")==antes
    R['a13_sin_infinito']=await pg.evaluate("!/∞|Infinity|NaN/.test(document.body.innerText)&&document.documentElement.scrollWidth<=320")
    R['a13_numD_null']=await pg.evaluate("[numD('9'.repeat(400)),num('¢150.000')]")==[None,150000]
    await pg.evaluate("D.g.casa[0].nombre='\u0000=1+1';D.g.casa[1]&&(D.g.casa[1].nombre='a\u202eb');save();render()")
    async with pg.expect_download() as d: await pg.click('[data-a=csv]')
    raw=open(await (await d.value).path(),'rb').read().decode('utf-8-sig')
    R['a13_csv_sin_control']=('\u0000' not in raw) and ('\u202e' not in raw) and ("'=1+1" in raw) and ('Infinity' not in raw) and ('NaN' not in raw)
    R['a13_cut_emoji']=await pg.evaluate(r"(()=>{const r=cut('a'+'\u{1F4B8}'.repeat(40),40);return Array.from(r).length===40&&!/[\uD800-\uDBFF]$/.test(r);})()")
    R['errors_a13']=errs;await ctx.close()
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
  bad=[k for k,v in R.items() if v is False or (k.startswith('errors') and v)]
  assert not bad,bad
asyncio.run(main())
