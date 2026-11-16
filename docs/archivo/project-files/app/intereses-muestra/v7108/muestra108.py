"""Muestra de 6bf con el código real de la v7.107 (bandera window.HC_INTERESES prendida). Reloj fijo 6 nov 2026 10:00 CR."""
import asyncio, os, json, sys, copy
sys.path.insert(0, '/tmp/claude-0/wmod/pruebas')
import v7106test as V
from playwright.async_api import async_playwright
from PIL import Image
APP = 'file:///tmp/claude-0/wmod/app/index.html'
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
KEY = V.T.KEY
MED = r"""()=>{const sh=document.getElementById('sheet'),B=document.getElementById('sheetBody'),de=document.documentElement,o={doc:[de.scrollWidth,de.clientWidth],sheet:[sh.scrollWidth,sh.clientWidth],body:[B.scrollWidth,B.clientWidth],fuera:[]};
 const br=B.getBoundingClientRect();B.querySelectorAll('*').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.right>br.right+0.5||r.left<br.left-0.5))o.fuera.push(e.tagName+'.'+e.className+' '+e.textContent.slice(0,30));});
 o.texto=B.innerText.replace(/\n+/g,' | ');o.alto=[sh.scrollHeight,sh.clientHeight];const c=document.getElementById('intCmp');if(c){const pv=c.previousElementSibling;const g=document.createRange();g.selectNodeContents(pv);const rr=[...g.getClientRects()];o.gap=+(c.getBoundingClientRect().top-Math.max(...rr.map(r=>r.bottom))).toFixed(1);o.prev=pv.id||pv.className;}return o;}"""
async def jpg(pg, path, **k):
    tmp = path + '.png'; await pg.screenshot(path=tmp, **k)
    Image.open(tmp).convert('RGB').save(path, 'JPEG', quality=85); os.remove(tmp)
async def una(b, W, H, tema, lang, caso, nombre, R, progreso=False):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True,
                              locale='en-US' if lang == 'en' else 'es-CR', timezone_id='America/Costa_Rica', color_scheme=tema, reduced_motion='reduce')
    await ctx.add_init_script('window.HC_INTERESES=true;')
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.on('console', lambda m: errs.append(m.text[:200]) if m.type == 'error' else None)
    await pg.clock.set_fixed_time('2026-11-06T10:00:00-06:00'); await pg.goto(APP); await pg.wait_for_timeout(400)
    e = V.de(caso, lang); e['theme'] = 'dark' if tema == 'dark' else 'light'
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(e, ensure_ascii=False)])
    await pg.reload(); await pg.wait_for_timeout(700)
    await pg.evaluate("()=>{S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save();render()}"); await pg.wait_for_timeout(300)
    await pg.add_style_tag(content='#toast{display:none!important}')
    await pg.click('.tabs [data-tab=progress]'); await pg.wait_for_timeout(600)
    if progreso:
        await pg.evaluate("document.getElementById('intRow').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(300)
        R[nombre + ' fila'] = await pg.evaluate("document.getElementById('intRow').innerText.replace(/\\n/g,' | ')")
        await jpg(pg, f'{OUT}/progreso-{nombre}.jpg')
    await pg.click('#intRow .door'); await pg.wait_for_timeout(900)
    m = await pg.evaluate(MED); R[nombre] = m
    await jpg(pg, f'{OUT}/hoja-{nombre}.jpg')
    if m['alto'][0] > m['alto'][1] + 2:
        await pg.set_viewport_size({'width': W, 'height': m['alto'][0] + 10}); await pg.wait_for_timeout(500)
        await jpg(pg, f'{OUT}/hoja-{nombre}-completa.jpg')
    R[nombre + ' errores'] = [x for x in errs if 'ServiceWorker' not in x and 'service worker' not in x.lower()]
    await ctx.close()
async def main():
    R = {}; EJ = V.EJ; B = V.BORDES
    g1 = copy.deepcopy(EJ); g1['debts'][0]['aprUnknown'] = True; g1['debts'][0]['apr'] = 36.48
    g2 = copy.deepcopy(g1); g2['debts'][1]['aprUnknown'] = True; g2['debts'][1]['apr'] = 36.48
    print(json.dumps([d['name'] for d in EJ['debts']], ensure_ascii=False), file=sys.stderr)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        await una(b, 440, 956, 'light', 'es', EJ, '440-dia', R, True)
        await una(b, 440, 956, 'dark', 'es', EJ, '440-noche', R, True)
        await una(b, 440, 956, 'light', 'en', EJ, '440-en', R)
        await una(b, 440, 956, 'light', 'es', B['never1'], '440-no-termina', R)
        await una(b, 440, 956, 'dark', 'es', B['never2'], '440-no-terminan-dos-noche', R)
        await una(b, 440, 956, 'light', 'en', B['never1'], '440-no-termina-en', R)
        await una(b, 440, 956, 'light', 'es', g1, '440-tasa-supuesta', R)
        await una(b, 440, 956, 'dark', 'es', g1, '440-tasa-supuesta-noche', R)
        await una(b, 440, 956, 'light', 'es', g2, '440-tasas-supuestas', R)
        await una(b, 440, 956, 'light', 'en', g1, '440-tasa-supuesta-en', R)
        await una(b, 320, 568, 'light', 'es', g2, '320-tasas-supuestas', R)
        await una(b, 320, 568, 'light', 'en', B['never2'], '320-no-terminan-dos-en', R)
    print(json.dumps(R, ensure_ascii=False, indent=1))
asyncio.run(main())
