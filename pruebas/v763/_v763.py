"""_v763.py · lo que comparten las pruebas de la v7.63 («Piel»: plan de Diseño, Fase 1, P7 a P17; spec propuesto 6m). No es una prueba.

Estilo de v762test.py y lista6l/_comun.py: Playwright, reloj fijo, el estado escrito a mano y puesto en localStorage desde una página del mismo
origen que no es la app; las pantallas se abren con clics (data-action) y se leen en el DOM ya dibujado (medidas, colores calculados, textos).
Regla 12: quien escribió esto no leyó cómo se va a construir. De la app solo se usa lo que ya existía en la v7.62 para LLEGAR a cada pantalla
(data-action, claves del diccionario, los ids #view, #sheet y #sheetBody que ya usan las demás pruebas).

Reloj fijo: viernes 2 de octubre de 2026, 10:00 en Costa Rica. Con las tres deudas de EST (vencen el 5, el 15 y el 25), Hoy muestra
«Ya pagué» y «Pagos de este mes» trae tres filas.
"""
import asyncio, json, os, re, sys, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'lista6l'))
from _comun import (APP, BASE, CHROME, FUENTE, KEY_POR_DEFECTO, cerrar_hoja, cerrar_recorrido, deuda, esperar, estado, ir, pago)  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

RELOJ = '2026-10-02T10:00:00-06:00'
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
RESPALDO_ON = 'window.HC_RESPALDO=true;'


def EST(**k):
    """Tres deudas (tarjeta, préstamo, tarjeta), un pago de septiembre, ahorro con una entrada, un gasto del año. Plan hecho, sin recorrido."""
    e = estado([deuda('a', 'Tarjeta BAC', 'card', 300000, 15000, 5, apr=36), deuda('b', 'Préstamo', 'loan', 900000, 40000, 15, apr=20),
                deuda('c', 'Visa', 'card', 150000, 8000, 25, apr=40)],
               [pago('p1', 'a', '2026-09-05', 15000, 5000)],
               fund={'balance': 150000, 'monthly': 20000, 'log': [{'id': 'f1', 'date': '2026-09-10', 'amount': 150000}]},
               yearly=[{'id': 'y1', 'name': 'Marchamo', 'amount': 210000, 'month': 12}])
    e.update(k)
    return e


# ---------------------------------------------------------------- abrir y moverse
async def con_estado(pg, est):
    """Escribe el estado desde una página del mismo origen que no es la app y abre la app (carga nueva)."""
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY_POR_DEFECTO, json.dumps(est)])
    await pg.goto(APP); await esperar(pg, 900)
    await cerrar_recorrido(pg)


async def abierta(pg):
    return await pg.evaluate("()=>{const s=document.getElementById('sheet');return !!s&&s.classList.contains('open')}")


async def tocar(pg, sel):
    """Toca el primer elemento visible que calza con sel. Devuelve True si lo tocó."""
    loc = pg.locator(sel)
    for i in range(await loc.count()):
        x = loc.nth(i)
        if await x.is_visible():
            await x.scroll_into_view_if_needed(); await x.click(); await esperar(pg, 650); return True
    return False


async def a_pestana(pg, tab):
    await cerrar_hoja(pg)
    await ir(pg, tab)


async def abrir_ajustes(pg):
    await cerrar_hoja(pg)
    await pg.click('header [data-action=settings]'); await esperar(pg, 600)


# Las hojas que se abren en estas pruebas: (nombre, pestaña, selector que se toca). Todas existían en la v7.62.
HOJAS = [
    ('pagos_del_mes', 'today', '#view [data-action=month]'),
    ('ya_pague', 'today', '#view [data-action=pay]'),
    ('plata_extra', 'today', '#view [data-action=extra]'),
    ('debes_en_total', 'debts', '#view [data-action=total]'),
    ('una_deuda', 'debts', '#view #dList .row-btn'),   # v7.114 · spec 6bq.5b 1 (M1): «Tus deudas» solo en lista; la fila de una deuda abre su hoja (antes, v7.64 · 6m.4 c: la tarjeta del carrusel, .dcar-card)
    ('y_si', 'debts', '#view [data-action=whatif]'),
    ('pago_al_mes', 'debts', '#view [data-action=budget]'),
    ('lo_basico', 'savings', '#view [data-action=ess]'),
    ('entradas_y_salidas', 'progress', '#view [data-action=fund-log]'),   # v7.82 · spec 6w.7: «Entradas y salidas» está en la tarjeta del ahorro de Progreso
    ('gasto_del_anio', 'savings', ('#view [data-action=yr-list]', '#sheet [data-action=yearly-view]')),   # v7.82 · 6w.7: los gastos del año, detrás de «Ver los {n} gastos del año ›»
    ('el_camino', 'progress', '#view [data-action=way]'),
    ('el_album', 'progress', '#view [data-action=album]'),
]


