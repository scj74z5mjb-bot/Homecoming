import sys, os, io
from PIL import Image
from playwright.sync_api import sync_playwright
url='file://'+os.path.abspath(sys.argv[1]); out=sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':440,'height':956},device_scale_factor=3); pg.goto(url); pg.wait_for_timeout(3000)
    pg.evaluate("document.getAnimations().forEach(a=>{a.pause();a.currentTime=1000})"); pg.wait_for_timeout(300)
    a=Image.open(io.BytesIO(pg.screenshot(clip={'x':340,'y':440,'width':100,'height':60}))).convert('RGB')
    pg.evaluate("document.querySelector('#view .onb-barrio .bz-labio').style.visibility='hidden'"); pg.wait_for_timeout(100)
    c=Image.open(io.BytesIO(pg.screenshot(clip={'x':340,'y':440,'width':100,'height':60}))).convert('RGB')
    o=Image.new('RGB',(a.width*2+10,a.height),'red'); o.paste(a,(0,0)); o.paste(c,(a.width+10,0)); o.save(out)
