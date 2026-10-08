# Copia para el repo: la carpeta scratchpad de la sesión va en la variable de entorno SP (los guiones importan SP/rev-N/comun.py, copia en cierre/comun.py).
# A1 · prueba que puede fallar: en «Ya pagué» (yp-3) las cajitas «Bajó la deuda» (ypB) y «Horas a casa» (ypH)
# no afirman nada («—») mientras no se toquen los intereses (o las pólizas), salvo en una compra a cuotas.
# Uso:  M=Nold python g_a1.py   (tiene que FALLAR)      M=N python g_a1.py   (tiene que PASAR)
#       NOCHE=1 para probar de noche; ANCHO=320 para otro ancho.
# Aparte de las comprobaciones, guarda el estado que queda al confirmar cada pago en SALIDA (json) para comparar Nold contra N
# (la matemática no cambió): python g_a1.py compara  (lee las dos salidas y las compara).
import sys,os,json
sys.path.insert(0,os.environ['SP']+'/rev-N')
from comun import *
M=os.environ.get('M','N'); W=int(os.environ.get('ANCHO','390')); TEMA='dark' if os.environ.get('NOCHE') else 'light'
OUT=os.environ.get('SALIDA','')
RES=[]; ERRS=[]
def chk(nombre,ok,detalle=''):
    RES.append((nombre,bool(ok),detalle)); print(('PASA  ' if ok else 'FALLA ')+nombre+(('  ['+detalle+']') if detalle else ''))
LEER="()=>({B:document.getElementById('ypB').textContent,H:document.getElementById('ypH').textContent,sum:(document.getElementById('ypSum')||{}).textContent||'',hint:(document.getElementById('pHint')||{}).textContent||'',warn:(document.getElementById('pWarn')||{}).textContent||''})"
ESTADO="""()=>{const s=JSON.parse(JSON.stringify(S));(s.payments||[]).forEach(p=>{delete p.id});
  return {ultimo:s.payments[s.payments.length-1]||null,n:s.payments.length,saldos:s.debts.map(d=>[d.name,d.balance]),horas:hoursFloor(),earned:s.earned||[],todo:JSON.stringify(s)}}"""
async def abrir_pago(b,cuenta,monto,demo=None,extra=''):
    ctx,pg=await abrir(b,M,W,844,TEMA,'es',extra=extra)
    if demo: await pg.evaluate("loadDemo('%s');S.lang='es';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};save();tab='today';render()"%demo); await pg.wait_for_timeout(400)
    info=await pg.evaluate("(()=>{const d=%s;return {id:d.id,name:d.name,bal:d.balance,ty:debtType(d),ins:d.ins||0,sal:S.salary}})()"%cuenta)
    await pg.evaluate("shPay(%s.id,%d)"%(cuenta,monto)); await pg.wait_for_timeout(500)
    return ctx,pg,info
async def abrir_mas(pg):
    await pg.evaluate("document.querySelector('#sheet details.yp-more').open=true"); await pg.wait_for_timeout(150)
def horas(k,sal): return round(k/(sal/173))
async def confirmar(pg):
    await pg.click('#sheet [data-action=pay-confirm]'); await pg.wait_for_timeout(900)
    return await pg.evaluate(ESTADO)
