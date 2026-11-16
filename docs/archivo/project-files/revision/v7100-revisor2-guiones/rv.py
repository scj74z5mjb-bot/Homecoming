"""rv.py · ayudantes del revisor 2 de la v7.100 (no es una prueba). Usa los de pruebas/v7100/_v7100.py para abrir la app con reloj fijo."""
import asyncio, json, os, sys
W7 = '/tmp/claude-0/w7100/pruebas'
sys.path.insert(0, os.path.join(W7, 'v7100'))
from _v7100 import abrir, recargar, ejemplo, esperar, estado, deuda, pago, est, grp_de, MAQUETA_A, CHROME, async_playwright, TIPS_HOY, TIPS_TODOS, PEGAR_SI, guardar_grupos  # noqa
SHOTS = '/tmp/claude-0/rev7100-opus/shots'

# Lee el recorrido abierto: lo que dice, el marco, la tarjeta y lo que el motor quiere iluminar (tourL[tourI].el)
LEE = r"""()=>{const c=document.getElementById('tour'),L=document.getElementById('tourLayer'),h=document.getElementById('tourHole');
 const R=e=>{if(!e)return null;const r=e.getBoundingClientRect();return {l:Math.round(r.left),t:Math.round(r.top),r:Math.round(r.right),b:Math.round(r.bottom)}};
 const vis=e=>!!e&&!e.hidden&&getComputedStyle(e).display!=='none'&&getComputedStyle(e).visibility!=='hidden';
 const x=(typeof tourL!=='undefined'&&tourI>=0)?tourL[tourI]:null;let el=null;try{el=typeof tourEl==='function'?tourEl():null}catch(e){}
 const tb=document.querySelector('.tabs'),hd=document.querySelector('header');
 return {tourI:typeof tourI!=='undefined'?tourI:null,tourTab:typeof tourTab!=='undefined'?tourTab:null,tab:typeof tab!=='undefined'?tab:null,n:L&&vis(c)?(document.getElementById('tourN')||{}).textContent:'',
  t:vis(c)?(document.getElementById('tourT')||{}).textContent:'',card:vis(c)?R(c):null,layer:vis(L),nf:L?L.classList.contains('nf'):false,hole:vis(h)?R(h):null,
  sel:x?x.sel:null,el:R(el),elIn:el?el.isConnected:null,W:innerWidth,H:innerHeight,tabsTop:tb&&getComputedStyle(tb).display!=='none'?Math.round(tb.getBoundingClientRect().top):innerHeight,
  hdr:hd?Math.round(hd.getBoundingClientRect().bottom):0,sheet:!!document.querySelector('#sheet.open'),touring:document.body.classList.contains('touring'),
  locked:getComputedStyle(document.body).position,scrollY:Math.round(scrollY),tap:[...document.querySelectorAll('.tour-tap')].map(e=>e.parentElement&&(e.parentElement.id||e.parentElement.className.slice(0,30))),
  tourStep:S.tourStep||null,proTour:S.proTour,tips:S.tips||null}}"""

async def lee(pg):
    return await pg.evaluate(LEE)

def mide(x):
    """Problemas geométricos de un paso abierto. Devuelve lista de textos (vacía si bien)."""
    p = []
    if not x['card']:
        return ['sin tarjeta']
    C, M, E = x['card'], x['hole'], x['el']
    if C['t'] < -1 or C['b'] > x['H'] + 1:
        p.append(f"tarjeta fuera de pantalla {C}")
    if x['nf']:
        return p + ['modo sin marco (nf)']
    if not M:
        return p + ['sin marco']
    if not E:
        p.append('el elemento del paso no existe')
    if C['t'] >= M['b'] - 1:
        g = C['t'] - M['b']
    elif C['b'] <= M['t'] + 1:
        g = M['t'] - C['b']
    else:
        g = None; p.append(f'la tarjeta tapa el marco C={C} M={M}')
    if g is not None and g > 24.5:
        p.append(f'hueco {g} px > 24')
    if E:
        # el marco tiene que empezar en el elemento (±12) y cubrirlo de lado a lado; puede cortarse abajo (6l G)
        if not (M['l'] <= E['l'] + 1 and M['r'] >= E['r'] - 1):
            p.append(f'marco no cubre de lado a lado el elemento E={E} M={M}')
        if abs(M['t'] - E['t']) > 14:
            p.append(f'marco no empieza en el elemento E={E} M={M}')
        if M['b'] < E['b'] - 1 and M['b'] - M['t'] < 60:
            p.append(f'marco cortado y muy bajo E={E} M={M}')
    if M['t'] < x['hdr'] - 2:
        p.append(f'marco debajo del encabezado M={M} hdr={x["hdr"]}')
    if M['b'] > x['H'] + 1:
        p.append(f'marco sale de la pantalla M={M}')
    return p

