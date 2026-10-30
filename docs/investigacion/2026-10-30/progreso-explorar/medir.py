import asyncio, os, json, sys
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath('app.html'); os.makedirs('med',exist_ok=True)
JS=r"""()=>{const v=document.getElementById('view');const vis=e=>{const r=e.getBoundingClientRect();const s=getComputedStyle(e);return r.width>0&&r.height>0&&s.visibility!='hidden'&&s.display!='none'};
const txt=v.innerText||'';const words=txt.split(/\s+/).filter(w=>/[A-Za-zÁÉÍÓÚáéíóúñÑ]/.test(w)).length;
const nums=(txt.match(/₡\s?[\d,.]+|\d[\d,.]*\s?(h|%|meses|horas)\b/g)||[]).length;
const taps=[...v.querySelectorAll('button,a,[onclick],input,[role=button]')].filter(vis).length;
const cards=[...v.querySelectorAll('.card,section')].filter(e=>vis(e)&&!e.parentElement.closest('.card')).length;
const caj=[...v.querySelectorAll('.cajita')].filter(vis).length;
const imgs=[...v.querySelectorAll('img,svg,canvas')].filter(e=>{const r=e.getBoundingClientRect();return vis(e)&&r.width*r.height>2500}).length;
const H=document.documentElement.scrollHeight;const nav=document.querySelector('nav,.tabbar,#nav');const navH=nav?nav.getBoundingClientRect().height:0;
const heads=[...v.querySelectorAll('.eyebrow,h1,h2,h3')].filter(vis).map(e=>e.innerText.trim().slice(0,40));
return {H,screens:+(H/956).toFixed(2),words,nums,taps,cards,caj,imgs,navH,heads}}"""
async def main():
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for pro in (False,True):
     for theme in ('light',):
      for tab in ('today','debts','savings','progress'):
        if not pro and tab!='savings' and tab!='today': pass
        ctx=await br.new_context(viewport={'width':440,'height':956},device_scale_factor=2,locale='es-CR',color_scheme=theme)
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(APP); await pg.wait_for_timeout(500)
        prov="S.pro={on:true,g:[],q:{on:false,a:0}};" if pro else ""
        await pg.evaluate("S=sample();S.toured=true;S.tips={today:true,debts:true,savings:true,progress:true};"+prov+"save();tab='%s';render()"%tab)
        await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{try{endTour()}catch(e){}}")
        await pg.add_style_tag(content='#toast,.tour,.tour-hole,.tour-block{display:none!important}')
        r=await pg.evaluate(JS); r['tab']=tab; r['pro']=pro; r['errs']=errs
        await pg.screenshot(path=f'med/{tab}-{"pro" if pro else "base"}.png',full_page=True)
        print(json.dumps(r,ensure_ascii=False)); await ctx.close()
    await br.close()
asyncio.run(main())
