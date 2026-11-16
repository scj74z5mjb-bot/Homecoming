# uso: python3 07_verificar.py <index.html> <etiqueta> <carpeta_capturas>
# Abre la app en Chromium a 440x956 DPR 3, de dia y de noche: errores de consola, imagenes rotas en todas las pantallas, y capturas de bienvenida y Hoy.
import sys,json,asyncio,os
from playwright.async_api import async_playwright
APP='file://'+sys.argv[1];LAB=sys.argv[2];OUT=sys.argv[3];os.makedirs(OUT,exist_ok=True)
CHROME='/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
BROKEN="""(ctx)=>{const bad=[];let n=0;for(const im of document.querySelectorAll('img')){n++;if(!(im.complete&&im.naturalWidth>0))bad.push({ctx,src:(im.getAttribute('src')||'').slice(0,60),cls:im.className});}return {n,bad};}"""
SHEETS=["shMonth()","shCuotas()","shTotal()","shFundLog()","shSavNext()","shWay()","shExtra()","shHist(S.debts[0].id)","shWhy()","shWhatIf()","shYearlyView(S.yearly[0]&&S.yearly[0].id)","shEss()","shSettings()","shStk('plan')"]
async def run(scheme):
    R=dict(esquema=scheme,errores=[],imgs_total=0,rotas=[],fallos_ev=[])
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        ctx=await b.new_context(viewport={'width':440,'height':956},device_scale_factor=3,locale='es-CR',color_scheme=scheme,reduced_motion='reduce')
        pg=await ctx.new_page()
        pg.on('pageerror',lambda e:R['errores'].append('pageerror: '+str(e)[:200]))
        pg.on('console',lambda m:R['errores'].append('console.'+m.type+': '+m.text[:200]) if m.type in('error','warning') else None)
        pg.on('requestfailed',lambda r:R['errores'].append('requestfailed: '+r.url[:100]))
        pg.on('response',lambda r:R['errores'].append(f'http {r.status}: '+r.url[:100]) if r.status>=400 else None)
        async def chk(name):
            await pg.wait_for_timeout(300)
            try:
                x=await pg.evaluate(BROKEN,name);R['imgs_total']+=x['n'];R['rotas']+=x['bad']
            except Exception as e: R['fallos_ev'].append(name+' '+str(e)[:100])
        async def ev(js):
            try: await pg.evaluate(js)
            except Exception as e: R['fallos_ev'].append(js[:50]+' '+str(e)[:100])
        await pg.goto(APP);await pg.wait_for_timeout(1500)
        await pg.screenshot(path=f'{OUT}/{LAB}_bienvenida_{scheme}.png');await chk('bienvenida')
        for st in range(1,6):
            await ev(f"Object.assign(onbData,{{sal:900000,debt:3000000}});onbStep={st};render()");await chk(f'onb{st}')
        await ev("S=sample();S.onboarded=true;S.name='Wilmer';S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save();onbStep=0;tab='today';render()")
        await pg.wait_for_timeout(3200)
        await pg.screenshot(path=f'{OUT}/{LAB}_hoy_{scheme}.png');await chk('hoy')
        await pg.screenshot(path=f'{OUT}/{LAB}_hoy_pagina_{scheme}.png',full_page=True)
        for tb in ('debts','savings','progress'):
            await ev(f"tab='{tb}';render()");await chk('tab_'+tb)
            await pg.wait_for_timeout(800)
            await pg.screenshot(path=f'{OUT}/{LAB}_{tb}_{scheme}.png')
        await ev("tab='today';justPaid=true;render()");await chk('hoy_justPaid');await ev("justPaid=false;render()")
        for sh in SHEETS:
            await ev("tab='today';render()");await ev(sh);await chk('hoja '+sh);await ev("closeSheet(true)")
        await ev("wizOpen()");await chk('wiz0')
        for st in range(1,7): await ev(f"if(wiz){{wiz.step={st};}}render()");await chk(f'wiz{st}')
        await ev("wiz=null;tab='progress';render()")
        for f in (0,0.1,0.3,0.5,0.7,1): await ev(f"$('jarHero')&&($('jarHero').innerHTML=jarArt({f}))");await chk(f'jarro{f}')
        await b.close()
    return R
res={s:asyncio.run(run(s)) for s in ('light','dark')}
json.dump(res,open(f'{OUT}/verificacion_{LAB}.json','w'),indent=1,ensure_ascii=False)
for s,r in res.items(): print(LAB,s,'imgs',r['imgs_total'],'rotas',len(r['rotas']),'errores',r['errores'][:5],'fallos_ev',len(r['fallos_ev']))
