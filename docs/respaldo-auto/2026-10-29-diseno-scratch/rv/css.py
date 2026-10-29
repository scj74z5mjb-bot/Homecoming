import sys, os
from playwright.sync_api import sync_playwright
url='file://'+os.path.abspath(sys.argv[1])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':440,'height':956}); pg.goto(url); pg.wait_for_timeout(3000)
    print(pg.evaluate("""(()=>{const s=document.querySelector('#view .onb-barrio');const f=s.querySelector('.bz-dia .bz-fondo'), l=s.querySelector('.bz-labio');
    const g=e=>{const c=getComputedStyle(e);return {filter:c.filter,mix:c.mixBlendMode,op:c.opacity,tr:c.transform,parent:e.parentElement.className, nat:[e.naturalWidth,e.naturalHeight], r:[...Object.values(e.getBoundingClientRect().toJSON())].map(v=>Math.round(v*100)/100)}};
    return JSON.stringify({fondo:g(f),labio:g(l), capa:getComputedStyle(f.parentElement).filter})})()"""))
