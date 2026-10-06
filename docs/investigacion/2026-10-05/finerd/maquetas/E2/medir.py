import os, asyncio, json, sys
from playwright.async_api import async_playwright
CHROME='/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
APP='file://'+os.path.abspath('app/index.html')
TABS={'hoy':'today','deudas':'debts','plata':'savings'}
JS="""()=>{const W=innerWidth,bad=[];document.querySelectorAll('#view button,#view summary,#view .lrow,#view input').forEach(b=>{const r=b.getBoundingClientRect();if(r.width&&getComputedStyle(b).visibility!=='hidden'&&(r.right>W+0.5||r.left<-0.5))bad.push((b.textContent||b.id).trim().slice(0,40)+' '+Math.round(r.left)+'..'+Math.round(r.right))});
 const ov=[...document.querySelectorAll('#view *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.right>W+0.5&&!e.closest('.lsw-pay')}).map(e=>e.className||e.tagName).slice(0,5);
 return {sw:document.documentElement.scrollWidth,W,ok:document.documentElement.scrollWidth<=W,bad,ov}}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME); errs=[]; out={}
        for W in (320,360,390):
          for tema in ('light','dark'):
            ctx=await b.new_context(viewport={'width':W,'height':844},device_scale_factor=2,color_scheme=tema,has_touch=False)
            pg=await ctx.new_page(); pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
            await pg.clock.set_fixed_time('2026-10-05T15:00:00'); await pg.goto(APP); await pg.wait_for_timeout(400)
            await pg.evaluate("loadDemo('base');S.lang='es';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';save();applyTheme();tab='today';render()"%tema)
            for k,v in TABS.items():
                await pg.evaluate("tab='%s';render();window.scrollTo(0,0)"%v); await pg.wait_for_timeout(300)
                out[f'{k}-{W}-{tema}']=await pg.evaluate(JS)
            # plan abierto
            await pg.evaluate("tab='debts';render()"); await pg.click('#planCard>summary'); await pg.wait_for_timeout(200)
            out[f'deudas-plan-abierto-{W}-{tema}']=await pg.evaluate(JS)
            if W in (320,390):
                await pg.evaluate("document.getElementById('planCard').scrollIntoView()"); await pg.wait_for_timeout(200)
                await pg.screenshot(path=f'capturas/extra-plan-abierto-{W}-{"dia" if tema=="light" else "noche"}.png')
            # deslizar
            await pg.evaluate("tab='debts';render();window.scrollTo(0,0)"); await pg.wait_for_timeout(200)
            r=await pg.evaluate("(()=>{const r=document.querySelector('.lsw .lrow').getBoundingClientRect();return [r.left,r.top,r.width,r.height]})()")
            x=r[0]+r[2]*0.7; y=r[1]+r[3]/2
            await pg.mouse.move(x,y); await pg.mouse.down(); await pg.mouse.move(x-40,y,steps=4); await pg.mouse.move(x-90,y,steps=4); await pg.mouse.up(); await pg.wait_for_timeout(400)
            st=await pg.evaluate("({open:!!document.querySelector('.lsw.open'),sheet:!!document.querySelector('#sheet.open,.sheet.open,#sheet[open]')})")
            out[f'deslizar-{W}-{tema}']=st
            await pg.evaluate("document.querySelector('.lsw').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'capturas/extra-deslizar-{W}-{"dia" if tema=="light" else "noche"}.png')
            # tocar «Ya pagué» revelado abre la confirmación
            await pg.click('.lsw.open .lsw-pay'); await pg.wait_for_timeout(500)
            out[f'pagar-revelado-{W}-{tema}']=await pg.evaluate("(()=>{const s=document.getElementById('sheet');return s?s.className+' | '+(s.textContent||'').trim().slice(0,60):'sin #sheet'})()")
            await ctx.close()
        await b.close()
    print(json.dumps(out,ensure_ascii=False,indent=0)); print('errores:',errs or 'ninguno')
asyncio.run(main())
