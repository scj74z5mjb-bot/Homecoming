"""_e789.py · lo que comparte emoji.py (prueba independiente de la v7.89, spec «## 6ac, v7.89 · Cada grupo del PRO puede llevar un emoji, con un
selector que se desliza»). No es una prueba.

Regla 12: la escribió un agente que NO construye la v7.89, solo desde el texto de 6ac (con el cambio de 4879fedf: el emoji de «Otro emoji» entra
a la fila después del «?»), sin ver el código nuevo. De la app se usa lo que ya existía en la v7.88 para LLEGAR (el estado en localStorage, la
pestaña Tu plata, #bgCard, #bgC_<grupo>, #bgEdit, .bg-cbtn[data-g], .bg-c[data-c], .bg-ci, #bgCSample, [data-action=bg-c-ok], [data-action=bg-save],
Ajustes › Más, #restoreFile, [data-action=backup|demo-load|reset], #confirmYes, I18N) y lo que 6ac nombra (S.pro.grp[i].e y las claves de 6ac.1).
El selector nuevo se busca por lo que hace (ver SUPUESTOS en emoji.py), nunca por sus clases.
"""
import asyncio, io, json, os, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v780'))
sys.path.insert(0, os.path.join(AQUI, '..', 'lista6l'))
from _comun import (APP, BASE, FUENTE, KEY_POR_DEFECTO, esperar, vigilar, cerrar_recorrido, servir, abrir_ajustes)  # noqa: E402,F401
from _v780 import (IDS, COLOR_HEX, COLOR_DE_FABRICA, NOMBRE_CLAVE, est_base, grp_de, MAQUETA_A, RELOJ, CHROME, SOLO, LETRA,  # noqa: E402,F401
                   resultado, async_playwright)

# ---------------------------------------------------------------- lo que dice 6ac, escrito a mano (no del diccionario)
LISTA = ['🏠', '🍚', '🛒', '🚌', '⛽', '❤️', '💊', '👶', '🎓', '🐶', '🍦', '🎉', '☕', '📱', '💡', '🚗', '👕', '🎁', '✈️', '⚽']
FILA = ['?'] + LISTA
TEXTOS_6AC1 = {
    'bg_color_t': ('Color y emoji de {group}', '{group} color and emoji'),
    'bg_color_b': ('El emoji va junto al nombre. El color, en la barrita.', 'The emoji goes next to the name. The color, on the bar.'),
    'bg_split_b': ('Al mes. Tocá el círculo para cambiarlo.', 'Per month. Tap the circle to change it.'),
    'bg_edit': ('Cambiar montos, colores y emojis', 'Change amounts, colors and emojis'),
    'bg_emo_l': ('Emoji · deslizá', 'Emoji · swipe'),
    'bg_emo_otro': ('Otro emoji', 'Other emoji'),
    'bg_emo_f': ('Abrí el teclado de emojis del teléfono y escogé uno.', "Open your phone's emoji keyboard and pick one."),
    'bg_emo_no': ('Sin emoji', 'No emoji'),
}
NOMBRE = {'es': {'casa': 'Casa', 'comida': 'Comida', 'pasajes': 'Pasajes o gasolina', 'familia': 'Familia y salud', 'gustos': 'Gustitos'},
          'en': None}   # en inglés se leen de I18N.en (NOMBRE_CLAVE): 6ac no los cambia


def T(lang, k, **v):
    s = TEXTOS_6AC1[k][0 if lang == 'es' else 1]
    for a, b in v.items():
        s = s.replace('{' + a + '}', b)
    return s


def F(s):
    """Para comparar emojis: sin espacios y sin el selector de variante U+FE0F (❤️ y ❤ cuentan igual)."""
    return ''.join(ch for ch in str(s or '') if ch not in ' \t\n\r  ️')


ANCHOS = [(320, 568), (390, 844), (440, 956)]
# La v7.88 congelada (para «se ve como en la v7.88» y «la v7.88 abre un archivo con e») es la carpeta app/ de proto/v788 @ 1aa53ed6.
# Se busca en V788 (si está puesta, tiene que existir), si no en /tmp/claude-0/w788-fin/app, y si no se saca del git del repo con
# `git archive 1aa53ed6 app` a una carpeta temporal. Si nada de eso sale, v788() devuelve None y e01 y e05 FALLAN (ok_v788_disponible).
V788_COMMIT = '1aa53ed6'
V788_CARPETA = '/tmp/claude-0/w788-fin/app'
_V788 = {}


