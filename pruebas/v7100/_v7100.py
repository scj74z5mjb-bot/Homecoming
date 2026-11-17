"""_v7100.py · lo que comparten las pruebas de la v7.100 (spec «## 6az»: el recorrido de Progreso y el del PRO). No es una prueba.

Regla 12: la escribió un agente que NO construye la v7.100, desde el texto de 6az (y de lo que 6az cita: 6u.4, 6l G, 6l T5), sin leer el
código nuevo de app/index.html. De la app se usa solo lo que ya existía en la v7.99 para LLEGAR y para LEER:
  · llegar: el estado en localStorage, S, save(), render(), tab, loadDemo('base') (lo que hace «Datos de ejemplo»), las pestañas
    (.tabs [data-tab]), Ajustes (header [data-action=settings]) y su «Ver el recorrido otra vez» ([data-action=tour] sin data-tt),
    «¿Cómo funciona esta pantalla?» (#view [data-action=tour][data-tt=…]), «Repartí lo básico en grupos» / «Cambiar montos…»
    (#view [data-action=bg-split]), los montos de «Cuánto va a cada grupo» (#bgA_<grupo>) y su «Guardar» ([data-action=bg-save]);
  · leer: la tarjeta del recorrido (#tour, #tourN, #tourT, #tourB, #tourNext) y su marco (#tourHole, la caja que dibujan las esquinas y
    rayas: lo iluminado + 9 px), I18N (solo en el caso «textos»), y lo que 6az nombra: #jarHero, #tuLista, #stkCard, #bgCard,
    #bgCard [data-g=…] (contrato de 6u.6), «Deshacer el último pago» (#view [data-action=undo-pay]; desde 6cb ya no está en Progreso y
    6cb.3 saca su paso: se lee solo para comprobar que no está), la tarjeta del ahorro (la sección que
    tiene «Agregué», [data-action=fund][data-k=add]), «Pegar lo del banco» (#view [data-action=pf-paste]).
  · No se lee ninguna marca guardada nueva (6az.5 no dice su nombre): se prueba lo que se ve (sale / no sale).
Los textos esperados se copian aquí del spec (6az.3, 6az.4) y, los que «se quedan», de la v7.99 (origin/proto/v799). Nunca de la app nueva.
v7.111 · spec 6cb.3 (7 nov): ct_prog1_* con el texto nuevo («Tus horas»), del spec. Spec 6cb.4 (7 nov): paso 2 «Tus intereses» (#intCard,
ct_prog_int_*), 5 pasos con datos; sin deudas ni pagos la tarjeta y el paso no salen. obj['int'] es #intCard. Corrección de 6cb.4 (7 nov
04:46:15Z): el cuerpo es ct_prog_int_b si la tarjeta muestra «Con tu plan te ahorrás» (int_saves) y ct_prog_int_b0 si no (con_ahorro()).

Decisiones de Wilmer del 4 nov que cambian 6az: 21:09Z «No» a volver a mostrar los recorridos nuevos a quien vio los viejos (revista.py
prueba que NO salen solos); 21:19Z «Pegar lo del banco» escondido en la beta: solo existe con window.HC_PEGAR===true (abrir(pegar=True)).

El latido (6az.4 paso 2, «como “Ya pagué” en Hoy»): en la v7.99 es un <span class="tour-tap"> con una animación CSS infinita dentro del
botón. La prueba no exige esa clase: busca cualquier elemento fuera de #tour/#tourLayer, con una animación infinita corriendo, cuyo centro
cae dentro de la cajita. El mismo detector encuentra el de «Ya pagué» en Hoy (control).

App: el primer argumento (carpeta o index.html), o APP_DIR=…, o APP=…; sin nada, ../../app desde este archivo.
Reloj fijo: miércoles 28 oct 2026, 10:00 en Costa Rica (solo la fecha; los temporizadores corren de verdad).
"""
import asyncio, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) < 2 and os.environ.get('APP_DIR'):
    sys.argv.append(os.environ['APP_DIR'])
