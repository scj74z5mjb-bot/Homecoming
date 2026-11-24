"""_v780.py · lo que comparten las pruebas de la v7.80 (spec 6u: el presupuesto del PRO por cajitas). No es una prueba.

Regla 12: la escribió alguien que NO construye la v7.80, solo desde el texto de 6u (y de lo que 6u nombra de antes: 6q.2 R1/R4/R11/R13/R14,
6q.3 N7, 6o.1 C1/C2/C5, 6t.1), sin ver el código. De la app se usa:
  · el contrato de 6u.6: bgState(), bgSave(), #bgCard, #bgCard [data-g="<id>"], #bgOther, #bgCard .big, #moneyCard .big, #bgMore, BG_ARRIBA;
  · lo que ya existía en la v7.70.4 para LLEGAR y para LEER: S, save(), render(), tab, monthParts() (las cinco partes; `free` sale de ahí, 6u no
    cambia cómo se calcula), freeCash(), paydays() (solo como control), I18N (textos), #payOrder, #mnTot, #mnTop, #mnDay, #untilCard, #sheet, #shade.
Los números esperados salen del modelo de abajo, escrito desde 6u.2 (B0 a B9), nunca de la pantalla.

Reloj fijo: el que pida cada caso (por defecto miércoles 28 oct 2026, 10:00 en Costa Rica).
Lo que 6u no dice y esta prueba no adivina está en LEEME.md, en «El spec no dice».
"""
import asyncio, datetime, json, math, os, random, re, sys, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'lista6l'))
from _comun import APP, BASE, FUENTE, KEY_POR_DEFECTO, deuda, estado, pago, esperar, cerrar_recorrido, limpio, vigilar, toca_afuera  # noqa: E402,F401
from playwright.async_api import async_playwright  # noqa: E402

CHROME = os.environ.get('CHROME') or ('/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') else None)
RELOJ = '2026-10-28T10:00:00-06:00'
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
# V780_INIT=archivo.js: un guion que se pone antes de cargar cada página. Solo para probar la prueba (una maqueta correcta o un mutante);
# la prueba de verdad corre sin él.
EXTRA_INIT = [open(p, encoding='utf-8').read() for p in os.environ.get('V780_INIT', '').split(',') if p]
LETRA = os.environ.get('FONTCONFIG_FILE', 'la del contenedor')
MENOS = '−'
IDS = ['casa', 'comida', 'pasajes', 'familia', 'gustos']
OTROS = 'otros'
# D4 · paleta C, (día, noche)
COLOR_HEX = {'dorado': ('#A77612', '#B17F21'), 'verde': ('#297A4F', '#37875A'), 'celeste': ('#3D93BF', '#2794C6'),
             'rosado': ('#C0688E', '#D06C98'), 'violeta': ('#8867DA', '#7B5FC3')}
COLORES = list(COLOR_HEX)
# D4 los nombra en pares con su grupo: Casa dorado, Comida verde, Pasajes celeste, Familia y salud rosado, Gustitos violeta.
COLOR_DE_FABRICA = dict(zip(IDS, COLORES))
# D1 · nombres de fábrica en español (la tabla de 6u.5 trae g_casa y g_familia; el resto «ya existen»: pf_g_com, pf_g_pas, pf_g_gus)
NOMBRE_CLAVE = {'casa': 'g_casa', 'comida': 'pf_g_com', 'pasajes': 'pf_g_pas', 'familia': 'g_familia', 'gustos': 'pf_g_gus'}
NOMBRE_ES = {'casa': 'Casa', 'comida': 'Comida', 'pasajes': 'Pasajes o gasolina', 'familia': 'Familia y salud', 'gustos': 'Gustitos'}


# ---------------------------------------------------------------- números
def jsround(x):
    return math.floor(x + 0.5)


def din(n, cur='₡'):
    return cur + f'{jsround(n):,}'


def sg(n, cur='₡'):
    """money() con signo como lo escribe 6u: «−{x}» con U+2212 pegado al monto."""
    return (MENOS + din(-n, cur)) if n < 0 else din(n, cur)


TOK = re.compile(MENOS + r'?[₡$][\d,]+')


def tokens(s):
    return TOK.findall(s or '')


def a_num(s):
    m = re.fullmatch(r'(' + MENOS + r'?)[₡$]([\d,]+)', (s or '').strip())
    if not m:
        return None
    v = int(m.group(2).replace(',', ''))
    return -v if m.group(1) else v


def norm(s):
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ')).strip()


def iso(d):
    return d.isoformat()


# ---------------------------------------------------------------- el período (6q.2: L y N de paydays(); 6o.1 C1: días de un pago al siguiente)
def _mk(y, m, P):
    while m < 1:
        m += 12; y -= 1
    while m > 12:
        m -= 12; y += 1
    ult = (datetime.date(y + (m == 12), m % 12 + 1, 1) - datetime.timedelta(days=1)).day
    return datetime.date(y, m, min(P, ult))


def periodo(hoy, payday):
    P = max(1, min(31, int(payday or 1)))
    last = _mk(hoy.year, hoy.month, P)
    if last > hoy:
        last = _mk(hoy.year, hoy.month - 1, P)
    nxt = _mk(last.year, last.month + 1, P)
    return last, nxt, max(1, (nxt - last).days)


# ---------------------------------------------------------------- el modelo (6u.2, B0 a B9)
def grp_valida(grp):
    """B1 · los 5 id una vez cada uno, a entero 0 ≤ a < 10¹², c que existe, n de 0 a 30 caracteres."""
    if not isinstance(grp, list) or len(grp) != 5:
        return False
    if sorted(x.get('id') for x in grp if isinstance(x, dict)) != sorted(IDS):
        return False
    for x in grp:
        if not isinstance(x.get('a'), int) or isinstance(x.get('a'), bool) or not (0 <= x['a'] < 10 ** 12):
            return False
        if x.get('c') not in COLORES:
            return False
        if not isinstance(x.get('n', ''), str) or len(x.get('n', '')) > 30:
            return False
    return sum(x['a'] for x in grp) > 0


def modelo(est, hoy, mp):
    """est: el estado crudo (lo que está en S); hoy: date; mp: monthParts() leído de la app ({inc, ess, debt, fund, yr}).
    Devuelve lo que 6u.2 manda, con la regla de 6ad.2 (v7.87, «anotar gratis»): hay tarjeta con inc > 0 y ess > 0, con el PRO prendido o apagado;
    sin grupos válidos la cuenta es la de B5 a B7 con un solo grupo del tamaño de lo básico."""
    pro = est.get('pro') if isinstance(est.get('pro'), dict) else {}
    # 20 nov (spec 6v8.45 punto 1, sin PRO): la capa 69 prende el PRO para todos, también si el estado lo traía apagado. El modelo lo da por prendido;
    # 'guardado_apagado' dice si el estado lo traía apagado, para que c02 compruebe que esos estados salen como prendidos.
    on = True
    guardado_apagado = pro.get('on') is not True
    inc, ess = mp['inc'], mp['ess']
    free = inc - ess - mp['debt'] - mp['fund'] - mp['yr']
    L, N, dias = periodo(hoy, est.get('payday', 1))
    cur = est.get('cur') or '₡'
    st = 100 if cur == '₡' else 1
    grp = pro.get('grp')
    hay = on and inc > 0 and ess > 0                 # B1b · sin salario o sin lo básico no hay tarjeta (con el PRO prendido)
    card = inc > 0 and ess > 0                       # 6ad.2: «Hay tarjeta cuando inc > 0 y ess > 0, con el PRO prendido o apagado»
    valida = grp_valida(grp)
    ok = bool(hay and valida and sum(x['a'] for x in grp) == ess)   # B0 · 6ad.2: ok = el PRO prendido y grupos válidos, igual que hoy
    m = {'on': on, 'guardado_apagado': guardado_apagado, 'hay': hay, 'card': card, 'ok': ok, 'inc': inc, 'ess': ess, 'free': free, 'L': L, 'N': N, 'dias': dias, 'cur': cur, 'st': st,
         'b0': bool(hay and not ok), 'b1b': bool(on and not hay),
         'singrp': bool(card and not ok)}            # 6ad.2: «en cualquier otro caso con tarjeta» (PRO apagado, o prendido sin grupos válidos)
    gastos = pro.get('g') if isinstance(pro.get('g'), list) else []
    m['gastos'] = gastos
    Li, hi = iso(L), iso(hoy)
    cuenta = [x for x in gastos if Li <= x['d'] <= hi]                        # B4 · L ≤ d ≤ hoy (6ad.2: «El período es el de B4»)
    s = {i: sum(x['a'] for x in cuenta if x['k'] == i) for i in IDS}          # B5
    O = sum(x['a'] for x in cuenta if x['k'] == OTROS)
    Sg = sum(s.values())
    if ok:
        M = sum(x['a'] for x in grp)
        a = {x['id']: x['a'] for x in grp}
        r = {i: a[i] - s[i] for i in IDS}
        X = M - Sg
        G = max(0, Sg - M) + O                                                # B7
        m.update(grp=grp, a=a, s=s, r=r, O=O, Sg=Sg, M=M, X=X, G=G, n_gastos={i: len([x for x in cuenta if x['k'] == i]) for i in IDS},
                 cuenta=cuenta)
    else:
        # 6ad.2 (reemplaza B1d y 6u.6 «con ok falso, G = 0»): M = ess; Sg, O y X = M − Sg siempre; G = máx(0, Sg − M) + O con tarjeta, si no 0
        M = ess
        X = M - Sg
        G = (max(0, Sg - M) + O) if card else 0
        m.update(grp=grp, s=s, O=O, Sg=Sg, M=M, X=X, G=G, cuenta=cuenta)
    # 6ad.2 nota E (Wilmer, 1 nov 11:16:56Z «Arreglalo ok»): G1 = G contado con los gastos de L a mín(hoy, día 15 de este mes) (L después del 15: ventana vacía,
    # G1 = 0); G2 = G − G1. Del 1 al 15, G1 = G y G2 = 0.
    c1 = [x for x in gastos if Li <= x['d'] <= iso(min(hoy, hoy.replace(day=15)))]
    O1 = sum(x['a'] for x in c1 if x['k'] == OTROS)
    Sg1 = sum(x['a'] for x in c1 if x['k'] in IDS)
    m['G1'] = (max(0, Sg1 - m['M']) + O1) if card else 0
    m['G2'] = m['G'] - m['G1']
    m['O1'], m['O2'] = O1, m['O'] - O1
    m['queda'] = free - m['G']                                                  # B7 · «Lo que te queda»
    q = m['queda']
    m['pordia'] = (math.floor(math.floor(q / dias) / st) * st) if (q > 0 and ess > 0) else 0   # B7 con 6o.1 C1, C2, C5
    return m


