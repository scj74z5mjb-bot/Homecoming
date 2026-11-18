"""_v7701.py · lo que comparten las pruebas de la v7.70.1 (spec «6s, v7.70.1», 28 oct: el atajo de «Ya pagué» en los consejos de Deudas). No es una prueba.

Regla 12: estas pruebas las escribió alguien que NO construye la v7.70.1, solo desde el texto de 6s, sin ver el prototipo ni la prueba de quien
construye. De la app se usa solo lo que ya existía en la v7.70 para LLEGAR a cada lugar y para leer el recorrido:
  · las pestañas (.tabs [data-tab]), Ajustes (header [data-action=settings]), #sheet, #confirm, #shade;
  · la tarjeta del recorrido (#tour, #tourN, #tourT, #tourB, #tourNext, #tourSkip) y su marco (#tourHole);
  · «Tus deudas» en carrusel (#dcar) o en lista (#dList), que existen desde la v7.64;
  · el diccionario I18N para los textos que 6s NO cambia (Tu plan, A cuál le toca primero, Probá sin miedo, «Ya pagué», «Listo», «N de M»…).
Los textos nuevos (ct_debts3_t, ct_debts3_b) se copian aquí de la tabla de 6s.3; la prueba no los toma de la app.
La fila de la demo se busca por el nombre de la deuda que se ve, y «Ya pagué» por su texto; el círculo, por su forma (redondo, gris translúcido,
de 20 a 90 px) encima de la fila. No se usa ninguna clase ni id nuevo.

Cómo se mide el movimiento (6s.7: «sin esperas fijas para lo nuevo»): un muestreador corre DENTRO de la página con requestAnimationFrame y
guarda, cuadro por cuadro, dónde está el nombre de la deuda de la demo, si «Ya pagué» se ve (prueba de toque con elementFromPoint en 5 puntos),
el círculo, la tarjeta, el marco, la hoja y la pista vieja. Lo que se espera que pase se espera con wait_for_function con tope de 9 s; si no
pasa en 9 s, el caso falla.

Reloj fijo: viernes 2 de octubre de 2026, 10:00 en Costa Rica (page.clock.set_fixed_time: solo fija la fecha; los temporizadores y las
animaciones corren de verdad).
"""
import asyncio, json, os, sys, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v764'))
sys.path.insert(0, AQUI)
from _v764 import EST_PAGOS, estado, deuda, pago, esperar, BASE, APP, KEY_POR_DEFECTO, vigilar, js, tocar_texto, cerrar_recorrido  # noqa: E402,F401
from _comun import CHROME, FUENTE  # noqa: E402
from _v763 import contraste, rgb, luminancia, mismo_color, color_token  # noqa: E402,F401
from playwright.async_api import async_playwright, TimeoutError as PWTimeout  # noqa: E402

RELOJ = '2026-10-02T10:00:00-06:00'
RELOJ_NOV = '2026-11-02T10:00:00-06:00'
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
# V7701_INIT=archivo.js: un guion que se pone antes de cargar cada página. Solo para probar las pruebas (una maqueta que hace pasar un caso, o una
# mutación que lo tumba); la prueba de verdad corre sin él.
EXTRA_INIT = [open(os.environ['V7701_INIT'], encoding='utf-8').read()] if os.environ.get('V7701_INIT') else []
TOPE = 9000   # ms: lo que se espera que pase y no pasa en 9 s hace fallar el caso

# ---------------------------------------------------------------- 6s.3, tal cual (comillas: « » en español; “ ” en inglés)
TX = {
    'es': {'ct_debts3_t': 'Atajo para «Ya pagué»',
           'ct_debts3_b': 'En la lista, deslizá una deuda a la izquierda y tocá «Ya pagué». Deslizar solo no anota nada.'},
    'en': {'ct_debts3_t': 'Shortcut for “I paid”',
           'ct_debts3_b': 'In the list, swipe a debt to the left and tap “I paid”. Swiping alone records nothing.'},
}
# 6s.6: la pista vieja (P2, v7.64). Textos de sw_hint en la v7.70 (0f8005f), copiados aquí: no deben verse nunca.
PISTA_VIEJA = {'es': 'Deslizá una deuda para anotar su pago.', 'en': 'Swipe a debt to record its payment.'}

# 6s.4 / pedido: lo que se compara antes y después (deudas, pagos, ahorro, pago al mes, camino, salario, lo básico, gastos del año, día de pago)
DATOS = ['debts', 'payments', 'fund', 'budget', 'method', 'salary', 'essentials', 'yearly', 'payday']
DEL_RECORRIDO = ['tips', 'tourStep']   # 6s.4: lo único que se guarda (lo de siempre del recorrido)


# ---------------------------------------------------------------- estados
def base(**k):
    """EST_PAGOS de v764 (tres deudas: Tarjeta BAC pagada entera el 1 de octubre, Préstamo pagado a medias, Visa sin pagar; ₡37,000 de más).
    Las filas de la lista van en el orden de S.debts: Tarjeta BAC (pagada), Préstamo (pendiente), Visa (pendiente).
    → la PRIMERA fila con pago pendiente es «Préstamo» (no la primera fila de la lista). Consejos de Deudas ya vistos (se abren a pedido)."""
    e = EST_PAGOS(**k)
    e.setdefault('tips', {'today': True, 'debts': True, 'money': True, 'progress': True})
    e.setdefault('swHint', True)   # la pista vieja ya vista: en la v7.70 su meneo (44 px) movería la fila; la pista vieja se prueba aparte (y10)
    return e


def sin_extra(**k):
    """₡0 de más (8e 14 A): el pago al mes es la suma de los mínimos (15,000 + 40,000 + 8,000 = 63,000)."""
    return base(budget=63000, **k)


def todo_pagado(**k):
    """Las tres deudas pagadas este mes (de más, para que ninguna quede pendiente)."""
    e = base(**k)
    e['payments'] = e['payments'] + [pago('q3', 'b', '2026-10-01', 20000, 5000), pago('q4', 'c', '2026-10-01', 60000, 4000)]
    return e