def v788():
    if 'p' in _V788:
        return _V788['p']
    p = os.environ.get('V788')
    if p:
        _V788['p'] = os.path.abspath(p) if os.path.isfile(os.path.join(p, 'index.html')) else None
        return _V788['p']
    d = V788_CARPETA
    if os.path.isfile(os.path.join(d, 'index.html')):
        _V788['p'] = d; return d
    import shutil, subprocess
    repo = os.path.abspath(os.path.join(AQUI, '..', '..'))
    tmp = tempfile.mkdtemp(prefix='v789-v788-')
    try:
        a = subprocess.run(['git', '-C', repo, 'archive', V788_COMMIT, 'app'], capture_output=True, check=True).stdout
        subprocess.run(['tar', '-x', '-C', tmp], input=a, check=True)
        _V788['p'] = os.path.join(tmp, 'app') if os.path.isfile(os.path.join(tmp, 'app', 'index.html')) else None
    except Exception:
        _V788['p'] = None
    if _V788['p'] is None:
        shutil.rmtree(tmp, True)
    else:
        import atexit
        atexit.register(shutil.rmtree, tmp, True)
    return _V788['p']


def est(grp=None, lang='es', **k):
    """El estado base de la v7.80 (PRO prendido, lo básico ₡800,000 repartido como la maqueta A de 6u.6) con los grupos `grp`."""
    e = est_base(grp=grp if grp is not None else grp_de(MAQUETA_A), lang=lang, **k)
    return e


def grp_con(emojis=None, colores=None, sin_clave=False):
    """S.pro.grp de la maqueta A con `e` por grupo ({id: texto}); sin_clave=True deja los grupos sin la clave `e` (como la v7.88)."""
    g = grp_de(MAQUETA_A, colores=colores)
    for x in g:
        if not sin_clave:
            x['e'] = (emojis or {}).get(x['id'], '')
        elif emojis and x['id'] in emojis:
            x['e'] = emojis[x['id']]
    return g


# ---------------------------------------------------------------- abrir páginas (como hacer_nueva de la v7.80, con el movimiento y la carpeta)
_SRV = {}


def base_de(carpeta):
    if carpeta is None:
        return BASE
    if carpeta not in _SRV:
        _SRV[carpeta] = servir(os.path.abspath(carpeta))
    return f'http://127.0.0.1:{_SRV[carpeta].server_address[1]}'


async def abrir(b, W=390, H=844, est_=None, tema='light', lang=None, movimiento='reduce', carpeta=None, reloj=RELOJ):
    """Página nueva con el estado `est_` en localStorage; tema del teléfono y de la app; reloj fijo; `movimiento` = 'reduce' o 'no-preference'.
    carpeta=None es la app que se prueba; otra carpeta (la v7.88, v788()) se sirve aparte."""
    lang = lang or (est_ or {}).get('lang', 'es')
    o = dict(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True,
             locale='en-US' if lang == 'en' else 'es-CR', timezone_id='America/Costa_Rica', service_workers='block',
             reduced_motion=movimiento, color_scheme=tema, accept_downloads=True)
    ctx = await b.new_context(**o)
    ctx.set_default_timeout(10000); ctx.set_default_navigation_timeout(60000)
    await ctx.add_init_script(LIB)
    pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
    await pg.clock.set_fixed_time(reloj)
    base = base_de(carpeta)
    pg._base = base
    if est_ is not None:
        e = dict(est_); e['theme'] = tema; e['lang'] = lang
        await pg.goto(base + '/manifest.webmanifest')
        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY_POR_DEFECTO, json.dumps(e, ensure_ascii=False)])
    await pg.goto(base + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 500)
    await cerrar_recorrido(pg)
    return ctx, pg, errs


async def recargar(pg):
    await pg.reload()
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 500); await cerrar_recorrido(pg)


async def tu_plata(pg):
    if await pg.evaluate("()=>document.getElementById('sheet')&&document.getElementById('sheet').classList.contains('open')"):
        await cerrar_hojas(pg)
    await pg.click('.tabs [data-tab=savings]'); await esperar(pg, 500)


async def cerrar_hojas(pg):
    """Sale de las hojas sin «Guardar» ni «Listo», como una persona: con el botón de atrás del teléfono (el historial; 6e7)."""
    for _ in range(6):
        if not await pg.evaluate("()=>document.getElementById('sheet').classList.contains('open')"):
            break
        await pg.go_back(); await esperar(pg, 500)
    if await pg.evaluate("typeof setScr!=='undefined'&&!!setScr&&!document.getElementById('sheet').classList.contains('open')"):
        await pg.click('[data-action=set-close]'); await esperar(pg, 450)   # Ajustes es una pantalla (6l T4d): se cierra con su botón


