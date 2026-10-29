import sys, io, json
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
url='file://'+sys.argv[1]; t=float(sys.argv[2]); out=sys.argv[3]
with sync_playwright() as p:
    nav=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files'])
    pg=nav.new_page(viewport={'width':440,'height':956},color_scheme='light',device_scale_factor=3); pg.goto(url); pg.wait_for_timeout(2500)
    pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={4000+t*1000}}})")
    L=pg.evaluate("(()=>{const r=document.querySelector('#view .onb-barrio .bz-labio').getBoundingClientRect();return [r.left,r.top,r.width,r.height]})()")
    clip={'x':max(0,L[0]-40),'y':L[1]-60,'width':L[2]+80,'height':L[3]+70}
    a=Image.open(io.BytesIO(pg.screenshot(clip=clip))); pg.evaluate("document.querySelector('#view .onb-barrio .bz-labio').style.visibility='hidden'")
    b=Image.open(io.BytesIO(pg.screenshot(clip=clip)))
    W=Image.new('RGB',(a.width,a.height*2+6),'white'); W.paste(a,(0,0)); W.paste(b,(0,a.height+6)); W.save(out); print(L)
