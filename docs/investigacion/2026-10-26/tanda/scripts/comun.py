# Común a las fotos de la tanda del 26 oct. Corre sobre COPIAS (worktrees wT26a = proto/v7661, wT26b = proto/v770); no guarda nada en el repo.
import os, io
from PIL import Image
SP = '/tmp/claude-0/-home-user-Homecoming/8f4071d8-dc8b-59b7-85e0-6756f5ff21e9/scratchpad'
OUT = SP + '/tanda26/fotos'
CR = '-06:00'
# Datos de ejemplo: los de la app (loadDemo('base') = sample()), con nombre Ana y sin tarjetas de instalar/copia.
SETUP = """([th])=>{loadDemo('base');S.name='Ana';S.nameAsked=true;S.toured=true;S.tips={today:1,debts:1,money:1,progress:1};S.planDone=true;S.theme=th;
  S.nudge={inst:'2099-01-01',bk:'2099-01-01'};S.bkAt='2099-01-01';save(true);applyTheme();render(true);return true;}"""
HIDE = "()=>{let st=document.getElementById('t26css');if(!st){st=document.createElement('style');st.id='t26css';document.head.appendChild(st);}st.textContent='#moreCue{display:none!important}#toast{display:none!important}';}"

def launch(p, scheme='light'):
    b = p.chromium.launch(executable_path=os.environ.get('CHROME'))
    ctx = b.new_context(viewport={'width': 440, 'height': 956}, device_scale_factor=2, locale='es-CR', timezone_id='America/Costa_Rica', color_scheme=scheme)
    pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    return b, ctx, pg, errs

def foto(pg, n, full=False):
    pg.evaluate(HIDE); pg.wait_for_timeout(500)
    img = Image.open(io.BytesIO(pg.screenshot(full_page=full))).convert('RGB')
    img.save(f'{OUT}/{n}.webp', 'WEBP', quality=82)
    return img.size