def una_deuda(**k):
    """Una sola deuda, con pago pendiente."""
    e = base(**k)
    e['debts'] = [d for d in e['debts'] if d['id'] == 'b']
    e['payments'] = [p for p in e['payments'] if p['debt'] == 'b']
    e['budget'] = 60000
    return e


def con_cuotas(n, **k):
    """Las tres deudas pagadas este mes y `n` compras a cuotas sin pagar (lo único pendiente). Con n ≥ 2 van agrupadas en «Tus cuotas ›»."""
    e = todo_pagado(**k)
    cu = [deuda('c1', 'Lentes', 'cuotas', 100000, 25000, 20), deuda('c2', 'Refri', 'cuotas', 245000, 35000, 25)][:n]
    e['debts'] = e['debts'] + cu
    e['budget'] = 100000 + sum(d['min'] for d in cu)
    return e


def una_en_cero(**k):
    """Dos deudas: Tarjeta BAC ya en ₡0 (pagada entera antes) y Préstamo con pago pendiente. Con una sola deuda con saldo, el paso 2 es
    «Probá sin miedo» (ya existía); 6s.1 dice que el atajo va después de él: «3 de 3»."""
    e = base(**k)
    e['debts'] = [dict(d, balance=0) if d['id'] == 'a' else d for d in e['debts'] if d['id'] in ('a', 'b')]
    e['payments'] = [p for p in e['payments'] if p['debt'] in ('a', 'b')]
    e['budget'] = 55000
    return e


# ---------------------------------------------------------------- abrir
def hacer_nueva(b):
    async def nueva(W=390, H=844, est=None, reducir=False, tema=None, reloj=RELOJ):
        lang = (est or {}).get('lang', 'es')
        o = dict(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True,
                 locale='en-US' if lang == 'en' else 'es-CR', timezone_id='America/Costa_Rica', service_workers='block',
                 reduced_motion='reduce' if reducir else 'no-preference')
        tm = tema or (est or {}).get('theme')
        if tm in ('light', 'dark'):
            o['color_scheme'] = tm
        ctx = await b.new_context(**o)
        ctx.set_default_timeout(10000); ctx.set_default_navigation_timeout(60000)
        for x in EXTRA_INIT:
            await ctx.add_init_script(x)
        pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
        await pg.clock.set_fixed_time(reloj)
        if est is not None:
            await poner(pg, est)
        return ctx, pg, errs
    return nueva


async def poner(pg, est):
    """Escribe el estado desde una página del mismo origen que no es la app (así la app no lo pisa) y abre la app."""
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY_POR_DEFECTO, json.dumps(est)])
    await pg.goto(APP)
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 500)
    await cerrar_recorrido(pg)


async def guardado(pg):
    return await pg.evaluate("(k)=>{try{return JSON.parse(localStorage.getItem(k))}catch(e){return null}}", KEY_POR_DEFECTO)


async def tx_app(pg, k, **v):
    """Un texto que 6s no cambia, del diccionario de la app, en el idioma de la página."""
    s = await pg.evaluate("(k)=>{try{return I18N[(S&&S.lang)||'es'][k]}catch(e){return null}}", k)
    if s is None:
        return None
    for a, b in v.items():
        s = s.replace('{' + a + '}', str(b))
    return s.replace(' ', ' ').replace(' ', ' ')


async def esperar_que(pg, expr, arg=None, tope=TOPE):
    """wait_for_function con tope (9 s): True si pasó, False si no."""
    try:
        await pg.wait_for_function(expr, arg=arg, timeout=tope, polling='raf')
        return True
    except PWTimeout:
        return False


async def ir(pg, tab):
    await pg.click(f'.tabs [data-tab={tab}]')
    await esperar_que(pg, "(t)=>{const b=document.querySelector('.tabs [data-tab='+t+']');return !!b&&(b.getAttribute('aria-current')||b.getAttribute('aria-selected')||b.className).toString().length>0&&!!document.getElementById('view').children.length}", tab, 3000)
    await esperar(pg, 500)   # el fundido de la pestaña (lo que ya existía)


async def modo(pg):
    """'lista', 'carrusel' o None (lo que existía desde la v7.64: #dList y #dcar)."""
    return await pg.evaluate("()=>document.getElementById('dList')?'lista':document.getElementById('dcar')?'carrusel':null")


async def a_lista(pg):
    """«Ver todas en lista» (f2_list, ya existía) si está en carrusel."""
    if await modo(pg) == 'carrusel':
        await tocar_texto(pg, await tx_app(pg, 'f2_list'), 'empieza', 'view', 500)
    return await modo(pg) == 'lista'


async def solo_lista(pg):
    """v7.114 · spec 6bq.5b 1 (M1): «Tus deudas» muestra solo la lista. Se quitaron el carrusel (#dcar, .dcar-card) y el botón «Ver todas en lista» /
    «Ver de a una» ([data-action=dmode]). True si en pantalla está la lista y no queda nada de eso."""
    return await pg.evaluate("()=>!!document.querySelector('#view #dList')&&!document.querySelector('#view #dcar,#view .dcar-card,#view [data-action=dmode]')")


async def a_carrusel(pg):
    if await modo(pg) == 'lista':
        await tocar_texto(pg, await tx_app(pg, 'f2_one'), 'empieza', 'view', 500)
    return await modo(pg) == 'carrusel'


async def como_funciona(pg):
    """«¿Cómo funciona esta pantalla?» al final de Deudas (ya existía). Devuelve True si se abrió la tarjeta del recorrido."""
    ok = await tocar_texto(pg, await tx_app(pg, 'ct_help'), 'empieza', 'view', 50)
    return ok and await tarjeta_quieta(pg)


async def tarjeta_quieta(pg, tope=TOPE):
    """Espera a que la tarjeta del recorrido esté a la vista y entera (opacidad 1)."""
    return await esperar_que(pg, "()=>{const c=document.getElementById('tour');return !!c&&!c.hidden&&getComputedStyle(c).opacity==='1'&&c.getBoundingClientRect().height>0}", None, tope)


