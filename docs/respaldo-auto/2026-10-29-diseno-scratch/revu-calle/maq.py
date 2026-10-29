from playwright.sync_api import sync_playwright
url='file:///home/user/Homecoming/docs/investigacion/2026-10-17/bienvenidas/index.html'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':1200,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
    pg.goto(url); pg.wait_for_timeout(3000)
    r=pg.evaluate("""()=>({parches:[...document.querySelectorAll('img.parche')].map(i=>[i.complete&&i.naturalWidth>0,i.getAttribute('src')]),
      camAnims:[...document.querySelectorAll('.camara')].map(c=>c.getAnimations().length), viva:document.querySelectorAll('.camara.viva').length,
      pantallas:document.querySelectorAll('.pantalla').length})""")
    print(r, errs[:5])
    pg.screenshot(path='maq.png', full_page=False)
    b.close()
