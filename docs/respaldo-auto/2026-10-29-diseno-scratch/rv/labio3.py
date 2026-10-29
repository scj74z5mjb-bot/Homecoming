import sys, os, io
from PIL import Image
import numpy as np
from playwright.sync_api import sync_playwright
url='file://'+os.path.abspath(sys.argv[1])
def shot(pg,clip): return np.asarray(Image.open(io.BytesIO(pg.screenshot(clip=clip))).convert('RGB')).astype(int)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':440,'height':956},device_scale_factor=3); pg.goto(url); pg.wait_for_timeout(3000)
    pg.evaluate("document.getAnimations().forEach(a=>{a.pause();a.currentTime=1000})"); pg.wait_for_timeout(300)
    r=pg.evaluate("(()=>{const q=document.querySelector('#view .onb-barrio .bz-labio').getBoundingClientRect();return [q.left,q.top,q.width,q.height]})()")
    clip={'x':int(r[0])+1,'y':int(r[1])+1,'width':40,'height':8}
    base=shot(pg,clip)
    print('todo', base[::6,::20,2].tolist()[:3])
    print('kids of capa dia:', pg.evaluate("[...document.querySelector('#view .onb-barrio .bz-dia').children].map(e=>e.className+'|'+(e.getAttribute('src')||'')).join('  ')"))
    pg.evaluate("document.querySelector('#view .onb-barrio .bz-labio').style.visibility='hidden'"); pg.wait_for_timeout(100)
    s=shot(pg,clip); print('sin labio', s[::6,::20,2].tolist()[:3])
    pg.evaluate("[...document.querySelector('#view .onb-barrio .bz-dia').children].forEach(e=>{if(!e.classList.contains('bz-fondo')) e.style.visibility='hidden'})"); pg.wait_for_timeout(100)
    s2=shot(pg,clip); print('solo fondo', s2[::6,::20,2].tolist()[:3])
    pg.evaluate("document.querySelector('#view .onb-barrio .bz-noche').style.visibility='hidden'"); pg.wait_for_timeout(100)
    s3=shot(pg,clip); print('sin noche', s3[::6,::20,2].tolist()[:3])
    print('capas de .bz-camara:', pg.evaluate("[...document.querySelector('#view .onb-barrio .bz-camara').children].map(e=>e.className+' op='+getComputedStyle(e).opacity).join('  ')"))
    print('hermanos de camara:', pg.evaluate("[...document.querySelector('#view .onb-barrio .bz-camara').parentElement.children].map(e=>e.className+' op='+getComputedStyle(e).opacity+' bg='+getComputedStyle(e).backgroundImage.slice(0,60)).join('  |  ')"))
