import asyncio,sys,os
from playwright.async_api import async_playwright
B=sys.argv[1]
async def main():
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path=os.environ['CHROME'])
    for copia in ('hoy','b','c'):
      for scheme in ('dark','light'):
        for th in ('auto','dark','light'):
          ctx=await br.new_context(color_scheme=scheme,viewport={'width':440,'height':956})
          pg=await ctx.new_page(); errs=[]
          pg.on('pageerror',lambda e:errs.append(str(e)))
          await pg.goto('file://'+B+'/'+copia+'/index.html'); await pg.wait_for_timeout(400)
          r=await pg.evaluate("""(th)=>{S.theme=th;applyTheme();const b=document.getElementById('confirmYes');b.classList.add('danger');const cs=getComputedStyle(b);return [document.documentElement.className,cs.color,cs.backgroundColor,cs.borderTopWidth]}""",th)
          print(copia,scheme,th,r,errs[:1])
          await ctx.close()
    await br.close()
asyncio.run(main())