async def tarjeta(pg):
    return await pg.evaluate("""()=>{const c=document.getElementById('tour');const N=s=>String(s||'').replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();
      if(!c||c.hidden)return null;return {n:N(document.getElementById('tourN').textContent),t:N(document.getElementById('tourT').textContent),
      b:N(document.getElementById('tourB').textContent),next:N(document.getElementById('tourNext').textContent),skip:N(document.getElementById('tourSkip').textContent)}}""")


async def siguiente_hasta(pg, cuenta, tope=TOPE):
    """Toca «Siguiente» y espera a que la tarjeta diga `cuenta` (por ejemplo «2 de 3») y esté quieta."""
    await pg.click('#tourNext')
    ok = await esperar_que(pg, "(n)=>{const e=document.getElementById('tourN');const c=document.getElementById('tour');return !!e&&!!c&&!c.hidden&&e.textContent.replace(/[\\u00a0\\u202f]/g,' ').trim()===n}", cuenta, tope)
    return ok and await tarjeta_quieta(pg, tope)


async def pasos(pg):
    """Recorre el recorrido abierto con «Siguiente» hasta el final y devuelve [tarjeta de cada paso]. No toca el último botón."""
    out = []
    for _ in range(8):
        c = await tarjeta(pg)
        if not c:
            break
        out.append(c)
        try:
            n, m = [int(x) for x in c['n'].replace(' of ', ' de ').split(' de ')]
        except Exception:
            break
        if n >= m:
            break
        if not await siguiente(pg):
            break
    return out


async def cerrado(pg, tope=TOPE):
    return await esperar_que(pg, "()=>{const c=document.getElementById('tour');return !c||c.hidden||getComputedStyle(c).opacity==='0'}", None, tope)


# ---------------------------------------------------------------- el muestreador (requestAnimationFrame dentro de la página)
# cfg: {demo: nombre de la deuda de la demo, ref: nombre de otra fila que no se mueve, paid: «Ya pagué», ms: cuánto muestrear, rest: px de la
#       diferencia demo−ref en reposo (medida antes con la lista quieta)}
MUESTRA_JS = r"""(cfg)=>{
 const N=s=>String(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
 const R=r=>[r.left,r.top,r.right,r.bottom].map(x=>Math.round(x*10)/10);
 const V=()=>document.getElementById('view');
 const textEls=(root,txt)=>{const out=[];if(!root)return out;const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);let n;while((n=w.nextNode())){if(N(n.nodeValue)===txt&&n.parentElement)out.push(n.parentElement)}return out};
 const paidIn=c=>c?[...c.querySelectorAll('button,[role=button]')].find(b=>N(b.textContent)===cfg.paid)||null:null;
 const rowOf=e=>{for(let x=e,i=0;x&&x.id!=='view'&&i<7;x=x.parentElement,i++){if(paidIn(x))return x}return null};
 const fuera=e=>!!e.closest('#dcar,#tour,#sheet,#confirm');
 const demoEl=()=>{for(const e of textEls(V(),cfg.demo)){if(fuera(e))continue;const c=rowOf(e);if(c)return [e,c]}return [null,null]};
 const refEl=()=>{for(const e of textEls(V(),cfg.ref)){if(fuera(e))continue;if(e.getBoundingClientRect().width>0)return e}return null};
 const gris=c=>{const m=String(c||'').match(/[\d.]+/g);if(!m||m.length<3)return false;const v=m.map(Number),a=v.length>3?v[3]:1;return a>=0.05&&Math.max(v[0],v[1],v[2])-Math.min(v[0],v[1],v[2])<=34};
 const redondo=(q,w)=>{const s=q.borderTopLeftRadius;return s.includes('%')?parseFloat(s)>=45:parseFloat(s)>=w*0.45};
 const toca=(a,b,m)=>a.left<b.right+m&&a.right>b.left-m&&a.top<b.bottom+m&&a.bottom>b.top-m;
 // el círculo: un elemento (o ::before/::after dentro de la fila) redondo, gris translúcido u opaco, de 20 a 90 px, encima de la fila (o de la caja que se pase)
 const circulos=(caja,els)=>{const out=[];if(!caja)return out;
   for(const e of document.body.querySelectorAll('*')){const w=e.offsetWidth,h=e.offsetHeight;if(!(w>=20&&w<=90&&Math.abs(w-h)<=3))continue;if(e.closest('#tour'))continue;
     const r=e.getBoundingClientRect();if(r.width<1||!toca(r,caja,4))continue;const q=getComputedStyle(e);
     if(q.visibility==='hidden'||q.display==='none'||parseFloat(q.opacity)<0.05||!redondo(q,w)||!gris(q.backgroundColor))continue;
     out.push({r:R(r),w:Math.round(r.width*10)/10,bg:q.backgroundColor,op:q.opacity,ah:!!e.closest('[aria-hidden="true"]'),pe:q.pointerEvents,ps:false,cl:String(e.className||'').slice(0,40)});els.push(e)}
   return out};
 const pseudos=(c)=>{const out=[];if(!c)return out;for(const e of [c,...c.querySelectorAll('*')])for(const p of ['::before','::after']){const q=getComputedStyle(e,p);
     if(!q||q.content==='none'||q.display==='none'||q.visibility==='hidden')continue;const w=parseFloat(q.width),h=parseFloat(q.height);if(!(w>=20&&w<=90&&Math.abs(w-h)<=3))continue;
     if(!redondo(q,w)||!gris(q.backgroundColor)||parseFloat(q.opacity)<0.05)continue;const hr=e.getBoundingClientRect(),l=parseFloat(q.left),t=parseFloat(q.top);
     const x=hr.left+(isNaN(l)?0:l),y=hr.top+(isNaN(t)?0:t);out.push({r:[x,y,x+w,y+h].map(v=>Math.round(v*10)/10),w,bg:q.backgroundColor,op:q.opacity,ah:!!e.closest('[aria-hidden="true"]'),pe:q.pointerEvents,ps:true,cl:p})}
   return out};
 const caja=(e)=>e?e.getBoundingClientRect():null;
 const golpe=(b,dots)=>{if(!b)return [0,0];const r=b.getBoundingClientRect();if(r.width<2||r.height<2)return [0,0];let enB=0,enD=0;const y=r.top+r.height/2;
   for(const f of [.15,.3,.5,.7,.85]){const x=r.left+r.width*f;if(x<0||y<0||x>=innerWidth||y>=innerHeight)continue;const h=document.elementFromPoint(x,y);if(!h)continue;
     if(b.contains(h))enB++;else if(dots.some(d=>d===h||d.contains(h)))enD++}return [enB,enD]};
 const pseudoFondo=(b)=>['::before','::after'].map(p=>{const q=getComputedStyle(b,p);return q&&q.content!=='none'?q.backgroundColor+'|'+q.opacity:''}).join(';');
 // un cuadro: lo que se ve ahora (también se usa solo, con foto())
 const cuadro=(t)=>{
   const [e,c]=demoEl(),ref=refEl(),b=paidIn(c);
   const tc=document.getElementById('tour'),tr=tc&&!tc.hidden?tc.getBoundingClientRect():null;
   const hole=document.getElementById('tourHole'),hr=hole&&!hole.hidden?hole.getBoundingClientRect():null;
   const cr=caja(c);
   const zona=cr?{left:cr.left-30,right:cr.right+30,top:cr.top-30,bottom:cr.bottom+30}:null;
   const els=[];let dots=zona?circulos(zona,els):[];
   dots=dots.concat(c?pseudos(c):[]);
   const g=golpe(b,els);
   let bq=null;if(b){const q=getComputedStyle(b);bq={r:R(b.getBoundingClientRect()),vis:q.visibility,op:q.opacity,bg:q.backgroundColor,col:q.color,fil:q.filter,sh:q.boxShadow,ps:pseudoFondo(b),hitB:g[0],hitD:g[1],ah:!!b.closest('[aria-hidden="true"]')}}
   const sh=document.getElementById('sheet'),cf=document.getElementById('confirm'),hint=document.querySelector('#swHint,.sw-hint');
   return {t,title:tc&&!tc.hidden?N(document.getElementById('tourT').textContent):null,n:tc&&!tc.hidden?N(document.getElementById('tourN').textContent):null,
     cop:tc&&!tc.hidden?parseFloat(getComputedStyle(tc).opacity):0,card:tr?R(tr):null,hole:hr&&hr.width>0?R(hr):null,
     lista:!!document.getElementById('dList'),carr:!!document.getElementById('dcar'),
     x:e?Math.round(e.getBoundingClientRect().left*10)/10:null,xref:ref?Math.round(ref.getBoundingClientRect().left*10)/10:null,
     row:cr?R(cr):null,rowcls:c?String(c.className):null,ah:e?!!e.closest('[aria-hidden="true"]'):null,paid:bq,dots,
     hoja:!!(sh&&sh.classList.contains('open')),conf:!!(cf&&cf.classList.contains('open')),hint:!!(hint&&hint.getClientRects().length),vw:innerWidth,vh:innerHeight}};
 if(cfg.ms===0){try{return cuadro(0)}catch(err){return {t:-1,err:String(err)}}}
 const fr=[];window.__m7701={fr,done:false,stop:false,t0:document.timeline.currentTime};
 const lim=cfg.ms||12000;
 const paso=()=>{try{fr.push(cuadro(Math.round(document.timeline.currentTime-window.__m7701.t0)))}catch(err){fr.push({t:-1,err:String(err)})}
 if(!window.__m7701.stop&&document.timeline.currentTime-window.__m7701.t0<lim)requestAnimationFrame(paso);else window.__m7701.done=true;};
 requestAnimationFrame(paso);return true}"""


