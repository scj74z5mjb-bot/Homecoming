# Mide, en el app real (Chromium), a que tamano CSS se pinta cada imagen de WEBP en cada pantalla.
# uso: python3 02_tamanos_mostrados.py <index.html> <salida.json>
import sys,json,asyncio
from playwright.async_api import async_playwright
APP='file://'+sys.argv[1];OUT=sys.argv[2]
CHROME='/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
COLLECT="""(ctxname)=>{
 if(!window.__rev){window.__rev={};for(const k in WEBP)for(const v in WEBP[k]){const s=WEBP[k][v];(window.__rev[s]=window.__rev[s]||[]).push(k+'.'+v);}}
 const out=[];
 for(const im of document.querySelectorAll('img')){const s=im.getAttribute('src')||'';if(!s.startsWith('data:image/webp'))continue;
  const r=im.getBoundingClientRect();const keys=window.__rev[s]||['?'];
  // ancestor transform scale not included in rect? rect includes transforms. ok
  out.push({ctx:ctxname,keys:keys.join('|'),nw:im.naturalWidth,nh:im.naturalHeight,w:+r.width.toFixed(1),h:+r.height.toFixed(1),cw:im.clientWidth,vw:innerWidth,cls:(im.className||'')+' < '+(im.parentElement?im.parentElement.className:'')});}
 return out;}"""
SHEETS=["shMonth()","shCuotas()","shTotal()","shFundLog()","shSavNext()","shWay()","shExtra()","shHist(S.debts[0].id)","shWhy()","shWhatIf()","shWhatIf('extra')","shYearlyView(S.yearly[0]&&S.yearly[0].id)","shEss()","shSettings()","shStk('plan')","shStk('ontime1')","shStk('h8')","shStk('fund1')","shStk('s_early')"]
async def run(W,H,dpr,scheme):
    res=[];errs=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=dpr,locale='es-CR',color_scheme=scheme)
        pg=await ctx.new_page()
        pg.on('pageerror',lambda e:errs.append('pageerror '+str(e)[:200]))
        pg.on('console',lambda m:errs.append('console '+m.text[:200]) if m.type=='error' else None)
        await pg.goto(APP);await pg.wait_for_timeout(600)
        async def grab(name):
            await pg.wait_for_timeout(350)
            try: res.extend(await pg.evaluate(COLLECT,name))
            except Exception as e: errs.append('collect '+name+' '+str(e)[:120])
        async def ev(js):
            try: await pg.evaluate(js)
            except Exception as e: errs.append('ev '+js[:40]+' '+str(e)[:120])
        await grab('bienvenida')
        for st in range(1,6):
            await ev(f"Object.assign(onbData,{{sal:900000,debt:3000000}});onbStep={st};render()");await grab(f'onb{st}')
        await ev("S=sample();S.onboarded=true;S.name='Wilmer';S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save();tab='today';render()")
        for tb in ('today','debts','savings','progress'):
            await ev(f"tab='{tb}';render()");await grab('tab_'+tb)
        await ev("tab='today';justPaid=true;render()");await grab('hoy_justPaid');await ev("justPaid=false;render()")
        for sh in SHEETS:
            for tb in ('today','progress'):
                await ev(f"tab='{tb}';render()")
                await ev(sh.replace('()','()'))
                await grab('hoja '+sh+' en '+tb)
                await ev("closeSheet(true)");await pg.wait_for_timeout(200)
                if sh.startswith(('shMonth','shCuotas','shTotal','shFundLog','shSavNext','shWay','shExtra','shHist','shWhy','shWhatIf','shYearly','shEss','shSettings')): break
        await ev("wizOpen()");await grab('wiz0')
        for st in range(1,7):
            await ev(f"if(wiz){{wiz.step={st};}}render()");await grab(f'wiz{st}')
        # jarro en varios niveles
        for f in (0,0.1,0.3,0.5,0.7,1):
            await ev(f"closeSheet(true);wiz=null;tab='progress';render();$('jarHero')&&($('jarHero').innerHTML=jarArt({f}))");await grab(f'jarro{f}')
        await b.close()
    return res,errs
if __name__=='__main__':
    allr={}
    for name,(W,H,dpr,sch) in {'440_dia':(440,956,3,'light'),'440_noche':(440,956,3,'dark'),'768_dia':(768,1024,2,'light'),'1280_dia':(1280,900,1,'light')}.items():
        r,e=asyncio.run(run(W,H,dpr,sch));allr[name]=dict(imgs=r,errs=e)
        print(name,len(r),'imgs',len(e),'errs',e[:6])
    json.dump(allr,open(OUT,'w'))
