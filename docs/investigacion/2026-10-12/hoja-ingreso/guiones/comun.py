# Piezas comunes de las medidas y capturas de la hoja del ingreso. Receta de siempre (como o_comun.py de la maqueta O):
# reloj fijo 2026-10-05T15:00:00, un ejemplo cargado, S.name='Wilmer', recorrido y consejos vistos, .toast oculto.
# 'O' es $SP/ingreso/maq-O/app (la hoja de hoy, sin tocar); 'Oing' es $SP/ingreso/maq-Oing/app (las variantes, con el selector INGV).
# No lee ni imprime nunca la línea const WEBP=.
import os
from playwright.async_api import async_playwright
SP = os.environ['SP']; ING = f'{SP}/ingreso'
CHROME = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
AQUI = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.normpath(os.path.join(AQUI, '..', 'imagenes'))
VARS = ('hoy', 'a', 'b', 'c')
NOMBRE = {'hoy': 'como está', 'a': 'A · cajitas y «Cambiar»', 'b': 'B · monto grande y cajitas que se tocan', 'c': 'C · filas con «›»'}
DEMOS = ('base', 'cards', 'small', 'house', 'tight', 'split', 'cuotas')
def ruta(m): return 'file://' + f'{ING}/maq-{m}/app/index.html'
CARGA = "loadDemo('%s');S.lang='%s';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';%s;save();applyTheme();tab='savings';render()"
async def abrir(b, m, W, H, tema, lang='es', v='hoy', demo='base', datos='', reducir=False):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, locale='es-CR' if lang == 'es' else 'en-US',
                              color_scheme=tema, reduced_motion='reduce' if reducir else 'no-preference', has_touch=True)
    pg = await ctx.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(f'{m} {W}/{tema}: {e}'))
    pg.on('console', lambda x: pg.errs.append(f'{m} {W}/{tema}: {x.text}') if x.type == 'error' else None)
    await pg.clock.set_fixed_time('2026-10-05T15:00:00')
    await pg.goto(ruta(m)); await pg.add_style_tag(content='.toast{display:none!important}#moreCue{display:none!important}'); await pg.wait_for_timeout(400)
    await pg.evaluate(CARGA % (demo, lang, tema, datos or '0'))
    if m != 'O': await pg.evaluate("INGV='%s'" % v)
    await pg.wait_for_timeout(500)
    return ctx, pg
async def hoja_ingreso(pg, espera=700):
    # se entra como en la maqueta: la cajita «Hasta que te paguen» de Tu plata (shSettings('sSal'))
    await pg.evaluate("closeSheet(true);tab='savings';render();window.scrollTo(0,0)"); await pg.wait_for_timeout(300)
    await pg.click('#dayMini'); await pg.wait_for_timeout(espera)
async def con_navegador(fn, motor='chromium'):
    async with async_playwright() as p:
        b = await (p.chromium.launch(executable_path=CHROME) if motor == 'chromium' else p.webkit.launch())
        try: return await fn(b)
        finally: await b.close()
# Texto visible de la hoja: nodos de texto con caja, fuera de .sr y de lo escondido; la flechita «›» no cuenta.
JS_TEXTO = """()=>{const R=document.querySelector('#sheet');const w=document.createTreeWalker(R,NodeFilter.SHOW_TEXT);let n,out=[];
 while(n=w.nextNode()){const s=n.textContent;if(!s.trim())continue;const el=n.parentElement;if(!el||el.closest('.sr')||el.closest('[hidden]'))continue;const cs=getComputedStyle(el);if(cs.display==='none'||cs.visibility==='hidden')continue;
  const r=document.createRange();r.selectNodeContents(n);const b=r.getBoundingClientRect();if(!b.width||!b.height)continue;out.push(s)}
 for(const i of R.querySelectorAll('input')){if(i.value)out.push(i.value)}
 const txt=out.join(' ').replace(/›/g,' ').replace(/\\s+/g,' ').trim();return {txt,chars:txt.replace(/\\s/g,'').length,words:txt.split(' ').filter(x=>/[\\p{L}\\d]/u.test(x)).length}}"""
