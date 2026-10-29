import asyncio, os, json, re
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath('v770.html'); CH='/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
async def main():
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path=CH)
    ctx=await br.new_context(viewport={'width':440,'height':956},device_scale_factor=1,locale='es-CR')
    pg=await ctx.new_page()
    await pg.goto(APP); await pg.wait_for_timeout(500)
    r=await pg.evaluate("()=>{S=sample();const mp=monthPayments();return {debts:mp.map(x=>[x.d.name,x.amount]),fund:typeof fundMonthly==='function'?fundMonthly():null,ym:yearlyMonthly(),ess:S.essentials,inc:monthParts().inc,parts:monthParts()}}")
    print(json.dumps(r,ensure_ascii=False))
    print(await pg.evaluate("()=>[...document.styleSheets[0].cssRules].map(r=>r.cssText).filter(t=>/--ring-|--apricot|--hair|--accent-soft|--paper/.test(t)).join('\\n').slice(0,3000)"))
    await br.close()
asyncio.run(main())