def quincena(est, hoy, mp, m):
    """B9 + 6q.3 N6/N7 con deudas en cero (dA = dB = 0) y sin pagos: q1 = a1 − (e1 + y1), q2 = a2 − (e2 + y2 + ahorro).
    Con 6ad (v7.87): la quincena es gratis (6ad.1 y 6ad.4, 1 A: no hace falta el PRO prendido) y la cajita de hoy resta el mismo G que
    «Lo que te queda» (6ad.2, decidido 1 nov 00:17:46Z: qh' = qh − G, no Gh; reemplaza la resta de Gh de B9 y la regla de N7)."""
    pro = est.get('pro') if isinstance(est.get('pro'), dict) else {}
    q = pro.get('q') if isinstance(pro.get('q'), dict) else {}
    inc, ess = mp['inc'], mp['ess']
    # 6ad.1: «La quincena es gratis»: ya no se pide pro.on; sí «Por quincena» elegido y 0 < a < inc (N6)
    if not (q.get('on') is True and isinstance(q.get('a'), (int, float)) and 0 < q['a'] < inc and inc > 0):
        return None
    a1 = min(jsround(q['a']), inc); a2 = inc - a1
    e1 = ess // 2; e2 = ess - e1
    y1 = mp['yr'] // 2; y2 = mp['yr'] - y1
    q1 = a1 - (e1 + y1); q2 = a2 - (e2 + y2 + mp['fund'])
    h = 1 if hoy.day <= 15 else 2
    I = datetime.date(hoy.year, hoy.month, 1 if h == 1 else 16)
    # 6ad.2 nota E (Wilmer, 1 nov 11:16:56Z «Arreglalo ok»): cada cajita resta lo suyo, G1 (gastos de L al 15) la primera y G2 (el resto) la segunda; del 1 al
    # 15, G1 = G y G2 = 0, y es lo de siempre. Siguen sumando free − G (00:17:46Z). Gh (G total) y qhp (la cajita de hoy, q1' o q2') se quedan como nombres.
    Gh, G1, G2 = m['G'], m['G1'], m['G2']
    qh = q1 if h == 1 else q2
    q1p, q2p = q1 - G1, q2 - G2
    qhp = q1p if h == 1 else q2p

    def pl(u, v):
        return -u if (u < 0 and v >= -u) else (-v if (v < 0 and u >= -v) else None)
    # N9 con q1' y q2' todos los días (nota E); «Esta quincena no alcanza…» (N10) solo del 1 al 15 y como siempre; desde el 16 no sale
    move = pl(q1p, q2p)
    short = (-qhp) if (h == 1 and move is None and qh >= 0 and qhp < 0 and q2p >= 0) else None  # spec 6an.6: del 1 al 15 también q2' >= 0
    return dict(a1=a1, a2=a2, e1=e1, e2=e2, y1=y1, y2=y2, q1=q1, q2=q2, h=h, I=I, Gh=Gh, G=Gh, G1=G1, G2=G2, O1=m['O1'], O2=m['O2'], O=m['O'], qh=qh, qhp=qhp, q1p=q1p, q2p=q2p,
                move=move, short=short, suma=q1 + q2)


# ---------------------------------------------------------------- estados escritos a mano (con la forma que guarda la app)
def grp_de(montos, nombres=None, colores=None):
    """S.pro.grp (B1) con los montos {id: a}; nombres y colores opcionales; si no, n vacío (nombre de fábrica) y el color de fábrica."""
    return [{'id': i, 'n': (nombres or {}).get(i, ''), 'a': montos.get(i, 0), 'c': (colores or {}).get(i, COLOR_DE_FABRICA[i])} for i in IDS]


def gasto(i, d, a, k, m='', src='mano'):
    return {'id': f'x{i}', 'd': d, 'a': a, 'k': k, 'm': m, 'src': src}


def est_base(grp=None, gastos=(), on=True, q=None, **k):
    """Salario ₡1,150,000, lo básico ₡800,000, sin deudas, ahorro ₡100,000 al mes, día de pago 24 → lo que te queda ₡250,000 (free).
    PRO prendido; si se pasa `grp`, esos grupos. Reloj por defecto: 28 oct (período 24 oct a 24 nov, 31 días)."""
    e = estado([], fund={'balance': 0, 'monthly': 100000}, salary=1150000, essentials=800000, payday=24, name='Ana')
    e['tips'] = {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}
    e['toured'] = True
    p = {'on': on, 'g': list(gastos), 'q': q or {'on': False, 'a': 0}}
    if grp is not None:
        p['grp'] = grp
    e['pro'] = p
    e.update(k)
    return e


# la maqueta de 6u.6: ₡800,000 al mes, quedan ₡279,100 y Gustitos en −₡8,900
MAQUETA_A = {'casa': 300000, 'comida': 250000, 'pasajes': 100000, 'familia': 60000, 'gustos': 90000}
MAQUETA_S = {'casa': 200000, 'comida': 130000, 'pasajes': 40000, 'familia': 52000, 'gustos': 98900}   # Σ = 520,900 → X = 279,100


def gastos_de(spend, d, desde=1):
    """Un gasto por grupo con lo gastado `spend` {id: monto} en la fecha d (str)."""
    return [gasto(desde + j, d, v, i) for j, (i, v) in enumerate(spend.items()) if v > 0]


def hoy_de(reloj):
    return datetime.date.fromisoformat(reloj[:10])


# ---------------------------------------------------------------- abrir páginas
_HTML = {}
# V780_MAQUETA=archivo.js: la app se sirve con ese guion pegado antes de </body>, EN MEMORIA (el index.html del disco no se toca). Solo para
# probar la prueba: una maqueta de la v7.80 escrita aparte (pruebas/v780/maqueta/) y sus mutantes con un error a propósito.
MAQUETA = os.environ.get('V780_MAQUETA')


def _html_con_arriba(valor):
    """El index.html de la carpeta que se prueba (con la maqueta pegada si V780_MAQUETA) y, si valor no es None, con `BG_ARRIBA` puesto en
    true/false (solo cuando la prueba no puede asignarla porque es `const`)."""
    if valor not in _HTML:
        carpeta = os.path.abspath(FUENTE) if not FUENTE.endswith('.html') else os.path.dirname(os.path.abspath(FUENTE))
        txt = open(os.path.join(carpeta, 'index.html'), encoding='utf-8').read()
        if MAQUETA:
            import _textos780 as TT
            tabla = {'es': {**TT.NUEVOS_ES, **TT.CAMBIAN_ES}, 'en': {**TT.NUEVOS_EN, **TT.CAMBIAN_EN}}
            js = ('window.__MUT=%s;window.__TEXTOS=%s;\n' % (json.dumps(os.environ.get('V780_MUT', '')), json.dumps(tabla, ensure_ascii=False))) + '\n'.join(open(p, encoding='utf-8').read() for p in MAQUETA.split(','))
            i = txt.rfind('</body>')
            txt = txt[:i] + '<script>\n' + js + '\n</script>\n' + txt[i:]
        if valor is not None:
            rx = re.compile(r'(\b(?:const|let|var)\s+BG_ARRIBA\s*=\s*)(true|false)')
            txt = rx.sub(lambda mm: mm.group(1) + ('true' if valor else 'false'), txt, count=1)
        _HTML[valor] = txt
    return _HTML[valor]


