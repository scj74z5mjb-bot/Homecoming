import sys, os, asyncio, json
from playwright.async_api import async_playwright
CHROME=os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
JS=sys.argv[2] if len(sys.argv)>2 else ''
async def main():
    app='file://'+os.path.abspath('maq-E1/app/index.html')
    async with async_playwright() as p:
        b=await (p.webkit.launch() if os.environ.get('MOTOR')=='webkit' else p.chromium.launch(executable_path=CHROME))
        out={}
        for W in [int(x) for x in sys.argv[1].split(',')]:
          for tema in ['light','dark']:
            ctx=await b.new_context(viewport={'width':W,'height':844},device_scale_factor=1,locale='es-CR',color_scheme=tema)
            pg=await ctx.new_page(); errs=[]
            pg.on('pageerror',lambda e:errs.append(str(e)))
            pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
            await pg.clock.set_fixed_time('2026-10-05T15:00:00')
            await pg.goto(app); await pg.wait_for_timeout(400)
            await pg.evaluate("loadDemo('base');S.lang='es';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';save();applyTheme();tab='today';render()"%tema)
            for k in ['today','debts','savings']:
                await pg.evaluate("tab='%s';render();window.scrollTo(0,0)"%k); await pg.wait_for_timeout(2200)
                r=await pg.evaluate("""()=>{const W=innerWidth;const bad=[...document.querySelectorAll('#view button,#view a,#view .big,#view .num')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&(r.right>W+0.5||r.left<-0.5||e.scrollWidth>e.clientWidth+1)}).map(e=>(e.className||e.tagName)+':'+(e.textContent||'').trim().slice(0,30));
                  return {scroll:document.documentElement.scrollWidth,inner:W,ok:document.documentElement.scrollWidth<=W,cortados:bad}}""")
                if JS: r['extra']=await pg.evaluate(JS)
                out[f'{W}/{tema}/{k}']=r
            out[f'{W}/{tema}/errores']=errs
            await ctx.close()
        await b.close()
    print(json.dumps(out,ensure_ascii=False,indent=1))
asyncio.run(main())