sys.path.insert(0, os.path.join(AQUI, '..', 'lista6l'))
sys.path.insert(0, os.path.join(AQUI, '..', 'v780'))
sys.path.insert(0, os.path.join(AQUI, '..', 'v790'))
from _comun import APP, BASE, FUENTE, KEY_POR_DEFECTO, esperar, vigilar, estado, deuda, pago  # noqa: E402,F401
from _v780 import est_base, grp_de, MAQUETA_A, RELOJ, LETRA  # noqa: E402,F401
from _v790 import ok, resultado, correr, est, CHROME, async_playwright  # noqa: E402,F401

TAMANOS = [(320, 568), (390, 844), (440, 956)]
TEMAS = ['light', 'dark']
IDIOMAS = ['es', 'en']
TOL = 24          # 6az.3: «Entre la tarjeta del paso y el marco hay 24 px o menos»; también lo más que el marco pasa de lo que ilumina
TOPE = 7000       # ms: un recorrido que tiene que salir y no sale en 7 s cuenta como que no salió
CALLA = 4500      # ms: lo que se espera para decir «no salió»
# V7100_INIT=archivo.js[,otro.js]: un guion que se pone antes de cargar cada página. Solo para probar la prueba (la maqueta de
# pruebas/v7100/maqueta/, que hace pasar los casos sobre la v7.99, o un mutante); la prueba de verdad corre sin él.
EXTRA_INIT = [open(x, encoding='utf-8').read() for x in os.environ.get('V7100_INIT', '').split(',') if x]

