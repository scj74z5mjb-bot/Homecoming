import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · EN-01-T4 (docs/investigacion/2026-09-30/ingles/01-bienvenida.md): tocar el tema borraba el aviso
# de la bienvenida (#onbErr), el de Armá tu plan (#wErr) y el del respaldo (#syErr). Falla con v7.50. SOLO=t4a corre uno.
# Unión con el prototipo (spec 6l F2): la bienvenida va 0 bienvenida, 1–3 preguntas (deuda, pago, lo que te llega), 4 tus horas;
# el nombre ya no se pregunta aquí. Los pasos que la prueba pone a mano son los mismos lugares con el número nuevo.
import asyncio,json
from playwright.async_api import async_playwright
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes
SOLO=_os.environ.get('SOLO')

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,H=844,clock='2026-10-02T10:00:00-06:00',locale='es-CR'):
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,locale=locale); await ctx.add_init_script("window.HC_RESPALDO=true;Object.defineProperty(window,'__v8DobleClic',{get:()=>false,set:()=>{},configurable:true});"); pg=await ctx.new_page(); errs=[]  # v7.62 · U1: respaldo encendido. v8 (6v8.19): seguro del doble clic apagado; toca «Agregar» dos veces en menos de 700 ms; el seguro lo prueban v8/dobleclic.cjs y v8/pagomedias.cjs
      await pg.clock.install(time=clock)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400); return ctx,pg,errs
    async def bienvenida(pg):
      await pg.evaluate("onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;onbStep=6;render()")   # v7.66 · spec 6o.3 b: la revelación es el paso 6 (el 5 es la pregunta de horas)
      await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(150); await pg.click('#tourSkip'); await pg.wait_for_timeout(300)
    async def tema(pg):
      antes=await pg.evaluate("isDark()")
      await pg.click('header [data-action=theme]',force=True); await pg.wait_for_timeout(250)
      assert (await pg.evaluate("isDark()"))!=antes,'el tema no cambió'
    def quiero(k): return not SOLO or SOLO==k
    allerr=[]

    # t4a · bienvenida: aviso de pago mayor que el salario, en los dos idiomas
    for loc in (('es-CR','en-US') if quiero('t4a') else ()):
      ctx,pg,errs=await nueva(locale=loc)
      await pg.evaluate("onbData.debt=100000;onbData.pay=500000;onbStep=4;render()"); await pg.wait_for_timeout(250)
      await pg.fill('#onbIn','300000'); await pg.select_option('#onbDay','15'); await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(200)
      aviso=await pg.evaluate("[document.getElementById('onbErr').textContent,onbStep,onbWarned]")
      assert aviso[0]==await pg.evaluate("t('ob_warn_pay')") and aviso[1]==4 and aviso[2],aviso
      await tema(pg)
      despues=await pg.evaluate("[document.getElementById('onbErr').textContent,onbStep,document.getElementById('onbIn').value]")
      R['t4a_'+loc]={'aviso':aviso[0][:40],'despues_tema':despues[0][:40],'paso':despues[1],'campo':despues[2]}
      assert despues[0]==aviso[0] and despues[1]==4 and despues[2]=='300,000',R['t4a_'+loc]
      # el aviso sigue borrándose al escribir
      await pg.type('#onbIn','0'); await pg.wait_for_timeout(100)
      R['t4a_'+loc]['al_escribir']=await pg.evaluate("document.getElementById('onbErr').textContent")
      assert R['t4a_'+loc]['al_escribir']=='',R['t4a_'+loc]
      allerr+=errs; await ctx.close()

    # t4b · bienvenida: el error de monto vacío también se queda
    if quiero('t4b'):
      ctx,pg,errs=await nueva()
      await pg.evaluate("onbStep=2;render()"); await pg.wait_for_timeout(250)
      await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(150)
      e1=await pg.evaluate("document.getElementById('onbErr').textContent"); assert e1==await pg.evaluate("t('ob_err')"),e1
      await tema(pg)
      R['t4b']=await pg.evaluate("[document.getElementById('onbErr').textContent,onbStep]")
      assert R['t4b'][0]==e1 and R['t4b'][1]==2,R['t4b']
      allerr+=errs; await ctx.close()

    # t4c · Armá tu plan: el error del paso de deudas se queda, y el campo escrito también
    if quiero('t4c'):
      ctx,pg,errs=await nueva(); await bienvenida(pg)
      await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(250); await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(250)
      await pg.fill('#wName','Tarjeta'); await pg.click('[data-action=wiz-add]'); await pg.wait_for_timeout(200)
      e1=await pg.evaluate("document.getElementById('wErr').textContent"); assert e1,'sin error en el paso de deudas'
      await tema(pg)
      R['t4c']=await pg.evaluate("[document.getElementById('wErr').textContent,wiz.step,document.getElementById('wName').value]")
      assert R['t4c'][0]==e1 and R['t4c'][2]=='Tarjeta',R['t4c']
      # con «No la sé» marcada (el cambio que se vuelve a disparar al reponer no debe borrar el error)
      await pg.check('#wUnk'); await pg.click('#sheet.open [data-action=close]'); await pg.wait_for_timeout(800); await pg.click('[data-action=wiz-add]'); await pg.wait_for_timeout(200)
      e2=await pg.evaluate("document.getElementById('wErr').textContent"); assert e2,'sin error con No la sé'
      await tema(pg)
      R['t4c_unk']=await pg.evaluate("[document.getElementById('wErr').textContent,document.getElementById('wUnk').checked]")
      assert R['t4c_unk'][0]==e2 and R['t4c_unk'][1],R['t4c_unk']
      # al escribir, se borra igual que antes
      await pg.type('#wName','x'); await pg.wait_for_timeout(100)
      R['t4c_escribir']=await pg.evaluate("document.getElementById('wErr').textContent"); assert R['t4c_escribir']=='',R['t4c_escribir']
      allerr+=errs; await ctx.close()

    # t4d · respaldo: «Conectar» con un código mal escrito. Con la hoja abierta la sombra tapa el botón del tema
    # (no se puede tocar); el tema solo cambia desde el sistema, y ahí el error y el campo se quedan.
    if quiero('t4d'):
      ctx,pg,errs=await nueva(); await bienvenida(pg)
      await pg.evaluate("S.theme='auto';save();applyTheme();render()"); await pg.wait_for_timeout(200)
      await pg.evaluate("shSyncJoin()"); await pg.wait_for_timeout(350)
      await pg.fill('#syIn','abc'); await pg.click('[data-action=sync-join-go]'); await pg.wait_for_timeout(200)
      e1=await pg.evaluate("document.getElementById('syErr').textContent"); assert e1==await pg.evaluate("t('sy_err_fmt')"),e1
      tapa=await pg.evaluate("(()=>{const r=document.querySelector('header [data-action=theme]').getBoundingClientRect();return document.elementFromPoint(r.x+r.width/2,r.y+r.height/2).id;})()")
      oscuro=await pg.evaluate("isDark()")
      await pg.emulate_media(color_scheme='light' if oscuro else 'dark'); await pg.wait_for_timeout(300)
      R['t4d']={'tapa':tapa,'cambio':await pg.evaluate("isDark()")!=oscuro,'error':(await pg.evaluate("document.getElementById('syErr').textContent"))==e1,
        'campo':await pg.evaluate("document.getElementById('syIn').value"),'hoja':await pg.evaluate("sheetOpen()")}
      assert R['t4d']=={'tapa':'shade','cambio':True,'error':True,'campo':'abc','hoja':True},R['t4d']
      allerr+=errs; await ctx.close()

    R['errores_consola']=allerr
    assert not allerr,allerr
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