async def foto(pg, cfg):
    """Un solo cuadro, ahora (sin muestrear)."""
    return await pg.evaluate(MUESTRA_JS, dict(cfg, ms=0))


async def esperar_fila(pg, cfg, que, tope=TOPE):
    """Espera (tope 9 s) a que la fila de la demo esté: 'cerrada' (|desplazamiento| < 2 px y sin círculo) o 'abierta' (≥ 100 px)."""
    return await esperar_que(pg, """([js,cfg,que])=>{const z=(0,eval)(js)(Object.assign({},cfg,{ms:0}));if(!z||z.t<0||z.x==null||z.xref==null)return false;
      const off=(z.xref-z.x)-(cfg.rest||0);return que==='cerrada'?Math.abs(off)<2&&!z.dots.length:off>=100}""", [MUESTRA_JS, cfg, que], tope)

# el estado de la fila de la demo ahora mismo (para wait_for_function): desplazamiento y si hay círculo
AHORA_JS = r"""(cfg)=>{const f=window.__m7701&&window.__m7701.fr;if(!f||!f.length)return false;const u=f[f.length-1];if(u.t<0)return false;
  const off=(u.x!=null&&u.xref!=null)?(u.xref-u.x)-(cfg.rest||0):null;
  if(cfg.que==='atajo')return u.title===cfg.title&&u.cop>=0.99;
  if(cfg.que==='abierta')return off!=null&&off>=(cfg.min||30);
  if(cfg.que==='vuelta'){const vio=f.some(z=>z.x!=null&&z.xref!=null&&(z.xref-z.x)-(cfg.rest||0)>=(cfg.min||30));return vio&&off!=null&&Math.abs(off)<2&&!u.dots.length}
  return false}"""


async def muestrear(pg, cfg):
    await pg.evaluate(MUESTRA_JS, cfg)


async def parar(pg):
    await pg.evaluate("()=>{if(window.__m7701)window.__m7701.stop=true}")
    await esperar_que(pg, "()=>!window.__m7701||window.__m7701.done", None, 3000)
    return await pg.evaluate("()=>window.__m7701?window.__m7701.fr:[]")