# ---------------------------------------------------------------- los textos (6az.3, 6az.4; los que se quedan, de la v7.99)
TX = {
    'es': {
        # v7.111 · spec 6cb.3 (Wilmer, 7 nov 01:04:27Z, «Tus horas»): el paso 1 cambia de texto; antes «Tu tarrito» / «Se llena con…»
        'ct_prog1_t': 'Tus horas',
        'ct_prog1_b': 'Las horas que traés de vuelta a casa. Cada logro trae un sticker.',
        # v7.111 · spec 6cb.4 (Wilmer, 7 nov 01:44:23Z, B): paso 2 nuevo, «Tus intereses» en #intCard
        'ct_prog_int_t': 'Tus intereses',
        'ct_prog_int_b': 'Lo que te cobró el banco este año. Tocá para ver cuánto te ahorrás.',
        # 6cb.4, corrección (Wilmer, 7 nov 04:46:15Z): sin «Con tu plan te ahorrás» en la tarjeta, el paso dice ct_prog_int_b0
        'ct_prog_int_b0': 'Lo que te cobró el banco este año. Tocá para ver más.',
        'int_saves': 'Con tu plan te ahorrás',   # 6cb: la fila de la tarjeta «Tus intereses» (solo con ahorro > 0)
        'ct_prog_tl_t': 'Tu lista',
        'ct_prog_tl_b': 'Tus deudas en el orden de tu plan, y cuándo terminás cada una.',
        'ct_prog_fd_t': 'Tu ahorro de emergencia',
        'ct_prog_fd_b': 'Cuando metás o saqués plata del ahorro, anotalo aquí. Las marcas son 1, 2 y 3 meses de lo básico.',
        'ct_prog_fdn_b': 'Cuando metás o saqués plata del ahorro, anotalo aquí.',
        # 6cb.3: ct_prog2_* quedan en el diccionario sin uso (ningún paso los muestra); el paso 4 es siempre ct_prog2b_*
        'ct_prog2_t': 'Si te equivocaste',
        'ct_prog2_b': 'Tocá «Deshacer el último pago». El saldo vuelve a como estaba.',
        'ct_prog2b_t': 'Tu álbum',
        'ct_prog2b_b': 'Tocá para abrir tu álbum y ver cómo se gana cada sticker.',
        'pro_t1_t': 'Tus grupos',
        'pro_t1_b': 'Cada cajita con punto de color es un grupo. El número es lo que te queda hasta tu día de pago.',
        # v8, spec 6v8.29 (c) (Wil 16 nov 23:08:06Z): el recorrido del PRO es un paso, en la fila «Lo básico» de «Tu mes», con esta frase
        'rec_pro_b': 'Tus grupos están en «Lo básico». Tocá para verlos y anotar un gasto.',
        'pro_t2_t': 'Anotá un gasto',
        'pro_t2_b': 'Tocá el grupo y escribí cuánto gastaste. Se resta solo.',
        'pro_t3_t': 'Cambiá los montos',
        'pro_t3_b': 'Acá decidís cuánto va a cada grupo y de qué color.',
        'pro_t4_t': 'Pegá lo del banco',
        'pro_t4_b': 'Cuando pagás con tarjeta, el banco te manda un mensaje o un correo. Copialo, tocá acá y pegalo en el cuadro. La app saca el monto y el comercio.',
        'cuenta': '{n} de {total}',
    },
    'en': {
        'ct_prog1_t': 'Your hours',   # 6cb.3
        'ct_prog1_b': 'The hours you bring back home. Each milestone earns a sticker.',
        'ct_prog_int_t': 'Your interest',   # 6cb.4
        'ct_prog_int_b': 'What the bank charged you this year. Tap to see what you save.',
        'ct_prog_int_b0': 'What the bank charged you this year. Tap to see more.',   # 6cb.4, corrección
        'int_saves': 'Your plan saves you',
        'ct_prog_tl_t': 'Your list',
        'ct_prog_tl_b': "Your debts in your plan's order, and when you finish each one.",
        'ct_prog_fd_t': 'Your emergency savings',
        'ct_prog_fd_b': 'When you add or take money from your savings, record it here. The marks are 1, 2 and 3 months of your essentials.',
        'ct_prog_fdn_b': 'When you add or take money from your savings, record it here.',
        'ct_prog2_t': 'If you made a mistake',
        'ct_prog2_b': 'Tap “Undo the last payment”. The balance goes back to how it was.',
        'ct_prog2b_t': 'Your album',
        'ct_prog2b_b': 'Tap to open your album and see how each sticker is earned.',
        'pro_t1_t': 'Your groups',
        'pro_t1_b': 'Each box with a colored dot is a group. The number is what you have left until payday.',
        'rec_pro_b': 'Your groups are in “Essentials”. Tap to see them and log an expense.',
        'pro_t2_t': 'Log a purchase',
        'pro_t2_b': "Tap the group and type what you spent. It's subtracted for you.",
        'pro_t3_t': 'Change the amounts',
        'pro_t3_b': 'Here you choose how much goes to each group and its color.',
        'pro_t4_t': 'Paste from your bank',
        'pro_t4_b': 'When you pay by card, your bank sends you a text or an email. Copy it, tap here and paste it in the box. The app picks out the amount and the store.',
        'cuenta': '{n} of {total}',
    },
}
NUEVAS = ['ct_prog_tl_t', 'ct_prog_tl_b', 'ct_prog_fd_t', 'ct_prog_fd_b', 'ct_prog_fdn_b',
          'pro_t1_t', 'pro_t1_b', 'pro_t2_t', 'pro_t2_b', 'pro_t3_t', 'pro_t3_b', 'pro_t4_t', 'pro_t4_b', 'rec_pro_b']


def norm(s):
    """Para comparar textos: espacios duros como espacios y el apóstrofo curvo igual al recto (el spec escribe «plan's» y «It's» rectos;
    el diccionario puede traer ’). Nada más se normaliza."""
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ').replace('’', "'")).strip()


def pares(lang, claves):
    """[(título, cuerpo)] esperados para la lista de pares de claves [(t, b)]."""
    return [(norm(TX[lang][a]), norm(TX[lang][b])) for a, b in claves]


def cuenta(lang, n, total):
    return TX[lang]['cuenta'].replace('{n}', str(n)).replace('{total}', str(total))


