# «Lo que se ve sin bajar», con el MISMO guion para F1, F2 y F3 (Chromium, reloj fijo, loadDemo('base')), 5 pantallas, Hoy y Deudas.
# Un elemento cuenta como visible si su rectángulo ENTERO queda por encima de la barra de pestañas (y por debajo del borde de arriba de la pantalla).
# python3 medir-igual.py [salida.json]      (las rutas son las del scratchpad; export CHROME=...)
import sys, os, json, asyncio
from playwright.async_api import async_playwright
CHROME=os.environ.get('CHROME','/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
SP='/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad'
APPS=os.environ.get('APPS_BASE', SP)  # por si se quiere medir otra carpeta
PANTALLAS=[(390,844),(375,667),(375,647),(390,664),(320,568)]
SEL={
 'F1':{'hoy':{'horas':'#hoursCard','pago':'#view .lrow.hot','ya_pague':'#view [data-action=pay]','caja_hasta':'#untilCard','caja_debes':'#owedCard','extra':'#extraCard'},
       'deudas':{'total':'#totalCard','item1':'#view .lrow.f1d >> nth=0','saldo1':'#view .lrow.f1d >> nth=0 >> .lamt','item2':'#view .lrow.f1d >> nth=1','item3':'#view .lrow.f1d >> nth=2','agregar':'#view .add'}},
 'F2':{'hoy':{'horas':'#hoursCard','pago':'#view .focus-card','ya_pague':'#view [data-action=pay]','caja_hasta':'#untilCard','caja_debes':'#owedCard','extra':'#extraCard'},
       'deudas':{'total':'#totalCard','item1':'.f2-sobre >> nth=0','saldo1':'.f2-sobre >> nth=0 >> .f2-amt','ya_pague1':'.f2-sobre >> nth=0 >> .btn','puntitos':'.f2-pos','lista':'#f2Tog','agregar':'#view .add'}},
 'F3':{'hoy':{'horas':'#hoursCard','pago':'#payCard','ya_pague':'#view [data-action=pay]','caja_hasta':'#untilCard','caja_debes':'#owedCard','extra':'#extraCard'},
       'deudas':{'total':'#totalCard','item1':'.f2-sobre >> nth=0','saldo1':'.f2-sobre >> nth=0 >> .f2-amt','ya_pague1':'.f2-sobre >> nth=0 >> .btn','puntitos':'.f2-pos','lista':'#f2Tog','agregar':'#view .add'}},
}
TABS={'hoy':'today','deudas':'debts'}
async def rect(pg,s):
    loc=pg.locator(s).first
    if await loc.count()==0: return None
    return await loc.evaluate("e=>{const r=e.getBoundingClientRect();return [Math.round(r.top),Math.round(r.bottom),Math.round(r.left),Math.round(r.right)]}")
async def main():
    out={}; errs={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        for m in ('F1','F2','F3'):
            for (W,H) in PANTALLAS:
                ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,locale='es-CR')
                pg=await ctx.new_page(); e=[]
                pg.on('pageerror',lambda x:e.append(str(x))); pg.on('console',lambda c:e.append(c.text) if c.type=='error' else None)
                await pg.clock.set_fixed_time('2026-10-05T15:00:00')
                await pg.goto('file://'+f'{APPS}/maq-{m}/app/index.html'); await pg.wait_for_timeout(400)
                await pg.evaluate("loadDemo('base');S.lang='es';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};save();tab='today';render()")
                await pg.wait_for_timeout(600)
                for pant,sels in SEL[m].items():
                    await pg.evaluate(f"tab='{TABS[pant]}';render();window.scrollTo(0,0)"); await pg.wait_for_timeout(2500)
                    tabs=await pg.evaluate("Math.round(document.querySelector('nav.tabs').getBoundingClientRect().top)")
                    d={'tabsTop':tabs,'docH':await pg.evaluate("document.documentElement.scrollHeight"),'sw':await pg.evaluate("document.documentElement.scrollWidth"),'W':W}
                    for k,s in sels.items():
                        r=await rect(pg,s); d[k]=r; d[k+'_entero']=(r is not None and r[1]<=tabs and r[0]>=0)
                    if pant=='deudas' and m=='F1': d['filas_enteras']=sum(1 for k in ('item1','item2','item3') if d[k+'_entero'])
                    out[f'{m} {pant} {W}x{H}']=d
                errs[f'{m} {W}x{H}']=e
                await ctx.close()
        await b.close()
    res={'medidas':out,'errores':errs}
    json.dump(res,open(sys.argv[1] if len(sys.argv)>1 else SP+'/igualar/medidas-igual.json','w'),ensure_ascii=False,indent=1)
    print('errores de consola:',{k:v for k,v in errs.items() if v} or 'ninguno')
asyncio.run(main())