MODO_ARRIBA = {'modo': None}   # 'asignar' o 'reescribir', lo que se averigua con la primera página


def hacer_nueva(b):
    async def nueva(W=390, H=844, est=None, tema='light', reloj=RELOJ, arriba=None, lang=None):
        """Una página nueva con el estado `est` ya en localStorage, tema (día/noche del teléfono y de la app) y reloj fijos. `arriba`: el valor
        de BG_ARRIBA (None = el que trae la app)."""
        lang = lang or (est or {}).get('lang', 'es')
        o = dict(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True,
                 locale='en-US' if lang == 'en' else 'es-CR', timezone_id='America/Costa_Rica', service_workers='block',
                 reduced_motion='reduce', color_scheme=tema if tema in ('light', 'dark') else 'light')
        ctx = await b.new_context(**o)
        ctx.set_default_timeout(10000); ctx.set_default_navigation_timeout(60000)
        for x in EXTRA_INIT:
            await ctx.add_init_script(x)
        if MAQUETA or (arriba is not None and MODO_ARRIBA['modo'] == 'reescribir'):
            html = _html_con_arriba(arriba if MODO_ARRIBA['modo'] == 'reescribir' else None)
            async def manejar(route):
                await route.fulfill(status=200, content_type='text/html; charset=utf-8', body=html)
            await ctx.route('**/index.html', manejar)
        pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
        await pg.clock.set_fixed_time(reloj)
        if est is not None:
            e = dict(est); e['theme'] = tema if tema in ('light', 'dark') else e.get('theme', 'light')
            await poner(pg, e)
        if arriba is not None:
            r = await fijar_arriba(pg, arriba)
            if r == 'const' and MODO_ARRIBA['modo'] != 'reescribir':
                MODO_ARRIBA['modo'] = 'reescribir'
                await ctx.close()
                return await nueva(W, H, est, tema, reloj, arriba, lang)
            pg._arriba = r
        return ctx, pg, errs
    return nueva


async def poner(pg, est):
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY_POR_DEFECTO, json.dumps(est)])
    await pg.goto(APP)
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 500)
    await cerrar_recorrido(pg)


async def fijar_arriba(pg, valor):
    """BG_ARRIBA es una constante global que la prueba puede cambiar antes de render() (6u.6). Devuelve 'no existe', 'const' (no se puede asignar:
    la prueba reescribe la declaración en el index.html que sirve), 'ok' o 'no cambia'."""
    r = await pg.evaluate("""(v)=>{if(typeof BG_ARRIBA==='undefined')return 'no existe';
      if(BG_ARRIBA===v){return 'ok'}
      try{BG_ARRIBA=v}catch(e){return 'const'}
      return BG_ARRIBA===v?'ok':'no cambia'}""", valor)
    if r == 'ok' and MODO_ARRIBA['modo'] is None:
        MODO_ARRIBA['modo'] = 'asignar'
    return r


async def ir(pg, tab):
    await pg.click(f'.tabs [data-tab={tab}]')
    await esperar(pg, 500)


async def aplicar(pg, est, reloj=None, tab='savings', espera=110):
    """Pone el estado `est` en la página abierta (como si se hubiera cargado), el reloj y dibuja `tab`. No recarga."""
    if reloj:
        await pg.clock.set_fixed_time(reloj)
    await pg.evaluate("""([e,t])=>{try{closeSheet(true)}catch(_){}S=e;save(true);tab=t;render(true)}""", [est, tab])
    await esperar(pg, espera)


# ---------------------------------------------------------------- textos del diccionario
async def diccionario(pg):
    return await pg.evaluate("()=>JSON.parse(JSON.stringify({es:I18N.es,en:I18N.en}))")


def tx(D, lang, k, **v):
    s = D[lang].get(k)
    if s is None:
        return None
    for a, b in v.items():
        s = s.replace('{' + a + '}', str(b))
    return norm(re.sub(r'<[^>]*>', '', s))