# ---------------------------------------------------------------- abrir (como _v790.abrir, pero sin cerrar el recorrido y con movimiento a elegir)
async def abrir(b, W=390, H=844, est_=None, tema='light', lang='es', mov='reduce', init=(), reloj=RELOJ, pegar=False):
    """Página nueva: teléfono con tema `tema`, la app con S.theme = tema, idioma, reloj fijo, toques de verdad, service workers bloqueados.
    mov='reduce' (las hojas y el recorrido no se animan: se mide dónde quedan) o 'no-preference' (para ver el latido).
    NO cierra ningún recorrido: lo que sale solo es lo que se prueba.
    pegar=True pone window.HC_PEGAR=true antes de cargar (Wilmer, 4 nov 21:19Z: «Pegar lo del banco» solo existe con esa bandera)."""
    o = dict(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True,
             locale='en-US' if lang == 'en' else 'es-CR', timezone_id='America/Costa_Rica', service_workers='block',
             reduced_motion=mov, color_scheme=tema)
    ctx = await b.new_context(**o)
    ctx.set_default_timeout(10000); ctx.set_default_navigation_timeout(60000)
    for x in ([PEGAR_SI] if pegar else []) + list(init) + list(EXTRA_INIT):
        await ctx.add_init_script(x)
    pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
    await pg.clock.set_fixed_time(reloj)
    if est_ is not None:
        e = dict(est_); e['theme'] = tema; e['lang'] = lang
        await pg.goto(BASE + '/manifest.webmanifest')
        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY_POR_DEFECTO, json.dumps(e, ensure_ascii=False)])
    await pg.goto(BASE + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 500)
    return ctx, pg, errs


async def recargar(pg):
    await pg.reload()
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 500)


async def ir(pg, tb):
    await pg.click(f'.tabs [data-tab={tb}]'); await esperar(pg, 400)


# ---------------------------------------------------------------- estados
TIPS_HOY = {'today': True}                                                   # solo el de Hoy visto: cada pestaña abre su recorrido sola
TIPS_TODOS = {'today': True, 'debts': True, 'money': True, 'progress': True}   # la marca vieja (v7.99): todos vistos


def base_vacia(lang='es'):
    """Sin deudas ni PRO, para cargar encima el ejemplo («Datos de ejemplo» = loadDemo('base'))."""
    return estado([], lang=lang)


async def ejemplo(pg, tips=None, ajuste=''):
    """Carga los datos de ejemplo (loadDemo('base'), lo que hace «Datos de ejemplo»), con el recorrido de Hoy visto, las marcas `tips`
    (por defecto solo Hoy: Progreso abre su recorrido sola, la primera vez) y `ajuste` (JS sobre S: «S.payments=[]», «S.essentials=0»).
    Guarda y recarga la página: así se abre como la abriría la persona."""
    t = json.dumps(tips if tips is not None else TIPS_HOY)
    await pg.evaluate("([t,a])=>{loadDemo('base');S.toured=true;S.tips=JSON.parse(t);delete S.tourStep;(new Function(a))();save(true)}", [t, ajuste])
    await recargar(pg)


