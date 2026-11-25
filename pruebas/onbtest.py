import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
import asyncio,json
from playwright.async_api import async_playwright
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes
URL=APP
MUTANTE_FILE=None
if _os.environ.get('MUTANTE')=='1':
    fuente=_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
    texto=open(fuente,encoding='utf-8').read()
    antes='payday:onbDayOk(onbData.day)?+onbData.day:30'
    assert texto.count(antes)==1
    MUTANTE_FILE=_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','mutante-onb-dia.html'))
    open(MUTANTE_FILE,'w',encoding='utf-8').write(texto.replace(antes,'payday:30'))
    URL=APP='file://'+MUTANTE_FILE

async def elegir_dia(pg,dia):
    if not await pg.locator('#onbDay').count():
        await pg.fill('#onbDay',dia)
        return
    existe=await pg.evaluate("v=>[...document.getElementById('onbDay').options].some(o=>o.value===v)",dia)
    if existe:
        await pg.select_option('#onbDay',dia)
    else:
        # Una lista nativa no ofrece 0, 32 ni texto: al asignarlos queda vacía y debe dar el mismo error.
        await pg.evaluate("v=>{const e=document.getElementById('onbDay');e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}",dia)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME); R={}
        async def newpage(lang='es-CR',scheme='light'):
            ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale=lang,color_scheme=scheme); pg=await ctx.new_page(); errs=[]
            pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
            await pg.goto(URL); await pg.wait_for_timeout(500); return ctx,pg,errs
        ctx,pg,errs=await newpage()
        R['welcome_shown']=await pg.evaluate("document.body.classList.contains('onb-mode')&&(()=>{const e=document.querySelector('#view .onb-barrio .bz-escena');return !!e&&getComputedStyle(e).display!=='none'&&!!e.querySelector('img')||document.querySelectorAll('#view .fl-cielo .fl-obj img').length>=34})()&&getComputedStyle(document.querySelector('.tabs')).display==='none'")
        await pg.screenshot(path='o-es-light-0.png')
        await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(400)
        R['name_screen']=await pg.evaluate("!!document.getElementById('onbName')&&!!document.querySelector('[data-action=onb-skip]')")   # spec 6l N (Wilmer, 3 oct): vuelve la pantalla del nombre, con «Saltar»
        await pg.fill('#onbName','Ana'); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(400)   # v7.20: pantalla del nombre
        R['name_enter_advances']=await pg.evaluate("(document.querySelector('.onb .eyebrow')||{}).textContent")=='Paso 1 de 4'
        if not R['name_enter_advances']: await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(400)   # para seguir aunque Intro no haya avanzado
        await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(200)   # empty -> error
        R['empty_rejected']=await pg.evaluate("document.getElementById('onbErr').textContent.length>0&&document.getElementById('onbIn')!==null")
        await pg.fill('#onbIn','12000000'); await pg.screenshot(path='o-es-light-1.png'); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(400)
        await pg.fill('#onbIn','400000'); await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(400)
        await pg.click('[data-action=onb-back]'); await pg.wait_for_timeout(300)
        R['back_keeps_value']=await pg.evaluate("document.getElementById('onbIn').value")=='400,000'
        await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(300)
        # spec 6l A (F2) · la pregunta 3 dice salario, pensión, alquileres o negocio, sin «salario neto» ni «cargas sociales»; quincena y mes flojo en una línea debajo del campo
        R['q3_text']=await pg.evaluate("(()=>{const v=document.getElementById('view').innerText,n=document.querySelector('.onb-note3'),i=document.getElementById('onbIn');return v.includes('Salario, pensión, alquileres o tu negocio.')&&!/salario neto|cargas sociales/i.test(v)&&!!n&&n.textContent.includes('Quincena')&&n.getBoundingClientRect().top>i.getBoundingClientRect().bottom})()")
        await pg.fill('#onbIn','1450000'); await elegir_dia(pg, '15'); await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(500)
        # v7.66 · spec 6o.3 (U6): después de lo que te llega, «¿Cómo es tu semana de trabajo?» (Paso 4 de 4); 40 h son 173 al mes, las horas de antes
        R['hours_step']=await pg.evaluate("onbStep===5&&document.querySelector('.onb .eyebrow').textContent==='Paso 4 de 4'&&document.querySelectorAll('[data-action=onb-hw]').length===4")
        await pg.click('[data-action=onb-hw][data-h="40"]'); await pg.wait_for_timeout(250); await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(500)
        big=await pg.evaluate("hrs(+document.getElementById('revealNum').dataset.roll)+' h'"); exp=round(12000000/(1450000/173))
        R['reveal_hours']=(big,f'{exp:,} h'); R['reveal_ok']=big.strip()==f'{exp:,} h'
        R['reveal_name']=await pg.evaluate("document.querySelector('.onb-reveal').textContent.includes('Ana, tu saldo es información')")
        await pg.screenshot(path='o-es-light-4.png')
        await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(150); await pg.click('#tourSkip');  # v7.24: el recorrido sale solo al entrar await pg.wait_for_timeout(600)
        R['after']=await pg.evaluate("({onb:document.body.classList.contains('onb-mode'),nav:getComputedStyle(document.querySelector('.tabs')).display,debts:S.debts.map(d=>d.name+':'+d.balance+':'+d.min),budget:S.budget,salary:S.salary,sum:monthPayments().reduce((s,x)=>s+x.amount,0)})")
        await pg.screenshot(path='o-es-light-5-hoy.png')
        for tb in ['debts','savings','progress']:
            await pg.evaluate(f"tab='{tb}';render()"); await pg.wait_for_timeout(250)
        await pg.reload(); await pg.wait_for_timeout(500)
        R['reload_stays_in_app']=await pg.evaluate("!document.body.classList.contains('onb-mode')&&S.debts.length===1")
        await pg.evaluate("shSettings();(()=>{const b=document.querySelector('#view .aj-grupo[data-g=datos] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla datos (fila 45, 6v8.40)');b.click()})()"); await pg.wait_for_timeout(300); await pg.click('#sheet.open [data-action=reset]'); await pg.wait_for_timeout(300); await pg.click('#confirmYes'); await pg.wait_for_timeout(500)
        R['reset_back_to_welcome']=await pg.evaluate("document.body.classList.contains('onb-mode')&&!!document.querySelector('[data-action=onb-demo]')")
        await pg.click('[data-action=onb-demo]'); await pg.wait_for_timeout(500)
        R['demo_loads_sample']=await pg.evaluate("S.debts.length===3&&!document.body.classList.contains('onb-mode')")
        R['plural']=await pg.evaluate("[t('wi_months',{n:1}),t('n_months',{n:1}),t('n_months',{n:11}),(S.lang='en',t('n_months',{n:1})),(S.lang='es','')]")
        R['errors_es']=errs; await ctx.close()
        # v7.114 · spec 6bo.8 a: «Día de pago» junto a lo que te llega; vacío o raro no deja seguir y dice wz_err_due (v7.116 · 6bu.19: day_range); «15» sigue y queda en S.payday
        ctx,pg,errs=await newpage()
        await pg.evaluate("onbData.debt=1000000;onbData.pay=50000;onbStep=4;render()"); await pg.wait_for_timeout(400)
        R['day_field']=await pg.evaluate("document.querySelectorAll('#onbDay').length===1&&document.querySelector('label[for=onbDay]').textContent.trim()===t('f_payday')")
        await pg.fill('#onbIn','900000')
        err_due=await pg.evaluate("t('wz_err_due')"); R['day_err_text']=err_due
        R['day_err_text_ok']=err_due=='El día que toca pagar va del 1 al 31.'
        R['day_rejected']={}
        for dia in ('','0','32','1a'):
            await elegir_dia(pg,dia)
            await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(350)
            R['day_rejected'][repr(dia)]=await pg.evaluate("[onbStep,document.getElementById('onbErr').textContent]")
        # v7.116 · 6bu.19 y 116-Q26: la bienvenida deja wz_err_due y dice day_range con el día vacío o fuera de 1–31 (wz_err_due queda para la deuda)
        DAY_RANGE='El día de pago va del 1 al 31.'
        R['day_rejected_ok']=all(v[0]==4 and v[1]==DAY_RANGE for v in R['day_rejected'].values())
        R['day_rejected_ok']=R['day_rejected_ok'] and await pg.locator('#onbDay').count()==1
        await elegir_dia(pg,'15')
        await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(500)
        R['day_15_advances']=await pg.evaluate("onbStep===5")
        await pg.click('[data-action=onb-h-skip]'); await pg.wait_for_timeout(400)
        await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(150)
        if await pg.locator('#tourSkip').count(): await pg.click('#tourSkip'); await pg.wait_for_timeout(300)
        R['day_saved_15']=await pg.evaluate("S.payday===15&&JSON.parse(localStorage.getItem(KEY)).payday===15")
        R['errors_day']=errs; await ctx.close()
        assert R['day_field'] and R['day_err_text_ok'] and R['day_rejected_ok'] and R['day_15_advances'] and R['day_saved_15'] and not R['errors_day'],{k:v for k,v in R.items() if k.startswith('day_') or k=='errors_day'}   # v7.114 · spec 6bo.8 a
        # underwater edge: payment below the monthly interest
        ctx,pg,errs=await newpage()
        await pg.evaluate("onbData.debt=10000000;onbData.pay=50000;onbData.sal=600000;onbStep=6;render()"); await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(150); await pg.click('#tourSkip');  # v7.24: el recorrido sale solo al entrar await pg.wait_for_timeout(400)   # v7.66 · spec 6o.3 b: la revelación es el paso 6 (el 5 es la pregunta de horas)
        import time; t0=time.time()
        for tb in ['today','debts','savings','progress']: await pg.evaluate(f"tab='{tb}';render()")
        R['underwater_render_s']=round(time.time()-t0,2); R['underwater_errors']=errs; await pg.evaluate("tab='debts';render()"); await pg.screenshot(path='o-underwater-debts.png'); await ctx.close()
        # English, dark
        ctx,pg,errs=await newpage('en-US','dark')
        # spec 6l A (F2, D1 b): con el teléfono en inglés la app arranca en español y la píldora de arriba dice «English»; un toque la pasa a inglés
        R['en_lang']=await pg.evaluate("[S.lang,document.getElementById('langPill').textContent,getComputedStyle(document.getElementById('langPill')).display!=='none']")==['es','English',True]
        await pg.click('#langPill'); await pg.wait_for_timeout(300)
        R['en_pill_switches']=await pg.evaluate("[S.lang,document.getElementById('langPill').textContent,document.querySelector('.onb h1').textContent,JSON.parse(localStorage.getItem(KEY)).lang]")==['en','Español','Your pace. Your plan.','en']
        await pg.screenshot(path='o-en-dark-0.png')
        await pg.evaluate("onbData.debt=12000000;onbData.pay=400000;onbData.sal=1450000;onbStep=6;render()"); await pg.wait_for_timeout(300); await pg.screenshot(path='o-en-dark-4.png')   # v7.66 · spec 6o.3 b: la revelación es el paso 6 (el 5 es la pregunta de horas)
        R['errors_en']=errs; await ctx.close(); await b.close()
        print(json.dumps(R,ensure_ascii=False,indent=0))
        malos=[k for k,v in R.items() if v is False or ((k.startswith('errors') or k=='underwater_errors') and v)]   # spec 6l N: ahora falla con código de salida si algo da False
        booleanos=[k for k,v in R.items() if isinstance(v,bool)]
        consolas=[k for k in R if k.startswith('errors') or k=='underwater_errors']
        bien=sum(R[k] is True for k in booleanos)+sum(not R[k] for k in consolas)
        print(f'onbtest: {bien} de {len(booleanos)+len(consolas)} controles')
        assert not malos, malos
try:
    asyncio.run(main())
finally:
    if MUTANTE_FILE and _os.path.exists(MUTANTE_FILE): _os.remove(MUTANTE_FILE)