async def f(b):
    estados={}; frases={}
    # 1 · tarjeta BAC, ₡140.000
    ctx,pg,i=await abrir_pago(b,'S.debts[0]',140000)
    chk('tarjeta: es la Tarjeta BAC, de tipo card',i['name']=='Tarjeta BAC' and i['ty']=='card',str(i))
    r=await pg.evaluate(LEER); frases['card-abrir']=r
    chk('tarjeta · al abrir: «Bajó la deuda» = «—»',r['B']=='—',r['B']); chk('tarjeta · al abrir: «Horas a casa» = «—»',r['H']=='—',r['H'])
    await abrir_mas(pg); r=await pg.evaluate(LEER)
    chk('tarjeta · abrir «Cambiar intereses o fecha» sin tocar un campo: sigue «—» (se avisa en NOTAS)',r['B']=='—' and r['H']=='—',f"{r['B']} {r['H']}")
    await pg.focus('#pInt'); await pg.wait_for_timeout(150); r=await pg.evaluate(LEER); frases['card-foco']=r
    chk('tarjeta · enfocar intereses: «Bajó la deuda» = ₡140,000',r['B']=='₡140,000',r['B']); chk('tarjeta · enfocar intereses: «Horas a casa» = 17 h',r['H']=='17 h',r['H'])
    chk('tarjeta · 17 h coincide con el cálculo independiente (140000 ÷ (salario ÷ 173))',r['H']==f"{horas(140000,i['sal'])} h",f"{horas(140000,i['sal'])} h")
    await pg.fill('#pInt','17000'); await pg.wait_for_timeout(150); r=await pg.evaluate(LEER); frases['card-17000']=r
    chk('tarjeta · intereses 17000: «Bajó la deuda» = ₡123,000',r['B']=='₡123,000',r['B']); chk('tarjeta · intereses 17000: «Horas a casa» = 15 h',r['H']=='15 h',r['H'])
    chk('tarjeta · 15 h coincide con el cálculo independiente',r['H']==f"{horas(123000,i['sal'])} h",f"{horas(123000,i['sal'])} h")
    estados['card-17000']=await confirmar(pg); await ctx.close()
    # 1b · tarjeta sin tocar nada, confirmar (solo para comparar la matemática)
    ctx,pg,i=await abrir_pago(b,'S.debts[0]',140000); estados['card-sin-tocar']=await confirmar(pg); await ctx.close()
    # 1c · tarjeta: escribir el monto sin tocar intereses
    ctx,pg,i=await abrir_pago(b,'S.debts[0]',140000)
    await pg.fill('#pTotal','90000'); await pg.wait_for_timeout(150); r=await pg.evaluate(LEER)
    chk('tarjeta · cambiar el monto sin tocar intereses: sigue «—» (se avisa en NOTAS)',r['B']=='—' and r['H']=='—',f"{r['B']} {r['H']}")
    await ctx.close()
    # 2 · Carro (préstamo con pólizas)
    ctx,pg,i=await abrir_pago(b,'S.debts[2]',215000)
    chk('préstamo: es el Carro, de tipo loan, con pólizas ₡18.000',i['name']=='Carro' and i['ty']=='loan' and i['ins']==18000,str(i))
    r=await pg.evaluate(LEER); frases['carro-abrir']=r
    chk('préstamo · al abrir: «Bajó la deuda» = «—»',r['B']=='—',r['B']); chk('préstamo · al abrir: «Horas a casa» = «—»',r['H']=='—',r['H'])
    await abrir_mas(pg); await pg.focus('#pIns'); await pg.wait_for_timeout(150); r=await pg.evaluate(LEER); frases['carro-foco-pIns']=r
    chk('préstamo · enfocar pólizas: ₡197,000',r['B']=='₡197,000',r['B']); chk('préstamo · enfocar pólizas: 24 h',r['H']=='24 h',r['H'])
    chk('préstamo · 24 h coincide con el cálculo independiente',r['H']==f"{horas(197000,i['sal'])} h",f"{horas(197000,i['sal'])} h")
    await pg.fill('#pInt','88000'); await pg.wait_for_timeout(150); r=await pg.evaluate(LEER); frases['carro-88000']=r
    chk('préstamo · intereses 88000: ₡109,000',r['B']=='₡109,000',r['B']); chk('préstamo · intereses 88000: 13 h',r['H']=='13 h',r['H'])
    estados['carro-88000']=await confirmar(pg); await ctx.close()
    ctx,pg,i=await abrir_pago(b,'S.debts[2]',215000); await abrir_mas(pg); await pg.focus('#pInt'); await pg.wait_for_timeout(150)
    r=await pg.evaluate(LEER)
    chk('préstamo · enfocar intereses (en vez de pólizas): ₡197,000 · 24 h',r['B']=='₡197,000' and r['H']=='24 h',f"{r['B']} {r['H']}")
    await ctx.close()
    ctx,pg,i=await abrir_pago(b,'S.debts[2]',215000); estados['carro-sin-tocar']=await confirmar(pg); await ctx.close()
    # 3 · compra a cuotas: el número se ve al abrir
    ctx,pg,i=await abrir_pago(b,"S.debts.find(x=>x.name==='Celular en Gollo')",40000,demo='cuotas')
    chk('cuotas: es el Celular en Gollo, de tipo cuotas',i['name']=='Celular en Gollo' and i['ty']=='cuotas',str(i))
    r=await pg.evaluate(LEER); frases['cuotas-abrir']=r
    chk('cuotas · al abrir: «Bajó la deuda» = ₡40,000',r['B']=='₡40,000',r['B'])
    chk('cuotas · al abrir: «Horas a casa» = cálculo independiente',r['H']==f"{horas(40000,i['sal'])} h",f"{r['H']} vs {horas(40000,i['sal'])} h")
    estados['cuotas']=await confirmar(pg); await ctx.close()
    # 4 · pago imposible
    ctx,pg,i=await abrir_pago(b,'S.debts[0]',140000); await abrir_mas(pg); await pg.fill('#pInt','200000'); await pg.wait_for_timeout(150); r=await pg.evaluate(LEER)
    chk('imposible (intereses 200000 > total 140000): «—» y «—» y el aviso',r['B']=='—' and r['H']=='—' and r['warn']!='',str(r)); await ctx.close()
    ctx,pg,i=await abrir_pago(b,'S.debts[2]',10000); r=await pg.evaluate(LEER)
    chk('imposible sin tocar (Carro, ₡10.000 y pólizas ₡18.000): «—», «—» y el aviso',r['B']=='—' and r['H']=='—' and r['warn']!='',str(r))
    n0=await pg.evaluate("S.payments.length")
    await pg.click('#sheet [data-action=pay-confirm]'); await pg.wait_for_timeout(500)
    n1=await pg.evaluate("S.payments.length"); sigue=await pg.evaluate("!!document.getElementById('ypB')")
    chk('imposible · confirmar no guarda nada y la hoja sigue abierta',n0==n1 and sigue,f'pagos {n0}->{n1}, hoja abierta {sigue}')
    ERRS.extend(pg.errs); await ctx.close()
    # 5 · pf-1: la frase cambia con tch (F1), igual que en Nold
    ctx,pg,i=await abrir_pago(b,'S.debts[0]',140000,extra="document.body.className='pf-1'"); frases['pf1-abrir']=await pg.evaluate(LEER)
    await abrir_mas(pg); await pg.focus('#pInt'); await pg.wait_for_timeout(150); frases['pf1-foco']=await pg.evaluate(LEER); await ctx.close()
    print('errores de consola:',ERRS or 'ninguno')
    if OUT: json.dump({'estados':estados,'frases':frases},open(OUT,'w'),ensure_ascii=False,indent=1,sort_keys=True)
    mal=[n for n,ok,d in RES if not ok]
    print(f"\n{M} {W}px {TEMA}: {len(RES)} comprobaciones, {len(RES)-len(mal)} pasan, {len(mal)} fallan")
