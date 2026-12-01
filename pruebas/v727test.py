import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.27 · spec 6e7: pedidos del 28 de setiembre (usa assert). Reloj fijo en hora de Costa Rica.
import asyncio,json,re as _re  # v7.116 · _re para demo_no_bank_names (6bx.2)
from playwright.async_api import async_playwright

HOY='2026-09-28T10:00:00-06:00'
ST="(()=>({tab,sheet:sheetOpen(),ask:askOpen(),wiz:wiz?wiz.step:null,onb:onb()?onbStep:null,tour:tourI,h:NAV.h,state:history.state&&history.state.h}))()"

# v7.111 · spec 6cb, 2: #jarHero ya no tiene el dibujo del tarrito; el mismo jarArt sale en el aviso de logro (6cb.1). Si #jarHero no lo tiene, se dibuja
# en una caja aparte dentro de #view (mismos estilos y tema) y se mide igual (como en v725test)
JARM="""(async(f)=>{let h=document.getElementById('jarHero');if(!h||!h.querySelector('.jar-r')){h=document.createElement('div');h.innerHTML='<div class="jar-r"></div>';(document.getElementById('view')||document.body).appendChild(h);}h.querySelector('.jar-r').outerHTML=jarArt(f);const b=h.querySelector('.jar-r .jar-body');await b.decode();const c=document.createElement('canvas');c.width=b.naturalWidth;c.height=b.naturalHeight;const x=c.getContext('2d');x.drawImage(b,0,0);const d=x.getImageData(0,0,c.width,c.height).data;let dark=0,cream=0,apr=0;for(let i=0;i<d.length;i+=4){if(d[i+3]<200)continue;const r=d[i],g=d[i+1],bb=d[i+2];if(r+g+bb<200)dark++;else if(r>235&&g>228&&bb>215)cream++;else if(r>225&&g>150&&g<200&&bb<150)apr++;}return {p:b.complete&&b.naturalWidth>0,dark,cream,apr,lid:!!h.querySelector('.jar-r .jar-lid'),lv:+h.querySelector('.jar-r').dataset.lv}})"""  # v7.41: cuenta píxeles del nivel del tarrito
async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,tema='light',cuando=HOY):
      ctx=await b.new_context(viewport={'width':W,'height':844},device_scale_factor=2,locale='es-CR',timezone_id='America/Costa_Rica',color_scheme=tema)
      pg=await ctx.new_page(); errs=[]
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.clock.set_fixed_time(cuando); await pg.goto(APP); await pg.wait_for_timeout(300)
      return ctx,pg,errs
    async def estado(pg,js='',tb='today'):
      await pg.evaluate(f"S=sample();S.onboarded=true;S.toured=true;{js};S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save();tab='{tb}';render()"); await pg.wait_for_timeout(250)
    async def atras(pg): await pg.go_back(); await pg.wait_for_timeout(250); return await pg.evaluate(ST)

    # 1) atrás con el historial (gesto del iPhone, botón de Safari o de Android)
    ctx,pg,errs=await nueva()
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(200); await pg.click('[data-action=onb-skip]'); await pg.wait_for_timeout(200); await pg.fill('#onbIn','3500000'); await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(200)  # spec 6l A (F2, D2): sin pantalla del nombre, la pregunta 1 lleva a la 2
    s=await atras(pg); R['back_onboarding_step']=s['onb']==2
    await estado(pg)
    await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(200); await pg.click('#splitCard .wz-tap:visible, #view .rc-ruta [data-action=dhist]:visible >> nth=0'); await pg.wait_for_timeout(300)   # v7.64 · 6m.4 g: las filas del reparto están en su propia tarjeta; v8 (spec 6v8.1 fila 31): van en las paradas del camino, que abren la misma hoja
    s=await atras(pg); R['back_closes_sheet']=s['tab']=='debts' and not s['sheet']
    s=await atras(pg); R['back_tab_to_today']=s['tab']=='today' and s['h']==0
    await pg.click('header [data-action=settings]'); await pg.wait_for_timeout(300); await pg.click('[data-action=set-close]'); await pg.wait_for_timeout(300)   # spec 6l T4d: Ajustes es una pantalla; su «‹ Atrás» es el cierre visible (antes la X de la hoja)
    R['x_lowers_history']=(await pg.evaluate(ST))['state']==0
    # v7.111 · spec 6cb: «Deshacer el último pago» ya no está en Progreso; va al final de la hoja «Historial de pagos» (la fila
    # [data-action=pays] de Progreso la abre). Atrás cancela la confirmación y deja la hoja; un atrás más la cierra (una hoja abierta desde otra vuelve a ella, 6e8)
    await pg.click('.tabs [data-tab=progress]'); await pg.wait_for_timeout(300)
    R['undo_no_en_progreso']=await pg.locator('#view [data-action=undo-pay]').count()==0
    await pg.click('#view [data-action=pays]'); await pg.wait_for_timeout(400); await pg.click('#sheetBody [data-action=undo-pay]'); await pg.wait_for_timeout(300)
    R['info_undo_confirma']=await pg.evaluate(ST)
    n=await pg.evaluate("S.payments.length"); s=await atras(pg)
    R['back_cancels_confirm']=R['info_undo_confirma']['ask'] and not s['ask'] and s['tab']=='progress' and await pg.evaluate("S.payments.length")==n
    R['info_back_cancels_confirm']=s
    if s['sheet']: await atras(pg)
    await atras(pg)
    await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(250); await pg.click('#planCard [data-action=wiz-open], #view .rc-acciones [data-action=wiz-open]'); await pg.wait_for_timeout(250)
    for i in range(3): await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(250)
    s=await atras(pg); R['back_wizard_step']=s['wiz']==2
    await atras(pg); await atras(pg); s=await atras(pg); R['back_wizard_exits_unchanged']=s['wiz'] is None and s['tab']=='debts'
    await pg.go_forward(); await pg.wait_for_timeout(300); s=await pg.evaluate(ST); R['forward_ignored']=s['wiz'] is None and s['h']==1
    L0=await pg.evaluate("history.length")
    for i in range(30): await pg.evaluate("shSettings()"); await pg.wait_for_timeout(20); await pg.evaluate("setClose()"); await pg.wait_for_timeout(50)   # spec 6l T4d
    await pg.wait_for_timeout(300); R['history_does_not_grow']=await pg.evaluate("history.length")<=L0
    await pg.reload(); await pg.wait_for_timeout(500); R['reload_at_base']=(await pg.evaluate(ST))['state']==0
    R['errors_nav']=errs; await ctx.close()

    # 2) textos: «pequeña», «extra» solo para plata de sorpresa, Tu plan con la misma vara que el paso 4
    ctx,pg,errs=await nueva()
    es=await pg.evaluate("Object.values(I18N.es).join(' | ')")
    R['no_chiquita']='chiquit' not in es.lower()
    R['no_extra_al_mes']=not any(x in es for x in ('Extra al mes','extra al mes','mínimo + extra','Elegí el que te motive'))
    R['pequena_used']='La más pequeña primero' in es
    await pg.evaluate("loadDemo('small');S.toured=true;save();tab='debts';render()"); await pg.wait_for_timeout(300)
    cmp=await pg.evaluate("(()=>{const A=simulate(S.debts,S.budget,'avalanche'),Sn=simulate(S.debts,S.budget,'snowball');return Math.round((Sn.interest-A.interest)/hourly());})()")
    txt=await pg.inner_text('#view')
    R['plan_cmp_same_rule']=(cmp>=1)==('menos de intereses en total' in txt) and ('casi lo mismo' in txt)==(abs(cmp)<1)
    # v7.52 · ronda 2 de F3: en «Tus deudas», una deuda en ₡0 no dice «toca pagar el {día}» ni su cuota o mínimo; dice «Esta deuda ya está en cero.» (dh_zero). Las que tienen saldo siguen con «toca pagar el {día}» (spec 6l A, G0)
    # v7.114 · spec 6bq.5b 1 (M1): «Tus deudas» muestra solo la lista (filas .row-btn de #dList); se quitaron el carrusel (.dcar-card) y el botón «Ver todas en lista» / «Ver de a una».
    # La regla de F3 se lee en la lista tal como sale, sin tocar dList; «c» cuenta lo que quedara del carrusel o de su botón (tiene que ser 0). Antes (v7.64 · 6m.4 c y d) se leían las dos vistas
    # v7.116 · spec 6bz.2: con la fila del mes de esa deuda pagada («Cuánto va a cada deuda este mes», monthPayments: la misma condición y la misma fecha),
    # la fila dice paidOn(fecha) en vez de «toca pagar el {día}». Cada fila trae también la fecha del pago que cuenta para este mes (o null)
    FILAS="(()=>{const mp=monthPayments(),pd=d=>{const x=mp.find(y=>!y.d.gone&&y.d.id===d.id);return x&&x.paid?x.paid.date:null};const f=(sel,sub)=>[...document.querySelectorAll(sel)].map(b=>{const d=S.debts.find(x=>x.id===b.dataset.id);return [d.balance>.005,d.type,b.querySelector(sub).textContent,pd(d)]});render(true);const l=f('#view #dList .row-btn[data-action=dhist]','.name small');const c=document.querySelectorAll('#view #dcar,#view .dcar-card,#view [data-action=dmode]').length;return {l,c}})()"
    # v7.116 · spec 6bz.2: «pagado el {día}» / «paid on the {día}{ordinal}», escrito aquí (no con paidOn de la app). En estos datos los pagos que cuentan son
    # de este mes (setiembre); si alguno fuera de otro mes, la prueba lo dice (fila_otro_mes) en vez de adivinar el formato
    sufijo=lambda n:'th' if 10<=n%100<=20 else {1:'st',2:'nd',3:'rd'}.get(n%10,'th')
    def pagado(fecha,toca):
      if fecha[:7]!=HOY[:7]: return 'fila_otro_mes'
      n=int(fecha[8:10]); return f'pagado el {n}' if toca.startswith('toca') else f'paid on the {n}{sufijo(n)}'
    def filas_ok(fs,cero,toca):
      z=[f for f in fs if not f[0]]; v=[f for f in fs if f[0]]
      # v7.116 · 6bz.2: con saldo, la fila sin pago del mes dice «toca pagar el …» y la que tiene la fila del mes pagada termina en «pagado el {día}» (sin «toca pagar»)
      # v8 · spec 6v8.86 punto 2 (T1, K151): con el día de este mes ya pasado y sin pagar, «tocaba pagar el {día}» / «was due the {día}»; el de hoy y los que vienen siguen con «toca pagar» / «due the». La fila dice el día del mes (HOY es 28; el 31 cae en el 30)
      hoy_d=int(HOY[8:10]); pasado=lambda f:min(int(_re.findall(r'\d+',f[2])[-1]),30)<hoy_d
      frase=lambda f:(('tocaba pagar el ' if toca.startswith('toca') else 'was due the ') if pasado(f) else toca)
      # v8 · 6v8.8 dif. 9 (capa 13-partes-enteras): cada parte de «a · b» va entera y el «·» lleva un espacio duro antes («a\u00a0· b»); el texto «sigue siendo a · b», así que se lee con el espacio duro como espacio
      tx=lambda f:f[2].replace('\u00a0',' ')
      bien=lambda f: ((frase(f) in tx(f)) and (pasado(f) or ('tocaba' not in tx(f) and 'was due' not in tx(f)))) if not f[3] else (tx(f).endswith(' · '+pagado(f[3],toca)) and toca not in tx(f))
      # v7.114 · spec 6n.8 c (Wilmer «b», 11 nov): en dh_zero el espacio entre «en» y «cero.» (y entre «at» y «zero.») es un espacio que no parte (U+00A0);
      # «Las palabras no cambian». La fila se compara con la frase del spec leyendo U+00A0 como espacio; cualquier otra diferencia sigue fallando
      return len(z)>=1 and len(v)>=1 and all(f[2].replace('\u00a0',' ')==cero for f in z) and all(bien(f) for f in v)
    fz=await pg.evaluate(FILAS)
    await pg.evaluate("S.debts.find(d=>d.type==='loan'&&d.balance>.005).balance=0;render()"); await pg.wait_for_timeout(200)
    fz2=await pg.evaluate(FILAS)
    await pg.evaluate("S.lang='en';render()"); await pg.wait_for_timeout(200)
    fz_en=await pg.evaluate(FILAS)
    R['zero_debt_rows']={'es':fz2,'en':fz_en}
    # v7.116 · 6bz.2: los datos de ejemplo «small» traen filas con el pago del mes (pagado) y sin él (toca pagar); las dos clases tienen que estar, si no la regla no se mide
    R['zero_debt_rows_6bz_hay_de_las_dos']=all(any(f[0] and f[3] for f in x['l']) and any(f[0] and not f[3] for f in x['l']) for x in (fz,fz2,fz_en))
    R['zero_debt_row_no_due']=all(filas_ok(fz[v],'Esta deuda ya está en cero.','toca pagar el ') and filas_ok(fz2[v],'Esta deuda ya está en cero.','toca pagar el ') and {f[1] for f in fz2[v] if not f[0]}=={'card','loan'} and not any('toca pagar' in f[2] for f in fz2[v] if not f[0]) for v in ('l',))
    R['debts_solo_lista_6bq5b']=fz['c']==0 and fz2['c']==0 and fz_en['c']==0   # v7.114 · spec 6bq.5b 1 (M1): ni carrusel ni botón del modo, en español y en inglés
    R['zero_debt_row_no_due_en']=all(filas_ok(fz_en[v],'This debt is already at zero.','due the ') and not any('due the' in f[2] for f in fz_en[v] if not f[0]) for v in ('l',))
    # cierre (M1 del adversario 3 de F3): en inglés la fila de «Your debts» lleva el ordinal, como Tu plan, la lista del mes y la hoja («due the 5th», no «due the 5»),
    # también en las compras a cuotas; en español el número solo
    await pg.evaluate("""S.debts=[1,2,3,11,12,13,21,22,23,31].map((n,i)=>({id:'o'+i,name:'D'+n,type:i===8?'cuotas':i%2?'loan':'card',balance:i===8?20000:90000,apr:i===8?0:24,min:10000,due:n,ins:0}));S.payments=[];S.budget=mins()+10000;render()"""); await pg.wait_for_timeout(200)   # v7.114 · spec 6bq.5b 1 (M1): las filas de siempre son lo único que hay (antes, v7.64 · 6m.4 d: estaban en «Ver todas en lista» y se ponía dList=true)
    fo=await pg.evaluate("[...document.querySelectorAll('#view .row-btn[data-action=dhist]')].map(b=>{const d=S.debts.find(x=>x.id===b.dataset.id);return [d.due,d.type,b.querySelector('.name small').textContent]})")
    suf=lambda n:'th' if 10<=n%100<=20 else {1:'st',2:'nd',3:'rd'}.get(n%10,'th')
    await pg.evaluate("S.lang='es';render()"); await pg.wait_for_timeout(200); fo_es=await pg.evaluate("[...document.querySelectorAll('#view .row-btn[data-action=dhist] .name small')].map(s=>s.textContent)")
    # v7.114 · spec 6bq.5b 1 (M1): ya no hay carrusel; lo que decía su tarjeta («toca pagar el {día}» con el ordinal, v7.64 · 6m.4 c) lo dice solo la fila de la lista, que se comprueba abajo (debt_rows_ordinal_en)
    fc_es=await pg.evaluate("document.querySelectorAll('#view #dcar,#view .dcar-card,#view [data-action=dmode]').length")
    await pg.evaluate("S.lang='en';render(true)"); fc_en=await pg.evaluate("document.querySelectorAll('#view #dcar,#view .dcar-card,#view [data-action=dmode]').length")
    R['debt_rows_ordinal']={'en':fo,'es':fo_es}
    # spec 6l S (2, v7.56): la fila dice el día del mes; HOY es 28 de setiembre (30 días), así que la deuda del 31 dice «30th» / «el 30» (el dato sigue en 31)
    dm=lambda n:min(n,30)
    # v8 · spec 6v8.86 punto 2 (T1, K151): el día de este mes ya pasado (menor que el de hoy, 28) y sin pagar dice «tocaba pagar» / «was due»; el 30 (el 31 en setiembre) no ha pasado
    FRASE_ES=lambda n:'tocaba pagar' if n<int(HOY[8:10]) else 'toca pagar'
    FRASE_EN=lambda n:'was due' if n<int(HOY[8:10]) else 'due'
    R['debt_rows_ordinal_en']=len(fo)==10 and any(f[1]=='cuotas' for f in fo) and all(f[2].endswith(f'{FRASE_EN(dm(f[0]))} the {dm(f[0])}{suf(dm(f[0]))}') for f in fo) and all(any(s.endswith(f'{FRASE_ES(dm(n))} el {dm(n)}') for s in fo_es) for n in (1,2,3,11,12,13,21,22,23,31))
    R['debt_cards_ordinal']=fc_es==0 and fc_en==0 and await pg.evaluate("document.querySelectorAll('#view #dList .row-btn[data-action=dhist]').length")==9   # v7.114 · spec 6bq.5b 1 (M1): sin tarjetas del carrusel; las 9 deudas que no son compra a cuotas van en filas de #dList
    # ronda 2 (N3 del adversario): ¿Y si…? → Gasto sorpresa en inglés con un mes: «1 more month», no «1 more months»; con 2, plural; en español sigue «1 mes más»
    sp=await pg.evaluate("(()=>{const en=[wiMo(1),wiMo(2)];S.lang='es';const es=wiMo(1);S.lang='en';return [...en,es]})()")   # v7.65 · 6n.11 (T5): wi_surprise_part salió; los meses van en la cajita «Terminás después» (month_one con 1)
    R['surprise_one_more_month_en']=sp==['1 month','2 months','1 mes']
    R['errors_text']=errs; await ctx.close()

    # 3) arte de noche: el papel del calendario y del papelito queda blanco (como de día)
    import base64,io
    from PIL import Image
    linea=[l for l in open(APP[7:],encoding='utf-8').read().split('\n') if l.startswith('const WEBP=')][0]
    mapa=json.loads(linea[len('const WEBP='):-1])
    def claro(k,modo,cx,cy,r):
      im=Image.open(io.BytesIO(base64.b64decode(mapa[k][modo].split(',',1)[1]))).convert('RGBA'); w,h=im.size
      caja=im.crop((int((cx-r)*w),int(cy*h-r*w),int((cx+r)*w),int(cy*h+r*w)))
      px=[p for p in (caja.getpixel((x,y)) for x in range(caja.width) for y in range(caja.height)) if p[3]>200]
      return sum(1 for p in px if min(p[:3])>170)/max(1,len(px))
    # centros y radios medidos sobre la máscara de herramientas/noche_papel.py (fracción del ancho)
    # v7.66.2 · spec 6r.7: wallet es la repisa (sin papelito); se mide solo el calendario
    for k,cx,cy,r in (('calendar',.805,.524,.06),):
      R[f'night_paper_{k}']=claro(k,'night',cx,cy,r)>.8 and claro(k,'day',cx,cy,r)>.8

    # 4) tarrito lleno de noche: dentro de las monedas la tinta es oscura; la tapa se puede animar
    ctx,pg,errs=await nueva(tema='dark')
    await estado(pg,"S.theme='dark'",'progress'); await pg.evaluate("applyTheme()")
    await pg.wait_for_timeout(5500)
    J0,J1=await pg.evaluate(JARM+"(0)"),await pg.evaluate(JARM+"(1)")  # v7.36: tarrito de otro agente, vacío y lleno
    R['jar_parts_ok']=J0['p'] and J0['lid'] and J1['p'] and J1['lid']
    R['jar_full_night_ink']=J1['dark']>J0['dark']+8000 and J1['apr']>J0['apr']*5  # dentro de las monedas la tinta es oscura
    R['jar_night_ink_outside_light']=J0['cream']>14000
    await estado(pg,"S.theme='dark'",'progress')
    await pg.evaluate("window.__jc=[];window.__jt='';const h=document.getElementById('jarHero'),tt=document.getElementById('toast');window.__ji=setInterval(()=>{const g=h.querySelector('.jar-r');if(g)window.__jc.push(g.getAttribute('class')||'');if(tt.classList.contains('on'))window.__jt=tt.textContent},60);jarDemo('Prueba')")
    await pg.wait_for_timeout(5600)
    seen=await pg.evaluate("clearInterval(window.__ji);window.__jc.join(' ')")
    # v7.111 · spec 6cb («La animación del tarrito que se llena por niveles ya no se ve en Progreso»; #jarHero sin el dibujo): antes se pedía la
    # secuencia jar-pop → jar-out → jar-new en #jarHero y el aviso con el nombre. Ahora: #jarHero está, sin tarrito, y nada se anima ahí
    fin=await pg.evaluate("(()=>{const h=document.getElementById('jarHero');return h?{hero:true,tarrito:!!h.querySelector('.jar-r,svg')}:{hero:false}})()")
    R['jar_sin_animacion_en_progreso']=fin=={'hero':True,'tarrito':False} and not seen.strip()
    R['info_jar_anim']={'clases_vistas':seen[:200],'jarHero':fin}
    R['info_jar_toast']=await pg.evaluate("window.__jt")  # el aviso «¡Se llenó!» de jarDemo: 6cb no lo nombra; se anota, no se exige
    R['errors_jar']=errs; await ctx.close()

    # 5) escenarios de ejemplo, Tu plan tocable y elegir camino
    ctx,pg,errs=await nueva()
    await estado(pg)
    await pg.evaluate("delete S.demo;save();shMore()"); await pg.wait_for_timeout(300)
    # v7.32 (6e8 G): con datos propios la lista también se ve, con la nota del respaldo
    R['demo_visible_for_real_data']=await pg.locator('.demo-list [data-action=demo-load]').count()==7
    R['demo_hint_own']='Descargar respaldo' in await pg.inner_text('#sheetBody')
    await pg.click('.demo-list [data-k=small]'); await pg.wait_for_timeout(300)
    R['demo_own_asks_first']=(await pg.evaluate("S.demo===undefined")) and (await pg.locator('#confirmYes').is_visible())
    await pg.click('#confirmNo'); await pg.wait_for_timeout(300)
    R['demo_own_kept_after_cancel']=await pg.evaluate("S.demo===undefined")
    await pg.evaluate("closeSheet();loadDemo('base');save();shMore()"); await pg.wait_for_timeout(300)
    R['demo_list_6']=await pg.locator('.demo-list [data-action=demo-load]').count()==7
    # tasas dentro del tope legal (36,48 %; microcrédito 51,51 %) y sin bancos reales en los escenarios nuevos
    ds=await pg.evaluate("DEMOS.filter(k=>k!=='base').flatMap(k=>demoData(k).debts.map(d=>({k,name:d.name,apr:d.apr})))")
    R['demo_rates_legal']=all(d['apr']<=(51.51 if 'icrocr' in d['name'] else 36.48) for d in ds)
    # v7.116 · spec 6bx.2 (P130): sin marcas en TODOS los escenarios (también `base` y sample()), en los nombres de deudas y de gastos del año; la lista
    # del spec, cada marca como palabra entera y sin distinguir mayúsculas; «Riteve» se permite. Antes dejaba fuera `base` y no tenía Credix ni Gollo.
    nombres=await pg.evaluate("[...DEMOS.map(k=>demoData(k)),sample()].flatMap(o=>[...(o.debts||[]),...(o.yearly||[])].map(x=>x.name||''))")
    marcas=('BAC','BCR','BN','Credomatic','Popular','Davivienda','Promerica','Lafise','Credix','Gollo','Monge','Importadora','Coopenae','Coopeservidores','Walmart','Pequeño Mundo')
    R['demo_no_bank_names']=bool(nombres) and not any(_re.search(r'(^|[^\w])'+_re.escape(w.casefold())+r'($|[^\w])',n.casefold()) for n in nombres for w in marcas)
    await pg.click('.demo-list [data-k=cards]'); await pg.wait_for_timeout(400)
    R['demo_loaded_cards']=await pg.evaluate("S.demo==='cards'&&tab==='debts'")
    n=await pg.evaluate("S.debts.filter(d=>d.balance>.005).length")
    acts=await pg.evaluate("[...document.querySelectorAll('#splitCard .wz-tap')].map(b=>b.dataset.action)")
    R['plan_rows_tappable']=len(acts)==n and all(a in ('edit','dhist') for a in acts)
    async def paso4(demo):
      await pg.evaluate(f"closeSheet();loadDemo('{demo}');save();tab='debts';render()"); await pg.wait_for_timeout(300)
      await pg.click('#planCard [data-action=wiz-open], #view .rc-acciones [data-action=wiz-open]'); await pg.wait_for_timeout(250)
      for i in range(4): await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(250)
      # v7.58 · D5 (6l S): el paso 4 propone una deuda (título «Te sugiero…» la primera vez, «Tu plan empieza por…» con el plan armado) y ofrece dos botones del mismo tamaño, uno por camino; la pantalla guarda el sugerido y el elegido en data-sug y data-pick
      return await pg.evaluate("(()=>{const s=document.querySelector('.wz-sug')||{dataset:{}};return {step:wiz.step,rec:s.dataset.sug?[s.dataset.sug]:[],badges:[...document.querySelectorAll('.wz-sug h1')].filter(h=>/Te sugiero/.test(h.textContent)).length,h1:(document.querySelector('.wz-sug h1')||{textContent:''}).textContent,sel:s.dataset.pick?[s.dataset.pick]:[],btn:(document.querySelector('.wiz [data-action=wiz-choose]')||{textContent:''}).textContent,btn2:(document.querySelectorAll('.wiz [data-action=wiz-choose]')[1]||{textContent:''}).textContent,why:(document.querySelector('.wz-why')||{textContent:''}).textContent,doors:Math.max(0,document.querySelectorAll('.wz-sug [data-action=wiz-choose]').length-1)};})()")
    async def verotro():   # v7.58 · D5: ver el otro camino sin elegirlo (solo las pruebas)
      await pg.evaluate("wiz.pick=wiz.pick==='avalanche'?'snowball':'avalanche';wiz.picked=true;render()"); await pg.wait_for_timeout(350)
    # el ejemplo ya trae plan armado (6e7 A): arriba va tu orden y la sugerencia (una sola marca «sugiero») va en el título o en la fila-puerta
    r=await paso4('cards'); R['cards_recommends_avalanche']=r['step']==4 and r['rec']==['avalanche'] and r['doors']==1 and r['h1'].startswith('Tu plan empieza por') and r['btn'].startswith('Por ') and r['btn2'].startswith('Por ') and ('frente a empezar por la más pequeña' in r['why'] if r['sel']==['avalanche'] else 'te ahorraría' in r['why'])
    other='snowball' if r['sel']==['avalanche'] else 'avalanche'
    # un toque en el botón del otro camino lo elige y pasa al paso 5, que abre con la cajita «Empezás por…» (v7.60.2; antes «Tu plan empieza por…»); atrás vuelve al 4 con el camino de antes
    await pg.click(f'.wz-sug [data-action=wiz-choose][data-m={other}]'); await pg.wait_for_timeout(350)
    r2=await pg.evaluate("({step:wiz.step,method:wiz.method,txt:document.querySelector('.wiz').textContent})")
    R['pick_highlights_card']=r2['step']==5 and r2['method']==other and 'Empezás por' in r2['txt']   # v7.60.2 · la frase «Tu plan empieza por {name}» del paso 5 es la cajita «Empezás por»
    await pg.click('.wiz [data-action=wiz-back]'); await pg.wait_for_timeout(350)
    r3=await pg.evaluate("({step:wiz.step,pick:document.querySelector('.wz-sug').dataset.pick})")
    R['pick_swaps_back']=r3['step']==4 and r3['pick']==other   # D5: al revisar, el botón lleno es el camino elegido por la persona
    # para mirar el otro camino sin elegirlo (la pantalla ya no lo ofrece): las pruebas fijan wiz.pick
    await pg.evaluate(f"wiz.pick='{other}';wiz.picked=true;render()"); await pg.wait_for_timeout(350)
    await pg.click('.wz-sug [data-action=method-info]'); await pg.wait_for_timeout(400)
    sh=await pg.inner_text('#sheetBody')
    # D3-A (spec 6l): una sola hoja «¿Cuál me conviene?», sin apodos, con el ejemplo de números redondos y la regla en plata; sugiere, no ordena (6e9 E)
    # la explicación (sin el título ni «Entendido») tiene 70 palabras como máximo; «%» no es palabra y el nombre de la deuda cuenta como una
    # v7.101 · spec 6ba.7: «Tu plan empieza por {name}.» sale del cuerpo: el rótulo «Empezás por» (#whyHero .mx-lab) y el nombre grande (#whyHero .mx-name) van aparte. Se cuentan las mismas palabras de siempre: el cuerpo, más el rótulo, y el nombre como una sola (antes: se le restaban al cuerpo las demás palabras del nombre)
    body=await pg.evaluate("[...document.querySelectorAll('#sheetBody #whyHero .mx-lab, #sheetBody .body')].map(p=>p.textContent).join(' ')"); nm=await pg.evaluate("(wizTarget(wiz.pick)||{name:''}).name")
    nwords=len([w for w in body.split() if w.strip('%.;,():')])+(1 if nm else 0); R['method_sheet_words']=nwords
    # spec 6l T1 opción A (6 oct): la hoja corta, sin el ejemplo con números (why_ex) ni la regla de la semana; tope 30 palabras con título y botón (antes: '₡360', 'Te sugiero la más cara' y ≤ 70)
    R['method_sheet']=await pg.evaluate("sheetOpen()") and '¿Cuál me conviene?' in sh and 'Empezás por' in sh and await pg.evaluate("(n=>{const e=document.querySelector('#sheetBody #whyHero .mx-name');return !!e&&e.textContent===n})", nm) and 'casi siempre pagás menos' in sh and '₡360' not in sh and 'Te sugiero la más cara' not in sh and not any(w in sh for w in ('Bola de nieve','Avalancha','camino','Orden de ataque')) and nwords<=30 and await pg.evaluate("new Set([...document.querySelectorAll('#sheetBody h3,#sheetBody .body')].map(e=>getComputedStyle(e).fontSize)).size")<=2
    R['method_sheet_keeps_pick']=await pg.evaluate("wiz.pick")==other
    await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(300)
    await pg.click('.wiz [data-action=wiz-choose]'); await pg.wait_for_timeout(300)
    R['choose_goes_step5']=await pg.evaluate("[wiz.step,wiz.method]")==[5,other]
    await pg.evaluate("wiz=null;render()")
    r=await paso4('base'); R['tie_without_badge']=r['doors']==0 and r['btn2']=='' and 'y la que cobra más intereses' in r['why']  # Camino C: con el mismo orden por los dos lados no hay otra deuda que ofrecer, y se dice sin inventar un ahorro
    await pg.evaluate("wiz=null;render()")
    r=await paso4('small'); R['small_recommends_snowball']=r['rec']==['snowball']
    await pg.evaluate("wiz=null;render()")
    # Camino C, ronda 1 (B1): los dos órdenes empiezan por la misma deuda (la más pequeña es también la más cara) y se separan después;
    # el porqué no puede decir «frente a empezar por la más pequeña» ni «empezar por la más cara te ahorraría» (sería ella misma): habla de la segunda
    await pg.evaluate("""closeSheet();loadDemo('cards');S.debts=[{id:'a',name:'Tarjeta chica',type:'card',balance:200000,apr:40,min:12000,due:5,ins:0},{id:'b',name:'Préstamo mediano',type:'loan',balance:900000,apr:30,min:30000,due:10,ins:0},{id:'c',name:'Préstamo grande',type:'loan',balance:600000,apr:12,min:20000,due:15,ins:0}];S.payments=[];S.budget=150000;S.planDone=false;save();tab='debts';render();wizOpen();wiz.step=4;render()"""); await pg.wait_for_timeout(350)
    sf=await pg.evaluate("(()=>{const A=simulate(wiz.debts,wiz.budget,'avalanche'),Sn=simulate(wiz.debts,wiz.budget,'snowball');return {same:rank(wiz.debts,'snowball')[0]===rank(wiz.debts,'avalanche')[0]&&rank(wiz.debts,'snowball').join()!==rank(wiz.debts,'avalanche').join(),diff:money(Sn.interest-A.interest),h1:document.querySelector('.wz-sug h1').textContent,why:document.querySelector('.wz-why').textContent,door:document.querySelectorAll('.wz-sug [data-action=wiz-choose]')[1].textContent};})()")
    R['same_first_why_is_true']=sf['same'] and 'Tarjeta chica' in sf['h1'] and sf['why'].startswith('Es la más pequeña y la que cobra más intereses. Después de Tarjeta chica, seguir por la más cara te ahorraría '+sf['diff']) and 'empezar por' not in sf['why'] and sf['door']=='Después, por Préstamo mediano'
    await verotro()
    sf2=await pg.evaluate("({pick:document.querySelector('.wz-sug').dataset.pick,h1:document.querySelector('.wz-sug h1').textContent,why:document.querySelector('.wz-why').textContent,btn:document.querySelector('.wiz [data-action=wiz-choose]').textContent,door:document.querySelectorAll('.wz-sug [data-action=wiz-choose]')[1].textContent})")
    R['same_first_swap_why_is_true']=sf2['pick']=='avalanche' and sf2['h1']=='Tu plan empieza por Tarjeta chica' and sf2['why']=='Es la más pequeña y la que cobra más intereses. Después de Tarjeta chica, seguir por Préstamo mediano te ahorra '+sf['diff']+' de intereses frente a seguir por la más pequeña.' and sf2['btn']=='Después, por Préstamo mediano' and sf2['door']=='Después, por Préstamo grande'
    await pg.evaluate("wiz=null;render()")
    # Camino C, ronda 2 (B2): los dos órdenes coinciden en los dos primeros blancos y se separan en el tercero; el porqué y la fila-puerta hablan de la primera deuda
    # donde se separan («Después de Tarjeta grande…»), no de la segunda, y el ahorro es el del motor
    READ4="(()=>{const A=simulate(wiz.debts,wiz.budget,'avalanche'),Sn=simulate(wiz.debts,wiz.budget,'snowball');const q=s=>document.querySelector(s);return {diff:money(Sn.interest-A.interest),pick:q('.wz-sug').dataset.pick,h1:q('.wz-sug h1').textContent,why:q('.wz-why').textContent,btn:q('.wiz [data-action=wiz-choose]').textContent,doors:Math.max(0,document.querySelectorAll('.wz-sug [data-action=wiz-choose]').length-1),door:(document.querySelectorAll('.wz-sug [data-action=wiz-choose]')[1]||{textContent:''}).textContent};})()"
    async def paso4con(debts,budget,lang='es'):
        await pg.evaluate("closeSheet();wiz=null;loadDemo('cards');S.lang='"+lang+"';S.debts="+json.dumps(debts,ensure_ascii=False)+";S.payments=[];S.budget="+str(budget)+";S.planDone=false;save();tab='debts';render();wizOpen();wiz.step=4;render()"); await pg.wait_for_timeout(350)
        return await pg.evaluate(READ4)
    Dd=lambda i,n,bal,apr,mn,tp='card':{'id':i,'name':n,'type':tp,'balance':bal,'apr':apr,'min':mn,'due':5,'ins':0}
    c2=await paso4con([Dd('a','Tarjeta chica',100000,45,6000),Dd('b','Tarjeta grande',300000,35,15000),Dd('c','Préstamo carro',500000,15,20000,'loan'),Dd('d','Préstamo personal',800000,25,30000,'loan')],150000)
    R['two_same_then_split_why_is_true']=c2['pick']=='snowball' and c2['h1']=='Te sugiero empezar por Tarjeta chica' and c2['why']=='Es la más pequeña y la que cobra más intereses. Después de Tarjeta grande, seguir por la más cara te ahorraría '+c2['diff']+' de intereses, menos de una semana de tu trabajo.' and c2['door']=='Después, por Préstamo personal' and c2['diff']!='₡0'
    await verotro()
    c2s=await pg.evaluate(READ4)
    R['two_same_then_split_swap_why_is_true']=c2s['pick']=='avalanche' and c2s['h1']=='Tu plan empieza por Tarjeta chica' and c2s['why']=='Es la más pequeña y la que cobra más intereses. Después de Tarjeta grande, seguir por Préstamo personal te ahorra '+c2['diff']+' de intereses frente a seguir por la más pequeña.' and c2s['btn']=='Después, por Préstamo personal' and c2s['door']=='Después, por Préstamo carro'
    # dos deudas y la más cara es un préstamo en su última cuota (C3) o con un mínimo grande (C4): el motor empieza por ella con los dos órdenes y no queda otra por la que seguir;
    # cuenta como el mismo orden (sin fila-puerta, sin ahorro) y la frase no dice «la más pequeña» de una deuda que en Deudas se ve más grande;
    # con varias deudas la palabra es «pagos», no «cuotas» (6l F3 D1 y 6e9 A: tarjeta = mínimo; B6 de la verificación 4: C4 son dos tarjetas)
    c3=await paso4con([Dd('a','Tarjeta',50000,20,5000),Dd('b','Préstamo (última cuota)',60000,40,60000,'loan')],80000)
    R['last_cuota_no_door_no_saving']=c3['h1']=='Te sugiero empezar por Préstamo (última cuota)' and c3['why']=='Con los pagos de este mes, queda de primera tanto por la más pequeña como por la más cara. Se empieza por ella de cualquier forma.' and c3['doors']==0 and '₡' not in c3['why']
    c4=await paso4con([Dd('a','Tarjeta A',100000,20,5000),Dd('b','Tarjeta B',105000,30,20000)],60000)
    R['big_min_no_door_no_saving']=c4['h1']=='Te sugiero empezar por Tarjeta B' and c4['why']==c3['why'] and c4['doors']==0
    # Camino C, verificación 4 (B5): con compras a cuotas vivas, «la más pequeña» del paso 4 no cuenta las compras a cuotas y lo dice, lo mismo que Tu plan en Deudas
    # (verificación 5, B7: «sin contar las compras a cuotas», no «de las que cobran intereses», que es falso de un préstamo al 0 %)
    c5=await paso4con([Dd('a','Tarjeta',500000,36,25000),Dd('b','Préstamo',300000,18,20000,'loan'),Dd('c','Zapatos',30000,0,10000,'cuotas'),Dd('d','Tele',120000,0,20000,'cuotas')],100000)
    R['cuotas_mix_smallest_with_interest']=c5['h1']=='Te sugiero empezar por Préstamo' and c5['why'].startswith('Es la más pequeña, sin contar las compras a cuotas: la ves en cero en ') and c5['why'].endswith('La más cara te ahorraría '+c5['diff']+' de intereses, menos de una semana de tu trabajo.') and c5['door']=='Por Tarjeta' and c5['diff']!='₡0'
    await pg.click('.wiz [data-action=wiz-choose]'); await pg.wait_for_timeout(300); await pg.click('[data-action=wiz-finish]'); await pg.wait_for_timeout(600)
    R['cuotas_mix_matches_deudas']=(await pg.evaluate("$('planOrder').textContent"))=='Lo de más va a Préstamo. Terminás todo en unos 10 meses. Tus compras a cuotas no cobran intereses: se terminan solas, con su cuota.'  # v7.61 (spec cierre de v7.60, punto 9): antes «Primero Préstamo, la más pequeña sin contar las compras a cuotas:…»; ahora Tu plan nombra a quien recibe lo de más (la del motor, la misma del paso 4) y los 11 meses (modelo independiente fechaquieta_ref: 11)
    # …y si la primera es a la vista la más pequeña y la más cara sin contar las compras a cuotas, la frase lo dice así (no «Es la más pequeña» con una compra a cuotas más chica)
    c6=await paso4con([Dd('a','Tarjeta chica',100000,45,6000),Dd('b','Préstamo',600000,20,25000,'loan'),Dd('c','Zapatos',30000,0,10000,'cuotas')],100000)
    R['cuotas_plain_first_with_interest']=c6['h1']=='Te sugiero empezar por Tarjeta chica' and c6['why']=='Sin contar las compras a cuotas, es la más pequeña y la que cobra más intereses. Se empieza por ella de cualquier forma.' and c6['doors']==0
    # Camino C, verificación 5 (B7): préstamo de la mamá al 0 %, una tarjeta al 32 % y una compra a cuotas viva. La sugerida (la más pequeña) no cobra intereses:
    # el paso 4 y Tu plan dicen «sin contar las compras a cuotas», nunca «de las que cobran intereses»; en inglés igual. El monto y los meses son los del motor.
    Z1=[Dd('a','Mamá',200000,0,6549,'loan'),Dd('b','Tarjeta',1200000,32,81366),Dd('c','Zapatos',240000,0,40000,'cuotas')]
    # v7.113 · spec 6bl.3 (meses de calendario): N = los meses en que «Mamá» queda en cero − 1, escrito aquí, con «este mes» (0), «en 1 mes» (1) y «en N meses»; el «en» ya va dentro del número
    MESES="(n=>S.lang==='en'?(n===0?'this month':n===1?'in 1 month':'in '+n+' months'):(n===0?'este mes':n===1?'en 1 mes':'en '+n+' meses'))(simulate(wiz.debts,wiz.budget,'snowball').payoff.a-1)"
    z1=await paso4con(Z1,131805); z1m=await pg.evaluate(MESES)
    R['b7_mama_0_cuotas_step4']=z1['pick']=='snowball' and z1['h1']=='Te sugiero empezar por Mamá' and z1['why']=='Es la más pequeña, sin contar las compras a cuotas: la ves en cero '+z1m+'. La más cara te ahorraría '+z1['diff']+' de intereses, menos de una semana de tu trabajo.' and z1['diff']=='₡28,753' and z1['door']=='Por Tarjeta' and 'cobran intereses' not in z1['why']
    await pg.click('.wiz [data-action=wiz-choose]'); await pg.wait_for_timeout(300); await pg.click('[data-action=wiz-finish]'); await pg.wait_for_timeout(600)
    z1d=await pg.evaluate("[$('planOrder').textContent,(document.querySelector('#planCard .chips.order + .hint')||{textContent:''}).textContent]")  # v8 fila 31: las líneas chicas de las paradas también llevan .hint; la del orden va después de los botones
    R['b7_mama_0_cuotas_deudas']=z1d[0]=='Lo de más va a Mamá. Terminás todo en unos 14 meses. Tus compras a cuotas no cobran intereses: se terminan solas, con su cuota.' and 'esas van solas' not in z1d[0] and '₡28,753' in z1d[1]  # v7.61 (spec cierre de v7.60, punto 9): antes «Primero Mamá, la más pequeña sin contar…»; los dos órdenes dan un plan distinto, así que el ahorro (₡28,753) sigue saliendo; 15 meses = modelo independiente
    z1e=await paso4con([Dd('a','Mom',200000,0,6549,'loan'),Dd('b','Card',1200000,32,81366),Dd('c','Shoes',240000,0,40000,'cuotas')],131805,'en'); z1em=await pg.evaluate(MESES)
    R['b7_mama_0_cuotas_en']=z1e['h1']=='I suggest starting with Mom' and z1e['why']=='It is the smallest, not counting installment purchases: you see it at zero '+z1em+'. The most expensive would save you ₡28,753 in interest, less than a week of your work.' and 'charge interest' not in z1e['why']
    await pg.evaluate("wiz=null;S.lang='es';save();render()")
    # …y si la única deuda que no es compra a cuotas es un préstamo al 0 %, nadie cobra intereses: Tu plan no dice que ese préstamo «es la única que cobra intereses»
    # y lo de más va a la más pequeña, aunque sea una compra a cuotas (rank, spec 6l D1)
    await pg.evaluate("closeSheet();wiz=null;loadDemo('cards');S.debts="+json.dumps([Dd('a','Mamá',200000,0,20000,'loan'),Dd('c','Zapatos',30000,0,10000,'cuotas')],ensure_ascii=False)+";S.payments=[];S.budget=40000;S.method='snowball';save();tab='debts';render()"); await pg.wait_for_timeout(300)
    d1=await pg.evaluate("[($('planOrder')||{textContent:''}).textContent,(document.querySelector('#planCard .chips.order + .hint')||{textContent:''}).textContent]")
    # v7.59 (6l S 8, P2 b): lo de más nunca va a una compra a cuotas, así que va al préstamo al 0 % (Mamá) y las compras a cuotas «se terminan solas, con su cuota» (T9). Ojo: Tu plan sigue diciendo «la más pequeña» a secas (sin la salvedad
    # de las compras a cuotas, que solo sale con una deuda que cobra intereses): queda anotado en el informe de v7.59.
    # Cierre de v7.59 (C, Wilmer 8 oct): con un préstamo al 0 % y compras a cuotas, Tu plan dice «Primero {name}, la más pequeña. Ninguna cobra intereses.»
    # Cierre de v7.60 (D2, Wilmer 8 oct): sin «la más pequeña» (era falso si el préstamo es mayor que las cuotas): «Primero {name}. Ninguna cobra intereses.»
    R['cuo_one_loan_at_0']=d1[0]=='Lo de más va a Mamá. Terminás todo en unos 5 meses. Tus compras a cuotas no cobran intereses: se terminan solas, con su cuota.' and d1[1]=='' and 'Ninguna cobra' not in d1[0] and 'es la única que cobra intereses' not in d1[0]  # v7.61 (spec cierre de v7.60, punto 9): antes «Primero Mamá. Ninguna cobra intereses.» y la nota de cuotas en el hint; ahora la nota va dentro de #planOrder y, con los dos órdenes iguales, no hay hint; 6 meses = modelo independiente
    # Camino C, ronda 3 (B3): el orden en que quedan en cero no es el plan. Dos deudas que los mínimos dejan en cero en el mismo orden, pero lo de más va a deudas distintas:
    # el paso 4 dice el ahorro (₡387,918, 56 horas) y ofrece la otra; nunca «de cualquier forma»
    b3=await paso4con([Dd('a','Préstamo del carro',900000,12,21048,'loan'),Dd('b','Tarjeta',1500000,30,37212)],67424)
    R['b3_two_debts_says_saving']=b3['h1']=='Te sugiero empezar por Tarjeta' and b3['why'].startswith('Cobra más intereses (30') and b3['why'].endswith('al año). Ahorrás '+b3['diff']+' de intereses frente a empezar por la más pequeña.') and b3['door']=='Por Préstamo del carro' and b3['btn']=='Por Tarjeta' and b3['diff']=='₡387,918'
    # …y si otra deuda queda en cero el mismo mes que la primera (empate del mes 1), la separación es la siguiente deuda atacada, no «el mismo orden»
    b4=await paso4con([Dd('a','Préstamo pequeño',20000,8,1069,'loan'),Dd('b','Préstamo personal',900000,25,32196,'loan'),Dd('c','Tarjeta 1',1500000,35,90166),Dd('d','Tarjeta 2',1500000,40,53307),Dd('e','Cuota del cel',3000,40,1500,'loan')],249839)
    # v7.58 · T7/W4: la tasa de arriba empata (Cuota del cel y Tarjeta 2, 40 %), así que no se dice «la que cobra más intereses»
    R['b3_tie_month1_says_saving']=b4['h1']=='Te sugiero empezar por Cuota del cel' and b4['why']=='Es la más pequeña. Después de Cuota del cel, seguir por la más cara te ahorraría '+b4['diff']+' de intereses, menos de una semana de tu trabajo.' and b4['door']=='Después, por Tarjeta 2' and b4['diff']=='₡194,914'
    # barrido con semilla fija (2–5 deudas, mínimos normales, de media cuota y de cuota final): sin fila-puerta solo si la diferencia es menor de una hora;
    # si los dos caminos empiezan por deudas distintas, hay «Mejor empezar por»; el monto dicho es el del motor; nunca «mejor seguir por» la misma deuda
    # verificación 4 (B4): si dice «Después de X», X está en cero con los dos órdenes en o antes del primer mes en que el primero de cada orden es distinto
    # (se ve registrando rank mes a mes, aparte de opts.hits del motor; la última llamada de simulate ordena las deudas de antes para «first» y no es un mes)
    sweep=await pg.evaluate("""(()=>{let z=20261001;const r=()=>((z=(z*1103515245+12345)%2147483648)/2147483648);const bad=[];let n=0,doors=0,same=0;const orig=rank,log=(ds,b,m)=>{const L=[];rank=function(x,mm){const q=orig(x,mm);L.push(q.length?x[q[0]].id:null);return q;};const R=simulate(ds,b,m);rank=orig;if(R.ok)L.pop();return {L,R};};
      for(let it=0;it<400;it++){const nd=2+Math.floor(r()*4),debts=[];for(let i=0;i<nd;i++){const bal=[3000,5000,20000,50000,80000,100000,200000,300000,500000,900000,1500000][Math.floor(r()*11)],apr=[8,12,18,20,25,30,35,36,40,45][Math.floor(r()*10)],kd=r(),min=kd<.15?bal:kd<.3?Math.round(bal*.5):Math.max(1000,Math.round(bal*(.02+r()*.06)));debts.push({id:'d'+i,name:'D'+i,type:'card',balance:bal,apr,min,due:5,ins:0});}
        const mins=debts.reduce((t,d)=>t+Math.min(d.min,d.balance),0),budget=Math.round(mins*(1.05+r()*1.5));
        wiz=null;S.debts=debts;S.payments=[];S.budget=budget;S.planDone=false;wizOpen();wiz.step=4;render();const sec=document.querySelector('.wz-sug');if(!sec)continue;n++;
        const A=simulate(debts,budget,'avalanche'),Sn=simulate(debts,budget,'snowball'),diff=Sn.interest-A.interest,dh=diff/hourly(),why=document.querySelector('.wz-why').textContent,dr=document.querySelectorAll('.wz-sug [data-action=wiz-choose]')[1],dt=dr?dr.textContent:'';
        const tS=wizTarget('snowball'),tA=wizTarget('avalanche');if(dr)doors++;else same++;
        const m=why.match(/Después de (D[0-9]), seguir por (D[0-9]) te ahorra/);const amt=why.match(/₡[0-9,]+/);
        const la=log(debts,budget,'avalanche'),ls=log(debts,budget,'snowball');let mdiv=-1;for(let i=0;i<Math.min(la.L.length,ls.L.length);i++)if(la.L[i]!==ls.L[i]){mdiv=i+1;break;}
        const ax=(why+' '+dt).match(/Después de (D[0-9])/),falseAfter=!!ax&&mdiv>0&&!(la.R.payoff[ax[1].toLowerCase()]<=mdiv&&ls.R.payoff[ax[1].toLowerCase()]<=mdiv);
        if((!dr&&Math.abs(dh)>=1)||(tS!==tA&&!dt.startsWith('Por '))||(amt&&amt[0]!==money(Math.abs(diff)))||(m&&m[1]===m[2])||(why.includes('de cualquier forma')&&Math.abs(dh)>=1)||falseAfter)bad.push({it,budget,dh:Math.round(dh),why,dt,falseAfter});}
      wiz=null;return {n,doors,same,bad:bad.slice(0,5),nbad:bad.length};})()""")
    R['b3_sweep']={k:sweep[k] for k in ('n','doors','same','nbad')}; R['b3_sweep_bad']=sweep['bad']
    R['b3_sweep_ok']=sweep['nbad']==0 and sweep['n']>=300 and sweep['same']>0 and sweep['doors']>0
    # Camino C, verificación 4 (B4): préstamo de cuota grande y tarjeta, los dos órdenes empiezan por la Tarjeta. En el mes 9 el préstamo queda más pequeño y el orden por
    # la más pequeña se pasa a él con la Tarjeta viva; la Tarjeta es la última con los dos. No hay «Después de Tarjeta»: se dice que otra queda más pequeña, con el monto del motor
    b4l=await paso4con([Dd('a','Préstamo del carro',450000,8,27739,'loan'),Dd('b','Tarjeta',300000,36.48,9266)],45411)
    eng=await pg.evaluate("(()=>{const h=m=>{const q=[];simulate(wiz.debts,wiz.budget,m,{hits:q});return q;},s=h('snowball'),a=h('avalanche');let d=-1;for(let j=0;j<Math.max(s.length,a.length);j++)if((s[j]||[]).join()!==(a[j]||[]).join()){d=j;break;}const A=simulate(wiz.debts,wiz.budget,'avalanche'),Sn=simulate(wiz.debts,wiz.budget,'snowball');return {month:d+1,snow:(s[d]||[]).map(i=>wiz.debts[i].name),aval:(a[d]||[]).map(i=>wiz.debts[i].name),cardEndS:Sn.payoff.b,cardEndA:A.payoff.b};})()")
    R['b4_engine_story']=eng
    R['b4_loan_card_engine']=eng['snow'][:1]==['Préstamo del carro'] and eng['aval'][:1]==['Tarjeta'] and eng['cardEndS']>eng['month'] and eng['cardEndA']>eng['month']
    R['b4_loan_card_no_false_after']=b4l['pick']=='snowball' and b4l['h1']=='Te sugiero empezar por Tarjeta' and b4l['why']=='Es la más pequeña y la que cobra más intereses. Con los meses otra queda más pequeña y te pasás a ella. Seguir siempre por la más cara te ahorraría '+b4l['diff']+' de intereses, menos de una semana de tu trabajo.' and b4l['diff']=='₡7,816' and b4l['door']=='Siempre por la más cara' and b4l['btn']=='Pasarme a la más pequeña' and 'Después de' not in b4l['why']+b4l['door']
    await verotro()
    b4s=await pg.evaluate(READ4)
    R['b4_loan_card_swap_no_false_after']=b4s['pick']=='avalanche' and b4s['h1']=='Tu plan empieza por Tarjeta' and b4s['why']=='Es la más pequeña y la que cobra más intereses. Con los meses otra queda más pequeña, pero seguir siempre por la más cara te ahorra ₡7,816 de intereses frente a pasarte a la más pequeña.' and b4s['btn']=='Siempre por la más cara' and b4s['door']=='Pasarme a la más pequeña' and 'Después de' not in b4s['why']+b4s['door']
    # barrido con semilla fija: préstamo de cuota grande (2,5–8,5 %) + una o dos tarjetas, y lo mismo con compras a cuotas; plan sin armar y revisando con cada orden.
    # Además de lo de b3_sweep: «Después de X» solo si X ya está en cero cuando se separan (antes de repartir lo de más de ese mes: rank ya no la lista);
    # «otra queda más pequeña» solo si la de antes sigue viva (rank la lista) cuando el orden por la más pequeña se pasa a otra; con compras a cuotas, nunca «Es la más pequeña» a secas; nunca «cuotas de este mes»; nunca la fila vieja «mejor seguir por la más cara/pequeña»
    SWEEP4=r'''(o=>{let z=o.seed;const r=()=>((z=(z*1103515245+12345)%2147483648)/2147483648);const keep=JSON.stringify(S),orig=rank;
     const log=(ds,b,m)=>{const L=[],F=[];rank=function(x,mm){const q=orig(x,mm);L.push(q.length?x[q[0]].id:null);F.push(q.map(i=>x[i].id));return q;};const R=simulate(ds,b,m);rank=orig;if(R.ok){L.pop();F.pop();}return {L,F,R};};
     const res={n:0,doors:0,same:0,named:0,gen:0,z0:0,bad:[],nbad:0};
     for(let it=0;it<o.n;it++){const debts=[];const lb=[200000,350000,450000,600000,900000,1500000,3000000][Math.floor(r()*7)];
      const lap=[6,8,10,12,15,18,20][Math.floor(r()*7)];debts.push({id:'L',name:'Préstamo',type:'loan',balance:lb,apr:o.zero&&it%2===0?0:lap,min:Math.round(lb*(.025+r()*.06)),due:10,ins:0});
      const nc=1+(r()<.4?1:0);for(let i=0;i<nc;i++){const cb=[50000,100000,200000,300000,450000,800000,1200000][Math.floor(r()*7)];debts.push({id:'C'+i,name:'Tarjeta '+(i+1),type:'card',balance:cb,apr:[24,30,32,36,36.48,40,48][Math.floor(r()*7)],min:Math.round(cb*(.03+r()*.03)),due:20,ins:0});}
      if(o.mix){const k=1+Math.floor(r()*2);for(let i=0;i<k;i++){const q=[10000,15000,25000][Math.floor(r()*3)],n=1+Math.floor(r()*10);debts.push({id:'Q'+i,name:'Compra '+(i+1),type:'cuotas',balance:q*n,apr:0,min:q,due:15,ins:0});}}
      S=JSON.parse(keep);S.salary=[450000,700000,1200000][Math.floor(r()*3)];S.hours=173;S.debts=debts;S.payments=[];S.budget=Math.round(debts.reduce((t,d)=>t+dueMin(d),0)*(1.02+r()*.6));
      for(const mode of ['nuevo','snowball','avalanche']){wiz=null;S.planDone=mode!=='nuevo';if(mode!=='nuevo')S.method=mode;wizOpen();wiz.step=4;render();const sec=document.querySelector('.wz-sug');if(!sec)continue;res.n++;
       const A=log(debts,S.budget,'avalanche'),Sn=log(debts,S.budget,'snowball'),diff=Sn.R.interest-A.R.interest,dh=diff/hourly();let mdiv=-1;for(let i=0;i<Math.min(A.L.length,Sn.L.length);i++)if(A.L[i]!==Sn.L[i]){mdiv=i+1;break;}
       const why=document.querySelector('.wz-why').textContent,dr=document.querySelectorAll('.wz-sug [data-action=wiz-choose]')[1],dt=dr?dr.textContent:'';if(dr)res.doors++;else res.same++;
       const bad=x=>{res.nbad++;if(res.bad.length<5)res.bad.push({x,mode,debts:debts.map(d=>[d.name,d.balance,d.apr,d.min,d.type]),budget:S.budget,why,dt,mdiv});};
       const m=(why+' | '+dt).match(/Después de (.+?)(, | da casi igual)/);
       if(m){res.named++;const X=debts.find(d=>d.name===m[1]);if(!X)bad('sin X');else if(mdiv>0&&!(A.R.payoff[X.id]<=mdiv&&Sn.R.payoff[X.id]<=mdiv&&!A.F[mdiv-1].includes(X.id)&&!Sn.F[mdiv-1].includes(X.id)))bad('después falso');const mm=why.match(/Después de (.+?), seguir por (.+?) te ahorra/);if(mm&&mm[1]===mm[2])bad('la misma');}
       if(/^(Siempre por la más cara|Pasarme a la más pequeña)$/.test(dt)){res.gen++;const pid=Sn.L[mdiv-2],X=debts.find(d=>d.id===pid);if(!(mdiv>1&&X&&Sn.L[mdiv-1]!==pid&&Sn.F[mdiv-1].includes(X.id)))bad('no se pasa');if(m)bad('gen con después');}
       if(wizTarget('snowball')!==wizTarget('avalanche')&&!dt.startsWith('Por '))bad('sin puerta');
       if(!dr&&Math.abs(dh)>=1)bad('escondido');const amt=why.match(/₡[0-9,]+/);if(amt&&amt[0]!==money(Math.abs(diff)))bad('monto');
       if(/de cualquier forma/.test(why)&&Math.abs(dh)>=1)bad('de cualquier forma');if(/mejor seguir por la más (cara|pequeña)$/.test(dt))bad('fila vieja');if(/cuotas de este mes/.test(why))bad('cuotas');
       if(debts.some(d=>d.type==='cuotas'&&d.balance>.005)&&/Es la más pequeña(:|\.| y )/.test(why))bad('pequeña con cuotas');
       const me=wizTarget(sec.dataset.pick),liveQ=debts.some(d=>d.type==='cuotas'&&d.balance>.005),hotA=debts.some(d=>d.balance>.005&&d.apr>0);if(me&&me.apr===0&&liveQ)res.z0++;
       if(/de las que cobran intereses/.test(why)&&!(me&&me.apr>0))bad('cobran intereses con la sugerida al 0 %');
       if(/sin contar las compras a cuotas/i.test(why)&&!(liveQ&&hotA&&me&&me.type!=='cuotas'))bad('sin contar sin compras a cuotas al final');}}
     rank=orig;S=JSON.parse(keep);wiz=null;save();render();return res;})'''
    sw4=await pg.evaluate(SWEEP4+"({seed:4242,n:300})"); sw4m=await pg.evaluate(SWEEP4+"({seed:99,n:150,mix:true})")
    # verificación 5 (B7): otra tanda con compras a cuotas y, en la mitad, el préstamo al 0 % (como el de la mamá); z0 cuenta las pantallas con la sugerida al 0 % y una compra a cuotas viva
    sw4z=await pg.evaluate(SWEEP4+"({seed:5150,n:200,mix:true,zero:true})")
    R['b4_sweep']={k:sw4[k] for k in ('n','doors','same','named','gen','nbad')}; R['b4_sweep_mix']={k:sw4m[k] for k in ('n','doors','same','named','gen','nbad')}; R['b4_sweep_zero']={k:sw4z[k] for k in ('n','doors','same','named','gen','z0','nbad')}; R['b4_sweep_bad']=sw4['bad']+sw4m['bad']+sw4z['bad']
    R['b4_sweep_ok']=sw4['nbad']==0 and sw4m['nbad']==0 and sw4['n']>=600 and sw4['gen']>0 and sw4['named']>0 and sw4m['gen']>0 and sw4m['n']>=300
    R['b4_sweep_zero_ok']=sw4z['nbad']==0 and sw4z['n']>=400 and sw4z['z0']>0
    await pg.evaluate("wiz=null;render()")
    R['errors_demo']=errs; await ctx.close()

    # 6) pago al mes sin «extra» confuso; faltante sin rojo
    ctx,pg,errs=await nueva()
    await pg.evaluate("loadDemo('base');S.toured=true;save();tab='debts';render()"); await pg.wait_for_timeout(300)
    await pg.click('#planCard [data-action=wiz-open], #view .rc-acciones [data-action=wiz-open]'); await pg.wait_for_timeout(250)
    for i in range(2): await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(250)
    t2=await pg.inner_text('#wBudgetR')
    R['step2_one_line']='antes' in t2 and 'Pagos mínimos' not in t2 and 'xtra' not in t2  # v7.33 · sin cuentas en el paso 2 (6e9 A)
    RED="['rgb(179, 38, 30)','rgb(227, 44, 30)']"   # v7.65: el rojo de día (#B3261E) y el de noche nuevo (#E32C1E, «A: rojo vivo», 20 oct); v7.65.1: sin el de noche viejo (#F08A82), que ya no existe
    await pg.evaluate("wiz=null;loadDemo('tight');save();tab='debts';render()"); await pg.wait_for_timeout(300)
    await pg.click('#planCard [data-action=wiz-open], #view .rc-acciones [data-action=wiz-open]'); await pg.wait_for_timeout(250)
    for i in range(3): await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(250)
    await pg.fill('#wFund','999999'); await pg.dispatch_event('#wFund','input'); await pg.wait_for_timeout(200)
    t3=await pg.inner_text('#wFundR')
    red3=await pg.evaluate(f"[...document.querySelectorAll('#wFundR *')].some(e=>{RED}.includes(getComputedStyle(e).color))")
    R['step3_short_explained']='alcanza por' in t3 and not red3  # v7.33 · el paso 3 ya no trae el recibo (6e9 A)
    await pg.evaluate("wiz=null;tab='today';render()"); await pg.wait_for_timeout(300)
    fc=await pg.evaluate("freeCash()")
    tu=await pg.inner_text('#untilCard')
    redu=await pg.evaluate(f"[...document.querySelectorAll('#untilCard *')].some(e=>{RED}.includes(getComputedStyle(e).color))")
    R['hoy_short_no_red']=fc<0 and 'No alcanza por' in tu and '−' not in tu.split('No alcanza por')[1][:20] and not redu
    R['errors_copy']=errs; await ctx.close()

    # 7) hojas de detalle: cuadran con Hoy; tocar la tarjeta abre la hoja; sin desbordes a 320
    for W,tema,demo in ((390,'light','base'),(320,'dark','house'),(320,'light','tight')):
      ctx,pg,errs=await nueva(W,tema)
      await pg.evaluate(f"loadDemo('{demo}');S.toured=true;S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save();tab='today';render()"); await pg.wait_for_timeout(400)
      k=f'{demo}_{W}'
      await pg.click('#untilCard'); await pg.wait_for_timeout(900)   # v7.64 · 6m.2 a: la cajita entera es el botón
      # spec 6l T6 opción A: el recibo se fue; «Ver de dónde sale ›» lleva a «Tu mes» en Tu plata (antes: receipt_{k} y receipt_no_overflow_{k} sobre la hoja)
      # v8 · fila 35 (6v8.1, capa 52): «Lo que te queda» (#mnTot) sale de #payOrder (.tp-fuera) y el total vive en la franja #moneyCard; se lee de ahí
      rc=await pg.evaluate("""(()=>{const f=freeCash(),p=document.getElementById('payOrder'),mc=document.getElementById('moneyCard'),t=mc?mc.innerText:'';
        return {open:!sheetOpen()&&tab==='savings'&&!!p,tot:t.includes(money(Math.abs(f))),
          over:document.documentElement.scrollWidth>innerWidth||(p?[...p.querySelectorAll('*')]:[]).some(e=>{const r=e.getBoundingClientRect();return r.width&&r.right>innerWidth+.5})};})()""")
      R[f'tumes_{k}']=rc['open'] and rc['tot']
      R[f'tumes_no_overflow_{k}']=not rc['over']
      await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(350)
      hoy=await pg.evaluate("+document.querySelector('#hoursCard [data-roll]').dataset.roll")
      await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(350)
      await pg.click('#totalCard .door'); await pg.wait_for_timeout(400)
      tt=await pg.evaluate("""(()=>{const rows=[...document.querySelectorAll('#sheetBody .row-btn small')].map(s=>s.innerText);
        const live=S.debts.filter(d=>d.balance>.005);
        const hs=rows.map(x=>{const m=x.match(/([\d,]+)\s+h/);return m?+m[1].replace(/,/g,''):0}),ps=rows.map(x=>{const m=x.match(/^(\d+)%/);return m?+m[1]:0});
        return {n:rows.length,live:live.length,h:hs.reduce((a,x)=>a+x,0),dh:Object.values(debtHours()).reduce((a,x)=>a+x,0),p:ps.reduce((a,x)=>a+x,0),lt1:rows.filter(x=>/menos de 1%/.test(x)).length,
          rings:document.querySelectorAll('#sheetBody svg.ring .ring-seg').length,
          over:document.documentElement.scrollWidth>innerWidth||[...document.querySelectorAll('#sheet *')].some(e=>{const r=e.getBoundingClientRect();return r.width&&r.right>innerWidth+.5})};})()""")
      R[f'total_rows_{k}']=tt['n']==tt['live'] and tt['rings']==(min(tt['live'],6) if tt['live']>1 else 0)
      R[f'total_hours_match_hoy_{k}']=tt['h']==0 and tt['dh']==hoy  # v7.52 · la hoja ya no muestra horas (spec 6l A, D2); el reparto por deuda sigue cuadrando con Hoy
      R[f'total_pct_100_{k}']=100-tt['lt1']<=tt['p']<=100
      R[f'total_no_overflow_{k}']=not tt['over']
      await pg.click('#sheetBody .row-btn >> nth=0'); await pg.wait_for_timeout(400)
      R[f'total_row_opens_debt_{k}']=await pg.evaluate("sheetOpen()&&SHCUR&&SHCUR.k.startsWith('hist:')&&!!document.querySelector('#sheetBody .dv')")
      R[f'errors_sheets_{k}']=errs; await ctx.close()

    # 8) arreglos de la revisión de v7.27 (spec 6e7 E)
    ctx,pg,errs=await nueva()
    # historial de ejemplo: cada pago sale del saldo de ese mes y nunca baja más de lo que se debía
    hist=await pg.evaluate("""DEMOS.filter(k=>k!=='base').map(k=>{const D=demoData(k);let ok=true;D.debts.forEach(d=>{const ps=D.payments.filter(p=>p.debt===d.id).sort((a,b)=>a.date.localeCompare(b.date));
      let run=d.balance+ps.reduce((a,p)=>a+(p.total-p.interest-p.ins),0);ps.forEach(p=>{const pr=p.total-p.interest-p.ins;if(pr>run+.01||Math.abs(p.interest-Math.round(run*d.apr/1200))>1)ok=false;run-=pr;});});return ok;})""")
    R['demo_history_forward']=all(hist)
    # v7.52 (spec 6l A, D2) · las horas solo en Hoy y Progreso: ni en las filas de «Tus deudas», ni en «Debés en total», ni en la hoja de la deuda; el reparto por deuda (debtHours) sigue sumando el total
    await pg.evaluate("loadDemo('base');S.toured=true;save();tab='debts';render()"); await pg.wait_for_timeout(300)
    await pg.evaluate("dList=true;render(true)")   # v7.64 · 6m.4 d: las filas están en «Ver todas en lista»
    lst=await pg.evaluate("""[...document.querySelectorAll('#view .row-btn[data-action=dhist]')].map(b=>({n:b.querySelector('.name').firstChild.textContent.trim(),h:!!b.querySelector('.amt small')}))""")
    tot=await pg.evaluate("Math.round(totalDebt()/hourly())")
    dh=await pg.evaluate("Object.values(debtHours()).reduce((a,x)=>a+x,0)")
    await pg.click('#totalCard .door'); await pg.wait_for_timeout(400)
    rng=await pg.evaluate("""[...document.querySelectorAll('#sheetBody .row-btn, #sheetBody .ring-total')].map(b=>/\\d\\s*h\\b/.test(b.innerText))""")
    await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(300)
    hn=await pg.evaluate("shHist(S.debts[1].id);S.debts[1].name"); await pg.wait_for_timeout(400)
    hh_=await pg.evaluate("(()=>{const sh=document.getElementById('sheet'),ft=document.getElementById('fullT');return (sh.classList.contains('full')&&ft?ft.textContent+' ':'')+document.querySelector('#sheetBody').innerText})()")  # v7.81 · spec 6v.2 b/c: en una pantalla completa el nombre (el título) está en #fullT y el h3 va escondido  # v7.65 (6n.9 d): la hoja ya no dice «Hoy todavía debés…»; se mira la hoja entera; await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(300)
    R['debt_hours_one_count']=len(lst)>1 and not any(x['h'] for x in lst) and len(rng)>1 and not any(rng) and dh==tot and bool(hn) and hn in hh_ and 'Hoy todavía debés' not in hh_ and ' h)' not in hh_
    # día de pago real: con 31, en setiembre es «hasta el 30»
    await pg.evaluate("S.payday=31;save();tab='today';render()"); await pg.wait_for_timeout(300)
    hoy=(await pg.inner_text('#untilCard')).replace('\xa0',' ')  # en Hoy «hasta el 30» va con espacios que no se parten. spec 6l T6: el recibo se quitó (antes también lo leía)
    R['payday_real_end']='hasta el 30' in hoy and 'hasta el 31' not in hoy
    await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(300)
    # «Otras N»: su % es la suma de los % de sus filas
    await pg.evaluate("""S.debts=[2490000,2190000,1990000,1790000,550000,330000,330000,330000].map((b,i)=>({id:'o'+i,name:'Deuda '+(i+1),type:'card',balance:b,apr:20,min:20000,due:5,ins:0}));S.payments=[];save();tab='debts';render()"""); await pg.wait_for_timeout(300)
    await pg.click('#totalCard .door'); await pg.wait_for_timeout(400)
    ot=await pg.evaluate("""(()=>{const labs=[...document.querySelectorAll('#sheetBody svg.ring .ring-pct')].map(t=>+t.textContent.replace('%',''));
      const rows=[...document.querySelectorAll('#sheetBody .row-btn small')].map(s=>+(s.innerText.match(/^(\\d+)%/)||[0,0])[1]);return {labs,rows};})()""")
    R['others_label_sums_rows']=len(ot['rows'])==8 and ot['labs'][-1]==sum(ot['rows'][5:])
    R['others_named']=('Otras 3 · %d%%' % sum(ot['rows'][5:])) in await pg.evaluate("(document.querySelector('#sheetBody .ring-other')||{innerText:''}).innerText")
    await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(300)
    # «Otras N» nunca dice 0% (hipoteca grande y dos deudas muy pequeñas; y cinco pequeñas que juntas pasan de 1 %)
    zs=[]
    for bals in ([40000000,3000000,2000000,1000000,500000,150000,100000],[1975000]*5+[25000]*5):
      await pg.evaluate(f"S.debts={bals}.map((b,i)=>({{id:'z'+i,name:'Deuda '+(i+1),type:'card',balance:b,apr:20,min:20000,due:5,ins:0}}));save();tab='debts';render();shTotal()"); await pg.wait_for_timeout(300)
      zs.append(await pg.evaluate("(document.querySelector('#sheetBody .ring-other')||{innerText:''}).innerText")); await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(250)
    R['others_never_zero']='menos de 1%' in zs[0] and '· 1%' in zs[1] and not any('· 0%' in z for z in zs)
    # paso 4: mientras no se toque, la selección sigue a la recomendación
    await pg.evaluate("loadDemo('cards');S.planDone=false;S.toured=true;save();tab='debts';render()"); await pg.wait_for_timeout(300)
    bs=await pg.evaluate("""(()=>{const m=S.debts.reduce((a,d)=>a+d.min+(d.ins||0),0);let lo=null,hi=null;for(let b=Math.ceil(m/1000)*1000;b<m+600000;b+=5000){const h=(simulate(S.debts,b,'snowball').interest-simulate(S.debts,b,'avalanche').interest)/hourly();if(Math.round(h)>=40){if(hi==null)hi=b;}else if(lo==null)lo=b;}return [lo,hi];})()""")
    async def a_paso4(bud):
      m=await pg.evaluate("wizMins()"); await pg.fill('#wBudget',str(bud-m)); await pg.dispatch_event('#wBudget','input'); await pg.wait_for_timeout(150)
      await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(250); await pg.click('.wiz [data-action=wiz-next]'); await pg.wait_for_timeout(250)
      return await pg.evaluate("(()=>{const s=document.querySelector('.wz-sug')||{dataset:{}};return {step:wiz.step,rec:s.dataset.sug?[s.dataset.sug]:[],sel:s.dataset.pick?[s.dataset.pick]:[]};})()")
    if bs[0] and bs[1]:
      await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(250)
      await pg.evaluate("wiz.step=2;render()"); await pg.wait_for_timeout(250)
      r1=await a_paso4(bs[0]); await pg.click('.wiz [data-action=wiz-back]'); await pg.wait_for_timeout(250); await pg.click('.wiz [data-action=wiz-back]'); await pg.wait_for_timeout(250)
      r2=await a_paso4(bs[1])
      R['step4_pick_follows_rec']=r1['step']==4 and r1['sel']==r1['rec']==['snowball'] and r2['sel']==r2['rec']==['avalanche']
      # D5 (spec 6v8.82, Wil 13 nov y 24 nov A): con un camino tocado queda lleno ese y el título es «Tu plan empieza por…». Si el presupuesto cambia entre medio, D5 no define el resultado: este caso queda como hueco, sin cambiar su expectativa.
      await pg.click('.wz-sug [data-action=wiz-choose][data-m=snowball]'); await pg.wait_for_timeout(300); R['step4_choice_goes_5']=await pg.evaluate("[wiz.step,wiz.method]")==[5,'snowball']
      for _ in range(3): await pg.click('.wiz [data-action=wiz-back]'); await pg.wait_for_timeout(250)
      # spec 6v8.82 punto 4 (abierto, fuera de las dos tarjetas de Wil): con un camino tocado, sigue lleno ese toda la pasada aunque la cuenta sugiera el otro
      r3=await a_paso4(bs[1]); R['step4_after_choice_follows_rec']=r3['rec']==['avalanche'] and r3['sel']==['snowball']
    else: R['step4_budgets_found']=False
    R['errors_fixes']=errs; await ctx.close()

    # 9) ejemplos que no borran datos sin preguntar; teclado; la hoja del camino dice lo mismo que Tu plan
    ctx,pg,errs=await nueva()
    await pg.evaluate("loadDemo('base');S.toured=true;save();tab='today';render();shMore()"); await pg.wait_for_timeout(300)
    await pg.click('.demo-list [data-k=cards]'); await pg.wait_for_timeout(400)
    R['demo_unchanged_loads_directly']=await pg.evaluate("S.demo==='cards'&&!askOpen()")
    await pg.evaluate("S.budget+=1000;save();shMore()"); await pg.wait_for_timeout(300)
    b0=await pg.evaluate("S.budget"); await pg.click('.demo-list [data-k=small]'); await pg.wait_for_timeout(300)
    asked=await pg.evaluate("askOpen()"); await pg.click('#confirmNo'); await pg.wait_for_timeout(300)
    R['demo_changed_asks_first']=asked and await pg.evaluate(f"S.demo==='cards'&&S.budget==={b0}")
    await pg.evaluate("shMore()"); await pg.wait_for_timeout(300); await pg.click('.demo-list [data-k=small]'); await pg.wait_for_timeout(300); await pg.click('#confirmYes'); await pg.wait_for_timeout(400)
    R['demo_confirm_yes_loads']=await pg.evaluate("S.demo==='small'")
    await pg.evaluate("S.name='Wilmer';save();loadDemo('house')"); R['demo_keeps_name']=await pg.evaluate("S.name")=='Wilmer'
    # teclado: tarjeta «Hasta que te paguen» y cuadros del paso 4
    await pg.evaluate("loadDemo('base');save();closeSheet();tab='today';render()"); await pg.wait_for_timeout(300)
    await pg.focus('#untilCard'); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(400)
    R['card_keyboard_opens']=await pg.evaluate("!sheetOpen()&&tab==='savings'&&!!document.getElementById('payOrder')")  # spec 6l T6 · Enter en la puerta lleva a «Tu mes» (antes abría el recibo)
    await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(300)
    await pg.evaluate("loadDemo('cards');save();tab='debts';render();wizOpen();wiz.step=4;render()"); await pg.wait_for_timeout(300)  # Camino C: con «base» los dos órdenes son el mismo y no hay fila-puerta; «cards» sí la tiene
    other=await pg.evaluate("document.querySelectorAll('.wz-sug [data-action=wiz-choose]')[1].dataset.m")
    await pg.focus(f'.wz-sug [data-action=wiz-choose][data-m={other}]'); await pg.keyboard.press(' '); await pg.wait_for_timeout(300)
    R['step4_keyboard_selects']=await pg.evaluate("[wiz.step,wiz.method]")==[5,other]
    await pg.evaluate("wiz=null;render()")
    # la hoja del camino nombra la misma primera deuda que Tu plan
    await pg.evaluate("""S=sample();S.onboarded=true;S.toured=true;S.method='snowball';S.budget=100000;S.debts=[{id:'a',name:'Tarjeta A',type:'card',balance:500000,apr:24,min:20000,due:25,ins:0},{id:'b',name:'Préstamo B',type:'loan',balance:495000,apr:24,min:20000,due:5,ins:0}];
      S.payments=[{id:'p1',debt:'b',date:'2026-09-05',total:20000,interest:10200,ins:0}];save();tab='debts';render();shWhy()"""); await pg.wait_for_timeout(400)
    tg=await pg.evaluate("targetDebt().name"); sh=await pg.inner_text('#sheetBody')
    R['method_sheet_matches_plan']='Empezás por' in sh and await pg.evaluate("(n=>{const e=document.querySelector('#sheetBody #whyHero .mx-name');return !!e&&e.textContent===n})", tg)   # v7.101 · 6ba.7: el nombre grande de «Empezás por» es el mismo que el de Tu plan
    R['errors_safety']=errs; await ctx.close()

    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=0))
  malos=[k for k,v in R.items() if v is False or (k.startswith('errors') and v)]
  assert not malos, malos
asyncio.run(main())
