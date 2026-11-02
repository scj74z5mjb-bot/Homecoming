import asyncio, json, sys
from playwright.async_api import async_playwright
S=sys.argv[1]; APP='file://'+S+'/app/index.html'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for w in (440,390,320):
      c=await b.new_context(viewport={'width':w,'height':956},device_scale_factor=2)
      pg=await c.new_page(); await pg.goto(APP); await pg.wait_for_timeout(800)
      await pg.evaluate("()=>{const s=sample();localStorage.setItem(KEY,JSON.stringify(s));}")
      await pg.reload(); await pg.wait_for_timeout(1200)
      await pg.locator('#nav button').nth(2).click(); await pg.wait_for_timeout(1300)
      r=await pg.evaluate("""()=>[...document.querySelectorAll('.cajita .eyebrow')].filter(e=>e.offsetParent).map(e=>{const cs=getComputedStyle(e),r=e.getBoundingClientRect(),cj=e.closest('.cajita').getBoundingClientRect();const lh=parseFloat(cs.lineHeight);return {t:e.textContent.trim(),w:Math.round(r.width),h:Math.round(r.height),lines:Math.round(r.height/lh),cajitaW:Math.round(cj.width),pr:cs.paddingRight,display:cs.display,ws:cs.whiteSpace,mw:cs.maxWidth,wid:cs.width,tw:cs.textWrap||cs.textWrapStyle,inner:e.innerHTML.slice(0,200)}})""")
      print(w, json.dumps(r,ensure_ascii=False))
      await c.close()
    await b.close()
asyncio.run(main())