# ---------------------------------------------------------------- leer el recorrido
LEER = r"""()=>{const c=document.getElementById('tour'),L=document.getElementById('tourLayer');
  if(!c||c.hidden||getComputedStyle(c).display==='none'||(L&&L.hidden))return null;
  const R=e=>{if(!e)return null;const r=e.getBoundingClientRect();if(r.width<1&&r.height<1)return null;return {l:r.left,t:r.top,r:r.right,b:r.bottom,w:r.width,h:r.height}};
  const q=s=>document.querySelector(s);const h=q('#tourHole');const tx=s=>{const e=q(s);return e?e.textContent.replace(/\s+/g,' ').trim():''};
  const add=q('#view [data-action=fund][data-k=add]'),fc=add?(add.closest('section')||add.closest('.card')):null,fb=add?add.closest('.btnrow')||add.parentElement:null;
  const fe=fc?fc.querySelector('.eyebrow'):null;
  // la tinta de un elemento: sus renglones de texto y sus dibujos y barritas (v8, 6v8.29 regla 3: una fila del medio se ilumina por su tinta)
  const TI=e=>{if(!e)return null;let l=1e9,t=1e9,r=-1e9,b=-1e9,n=0;const m=q=>{if(q.width>1&&q.height>1){l=Math.min(l,q.left);t=Math.min(t,q.top);r=Math.max(r,q.right);b=Math.max(b,q.bottom);n++}};
    const w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);for(let x=w.nextNode();x;x=w.nextNode()){if(!x.nodeValue.trim()||!x.parentElement.checkVisibility())continue;const g=document.createRange();g.selectNodeContents(x);[...g.getClientRects()].forEach(m)}
    e.querySelectorAll('img,svg,canvas,.bar,[class*=riel],[class*=bar]').forEach(x=>{if(x.checkVisibility())m(x.getBoundingClientRect())});return n?{l,t,r,b,w:r-l,h:b-t}:null};
  const hd=q('header'),tb=q('.tabs');
  return {n:tx('#tourN'),t:tx('#tourT'),b:tx('#tourB'),next:tx('#tourNext'),card:R(c),hole:h&&!h.hidden?R(h):null,W:innerWidth,H:innerHeight,
    hdr:hd?hd.getBoundingClientRect().bottom:0,tabs:tb&&getComputedStyle(tb).display!=='none'?tb.getBoundingClientRect().top:innerHeight,
    obj:{jar:R(q('#jarHero')),int:R(q('#intCard')),tl:R(q('#tuLista')),fund:R(fc),fundRot:R(fe),fundBtns:R(fb),undo:R(q('#view [data-action=undo-pay]')),stk:R(q('#stkCard')),
      bg:R(q('#bgCard')),comida:R(q('#bgCard [data-g=comida]')),primera:R(q('#bgCard [data-g]')),edit:R(q('#view [data-action=bg-split]')),ess:R(q('#view #payOrder .row-btn[data-action="ess"]')),essTinta:TI(q('#view #payOrder .row-btn[data-action="ess"]')),
      paste:R(q('#view [data-action=pf-paste]'))}}}"""


async def leer(pg):
    return await pg.evaluate(LEER)


async def con_ahorro(pg, lang):
    """6cb.4 (corrección): ¿la tarjeta «Tus intereses» (#intCard) muestra «Con tu plan te ahorrás»? None si no hay tarjeta."""
    return await pg.evaluate("(t)=>{const c=document.getElementById('intCard');if(!c)return null;"
                             "return c.textContent.replace(/\\s+/g,' ').includes(t)}", TX[lang]['int_saves'])


def _clave(x):
    if not x:
        return None
    r = lambda v: None if v is None else tuple(round(v[k]) for k in 'ltrb')
    return (x['n'], x['t'], r(x['card']), r(x['hole']))


async def quieto(pg, tope=4000):
    """Espera a que el paso abierto quede quieto (dos lecturas iguales, 150 ms aparte). Devuelve la lectura, o None si no hay recorrido."""
    t0 = asyncio.get_event_loop().time(); prev = None
    while True:
        x = await leer(pg)
        if x is not None and prev is not None and _clave(x) == _clave(prev):
            return x
        if x is None and prev is None and asyncio.get_event_loop().time() - t0 > 0.6:
            return None
        if asyncio.get_event_loop().time() - t0 > tope / 1000:
            return x
        prev = x
        await esperar(pg, 150)


async def sale(pg, tope=TOPE):
    """¿Sale un recorrido en `tope` ms? Devuelve su primer paso quieto, o None."""
    t0 = asyncio.get_event_loop().time()
    while asyncio.get_event_loop().time() - t0 < tope / 1000:
        if await leer(pg) is not None:
            await esperar(pg, 250)
            return await quieto(pg)
        await esperar(pg, 150)
    return None


async def no_sale(pg, espera=CALLA):
    """Verdadero si en `espera` ms no se ve ningún recorrido."""
    t0 = asyncio.get_event_loop().time()
    while asyncio.get_event_loop().time() - t0 < espera / 1000:
        if await leer(pg) is not None:
            return False
        await esperar(pg, 200)
    return True


