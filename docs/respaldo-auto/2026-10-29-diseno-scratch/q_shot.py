import sys, io
from PIL import Image
from playwright.sync_api import sync_playwright
url='file://'+sys.argv[1]; out=sys.argv[2]
with sync_playwright() as p:
    nav=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files'])
    ims=[]
    for tema,t in (('light',2.0),('light',7.75),('dark',0)):
        pg=nav.new_page(viewport={'width':440,'height':956},color_scheme=tema,device_scale_factor=2); pg.goto(url); pg.wait_for_timeout(2500)
        pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={t*1000}}})"); pg.wait_for_timeout(100)
        ims.append(Image.open(io.BytesIO(pg.screenshot())).crop((0,0,880,1100))); pg.close()
    W=Image.new('RGB',(880*3+20,1100),'white')
    for i,im in enumerate(ims): W.paste(im,(i*890,0))
    W.resize((W.width//2,W.height//2)).save(out)
