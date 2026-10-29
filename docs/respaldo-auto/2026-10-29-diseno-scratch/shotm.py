import sys
from playwright.sync_api import sync_playwright
u='file://'+sys.argv[1]; out=sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':440,'height':1700},device_scale_factor=2); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e))); pg.goto(u); pg.wait_for_timeout(3000)
    n=pg.evaluate("document.getAnimations().length"); names=pg.evaluate("[...new Set(document.getAnimations().map(a=>a.animationName))].join(',')")
    print('anims',n,names[:300],'errs',errs)
    for k,t in enumerate((4.8,5.6,5.84,6.3)):
        pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={t*1000}}})")
        pg.screenshot(path=f'{out}-{k}.png',clip={'x':0,'y':780,'width':440,'height':300})