def num(n):
    m = re.search(r'(\d+)\D+(\d+)', n or '')
    return (int(m.group(1)), int(m.group(2))) if m else (None, None)


async def recorrer(pg, primero=None, en_paso=None, tope=8):
    """Recorre el recorrido abierto tocando «Siguiente» hasta «Listo». Devuelve la lista de pasos leídos (quietos).
    en_paso(pg, i, paso): se llama en cada paso antes de tocar «Siguiente» (para medir algo más)."""
    pasos = []
    x = primero or await quieto(pg)
    while x is not None and len(pasos) < tope:
        if en_paso:
            x['extra'] = await en_paso(pg, len(pasos), x)
        pasos.append(x)
        n0 = x['n']
        await pg.click('#tourNext')
        t0 = asyncio.get_event_loop().time(); y = None
        while asyncio.get_event_loop().time() - t0 < 4:
            await esperar(pg, 150)
            y = await leer(pg)
            if y is None or y['n'] != n0:
                break
        if y is None:
            await esperar(pg, 300)
            y = await leer(pg)
            if y is None:
                break
        x = await quieto(pg)
    return pasos


# ---------------------------------------------------------------- medir
def distancia(p):
    """6az.3: hueco entre la tarjeta del paso y el marco (px) y si la tarjeta tapa el marco. (None, motivo) si no hay marco."""
    M, C = p.get('hole'), p.get('card')
    if not M:
        return None, 'sin marco'
    if not C:
        return None, 'sin tarjeta'
    if C['t'] >= M['b'] - 0.5:
        return C['t'] - M['b'], 'debajo'
    if C['b'] <= M['t'] + 0.5:
        return M['t'] - C['b'], 'encima'
    return None, 'la tarjeta tapa el marco'


def dist_ok(p):
    g, _ = distancia(p)
    return g is not None and g <= TOL + 0.5


def ilumina(p, X, Xmax=None):
    """¿El marco del paso `p` ilumina X? X: el rect de lo que se tiene que ver entero; Xmax: lo más grande que puede ser lo iluminado (por
    defecto X). El marco contiene X (±1 px) y no pasa de Xmax en más de 24 px por ningún lado.
    Si X con su marco y la tarjeta NO caben entre el encabezado y las pestañas (con la tarjeta que se ve), se acepta el corte del motor
    (6l G: lo muy alto se corta entre dos filas, encima de la tarjeta): el marco empieza en X, lo cubre de lado a lado y muestra al menos
    min(120, alto de X). Devuelve (bien, modo) con modo 'entero', 'cortado (no cabe)' o el motivo del fallo."""
    M, C = p.get('hole'), p.get('card')
    Xmax = Xmax or X
    if not M:
        return False, 'sin marco'
    if not X:
        return False, 'no está lo que tiene que iluminar'
    lados = (M['l'] <= X['l'] + 1 and M['r'] >= X['r'] - 1 and M['t'] <= X['t'] + 1
             and M['l'] >= Xmax['l'] - TOL and M['r'] <= Xmax['r'] + TOL and M['t'] >= Xmax['t'] - TOL and M['b'] <= Xmax['b'] + TOL)
    if not lados:
        return False, 'el marco no calza con lo que tiene que iluminar'
    if M['b'] >= X['b'] - 1:
        return True, 'entero'
    hueco = p['tabs'] - 10 - (max(0, p['hdr']) + 8)
    cabe = X['h'] + 18 + 10 + (C['h'] if C else 0) <= hueco
    if cabe:
        return False, f'cortado aunque cabe (alto {round(X["h"])} + tarjeta {round(C["h"]) if C else 0} en {round(hueco)})'
    if M['b'] >= X['t'] + min(120, X['h']) - 1:
        return True, 'cortado (no cabe)'
    return False, 'cortado y se ve muy poco'


