import sys, os, io
from PIL import Image
import numpy as np
from playwright.sync_api import sync_playwright
url='file://'+os.path.abspath(sys.argv[1]); W,H=[int(v) for v in sys.argv[2].split('x')]; t=float(sys.argv[3]); out=sys.argv[4]; motor=os.environ.get('MOTOR','chromium')
with sync_playwright() as p:
    b=(p.webkit.launch() if motor=='webkit' else p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files']))
    pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=3); pg.goto(url); pg.wait_for_timeout(3000)
    pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={4000+t*1000}}})")
    L=pg.evaluate("(()=>{const r=document.querySelector('#view .onb-barrio .bz-labio').getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]})()")
    clip={'x':max(0,L[0]-4),'y':L[1]-6,'width':min(W,L[2]+4)-max(0,L[0]-4),'height':L[3]-L[1]+10}
    a=np.asarray(Image.open(io.BytesIO(pg.screenshot(clip=clip))).convert('RGB')).astype(int)
    pg.evaluate("document.querySelector('#view .onb-barrio .bz-labio').style.visibility='hidden'")
    c=np.asarray(Image.open(io.BytesIO(pg.screenshot(clip=clip))).convert('RGB')).astype(int)
    d=np.abs(a-c).max(2); print('labio',[round(v,1) for v in L],'media',d.mean().round(2),'fila peor',d.mean(1).max().round(2),'fila idx',int(d.mean(1).argmax()),'de',d.shape,'px>40',(d>40).sum(),'max',d.max())
    cols=np.where(d.max(0)>40)[0]; rows=np.where(d.max(1)>40)[0]; print('cols>40',cols.min() if len(cols) else None, cols.max() if len(cols) else None,'rows',sorted(set(rows.tolist()))[:20])
    dd=np.dstack([np.clip(d*4,0,255)]*3)
    o=np.vstack([a,np.full((3,a.shape[1],3),255),c,np.full((3,a.shape[1],3),255),dd]).astype(np.uint8)
    Image.fromarray(o).resize((o.shape[1]*3,o.shape[0]*3),Image.NEAREST).save(out)
