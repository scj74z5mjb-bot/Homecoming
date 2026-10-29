import asyncio, os, sys, json, base64
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath(sys.argv[1]); OUT=sys.argv[2]
CH='/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
CARDS={'today':'.focus-card.franja','savings':'#moneyCard','debts':'#totalCard'}
async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CH)
    for theme in ['light','dark']:
      ctx=await b.new_context(viewport={'width':440,'height':956},device_scale_factor=3,locale='es-CR',color_scheme=theme)
      pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.goto(APP); await pg.wait_for_timeout(400)
      for tab,sel in CARDS.items():
        await pg.evaluate(f"S=sample();S.toured=true;S.tips={{today:true,debts:true,savings:true,progress:true}};loadDemo('cards');save();tab='{tab}';render()"); await pg.wait_for_timeout(1500)
        el=await pg.query_selector(sel)
        if not el: R[f'{theme}-{tab}']='NO '+sel; continue
        await el.scroll_into_view_if_needed(); await pg.wait_for_timeout(300)
        info=await pg.evaluate("(s)=>{const c=document.querySelector(s),a=c.querySelector('.fr-art'),im=a&&a.querySelector('img');const q=c.getBoundingClientRect(),qa=a?a.getBoundingClientRect():null;return {card:[Math.round(q.width),Math.round(q.height)],art:qa?[Math.round(qa.left-q.left),Math.round(qa.top-q.top),Math.round(qa.width),Math.round(qa.height)]:null,nat:im?[im.naturalWidth,im.naturalHeight]:null,theme:document.documentElement.dataset.theme||'',dark:isDark()}}",sel)
        R[f'{theme}-{tab}']=info
        await el.screenshot(path=f'{OUT}/{theme}-{tab}.png')
      if theme=='light':
        for k in ['sunrise','wallet','hourglass']:
          for v in ['day','night']:
            d=await pg.evaluate(f"(WEBP['{k}']||{{}})['{v}']||''")
            if d: open(f'{OUT}/../src/{k}-{v}.'+d.split(';')[0].split('/')[1],'wb').write(base64.b64decode(d.split(',',1)[1]))
      R[theme+'-err']=errs; await ctx.close()
    await b.close()
  print(json.dumps(R))
asyncio.run(main())