async def abrir_split(pg):
    """Tu plata › la cajita «Lo básico al mes» (#bgEdit, «Cambiar montos, colores y emojis») › «Cuánto va a cada grupo»."""
    await tu_plata(pg)
    await pg.locator('#bgEdit').scroll_into_view_if_needed(); await pg.click('#bgEdit'); await esperar(pg, 600)


async def abrir_color(pg, g='gustos'):
    """En «Cuánto va a cada grupo», el círculo del grupo (.bg-cbtn[data-g]) › la hoja de color."""
    await pg.locator(f'#sheet .bg-cbtn[data-g={g}]').scroll_into_view_if_needed()
    await pg.click(f'#sheet .bg-cbtn[data-g={g}]'); await esperar(pg, 700)


async def listo(pg):
    await pg.click('#sheet [data-action=bg-c-ok]'); await esperar(pg, 600)


async def guardar(pg):
    await pg.locator('#sheet [data-action=bg-save]').scroll_into_view_if_needed()
    await pg.click('#sheet [data-action=bg-save]'); await esperar(pg, 700)


async def mas(pg, g='datos'):
    """Fila 45 (6v8.40): cada grupo de Ajustes abre su pantalla; «datos» tiene el respaldo, «ayuda» tiene «Más ›»."""
    await abrir_ajustes(pg); await pg.evaluate("(()=>{{const b=document.querySelector('#view .aj-grupo[data-g={g}] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla {g} (fila 45, 6v8.40)');b.click()}})()".format(g=g)); await esperar(pg, 500)
    if g == 'ayuda': await pg.click('#sheet.open [data-action=more]'); await esperar(pg, 500)


async def confirmar(pg):
    if await pg.locator('#confirmYes').count() and await pg.is_visible('#confirmYes'):
        await pg.click('#confirmYes'); await esperar(pg, 800); return True
    return False


async def restaurar(pg, datos):
    f = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False, encoding='utf-8'); json.dump(datos, f, ensure_ascii=False); f.close()
    await abrir_ajustes(pg)
    await pg.set_input_files('#restoreFile', f.name); await esperar(pg, 700)
    c = await confirmar(pg)
    os.unlink(f.name)
    await cerrar_recorrido(pg)
    return c


async def grp_guardado(pg):
    """S.pro.grp en memoria y en localStorage: [{id, e (o '__sin__' si no está la clave)}]."""
    return await pg.evaluate("""(k)=>{const f=G=>Array.isArray(G)?G.map(g=>({id:g&&g.id,e:g&&Object.prototype.hasOwnProperty.call(g,'e')?g.e:'__sin__'})):null;
      let L=null;try{const s=JSON.parse(localStorage.getItem(k)||'null');L=s&&s.pro?f(s.pro.grp):null}catch(_){}
      return {mem:typeof S!=='undefined'&&S.pro?f(S.pro.grp):null,ls:L}}""", KEY_POR_DEFECTO)


def sin_emoji(v):
    return v in ('', '__sin__', None)


# ---------------------------------------------------------------- deslizar como un dedo (Chromium: CDP)
async def cdp(pg):
    if not hasattr(pg, '_cdp'):
        pg._cdp = await pg.context.new_cdp_session(pg)
    return pg._cdp


async def deslizar(pg, dx, x=None, y=None, pasos=12, leer_en=None):
    """Arrastra el dedo sobre la fila `dx` px (dx > 0 = la fila avanza hacia la derecha de la lista: el dedo va a la izquierda) y lo suelta.
    `leer_en(i)`: una corrutina que se llama con el dedo todavía abajo, al final del arrastre (para ver lo que cambia «antes de soltar»)."""
    f = await fila(pg)
    if x is None:
        x = f['cx'] + (60 if dx > 0 else -60)
        x = max(30, min(f['vw'] - 30, x))
    if y is None:
        y = f['cy']
    c = await cdp(pg)
    pts = [{'x': x, 'y': y, 'id': 1}]
    await c.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': pts})
    for i in range(1, pasos + 1):
        await c.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': [{'x': x - dx * i / pasos, 'y': y, 'id': 1}]})
        await pg.wait_for_timeout(30)
    await pg.wait_for_timeout(250)
    leido = await leer_en() if leer_en else None
    await c.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
    await pg.wait_for_timeout(900)
    return leido