if len(sys.argv)>1 and sys.argv[1]=='compara':
    a=json.load(open(sys.argv[2])); c=json.load(open(sys.argv[3]))
    ig=0; tot=0
    for k in sorted(a['estados']):
        tot+=1; x,y=a['estados'][k],c['estados'][k]
        # lo que importa: el pago guardado, los saldos, las horas, los logros y el estado completo
        mism=[q for q in ('ultimo','n','saldos','horas','earned','todo') if x[q]!=y[q]]
        print(('IGUAL    ' if not mism else 'DISTINTO ')+k+('' if not mism else str(mism)))
        ig+=not mism
        if not mism: print('          pago guardado:',json.dumps(x['ultimo'],ensure_ascii=False),'· saldos',x['saldos'][:3],'· horas',x['horas'])
    print(f"estado tras confirmar: {tot} casos, {ig} iguales, {tot-ig} distintos")
    tot=0; ig=0
    for k in sorted(a['frases']):
        tot+=1; x,y=a['frases'][k],c['frases'][k]
        d={q:(x[q],y[q]) for q in ('sum','hint','warn') if x[q]!=y[q]}
        ig+=not d
        print(('IGUAL    ' if not d else 'DISTINTO ')+f'frase/resumen {k}: sum={y["sum"]!r} hint={y["hint"][:60]!r}'+('' if not d else str(d)))
    print(f"frase F4 y «Intereses · fecha»: {tot} casos, {ig} iguales, {tot-ig} distintos")
else:
    asyncio.run(con(f,os.environ.get('MOTOR','chromium')))  # MOTOR=webkit usa el WebKit de Playwright para Linux (no es Safari)
