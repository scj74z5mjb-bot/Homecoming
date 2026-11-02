# Lista los montos grandes (letra >= 20 px) de las 4 pestañas y mide, por tinta, el aire arriba y abajo y el borde izquierdo contra el rótulo.
import asyncio, json, sys, io, os
from PIL import Image
from playwright.async_api import async_playwright
sys.path.insert(0,__import__("os").path.dirname(__file__)); from tinta import ink
S=sys.argv[1]; APP='file://'+S+'/app/index.html'; W=int(sys.argv[2]) if len(sys.argv)>2 else 440; THEME=sys.argv[3] if len(sys.argv)>3 else 'light'
JS="""()=>{const out=[];const all=[...document.querySelectorAll('#view *')].filter(e=>e.offsetParent);
for(const e of all){const own=[...e.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join('').trim();
 const fs=parseFloat(getComputedStyle(e).fontSize); if(fs<20||!/\\d/.test(own))continue;
 const r=e.getBoundingClientRect(); const id='m'+out.length; e.setAttribute('data-mm',id);
 const prev=e.previousElementSibling, next=e.nextElementSibling;
 const R=x=>x&&x.offsetParent?(()=>{const g=document.createRange();g.selectNodeContents(x);const q=g.getBoundingClientRect();return [q.left,q.top+scrollY,q.right,q.bottom+scrollY]})():null; /* solo el texto, sin dibujos que floten al lado */
 const box=e.closest('.card,.cajita,.focus-card,.jar-hero,.pila-e');
 out.push({id,txt:e.textContent.trim().slice(0,40),cls:e.className,tag:e.tagName,fs,lh:getComputedStyle(e).lineHeight,font:getComputedStyle(e).fontFamily.split(',')[0],
  ta:getComputedStyle(e).textAlign,me:R(e),prev:R(prev),prevTxt:prev?prev.textContent.trim().slice(0,30):'',next:R(next),nextTxt:next?next.textContent.trim().slice(0,30):'',box:R(box),boxCls:box?box.className:''})}
return out}"""
async def main():
  res={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    c=await b.new_context(viewport={'width':W,'height':956},device_scale_factor=2,color_scheme=THEME); pg=await c.new_page()
    await pg.goto(APP); await pg.wait_for_timeout(800)
    await pg.evaluate("()=>{const s=sample();localStorage.setItem(KEY,JSON.stringify(s));}"); await pg.reload(); await pg.wait_for_timeout(1400)
    for i in range(4):
      await pg.evaluate("i=>document.querySelectorAll('#nav button')[i].click()",i); await pg.wait_for_timeout(4500 if i==3 else 1300)
      await pg.evaluate("([c])=>{let s=document.getElementById('hidenav');if(!s){s=document.createElement('style');s.id='hidenav';document.head.appendChild(s)}s.textContent='nav.tabs{display:none!important}'+c}",[os.environ.get('MK','')]); await pg.wait_for_timeout(250)
      L=await pg.evaluate(JS)
      png=await pg.screenshot(full_page=True); img=Image.open(io.BytesIO(png))
      for m in L:
        for k in ('me','prev','next'): m[k+'_ink']=ink(img,m[k],2,0)
        mi,pi,ni=m['me_ink'],m['prev_ink'],m['next_ink']
        m['aire_arriba']=round(mi[1]-pi[3],1) if mi and pi and pi[3]<=mi[1]+1 else None
        m['aire_abajo']=round(ni[1]-mi[3],1) if mi and ni and ni[1]>=mi[3]-1 else None
        m['izq_vs_rotulo']=round(mi[0]-pi[0],1) if mi and pi else None
        if m['box'] and mi: m['izq_vs_caja']=round(mi[0]-m['box'][0],1); m['der_vs_caja']=round(m['box'][2]-mi[2],1)
      res[i]=L
    await b.close()
  print(json.dumps(res,ensure_ascii=False))
asyncio.run(main())
