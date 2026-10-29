import asyncio, json, sys
sys.path.insert(0,'.')
import maq
from playwright.async_api import async_playwright
async def ev(pg,js):
  try: return await pg.evaluate(js)
  except Exception as e: return 'ERR '+str(e)[:80]
async def main():
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path=maq.CH)
    for theme in ('light','dark'):
      ctx=await br.new_context(viewport={'width':440,'height':956},device_scale_factor=3,locale='es-CR',color_scheme=theme)
      pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.goto(maq.APP); await pg.wait_for_timeout(400)
      await pg.evaluate("S=sample();S.toured=true;S.tips={today:true,debts:true,savings:true,progress:true};S.pro={on:true,g:[],q:{on:false,a:0}};save();tab='savings';render()")
      await pg.wait_for_timeout(600); await pg.evaluate("()=>{try{endTour()}catch(e){}}")
      await pg.add_style_tag(content=maq.KCSS(theme=='dark')+maq.CSS+'#toast,.tour,.tour-hole,.tour-block{display:none!important}')
      await pg.evaluate("h=>{document.getElementById('view').innerHTML=h;window.scrollTo(0,0)}",maq.B1c()); await pg.wait_for_timeout(300)
      out={'theme':theme}
      out['ink']=await ev(pg,"()=>getComputedStyle(document.documentElement).getPropertyValue('--ink').trim()")
      out['cajitas']=await ev(pg,"()=>[...document.querySelectorAll('.cajita')].map(c=>{const r=c.getBoundingClientRect();return [c.innerText.split('\\n')[0],Math.round(r.width),Math.round(r.height),Math.round(r.bottom)]})")
      out['viewH']=await ev(pg,"()=>innerHeight")
      out['chev']=await ev(pg,"()=>[...document.querySelectorAll('.cajita .chev')].slice(0,1).map(c=>{const r=c.getBoundingClientRect();return [Math.round(r.width),Math.round(r.height)]})")
      out['dotsize']=await ev(pg,"()=>{const d=document.querySelector('.cajita .mk-dot');const r=d.getBoundingClientRect();return [r.width,r.height]}")
      await pg.evaluate("h=>openSheet(h)",maq.B3c()); await pg.wait_for_timeout(700)
      out['D3_colorbtns']=await ev(pg,"()=>[...document.querySelectorAll('#sheet button[aria-label]')].filter(b=>b.getAttribute('aria-label').startsWith('Color de')).map(b=>{const r=b.getBoundingClientRect();return [b.getAttribute('aria-label'),Math.round(r.width),Math.round(r.height),Math.round(r.bottom)]})")
      out['D3_inputs']=await ev(pg,"()=>[...document.querySelectorAll('#sheet input')].map(b=>{const r=b.getBoundingClientRect();return [Math.round(r.height),Math.round(r.bottom)]})")
      out['D3_guardar']=await ev(pg,"()=>{const b=[...document.querySelectorAll('#sheet button')].find(b=>b.innerText.trim()==='Guardar');const r=b.getBoundingClientRect();return [Math.round(r.height),Math.round(r.bottom)]}")
      await ev(pg,"()=>{try{closeSheet()}catch(e){}}"); await pg.wait_for_timeout(600)
      await pg.evaluate("h=>openSheet(h)",maq.B4c()); await pg.wait_for_timeout(700)
      out['D4_circles']=await ev(pg,"()=>[...document.querySelectorAll('#sheet button[aria-label]')].filter(b=>/^Color \\d/.test(b.getAttribute('aria-label'))).map(b=>{const r=b.getBoundingClientRect();return [b.getAttribute('aria-label'),Math.round(r.width),Math.round(r.height),Math.round(r.left),Math.round(r.right)]})")
      out['D4_selected_border']=await ev(pg,"()=>{const b=[...document.querySelectorAll('#sheet button[aria-label]')].find(b=>b.getAttribute('aria-label')==='Color 3');return getComputedStyle(b).borderColor+' '+getComputedStyle(b).borderWidth}")
      out['D4_text']=await ev(pg,"()=>document.querySelector('#sheet').innerText.replace(/\\n+/g,' | ')")
      out['errs']=errs
      print(json.dumps(out,ensure_ascii=False))
      await ctx.close()
    await br.close()
asyncio.run(main())
