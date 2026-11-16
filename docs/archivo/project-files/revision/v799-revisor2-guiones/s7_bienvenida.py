"""s7: bienvenida sin «Tu compañero financiero» a 320×568, 360×640, 390×844, 440×956, ES y EN, día y noche, con y sin reducir movimiento"""
import os, sys, json, asyncio
sys.dont_write_bytecode=True
sys.path.insert(0,'/tmp/claude-0/w799/pruebas/lista6l')
from playwright.async_api import async_playwright
from _comun import servir
CH='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
APPDIR=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/-home-user-Homecoming/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/app'
OUT=os.path.dirname(os.path.abspath(__file__))+'/shots'
M="""()=>{const T=document.querySelector('.bz-texto');const els=[...T.querySelectorAll('h1,.lead,.onb-promise,button,.onb-priv')];
 const cut=e=>{const r=e.getBoundingClientRect();const x=r.left+r.width/2,y=r.top+r.height/2;const at=document.elementFromPoint(x,Math.min(innerHeight-1,Math.max(0,y)));
  return {t:e.textContent.trim().slice(0,24),top:Math.round(r.top),bot:Math.round(r.bottom),dentro:r.top>=0&&r.bottom<=innerHeight+0.5&&r.left>=0&&r.right<=innerWidth+0.5,tapa:at===e||e.contains(at)?'ok':(at?(at.className||at.tagName).toString().slice(0,25):'nada'),clip:e.scrollWidth>e.clientWidth+1||e.scrollHeight>e.clientHeight+1}};
 const esc=document.querySelector('.bz-escena').getBoundingClientRect();const pill=document.getElementById('langPill');const pr=pill&&pill.getBoundingClientRect();
 return {eyebrow:!!T.querySelector('.eyebrow'),viejo:/compañero financiero|financial companion/i.test(document.body.innerText),hs:document.documentElement.scrollWidth>innerWidth,
  vs:document.scrollingElement.scrollHeight>innerHeight+1,escena:[Math.round(esc.top),Math.round(esc.bottom)],pill:pr&&[Math.round(pr.top),Math.round(pr.bottom)],els:els.map(cut)}}"""
async def main():
    srv=servir(APPDIR); base=f'http://127.0.0.1:{srv.server_address[1]}'
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CH,args=['--no-sandbox'])
        for W,H in [tuple(map(int,x.split('x'))) for x in os.environ.get('TAM','320x568,360x640,390x844,440x956').split(',')]:
          for lang in ('es','en'):
            for tema in ('light','dark'):
              for rm in os.environ.get('RM','reduce,no-preference').split(','):
                ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,is_mobile=True,has_touch=True,color_scheme=tema,reduced_motion=rm,service_workers='block',locale='en-US' if lang=='en' else 'es-CR')
                pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:120]))
                await pg.goto(base+'/index.html'); await pg.wait_for_timeout(2500 if rm=='no-preference' else 900)
                if lang=='en':
                    cur=await pg.evaluate("S.lang")
                    if cur!='en': await pg.click('#langPill'); await pg.wait_for_timeout(1500)
                r=await pg.evaluate(M)
                bad=[e for e in r['els'] if not e['dentro'] or e['tapa']!='ok' or e['clip']]
                print(W,H,lang,tema,rm,'eyebrow',r['eyebrow'],'viejo',r['viejo'],'hs',r['hs'],'vs',r['vs'],'MAL' if bad else 'ok',json.dumps(bad,ensure_ascii=False)[:300],errs[:2])
                if rm=='reduce' and tema=='light': await pg.screenshot(path=f'{OUT}/bienv_{W}_{lang}.png')
                await ctx.close()
        await b.close()
asyncio.run(main())