async def abrir_hoja(pg, nombre):
    for n, tab, sel in HOJAS:
        if n == nombre:
            await a_pestana(pg, tab)
            for i, s in enumerate(sel if isinstance(sel, tuple) else (sel,)):
                if i:
                    await esperar(pg, 500)
                if not await tocar(pg, s):
                    return False
            return await abierta(pg)
    raise KeyError(nombre)


# ---------------------------------------------------------------- lectura (JS)
N_JS = "const n=s=>(s||'').replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();"
VIS_JS = """const vis=e=>{if(!e||e.nodeType!==1)return false;const r=e.getBoundingClientRect();if(r.width<0.5||r.height<0.5)return false;
 let x=e,op=1;while(x&&x.nodeType===1){const c=getComputedStyle(x);if(c.display==='none')return false;op*=+c.opacity;x=x.parentElement}
 return op>0.05&&getComputedStyle(e).visibility!=='hidden'};"""
# La raíz de lo que se ve: la hoja abierta, o la pantalla (#view) si no hay hoja.
RAIZ_JS = "const raiz=()=>{const s=document.getElementById('sheet');return s&&s.classList.contains('open')?s:document.getElementById('view')};"

# Las cajitas (6m.2), buscadas por su forma y no por su clase (la pieza todavía no existe en la v7.62):
# un grupo = un elemento con 2 a 4 hijos visibles que son cajas (fondo o borde, radio de 6 px o más), del mismo ancho (±4 px), sin imágenes ni campos,
# que no se desliza de lado (overflow-x auto o scroll: un carrusel), y cada hijo trae letras y al menos un número, en 90 letras o menos.
# Un grupo que se sale de su caja NO se salta: se encuentra y p16 lo marca (cabe).
CAJITAS_JS = N_JS + VIS_JS + """
const esCaja=k=>{const q=getComputedStyle(k);return (q.backgroundColor!=='rgba(0, 0, 0, 0)'&&q.backgroundColor!=='transparent'||parseFloat(q.borderTopWidth)>0)&&parseFloat(q.borderTopLeftRadius)>=6};
const grupos=(root)=>{const out=[];for(const g of root.querySelectorAll('*')){if(!vis(g))continue;if(g.closest('nav,.tabs,header'))continue;
  const kids=[...g.children].filter(vis);if(kids.length<2||kids.length>4)continue;if(g.querySelector('img,svg,canvas,input,select,textarea,picture'))continue;
  if(/auto|scroll/.test(getComputedStyle(g).overflowX))continue;if(!kids.every(esCaja))continue;
  if(!kids.every(k=>{const t=n(k.textContent);return /\\d/.test(t)&&/[A-Za-zÁÉÍÓÚáéíóúÑñ]/.test(t)&&t.length<=90}))continue;
  const ws=kids.map(k=>k.getBoundingClientRect().width);if(Math.max(...ws)-Math.min(...ws)>4)continue;
  if(out.some(o=>o.contains(g)||g.contains(o)))continue;out.push(g)}return out};
const hojas=(e)=>{const L=[];const w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);let t;while(t=w.nextNode()){if(!n(t.textContent))continue;const p=t.parentElement;if(!vis(p))continue;
  const rg=document.createRange();rg.selectNodeContents(t);const rr=rg.getBoundingClientRect();if(rr.width<0.5)continue;L.push({t:n(t.textContent),el:p,r:rr})}return L};
const flechas=(e)=>{const L=[];const w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);let t;while(t=w.nextNode()){const s=t.textContent,i=s.lastIndexOf('\\u203a');
  if(i<0||s.slice(i+1).trim()!=='')continue;const p=t.parentElement;if(!vis(p))continue;const rg=document.createRange();rg.setStart(t,i);rg.setEnd(t,i+1);
  const r=rg.getBoundingClientRect();if(r.width<0.5)continue;let prev=null;const pre=s.slice(0,i);const j=pre.replace(/\\s+$/,'').length;
  if(j>0){const q=document.createRange();q.setStart(t,j-1);q.setEnd(t,j);prev=q.getBoundingClientRect()}
  L.push({nodo:t,el:p,r,prev:prev?{right:prev.right,top:prev.top,bottom:prev.bottom}:null,solo:pre.trim()===''})}return L};
const cajita=(k)=>{const r=k.getBoundingClientRect();const hs=hojas(k).filter(h=>h.t!=='\\u203a');const fl=flechas(k);
  const boton=k.matches('button,[role=button]')?k:[...k.querySelectorAll('button,[role=button]')].find(b=>{const q=b.getBoundingClientRect();return q.width*q.height>=0.95*r.width*r.height})||null;
  const dentro=boton?[...boton.querySelectorAll('button,a,[role=button],[role=link]')]:[...k.querySelectorAll('button,a,[role=button],[role=link]')];
  const numEls=hs.filter(h=>/\\d/.test(h.t));let num=null;for(const h of numEls){const fs=parseFloat(getComputedStyle(h.el).fontSize);if(!num||fs>num.fs+0.1)num={...h,fs}}
  const rot=hs.length?hs.slice().sort((a,b)=>a.r.top-b.r.top||a.r.left-b.r.left)[0]:null;
  /* v7.70, spec 6q.8 25 B y 70-Q7: en una pareja, el rótulo de 1 renglón ocupa el alto del de 2 (fitPairs le pone min-height); ahí el rótulo es esa caja */
  let gap=null;if(rot&&num&&rot.el!==num.el){const rg=document.createRange();rg.selectNodeContents(rot.el);const eb=rot.el.closest('.eyebrow')||rot.el;const rr=eb.style.minHeight?eb.getBoundingClientRect():rg.getBoundingClientRect();gap=Math.round((num.el.getBoundingClientRect().top-rr.bottom)*10)/10}
  const c=fl.length?fl[fl.length-1].r:null;
  /* v7.64: «a la derecha de su texto» = a la derecha del texto que va en el renglón de la flechita (el rótulo). Un renglón de más abajo (la línea de «menos de un mes de lo básico») puede llegar al borde del
     relleno (16 px), 7 px más allá de la flechita (23 px del borde), sin tocarla: está debajo, no a su lado. Se cuentan los textos que empiezan arriba del borde de abajo de la flecha. */
  const enFila=c?hs.filter(h=>h.r.top<c.bottom):[];const derecha=c&&enFila.length?Math.max(...enFila.map(h=>h.r.right)):null;
  return {texto:n(k.textContent).slice(0,60),rect:[Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)],fondo:getComputedStyle(k).backgroundColor,borde:getComputedStyle(k).borderTopColor,
    es_boton:!!boton,botones_dentro:dentro.length,enlace:hs.some(h=>/^(Ver|See) /.test(h.t)),
    rotulo:rot?rot.t:null,rotulo_visto:rot?n(rot.el.innerText):null,rotulo_el:rot?rot.el:null,numero:num?num.t:null,gap,
    flecha:c?{right:Math.round(c.right*10)/10,top:Math.round(c.top),bottom:Math.round(c.bottom)}:null,
    flecha_arriba:!!(c&&num&&c.bottom<=num.el.getBoundingClientRect().top+1),flecha_a_la_derecha:!!(c&&derecha!==null&&c.right>=derecha-1),
    flechas:fl.length,texto_dentro:hs.every(h=>h.r.left>=r.left-1&&h.r.right<=r.right+1&&h.r.top>=r.top-1&&h.r.bottom<=r.bottom+1)}};
"""


