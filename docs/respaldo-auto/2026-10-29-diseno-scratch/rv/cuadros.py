import sys, os, io
from PIL import Image, ImageDraw
import numpy as np
from playwright.sync_api import sync_playwright
url='file://'+os.path.abspath(sys.argv[1]); tag=sys.argv[2]; motor=os.environ.get('MOTOR','chromium')
ts=[round(3.56+0.02*i,2) for i in range(13)]+[round(5.44+0.02*i,2) for i in range(14)]
with sync_playwright() as p:
    b=(p.webkit.launch() if motor=='webkit' else p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files']))
    for W,H in [(440,956),(320,568)]:
        pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=3); pg.goto(url); pg.wait_for_timeout(3000)
        L=pg.evaluate("(()=>{const r=document.querySelector('#view .onb-barrio .bz-labio').getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]})()")
        clip={'x':max(0,L[0]-25),'y':L[1]-45,'width':min(W,L[2]+25)-max(0,L[0]-25),'height':L[3]-L[1]+55}
        fr=[]; rows=[]
        for t in ts:
            pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={4000+t*1000}}})")
            op=pg.evaluate("getComputedStyle(document.querySelector('#view .onb-barrio .bz-labio')).opacity")
            a=Image.open(io.BytesIO(pg.screenshot(clip=clip))).convert('RGB')
            pg.evaluate("document.querySelector('#view .onb-barrio .bz-labio').style.visibility='hidden'")
            c=Image.open(io.BytesIO(pg.screenshot(clip=clip))).convert('RGB')
            pg.evaluate("document.querySelector('#view .onb-barrio .bz-labio').style.visibility=''")
            d=np.abs(np.asarray(a).astype(int)-np.asarray(c).astype(int)).max(2)
            rows.append((t,op,round(float(d.mean()),2),int((d>40).sum())))
            im=a.copy(); ImageDraw.Draw(im).text((4,4),f'{t:.2f}s op{float(op):.2f}',fill=(255,0,0)); fr.append(im)
        for r in rows: print(motor,W,*r)
        w,h=fr[0].size; cols=4; o=Image.new('RGB',(w*cols,h*((len(fr)+cols-1)//cols)),'white')
        for i,f in enumerate(fr): o.paste(f,((i%cols)*w,(i//cols)*h))
        o.save(f'cuadros-{tag}-{motor}-{W}.png'); print(o.size)
        pg.close()