# ---------------------------------------------------------------- leer la pantalla de Tu plata
LEER_JS = r"""(arg)=>{
const N=s=>String(s==null?'':s).replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
const R=e=>{const r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]};
const vis=e=>{if(!e)return false;const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'};
const $$=(s,r)=>[...(r||document).querySelectorAll(s)];
const rgbDe=css=>{const d=document.createElement('div');d.style.cssText='position:absolute;width:1px;height:1px;background:'+css;document.body.appendChild(d);const c=getComputedStyle(d).backgroundColor;d.remove();return c};
const out={};
out.oscuro=!document.documentElement.classList.contains('light');
out.cta=rgbDe('var(--cta)');out.text=rgbDe('var(--text)');
out.tokens={};for(const k of ['dorado','verde','celeste','rosado','violeta']){out.tokens[k]={css:getComputedStyle(document.documentElement).getPropertyValue('--g-'+k).trim(),rgb:rgbDe('var(--g-'+k+')')}}
out.ancho=innerWidth;out.scroll=Math.max(document.documentElement.scrollWidth,document.body.scrollWidth);
// barras: un elemento sin texto, de 3 a 24 px de alto y 24 px o más de ancho, con un hijo (el relleno) o <progress>/role=progressbar
const barras=root=>{const o=[];for(const e of $$('*',root)){if(!vis(e))continue;const r=e.getBoundingClientRect();
  if(e.tagName==='PROGRESS'||e.getAttribute('role')==='progressbar'){const mx=+(e.getAttribute('aria-valuemax')||e.max||100),v=+(e.getAttribute('aria-valuenow')||e.value||0);o.push({ratio:mx>0?v/mx:null,color:getComputedStyle(e).accentColor,h:r.height,r:R(e),via:'aria'});continue}
  if(r.height<3||r.height>24||r.width<24)continue;if(N(e.textContent)!=='')continue;const k=[...e.children].filter(c=>c.getBoundingClientRect().height>0||c.style.width);if(!k.length)continue;
  const f=k[0],fr=f.getBoundingClientRect();let ratio=null;const w=f.style.width;if(/%$/.test(w))ratio=parseFloat(w)/100;else if(r.width>0)ratio=Math.min(1,fr.width/r.width);
  o.push({ratio,color:getComputedStyle(f).backgroundColor,track:getComputedStyle(e).backgroundColor,h:r.height,r:R(e),via:'hijo'});}
  return o.filter((b,i,a)=>!a.some((c,j)=>j!==i&&c.r[0]<=b.r[0]+.5&&c.r[1]<=b.r[1]+.5&&c.r[2]>=b.r[2]-.5&&c.r[3]>=b.r[3]-.5&&(c.r[2]-c.r[0])>(b.r[2]-b.r[0])+.5&&(c.r[3]-c.r[1])<=(b.r[3]-b.r[1])+.5))};
const barrasC=(root,sel)=>$$(sel,root).filter(vis).map(b=>{const i=b.querySelector(':scope > i'),rb=b.getBoundingClientRect(),ri=i?i.getBoundingClientRect():null;const qi=i?getComputedStyle(i):null,img=qi?qi.backgroundImage:'none',mm=img&&img!=='none'?img.match(/rgba?\([^)]*\)/):null;return {ratio:i&&rb.width>0?Math.min(1,ri.width/rb.width):null,color:qi?(mm?mm[0]:qi.backgroundColor):null,rayada:!!(img&&img!=='none'&&/gradient/.test(img)),img:img||'none',bb:[getComputedStyle(b).borderTopWidth,getComputedStyle(b).borderTopColor,getComputedStyle(b).borderTopStyle],bi:qi?[qi.borderTopWidth,qi.borderTopColor,qi.borderTopStyle]:null,sb:getComputedStyle(b).boxShadow,si:qi?qi.boxShadow:'',ob:[getComputedStyle(b).outlineWidth,getComputedStyle(b).outlineColor,getComputedStyle(b).outlineStyle],oi:qi?[qi.outlineWidth,qi.outlineColor,qi.outlineStyle]:null,h:rb.height,r:R(b),via:'contrato'}});
// fuera: elementos de la caja cuyo rectángulo se sale de ella, o con texto cortado (scrollWidth mayor que el ancho)
const fuera=root=>{const rr=root.getBoundingClientRect(),o=[];for(const e of $$('*',root)){if(!vis(e))continue;const r=e.getBoundingClientRect();
  if(r.left<rr.left-.5||r.right>rr.right+.5||r.top<rr.top-.5||r.bottom>rr.bottom+.5)o.push('sale:'+e.tagName+'.'+(e.className||'')+':'+N(e.textContent).slice(0,24));
  const q=getComputedStyle(e);if(N(e.textContent)!==''&&e.scrollWidth>e.clientWidth+1&&(q.overflow!=='visible'||q.overflowX!=='visible'||q.textOverflow==='ellipsis'))o.push('corta:'+e.tagName+':'+N(e.textContent).slice(0,24))}
  return o};
// el estado de bgState()
try{out.bgState=typeof bgState==='function'?bgState():'no existe'}catch(e){out.bgState={error:String(e)}}
out.tiene={bgState:typeof bgState==='function',bgSave:typeof bgSave==='function',BG_ARRIBA:typeof BG_ARRIBA!=='undefined'?BG_ARRIBA:null};
// Lo que te queda
const mc=document.getElementById('moneyCard');
out.queda=mc?{big:N((mc.querySelector('.big')||{}).textContent),eb:N((mc.querySelector('.eyebrow')||{}).textContent),r:R(mc),corto:!!document.getElementById('mnShortTip')}:null;
// Por día
const dEb=arg.dayEb;let pd=document.getElementById('mnDay');
if(!pd){const m=$$('#mnTop .cajita').find(c=>N((c.querySelector('.eyebrow')||{}).textContent)===dEb);pd=m||null}
out.pordia=pd?{num:N((pd.querySelector('.num')||{}).textContent),texto:N(pd.textContent)}:null;
const sem=$$('#view .cajita .eyebrow').map(e=>N(e.textContent));out.eyebrows=sem;
out.mnWeek=!!document.getElementById('mnWeek');
out.dias=document.getElementById('mnDays')?N(document.getElementById('mnDays').textContent):null;
// la tarjeta
const bc=document.getElementById('bgCard');
// v8, fila 35 (spec 6v8.1, 16 nov; K110): #bgCard sale de la pantalla (.tp-fuera) salvo en el recorrido del PRO, donde se ve como en la v7.114, y la hoja
// «Lo básico» (window.__tuPlata.hojaBasico) copia sus cajitas. Se lee como se ve en el recorrido (sin .tp-fuera) y, más abajo, se exige que la hoja
// que abre la persona desde «Tu mes» diga lo mismo (out.copia). Se vuelve a esconder antes de leer la página.
const v8f=!!bc&&bc.classList.contains('tp-fuera'),pegar=bc&&bc.nextElementSibling&&bc.nextElementSibling.classList.contains('pf-paste')?bc.nextElementSibling:null,pegarF=!!pegar&&pegar.classList.contains('tp-fuera');
if(v8f){bc.classList.remove('tp-fuera');if(pegarF)pegar.classList.remove('tp-fuera')}
out.v8fuera=v8f;
if(bc){const cs=$$('[data-g]',bc);
  const cajas=cs.map(c=>{const bs=barrasC(c,'.bg-b'),b=[...c.querySelectorAll('*')].filter(e=>vis(e)&&+getComputedStyle(e).fontWeight>=600&&N(e.textContent)!=='').map(e=>N(e.textContent));
    const fondos=[...new Set([getComputedStyle(c).backgroundColor,...$$('*',c).map(e=>getComputedStyle(e).backgroundColor)])];
    const puntos=$$('*',c).filter(e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>=5&&r.width<=24&&Math.abs(r.width-r.height)<1.5&&parseFloat(q.borderTopLeftRadius)>=r.width/2-1&&N(e.textContent)===''&&q.backgroundColor!=='rgba(0, 0, 0, 0)'}).map(e=>getComputedStyle(e).backgroundColor);
    return {g:c.getAttribute('data-g'),texto:N(c.innerText),html_b:c.querySelectorAll('b,i,img,script,svg image').length,r:R(c),barras:bs,negritas:b,fondos,puntos,fuera:fuera(c),tag:c.tagName,
      escapado:c.innerHTML.indexOf('<img')<0&&c.innerHTML.indexOf('<script')<0}});
  const dentro=e=>cs.some(c=>c.contains(e))||(document.getElementById('bgOther')&&document.getElementById('bgOther').contains(e));
  const bg=barrasC(bc,'.bg-big');
  const grande=bc.querySelector('.big');
  out.card={texto:N(bc.innerText),big:grande?N(grande.textContent):null,bigNeg:grande?getComputedStyle(grande).color:null,cajas,barras_grande:bg,r:R(bc),
    sexta:$$('*',bc).filter(e=>!dentro(e)&&N(e.innerText||'')!==''&&/\S/.test(e.innerText||'')).length,fuera:fuera(bc),botones:$$('button,[role=button],[data-action]',bc).map(b=>({texto:N(b.textContent),g:b.getAttribute('data-g'),a:b.getAttribute('data-action'),r:R(b)}))};
  const ot=document.getElementById('bgOther');out.otros=ot?{texto:N(ot.innerText),r:R(ot),tag:ot.tagName,dentro:bc.contains(ot)}:null;
}else{out.card=null;const ot=document.getElementById('bgOther');out.otros=ot?{texto:N(ot.innerText),r:R(ot),tag:ot.tagName,dentro:false}:null}
// Tu mes
const po=document.getElementById('payOrder');
if(po){const tot=document.getElementById('mnTot'),bm=document.getElementById('bgMore');
  const filas=[...new Set([...$$('.row-btn',po),...(bm?[bm]:[])])].map(b=>{const nm=b.querySelector('.name'),a=b.querySelector('.amt');return {nombre:N((nm||b).childNodes?[...(nm||b).childNodes].filter(c=>c.nodeType===3||c.tagName!=='SMALL').map(c=>c.textContent).join(''):''),texto:N(b.textContent),monto:N((a||{}).textContent),id:b.id||''}});
  const hint=$$('*',po).find(e=>e.children.length===0&&N(e.textContent)===arg.hint);
  out.mes={filas,tot:tot?{nombre:N((tot.querySelector('.name')||{}).textContent),monto:N((tot.querySelector('.amt')||{}).textContent)}:null,
    bgMore:bm?{texto:N(bm.textContent),monto:N((bm.querySelector('.amt')||{}).textContent),antes_del_total:!!tot&&tot.previousElementSibling===bm,tag:bm.tagName}:null,
    barras:$$('.pfbar,.bar',po).length,tline:!!document.getElementById('pfTLine'),hint:hint?{ok:true,despues_del_total:!!tot&&(tot.nextElementSibling===hint||(tot.nextElementSibling&&tot.nextElementSibling.contains(hint)))}:null,
    mover:!!po.querySelector('.mv-row'),gastaste:$$('*',po).some(e=>e.children.length===0&&/^(Gastaste|You spent) /.test(N(e.textContent)))};
}else out.mes=null;
// quincena · v7.95 · spec 6an: afuera queda una sola cajita (#pfQNow, la de hoy); las dos quincenas y la frase viven en la hoja (shQuin), que se abre y se lee al final de esta lectura
const qNow=document.getElementById('pfQNow');out.quin=null;
// posiciones
const pos=id=>{const e=document.getElementById(id);return e?R(e):null};
out.pos={mnTop:pos('mnTop'),moneyCard:pos('moneyCard'),bgCard:pos('bgCard'),payOrder:pos('payOrder'),bgOther:pos('bgOther')};
// v8, «corredor» (v8/css/01-corredor.css, spec 6v8.1): «Lo que te queda» (#moneyCard) va en la franja de arriba de la pestaña, encima de todo bloque
out.franja=!!(mc&&mc.closest('.cr-franja'));
// v8, fila 35: lo que la persona ve de las cajitas. Con la tarjeta todavía a la vista se mide cada cajita; después se esconde, se toca «Lo básico» de
// «Tu mes» (el toque de la capa 52 abre hojaBasico) y se compara cada fila con su cajita: nombre, monto, la barrita (ancho, rayada o no) y «de ₡a» salvo
// cuando es igual al monto (la fila 35 no lo repite), y la fila de «Otros». El color de la barrita de la hoja lo mira comparar() contra D4 de noche:
// la hoja es oscura de día y de noche y lleva los tokens de noche (v8/css/12-hoja-oscura-tokens-de-noche.css).
const barInfo=e=>{const b=e&&e.querySelector('.bg-b'),i=b&&b.querySelector(':scope > i');if(!b||!i)return null;const rb=b.getBoundingClientRect(),ri=i.getBoundingClientRect(),qi=getComputedStyle(i),img=qi.backgroundImage||'none',mm=img!=='none'?img.match(/rgba?\([^)]*\)/):null;
  return {ratio:rb.width>0?Math.round(ri.width/rb.width*1000)/1000:null,forma:img.replace(/rgba?\([^)]*\)/g,'C'),color:mm?mm[0]:qi.backgroundColor,over:b.classList.contains('over'),vis:vis(b)}};
const cajasPre=v8f?$$('.bg-caj > button.cajita',bc).map(c=>({id:c.id,g:c.getAttribute('data-g'),nm:N((c.querySelector('.eyebrow')||{}).textContent),am:N((c.querySelector('.num')||{}).textContent),sub:N((c.querySelector('.sub')||{}).textContent),bar:barInfo(c)})):[];
const otPre=v8f&&document.getElementById('bgOther')?N(document.getElementById('bgOther').textContent):null;
if(v8f){bc.classList.add('tp-fuera');if(pegarF)pegar.classList.add('tp-fuera')}
out.copia=null;
let bsOk=false;try{bsOk=!!bgState().ok}catch(_){}
if(v8f&&bsOk&&!sheetOpen()){const dif=[],colores=[];const po2=document.getElementById('payOrder');
  const fb=po2&&po2.querySelector(':scope > button.row-btn[data-action="ess"],:scope > button.row-btn[data-action="bg-go"]');
  if(!fb)dif.push('«Tu mes» no tiene la fila «Lo básico»');else fb.click();
  const sb=document.getElementById('sheetBody'),abierta=sheetOpen()&&!!sb;
  if(fb&&!abierta)dif.push('tocar «Lo básico» no abrió ninguna hoja');
  let nf_=0;
  if(abierta){const filas=$$('.tp-rows > .row-btn',sb);nf_=filas.length;
    if(!cajasPre.length)dif.push('la tarjeta no tiene cajitas');
    for(const c of cajasPre){const f=filas.find(x=>x.getAttribute('data-tp-src')==='#'+c.id),g=c.g||c.id;
      if(!f){dif.push(g+': no está en la hoja');continue}
      if(!vis(f))dif.push(g+': la fila no se ve');
      const nf=N((f.querySelector('.tp-gn')||{}).textContent);if(c.nm!==nf)dif.push(g+': nombre '+JSON.stringify(nf)+' y la cajita '+JSON.stringify(c.nm));
      const af=N((f.querySelector('.amt')||{}).textContent);if(c.am!==af)dif.push(g+': monto '+JSON.stringify(af)+' y la cajita '+JSON.stringify(c.am));
      if(c.g){const bf=barInfo(f);
        if(!!c.bar!==!!bf)dif.push(g+': barrita en la cajita '+!!c.bar+' y en la hoja '+!!bf);
        else if(c.bar){if(!bf.vis)dif.push(g+': la barrita de la hoja no se ve');
          if(c.bar.ratio==null||bf.ratio==null||Math.abs(c.bar.ratio-bf.ratio)>0.013)dif.push(g+': barrita '+bf.ratio+' y la cajita '+c.bar.ratio);
          if(c.bar.forma!==bf.forma||c.bar.over!==bf.over)dif.push(g+': la barrita de la hoja no tiene la forma de la cajita ('+bf.forma.slice(0,60)+' y '+c.bar.forma.slice(0,60)+')');
          if(bf.ratio>0)colores.push({g:c.g,color:bf.color})}
        const sf=N((f.querySelector('small')||{}).textContent);
        const st=(bgState().grp||[]).find(x=>x.id===c.g),igual=!!st&&st.a>0&&money(st.r)===money(st.a);
        if(sf!==(igual?'':c.sub))dif.push(g+': debajo dice '+JSON.stringify(sf)+' y la cajita '+JSON.stringify(c.sub)+(igual?' (igual al monto: no se repite)':''))}}
    const of=filas.find(x=>x.getAttribute('data-tp-src')==='#bgOther');
    if((otPre!=null)!==!!of)dif.push('«Otros»: en la tarjeta '+(otPre!=null)+' y en la hoja '+!!of);else if(of&&otPre!==N(of.textContent))dif.push('«Otros» dice '+JSON.stringify(N(of.textContent))+' y en la tarjeta '+JSON.stringify(otPre));
    try{closeSheet(true)}catch(_){}}
  out.copia={filas:nf_,dif,colores}}
out.pagina=N((document.getElementById('view')||{}).innerText);
out.filaPro=$$('#view [data-action]').map(b=>N(b.textContent)).filter(t=>/Presupuesto PRO|PRO budget/.test(t));
// v7.95 · spec 6an: las dos cajas de la hoja (los mismos números de antes: q1' y q2') y la frase; q.ahora es la cajita nueva de afuera; q.fraseFuera: ya no hay frase debajo de la cajita
if(qNow){const abrio=!sheetOpen();if(abrio)shQuin();
  const cj=k=>{const b=document.getElementById('pfQB'+k);if(!b)return null;const st=[...b.querySelectorAll('.runway strong')];return {num:N((st[st.length-1]||{}).textContent),t:N(b.textContent)}};
  const c1=cj(1),c2=cj(2),ph=document.querySelector('#sheetBody p.body'),g=s=>{const e=qNow.querySelector(s);return e?N(e.textContent):null};
  out.quin=c1&&c2?{q1:c1.num,q2:c2.num,t1:c1.t,t2:c2.t,fraseTexto:ph?N(ph.textContent):null,fraseFuera:!!document.getElementById('pfQPh'),ahora:{eb:g('.eyebrow'),num:g('.num'),sub:g('.sub')}}:null;
  if(abrio)closeSheet(true);}
return out}"""

