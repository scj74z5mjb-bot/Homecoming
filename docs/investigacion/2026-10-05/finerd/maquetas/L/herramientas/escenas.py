# Escenas de la parte L. Uso (como módulo): from escenas import *; abre una página con la app y la deja en la escena pedida.
import os, asyncio
from playwright.async_api import async_playwright
CHROME = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
SP = '/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad'
NUEVA = SP + '/maq-L/app/index.html'
VIEJA = SP + '/maq-v757/app/index.html'
ONB = "Object.assign(onbData,{name:'Wilmer',debt:16220000,pay:520000,sal:1450000});"
# cada escena = JS que deja la pantalla; los pasos de Armá tu plan se arman sobre un demo
ESC = {
 'bienv0': "onbStep=0;render()",
 'ob1': ONB + "onbStep=1;render()",
 'ob2': ONB + "onbStep=2;render()",
 'ob3': ONB + "onbStep=3;render()",
 'ob4': ONB + "onbStep=4;render()",
 'ob5': ONB + "onbStep=5;render()",
}
WIZ = {  # (demo, paso, JS extra antes de dibujar)
 'wz0': ('base', 0, ''), 'wz1': ('base', 1, ''), 'wz2': ('base', 2, "wiz.more=0;wiz.budget=wizMins();"),
 'wz3': ('base', 3, "wiz.more=0;wiz.budget=wizMins();wiz.fund=60000;"),
 'wz4': ('cards', 4, "wiz.more=0;wiz.budget=wizMins()+50000;wiz.more=50000;wiz.fund=0;"),
 'wz5': ('base', 5, "wiz.more=0;wiz.budget=wizMins()+50000;wiz.more=50000;wiz.fund=60000;wiz.method='snowball';"),
}
async def abrir(p, app, ancho, tema='light', alto=844, clases=''):
    b = await p.chromium.launch(executable_path=CHROME)
    ctx = await b.new_context(viewport={'width': ancho, 'height': alto}, device_scale_factor=2, locale='es-CR', color_scheme=tema)
    pg = await ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    await pg.clock.set_fixed_time('2026-10-05T15:00:00')
    await pg.goto('file://' + app); await pg.wait_for_timeout(500)
    await pg.add_style_tag(content='.toast,.more-cue{display:none!important}')
    await pg.evaluate("document.body.className=(document.body.className+' %s').trim()" % clases)
    return b, ctx, pg, errs
async def escena(pg, nombre, tema='light'):
    pre = "S.lang='%s';S.theme='%s';applyTheme();" % (os.environ.get('LANG_L', 'es'), tema)
    if nombre in ESC:
        await pg.evaluate("S.onboarded=false;" + pre + ESC[nombre])
    elif nombre in WIZ:
        demo, paso, extra = WIZ[nombre]
        await pg.evaluate("loadDemo('%s');S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};%ssave();tab='debts';wizOpen();wiz.step=%d;%srender()" % (demo, pre, paso, extra))
    elif nombre == 'why':
        await pg.evaluate("loadDemo('cards');S.name='Wilmer';S.toured=true;%ssave();render();shWhy()" % pre)
    elif nombre.startswith('whatif'):
        k = nombre[6:] or 'extra'
        await pg.evaluate("loadDemo('base');S.name='Wilmer';S.toured=true;%ssave();render();shWhatIf('%s');var a=document.getElementById('wAmt');if(a){a.value='%s';a.dispatchEvent(new Event('input'))}" % (pre, k, {'extra': '300000', 'raise': '10', 'surprise': '450000', 'job': ''}[k]))
    await pg.wait_for_timeout(1900)