async def cajitas(pg):
    """Los grupos de cajitas que se ven en la raíz (hoja abierta o pantalla): [{items: [...], donde: 'hoja'|'pestana'}]."""
    return await pg.evaluate("()=>{" + CAJITAS_JS + RAIZ_JS + """const R=raiz();const enHoja=R.id==='sheet';
      return grupos(R).map(g=>({donde:enHoja?'hoja':'pestana',en_tarjeta:!enHoja&&(()=>{let x=g.parentElement;while(x&&x!==document.body){if(esCaja(x))return true;x=x.parentElement}return false})(),   /* por su forma, no por su clase: un ancestro con fondo o borde y radio de 6 px o más */
      cabe:g.scrollWidth<=g.clientWidth+1&&g.getBoundingClientRect().right<=innerWidth+0.5&&g.getBoundingClientRect().left>=-0.5,items:[...g.children].filter(vis).map(k=>{const c=cajita(k);delete c.rotulo_el;return c})}))}""")


async def color_token(pg, var):
    """El color calculado de un token CSS (p. ej. '--apricot') con el tema que tiene la página ahora."""
    return await pg.evaluate("""(v)=>{const e=document.createElement('div');e.style.cssText='position:absolute;left:-9999px;top:0;width:4px;height:4px;background-color:var('+v+');color:var('+v+')';
      document.body.appendChild(e);const c=getComputedStyle(e).backgroundColor;e.remove();return c}""", var)