HOY_JS = r"""()=>{const N=s=>String(s==null?'':s).replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const u=document.getElementById('untilCard');return u?{num:N((u.querySelector('.num')||{}).textContent),texto:N(u.textContent)}:null}"""


async def leer(pg, D, lang):
    return await pg.evaluate(LEER_JS, {'dayEb': tx(D, lang, 'day_eb'), 'hint': tx(D, lang, 'mn_o_hint')})


async def leer_hoy(pg):
    await pg.evaluate("()=>{tab='today';render(true)}")
    await esperar(pg, 90)
    r = await pg.evaluate(HOY_JS)
    await pg.evaluate("()=>{tab='savings';render(true)}")
    await esperar(pg, 90)
    return r


async def partes(pg):
    """monthParts() de la app: las cinco partes (6u no cambia cómo se calculan) y freeCash() para el control."""
    return await pg.evaluate("()=>{const p=monthParts();return {inc:p.inc,ess:p.ess,debt:p.debt,fund:p.fund,yr:p.yr,free:freeCash(),dias:paydays().days,last:localISO(paydays().last)}}")


# ---------------------------------------------------------------- comparar la pantalla con el modelo
class Dif:
    """Junta las diferencias por aspecto: {aspecto: [texto...]}."""
    def __init__(self):
        self.d = {}

    def mal(self, aspecto, msg):
        self.d.setdefault(aspecto, []).append(msg)

    def verifica(self, aspecto, cond, msg):
        if not cond:
            self.mal(aspecto, msg() if callable(msg) else msg)


