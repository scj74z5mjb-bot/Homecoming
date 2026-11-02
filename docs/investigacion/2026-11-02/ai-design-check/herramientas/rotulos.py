# Mide los rótulos (tamaño de letra, alto y ancho de la tinta) con y sin la maqueta de minúscula.
import asyncio, json, sys, io
from PIL import Image
from playwright.async_api import async_playwright
sys.path.insert(0,__import__("os").path.dirname(__file__)); from tinta import ink
S=sys.argv[1]; APP='file://'+S+'/app/index.html'
ROT=".eyebrow,.ach-g,.stk-meta,.tl-n small{text-transform:none!important;letter-spacing:normal!important}"
async def main():
  out={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    c=await b.new_context(viewport={'width':440,'height':956},device_scale_factor=2); pg=await c.new_page()
    await pg.goto(APP); await pg.wait_for_timeout(800)
    await pg.evaluate("()=>{localStorage.setItem(KEY,JSON.stringify(sample()))}"); await pg.reload(); await pg.wait_for_timeout(1400)
    for i in range(4):
      await pg.evaluate("i=>document.querySelectorAll('#nav button')[i].click()",i); await pg.wait_for_timeout(4500 if i==3 else 1300)
      for v,css in (('antes',''),('despues',ROT)):
        await pg.evaluate("([c])=>{let s=document.getElementById('mk');if(!s){s=document.createElement('style');s.id='mk';document.head.appendChild(s)}s.textContent='nav.tabs{display:none!important}'+c}",[css]); await pg.wait_for_timeout(250)
        L=await pg.evaluate("""()=>[...document.querySelectorAll('#view .eyebrow')].filter(e=>e.offsetParent&&!e.closest('.cajita')).map(e=>{const r=e.getBoundingClientRect(),cs=getComputedStyle(e);return {t:e.textContent.trim().slice(0,34),fs:cs.fontSize,fw:cs.fontWeight,r:[r.left,r.top+scrollY,r.right,r.bottom+scrollY]}})""")
        img=Image.open(io.BytesIO(await pg.screenshot(full_page=True)))
        for m in L:
          k=ink(img,m['r'],2,0); m['tinta_alto']=round(k[3]-k[1],1) if k else None; m['tinta_ancho']=round(k[2]-k[0],1) if k else None; del m['r']
        out.setdefault(i,{})[v]=L
      await pg.evaluate("()=>{document.getElementById('mk').textContent='nav.tabs{display:none!important}'}"); await pg.wait_for_timeout(200)  # la cajita se mide sin la maqueta
      cj=await pg.evaluate("()=>{const e=document.querySelector('#view .cajita .eyebrow');return e?[getComputedStyle(e).fontSize,getComputedStyle(e).fontWeight,e.textContent.trim()]:null}")
      out[i]['cajita']=cj
    await b.close()
  print(json.dumps(out,ensure_ascii=False))
asyncio.run(main())
