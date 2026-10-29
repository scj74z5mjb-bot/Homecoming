import sys, os, io
from PIL import Image
import numpy as np
from playwright.sync_api import sync_playwright
url='file://'+os.path.abspath(sys.argv[1]); W,H=[int(v) for v in sys.argv[2].split('x')]
def shot(pg,clip): return Image.open(io.BytesIO(pg.screenshot(clip=clip))).convert('RGB')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=3); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e))); pg.goto(url); pg.wait_for_timeout(4000)
    pg.evaluate("document.querySelector('.bz-labio').scrollIntoView({block:'center'})"); pg.wait_for_timeout(500); pg.evaluate("document.getAnimations().forEach(a=>{a.pause();a.currentTime=1000})"); pg.evaluate("document.querySelectorAll('.bz-labio').forEach(l=>{l.style.animation='none';l.style.opacity='1'})"); pg.wait_for_timeout(300)
    ls=pg.evaluate("[...document.querySelectorAll('.bz-labio')].map(l=>{const q=l.getBoundingClientRect();return [q.left,q.top,q.width,q.height,getComputedStyle(l).opacity]})")
    print('labios',ls,'errores',errs)
    for i,r in enumerate(ls):
        if r[2]==0 or r[1]>H or r[1]<0: continue
        x0=max(0,r[0]-15); x1=min(W,r[0]+r[2]+15); clip={'x':x0,'y':r[1]-20,'width':x1-x0,'height':r[3]+30}
        a=shot(pg,clip)
        pg.evaluate(f"document.querySelectorAll('.bz-labio')[{i}].style.visibility='hidden'"); pg.wait_for_timeout(100)
        c=shot(pg,clip)
        pg.evaluate(f"document.querySelectorAll('.bz-labio')[{i}].style.visibility=''")
        d=np.abs(np.asarray(a).astype(int)-np.asarray(c).astype(int)).max(2); print(i,'dif media',d.mean().round(2),'max',d.max())
        o=Image.new('RGB',(a.width*2+10,a.height),'red'); o.paste(a,(0,0)); o.paste(c,(a.width+10,0)); o.save(f'maq-lab-{W}-{i}.png')
