import sys, os
from playwright.sync_api import sync_playwright
url='file://'+os.path.abspath(sys.argv[1])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':440,'height':956}); pg.goto(url); pg.wait_for_timeout(3000)
    pg.evaluate("document.getAnimations().forEach(a=>{a.pause();a.currentTime=1000})")
    print(pg.evaluate("""(()=>{const l=document.querySelector('#view .onb-barrio .bz-labio');const q=l.getBoundingClientRect();const out=[];
    const s=document.querySelector('#view .onb-barrio');
    for(const e of s.querySelectorAll('*')){const r=e.getBoundingClientRect(); if(r.width==0) continue; if(r.right<q.left||r.left>q.right||r.bottom<q.top||r.top>q.bottom) continue;
      const cs=getComputedStyle(e); out.push([e.tagName, e.className&&e.className.baseVal!==undefined?e.className.baseVal:e.className, (e.getAttribute('src')||'').slice(0,60), cs.opacity, cs.display, cs.visibility, [r.left,r.top,r.width,r.height].map(Math.round), e.getAnimations().map(a=>a.animationName).join(',')])}
    return JSON.stringify(out,null,0)})()"""))
