import sys
from playwright.sync_api import sync_playwright
url='file://'+sys.argv[1]
with sync_playwright() as p:
    nav=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files'])
    pg=nav.new_page(viewport={'width':440,'height':956},color_scheme='light',device_scale_factor=3); pg.goto(url); pg.wait_for_timeout(2500)
    for t in (2.0, 3.0, 3.42):
        pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={4000+t*1000}}})")
        print(t, pg.evaluate("""(()=>{const s=document.querySelector('#view .onb-barrio'),car=s.querySelector('.bz-carro'),esc=car.parentElement.getBoundingClientRect();
        const w=car.querySelector('.bz-rueda-del').getBoundingClientRect(), wt=car.querySelector('.bz-rueda-tras').getBoundingClientRect(), lb=s.querySelector('.bz-labio').getBoundingClientRect();
        const yl=x=>esc.top+esc.height/1792*(1578-0.0681*((x-esc.left)/esc.width*2400-1650));
        return {esc:[esc.left,esc.top,esc.width,esc.height], del:[w.left,w.top,w.right,w.bottom], ylDel:yl((w.left+w.right)/2), tras:[wt.left,wt.bottom], ylTras:yl((wt.left+wt.right)/2), lab:[lb.left,lb.top,lb.right], ylLabR:yl(lb.right)}})()"""))
