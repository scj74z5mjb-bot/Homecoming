import asyncio, json, os, sys
from playwright.async_api import async_playwright
S=sys.argv[1]; APP='file://'+S+'/app/index.html'; OUT=S+'/shots'; os.makedirs(OUT,exist_ok=True)
MEAS="""()=>{const v=document.querySelector('#view');const kids=[...v.querySelectorAll(':scope > *')].filter(e=>e.getBoundingClientRect().height>0);
 const gaps=[];for(let i=1;i<kids.length;i++){gaps.push(Math.round(kids[i].getBoundingClientRect().top-kids[i-1].getBoundingClientRect().bottom))}
 const rad={};v.querySelectorAll('*').forEach(e=>{const cs=getComputedStyle(e);const r=cs.borderTopLeftRadius;const b=cs.borderTopWidth!=='0px'||cs.backgroundColor!=='rgba(0, 0, 0, 0)';if(b&&r!=='0px'&&e.getBoundingClientRect().height>30){const k=r+' '+(e.className&&e.className.baseVal===undefined?String(e.className).split(' ')[0]:e.tagName);rad[k]=(rad[k]||0)+1}});
 const up=[...document.querySelectorAll('body *')].filter(e=>{const cs=getComputedStyle(e);return cs.textTransform==='uppercase'&&e.textContent.trim()&&e.getBoundingClientRect().height>0}).map(e=>e.textContent.trim().slice(0,40)+' ['+getComputedStyle(e).letterSpacing+']');
 const fw=[...document.querySelectorAll('#view *')].filter(e=>+getComputedStyle(e).fontWeight>=700&&e.childNodes.length&&[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())).map(e=>getComputedStyle(e).fontWeight+' '+getComputedStyle(e).fontSize+' '+e.textContent.trim().slice(0,30));
 const fs={};document.querySelectorAll('#view *').forEach(e=>{if([...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())){const k=getComputedStyle(e).fontSize;fs[k]=(fs[k]||0)+1}});
 return {gaps,rad,up:[...new Set(up)].slice(0,15),fw:[...new Set(fw)].slice(0,15),fs}}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); rep={}
    for theme in ('light','dark'):
      c=await b.new_context(viewport={'width':440,'height':956},device_scale_factor=2,color_scheme=theme)
      pg=await c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.goto(APP); await pg.wait_for_timeout(800)
      await pg.evaluate("()=>{const s=sample();s.theme='auto';localStorage.setItem(KEY,JSON.stringify(s));}")
      await pg.reload(); await pg.wait_for_timeout(1500)
      n=await pg.locator('#nav button').count()
      for i in range(n):
        await pg.locator('#nav button').nth(i).click(); await pg.wait_for_timeout(1300)
        await pg.evaluate("()=>{document.querySelectorAll('.toast').forEach(e=>e.classList.remove('show'))}")
        tn=f'tab{i}'
        await pg.screenshot(path=f'{OUT}/{tn}-{theme}.png',full_page=True)
        rep[f'{tn}-{theme}']=await pg.evaluate(MEAS)
      rep['err-'+theme]=errs; await c.close()
    await b.close(); json.dump(rep,open(OUT+'/medidas.json','w'),ensure_ascii=False,indent=1); print('ok',list(rep.keys()))
asyncio.run(main())
