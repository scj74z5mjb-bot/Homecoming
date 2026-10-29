import sys, io
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
url='file://'+sys.argv[1]; t=float(sys.argv[2])
with sync_playwright() as p:
    nav=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files'])
    pg=nav.new_page(viewport={'width':440,'height':956},color_scheme='light',device_scale_factor=3); pg.goto(url); pg.wait_for_timeout(2500)
    pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={4000+t*1000}}})")
    e=pg.evaluate("(()=>{const r=document.querySelector('#view .onb-barrio .bz-carro').parentElement.getBoundingClientRect();return [r.left,r.top,r.width,r.height]})()")
    im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB'); d=ImageDraw.Draw(im)
    yl=lambda x: e[1]+e[3]/1792*(1578-0.0681*((x-e[0])/e[2]*2400-1650))
    d.line([(0,yl(0)*3),(440*3,yl(440)*3)],fill=(255,0,0),width=1)
    im.crop((0,380*3,440*3,500*3)).save(sys.argv[3])
