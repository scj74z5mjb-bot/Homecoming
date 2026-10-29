import sys, os, io
from PIL import Image
import numpy as np
from playwright.sync_api import sync_playwright
url='file://'+os.path.abspath(sys.argv[1]); motor=os.environ.get('MOTOR','chromium'); T=float(os.environ.get('T','1000'))
def shot(pg,clip): return np.asarray(Image.open(io.BytesIO(pg.screenshot(clip=clip))).convert('RGB')).astype(int)
with sync_playwright() as p:
    b=(p.webkit.launch() if motor=='webkit' else p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files']))
    for W,H in [(440,956),(390,844),(360,780),(320,568)]:
        pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=3)
        pg.goto(url); pg.wait_for_timeout(3000)
        pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={T}}})"); pg.wait_for_timeout(300)
        r=pg.evaluate("(()=>{const q=document.querySelector('#view .onb-barrio .bz-labio').getBoundingClientRect();return [q.left,q.top,q.width,q.height]})()")
        clip={'x':int(r[0])+1,'y':int(r[1])-6,'width':min(W,int(r[0]+r[2]))-int(r[0])-2,'height':int(r[3])+10}
        a=shot(pg,clip); a2=shot(pg,clip)
        pg.evaluate("document.querySelector('#view .onb-barrio .bz-labio').style.visibility='hidden'"); pg.wait_for_timeout(200)
        c=shot(pg,clip)
        d=np.abs(a-c).max(2); n=np.abs(a-a2).max(2)
        rows=d.mean(1).round(1)
        print(W,H,motor,'ruido',n.max(),'dif max',d.max(),'media',d.mean().round(2),'filas con media>3:',[i for i,v in enumerate(rows) if v>3][:12], 'de', len(rows))
        Image.fromarray(np.vstack([a,np.zeros((4,a.shape[1],3),int)+255,c]).astype(np.uint8)).resize((a.shape[1]*2,(a.shape[0]*2+4)*2)).save(f'l2-{motor}-{W}.png')
        pg.close()