async def quieto(pg, tope=4.0):
    t0 = asyncio.get_event_loop().time(); prev = None
    while True:
        x = await lee(pg)
        k = (x['n'], json.dumps(x['card']), json.dumps(x['hole']), x['scrollY'])
        if prev is not None and k == prev and x['card']:
            return x
        if asyncio.get_event_loop().time() - t0 > tope:
            return x
        prev = k
        await esperar(pg, 160)

async def espera_tour(pg, tope=7.0):
    t0 = asyncio.get_event_loop().time()
    while asyncio.get_event_loop().time() - t0 < tope:
        x = await lee(pg)
        if x['card']:
            await esperar(pg, 200)
            return await quieto(pg)
        await esperar(pg, 150)
    return None

async def siguiente(pg):
    x0 = await lee(pg)
    await pg.click('#tourNext')
    t0 = asyncio.get_event_loop().time()
    while asyncio.get_event_loop().time() - t0 < 4:
        await esperar(pg, 150)
        y = await lee(pg)
        if not y['card'] or y['n'] != x0['n']:
            break
    await esperar(pg, 250)
    return await quieto(pg)

def errores_utiles(errs):
    return [e for e in errs if 'favicon' not in e]

RELOJ = '2026-10-28T10:00:00-06:00'

async def abrir1(b, W=390, H=844, tema='light', lang='es', mov='reduce', init=(), pegar=False, rutas=None, dsf=1):
    """Como _v7100.abrir pero con deviceScaleFactor 1 y rutas opcionales (para simular internet lenta). Abre sin estado (la bienvenida)."""
    from _v7100 import BASE, KEY_POR_DEFECTO, vigilar
    ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=dsf, is_mobile=True, has_touch=True,
                              locale='en-US' if lang == 'en' else 'es-CR', timezone_id='America/Costa_Rica', service_workers='block',
                              reduced_motion=mov, color_scheme=tema)
    ctx.set_default_timeout(10000); ctx.set_default_navigation_timeout(60000)
    for x in ([PEGAR_SI] if pegar else []) + list(init):
        await ctx.add_init_script(x)
    if rutas:
        await rutas(ctx)
    pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
    await pg.clock.set_fixed_time(RELOJ)
    return ctx, pg, errs, BASE, KEY_POR_DEFECTO

async def poner(pg, BASE, KEY, e):
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(e, ensure_ascii=False)])
    await pg.goto(BASE + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 500)

# datos de ejemplo + PRO con grupos que suman lo básico (grupos=False: PRO prendido sin grupos; pro=False: sin PRO)
DEMO_PRO = r"""([tips,grupos,pro,extra])=>{loadDemo('base');S.toured=true;S.tips=tips;delete S.tourStep;delete S.proTour;
 if(pro){const e=monthParts().ess;const ids=['casa','comida','pasajes','familia','gustos'],f=[.35,.3,.15,.1,.1];let a=ids.map((k,i)=>Math.round(e*f[i]));a[0]+=e-a.reduce((u,v)=>u+v,0);
  S.pro={on:true,g:[],q:{on:false,a:0}};if(grupos)S.pro.grp=ids.map((k,i)=>({id:k,n:'',a:a[i],c:['dorado','verde','celeste','rosado','violeta'][i]}));}
 (new Function(extra||''))();save(true);}"""