def region(a, b):
    """El rect de a (arriba, lados) hasta el borde de abajo de b."""
    if not a or not b:
        return None
    return {'l': a['l'], 't': a['t'], 'r': a['r'], 'b': b['b'], 'w': a['w'], 'h': b['b'] - a['t']}


def resumen(pasos):
    """Lo corto de cada paso para info_."""
    out = []
    for p in pasos:
        g, lado = distancia(p)
        out.append({'n': p['n'], 't': p['t'], 'b': p['b'][:70], 'marco': p['hole'] and [round(p['hole'][k]) for k in 'ltrb'],
                    'tarjeta': p['card'] and [round(p['card'][k]) for k in 'ltrb'], 'hueco': None if g is None else round(g, 1), 'lado': lado})
    return out


# ---------------------------------------------------------------- el latido (6az.4 paso 2)
LATE = r"""(sel)=>{const box=document.querySelector(sel);if(!box)return {caja:false,late:[]};const r=box.getBoundingClientRect(),out=[];
  for(const e of document.querySelectorAll('body *')){if(e.closest('#tour,#tourLayer'))continue;
    const q=e.getBoundingClientRect();if(q.width<4||q.height<4)continue;const cx=(q.left+q.right)/2,cy=(q.top+q.bottom)/2;
    if(cx<r.left-2||cx>r.right+2||cy<r.top-2||cy>r.bottom+2)continue;
    const an=(e.getAnimations?e.getAnimations():[]).filter(a=>{let t=null;try{t=a.effect&&a.effect.getComputedTiming()}catch(x){}return a.playState==='running'&&t&&t.iterations===Infinity});
    if(!an.length)continue;const s=getComputedStyle(e);if(s.visibility==='hidden'||s.display==='none'||+s.opacity===0)continue;
    out.push({tag:e.tagName,cls:String(e.className).slice(0,40),dentro:box.contains(e),w:Math.round(q.width),h:Math.round(q.height),anim:an.map(a=>a.animationName||a.id||'?').join(',')})}
  return {caja:true,late:out}}"""


async def late(pg, sel):
    return await pg.evaluate(LATE, sel)


# ---------------------------------------------------------------- el PRO: la primera vez que se guardan los montos
# Wilmer, 4 nov 21:19Z: «Pegar lo del banco» se esconde en la beta; el botón solo existe con window.HC_PEGAR===true puesto antes de cargar.
# Sin la bandera, el recorrido del PRO tiene 3 pasos (pro_t1 a pro_t3, 6az.4: «Si el botón no está, el paso no sale»).
PEGAR_SI = "window.HC_PEGAR=true;"
PEGA = re.compile(r'peg[aá]|paste', re.I)   # un texto que habla de pegar (pro_t4_t / pro_t4_b, «Pegar lo del banco»)


async def guardar_grupos(pg, montos=None):
    """Tu plata › «Repartí lo básico en grupos» (o «Cambiar montos…») › escribe los montos › «Guardar». Deja la página en Tu plata."""
    montos = montos if montos is not None else {k: str(v) for k, v in MAQUETA_A.items()}
    if await pg.evaluate("()=>tab") != 'savings':
        await ir(pg, 'savings')
    await pg.click('#view [data-action=bg-split]'); await esperar(pg, 700)
    for g, v in montos.items():
        await pg.fill('#bgA_' + g, v)
    await pg.click('#sheet [data-action=bg-save]'); await esperar(pg, 300)


def combos(var='V7100_COMBOS', idiomas=IDIOMAS, temas=('light',), tamanos=TAMANOS):
    """Las combinaciones del caso. V7100_COMBOS=390_light_es,320_dark_en corre solo esas (para probar la prueba, no para dar por buena una versión)."""
    elegir = [x for x in os.environ.get(var, '').split(',') if x]
    for W, H in tamanos:
        for tema in temas:
            for lang in idiomas:
                if not elegir or f'{W}_{tema}_{lang}' in elegir:
                    yield W, H, tema, lang


def correr_uno(nombre, fn):
    asyncio.run(correr([(nombre, fn)], 'v7100/' + nombre))