async def ir_a(pg, emoji, R=None, clave=None, leer_antes=None):
    """Desliza la fila con el dedo hasta que `emoji` quede en el centro (hasta 4 intentos, cada uno con la distancia que falta)."""
    leido = None
    for _ in range(4):
        f = await fila(pg)
        if not f['ok']:
            return False, None
        i = idx(f, emoji)
        if i is None:
            return False, None
        if f['centro'] == i and abs(f['dx']) <= 2:
            return True, leido
        b = f['botones'][i]
        d = b['cx'] - f['cx']
        r = await deslizar(pg, d, leer_en=leer_antes)
        if leer_antes and leido is None:
            leido = r
    f = await fila(pg)
    i = idx(f, emoji)
    return (f['ok'] and i is not None and f['centro'] == i and abs(f['dx']) <= 2), leido


def idx(f, emoji):
    for i, b in enumerate(f.get('botones') or []):
        if F(b['t']) == F(emoji):
            return i
    return None


async def tocar_boton(pg, emoji):
    """Toca (touchscreen) el botón de `emoji` donde está ahora en la pantalla, sin desplazar la fila antes. Devuelve False si no se ve."""
    f = await fila(pg)
    i = idx(f, emoji)
    if i is None:
        return False
    b = f['botones'][i]
    if not b['visible']:
        return False
    await pg.touchscreen.tap(b['cx'], b['cy'])
    return True


