import io
from PIL import Image
from playwright.sync_api import sync_playwright
CH='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
OUT='/mnt/project-files/app/teclado-29oct/'
KB=378   # teclado + barra ˄ ˅ ✓ medidos en la captura de Wil (puntos de 440×956)
KBD='''(dark)=>{const k=document.createElement('div');k.id='mockkb';const bg=dark?'#2b2b2e':'#d1d3d9',key=dark?'#4a4a4e':'#fff',tx=dark?'#fff':'#000';
k.style.cssText=`position:fixed;left:0;right:0;bottom:0;height:${%d}px;z-index:9999;font-family:-apple-system,Inter,Arial,sans-serif;pointer-events:none`;
const rows=[['1','2','3'],['4','5','6'],['7','8','9'],[',','0','⌫']];
k.innerHTML=`<div style="margin:0 14px;height:44px;border-radius:22px;background:${dark?'rgba(80,84,100,.85)':'rgba(240,240,244,.9)'};display:flex;align-items:center;justify-content:space-between;padding:0 22px;color:${tx};font-size:22px;box-shadow:0 2px 10px rgba(0,0,0,.25)"><span>˄&nbsp;&nbsp;&nbsp;&nbsp;˅</span><span>✓</span></div>
<div style="position:absolute;left:0;right:0;top:56px;bottom:0;background:${bg};border-radius:26px 26px 0 0;padding:16px 4px 0;display:grid;grid-template-columns:repeat(3,1fr);grid-auto-rows:48px;gap:7px">${rows.flat().map(c=>`<div style="background:${c===','||c==='⌫'?'transparent':key};border-radius:8px;display:flex;align-items:center;justify-content:center;color:${tx};font-size:24px">${c}</div>`).join('')}</div>`;
document.body.appendChild(k);}'''%KB
def run(dark, variante):
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CH)
    ctx=b.new_context(viewport={'width':440,'height':956},device_scale_factor=2,service_workers='block',color_scheme='dark' if dark else 'light',locale='es-CR',reduced_motion='reduce')
    pg=ctx.new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.clock.set_fixed_time('2026-10-29T10:00:00')
    pg.goto('http://127.0.0.1:8790/index.html'); pg.wait_for_timeout(500)
    pg.evaluate("""()=>{loadDemo('base');S.onboarded=true;S.toured=true;S.tips={debts:1,money:1,progress:1};S.name='';S.nameAsked=true;S.pro={on:true};save();render();shBgSplit();}""")
    pg.wait_for_timeout(700)
    vals={'casa':'250,000','comida':'150,000','pasajes':'40,000'}
    for k,v in vals.items(): pg.fill(f'#bgA_{k}',v)
    pg.focus('#bgA_pasajes')
    info=pg.evaluate("()=>({sum:document.getElementById('bgSum').textContent,now:(document.querySelector('.bg-now')||{}).textContent||null})")
    if variante=='A':
      pg.evaluate("""(kb)=>{const s=document.querySelector('.bg-sum');document.body.appendChild(s);s.style.cssText=`position:fixed;left:0;right:0;bottom:${kb+6}px;margin:0;z-index:9998;background:var(--card);border-top:1px solid var(--hair);padding:14px 22px;box-shadow:0 -6px 16px rgba(0,0,0,.12)`;}""",KB)
    if variante=='B':
      pg.evaluate("""()=>{const s=document.querySelector('.bg-sum');document.body.appendChild(s);s.style.cssText=`position:fixed;left:0;right:0;top:0;margin:0;z-index:9998;background:var(--card);border-bottom:1px solid var(--hair);padding:14px 22px;box-shadow:0 6px 16px rgba(0,0,0,.12)`;}""")
    # iOS sube la pantalla para que el campo quede sobre el teclado: se corre la hoja hacia arriba lo mismo
    pg.evaluate("""(kb)=>{const sh=document.getElementById('sheet'),f=document.getElementById('bgA_pasajes');sh.style.transition='none';const r=f.getBoundingClientRect();const d=Math.max(0,r.bottom-(956-kb-%d));sh.style.transform=`translateY(${-d}px)`;}"""%(70 if variante=='A' else 24),KB)
    pg.evaluate(KBD,dark)
    pg.wait_for_timeout(300)
    name=f'{OUT}{variante}-{"noche" if dark else "dia"}.png'
    pg.screenshot(path=name)
    print(variante,dark,info,errs)
    b.close()
for d in (False,True):
  for v in ('ahora','A','B'): run(d,v)
