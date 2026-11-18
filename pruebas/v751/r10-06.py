import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R10-06 · el lector sabe qué quedó elegido (docs/investigacion/2026-09-30/revision-codigo/R10.md).
# La pestaña activa lleva aria-current="page"; cada botón de .seg y cada .chip lleva aria-pressed="true|false",
# y sigue diciendo la verdad después de tocar (también en los .seg que cambian sin volver a dibujar).
# Falla con v7.50. SOLO=c1 corre uno.
# Unión con el prototipo (spec 6l): la moneda está en la hoja «Más ›» de Ajustes B (F5); la hoja de la deuda y el paso 1 de
# Armá tu plan tienen tres tipos (compra a cuotas); y en la bienvenida el idioma es una sola píldora que dice el otro idioma
# (F2): ahí el lector sabe cuál quedó por el idioma de la página, y la píldora no dice que está apretada.
# v7.64 (spec 6m.13 b y c, P24): la moneda tiene su fila «Moneda ₡ ›» en Ajustes (data-action=cur-sheet) y su hoja con las cinco monedas; «Más» ya no la trae.
import asyncio,json
from playwright.async_api import async_playwright
SOLO=_os.environ.get('SOLO')

# lo que se ve (clase on) tiene que coincidir con lo que se anuncia (aria-pressed)
JS_SEG="[...document.querySelectorAll(SEL)].map(x=>[x.classList.contains('on'),x.getAttribute('aria-pressed')])"

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,H=844,clock='2026-09-30T10:00:00-06:00'):
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,locale='es-CR'); pg=await ctx.new_page(); errs=[]
      await pg.clock.install(time=clock)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400); return ctx,pg,errs
    async def ejemplo(pg):
      await pg.evaluate("loadDemo('base');S.toured=true;save();render()"); await pg.wait_for_timeout(300)
    async def seg(pg,sel):
      return await pg.evaluate(JS_SEG.replace('SEL','`'+sel+'`'))
    def bien(pares,n=None,uno=True):
      # cada botón dice lo mismo que su clase; si uno=True, exactamente uno está elegido
      assert pares and all(a==(s=='true') and s in ('true','false') for a,s in pares),pares
      if n is not None: assert len(pares)==n,pares
      if uno: assert sum(1 for a,_ in pares if a)==1,pares
    def quiero(k): return not SOLO or SOLO==k
    allerr=[]

    # c1 · pestañas: solo la activa lleva aria-current="page", y cambia al tocar cada una
    if quiero('c1'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      R['c1']=[]
      for k in ('today','debts','savings','progress','today'):
        await pg.click(f'#nav [data-tab={k}]'); await pg.wait_for_timeout(350)
        cur=await pg.evaluate("[...document.querySelectorAll('#nav .tab')].map(x=>[x.dataset.tab,x.classList.contains('on'),x.getAttribute('aria-current')])")
        R['c1'].append(cur)
        assert len(cur)==4,cur
        assert [x for x in cur if x[2]=='page']==[[k,True,'page']],cur
        assert all(x[2] is None for x in cur if x[0]!=k),cur
      allerr+=errs; await ctx.close()

    # c2 · Ajustes: idioma y tema (.seg que se vuelven a dibujar) y moneda (.chip)
    if quiero('c2'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      # 16a (6l Q): idioma y tema están cada uno en su hoja chica, que se abre desde su fila de Ajustes
      await pg.evaluate("shSettings()"); await pg.wait_for_timeout(350); await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=app] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla app (fila 45, 6v8.40)');b.click()})()"); await pg.click('#sheet.open .door[data-k=lang]'); await pg.wait_for_timeout(350)
      R['c2']={'lang':await seg(pg,'[data-action=lang]')}
      await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(350); await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=app] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla app (fila 45, 6v8.40)');b.click()})()"); await pg.click('#sheet.open .door[data-k=theme]'); await pg.wait_for_timeout(350)
      R['c2']['theme']=await seg(pg,'[data-action=theme-set]')
      await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(350)
      await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=app] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla app (fila 45, 6v8.40)');b.click()})()"); await pg.click('#sheet.open [data-action=cur-sheet]'); await pg.wait_for_timeout(350)
      R['c2']['cur']=await seg(pg,'[data-action=currency]')
      bien(R['c2']['lang'],2); bien(R['c2']['theme'],3); bien(R['c2']['cur'],5)
      assert R['c2']['lang'][0]==[True,'true'] and R['c2']['cur'][0]==[True,'true'],R['c2']
      await pg.click('[data-action=currency][data-c="$"]'); await pg.wait_for_timeout(350)
      R['c2']['cur_usd']=await seg(pg,'[data-action=currency]')
      await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(350); await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=app] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla app (fila 45, 6v8.40)');b.click()})()"); await pg.click('#sheet.open .door[data-k=theme]'); await pg.wait_for_timeout(350)
      await pg.click('[data-action=theme-set][data-t=dark]'); await pg.wait_for_timeout(350)
      R['c2']['theme_dark']=await seg(pg,'[data-action=theme-set]')
      bien(R['c2']['theme_dark'],3); bien(R['c2']['cur_usd'],5)
      assert R['c2']['theme_dark'][2]==[True,'true'] and R['c2']['cur_usd'][1]==[True,'true'],R['c2']
      await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(350); await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=app] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla app (fila 45, 6v8.40)');b.click()})()"); await pg.click('#sheet.open .door[data-k=lang]'); await pg.wait_for_timeout(350)
      await pg.click('[data-action=lang][data-l=en]'); await pg.wait_for_timeout(350)
      R['c2']['lang_en']=await seg(pg,'[data-action=lang]'); bien(R['c2']['lang_en'],2); assert R['c2']['lang_en'][1]==[True,'true'],R['c2']
      allerr+=errs; await ctx.close()

    # c3 · Deudas: «Orden de ataque» (chips) y ¿Y si…? (chips)
    if quiero('c3'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      # v7.61 (spec, cierre de v7.60, punto 9): los chips del orden salen solo si los dos órdenes dan un plan distinto; con el ejemplo «base» dan lo mismo y no salen. Se usa el ejemplo «split» («Dos caminos distintos»)
      await pg.evaluate("loadDemo('split');S.toured=true;save();render()"); await pg.wait_for_timeout(300)
      await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(350)
      R['c3']={'orden':await seg(pg,'[data-action=method]')}; bien(R['c3']['orden'],2)
      otro='avalanche' if R['c3']['orden'][0][0] else 'snowball'
      await pg.click(f'[data-action=method][data-m={otro}]'); await pg.wait_for_timeout(350)
      R['c3']['orden2']=await seg(pg,'[data-action=method]'); bien(R['c3']['orden2'],2)
      assert R['c3']['orden2'][1 if otro=='avalanche' else 0]==[True,'true'],R['c3']
      await pg.evaluate("shWhatIf('extra')"); await pg.wait_for_timeout(350)
      R['c3']['ysi']=await seg(pg,'.chip[data-action=whatif]'); bien(R['c3']['ysi'],4); assert R['c3']['ysi'][0]==[True,'true'],R['c3']
      await pg.click('[data-action=whatif][data-k=raise]'); await pg.wait_for_timeout(350)
      R['c3']['ysi2']=await seg(pg,'.chip[data-action=whatif]'); bien(R['c3']['ysi2'],4); assert R['c3']['ysi2'][1]==[True,'true'],R['c3']
      allerr+=errs; await ctx.close()

    # c4 · los .seg que cambian sin volver a dibujar: tipo en la hoja de deuda, «Cada año / Una sola vez», tipo en Armá tu plan
    if quiero('c4'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      await pg.evaluate("shDebt(S.debts[0].id)"); await pg.wait_for_timeout(350)
      R['c4']={'dType':await seg(pg,'#dType button')}; bien(R['c4']['dType'],3)
      otro='loan' if R['c4']['dType'][0][0] else 'card'
      await pg.click(f'#dType [data-v={otro}]'); await pg.wait_for_timeout(200)
      R['c4']['dType2']=await seg(pg,'#dType button'); bien(R['c4']['dType2'],3); assert R['c4']['dType2'][1 if otro=='loan' else 0]==[True,'true'],R['c4']
      await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(400)
      await pg.evaluate("shYearly('')"); await pg.wait_for_timeout(350)
      R['c4']['yRep']=await seg(pg,'#yRep button'); bien(R['c4']['yRep'],2); assert R['c4']['yRep'][0]==[True,'true'],R['c4']
      await pg.click('#yRep [data-v="1"]'); await pg.wait_for_timeout(200)
      R['c4']['yRep2']=await seg(pg,'#yRep button'); bien(R['c4']['yRep2'],2); assert R['c4']['yRep2'][1]==[True,'true'],R['c4']
      await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(400)
      await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(250); await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(250)
      R['c4']['wType']=await seg(pg,'#wType button'); bien(R['c4']['wType'],3); assert R['c4']['wType'][0]==[True,'true'],R['c4']
      await pg.click('#wType [data-v=loan]'); await pg.wait_for_timeout(200)
      R['c4']['wType2']=await seg(pg,'#wType button'); bien(R['c4']['wType2'],3); assert R['c4']['wType2'][1]==[True,'true'],R['c4']
      # cambiar el tema en Armá tu plan vuelve a dibujar y repone «Préstamo»: el aria-pressed también
      await pg.click('[data-action=theme]'); await pg.wait_for_timeout(400)
      R['c4']['wType_tema']=await seg(pg,'#wType button'); bien(R['c4']['wType_tema'],3); assert R['c4']['wType_tema'][1]==[True,'true'],R['c4']
      allerr+=errs; await ctx.close()

    # c5 · bienvenida: Español / English
    if quiero('c5'):
      ctx,pg,errs=await nueva()
      PILL="({html:document.documentElement.lang,pill:[...document.querySelectorAll('[data-action=onb-lang]')].map(x=>[x.dataset.l,x.textContent,x.getAttribute('lang'),x.getAttribute('aria-pressed')])})"
      R['c5']={'onb':await pg.evaluate(PILL)}; assert R['c5']['onb']=={'html':'es-CR','pill':[['en','English','en',None]]},R['c5']
      await pg.click('[data-action=onb-lang][data-l=en]'); await pg.wait_for_timeout(350)
      R['c5']['onb_en']=await pg.evaluate(PILL); assert R['c5']['onb_en']=={'html':'en','pill':[['es','Español','es-CR',None]]},R['c5']
      allerr+=errs; await ctx.close()

    R['errores_consola']=allerr
    assert not allerr,allerr
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))

asyncio.run(main())
