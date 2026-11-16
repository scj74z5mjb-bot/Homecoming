# genera respaldos con versiones viejas de la app (v7.16 ccc7fa15, v7.30 8a406a45, v7.60 ce8aa8bc)
import asyncio,json,os
from playwright.async_api import async_playwright
from h import *
async def main():
  out={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    for c in ('ccc7fa15','8a406a45','ce8aa8bc'):
      url='file://'+os.path.join(W,'old_'+c,'index.html')
      demos=['_init']
      ctx,pg,errs=await nueva(b,url=url)
      ds=await pg.evaluate("typeof DEMOS!=='undefined'?DEMOS:[]")
      for d in ['_init']+[x for x in ds if x in ('cards','house','cuotas')]:
        if d!='_init': await pg.evaluate(f"loadDemo('{d}');save&&save();render()"); await pg.wait_for_timeout(200)
        txt=await pg.evaluate("JSON.stringify(S,typeof restOut==='function'?restOut:null,2)")
        fn=os.path.join(W,'f',f'old_{c}_{d}.json'); open(fn,'w').write(txt)
        j=json.loads(txt); out[f'{c}_{d}']={'debts':len(j.get('debts',[])),'payments':len(j.get('payments',[])),'onboarded':j.get('onboarded'),'keys':sorted(j.keys())}
      out[c+'_errs']=errs; await ctx.close()
    await b.close()
  print(json.dumps(out,indent=1,ensure_ascii=False))
asyncio.run(main())
