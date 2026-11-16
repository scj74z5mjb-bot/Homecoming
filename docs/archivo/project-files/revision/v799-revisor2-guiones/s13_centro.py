"""s13: ¿por qué se cortaba la línea de arriba en el iPhone? Holgura de .bz-calle, y qué pasa con una letra más alta/ancha (antes de cargar y después)"""
import os, sys, json, asyncio
sys.dont_write_bytecode=True
sys.path.insert(0,'/tmp/claude-0/w799/pruebas/lista6l')
from playwright.async_api import async_playwright
from _comun import servir
CH='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
M="""()=>{const c=document.querySelector('.bz-calle'),t=c.querySelector('.bz-texto'),f=t.firstElementChild;const cr=c.getBoundingClientRect(),fr=f.getBoundingClientRect();
 return {sec:c.closest('section').className.replace('onb onb-barrio','').trim(),calle:[Math.round(cr.top),Math.round(cr.bottom)],primero:[f.tagName+'.'+f.className,Math.round(fr.top)],
  cortado_arriba:fr.top<cr.top-0.5,holgura:Math.round(c.clientHeight-c.scrollHeight),sh:c.scrollHeight,ch:c.clientHeight,scrollTop:c.scrollTop,ov:getComputedStyle(c).overflowY,jc:getComputedStyle(c).justifyContent}}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CH,args=['--no-sandbox'])
        for nombre,d in [('v798','/tmp/claude-0/s799eb/v798/app'),('v799','/tmp/claude-0/-home-user-Homecoming/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/app')]:
            srv=servir(d); base=f'http://127.0.0.1:{srv.server_address[1]}'
            for W,H in [(440,956),(430,932),(414,896),(393,852),(390,844),(375,812),(375,667),(360,640),(320,568)]:
              for letra in ('normal','alta_antes','alta_despues'):
                ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,is_mobile=True,has_touch=True,reduced_motion='reduce',service_workers='block',locale='es-CR')
                pg=await ctx.new_page()
                css="body,body *{font-family:'DejaVu Sans',sans-serif!important;line-height:normal}" 
                if letra=='alta_antes': await ctx.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent=%r;document.head.appendChild(s)})"%css)
                await pg.goto(base+'/index.html'); await pg.wait_for_timeout(1200)
                if letra=='alta_despues': await pg.add_style_tag(content=css); await pg.wait_for_timeout(800)
                r=await pg.evaluate(M); print(nombre,W,H,letra,json.dumps(r,ensure_ascii=False))
                await ctx.close()
            srv.shutdown()
        await b.close()
if __name__=="__main__": asyncio.run(main())