# ---------------------------------------------------------------- leer (el JS va en LIB, cargado antes que la app)
LIB = r"""(()=>{
const LISTA=%s, FILA=['?'].concat(LISTA);
const N=s=>String(s==null?'':s).replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
const F=s=>String(s==null?'':s).replace(/[\s  ️]/g,'');
const vis=e=>{if(!e||!e.getBoundingClientRect)return false;const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'&&+q.opacity>0};
const R=e=>{const r=e.getBoundingClientRect();return {l:r.left,t:r.top,r:r.right,b:r.bottom,w:r.width,h:r.height}};
const sheet=()=>document.getElementById('sheet');
function botonesDe(e){return [...e.querySelectorAll('button,[role=button]')].filter(b=>!b.parentElement.closest('button,[role=button]')||b.parentElement.closest('button,[role=button]')===null)}
function esFila(e){const q=getComputedStyle(e);if(!['auto','scroll'].includes(q.overflowX))return null;const bs=botonesDe(e);if(bs.length<21||bs.length>22)return null;
  const t=bs.map(b=>F(b.textContent));if(t[0]!=='?')return null;let j=0;for(const x of t.slice(1)){if(j<LISTA.length&&x===F(LISTA[j]))j++}
  return j===LISTA.length?bs:null}
function laFila(){const sh=sheet();if(!sh||!sh.classList.contains('open'))return null;const c=[...sh.querySelectorAll('*')].filter(e=>esFila(e));
  return c.filter(e=>!c.some(o=>o!==e&&e.contains(o)))[0]||null}
function textRect(b){let best=null;const w=document.createTreeWalker(b,NodeFilter.SHOW_TEXT);let n;while((n=w.nextNode())){if(!n.textContent.trim())continue;const g=document.createRange();g.selectNodeContents(n);const r=g.getBoundingClientRect();if(!best||r.height>best.h)best={w:r.width,h:r.height,l:r.left,r:r.right,t:r.top,b:r.bottom}}return best}
function glifo(root,txt){/* el elemento más chico que tiene el texto txt (para leer su color y peso) */const all=[root,...root.querySelectorAll('*')].filter(e=>F(e.textContent)===F(txt));return all[all.length-1]||null}
function rgb(s){const m=String(s).match(/[\d.]+/g);return m?m.slice(0,3).map(Number):null}
function color(tok,prop){const t=document.createElement('div');t.style.cssText='position:absolute;width:1px;height:1px;'+(prop||'color')+':'+tok;(sheet()||document.body).appendChild(t);const v=getComputedStyle(t)[prop==='background'?'backgroundColor':'color'];t.remove();return v}
function puntitos(root){if(!root)return [];return [...root.querySelectorAll('*')].filter(e=>{if(!vis(e))return false;const r=e.getBoundingClientRect();return r.width>=4&&r.width<=14&&Math.abs(r.width-r.height)<0.6&&getComputedStyle(e).backgroundColor!=='rgba(0, 0, 0, 0)'&&!N(e.textContent)}).map(e=>getComputedStyle(e).backgroundColor)}
function circuloCentro(fl){/* el círculo fijo del centro: un elemento redondo de la hoja (no un botón ni algo de adentro de un botón), centrado en la fila */
  const rf=fl.getBoundingClientRect(),cx=rf.left+rf.width/2;const sh=sheet();
  const c=[...sh.querySelectorAll('*')].filter(e=>{if(!vis(e)||e.closest('button,[role=button]')||e.classList.contains('bg-ci'))return false;const r=e.getBoundingClientRect();if(r.width<20||Math.abs(r.width-r.height)>1.5)return false;
    const q=getComputedStyle(e);const br=q.borderTopLeftRadius;const rad=br.endsWith('%%')?parseFloat(br)/100*r.width:parseFloat(br);if(!(rad>=r.width/2-1))return false;if(q.backgroundColor==='rgba(0, 0, 0, 0)')return false;
    return Math.abs(r.left+r.width/2-cx)<=3&&r.top+r.height/2>=rf.top&&r.top+r.height/2<=rf.bottom});
  if(c.length){const e=c[0],r=e.getBoundingClientRect();return {tipo:'elemento',d:r.width,cx:r.left+r.width/2,cy:r.top+r.height/2,bg:getComputedStyle(e).backgroundColor}}
  /* también vale un ::before o ::after de la fila o de sus 3 de arriba (se mide con los píxeles) */
  let e=fl;for(let k=0;k<4&&e&&e!==sh;k++,e=e.parentElement){for(const p of ['::before','::after']){const q=getComputedStyle(e,p);if(q.content==='none'||q.content==='normal')continue;const w=parseFloat(q.width),h=parseFloat(q.height);
    if(w>=20&&Math.abs(w-h)<=1.5&&q.backgroundColor!=='rgba(0, 0, 0, 0)')return {tipo:'pseudo'+p,d:w,cx:cx,cy:rf.top+rf.height/2,bg:q.backgroundColor}}}
  return null}
function fila(){const fl=laFila();if(!fl)return {ok:false};document.querySelectorAll('[data-e789]').forEach(x=>x.removeAttribute('data-e789'));fl.setAttribute('data-e789','fila');
  const rf=fl.getBoundingClientRect(),cx=rf.left+rf.width/2,cy=rf.top+rf.height/2;const bs=botonesDe(fl);let ci=-1,best=1e9;
  const botones=bs.map((b,i)=>{b.setAttribute('data-e789','b'+i);const r=b.getBoundingClientRect(),c=r.left+r.width/2,q=getComputedStyle(b),tr=textRect(b),g=glifo(b,b.textContent.trim()),gq=g?getComputedStyle(g):q;
    if(Math.abs(c-cx)<best){best=Math.abs(c-cx);ci=i}
    return {t:b.textContent.trim(),cx:c,cy:r.top+r.height/2,w:r.width,h:r.height,visible:r.left>=rf.left-0.5&&r.right<=rf.right+0.5&&r.left>=0&&r.right<=innerWidth,
      pressed:b.getAttribute('aria-pressed'),label:b.getAttribute('aria-label'),tag:b.tagName,txt_h:tr?tr.h:0,txt_w:tr?tr.w:0,color:gq.color,peso:+gq.fontWeight,fs:parseFloat(gq.fontSize),tabindex:b.getAttribute('tabindex')}});
  const ce=circuloCentro(fl);const q=getComputedStyle(fl);const mk=(e)=>{const s=getComputedStyle(e);return (s.maskImage||'')+' '+(s.webkitMaskImage||'')};
  let mask='';for(let e=fl,k=0;k<3&&e;k++,e=e.parentElement)mask+=mk(e);
  /* bordes que se desvanecen con capas: un elemento con gradiente sobre cada borde de la fila */
  const capas=[...sheet().querySelectorAll('*')].filter(e=>vis(e)&&!fl.contains(e)&&/gradient/.test(getComputedStyle(e).backgroundImage)).map(R).filter(r=>r.t<rf.bottom&&r.b>rf.top);
  const capaI=capas.some(r=>r.l<=rf.left+2&&r.r>rf.left),capaD=capas.some(r=>r.r>=rf.right-2&&r.l<rf.right);
  const snapA=bs.map(b=>{let e=b,v='';for(let k=0;k<3&&e&&e!==fl;k++,e=e.parentElement){const s=getComputedStyle(e).scrollSnapAlign;if(s&&s!=='none'){v=s;break}}return v});
  return {ok:true,botones,centro:ci,dx:ci>=0?botones[ci].cx-cx:null,cx,cy,rect:R(fl),vw:innerWidth,scrollLeft:fl.scrollLeft,scrollMax:fl.scrollWidth-fl.clientWidth,
    snap:q.scrollSnapType,snapAlign:snapA,circulo:ce,mask:/gradient/.test(mask),capas:capaI&&capaD,sheet:R(sheet()),body:document.getElementById('sheetBody')?R(document.getElementById('sheetBody')):null,
    muted:color('var(--muted)'),pressed:botones.map((b,i)=>b.pressed==='true'?i:-1).filter(i=>i>=0)}}
function arriba(){/* los 5 círculos de color de la hoja de color: lo que tiene adentro cada .bg-ci y cómo se ve */
  const sh=sheet();return [...sh.querySelectorAll('.bg-c')].map(b=>{const ci=b.querySelector('.bg-ci');const t=ci?ci.textContent.trim():null;const g=ci&&t?glifo(ci,t):null;const gq=g?getComputedStyle(g):null;
    let fuera=false;if(ci&&g){const rc=ci.getBoundingClientRect(),tr=textRect(ci);if(tr&&(tr.l<rc.left-1||tr.r>rc.right+1||tr.t<rc.top-1||tr.b>rc.bottom+1))fuera=true}
    return {c:b.getAttribute('data-c'),t,bg:ci?getComputedStyle(ci).backgroundColor:null,color:gq?gq.color:null,peso:gq?+gq.fontWeight:null,fuera,pressed:b.getAttribute('aria-pressed'),texto:N(b.innerText)}})}
function circulosSplit(){const sh=sheet();return [...sh.querySelectorAll('.bg-cbtn')].map(b=>{const t=b.textContent.trim(),g=t?glifo(b,t):null,gq=g?getComputedStyle(g):null;
  let fuera=false;if(t){const rc=b.getBoundingClientRect(),tr=textRect(b);if(tr&&(tr.l<rc.left-1||tr.r>rc.right+1||tr.t<rc.top-1||tr.b>rc.bottom+1))fuera=true}
  return {g:b.getAttribute('data-g'),t,color:gq?gq.color:null,peso:gq?+gq.fontWeight:null,bg:getComputedStyle(b).backgroundColor,fuera,label:b.getAttribute('aria-label')}})}
function etiqueta(root){/* el primer renglón de una cajita (o un título): texto, puntitos y si se corta */
  if(!root)return null;const ey=root.querySelector('.eyebrow')||root;const linea=N(ey.textContent);
  /* lo de la etiqueta en un renglón: el primer texto (el emoji) a la izquierda del último (el nombre) y a la misma altura (innerText parte en renglones los hijos flex) */
  const tn=[];{const w=document.createTreeWalker(ey,NodeFilter.SHOW_TEXT);let n;while((n=w.nextNode())){if(!n.textContent.trim())continue;const p=n.parentElement;if(p&&!vis(p))continue;const g=document.createRange();g.selectNodeContents(n);const rs=[...g.getClientRects()].filter(r=>r.width>0);if(rs.length)tn.push(rs)}}
  /* el nombre puede partirse en dos renglones: cuenta su primer pedazo, que tiene que ir a la derecha del emoji y a su altura */
  const A=tn.length?tn[0][tn[0].length-1]:null,B=tn.length?tn[tn.length-1][0]:null;const renglon=tn.length<2||(A.top<B.bottom&&B.top<A.bottom&&A.right<=B.left+1);
  const corta=[ey,...ey.querySelectorAll('*')].some(e=>vis(e)&&e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).overflowX!=='visible');
  return {linea,renglon,todo:N(root.innerText),puntitos:puntitos(ey),corta,html_img:!!root.querySelector('img,script,b:not(.bg-b b)'),r:R(root)}}
function cajitaPlata(g){return etiqueta(document.getElementById('bgC_'+g))}
function muestra(){const m=document.getElementById('bgCSample');if(!m)return null;const c=m.querySelector('.cajita')||m;return etiqueta(c)}
function tituloHoja(){const h=document.querySelector('#sheetBody h3')||document.querySelector('#sheet h3');return etiqueta(h)}
function fuera(W){/* lo que se sale de la pantalla o se corta en la hoja, sin contar lo de adentro de la fila (que se esconde a propósito) */
  const bad=[];const sh=sheet();const fl=laFila();
  for(const e of [sh,...sh.querySelectorAll('*')]){if(!vis(e))continue;if(fl&&fl.contains(e)&&e!==fl)continue;const r=e.getBoundingClientRect();
    if(r.width<=2||r.height<=2)continue; /* lo que es solo para el lector de pantalla (.sr: 1 px, recortado) */
    if(r.left<-0.5||r.right>W+0.5)bad.push('sale:'+e.tagName+'.'+e.className+':'+N(e.textContent).slice(0,24)+':'+Math.round(r.left)+'-'+Math.round(r.right));
    if(e!==fl&&N(e.textContent)&&e.children.length===0&&e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).overflowX!=='visible'&&!N(e.textContent).endsWith('…'))bad.push('corta:'+e.tagName+':'+N(e.textContent).slice(0,24))}
  /* una caja que se puede deslizar de lado (overflow-x auto o scroll) con más ancho que el suyo, en la cadena de la hoja; y lo que ya se movió de lado */
  const sb=document.getElementById('sheetBody');const lado=e=>{if(!e)return 0;const ox=getComputedStyle(e).overflowX;return ['auto','scroll'].includes(ox)?Math.max(0,e.scrollWidth-e.clientWidth):0};
  const se=document.scrollingElement;return {bad,doc:se.scrollWidth,cw:se.clientWidth,sx:scrollX,body:document.body.scrollWidth,sheet:lado(sh),sheetBody:lado(sb),
    movido:(sh.scrollLeft||0)+(sb?sb.scrollLeft:0)+(se.scrollLeft||0),info_sheetBody:sb?[sb.scrollWidth-sb.clientWidth,getComputedStyle(sb).overflowX]:null}}
function menor(txt){const sh=sheet();const c=[...sh.querySelectorAll('*')].filter(e=>vis(e)&&N(e.textContent)===txt);return c.filter(e=>!c.some(o=>o!==e&&e.contains(o)))[0]||null}
function orden(textos){/* posiciones (DOM y pantalla) de piezas de la hoja de color */const sh=sheet();const o={};
  const marcar=(k,e)=>{if(e){e.setAttribute('data-e789k',k);o[k]=R(e)}else o[k]=null};
  document.querySelectorAll('[data-e789k]').forEach(x=>x.removeAttribute('data-e789k'));
  marcar('h3',document.querySelector('#sheetBody h3'));marcar('b',menor(textos.b));marcar('cs',sh.querySelector('.bg-cs'));marcar('l',menor(textos.l));
  const ot=[...sh.querySelectorAll('button,[role=button],a')].filter(e=>vis(e)&&N(e.textContent)===textos.otro)[0]||null;marcar('otro',ot);o.otro_es_boton=!!ot;
  marcar('fila',laFila());marcar('muestra',document.getElementById('bgCSample'));marcar('listo',sh.querySelector('[data-action=bg-c-ok]'));
  marcar('frase',menor(textos.f));const ins=[...sh.querySelectorAll('input,textarea,[contenteditable=true]')].filter(vis);marcar('campo',ins[0]||null);o.n_campos=ins.length;
  const ks=['h3','b','cs','l','fila','muestra','listo'];o.dom=ks.every((k,i)=>i===0||(()=>{const a=sh.querySelector('[data-e789k='+ks[i-1]+']'),b=sh.querySelector('[data-e789k='+k+']');return a&&b&&(a.compareDocumentPosition(b)&Node.DOCUMENT_POSITION_FOLLOWING)})());
  return o}
function sacudidas(){/* cuenta las veces que un campo (o lo que lo envuelve) recibe la clase shake o empieza una animación */
  if(window.__e789sh)return;window.__e789sh={n:0,quien:[]};
  new MutationObserver(ms=>{for(const m of ms){const t=m.target;if(m.attributeName==='class'&&t.classList&&t.classList.contains('shake')&&!String(m.oldValue||'').split(/\s+/).includes('shake')){window.__e789sh.n++;window.__e789sh.quien.push(t.tagName)}}}).observe(document.body,{subtree:true,attributes:true,attributeFilter:['class'],attributeOldValue:true});
  document.addEventListener('animationstart',e=>{if(/shake/i.test(e.animationName)){window.__e789sh.n++;window.__e789sh.quien.push('anim:'+e.target.tagName)}},true)}
function cronometro(){/* mide de verdad cuánto tarda el toque en dejar el emoji en el centro: t0 = el click (fase de captura, antes que la app),
  t1 = el primer cuadro (requestAnimationFrame) con ese emoji a 2 px o menos del centro de la fila. La fila y el botón se buscan otra vez en cada
  cuadro, por si la app vuelve a pintar la hoja */
  if(window.__e789cr)return;window.__e789cr=1;
  document.addEventListener('click',e=>{const fl0=laFila();if(!fl0)return;const b0=e.target&&e.target.closest?e.target.closest('button,[role=button]'):null;if(!b0||!fl0.contains(b0))return;
    const txt=F(b0.textContent),T={t0:performance.now(),t1:null,cuadros:0,txt};window.__e789t=T;
    const paso=()=>{T.cuadros++;const fl=laFila();if(fl){const b=botonesDe(fl).find(x=>F(x.textContent)===txt);if(b){const rf=fl.getBoundingClientRect(),r=b.getBoundingClientRect();
      if(Math.abs(r.left+r.width/2-(rf.left+rf.width/2))<=2){T.t1=performance.now();return}}}
      if(performance.now()-T.t0<3000)requestAnimationFrame(paso)};paso()},true)}
window.__e789={N,F,vis,fila,cronometro,arriba,circulosSplit,cajitaPlata,muestra,tituloHoja,fuera,orden,sacudidas,menor,puntitos,color,etiqueta};
})();""" % json.dumps(LISTA, ensure_ascii=False)


