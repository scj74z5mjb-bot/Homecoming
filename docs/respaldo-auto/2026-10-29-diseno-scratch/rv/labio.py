import sys, os, io
from PIL import Image, ImageChops
import numpy as np
from playwright.sync_api import sync_playwright
url='file://'+os.path.abspath(sys.argv[1]); motor=os.environ.get('MOTOR','chromium')
with sync_playwright() as p:
    for W,H in [(440,956),(390,844),(375,667),(360,780),(320,568)]:
        b=(p.webkit.launch() if motor=='webkit' else p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files']))
        pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=3); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        pg.goto(url); pg.wait_for_timeout(3000)
        pg.evaluate("document.getAnimations().forEach(a=>{a.pause();a.currentTime=1000})")
        r=pg.evaluate("(()=>{const l=document.querySelector('#view .onb-barrio .bz-labio');const q=l.getBoundingClientRect();const s=l.parentElement.getBoundingClientRect();return [q.left,q.top,q.width,q.height,getComputedStyle(l).opacity,s.left,s.top,s.width,s.height]})()")
        clip={'x':max(0,r[0]-10),'y':r[1]-10,'width':min(W,r[0]+r[2]+10)-max(0,r[0]-10),'height':r[3]+20}
        if clip['width']<=0: print(W,H,'labio fuera',r); b.close(); continue
        a=Image.open(io.BytesIO(pg.screenshot(clip=clip))).convert('RGB')
        pg.evaluate("document.querySelector('#view .onb-barrio .bz-labio').style.visibility='hidden'")
        c=Image.open(io.BytesIO(pg.screenshot(clip=clip))).convert('RGB')
        d=np.abs(np.asarray(a).astype(int)-np.asarray(c).astype(int)).max(2)
        print(W,H,'labio',[round(v,1) for v in r[:4]],'op',r[4],'escena',[round(v) for v in r[5:]],'max',d.max(),'p99',np.percentile(d,99),'px>6',(d>6).sum(),'px>12',(d>12).sum(),'de',d.size, errs)
        a.save(f'lab{W}-con.png'); c.save(f'lab{W}-sin.png'); Image.fromarray((np.clip(d*10,0,255)).astype(np.uint8)).save(f'lab{W}-dif.png')
        b.close()
