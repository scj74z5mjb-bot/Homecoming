# Mide la página: sin desborde a 440/390/320, claro y oscuro; Copiar; zoom; elegir letras.
import os, json
from playwright.sync_api import sync_playwright
P = 'file:///home/user/Homecoming/docs/investigacion/2026-10-26/tanda/index.html'
OUT = '/tmp/claude-0/-home-user-Homecoming/8f4071d8-dc8b-59b7-85e0-6756f5ff21e9/scratchpad/tanda26/medir'
os.makedirs(OUT, exist_ok=True); res = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME'))
    for w in [440, 390, 320]:
        for sch in ['light', 'dark']:
            ctx = b.new_context(viewport={'width': w, 'height': 900}, device_scale_factor=1, color_scheme=sch)
            ctx.grant_permissions(['clipboard-read', 'clipboard-write'])
            pg = ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'fonts.g' not in m.text else None)
            pg.goto(P); pg.wait_for_timeout(600)
            for el in pg.query_selector_all('.zoom img'): el.scroll_into_view_if_needed()
            pg.wait_for_timeout(500)
            r = pg.evaluate("""()=>{const W=document.documentElement.clientWidth;const over=[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&(r.right>W+0.5||r.left<-0.5)&&!e.closest('dialog');}).map(e=>e.tagName+'.'+e.className).slice(0,8);
              const broken=[...document.querySelectorAll('img')].filter(i=>i.id!=='dlgImg'&&!(i.complete&&i.naturalWidth>0)).map(i=>i.src.split('/').pop());
              return {W,sw:document.documentElement.scrollWidth,over,broken,bg:getComputedStyle(document.body).backgroundColor,ans:document.getElementById('ans').textContent,ansH:document.querySelector('.answer').getBoundingClientRect().height};}""")
            r.update({'w': w, 'sch': sch})
            if w == 440 and sch == 'light':
                pg.click('#q2 .pick button[data-v=A]'); pg.click('#q4 .pick button[data-v=C]')
                r['ans_tras_elegir'] = pg.evaluate("()=>document.getElementById('ans').textContent")
                pg.click('#cp'); pg.wait_for_timeout(300); r['portapapeles'] = pg.evaluate("()=>navigator.clipboard.readText()")
                pg.locator('#q3 .zoom').first.click(); pg.wait_for_timeout(300)
                r['zoom_abierto'] = pg.evaluate("()=>document.getElementById('dlg').open&&document.getElementById('dlgImg').naturalWidth>0")
                pg.screenshot(path=f'{OUT}/zoom.png'); pg.click('#dlgX'); pg.wait_for_timeout(200)
                r['zoom_cerrado'] = not pg.evaluate("()=>document.getElementById('dlg').open")
            pg.goto(P); pg.wait_for_timeout(300)
            for el in pg.query_selector_all('.zoom img'): el.scroll_into_view_if_needed()
            pg.evaluate("()=>window.scrollTo(0,0)"); pg.wait_for_timeout(700)
            pg.screenshot(path=f'{OUT}/p-{w}-{sch}.png', full_page=True)
            r['errs'] = errs; res.append(r); ctx.close()
    b.close()
print(json.dumps(res, ensure_ascii=False, indent=0))
