"""helpers del revisor 2 (v7.99). Usa los de pruebas/v799 de w799 sin escribir nada ahí."""
import os, sys, asyncio, json
sys.dont_write_bytecode = True
os.environ.setdefault('APP', '/tmp/claude-0/-home-user-Homecoming/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/app')
os.environ.setdefault('CHROME', '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
sys.path.insert(0, '/tmp/claude-0/w799/pruebas/v799')
import _v799 as V
from _v790 import abrir, esperar, async_playwright, CHROME
import _v790

# teclado falso con offsetTop > 0 (como iOS cuando corre lo visible)
KB = r"""(()=>{class VV extends EventTarget{constructor(){super();this._h=null;this._t=0;this._s=1}
 get height(){return this._h==null?innerHeight/this._s:this._h} get width(){return innerWidth/this._s}
 get offsetTop(){return this._t} get offsetLeft(){return 0} get pageTop(){return this._t+scrollY} get pageLeft(){return 0} get scale(){return this._s}}
 const vv=new VV();Object.defineProperty(window,'visualViewport',{configurable:true,get:()=>vv});
 window.__kb=(px,top)=>{vv._s=1;vv._t=top||0;vv._h=px>0?innerHeight-px-(top||0):null;if(!(px>0))vv._t=0;vv.dispatchEvent(new Event('resize'));vv.dispatchEvent(new Event('scroll'))};
 window.__zoom=s=>{vv._s=s;vv._h=null;vv._t=0;vv.dispatchEvent(new Event('resize'))};
 window.__vv=vv;})();"""

async def pagina(b, W, H, tema='light', lang='es', kb=False, est_=None, rm=True):
    viejo = list(_v790.EXTRA_INIT)
    if kb: _v790.EXTRA_INIT[:] = viejo + [KB]
    try:
        return await abrir(b, W, H, est_ if est_ is not None else V.estado(lang), tema=tema, lang=lang)
    finally:
        _v790.EXTRA_INIT[:] = viejo

LEE = """()=>{const s=document.getElementById('sheet');const r=s.getBoundingClientRect();
 return {open:s.classList.contains('open'),kb:s.classList.contains('kb'),full:s.classList.contains('full'),top:Math.round(r.top),bottom:Math.round(r.bottom),
 vars:['--kb-b','--kb-t','--kb-h'].map(k=>s.style.getPropertyValue(k)),h3:(s.querySelector('h3')||{}).textContent,act:document.activeElement&&(document.activeElement.id||document.activeElement.tagName),
 dirty:typeof shDirty==='function'?shDirty():null,sw:s.scrollWidth,cw:s.clientWidth,pie:[...s.querySelectorAll('.kb-pie')].map(x=>x.textContent.trim().slice(0,30))}}"""

def run(main):
    async def go():
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
            try:
                await main(b)
            finally:
                await b.close()
    asyncio.run(go())
