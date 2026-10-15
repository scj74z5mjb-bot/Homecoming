# Piezas comunes de los guiones de la página de opciones del PRO. Receta de siempre (como p_comun.py de la P):
# reloj fijo 2026-10-05T15:00:00 (lunes), el «Ejemplo del PRO» (maqProDemo: base + tres gastos + quincena), S.name='Wilmer', recorrido y consejos vistos, .toast oculto.
# Además, las clases que la navegable le pone al <body> (menos-texto, aj-2, atras-arriba): Ajustes es la aj-2 que eligió Wilmer.
# 'Q' es maq-Q/app (la maqueta Q), 'PF' es maq-PF/app (las variantes de ayer, con el selector PFV), 'P' es maq-P/app (la P), 'O' es maq-O/app (la O cerrada), 'OA' es maq-OA/app (la O con la hoja A). No lee ni imprime nunca la línea const WEBP=.
import os, json
from playwright.async_api import async_playwright
SP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
RELOJ = '2026-10-05T15:00:00'
SEGURAS = ':root{padding-top:47px!important} nav.tabs{padding-bottom:calc(6px + 34px)!important}'   # iPhone con la app instalada (ESTADO 7b, 7 oct)
QAPP = os.environ.get('QAPP')   # otra carpeta para la Q (p. ej. la congelada maq-Q-97667226/app): así una medida nueva se ve fallar con la versión anterior
def ruta(m, qs='', arch='index.html'): return 'file://' + (f'{QAPP}/{arch}' if m == 'Q' and QAPP else f'{SP}/maq-{m}/app/{arch}') + qs
PFV0 = {'e': 'p', 'c': 'p', 'w': 'p', 'q': 'p', 't': 'p', 'y': 'p'}   # todo en «p»: la P (solo vale en la copia PF)
PFVQ = {'e': 'c', 'c': 'a', 'w': '1', 'q': 'a', 't': 'b', 'y': 'si'}   # lo que eligió Wilmer (la Q los trae fijos)
def pfv(**k):
    d = dict(PFV0); d.update(k); return d
async def abrir(b, m='Q', W=390, H=844, tema='light', lang='es', v=None, modo='pro', demo='pro', nav=True, seguras=False, extra='', reducir=False, pildora=False, qs='', pre='', arch='index.html'):
    """modo: 'pro' (pp-on), 'sin' (pp-door: sin el PRO, con las entradas) u 'o' (sin clase: la O). demo: 'pro' (ejemplo del PRO) o un ejemplo de loadDemo."""
    ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, locale='es-CR' if lang == 'es' else 'en-US', timezone_id='America/Costa_Rica',
                              color_scheme=tema, reduced_motion='reduce' if reducir else 'no-preference', has_touch=True)
    pg = await ctx.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(f'{m} {W}/{tema}: {e}'))
    pg.on('console', lambda x: pg.errs.append(f'{m} {W}/{tema}: {x.text}') if x.type == 'error' else None)
    await pg.clock.set_fixed_time(RELOJ)
    await pg.goto(ruta(m, qs, arch))
    await pg.add_style_tag(content='.toast{display:none!important}' + ('' if pildora else '#moreCue{display:none!important}') + (SEGURAS if seguras else ''))
    await pg.wait_for_timeout(400)
    js = (pre + ';') if pre else ''
    if nav: js += "document.body.classList.add('menos-texto','aj-2','atras-arriba');"
    if m in ('PF', 'Q') and v: js += 'Object.assign(PFV,%s);' % json.dumps(v)
    if demo == 'pro': js += "loadDemo('base');S.demoSig=dataSig();maqProDemo();"
    else: js += "loadDemo('%s');" % demo
    js += "document.body.classList.toggle('pp-on',%s);document.body.classList.toggle('pp-door',%s);" % (json.dumps(modo == 'pro'), json.dumps(modo == 'sin'))
    js += "S.lang='%s';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';%ssave();applyTheme();closeSheet(true);setScr=null;tab='savings';render();window.scrollTo(0,0)" % (lang, tema, extra)
    await pg.evaluate(js)
    await pg.wait_for_timeout(700)
    return ctx, pg
async def ir(pg, tab, espera=1500):
    await pg.evaluate("closeSheet(true);setScr=null;tab='%s';render();window.scrollTo(0,0)" % tab); await pg.wait_for_timeout(espera)
async def con_navegador(fn, motor='chromium'):
    async with async_playwright() as p:
        b = await (p.chromium.launch(executable_path=CHROME) if motor == 'chromium' else p.webkit.launch())
        try: return await fn(b)
        finally: await b.close()
# Las variantes de la página (código → PFV). PF4 usa PF2·1 y PF3·A (ed_pf.py lo fuerza con t distinto de p).
VARS = {
 'pf1-a': pfv(e='a'), 'pf1-b': pfv(e='b'), 'pf1-c': pfv(e='c'),
 'pf2a-a': pfv(c='a', w='1'), 'pf2a-b': pfv(c='b', w='1'),
 'pf2b-1': pfv(c='a', w='1'), 'pf2b-2': pfv(c='a', w='2'), 'pf2b-3': pfv(c='a', w='3'),
 'pf3-a': pfv(q='a'), 'pf3-b': pfv(q='b'), 'pf3-c': pfv(q='c'),
 'pf4-a': pfv(t='a'), 'pf4-b': pfv(t='b'), 'pf4-c': pfv(t='c'),
 'pf6': pfv(y='si'),
}
# Sabotaje en caliente: vuelve a definir una función global cambiándole un pedazo de su código (indirect eval en el ámbito global). Falla si el pedazo no está (el sabotaje tiene que poder aplicarse).
def sab(fn, viejo, nuevo):
    return "(()=>{const f=window[%s]||(0,eval)(%s);const s=f.toString();if(s.indexOf(%s)<0)throw new Error('sabotaje: no está el pedazo en '+%s);(0,eval)(%s+'='+s.split(%s).join(%s));})()" % tuple(json.dumps(x) for x in (fn, fn, viejo, fn, fn, viejo, nuevo))
