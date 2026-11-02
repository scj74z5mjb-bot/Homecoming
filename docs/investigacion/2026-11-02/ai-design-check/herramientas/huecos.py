# Huecos entre los bloques de primer nivel de cada pestaña (caja y tinta), con CSS de maqueta opcional (MK).
import asyncio, json, sys, io, os
from PIL import Image
from playwright.async_api import async_playwright
sys.path.insert(0,os.path.dirname(__file__)); from tinta import ink
S=sys.argv[1]; W=int(sys.argv[2]) if len(sys.argv)>2 else 440
async def main():
  out={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); c=await b.new_context(viewport={'width':W,'height':956},device_scale_factor=2); pg=await c.new_page()
    await pg.goto('file://'+S+'/app/index.html'); await pg.wait_for_timeout(800)
    await pg.evaluate("()=>{localStorage.setItem(KEY,JSON.stringify(sample()))}"); await pg.reload(); await pg.wait_for_timeout(1400)
    for i in range(4):
      await pg.evaluate("i=>document.querySelectorAll('#nav button')[i].click()",i); await pg.wait_for_timeout(4500 if i==3 else 1300)
      await pg.evaluate("([c])=>{let s=document.getElementById('mk');if(!s){s=document.createElement('style');s.id='mk';document.head.appendChild(s)}s.textContent='nav.tabs{display:none!important}'+c}",[os.environ.get('MK','')]); await pg.wait_for_timeout(300)
      L=await pg.evaluate("""()=>{const v=document.querySelector('#view');let k=[...v.children].filter(e=>e.offsetParent&&e.getBoundingClientRect().height>0);
        if(k.length===1)k=[...k[0].children].filter(e=>e.offsetParent&&e.getBoundingClientRect().height>0);
        return k.map(e=>{const r=e.getBoundingClientRect();return {tag:e.tagName,id:e.id,cls:String(e.className).slice(0,40),txt:e.textContent.trim().replace(/\\s+/g,' ').slice(0,30),r:[r.left,r.top+scrollY,r.right,r.bottom+scrollY],mt:getComputedStyle(e).marginTop,mb:getComputedStyle(e).marginBottom}})}""")
      img=Image.open(io.BytesIO(await pg.screenshot(full_page=True)))
      for m in L: m['ink']=ink(img,m['r'],2,0)
      for a,b2 in zip(L,L[1:]):
        b2['hueco']=round(b2['r'][1]-a['r'][3],1); b2['hueco_tinta']=round(b2['ink'][1]-a['ink'][3],1) if a['ink'] and b2['ink'] else None
      out[i]=L
    await b.close()
  print(json.dumps(out,ensure_ascii=False))
asyncio.run(main())
