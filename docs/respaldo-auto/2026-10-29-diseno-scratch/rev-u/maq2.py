from playwright.sync_api import sync_playwright
url='file:///home/user/Homecoming/docs/investigacion/2026-10-17/bienvenidas/index.html'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files'])
    for chip in ['Noche','Quieta','SE']:
        pg=b.new_page(viewport={'width':440,'height':1700}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(url); pg.wait_for_timeout(2000)
        pg.get_by_role('button',name=chip,exact=True).first.click(); pg.wait_for_timeout(1500)
        pg.evaluate("document.getAnimations().forEach(a=>{a.pause();a.currentTime=5860})"); pg.wait_for_timeout(200)
        r=pg.evaluate("""()=>[...document.querySelectorAll('.bz-carro')].map(c=>{const r=c.getBoundingClientRect();let o=1;for(let e=c;e;e=e.parentElement){const s=getComputedStyle(e);o*=+s.opacity;if(s.display=='none')o=0}return [Math.round(r.left),Math.round(r.top),Math.round(r.width),o]})""")
        print(chip, r, errs[:2]); pg.screenshot(path=f'maq-{chip}.png'); pg.close()
    b.close()
