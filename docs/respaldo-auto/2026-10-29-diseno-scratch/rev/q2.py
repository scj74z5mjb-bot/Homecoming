import asyncio, os, json
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath('v770.html'); CH='/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
async def main():
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path=CH); pg=await (await br.new_context(viewport={'width':440,'height':956},locale='es-CR')).new_page()
    await pg.goto(APP); await pg.wait_for_timeout(500)
    r=await pg.evaluate("()=>{S=sample();const mp=monthPayments();return {debts:mp.map(x=>[x.d.name,x.amount]),fund:typeof fundMonthly==='function'?fundMonthly():null,ym:typeof yearlyMonthly==='function'?yearlyMonthly():null,ess:S.essentials,parts:typeof monthParts==='function'?monthParts():null,sal:S.salary,groups:(typeof PRO_GROUPS!=='undefined'?PRO_GROUPS:null)}}")
    print(json.dumps(r,ensure_ascii=False)); await br.close()
asyncio.run(main())
