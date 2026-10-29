import sys, os, io
from PIL import Image
from playwright.sync_api import sync_playwright
url='file://'+os.path.abspath(sys.argv[1]); out=sys.argv[2]; motor=os.environ.get('MOTOR','chromium')
with sync_playwright() as p:
    b=(p.webkit.launch() if motor=='webkit' else p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files']))
    pg=b.new_page(viewport={'width':440,'height':956},device_scale_factor=2); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e))); pg.on('console',lambda m: m.type=='error' and errs.append(m.text))
    pg.goto(url); pg.wait_for_timeout(3000)
    n=pg.evaluate("document.querySelectorAll('.carro-capa').length"); print('carro-capa',n)
    pg.evaluate("document.querySelector('.carro-capa').scrollIntoView({block:'center'})"); pg.wait_for_timeout(500)
    fr=[]
    for t in [2.5,3.6,4.11,4.3,5.0,5.2]:
        pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={4000+t*1000}}})"); pg.wait_for_timeout(100)
        r=pg.evaluate("(()=>{const c=document.querySelector('.carro-capa');const r=c.getBoundingClientRect();const s=(c.closest('.pantalla')||c.parentElement).getBoundingClientRect();return [r.left,r.top,r.width,r.height,s.left,s.top,s.width,s.height]})()")
        x0=max(0,r[4]); x1=min(440,r[4]+r[6]); y0=r[1]+r[3]*.6; y1=min(956,r[1]+r[3]*.98)
        fr.append(Image.open(io.BytesIO(pg.screenshot(clip={'x':x0,'y':y0,'width':x1-x0,'height':y1-y0}))).convert('RGB'))
    print('pantalla',[round(v) for v in r],'errores',errs)
    w,h=fr[0].size; o=Image.new('RGB',(w*2,h*3),'white')
    for i,f in enumerate(fr): o.paste(f,((i%2)*w,(i//2)*h))
    o.save(out)