async def reposo(pg, demo, ref):
    """Con la lista quieta (antes del recorrido), cuánto difiere el borde izquierdo del nombre de la demo del de la fila de referencia."""
    return await pg.evaluate("""([d,r])=>{const N=s=>String(s||'').replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();
      const f=t=>{const w=document.createTreeWalker(document.getElementById('view'),NodeFilter.SHOW_TEXT);let n;while((n=w.nextNode())){if(N(n.nodeValue)===t&&n.parentElement&&!n.parentElement.closest('#dcar')&&n.parentElement.getBoundingClientRect().width>0)return n.parentElement.getBoundingClientRect().left}return null};
      const a=f(d),b=f(r);return a==null||b==null?null:Math.round((b-a)*10)/10}""", [demo, ref])


async def recorrido_otra_vez(pg):
    """Ajustes › Más › «Ver el recorrido otra vez» (lo que ya existía). Devuelve True si se abrió la tarjeta (el recorrido de Hoy)."""
    await pg.click('header [data-action=settings]'); await esperar(pg, 650)
    await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=ayuda] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla ayuda (fila 45, 6v8.40)');b.click()})()"); await esperar(pg, 650)   # fila 45 (6v8.40): «Ver el recorrido otra vez» es una fila de la pantalla «Ayuda»
    ok = await tocar_texto(pg, await tx_app(pg, 'tour_btn'), 'igual', 'doc', 50)
    return ok and await tarjeta_quieta(pg)


async def dedo(pg, x, y, dx, n=12, soltar=True):
    """Un dedo de verdad (eventos táctiles de Chromium por CDP: dan touch* y pointer* como en un teléfono): apoya en (x, y) y corre dx px."""
    cdp = await pg.context.new_cdp_session(pg)
    await cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': x, 'y': y}]})
    for i in range(1, n + 1):
        await cdp.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': [{'x': x + dx * i / n, 'y': y}]})
        await pg.wait_for_timeout(16)
    if soltar:
        await cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
    await cdp.detach()


async def deslizar_fila(pg, cfg, dx=-150):
    """Desliza con el dedo la fila de la demo (apoya a un tercio de la fila, a media altura)."""
    z = await foto(pg, cfg)
    if not z or not z.get('row'):
        return False
    r = z['row']
    await dedo(pg, r[0] + (r[2] - r[0]) * 0.4, (r[1] + r[3]) / 2, dx)
    return True


def iguales(antes, despues):
    """{campo: igual} para los datos de 6s.4 / del pedido; y qué otras claves cambiaron (solo para leer)."""
    a, d = antes or {}, despues or {}
    eq = {k: json.dumps(a.get(k), sort_keys=True) == json.dumps(d.get(k), sort_keys=True) for k in DATOS}
    otras = sorted(k for k in set(a) | set(d) if k not in DATOS and json.dumps(a.get(k), sort_keys=True) != json.dumps(d.get(k), sort_keys=True))
    return eq, otras


def completar(R, claves):
    """Las claves ok_ que el caso no llegó a medir (porque el paso no salió) quedan en False: así la lista de lo que falla está entera."""
    for k in claves:
        R.setdefault(k, False)


async def siguiente(pg):
    """Toca «Siguiente» y espera (tope 9 s) a que cambie el número de paso y la tarjeta quede entera. False si el recorrido se cerró."""
    antes = (await tarjeta(pg) or {}).get('n')
    await pg.click('#tourNext')
    ok = await esperar_que(pg, "(n)=>{const c=document.getElementById('tour'),e=document.getElementById('tourN');return !c||c.hidden||(e&&e.textContent.replace(/[\\u00a0\\u202f]/g,' ').trim()!==n)}", antes)
    return ok and bool(await tarjeta(pg)) and await tarjeta_quieta(pg)


async def al_paso(pg, i):
    """Desde el paso 1 abierto, «Siguiente» hasta el paso i."""
    for _ in range(i - 1):
        if not await siguiente(pg):
            return False
    return True


async def correr_atajo(pg, cfg, previo, observar=4000):
    """Desde el paso 1 abierto: va al paso `previo` (el de antes del atajo), empieza a muestrear, toca «Siguiente» y espera (tope 9 s cada cosa)
    a que salga el atajo y, si la fila se mueve (sin «reducir movimiento»), a que vuelva cerrada y sin círculo. Después mira `observar` ms más
    (para ver que no se repite: es una ventana fija para algo que NO debe pasar). Devuelve (salió, volvió, análisis)."""
    llego = await al_paso(pg, previo)
    await muestrear(pg, dict(cfg, ms=cfg.get('ms', 20000)))
    await pg.click('#tourNext')
    sale = llego and await esperar_que(pg, AHORA_JS, dict(cfg, que='atajo'))
    vuelve = None
    if sale and not cfg.get('quieta'):
        vuelve = await esperar_que(pg, AHORA_JS, dict(cfg, que='vuelta', min=30))
    if sale:
        await pg.wait_for_timeout(observar)
    fr = await parar(pg)
    return sale, vuelve, analizar(fr, cfg)


CLAVES_DEMO = ['ok_paso_atajo_sale', 'ok_lista_durante_el_paso', 'ok_quieta_mientras_aparece_la_tarjeta', 'ok_fila_se_corre_100', 'ok_paid_visible_con_la_fila_corrida',
               'ok_paid_albaricoque', 'ok_circulo_sale_sobre_la_fila', 'ok_circulo_pasa_sobre_paid', 'ok_circulo_se_achica_al_tocar', 'ok_paid_se_oscurece_al_tocar',
               'ok_vuelve_antes_de_9s', 'ok_vuelve_deslizandose', 'ok_tiempos_de_6s2', 'ok_no_abre_hoja', 'ok_una_sola_vez', 'ok_fila_aria_hidden', 'ok_circulo_aria_hidden',
               'ok_pista_vieja_no_sale', 'ok_tarjeta_no_tapa_la_fila', 'ok_fila_en_pantalla', 'ok_marco_ilumina_la_fila']


