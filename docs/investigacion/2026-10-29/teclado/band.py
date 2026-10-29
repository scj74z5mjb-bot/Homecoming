import io,html
from PIL import Image
from playwright.sync_api import sync_playwright
CH='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
D='/mnt/project-files/app/teclado-29oct/'
Q='¿Dónde va «Lo básico al mes» mientras escribís?'
OPC={'ahora':'Hoy (v7.80.1): el total queda detrás del teclado','A':'A · El total pegado encima del teclado','B':'B · El total fijo arriba de la pantalla'}
BAND='<!doctype html><meta charset="utf-8"><style>body{margin:0;width:440px;font-family:Inter,Arial,sans-serif}.b{background:#304DB5;color:#F6F1E7;padding:14px 18px}.q{font-size:15px;opacity:.95}.o{font-size:19px;font-weight:700;margin-top:6px}.f{font-size:12px;margin-top:6px;opacity:.85}</style><div class="b" id="b"><div class="q">%s</div><div class="o">%s</div><div class="f">Maqueta en Chromium a 440 × 956 con teclado simulado. No comprobado en iPhone.</div></div>'
with sync_playwright() as p:
  b=p.chromium.launch(executable_path=CH); pg=b.new_page(device_scale_factor=2,viewport={'width':440,'height':300})
  outs=[]
  for k in ('ahora','A','B'):
    for m in ('noche','dia'):
      pg.set_content(BAND%(html.escape(Q),html.escape(OPC[k]))); band=Image.open(io.BytesIO(pg.locator('#b').screenshot())).convert('RGB')
      shot=Image.open(f'{D}{k}-{m}.png').convert('RGB')
      im=Image.new('RGB',(880,band.height+shot.height)); im.paste(band,(0,0)); im.paste(shot,(0,band.height))
      im.save(f'{D}{k}-{m}.png'); 
      if m=='noche': outs.append(im)
  b.close()
w=sum(i.width for i in outs)+40*2; h=max(i.height for i in outs)
s=Image.new('RGB',(w,h),(246,241,231)); x=0
for i in outs: s.paste(i,(x,0)); x+=i.width+40
s.save(D+'tira-teclado-440-noche.png')
print('ok')