def _rgb_de_hex(h):
    h = h.lstrip('#')
    return 'rgb(%d, %d, %d)' % (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def hay(frase, texto):
    """La frase está en el texto sin importar mayúsculas (las etiquetas chicas se dibujan en mayúscula: innerText la respeta)."""
    return (frase or '').casefold() in (texto or '').casefold()


def comparar(dif, m, rd, D, lang, hoy_rd=None, con_barras=True, etiqueta=''):
    """Compara lo leído (rd = leer()) y lo de Hoy (hoy_rd) con el modelo m, según 6u.2 y 6u.4. Anota en `dif`."""
    cur = m['cur']
    T = lambda k, **v: tx(D, lang, k, **v)   # noqa: E731
    e = etiqueta
    # ---- bgState()
    bs = rd['bgState']
    if not isinstance(bs, dict) or 'error' in (bs or {}):
        dif.mal('bgState', f'{e}bgState() devolvió {bs!r}')
    else:
        dif.verifica('bgState', bs.get('ok') is m['ok'], lambda: f"{e}ok {bs.get('ok')!r} ≠ {m['ok']}")
        dif.verifica('bgState', bs.get('G') == m['G'], lambda: f"{e}G {bs.get('G')} ≠ {m['G']}")
        # 6ad.2 «Lo que devuelve bgState()»: on = el PRO prendido; card (nuevo) = inc > 0 y ess > 0
        dif.verifica('bgState', bs.get('on') is m['on'], lambda: f"{e}on {bs.get('on')!r} ≠ {m['on']} (6ad.2)")
        dif.verifica('bgState', bs.get('card') is m['card'], lambda: f"{e}card {bs.get('card')!r} ≠ {m['card']} (6ad.2)")
        # 6ad.2: «M = Σ a_i con ok, si no ess; Sg, O y X = M − Sg siempre» (antes solo con ok)
        for k_s, k_m in (('M', 'M'), ('X', 'X'), ('Sg', 'Sg'), ('O', 'O')):
            dif.verifica('bgState', bs.get(k_s) == m[k_m], lambda k_s=k_s, k_m=k_m: f"{e}{k_s} {bs.get(k_s)} ≠ {m[k_m]}")
        if m['ok']:
            gr = bs.get('grp') or []
            dif.verifica('bgState', [x.get('id') for x in gr] == IDS, lambda: f"{e}grp ids {[x.get('id') for x in gr]}")
            for x in gr:
                i = x.get('id')
                if i not in m['a']:
                    continue
                dif.verifica('bgState', x.get('a') == m['a'][i] and x.get('s') == m['s'][i] and x.get('r') == m['r'][i],
                             lambda x=x, i=i: f"{e}{i}: a={x.get('a')} s={x.get('s')} r={x.get('r')} ≠ {m['a'][i]}/{m['s'][i]}/{m['r'][i]}")
                st = next((y for y in m['grp'] if y['id'] == i), {})
                dif.verifica('bgState', x.get('c') == st.get('c'), lambda x=x, st=st: f"{e}color {x.get('c')} ≠ {st.get('c')}")
                guardado = st.get('n', ''); efectivo = guardado or T(NOMBRE_CLAVE[i])
                dif.verifica('bgState', x.get('n') in (guardado, efectivo), lambda x=x, guardado=guardado, efectivo=efectivo: f"{e}nombre {x.get('n')!r} no es {guardado!r} ni {efectivo!r}")
    # ---- Lo que te queda (Tu plata)
    q = m['queda']
    if m['inc'] > 0 and m['ess'] > 0:
        mq = rd['queda']
        if not mq:
            dif.mal('queda', f'{e}no hay #moneyCard')
        else:
            dif.verifica('queda', mq['big'] == din(abs(q), cur), lambda: f"{e}#moneyCard .big {mq['big']!r} ≠ {din(abs(q), cur)} (free {m['free']}, G {m['G']})")
            dif.verifica('queda', mq['eb'] == T('mn_left_eb' if q >= 0 else 'mn_short'), lambda: f"{e}rótulo {mq['eb']!r} con queda {q}")
            # lo que sigue mirando el plan: el consejo corto solo con free < 0
            dif.verifica('queda', mq['corto'] == (m['free'] < 0), lambda: f"{e}consejo r_short_b {mq['corto']} con free {m['free']}")
    # ---- Por día
    pdm = rd['pordia']
    if m['ess'] > 0 and m['inc'] > 0:
        if m['pordia'] > 0:
            dif.verifica('pordia', pdm is not None and pdm['num'] == din(m['pordia'], cur),
                         lambda: f"{e}Por día {pdm and pdm['num']!r} ≠ {din(m['pordia'], cur)} (queda {q}, {m['dias']} días)")
        else:
            dif.verifica('pordia', pdm is None, lambda: f"{e}Por día sale ({pdm and pdm['num']!r}) con queda {q}")
    dif.verifica('pordia', not rd['mnWeek'], f'{e}sigue la cajita «Por semana» (#mnWeek)')
    # ---- Hoy
    if hoy_rd is not None and m['ess'] > 0:
        if q >= 0:
            dif.verifica('hoy', hoy_rd['num'] == din(q, cur), lambda: f"{e}Hoy {hoy_rd['num']!r} ≠ {din(q, cur)}")
        else:
            dif.verifica('hoy', hoy_rd['num'] == T('r_h_short', amount=din(-q, cur)), lambda: f"{e}Hoy {hoy_rd['num']!r} ≠ «No alcanza por {din(-q, cur)}»")
    # ---- Tu mes
    mes = rd['mes']
    if mes and m['ess'] > 0:
        # sin barras, sin «Gastaste {G}»
        dif.verifica('tumes', mes['barras'] == 0, lambda: f"{e}Tu mes dibuja {mes['barras']} barras (salen con 1A)")
        dif.verifica('tumes', not mes['tline'] and not mes['gastaste'], f'{e}Tu mes dice «Gastaste…» (70-Q1: sale)')
        tot = mes['tot']
        # 80-Q1 (v7.80.1, 4A, Wilmer 29 oct 08:14:42Z): con free − G ≥ 0 «Lo que te queda {free − G}»; con free − G < 0 «No alcanza por {G − free}»,
        # también cuando free ≥ 0 (antes decía «Lo que te queda −₡x»). Nunca sale un monto con «−» en el total.
        esp_tot = din(-q, cur) if q < 0 else din(q, cur)
        esp_rot = 'mn_short' if q < 0 else 'mn_left_eb'
        dif.verifica('tumes', tot is not None and tot['monto'] == esp_tot, lambda: f"{e}total de Tu mes {tot and tot['monto']!r} ≠ {esp_tot} (80-Q1, 4A)")
        dif.verifica('tumes', tot and tot['nombre'] == T(esp_rot), lambda: f"{e}rótulo del total {tot and tot['nombre']!r} ≠ {T(esp_rot)!r} con free {m['free']} y free − G {q} (80-Q1, 4A)")
        # la fila #bgMore: solo con G > 0
        if m['G'] > 0:
            bm = mes['bgMore']
            dif.verifica('tumes', bm is not None, f"{e}falta #bgMore con G {m['G']}")
            if bm:
                bmm = bm['monto'] or (tokens(bm['texto'])[-1] if tokens(bm['texto']) else '')
                dif.verifica('tumes', bmm == sg(-m['G'], cur), lambda: f"{e}#bgMore monto {bmm!r} ≠ {sg(-m['G'], cur)}")
                exceso = m['G'] - m['O']
                clave = 'bg_more_row' if (m['O'] > 0 and exceso > 0) else ('bg_other' if m['O'] > 0 else 'bg_over_row')
                nombre_fila = re.split(MENOS + r'?[₡$]', norm(bm['texto']))[0].strip()
                dif.verifica('tumes', T(clave) is not None and nombre_fila == T(clave),
                             lambda clave=clave, nombre_fila=nombre_fila: f"{e}#bgMore se llama {nombre_fila!r} y no «{T(clave)}» (3B: O {m['O']}, exceso {m['G'] - m['O']})")
                dif.verifica('tumes', bm['antes_del_total'], f'{e}#bgMore no está justo encima del total')
        else:
            dif.verifica('tumes', mes['bgMore'] is None, lambda: f"{e}#bgMore sale con G = 0")
        # la cuenta cuadra a la vista: Te llega al mes − las filas = el total (con signo)
        suma = 0; n = 0
        for f in mes['filas']:
            mt = f['monto'] or (tokens(f['texto'])[-1] if f.get('id') == 'bgMore' and tokens(f['texto']) else '')
            v = a_num((tokens(mt) or [''])[0]) if mt else None
            if v is not None:
                suma += v; n += 1
        dif.verifica('tumes', suma == q, lambda: f"{e}las filas suman {suma} y lo que te queda es {q}")
        # la frase del ✓ justo debajo del total (70-Q1)
        hn = mes['hint']
        # 6ad.3: «La frase del ✓ debajo del total de «Tu mes» (mn_o_hint, 70-Q1) … depende de que haya tarjeta, no del PRO»
        if m['card']:
            dif.verifica('tumes', hn is not None and hn['despues_del_total'], f'{e}la frase del ✓ no está justo debajo del total de Tu mes')
        # «Qué podés mover» y el rótulo del total siguen mirando el plan (free < 0)
        dif.verifica('tumes', mes['mover'] == (m['free'] < 0), lambda: f"{e}«Qué podés mover» {mes['mover']} con free {m['free']}")
        if m['free'] < 0:
            dif.verifica('tumes', tot and tot['nombre'] == T('mn_short'), lambda: f"{e}rótulo del total {tot and tot['nombre']!r} con free {m['free']}")
    # ---- la tarjeta
    card = rd['card']
    if not m['card']:
        # 6ad.2: «Sin salario o sin lo básico, como B1b: no hay tarjeta» (con el PRO prendido o apagado; antes también sin el PRO)
        dif.verifica('tarjeta', card is None, f'{e}hay #bgCard sin salario o sin lo básico (B1b, 6ad.2)')
        dif.verifica('tarjeta', rd['otros'] is None, f'{e}hay #bgOther sin tarjeta')
    elif not m['ok']:
        # 6ad.2 y 6ad.3 (cambia B0 y 80-Q6): sin grupos (PRO apagado, o prendido sin grupos válidos) la tarjeta tiene un solo número
        # X = M − Sg con M = ess, «te quedan de»/«te pasaste de {M}», la barra azul Sg ÷ M, «Lo que anotaste · {Sg + O} ›» solo con algo
        # anotado y, con el PRO prendido, la puerta «Repartí lo básico en grupos ›». Sin cajitas.
        if card is None:
            dif.mal('tarjeta', f'{e}falta #bgCard (6ad.2: hay tarjeta con inc > 0 y ess > 0, con el PRO o sin él)')
        else:
            dif.verifica('tarjeta', not card['cajas'], f'{e}sin grupos y con cajitas (6ad.3)')
            dif.verifica('tarjeta', card['big'] == sg(m['X'], cur), lambda: f"{e}#bgCard .big {card['big']!r} ≠ {sg(m['X'], cur)} (6ad.2, sin grupos)")
            sub = T('bg_over_of', amount=din(m['M'], cur)) if m['X'] < 0 else T('bg_of', amount=din(m['M'], cur))
            dif.verifica('tarjeta', hay(sub, card['texto']), lambda: f"{e}falta «{sub}» en {card['texto'][:120]!r} (6ad.2)")
            otro = T('bg_of', amount=din(m['M'], cur)) if m['X'] < 0 else T('bg_over_of', amount=din(m['M'], cur))
            dif.verifica('tarjeta', not hay(otro, card['texto']), f'{e}dice «{otro}» sin tocarle')
            dif.verifica('tarjeta', hay(T('bg_title'), card['texto']), f"{e}falta el título «{T('bg_title')}»")
            dif.verifica('tarjeta', rd['otros'] is None, f'{e}sin grupos con fila de Otros (6ad.3 no la nombra)')
            todo = [b for b in card['botones'] if T('bg_all_row') and norm(b['texto']).casefold().startswith(T('bg_all_row').casefold())]
            if m['Sg'] + m['O'] > 0:
                dif.verifica('tarjeta', len(todo) == 1 and din(m['Sg'] + m['O'], cur) in tokens(todo[0]['texto']),
                             lambda: f"{e}falta «{T('bg_all_row')} · {din(m['Sg'] + m['O'], cur)} ›» (6ad.3): {[b['texto'] for b in card['botones']]}")
            else:
                dif.verifica('tarjeta', not todo, lambda: f"{e}«{T('bg_all_row')}» sale sin nada anotado en el período (6ad.3)")
            puerta = [b for b in card['botones'] if b.get('a') == 'bg-split' or hay(T('bg_start'), b['texto'])]
            dif.verifica('tarjeta', bool(puerta) == m['on'], lambda: f"{e}la puerta «{T('bg_start')}» {'falta' if m['on'] else 'sale'} con el PRO {'prendido' if m['on'] else 'apagado'} (6ad.3)")
            if con_barras:
                bg = card['barras_grande']
                esperado = min(1.0, m['Sg'] / m['M']) if m['M'] > 0 else 0.0
                if not bg:
                    dif.mal('barras', f'{e}no encontré la barra grande de la tarjeta (6ad.2, sin grupos)')
                else:
                    b = bg[0]
                    dif.verifica('barras', b['ratio'] is not None and abs(b['ratio'] - esperado) <= 0.013, lambda: f"{e}barra grande {b['ratio']} ≠ {esperado:.3f} (6ad.2, sin grupos)")
                    if esperado > 0:
                        dif.verifica('barras', b.get('color') == rd['cta'], lambda: f"{e}la barra grande es {b.get('color')} y --cta es {rd['cta']}")
    else:
        if card is None:
            dif.mal('tarjeta', f'{e}falta #bgCard')
        else:
            cs = card['cajas']
            # v8, fila 35: la hoja «Lo básico» que abre la persona copia cada cajita (leer(): out.copia)
            cp = rd.get('copia')
            if rd.get('v8fuera'):
                dif.verifica('cajitas', cp is not None, f'{e}con la tarjeta fuera de la pantalla (fila 35) no se leyó la hoja «Lo básico»')
                for x in (cp or {}).get('dif', []):
                    dif.mal('cajitas', f'{e}hoja «Lo básico» (fila 35): {x}')
                # el color de cada barrita de la hoja: el de D4 de noche (la hoja oscura lleva los tokens de noche también de día)
                for x in (cp or {}).get('colores', []):
                    col = next((y.get('c') for y in m['grp'] if y['id'] == x['g']), None)
                    if col:
                        dif.verifica('colores', x['color'] == _rgb_de_hex(COLOR_HEX[col][1]),
                                     lambda x=x, col=col: f"{e}hoja «Lo básico» (fila 35): {x['g']}: la barrita es {x['color']} y no {col} de noche {_rgb_de_hex(COLOR_HEX[col][1])}")
            dif.verifica('tarjeta', card['big'] == sg(m['X'], cur), lambda: f"{e}#bgCard .big {card['big']!r} ≠ {sg(m['X'], cur)}")
            sub = T('bg_over_of', amount=din(m['M'], cur)) if m['X'] < 0 else T('bg_of', amount=din(m['M'], cur))
            dif.verifica('tarjeta', hay(sub, card['texto']), lambda: f"{e}falta «{sub}» en {card['texto'][:120]!r}")
            otro = T('bg_of', amount=din(m['M'], cur)) if m['X'] < 0 else T('bg_over_of', amount=din(m['M'], cur))
            dif.verifica('tarjeta', not hay(otro, card['texto']), f'{e}dice «{otro}» sin tocarle')
            dif.verifica('tarjeta', hay(T('bg_title'), card['texto']), f"{e}falta el título «{T('bg_title')}»")
            dif.verifica('tarjeta', hay(T('bg_hint'), card['texto']), f"{e}falta la frase «{T('bg_hint')}»")
            dif.verifica('tarjeta', [c['g'] for c in cs] == IDS, lambda: f"{e}cajitas {[c['g'] for c in cs]}")
            dif.verifica('tarjeta', hay(T('bg_edit'), card['texto']) and din(m['M'], cur) in card['texto'], f"{e}falta la sexta cajita «{T('bg_edit')}» con {din(m['M'], cur)}")
            # el orden de la frase y la cajita sexta no importa; sí que las cajitas estén en el orden de D1
            for c in cs:
                i = c['g']
                if i not in m['a']:
                    continue
                a, s, r = m['a'][i], m['s'][i], m['r'][i]
                tk = tokens(c['texto'])
                gnm = next((y for y in m['grp'] if y['id'] == i), {})
                nombre = gnm.get('n') or T(NOMBRE_CLAVE[i])
                dif.verifica('cajitas', hay(nombre, c['texto']), lambda c=c, nombre=nombre: f"{e}{c['g']}: falta el nombre {nombre!r} en {c['texto']!r}")
                dif.verifica('cajitas', '›' in c['texto'], f'{e}{i}: falta «›»')
                dif.verifica('cajitas', c['escapado'], f'{e}{i}: el nombre entró como HTML')
                if a > 0:
                    dif.verifica('cajitas', bool(tk) and tk[0] == sg(r, cur), lambda c=c, tk=tk, r=r: f"{e}{c['g']}: primer monto {tk[:1]} ≠ {sg(r, cur)} en {c['texto']!r}")
                    if r < 0:
                        dif.verifica('cajitas', din(a, cur) not in tk, lambda c=c, a=a: f"{e}{c['g']}: dice «de {din(a, cur)}» con r < 0 (80-Q8) en {c['texto']!r}")
                    else:
                        dif.verifica('cajitas', din(a, cur) in tk, lambda c=c, a=a: f"{e}{c['g']}: falta «de {din(a, cur)}» en {c['texto']!r}")
                        if T('bg_de') is not None:
                            dif.verifica('cajitas', hay(T('bg_de', amount=din(a, cur)), c['texto']), lambda c=c, a=a: f"{e}{c['g']}: no dice «{T('bg_de', amount=din(a, cur))}» (bg_de) en {c['texto']!r}")
                        else:
                            dif.mal('cajitas', f'{e}el diccionario no trae bg_de (6u.5)')
                    if r < 0:
                        dif.verifica('cajitas', hay(T('bg_over'), c['texto']), f"{e}{i}: r={r} y no dice «{T('bg_over')}»")
                        dif.verifica('cajitas', any(T('bg_over') == norm(x) for x in c['negritas']) or any(T('bg_over') in norm(x) for x in c['negritas']),
                                     lambda c=c: f"{e}{c['g']}: «te pasaste» no está en negrita {c['negritas']}")
                    else:
                        dif.verifica('cajitas', not hay(T('bg_over'), c['texto']), f"{e}{i}: r={r} y dice «{T('bg_over')}»")
                else:
                    dif.verifica('cajitas', hay(T('bg_none'), c['texto']), lambda c=c: f"{e}{c['g']}: a=0 y no dice «{T('bg_none')}» en {c['texto']!r}")
                    if s > 0:
                        dif.verifica('cajitas', sg(-s, cur) in tk, lambda c=c, s=s: f"{e}{c['g']}: a=0 con gastos y no dice {sg(-s, cur)} en {c['texto']!r}")
                # el color del grupo en el punto / la barrita (D4, día / noche)
                col = gnm.get('c')
                if col:
                    hexc = COLOR_HEX[col][1 if rd['oscuro'] else 0]
                    rgb = _rgb_de_hex(hexc)
                    dif.verifica('colores', rgb in c['fondos'], lambda c=c, rgb=rgb, col=col: f"{e}{c['g']}: ningún fondo es {col} {rgb}; hay {c['fondos']}")
                    dif.verifica('colores', rd['cta'] not in c['fondos'] or False, f'{e}{i}: usa el azul --cta (solo es de la barra grande)')
                if con_barras:
                    bs_ = c['barras']
                    # al día con la v8 (spec 6v8.62, voto de Wil del 24 nov 01:56:40Z, «Con lo que queda»): con a > 0 la barrita es lo que queda,
                    # max(0, r) ÷ a (pasado = vacía, con el borde fino); con a = 0, como decía D5. Antes: min(1, s ÷ a), lo gastado.
                    esperado = (max(0.0, r) / a if a > 0 else (1.0 if s > 0 else 0.0))
                    if not bs_:
                        dif.mal('barras', f'{e}{i}: no encontré la barrita (alto 3–24 px, sin texto)')
                    else:
                        b = bs_[0]
                        dif.verifica('barras', b['ratio'] is not None and abs(b['ratio'] - esperado) <= 0.013, lambda b=b, esperado=esperado: f"{e}{i}: barrita {b['ratio']} ≠ {esperado:.3f}")
                        if col and (esperado > 0):
                            dif.verifica('barras', b.get('color') == _rgb_de_hex(COLOR_HEX[col][1 if rd['oscuro'] else 0]), lambda b=b, col=col: f"{e}{i}: color de la barrita {b.get('color')} ≠ {col}")
                        if a == 0 and s > 0:   # 6v8.62: el pasado (r < 0) ya no va lleno; sin monto con gastos, sí
                            dif.verifica('barras', b['ratio'] is not None and b['ratio'] >= 0.987, lambda b=b: f"{e}{i}: te pasaste y la barrita no está llena ({b['ratio']})")
                        # 6v8.62 (Revisión 24 nov, punto 5): el pasado va vacío con el borde fino; las rayas solo se ven sin monto con gastos
                        if a == 0 or r >= 0:
                            dif.verifica('barras', b.get('rayada') == (a == 0 and s > 0), lambda b=b, r=r, a=a, s=s: f"{e}{i}: rayada {b.get('rayada')} con r={r} a={a} s={s} (2B, 6v8.62)")
                        if a == 0 and s > 0 and b.get('rayada'):
                            # D5 / 2B: rayas a 135°, 6 px de color y 4 px de fondo (período 10 px), borde de 1,5 px en el color del grupo, sin rojo.
                            # El spec no dice en qué elemento va el borde (.bg-b o su relleno): se acepta cualquiera de los dos.
                            img = b.get('img') or ''
                            dif.verifica('barras', 'repeating-linear-gradient' in img and '135deg' in img, lambda b=b: f"{e}{i}: las rayas no son un repeating-linear-gradient a 135deg: {b.get('img')!r} (D5, 2B)")
                            dif.verifica('barras', '6px' in img and '10px' in img, lambda b=b: f"{e}{i}: las rayas no son de 6 px de color + 4 px de fondo (cortes en 6px y 10px): {b.get('img')!r} (D5, 2B)")
                            if col:
                                rgbc = _rgb_de_hex(COLOR_HEX[col][1 if rd['oscuro'] else 0])
                                # «borde fino de 1,5 px en el mismo color»: se acepta un border, un outline o una sombra sin desenfoque de 1,5 px
                                # (el spec no dice con qué CSS se dibuja) puesta en .bg-b o en su relleno
                                bordes = [x for x in (b.get('bb'), b.get('bi'), b.get('ob'), b.get('oi')) if x and x[2] != 'none' and x[0] == '1.5px' and x[1] == rgbc]
                                sombras = [x for x in (b.get('sb'), b.get('si')) if x and x != 'none' and rgbc in x and '1.5px' in x]
                                dif.verifica('barras', bool(bordes or sombras), lambda b=b, rgbc=rgbc: f"{e}{i}: ni .bg-b ni su relleno llevan un borde de 1.5px en {rgbc}: border {b.get('bb')} / {b.get('bi')}, sombra {b.get('sb')!r} / {b.get('si')!r} (D5, 2B)")
                        if r < 0 and a > 0 and col:   # 6v8.62: el pasado, vacío y con el borde fino de 1,5 px en el color del grupo
                            rgbc = _rgb_de_hex(COLOR_HEX[col][1 if rd['oscuro'] else 0])
                            bordes = [x for x in (b.get('bb'), b.get('bi'), b.get('ob'), b.get('oi')) if x and x[2] != 'none' and x[0] == '1.5px' and x[1] == rgbc]
                            sombras = [x for x in (b.get('sb'), b.get('si')) if x and x != 'none' and rgbc in x and '1.5px' in x]
                            dif.verifica('barras', bool(bordes or sombras), lambda b=b, rgbc=rgbc: f"{e}{i}: te pasaste y la barrita no lleva el borde de 1.5px en {rgbc}: border {b.get('bb')} / {b.get('bi')}, sombra {b.get('sb')!r} / {b.get('si')!r} (6v8.62)")
            # la barra grande
            if con_barras:
                bg = card['barras_grande']
                esperado = min(1.0, m['Sg'] / m['M']) if m['M'] > 0 else 0.0
                if not bg:
                    dif.mal('barras', f'{e}no encontré la barra grande de la tarjeta')
                else:
                    b = bg[0]
                    dif.verifica('barras', b['ratio'] is not None and abs(b['ratio'] - esperado) <= 0.013, lambda: f"{e}barra grande {b['ratio']} ≠ {esperado:.3f}")
                    if esperado > 0:
                        dif.verifica('barras', b.get('color') == rd['cta'], lambda: f"{e}la barra grande es {b.get('color')} y --cta es {rd['cta']}")
            # «Otros»
            ot = rd['otros']
            if m['O'] > 0:
                if ot is None:
                    dif.mal('otros', f"{e}falta #bgOther con O {m['O']}")
                else:
                    dif.verifica('otros', hay(T('bg_other_row'), ot['texto']) and din(m['O'], cur) in tokens(ot['texto']), lambda: f"{e}#bgOther {ot['texto']!r} ≠ «{T('bg_other_row')}» + {din(m['O'], cur)}")
                    dif.verifica('otros', ot['dentro'], f'{e}#bgOther no está dentro de #bgCard')
                    ys = [c['r'][3] for c in cs]
                    dif.verifica('otros', not ys or ot['r'][1] >= max(ys) - .5, f'{e}#bgOther no está debajo de las cajitas')
            else:
                dif.verifica('otros', ot is None, lambda: f"{e}#bgOther sale con O = 0 ({ot and ot['texto']!r})")


def pos_ok(dif, rd, arriba, e=''):
    """6u.4 pantalla 1: BG_ARRIBA = false → debajo de «Lo que te queda» y sus dos cajitas (#mnTop) y arriba de «Tu mes»; true → arriba de todo."""
    p = rd['pos']
    if p['bgCard'] is None:
        dif.mal('posicion', f'{e}no hay #bgCard')
        return
    if arriba:
        dif.verifica('posicion', p['bgCard'][3] <= p['mnTop'][1] + 1 if p['mnTop'] else True, f"{e}BG_ARRIBA=true y la tarjeta no está arriba de #mnTop: {p}")
        # v8: «Lo que te queda» va en la franja, arriba de todo bloque (corredor); BG_ARRIBA=true pone la tarjeta arriba de los bloques: arriba de #mnTop
        # (se mide arriba) y debajo de la franja. Con la v7.114, arriba de «Lo que te queda»
        if rd.get('franja'):
            dif.verifica('posicion', p['bgCard'][1] >= p['moneyCard'][3] - 1, f'{e}BG_ARRIBA=true y la tarjeta no está debajo de la franja (v8, corredor): {p}')
        else:
            dif.verifica('posicion', p['bgCard'][1] < p['moneyCard'][1], f'{e}BG_ARRIBA=true y la tarjeta no está arriba de «Lo que te queda»')
    else:
        base = p['mnTop'][3] if p['mnTop'] else p['moneyCard'][3]
        dif.verifica('posicion', p['bgCard'][1] >= base - 1, f"{e}BG_ARRIBA=false y la tarjeta no está debajo de «Lo que te queda» y sus cajitas: {p}")
        dif.verifica('posicion', p['bgCard'][3] <= p['payOrder'][1] + 1, f"{e}BG_ARRIBA=false y la tarjeta no está arriba de «Tu mes»: {p}")


# ---------------------------------------------------------------- el corredor
def resumen_dif(R, k, dif, total=None):
    """Pone ok_{k}_{aspecto} en R (verdadero si no hubo diferencias) y, si hay, las tres primeras en info_."""
    for asp, lst in dif.d.items():
        R[f'ok_{k}_{asp}'] = False
        R[f'info_{k}_{asp}_n'] = len(lst)
        R[f'info_{k}_{asp}_primeras'] = lst[:3]
    return R


def pone_ok(R, k, dif, aspectos):
    """Marca como verdaderos los aspectos que se midieron y no tuvieron diferencias."""
    for a in aspectos:
        R.setdefault(f'ok_{k}_{a}', a not in dif.d)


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
            if SOLO and nombre not in SOLO and nombre.split('-')[0] not in SOLO:
                continue
            t0 = asyncio.get_event_loop().time()
            try:
                R = await fn(nueva)
            except Exception as ex:
                R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:400],
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'v780' in l][-4:]}
            malos = resultado(R)
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos[:24]) + (f' (y {len(malos) - 24} más)' if len(malos) > 24 else '')
            R['_segundos'] = round(asyncio.get_event_loop().time() - t0, 1)
            print(json.dumps({'caso': nombre, 'app': FUENTE, 'letra': LETRA, **R}, ensure_ascii=False, indent=1, default=str))
            sys.stdout.flush()
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': quien, 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, quien + ' falla: ' + ', '.join(fallan)


def solo_este(nombre, fn):
    asyncio.run(correr_casos([(nombre, fn)], nombre))


async def requiere(pg, R, que=('bgState', 'bgSave', 'BG_ARRIBA')):
    """Lo que 6u.6 promete que existe. Si falta algo, el caso falla con un error claro (ok_existe_*) y devuelve False."""
    t = await pg.evaluate("()=>({bgState:typeof bgState==='function',bgSave:typeof bgSave==='function',BG_ARRIBA:typeof BG_ARRIBA!=='undefined'})")
    bien = True
    for k in que:
        R[f'ok_existe_{k}'] = bool(t.get(k))
        bien = bien and bool(t.get(k))
    return bien