def revisar_demo(R, sale, vuelve, A, apricot, pre=''):
    """Las claves ok_ de una demo con movimiento (6s.2, 6s.4, 6s.5, 6s.6, 6s.7). Tolerancias de tiempo en el LEEME."""
    k = lambda x: x.replace('ok_', 'ok_' + pre) if pre else x
    R[f'info_{pre}demo'] = {x: A.get(x) for x in ('cuadros', 't_tarjeta', 't_tarjeta_entera', 'max_off', 't_empieza', 't_abierta', 't_circulo', 't_circulo_sobre_paid', 't_oscurece',
                                                   't_vuelve_desde', 't_cerrada', 't_todo_como_estaba', 'vuelta_cuadros_intermedios', 'vuelta_dura_ms', 'vuelta_salto_max', 'circulo', 'circulo_ancho_max',
                                                   'tarjeta_tapa_px2', 'tapa_paid_px2', 'marco', 'fila', 'ms_observado_despues')}
    R[k('ok_paso_atajo_sale')] = bool(sale)
    if not sale:
        return
    R[k('ok_lista_durante_el_paso')] = A['lista_en_el_paso']
    R[k('ok_quieta_mientras_aparece_la_tarjeta')] = A['quieta_al_aparecer']
    fr_ok = A.get('max_off') is not None and A['max_off'] >= 100
    R[k('ok_fila_se_corre_100')] = fr_ok
    R[k('ok_paid_visible_con_la_fila_corrida')] = bool(A.get('paid_visible_abierta'))
    ca = A.get('cuadro_abierta')
    R[f'info_{pre}paid_abierta'] = ca
    R[k('ok_paid_albaricoque')] = bool(ca and ca['paid'] and mismo_color(ca['paid']['bg'], apricot, 3))
    R[k('ok_circulo_sale_sobre_la_fila')] = bool(A.get('circulo_sobre_la_fila_al_salir'))
    R[k('ok_circulo_pasa_sobre_paid')] = bool(A.get('circulo_sobre_paid'))
    R[k('ok_circulo_se_achica_al_tocar')] = bool(A.get('circulo_se_achica'))
    R[k('ok_paid_se_oscurece_al_tocar')] = bool(A.get('boton_se_oscurece'))
    R[k('ok_vuelve_antes_de_9s')] = bool(vuelve)
    R[k('ok_vuelve_deslizandose')] = bool(A.get('vuelta_cuadros_intermedios', 0) >= 3 and (A.get('vuelta_dura_ms') or 0) >= 300
                                          and A.get('vuelta_salto_max') is not None and A['max_off'] and A['vuelta_salto_max'] <= 0.6 * A['max_off'])
    # 6s.2 (tabla; el 0 aclarado en 582f436): t = 0 cuando la tarjeta del atajo TERMINÓ de aparecer (primer cuadro con opacidad ≥ 0,99,
    # t_tarjeta_entera), no cuando cambia el título: así se mide la demo y no el viaje de la tarjeta (~0,75–0,95 s). Desde ese 0, con holgura:
    #   empieza a correrse entre 0,5 y 1,2 s (tabla: 0,8 s; antes de 0,5 s la fila tiene que estar quieta);
    #   abierta (≥ 100 px) antes de 2,0 s (tabla: 1,7 s);
    #   el círculo sale entre 0,3 y 1,0 s (tabla: 0,5–0,8 s);
    #   todo como estaba (cerrada y sin círculo) antes de 4,2 s (tabla: 3,7 s; 0,5 s de holgura por los temporizadores que se atrasan con la
    #   máquina cargada y por el cuadro de 16 ms en que se mira).
    e0 = (A.get('t_tarjeta_entera') or 0) - (A.get('t_tarjeta') or 0)
    rel = lambda x: None if x is None else x - e0
    te, ta, tc, tz = rel(A.get('t_empieza')), rel(A.get('t_abierta')), rel(A.get('t_circulo')), rel(A.get('t_todo_como_estaba'))
    R[f'info_{pre}tiempos_desde_tarjeta_entera'] = {'empieza': te, 'abierta': ta, 'circulo': tc, 'todo_como_estaba': tz, 'tarjeta_tarda': e0}
    R[k('ok_tiempos_de_6s2')] = bool(te is not None and 500 <= te <= 1200 and ta is not None and ta <= 2000 and tc is not None and 300 <= tc <= 1000
                                     and tz is not None and tz <= 4200)
    R[k('ok_no_abre_hoja')] = not A['hoja_o_confirmacion']
    R[k('ok_una_sola_vez')] = A.get('se_repite') is False and A.get('circulo_despues') is False and (A.get('ms_observado_despues') or 0) >= 3000
    R[k('ok_fila_aria_hidden')] = A.get('fila_aria_hidden_moviendose') is True
    R[k('ok_circulo_aria_hidden')] = A.get('circulo_aria_hidden') is True
    R[k('ok_pista_vieja_no_sale')] = not A['pista_vieja']
    R[k('ok_tarjeta_no_tapa_la_fila')] = A['tarjeta_tapa_px2'] == 0 and A['tapa_paid_px2'] == 0
    R[k('ok_fila_en_pantalla')] = A['fila_en_pantalla']
    R[k('ok_marco_ilumina_la_fila')] = A['marco_con_la_fila']


async def revisar_final(R, pg, cfg, modo_esperado, pre=''):
    """6s.2 y 6s.4 después de «Listo» o «Saltar»: la tarjeta se va; vuelve el carrusel si el recorrido lo cambió (o se queda la lista);
    en la lista, la fila de la demo cerrada, sin círculo, con la misma clase que otra fila pendiente (Visa) y sin aria-hidden."""
    R[f'ok_{pre}tarjeta_se_va'] = await cerrado(pg)
    R[f'ok_{pre}vuelve_{modo_esperado}'] = await esperar_que(pg, "(m)=>m==='carrusel'?!!document.getElementById('dcar')&&!document.getElementById('dList'):!!document.getElementById('dList')", modo_esperado)
    if modo_esperado == 'carrusel':
        await a_lista(pg)
    R[f'ok_{pre}fila_cerrada_y_sin_circulo'] = await esperar_fila(pg, cfg, 'cerrada')
    z = await foto(pg, cfg)
    otra = await foto(pg, dict(cfg, demo='Visa'))
    R[f'info_{pre}final'] = {'clase_demo': z.get('rowcls'), 'clase_visa': otra.get('rowcls'), 'off': desplaz(z, cfg.get('rest', 0)), 'circulos': z.get('dots'), 'aria_hidden': z.get('ah')}
    R[f'ok_{pre}fila_sin_clase_de_la_demo'] = bool(z.get('rowcls') is not None and set((z.get('rowcls') or '').split()) == set((otra.get('rowcls') or '').split()))
    R[f'ok_{pre}fila_sin_aria_hidden'] = z.get('ah') is False
    R[f'ok_{pre}sin_hoja'] = not z.get('hoja') and not z.get('conf')


