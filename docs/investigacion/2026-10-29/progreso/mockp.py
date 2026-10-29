import io,html,sys
from PIL import Image
from playwright.sync_api import sync_playwright
CH='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
D='/mnt/project-files/app/progreso-29oct/fotos/'
dot=lambda c:f'<span style="flex:none;width:14px;height:14px;border-radius:50%;background:var(--ring-{c})"></span>'
def row(c,name,sub,right,big=False):
  return f'''<div style="display:flex;align-items:center;gap:12px;padding:{14 if big else 12}px 0;border-top:1px solid var(--hair)">{dot(c)}<div style="flex:1;min-width:0"><div style="font-weight:{700 if big else 600};font-size:{20 if big else 16}px;color:var(--text)">{name}</div>{f'<div style="font-size:14px;color:var(--muted);margin-top:2px">{sub}</div>' if sub else ''}</div><div style="font-weight:600;font-size:15px;color:var(--text);text-align:right">{right}</div></div>'''
EB='<div class="eyebrow">En qué orden se van</div>'
CARDS={
 'A':EB+'''<div style="font-size:14px;color:var(--muted)">La próxima</div><div style="display:flex;align-items:center;gap:12px;margin:4px 0 12px">'''+dot(3)+'''<div style="font-family:var(--serif,Georgia,serif);font-weight:700;font-size:26px;color:var(--text)">Tarjeta BAC</div></div><div style="font-size:16px;color:var(--text);margin-bottom:14px">Se va en febrero 2027, si seguís así.</div>'''+row(2,'Préstamo Popular','','feb. 2029')+row(1,'Carro','','feb. 2030'),
 'B':EB+row(3,'Tarjeta BAC','la próxima','feb. 2027')+row(2,'Préstamo Popular','','feb. 2029')+row(1,'Carro','','feb. 2030')+'<div style="font-size:14px;color:var(--muted);padding-top:10px;border-top:1px solid var(--hair)">Si seguís así.</div>',
 'P':EB+'''<div style="font-size:14px;color:var(--muted)">La próxima</div><div style="display:flex;align-items:center;gap:12px;margin:4px 0 12px">'''+dot(3)+'''<div style="font-family:var(--serif,Georgia,serif);font-weight:700;font-size:26px;color:var(--text)">Tarjeta BAC</div></div><div style="font-size:16px;color:var(--text);margin-bottom:14px">Te faltan 5 pagos, si seguís así.</div>'''+row(2,'Préstamo Popular','','faltan 29 pagos')+row(1,'Carro','','faltan 41 pagos'),
}
Q={'A':('1 · ¿Entra «En qué orden se van», y cómo?','A · «La próxima» grande y las demás chicas'),
   'B':('1 · ¿Entra «En qué orden se van», y cómo?','B · Lista pareja'),
   'P':('2 · ¿Fecha o pagos que faltan?','B · Pagos que faltan (la A es la foto 1A)')}
BAND='<!doctype html><meta charset="utf-8"><style>body{margin:0;width:440px;font-family:Inter,Arial,sans-serif}.b{background:#304DB5;color:#F6F1E7;padding:14px 18px}.q{font-size:15px;opacity:.95}.o{font-size:19px;font-weight:700;margin-top:6px}.f{font-size:12px;margin-top:6px;opacity:.85}</style><div class="b" id="b"><div class="q">%s</div><div class="o">%s</div><div class="f">Maqueta en Chromium a 440 × 956, datos de ejemplo. Textos sin aprobar. No comprobado en iPhone.</div></div>'
with sync_playwright() as p:
  b=p.chromium.launch(executable_path=CH)
  bp=b.new_page(device_scale_factor=2,viewport={'width':440,'height':300})
  for k in CARDS:
    for dark in (True,False):
      bp.set_content(BAND%(html.escape(Q[k][0]),html.escape(Q[k][1]))); band=Image.open(io.BytesIO(bp.locator('#b').screenshot())).convert('RGB')
      ctx=b.new_context(viewport={'width':440,'height':956-band.height//2},device_scale_factor=2,service_workers='block',color_scheme='dark' if dark else 'light',locale='es-CR',reduced_motion='reduce')
      pg=ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
      pg.clock.set_fixed_time('2026-10-29T10:00:00'); pg.goto('http://127.0.0.1:8790/index.html'); pg.wait_for_timeout(400)
      pg.evaluate("()=>{loadDemo('base');S.onboarded=true;S.toured=true;S.tips={debts:1,money:1,progress:1};S.name='';S.nameAsked=true;S.earnedSeen=S.earned;save();tab='progress';render();window.scrollTo(0,0)}")
      pg.wait_for_timeout(1500)
      pg.evaluate("""(h)=>{document.querySelectorAll('.toast,#toast').forEach(e=>e.remove());const v=document.getElementById('view');const w=[...v.querySelectorAll('*')].find(e=>e.children.length===0&&/Cuánto del camino/.test(e.textContent));let c=w;while(c.parentElement&&c.parentElement!==v&&!(c.parentElement.children.length>2&&c.parentElement.querySelector('.eyebrow,h2')&&c.nextElementSibling&&/Logros/.test(c.nextElementSibling.textContent)))c=c.parentElement;const n=document.createElement('div');n.className='card';n.id='mockOrd';n.innerHTML=h;c.after(n);const r=n.getBoundingClientRect();window.scrollTo(0,r.top+window.scrollY-200);}""",CARDS[k])
      pg.wait_for_timeout(300)
      shot=Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
      im=Image.new('RGB',(880,band.height+shot.height)); im.paste(band,(0,0)); im.paste(shot,(0,band.height))
      im.save(f'{D}q{"1" if k!="P" else "2"}-{k}-{"noche" if dark else "dia"}.png'); print(k,dark,errs); ctx.close()
  b.close()
