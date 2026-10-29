import sys, io
from PIL import Image
from playwright.sync_api import sync_playwright
url='file://'+sys.argv[1]; out=sys.argv[2]
with sync_playwright() as p:
    nav=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files'])
    shots=[]
    for hora,t in (('dia',2.0),('dia',3.75),('dia',4.3),('noche',0)):
        pg=nav.new_page(viewport={'width':520,'height':1100},device_scale_factor=2); errs=[]
        pg.on('pageerror',lambda e: errs.append(str(e)))
        pg.add_init_script(f"localStorage.setItem('bienvenidas-17oct', JSON.stringify({{tam:'pm',ver:'sicabe',paj:'real',hora:'{hora}',mov:'si'}}))")
        pg.goto(url); pg.wait_for_timeout(1500)
        pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={4000+t*1000}}})")
        pg.wait_for_timeout(200)
        el=pg.query_selector('.pantalla'); shots.append(Image.open(io.BytesIO(el.screenshot()))); print(hora,t,errs)
        pg.close()
    W=Image.new('RGB',(sum(s.width for s in shots)+30,max(s.height for s in shots)),'white'); x=0
    for s in shots: W.paste(s,(x,0)); x+=s.width+10
    W.save(out)