# ---------------------------------------------------------------- lectura de los cuadros
def desplaz(z, rest):
    if z.get('x') is None or z.get('xref') is None:
        return None
    return round((z['xref'] - z['x']) - rest, 1)


def paid_visible(z):
    p = z.get('paid')
    if not p:
        return False
    return p['vis'] != 'hidden' and float(p['op']) > 0.5 and p['hitB'] >= 1 and p['hitB'] + p['hitD'] >= 3


def dentro(a, b, t=2.0):
    return bool(a and b and a[0] >= b[0] - t and a[1] >= b[1] - t and a[2] <= b[2] + t and a[3] <= b[3] + t)


def cruce(a, b):
    """Área en px² de la intersección de dos rect [l, t, r, b]."""
    if not a or not b:
        return 0.0
    w = min(a[2], b[2]) - max(a[0], b[0]); h = min(a[3], b[3]) - max(a[1], b[1])
    return round(w * h, 1) if w > 0.5 and h > 0.5 else 0.0


def centro(r):
    return ((r[0] + r[2]) / 2, (r[1] + r[3]) / 2)


def oscuridad(p):
    """Qué tan oscuro se ve el botón en un cuadro: luminancia del fondo; con filter brightness(<1) o un ::before/::after con fondo, o sombra inset, cuenta como más oscuro."""
    c = rgb(p['bg'])
    L = luminancia(c) if c else 1.0
    fil = p.get('fil') or 'none'
    if 'brightness(' in fil:
        try:
            L *= float(fil.split('brightness(')[1].split(')')[0])
        except Exception:
            pass
    return L


