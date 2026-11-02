import asyncio, json, os, sys
from playwright.async_api import async_playwright
S=sys.argv[1]; APP='file://'+S+'/app/index.html'; OUT=S+'/shots2'; os.makedirs(OUT,exist_ok=True)
HIDE="nav.tabs{display:none!important}"
V={
 'base':'',
 'rotulos':".eyebrow,.ach-g,.stk-meta,.tl-n small{text-transform:none!important;letter-spacing:0!important;font-size:.9375rem!important;font-weight:600!important}",
 'radios':".cajita{border-radius:20px!important}",
 'pesos':"h1,h2,.section-title,.focus-title,.tl-next .tl-name{font-weight:400!important;letter-spacing:-.01em!important}",
 'acento':".door{color:var(--text)!important}",
}
V['todo']=''.join(V[k] for k in ('rotulos','radios','pesos','acento'))
JOBS=[(v,'light') for v in V]+[('base','dark'),('todo','dark')]
if os.environ.get('SOLO'): JOBS=[j for j in JOBS if j[0] in os.environ['SOLO'].split(',')]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); errs={}
    for theme in ('light','dark'):
      c=await b.new_context(viewport={'width':440,'height':956},device_scale_factor=2,color_scheme=theme)
      pg=await c.new_page(); e=[]; pg.on('pageerror',lambda x:e.append(str(x)))
      await pg.goto(APP); await pg.wait_for_timeout(800)
      await pg.evaluate("()=>{const s=sample();s.theme='auto';localStorage.setItem(KEY,JSON.stringify(s));}")
      for v,t in JOBS:
        if t!=theme: continue
        await pg.reload(); await pg.wait_for_timeout(1400)
        for i in range(4):
          await pg.locator('#nav button').nth(i).click(); await pg.wait_for_timeout(4500 if i==3 else 1300)
          await pg.evaluate("([css])=>{let s=document.getElementById('aidc');if(!s){s=document.createElement('style');s.id='aidc';document.head.appendChild(s)}s.textContent=css;document.querySelectorAll('.toast').forEach(x=>x.classList.remove('show'))}",[HIDE+V[v]])
          await pg.wait_for_timeout(300)
          await pg.screenshot(path=f'{OUT}/{v}-tab{i}-{theme}.png',full_page=True)
          await pg.evaluate("()=>{const s=document.getElementById('aidc');if(s)s.textContent=''}")
      errs[theme]=e; await c.close()
    await b.close(); print(json.dumps(errs))
asyncio.run(main())