async def fila(pg):
    return await pg.evaluate("()=>window.__e789.fila()")


async def arriba(pg):
    return await pg.evaluate("()=>window.__e789.arriba()")


async def circulos_split(pg):
    return await pg.evaluate("()=>window.__e789.circulosSplit()")


async def muestra(pg):
    return await pg.evaluate("()=>window.__e789.muestra()")


async def titulo_hoja(pg):
    return await pg.evaluate("()=>window.__e789.tituloHoja()")


async def cajita_plata(pg, g):
    return await pg.evaluate("(g)=>window.__e789.cajitaPlata(g)", g)


async def fuera(pg, W):
    return await pg.evaluate("(W)=>window.__e789.fuera(W)", W)


async def color_de(pg, g_color):
    """El color (rgb) de --g-<color> en esta página (día o noche)."""
    return await pg.evaluate("(c)=>window.__e789.color('var(--g-'+c+')','background')", g_color)


def rgb(s):
    import re
    m = re.findall(r'[\d.]+', str(s or ''))
    return tuple(int(float(x)) for x in m[:3]) if len(m) >= 3 else None


def cerca(a, b, tol=14):
    return a is not None and b is not None and all(abs(x - y) <= tol for x, y in zip(a, b))


def es_blanco(s):
    return cerca(rgb(s), (255, 255, 255), 6)


