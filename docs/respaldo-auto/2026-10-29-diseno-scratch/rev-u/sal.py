from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files'])
    for name,u in (('bien','../qc8/index.html'),('salfuera','r-salfuera/index.html')):
        pg=b.new_page(viewport={'width':440,'height':956},color_scheme='light',device_scale_factor=2)
        import os; pg.goto('file://'+os.path.abspath(u)); pg.wait_for_timeout(2500)
        pg.evaluate("document.getAnimations().forEach(a=>{a.pause();a.currentTime=4000+1950})"); pg.wait_for_timeout(200)
        r=pg.evaluate("()=>[...document.querySelectorAll('#view .bz-salpica')].map(e=>{const r=e.getBoundingClientRect();return [Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]})")
        print(name,r); pg.screenshot(path=f'sal-{name}.png',clip={'x':0,'y':250,'width':440,'height':300}); pg.close()
    b.close()
