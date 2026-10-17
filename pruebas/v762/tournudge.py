# v7.62 · revisión independiente, hallazgo 1: la clase .nudge de las tarjetas de U3 no puede cambiar el recorrido (#tour también lleva .nudge al sacudirse).
# La escribió el revisor; falla con f197a13 (mt 12px, botón 4 px más arriba) y pasa con el arreglo (.card.nudge). Uso: CHROME=... python tournudge.py [ruta/a/index.html]
import asyncio, os, sys, json
from playwright.async_api import async_playwright
CH=os.environ['CHROME']
async def run(path):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CH)
        pg=await b.new_page(viewport={'width':390,'height':844})
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file://'+path); await pg.wait_for_timeout(800)
        await pg.evaluate("()=>{S.onboarded=true;S.toured=true;save(true);}")
        await pg.reload(); await pg.wait_for_timeout(800)
        await pg.evaluate("()=>startTour('today',0)"); await pg.wait_for_timeout(1200)
        m=lambda: pg.evaluate("()=>{const r=document.querySelector('#tour .btnrow');const bt=document.querySelector('#tourNext');return {cls:document.getElementById('tour').className,mt:getComputedStyle(r).marginTop,btnTop:Math.round(bt.getBoundingClientRect().top)}}")
        a=await m()
        await pg.evaluate("()=>tourNudge()"); await pg.wait_for_timeout(600)
        c=await m()
        await pg.evaluate("()=>{tourNext&&0}")
        R={'antes':a,'despues_de_tourNudge':c,'errs':errs}; print(json.dumps(R))
        await b.close(); return R
APP=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','app','index.html'))
R=asyncio.run(run(APP))
assert R['antes']['mt']==R['despues_de_tourNudge']['mt'] and R['antes']['btnTop']==R['despues_de_tourNudge']['btnTop'] and not R['errs'], 'el recorrido cambia al sacudirse: '+json.dumps(R)
print('PASA')