def analizar(fr, cfg):
    """Lo que se lee de los cuadros del paso del atajo. cfg: title, rest."""
    rest = cfg.get('rest', 0) or 0
    fr = [z for z in fr if z.get('t', -1) >= 0]
    A = {'cuadros': len(fr)}
    paso = [z for z in fr if z.get('title') == cfg['title']]
    A['sale'] = bool(paso)
    if not paso:
        return A
    t0 = paso[0]['t']
    vis0 = next((z['t'] for z in paso if z['cop'] >= 0.99), t0)
    A['t_tarjeta'] = t0; A['t_tarjeta_entera'] = vis0
    P = [dict(z, off=desplaz(z, rest), tt=z['t'] - t0) for z in fr if z['t'] >= t0]
    # 6s.2, «0 – 0,5 s: la fila quieta, mientras aparece la tarjeta»: ningún cuadro con la fila corrida (> 3 px) mientras la tarjeta del atajo
    # no está entera (opacidad < 0,99) o en los primeros 300 ms del paso
    A['quieta_al_aparecer'] = not [z['tt'] for z in P if z.get('title') == cfg['title'] and (z['cop'] < 0.99 or z['tt'] < 300) and z['off'] is not None and z['off'] > 3]
    offs = [z['off'] for z in P if z['off'] is not None]
    A['max_off'] = max(offs) if offs else None
    A['lista_en_el_paso'] = all(z['lista'] and not z['carr'] for z in P if z.get('title') == cfg['title'])
    mov = [z for z in P if z['off'] is not None and z['off'] > 3]
    A['t_empieza'] = mov[0]['tt'] if mov else None
    abierta = [z for z in P if z['off'] is not None and z['off'] >= 100]
    A['t_abierta'] = abierta[0]['tt'] if abierta else None
    A['paid_visible_abierta'] = bool(abierta) and all(paid_visible(z) for z in abierta[:3])
    if abierta:
        # el cuadro de más apertura antes de que el círculo toque «Ya pagué»
        z = max(abierta[:max(1, len(abierta) // 3)], key=lambda q: q['off'])
        A['cuadro_abierta'] = {'tt': z['tt'], 'off': z['off'], 'paid': z['paid']}
    # la vuelta: desde el último cuadro con off >= 95 % del máximo hasta el primero con off < 2 después
    if A['max_off'] and A['max_off'] >= 30:
        M = A['max_off']
        ult_alto = max(i for i, z in enumerate(P) if z['off'] is not None and z['off'] >= 0.95 * M)
        cerr = next((i for i in range(ult_alto, len(P)) if P[i]['off'] is not None and abs(P[i]['off']) < 2), None)
        A['t_vuelve_desde'] = P[ult_alto]['tt']
        A['t_cerrada'] = P[cerr]['tt'] if cerr is not None else None
        if cerr is not None:
            medio = [P[i]['off'] for i in range(ult_alto + 1, cerr) if P[i]['off'] is not None and 0.05 * M < P[i]['off'] < 0.95 * M]
            A['vuelta_cuadros_intermedios'] = len(medio)
            A['vuelta_dura_ms'] = P[cerr]['tt'] - P[ult_alto]['tt']
            saltos = [abs(P[i]['off'] - P[i - 1]['off']) for i in range(ult_alto + 1, cerr + 1) if P[i]['off'] is not None and P[i - 1]['off'] is not None]
            A['vuelta_salto_max'] = max(saltos) if saltos else None
            # «3,7 s: todo queda como estaba»: el primer cuadro, desde que la fila se cerró, sin círculo. Desde ahí no se mueve ni vuelve el círculo.
            q = next((i for i in range(cerr, len(P)) if not P[i]['dots'] and P[i]['off'] is not None and abs(P[i]['off']) < 2), None)
            A['t_todo_como_estaba'] = P[q]['tt'] if q is not None else None
            despues = P[q + 1:] if q is not None else []
            A['se_repite'] = any(z['off'] is not None and z['off'] > 3 for z in despues)
            A['circulo_despues'] = any(z['dots'] for z in despues)
            A['ms_observado_despues'] = (P[-1]['tt'] - P[q]['tt']) if despues else 0
    # el círculo
    con = [z for z in P if z['dots']]
    A['t_circulo'] = con[0]['tt'] if con else None
    if con:
        d0 = con[0]['dots'][0]
        A['circulo_sobre_la_fila_al_salir'] = bool(con[0]['row']) and cruce(d0['r'], con[0]['row']) > 0
        A['circulo_ancho_max'] = max(d['w'] for z in con for d in z['dots'])
        A['circulo'] = {k: d0[k] for k in ('w', 'bg', 'op', 'pe', 'ps', 'cl')}
        sobre = [z for z in con if z['paid'] and paid_visible(z) and any(z['paid']['r'][0] <= centro(d['r'])[0] <= z['paid']['r'][2] and z['paid']['r'][1] <= centro(d['r'])[1] <= z['paid']['r'][3] for d in z['dots'])]
        A['circulo_sobre_paid'] = bool(sobre)
        A['t_circulo_sobre_paid'] = sobre[0]['tt'] if sobre else None
        if sobre:
            ws = [d['w'] for z in sobre for d in z['dots']]
            A['circulo_se_achica'] = min(ws) < 0.95 * A['circulo_ancho_max']
        A['circulo_aria_hidden'] = all(d['ah'] for z in con for d in z['dots'])
    A['fila_aria_hidden_moviendose'] = all(z['ah'] for z in P if z['off'] is not None and z['off'] > 50) if any(z['off'] is not None and z['off'] > 50 for z in P) else None
    # el toque: el botón se oscurece un instante
    pv = [z for z in P if z['paid'] and paid_visible(z)]
    if pv:
        Ls = sorted(oscuridad(z['paid']) for z in pv)
        med = Ls[len(Ls) // 2]
        ps0 = pv[0]['paid']['ps']; sh0 = pv[0]['paid']['sh']
        osc = [z for z in pv if oscuridad(z['paid']) < 0.93 * med or (z['paid']['ps'] != ps0 and any(x and not x.startswith('rgba(0, 0, 0, 0)') for x in z['paid']['ps'].split(';')))
               or (z['paid']['sh'] != sh0 and 'inset' in (z['paid']['sh'] or ''))]
        A['boton_se_oscurece'] = bool(osc)
        A['t_oscurece'] = osc[0]['tt'] if osc else None
    A['hoja_o_confirmacion'] = any(z['hoja'] or z['conf'] for z in P)
    A['pista_vieja'] = any(z['hint'] for z in P)
    # la tarjeta no tapa la fila; la fila en la pantalla; el marco la contiene
    vis = [z for z in P if z.get('card') and z['row'] and z['cop'] > 0.05]
    A['tarjeta_tapa_px2'] = max([cruce(z['card'], z['row']) for z in vis] or [0])
    A['tapa_paid_px2'] = max([cruce(z['card'], z['paid']['r']) for z in vis if z['paid'] and paid_visible(z)] or [0])
    A['fila_en_pantalla'] = all(z['row'][1] >= -0.5 and z['row'][3] <= z['vh'] + 0.5 for z in P if z['row'] and z.get('title') == cfg['title'] and z['cop'] >= 0.99)
    marc = [z for z in P if z.get('hole') and z['row'] and z.get('title') == cfg['title'] and z['cop'] >= 0.99]
    A['marco_con_la_fila'] = bool(marc) and all(dentro(z['row'], z['hole']) for z in marc)
    if marc:
        A['marco'] = marc[-1]['hole']; A['fila'] = marc[-1]['row']
    A['clase_fila_al_final'] = P[-1].get('rowcls')
    return A


# ---------------------------------------------------------------- el corredor
def resultado(R):
    malos = [k for k, v in R.items() if k.startswith('ok_') and not v]
    if 'excepcion' in R:
        malos.append('excepcion')
    errs = [x for k, v in R.items() if k.startswith('errores') for x in (v or [])]
    if errs:
        malos.append('errores de consola')
    return malos


async def correr_casos(casos, quien):
    fallan = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        nueva = hacer_nueva(b)
        for nombre, fn in casos:
            if SOLO and nombre not in SOLO:
                continue
            try:
                R = await fn(nueva)
            except Exception as ex:
                R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:400],
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'v7701' in l][-4:]}
            malos = resultado(R)
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos[:16]) + (f' (y {len(malos) - 16} más)' if len(malos) > 16 else '')
            print(json.dumps({'caso': nombre, 'app': FUENTE, 'letra': os.environ.get('FONTCONFIG_FILE', 'la del contenedor'), **R}, ensure_ascii=False, indent=1))
            sys.stdout.flush()
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': quien, 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, quien + ' falla: ' + ', '.join(fallan)


def solo_este(nombre, fn):
    asyncio.run(correr_casos([(nombre, fn)], nombre))


# ---------------------------------------------------------------- los pasos de la tarjeta
async def revisar_pasos(R, k, pg, L, esperado, lang='es'):
    """L: [tarjeta de cada paso]; esperado: [(«n de m», título)]. El último es el atajo: su texto (6s.3) y «Listo»."""
    R[f'info_{k}_pasos'] = [(c['n'], c['t']) for c in L]
    R[f'ok_{k}_cuantos_y_numeros'] = [c['n'] for c in L] == [e[0] for e in esperado]
    R[f'ok_{k}_titulos'] = [c['t'] for c in L] == [e[1] for e in esperado]
    u = L[-1] if L else None
    R[f'ok_{k}_texto_del_atajo'] = bool(u) and u['t'] == TX[lang]['ct_debts3_t'] and u['b'] == TX[lang]['ct_debts3_b']
    R[f'ok_{k}_el_atajo_es_el_ultimo_y_dice_listo'] = bool(u) and u['t'] == TX[lang]['ct_debts3_t'] and u['next'] == await tx_app(pg, 'tour_done')
    if u and not R[f'ok_{k}_texto_del_atajo']:
        R[f'info_{k}_ultimo'] = u


def de(n, m, lang='es'):
    return f'{n} de {m}' if lang == 'es' else f'{n} of {m}'
