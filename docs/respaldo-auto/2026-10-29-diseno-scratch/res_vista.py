import sys, io
from PIL import Image
from playwright.sync_api import sync_playwright
url='file://'+sys.argv[1]; W,H=int(sys.argv[3]),int(sys.argv[4])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=3); pg.goto(url); pg.wait_for_timeout(2500)
    pg.evaluate("document.getAnimations().forEach(a=>{a.pause();a.currentTime=4000})")
    L=pg.evaluate("(()=>{const r=document.querySelector('#view .onb-barrio .bz-labio').getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]})()")
    clip={'x':L[0]-10,'y':L[1]-15,'width':L[2]-L[0]+20,'height':L[3]-L[1]+20}
    a=Image.open(io.BytesIO(pg.screenshot(clip=clip)))
    pg.evaluate("(()=>{const l=document.querySelector('#view .onb-barrio .bz-labio');l.style.animation='none';l.style.opacity='1'})()")
    c=Image.open(io.BytesIO(pg.screenshot(clip=clip)))
    V=Image.new('RGB',(a.width,a.height*2+6),'red'); V.paste(a,(0,0)); V.paste(c,(0,a.height+6)); V=V.resize((V.width*2,V.height*2),Image.NEAREST); V.save(sys.argv[2])