def rgb(c):
    m = re.findall(r'[\d.]+', c or '')
    if len(m) < 3:
        return None
    v = [float(x) for x in m[:4]]
    if len(v) == 3:
        v.append(1.0)
    return v


def luminancia(c):
    def canal(x):
        x = x / 255
        return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4
    r, g, b = c[:3]
    return 0.2126 * canal(r) + 0.7152 * canal(g) + 0.0722 * canal(b)


def contraste(a, b):
    """Contraste WCAG entre dos colores 'rgb(...)' opacos (si uno tiene transparencia, None)."""
    A, B = rgb(a), rgb(b)
    if not A or not B or A[3] < 0.99 or B[3] < 0.99:
        return None
    la, lb = luminancia(A), luminancia(B)
    return round((max(la, lb) + 0.05) / (min(la, lb) + 0.05), 2)


def mismo_color(a, b, tol=2):
    A, B = rgb(a), rgb(b)
    return bool(A and B and all(abs(x - y) <= tol for x, y in zip(A[:3], B[:3])) and abs(A[3] - B[3]) < 0.02)


# ---------------------------------------------------------------- el corredor
def vigilar(pg, errs):
    """Como _comun.vigilar; un 404 de /api/sync no es un error de la app (la bóveda no existe en estas pruebas)."""
    def con(m):
        u = m.location.get('url', '')
        if m.type == 'error' and not u.endswith('/favicon.ico') and not ('/api/sync' in u and 'status of 404' in m.text):
            errs.append('console: ' + m.text + ' ' + u)
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', con)


def hacer_nueva(b):
    async def nueva(W=390, H=844, est=None, locale='es-CR', init=(), tema=None, reloj=RELOJ, **kw):
        o = dict(viewport={'width': W, 'height': H}, locale=locale, service_workers='block', timezone_id='America/Costa_Rica',
                 reduced_motion='reduce')
        if tema:
            o['color_scheme'] = tema
        o.update(kw)
        ctx = await b.new_context(**o)
        ctx.set_default_timeout(10000); ctx.set_default_navigation_timeout(45000)
        for s in init:
            await ctx.add_init_script(s)
        pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
        if reloj:
            await pg.clock.install(time=reloj)
        await pg.goto(APP); await esperar(pg, 600)
        if est is not None:
            await con_estado(pg, est)
        return ctx, pg, errs
    return nueva


def resultado(R):
    malos = [k for k, v in R.items() if k.startswith('ok_') and not v]
    if 'excepcion' in R:
        malos.append('excepcion')
    errs = [x for k, v in R.items() if k.startswith('errores') for x in (v or [])]
    if errs:
        malos.append('errores de consola')
    return malos


async def correr_casos(casos, quien):
    """casos = [(nombre, fn)]. Corre cada uno (o los de SOLO=), imprime un JSON por caso y termina con assert."""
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
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'v763' in l][-4:]}
            malos = resultado(R)
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos[:12]) + (f' (y {len(malos) - 12} más)' if len(malos) > 12 else '')
            print(json.dumps({'caso': nombre, 'app': FUENTE, 'letra': os.environ.get('FONTCONFIG_FILE', 'la del contenedor'), **R}, ensure_ascii=False, indent=1))
            sys.stdout.flush()
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': quien, 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, quien + ' falla: ' + ', '.join(fallan)


def solo_este(nombre, fn):
    asyncio.run(correr_casos([(nombre, fn)], nombre))
