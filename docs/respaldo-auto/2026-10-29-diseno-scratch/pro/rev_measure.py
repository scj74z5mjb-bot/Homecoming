import asyncio, os, json, sys
sys.path.insert(0,'.')
import maq
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path=maq.CH)
    for theme in ('light','dark'):
      ctx=await br.new_context(viewport={'width':440,'height':956},device_scale_factor=3,locale='es-CR',color_scheme=theme)
      pg=await ctx.new_page(); await pg.goto(maq.APP); await pg.wait_for_timeout(400)
      await pg.evaluate("S=sample();S.toured=true;S.tips={today:true,debts:true,savings:true,progress:true};S.pro={on:true,g:[],q:{on:false,a:0}};save();tab='savings';render()")
      await pg.wait_for_timeout(600); await pg.evaluate("()=>{try{endTour()}catch(e){}}")
      await pg.add_style_tag(content=maq.KCSS(theme=='dark')+maq.CSS+'#toast,.tour,.tour-hole,.tour-block{display:none!important}')
      await pg.evaluate("h=>{document.getElementById('view').innerHTML=h;window.scrollTo(0,0)}",maq.B1c())
      await pg.wait_for_timeout(300)
      out={'theme':theme}
      out['tokens']=await pg.evaluate("()=>{const s=getComputedStyle(document.documentElement);return Object.fromEntries(['--card','--papel','--hair','--bg','--text','--muted','--red','--apricot','--cta','--k1','--k2','--k3','--k4','--k5','--k6'].map(k=>[k,s.getPropertyValue(k).trim()]))}")
      out['cajita_bg']=await pg.evaluate("()=>{const c=document.querySelector('.cajita');const cs=getComputedStyle(c);return {bg:cs.backgroundColor,border:cs.borderColor,parent:getComputedStyle(c.parentElement).backgroundColor,card:getComputedStyle(document.querySelector('#mk')).backgroundColor,body:getComputedStyle(document.body).backgroundColor}}")
      out['bar_track']=await pg.evaluate("()=>getComputedStyle(document.querySelector('.cajita .mk-bar')).backgroundColor")
      out['cajitas']=await pg.evaluate("()=>[...document.querySelectorAll('.cajita')].map(c=>{const r=c.getBoundingClientRect();return [c.innerText.split('\\n')[0],Math.round(r.width),Math.round(r.height),Math.round(r.bottom)]})")
      out['nav_top']=await pg.evaluate("()=>{const n=document.querySelector('nav')||document.querySelector('.tabs')||document.querySelector('.tabbar');return n?Math.round(n.getBoundingClientRect().top):null}")
      out['sub_color']=await pg.evaluate("()=>[...document.querySelectorAll('.cajita .sub')].map(e=>getComputedStyle(e).color+' '+getComputedStyle(e).fontWeight)")
      # D3 sheet targets
      await pg.evaluate("h=>openSheet(h)",maq.B3c()); await pg.wait_for_timeout(700)
      out['D3_colorbtns']=await pg.evaluate("()=>[...document.querySelectorAll('#sheet button[aria-label^=\"Color de\"]')].map(b=>{const r=b.getBoundingClientRect();return [b.getAttribute('aria-label'),Math.round(r.width),Math.round(r.height)]})")
      out['D3_inputs']=await pg.evaluate("()=>[...document.querySelectorAll('#sheet input')].map(b=>{const r=b.getBoundingClientRect();return [Math.round(r.height),Math.round(r.bottom)]})")
      out['D3_sheet_bg']=await pg.evaluate("()=>(function(){let e=document.querySelector('#sheet h3');while(e){const b=getComputedStyle(e).backgroundColor;if(b&&b!=='rgba(0, 0, 0, 0)')return b;e=e.parentElement}return null})()")
      await pg.evaluate("()=>{try{closeSheet()}catch(e){document.getElementById('sheet').innerHTML=''}}"); await pg.wait_for_timeout(500)
      await pg.evaluate("h=>openSheet(h)",maq.B4c()); await pg.wait_for_timeout(700)
      out['D4_circles']=await pg.evaluate("()=>[...document.querySelectorAll('#sheet button[aria-label^=\"Color \"]')].map(b=>{const r=b.getBoundingClientRect();return [b.getAttribute('aria-label'),Math.round(r.width),Math.round(r.height),Math.round(r.left)]})")
      out['D4_preview']=await pg.evaluate("()=>{const c=document.querySelector('#sheet .cajita');const cs=getComputedStyle(c);return {bg:cs.backgroundColor,border:cs.borderColor,w:Math.round(c.getBoundingClientRect().width)}}")
      out['D4_sheet_bg']=await pg.evaluate("()=>{let e=document.querySelector('#sheet h3');while(e){const b=getComputedStyle(e).backgroundColor;if(b&&b!=='rgba(0, 0, 0, 0)')return b;e=e.parentElement}return null}")
      out['D4_text']=await pg.evaluate("()=>document.querySelector('#sheet').innerText")
      print(json.dumps(out,ensure_ascii=False))
      await ctx.close()
    await br.close()
asyncio.run(main())