async def pixeles_centro(pg, ref):
    """Mira los píxeles del círculo del centro de la fila: el anillo (8 puntos al 44 % del diámetro) tiene que ser del color `ref` (rgb) y el
    centro (cuadro de ±12 %) dice qué tapa: fracción de píxeles que no son del color (un emoji encima) y fracción de blancos (el «?»)."""
    from PIL import Image
    f = await fila(pg)
    c = f.get('circulo')
    if not c:
        return {'hay': False}
    d = c['d']; cx = c['cx']; cy = c['cy']
    x0, y0 = max(0, cx - d / 2 - 4), max(0, cy - d / 2 - 4)
    png = await pg.screenshot(clip={'x': x0, 'y': y0, 'width': d + 8, 'height': d + 8})
    im = Image.open(io.BytesIO(png)).convert('RGB'); s = im.width / (d + 8)
    import math
    anillo = 0
    for k in range(8):
        a = k * math.pi / 4
        px = (cx - x0 + 0.44 * d * math.cos(a)) * s; py = (cy - y0 + 0.44 * d * math.sin(a)) * s
        if cerca(im.getpixel((int(px), int(py))), ref, 16):
            anillo += 1
    tot = no = bl = 0
    r = 0.12 * d
    for yy in range(int((cy - y0 - r) * s), int((cy - y0 + r) * s)):
        for xx in range(int((cx - x0 - r) * s), int((cx - x0 + r) * s)):
            p = im.getpixel((xx, yy)); tot += 1
            if not cerca(p, ref, 16):
                no += 1
            if min(p) >= 230:
                bl += 1
    return {'hay': True, 'tipo': c['tipo'], 'd': round(d, 1), 'bg': c['bg'], 'anillo': anillo, 'centro_no_color': round(no / max(tot, 1), 3), 'centro_blanco': round(bl / max(tot, 1), 3)}


def ok(R, k, cond, info=None):
    R['ok_' + k] = bool(cond)
    if info is not None and not cond:
        R['info_' + k] = info
    return bool(cond)


async def correr(casos, quien):
    fallan = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for nombre, fn in casos:
            if SOLO and nombre not in SOLO and nombre.split('-')[0] not in SOLO:
                continue
            t0 = asyncio.get_event_loop().time()
            try:
                R = await fn(b)
            except Exception as ex:
                import traceback
                R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:400],
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'v789' in l][-4:]}
            malos = resultado(R)
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos[:30]) + (f' (y {len(malos) - 30} más)' if len(malos) > 30 else '')
            R['_comprobaciones'] = sum(1 for k in R if k.startswith('ok_'))
            R['_segundos'] = round(asyncio.get_event_loop().time() - t0, 1)
            print(json.dumps({'caso': nombre, 'app': FUENTE, 'letra': LETRA, **R}, ensure_ascii=False, default=str))
            sys.stdout.flush()
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': quien, 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, quien + ' falla: ' + ', '.join(fallan)
