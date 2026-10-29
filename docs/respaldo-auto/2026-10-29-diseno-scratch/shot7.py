import sys
from playwright.sync_api import sync_playwright
u='file://'+sys.argv[1]; out=sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':440,'height':956},device_scale_factor=2); pg.goto(u); pg.wait_for_timeout(2500)
    r=pg.evaluate("(()=>{const r=document.querySelector('#view .onb-barrio .bz-escena').getBoundingClientRect();return [r.left,r.top,r.width,r.height]})()")
    for k,t in enumerate((4.8,5.6,5.84,6.3)):
        pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={t*1000}}})")
        pg.screenshot(path=f'{out}-{k}.png',clip={'x':0,'y':max(0,r[1]+r[3]*.62),'width':440,'height':r[3]*.38})
