import sys, json
from playwright.sync_api import sync_playwright
from PIL import Image
u='file://'+sys.argv[1]; out=sys.argv[2]; DPR=float(sys.argv[3]) if len(sys.argv)>3 else 1
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files'])
    for W,H in ((360,780),(440,956)):
        pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=DPR); pg.goto(u); pg.wait_for_timeout(2500)
        for t in (5.8,6.2,6.6,7.0):
            pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={t*1000}}})")
            r=pg.evaluate("(()=>{const l=document.querySelector('#view .onb-barrio .bz-labio');const r=l.getBoundingClientRect();const e=document.querySelector('#view .onb-barrio .bz-escena').getBoundingClientRect();return [r.left,r.top,r.width,r.height,getComputedStyle(l).opacity,e.height]})()")
            clip={'x':max(0,r[0]-20),'y':max(0,r[1]-r[2]*.35),'width':r[2]+40,'height':r[2]*.6}
            pg.screenshot(path=f'{out}-{W}-{t}-con.png',clip=clip)
            pg.evaluate("document.querySelector('#view .onb-barrio .bz-labio').style.visibility='hidden'")
            pg.screenshot(path=f'{out}-{W}-{t}-sin.png',clip=clip)
            pg.evaluate("document.querySelector('#view .onb-barrio .bz-labio').style.visibility=''")
            print(W,t,[round(float(x),2) for x in r])
        pg.close()
    b.close()
