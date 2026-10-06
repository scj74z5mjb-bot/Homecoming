import asyncio, json, os, sys
from playwright.async_api import async_playwright
CH="/opt/pw-browsers/chromium-1194/chrome-linux/chrome"
body=open("finerd-y-homecoming.html",encoding="utf-8").read()
skel='''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<style>:root{color-scheme:light;padding:env(safe-area-inset-top,0px) 0 env(safe-area-inset-bottom,0px)}body{margin:0;font:14px system-ui;background:#fafafa}img{max-width:100%}[hidden]{display:none!important}</style></head><body>'''+body+'</body></html>'
open("prueba-envuelta.html","w",encoding="utf-8").write(skel)
JS_CHECK="""() => {
  const vw = document.documentElement.clientWidth;
  const out = [];
  document.querySelectorAll('body *').forEach(e => {
    const r = e.getBoundingClientRect();
    if (r.width>0 && (r.right > vw + 0.5 || r.left < -0.5) && !e.closest('#visor')) out.push([e.tagName, e.className||'', Math.round(r.left), Math.round(r.right)]);
  });
  return {vw, sw: document.documentElement.scrollWidth, bsw: document.body.scrollWidth, fuera: out.slice(0,8), nfuera: out.length, h: document.documentElement.scrollHeight};
}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CH)
        res={}
        for w,scheme in [(390,"light"),(390,"dark"),(360,"light"),(320,"light"),(320,"dark")]:
            ctx=await b.new_context(viewport={"width":w,"height":844},color_scheme=scheme,device_scale_factor=2,is_mobile=True,has_touch=True)
            pg=await ctx.new_page()
            errs=[]
            pg.on("console",lambda m: errs.append(m.text) if m.type=="error" else None)
            pg.on("pageerror",lambda e: errs.append(str(e)))
            await pg.goto("file://"+os.path.abspath("prueba-envuelta.html"))
            await pg.wait_for_timeout(500)
            r=await pg.evaluate(JS_CHECK)
            r["errs"]=[e for e in errs if "fonts" not in e.lower() and "net::" not in e.lower()]
            res[f"{w}-{scheme}"]=r
            if (w,scheme)==(390,"light"):
                await pg.screenshot(path="shot-390-light.png",full_page=True)
            if (w,scheme)==(390,"dark"):
                await pg.screenshot(path="shot-390-dark.png",full_page=True)
            if (w,scheme)==(390,"light"):
                # lightbox
                await pg.locator(".zoom").nth(2).scroll_into_view_if_needed()
                await pg.locator(".zoom").nth(2).click()
                await pg.wait_for_timeout(300)
                vis=await pg.evaluate("()=>({hidden:document.getElementById('visor').hidden,img:!!document.querySelector('#visor img'),src:(document.querySelector('#visor img')||{}).src&&document.querySelector('#visor img').src.slice(0,22)})")
                await pg.screenshot(path="shot-visor.png")
                await pg.keyboard.press("Escape")
                await pg.wait_for_timeout(200)
                cerrado1=await pg.evaluate("()=>document.getElementById('visor').hidden")
                await pg.locator(".zoom").nth(0).click(); await pg.wait_for_timeout(200)
                await pg.locator("#visor").click(position={"x":100,"y":400}); await pg.wait_for_timeout(200)
                cerrado2=await pg.evaluate("()=>document.getElementById('visor').hidden")
                # imagen ancha
                idx=await pg.evaluate("()=>Array.from(document.querySelectorAll('.zoom img')).findIndex(i=>i.naturalWidth/i.naturalHeight>1.2)")
                await pg.locator(".zoom").nth(idx).scroll_into_view_if_needed(); await pg.locator(".zoom").nth(idx).click(); await pg.wait_for_timeout(200)
                land=await pg.evaluate("()=>({cls:document.querySelector('#visor img').className,bsw:document.documentElement.scrollWidth,vw:document.documentElement.clientWidth})")
                await pg.keyboard.press("Escape")
                # navegación por índice
                await pg.evaluate("window.scrollTo(0,0)")
                await pg.locator(".indice a").nth(3).click(); await pg.wait_for_timeout(900)
                y=await pg.evaluate("()=>Math.round(document.getElementById('pido').getBoundingClientRect().top)")
                res["visor"]={"abre":vis,"cierra_escape":cerrado1,"cierra_toque":cerrado2,"ancha":land,"indice_top_pido":y}
            await ctx.close()
        await b.close()
    print(json.dumps(res,ensure_ascii=False,indent=1))
asyncio.run(main())
