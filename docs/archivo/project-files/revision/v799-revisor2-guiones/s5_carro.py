"""s5: el carro de noche. Congela la pasada, compara la luz con screen y sin screen, mira qué tapa a qué, reducir movimiento"""
import os, sys, json, asyncio
sys.dont_write_bytecode=True
sys.path.insert(0,'/tmp/claude-0/w799/pruebas/lista6l')
os.environ.setdefault('APP','/tmp/claude-0/-home-user-Homecoming/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/app')
from playwright.async_api import async_playwright
from _comun import servir
from PIL import Image, ImageChops
CH='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
OUT=os.path.dirname(os.path.abspath(__file__))+'/shots'; os.makedirs(OUT,exist_ok=True)
APPDIR=sys.argv[1] if len(sys.argv)>1 else os.environ['APP']
async def main():
    srv=servir(APPDIR); base=f'http://127.0.0.1:{srv.server_address[1]}'
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CH,args=['--no-sandbox'])
        R={}
        for (W,H) in [(440,956),(320,568)]:
          for tema in ('dark','light'):
            for rm in ('no-preference','reduce'):
              ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,is_mobile=True,has_touch=True,color_scheme=tema,reduced_motion=rm,service_workers='block',locale='es-CR')
              pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:120])); pg.on('console',lambda m:errs.append(m.text[:120]) if m.type=='error' else None)
              await pg.goto(base+'/index.html'); await pg.wait_for_timeout(6600)
              await pg.evaluate("document.getAnimations().forEach(a=>a.pause())")
              info=await pg.evaluate("""()=>{const cs=[...document.querySelectorAll('.bz-carro')].map(c=>{const r=c.getBoundingClientRect();const capa=c.closest('.bz-capa');return {capa:capa.className,disp:getComputedStyle(c).display,capaOp:getComputedStyle(capa).opacity,r:[Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)]}});
                 const l=document.querySelector('.bz-carro-luz');const lr=l&&l.getBoundingClientRect();
                 const iso=[];for(let e=l;e&&e!==document.body;e=e.parentElement){const q=getComputedStyle(e);if(q.transform!=='none'||q.isolation==='isolate'||q.opacity!=='1'||q.mixBlendMode!=='normal'||q.willChange!=='auto'||q.filter!=='none')iso.push((e.className||e.tagName).toString().slice(0,30)+'['+(q.transform!=='none'?'T':'')+(q.opacity!=='1'?'O'+q.opacity:'')+(q.isolation==='isolate'?'I':'')+(q.willChange!=='auto'?'W':'')+(q.mixBlendMode!=='normal'?'B':'')+']')}
                 return {carros:cs,luz:l?{blend:getComputedStyle(l).mixBlendMode,r:[Math.round(lr.left),Math.round(lr.top),Math.round(lr.width),Math.round(lr.height)],ok:l.complete&&l.naturalWidth>0}:null,ancestros_que_aislan:iso,dark:document.documentElement.dataset.theme||'',noche:getComputedStyle(document.querySelector('.bz-noche')).opacity}}""")
              tag=f'{W} {tema} {rm}'
              R[tag]=info
              if rm=='no-preference':
                  f1=f'{OUT}/carro_{W}_{tema}_screen.png'; await pg.screenshot(path=f1)
                  await pg.evaluate("document.querySelectorAll('.bz-carro-luz').forEach(x=>x.style.mixBlendMode='normal')"); await pg.wait_for_timeout(200)
                  f2=f'{OUT}/carro_{W}_{tema}_normal.png'; await pg.screenshot(path=f2)
                  await pg.evaluate("document.querySelectorAll('.bz-carro-luz').forEach(x=>x.style.visibility='hidden')"); await pg.wait_for_timeout(200)
                  f3=f'{OUT}/carro_{W}_{tema}_sinluz.png'; await pg.screenshot(path=f3)
                  a,b2,c=Image.open(f1).convert('RGB'),Image.open(f2).convert('RGB'),Image.open(f3).convert('RGB')
                  d=ImageChops.difference(a,b2).getbbox(); d2=ImageChops.difference(a,c).getbbox()
                  R[tag]['diff_screen_vs_normal']=d; R[tag]['diff_screen_vs_sin_luz']=d2
              R[tag]['errs']=errs[:3]
              await ctx.close()
        await b.close()
    for k,v in R.items(): print(k,json.dumps(v,ensure_ascii=False))
asyncio.run(main())
