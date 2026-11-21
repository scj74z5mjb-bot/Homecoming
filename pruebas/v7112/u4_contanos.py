"""u4_contanos.py · prueba independiente de spec U4 «Contanos» (v7.112, nota «Lo que U4 no decide y se construye así (v7.112, App, 7 nov)»).

Regla 12: la escribe un agente que no construyó «Contanos», desde el texto de U4 y su tabla «Pruebas que tienen que poder fallar» (1 a 8).
De la app se usa solo lo necesario para LLEGAR (el estado en localStorage; el engranaje de Ajustes `header [data-action=settings]`; la última fila
de `.set-rows`; los botones de la hoja buscados por el texto de la tabla del spec; `wizOpen()` para abrir Armá tu plan; Más → `[data-action=backup]`
y `[data-action=reset]` con `#confirmYes`) y para LEER (el DOM, localStorage, la dirección a la que la página quiere ir, el portapapeles, I18N,
y APP_V). Los textos esperados salen de la tabla «Textos» de U4, leída del spec en cada corrida.

Casos (SOLO=1,4,numero corre esos; un SOLO que no nombra ningún caso, o que nombra uno que no existe, FALLA):
  1       La URL armada (whatsapp:// y wa.me) no lleva montos, el nombre, nombres de deudas, fechas de pagos ni el agente: el texto que va es
          exactamente «mensaje + línea en blanco + Homecoming {versión} · {ancho} × {alto} · {día|noche}», con encodeURIComponent. Tres corridas:
          datos propios (ES, día, 390×844), los «Datos de ejemplo» de la app con nombre (EN, noche, 360×740) y «Automático» con el teléfono de
          noche (ES, 375×667). El tamaño es el de al abrir la hoja: después se achica la ventana (como el teclado) y la línea no cambia.
          Además: primero whatsapp://, wa.me de respaldo a los ~1,5 s, y sin wa.me si la página perdió el foco.
  2       Con BETA=false (lo que va a `main`: copia de la versión con `const BETA=true` → `false`, o U4_MAIN=archivo) la fila no existe en Ajustes
          a pantalla completa ni en la hoja de Ajustes desde la bienvenida y desde Armá tu plan, en ES y EN, servida en 127.0.0.1,
          homecoming.test y beta.homecoming.test; su acción no abre nada. Control en la misma corrida: con BETA=true la fila sí está en las tres
          direcciones (también en la que parece `main`). Así se rompe si la fila se decide por la dirección.
          v7.116 · spec 6bx.4 (K099): la hoja de Ajustes de la bienvenida y de Armá tu plan ya no existe (shSettings() ahí no abre nada), así
          que no hay fila que buscar: en esas dos pantallas se comprueba que Ajustes no abre (con BETA=false y con BETA=true; falla con la v7.115).
  3       La versión que se ve en la línea técnica es la de `CACHE` en sw.js (homecoming-v7.112 → «Homecoming 7.112 · …»).
  4       Desde la v8 (spec 6v8.22, Wil 14 nov): no hay «Quitar esta línea»; la frase y la línea se ven, y la URL y lo copiado llevan la línea
          (también si algo llama a fbOffNow()); al abrir la hoja otra vez, sigue. Antes (v7.112) probaba que el botón la quitaba.
  5       El borrador: se guarda en `homecoming.v7.proto.fb` con cada letra, fuera de S y del archivo de respaldo; sobrevive a recargar; se borra
          al tocar «Abrir WhatsApp» y al copiar (lo escrito sigue en el cuadro; si se vuelve a escribir, se guarda otra vez); «Borrar todo» lo
          borra. Vacío (solo espacios): ni WhatsApp ni portapapeles, sacude el cuadro y avisa fb_empty.
  6       Tope de 1.000 en el textarea: escribir la 1.001, un Enter de más y pegar 1.001 dejan 1.000 y le ponen `shake` con animación; con
          reducir movimiento corta igual y sin animación. Control en la misma corrida: «Cómo te llamo» (input maxlength=30) sigue sacudiéndose.
          NAVEGADOR=webkit corre solo este caso en WebKit de Playwright. Ahí corta en 1.000 (letra y Enter) pero no sacude, tampoco el
          control (#sName), y no pega (no tiene el permiso del portapapeles): sale en rojo, y se sabe (7 nov). No dice nada del iPhone.
  7       La fila y la hoja caben a 320×568, 360×640 y 390×844, de día y de noche, en ES y EN: nada fuera de la pantalla ni cortado, cada botón
          se puede tocar (lo de encima es él mismo), sin «Quitar esta línea» (6v8.22), la fila de última debajo de «Más», el orden de la hoja como dice la nota, la línea en gris
          (--muted) y con el tamaño y el tema de esa corrida.
  8       Paridad ES/EN: las 14 claves fb_* de la tabla del spec, con su texto exacto en los dos idiomas, y todas las claves de I18N en los dos.
  numero  El número de la URL armada (whatsapp:// phone= y la ruta de wa.me) es el `PHONE` de app/encuesta.html. Nunca se imprime.
  appv    `const APP_V='…'` está una vez en index.html, es igual a la versión de `CACHE` de sw.js (sin «v») y la página lo tiene.

Lo que este archivo decide donde el spec no es explícito (va en el informe):
  · «datos de ejemplo»: los propios de aquí y los de «Ver con datos de ejemplo» de la bienvenida, con el nombre puesto aparte; lo prohibido se
    saca de S de esa página (todo número de 1.000 o más, con y sin comas o puntos de miles, el nombre, los nombres de deudas y gastos del año,
    las fechas de los pagos) y del agente (Mozilla, Chrome, Headless, AppleWebKit, navigator.platform);
  · «cabe sin "Más abajo"»: la píldora «Más abajo» ya no existe (6r.2, v7.66.2), así que «cabe» es: la fila, llevada a la vista, queda entera
    dentro de la ventana, sobre las pestañas si se ven, y lo de encima de su centro es ella; nada a lo ancho se sale (±0,5 px) y ningún
    elemento con overflow escondido corta su texto. Si a 320×568 la fila no se ve sin desplazarse se informa (info_), no falla;
  · el control del tope es `#sName` (Ajustes → «Cómo te llamo», maxlength=30), un input que ya tenía tope;
  · con reducir movimiento basta con que corte y no haya animación; si igual le pone la clase `shake` se informa;
  · «su acción no abre nada»: un botón con el mismo data-action de la fila (leído de la fila con BETA=true) puesto en la página y tocado no abre
    ninguna hoja;
  · los textos de error de consola «Failed to launch 'whatsapp:…'» son del navegador sin WhatsApp y no cuentan.

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7112/u4_contanos.py                       (la app de ../app)
  U4_HTML=/ruta/index.html python v7112/u4_contanos.py    (otra versión; sw.js se toma de la misma carpeta si está, o U4_SW=/ruta/sw.js)
  U4_MAIN=/ruta/index.html                          (lo que va a main, para el caso 2; si no, la copia con BETA=false)
  SOLO=1,numero  ·  NAVEGADOR=webkit SOLO=6  ·  FONTCONFIG_FILE=$PWD/letra-angosta.conf  ·  SABOTAJE=1 SOLO=4,7 (capa 28 apagada: tienen que fallar)
Imprime un JSON por caso (ok_* tienen que ser verdaderos; info_* es lo que se vio, con los números largos tapados) y termina con assert.
No comprobado: iPhone (SF Pro, Safari, la app instalada), Android, que WhatsApp abra de verdad.
"""
import functools, json, os, re, shutil, sys, tempfile, threading, time, atexit, traceback, urllib.parse
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, '..', '..'))
APPDIR = os.path.join(REPO, 'app')
_h = os.environ.get('U4_HTML') or os.path.join(APPDIR, 'index.html')
HTML = os.path.join(_h, 'index.html') if os.path.isdir(_h) else os.path.abspath(_h)
_sw = os.path.join(os.path.dirname(HTML), 'sw.js')
SW = os.path.abspath(os.environ.get('U4_SW') or (_sw if os.path.exists(_sw) else os.path.join(APPDIR, 'sw.js')))
ENCUESTA = os.path.abspath(os.environ.get('U4_ENCUESTA') or os.path.join(APPDIR, 'encuesta.html'))
SPEC = os.path.abspath(os.environ.get('U4_SPEC') or os.path.join(REPO, 'docs', 'HOMECOMING-v7-SPEC.md'))
_CH = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
CHROME = os.environ.get('CHROME') or (_CH if os.path.exists(_CH) else None)
NAV = os.environ.get('NAVEGADOR', 'chromium')
SOLO = [x.strip() for x in os.environ.get('SOLO', '').split(',') if x.strip()]
KEY = 'homecoming.v7.proto'
FILAS = '#view .set-rows > *, #view .aj-filas > *'   # las filas de Ajustes: en la 7.114, una lista; en la v8 (spec 6v8.1 fila 24), en grupos
FBKEY = KEY + '.fb'
RELOJ = '2026-11-07T10:00:00-06:00'
CASOS = ['1', '2', '3', '4', '5', '6', '7', '8', 'numero', 'appv']
TOL = 0.5


def tapar(x):
    """Ningún número de 7 cifras o más sale impreso (el teléfono)."""
    return re.sub(r'\d{7,}', '<N>', x if isinstance(x, str) else json.dumps(x, ensure_ascii=False))


def leer(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


def norm(s):
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ').replace(' ', ' ')).strip()


# ---------------------------------------------------------------- textos de la tabla del spec
def textos_spec():
    s = leer(SPEC)
    i = s.index('#### U4 ·'); j = s.index('**Guía', i)
    T = {}
    for m in re.finditer(r'^\| `(fb_\w+)` \| (.*?) \| (.*?) \|$', s[i:j], re.M):
        T[m.group(1)] = (m.group(2).strip(), m.group(3).strip())
    return T


TX = textos_spec()


def tx(k, lang):
    return TX[k][0 if lang == 'es' else 1]


# ---------------------------------------------------------------- servir
_TMP = tempfile.mkdtemp(prefix='u4-'); atexit.register(shutil.rmtree, _TMP, True)
_SRV = {}


def servir(html, sw=None):
    k = (html, sw)
    if k in _SRV:
        return _SRV[k]
    d = tempfile.mkdtemp(dir=_TMP)
    for n in os.listdir(APPDIR):
        if n not in ('index.html', 'sw.js'):
            os.symlink(os.path.join(APPDIR, n), os.path.join(d, n))
    shutil.copyfile(html, os.path.join(d, 'index.html'))
    shutil.copyfile(sw or SW, os.path.join(d, 'sw.js'))

    class H(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    srv = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=d))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    _SRV[k] = srv.server_address[1]
    return _SRV[k]


def copia_main():
    """Lo que va a main: U4_MAIN, o la versión probada con `const BETA=true` cambiado a false (tiene que estar una sola vez)."""
    if os.environ.get('U4_MAIN'):
        return os.path.abspath(os.environ['U4_MAIN']), 'U4_MAIN'
    s = leer(HTML)
    n = len(re.findall(r'const BETA=true\b', s))
    if n != 1:
        return None, f'const BETA=true aparece {n} veces'
    out = os.path.join(_TMP, 'main-index.html')
    with open(out, 'w', encoding='utf-8') as f:
        f.write(s.replace('const BETA=true', 'const BETA=false', 1))
    return out, 'copia con BETA=false'


# ---------------------------------------------------------------- estados
def estado(lang='es', tema='light', name='Rosaura'):
    return {'lang': lang, 'theme': tema, 'cur': '₡', 'onboarded': True, 'name': name, 'nameAsked': True, 'salary': 912345, 'hours': 173,
            'essentials': 412340, 'payday': 30, 'budget': 107500, 'method': 'snowball', 'planDone': True,
            'debts': [{'id': 'd1', 'onb': False, 'name': 'Tarjeta Quetzal', 'type': 'card', 'balance': 318760, 'apr': 42, 'min': 25430, 'due': 15, 'ins': 0},
                      {'id': 'd2', 'onb': False, 'name': 'Préstamo Mariposa', 'type': 'loan', 'balance': 987650, 'apr': 18, 'min': 61230, 'due': 5, 'ins': 4870}],
            'fund': {'balance': 83210, 'monthly': 51230}, 'yearly': [{'id': 'y1', 'name': 'Marchamo Zafiro', 'amount': 213450, 'month': 12}],
            'payments': [{'id': 'p1', 'debt': 'd1', 'date': '2026-10-14', 'total': 31250, 'interest': 9870, 'ins': 0},
                         {'id': 'p2', 'debt': 'd2', 'date': '2026-10-06', 'total': 66120, 'interest': 12030, 'ins': 4870}],
            'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}}


def bienv(lang='es', tema='light'):
    """La bienvenida (sin terminar), en ese idioma."""
    return {**estado(lang, tema), 'onboarded': False, 'debts': [], 'payments': [], 'yearly': [], 'name': '', 'nameAsked': False, 'salary': 0,
            'budget': 0, 'essentials': 0, 'planDone': False, 'fund': {'balance': 0, 'monthly': 0}}


INIT = r"""(()=>{window.__shk=[];const go=()=>{new MutationObserver(ms=>{for(const m of ms){const e=m.target;
 if(e&&e.classList&&e.classList.contains('shake')&&!(m.oldValue||'').split(/\s+/).includes('shake'))
  window.__shk.push({tag:e.tagName,id:e.id||'',anim:getComputedStyle(e).animationName,len:e.value!=null?e.value.length:null});}})
 .observe(document,{subtree:true,attributes:true,attributeFilter:['class'],attributeOldValue:true});};go();})()"""

MED = r"""(()=>{const N=s=>(s||'').replace(/[   ]/g,' ').replace(/\s+/g,' ').trim();
const vis=e=>{if(!e||!e.getBoundingClientRect)return false;const r=e.getBoundingClientRect();if(r.width<0.5||r.height<0.5)return false;const c=getComputedStyle(e);return c.visibility!=='hidden'&&c.display!=='none'&&parseFloat(c.opacity)>0;};
const own=e=>{const c=e.cloneNode(true);c.querySelectorAll('small').forEach(s=>s.remove());return N(c.textContent).replace(/\s*›$/,'');};
const color=v=>{const d=document.createElement('div');d.style.color=v;(document.getElementById('sheet')||document.body).appendChild(d);const c=getComputedStyle(d).color;d.remove();return c;};
const txtR=el=>{const o=[];const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);let n;while((n=w.nextNode())){if(!n.textContent.trim())continue;const p=n.parentElement;if(!vis(p)||p.closest('.sr'))continue;const g=document.createRange();g.selectNodeContents(n);for(const r of g.getClientRects())if(r.width>0.5)o.push({l:r.left,r:r.right,t:N(n.textContent).slice(0,24)});}return o;};
const fuera=(root,L,R)=>{const o=[];if(!root)return ['sin raíz'];for(const e of [root,...root.querySelectorAll('*')]){if(!vis(e)||e.closest('.sr'))continue;const r=e.getBoundingClientRect();
  if(r.left<L-0.5||r.right>R+0.5)o.push('caja '+e.tagName+'.'+e.className+' ['+r.left.toFixed(1)+','+r.right.toFixed(1)+']');
  const c=getComputedStyle(e);if(/hidden|clip|auto|scroll/.test(c.overflowX)&&e.scrollWidth>e.clientWidth+1&&e.tagName!=='TEXTAREA')o.push('corta '+e.tagName+'.'+e.className+' '+e.scrollWidth+'>'+e.clientWidth);}
  for(const t of txtR(root))if(t.l<L-0.5||t.r>R+0.5)o.push('texto «'+t.t+'» ['+t.l.toFixed(1)+','+t.r.toFixed(1)+']');return o.slice(0,8);};
const tocable=e=>{e.scrollIntoView({block:'center',inline:'nearest'});const r=e.getBoundingClientRect();const x=(r.left+r.right)/2,y=(r.top+r.bottom)/2;const top=document.elementFromPoint(x,y);
  const nav=document.querySelector('nav.tabs');const nr=nav&&vis(nav)?nav.getBoundingClientRect():null;
  return {dentro:r.left>=-0.5&&r.right<=innerWidth+0.5&&r.top>=-0.5&&r.bottom<=innerHeight+0.5&&(!nr||e.closest('nav.tabs')||r.bottom<=nr.top+0.5),encima:!!top&&(top===e||e.contains(top)),r:[r.left,r.top,r.right,r.bottom].map(v=>+v.toFixed(1))};};
window.__U={N,vis,own,color,fuera,tocable,
 abierta:()=>{const s=document.getElementById('sheet');return !!s&&s.classList.contains('open')&&N((document.getElementById('sheetBody')||{}).innerText).length>0;},
 filas:(sc)=>{const r=document.querySelector(sc+' .set-rows'),g=[...document.querySelectorAll(sc+' .aj-filas > *')];return r||g.length?(r?Array.from(r.children):g).map(e=>({t:own(e),sub:N((e.querySelector('small')||{}).innerText),a:e.dataset.action||''})):null;},
 boton:(t)=>Array.from(document.querySelectorAll('#sheetBody button')).find(b=>vis(b)&&N(b.innerText)===t)||null,
};})()"""


class Pag:
    """Una página con todo lo que la app intenta abrir (whatsapp:// y wa.me) guardado aparte, nunca impreso."""

    def __init__(self, b, port, W=390, H=844, tema='light', lang='es', rm='reduce', host='127.0.0.1', st=None, color=None, perm=True):
        o = dict(viewport={'width': W, 'height': H}, device_scale_factor=2, has_touch=True, service_workers='block',
                 locale='en-US' if lang == 'en' else 'es-CR', timezone_id='America/Costa_Rica', reduced_motion=rm,
                 color_scheme=color or ('dark' if tema == 'dark' else 'light'))
        if NAV == 'chromium':
            o['is_mobile'] = True
        self.ctx = b.new_context(**o)
        self.ctx.set_default_timeout(15000)
        self.perm = False
        if perm and NAV == 'chromium':   # WebKit de Playwright no conoce clipboard-write (falla al abrir la página)
            try:
                self.ctx.grant_permissions(['clipboard-read', 'clipboard-write']); self.perm = True
            except Exception:
                pass
        self.ctx.add_init_script(INIT); self.ctx.add_init_script(MED)
        self.ctx.add_init_script("window.AJ_ABIERTOS=['num','app','datos','ayuda']")   # v8 (spec 6v8.1 fila 24): Ajustes en grupos que se pliegan; todos abiertos para leer y tocar sus filas
        self.errs, self.urls = [], []
        self._pagina()
        self.base = f'http://{host}:{port}'
        self.W, self.H, self.lang, self.tema = W, H, lang, tema
        if st is not False:
            self.cargar(st if st is not None else estado(lang, tema))

    def _pagina(self):
        self.pg = self.ctx.new_page()
        self.pg.on('pageerror', lambda e: self.errs.append('pageerror: ' + str(e)[:200]))
        self.pg.on('console', lambda m: self.errs.append('console: ' + m.text[:200]) if m.type == 'error' and 'Failed to launch' not in m.text else None)
        if NAV == 'chromium':
            self.cdp = self.ctx.new_cdp_session(self.pg); self.cdp.send('Page.enable')
            self.cdp.on('Page.frameRequestedNavigation', lambda e: self.urls.append((time.monotonic(), e['url'])))
        self.pg.route(re.compile(r'^https://wa\.me/.*'), lambda r: r.fulfill(status=200, body='<html><body>wa</body></html>', content_type='text/html'))
        try:
            self.pg.clock.set_fixed_time(RELOJ)
        except Exception:
            pass

    def pestana(self):
        """Otra pestaña con el mismo teléfono (mismo localStorage). Después de intentar whatsapp://, Chromium sin pantalla deja de pasarle
        teclas y toques a esa pestaña (el aviso del protocolo externo); recargar en la misma no alcanza."""
        try:
            self.pg.close()
        except Exception:
            pass
        self._pagina(); self.abrir_app()

    def cargar(self, st):
        self.pg.goto(self.base + '/manifest.webmanifest')
        self.pg.evaluate("([k,v])=>{localStorage.clear();if(v)localStorage.setItem(k,v)}", [KEY, json.dumps(st, ensure_ascii=False) if st else ''])
        self.abrir_app()

    def abrir_app(self):
        self.pg.goto(self.base + '/index.html')
        self.pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
        if os.environ.get('SABOTAJE') == '1':   # apaga la capa 28 de la v8 (spec 6v8.22): los casos 4 y 7 tienen que fallar
            self.pg.evaluate("()=>{window.__v8LineaFija=false}")
        self.pg.wait_for_timeout(500)
        sk = self.pg.locator('#tourSkip')
        if sk.count() and sk.first.is_visible():
            sk.first.click(); self.pg.wait_for_timeout(300)

    def ev(self, js, arg=None):
        return self.pg.evaluate(js, arg) if arg is not None else self.pg.evaluate(js)

    def ajustes(self):
        """Ajustes: a pantalla completa, o la hoja (en la bienvenida y en Armá tu plan). Cierra antes la hoja que haya."""
        if self.ev("()=>__U.abierta()&&!document.querySelector('#sheetBody .set-rows')"):
            self.ev("()=>{try{closeSheet(true)}catch(e){}}"); self.pg.wait_for_timeout(350)
        if not self.ev("()=>!!document.querySelector('#view .set-scr')||(__U.abierta()&&!!document.querySelector('#sheetBody .set-rows'))"):
            g = self.pg.locator('header [data-action=settings]').first
            if g.is_visible():
                g.click()
            else:   # en Armá tu plan el engranaje no se ve: lo que hace al tocarlo (data-action=settings → shSettings())
                self.ev("()=>shSettings()")
            self.pg.wait_for_timeout(450)
        self.pg.wait_for_function("()=>!!document.querySelector('#view .set-scr')||(__U.abierta()&&!!document.querySelector('#sheetBody .set-rows'))")

    def accion_de_mas(self, a):
        """Respaldo o «Borrar todo»: en la 7.114 están en la hoja «Más»; en la v8 (fila 24), en el grupo «Tus datos» de Ajustes."""
        # v8 · spec 6v8.40 (fila 45): con la capa 67 la fila vive en la pantalla de su grupo; se abre con la fila del grupo (.reac-ir), como una persona
        g = self.ev("(a)=>{const b=document.querySelector('#view .aj-grupo [data-action='+a+']'),g=b&&b.closest('.aj-grupo');return g&&g.querySelector('.reac-ir')?g.dataset.g:null}", a)
        if g:
            sc = self.pantalla(g)
            self.pg.locator(f'{sc} [data-action={a}]').first.click(); return
        v = self.pg.locator(f'#view .aj-grupo [data-action={a}]')
        if v.count():
            v.first.click(); return
        self.pg.locator('#view .set-rows [data-action=more]').click(); self.pg.wait_for_timeout(450)
        self.pg.locator(f'#sheetBody [data-action={a}]').first.click()

    def pantalla(self, g):
        """v8 · spec 6v8.40 (fila 45): con la capa 67, «Preferencias», «Tus datos» y «Ayuda» son pantallas que se abren con su fila (.reac-ir).
        Abre la del grupo g y devuelve dónde están sus filas; sin la capa 67 (o con Ajustes como hoja) devuelve '#view' sin tocar nada."""
        if self.ev("()=>!!document.querySelector('#sheet.open .reac-pant')"):
            return '#sheet.open .reac-pant'
        ir = self.pg.locator(f'#view .aj-grupo[data-g={g}] .reac-ir')
        if not ir.count():
            return '#view'
        ir.first.click(); self.pg.wait_for_timeout(600)
        if not self.ev("()=>__U.abierta()&&!!document.querySelector('#sheet.open .reac-pant')"):
            raise AssertionError('la pantalla «%s» de Ajustes no se abrió (6v8.40)' % g)
        return '#sheet.open .reac-pant'
    def ajustes_no_abre(self):
        """v7.116 · spec 6bx.4: en la bienvenida y en Armá tu plan, lo que hace el engranaje (shSettings()) no abre hoja ni pantalla de Ajustes."""
        self.ev("()=>shSettings()"); self.pg.wait_for_timeout(600)
        return not self.ev("()=>__U.abierta()||!!document.querySelector('#view .set-scr')||!!document.querySelector('#sheetBody .set-rows')")

    def fila_contanos(self, sc='#view'):
        """La última fila de Ajustes, si es «Contanos»; None si no. En la v8 con la capa 67, la última de la pantalla «Ayuda» (6v8.40 punto 4)."""
        if sc == '#view':
            sc = self.pantalla('ayuda')
        self._sc = sc
        f = self.ev("(s)=>__U.filas(s)", sc) or []
        return f[-1] if f and f[-1]['t'] == tx('fb_door', self.lang) else None

    def contanos(self):
        self.ajustes()
        if not self.fila_contanos():
            raise AssertionError('sin la fila «%s» en Ajustes' % tx('fb_door', self.lang))
        sc = self._sc
        self.pg.locator(FILAS if sc == '#view' else f'{sc} .set-rows > *, {sc} .aj-filas > *').last.click(); self.pg.wait_for_timeout(450)
        if not self.ev("()=>__U.abierta()&&!!document.querySelector('#sheetBody textarea')"):
            raise AssertionError('la hoja de «Contanos» no se abrió')

    def tocar(self, k):
        t = tx(k, self.lang)
        ok_ = self.ev("(t)=>{const b=__U.boton(t);if(!b)return false;b.click();return true;}", t)
        if not ok_:
            raise AssertionError('sin el botón «%s»' % t)
        self.pg.wait_for_timeout(120)

    def escribir(self, s):
        self.pg.locator('#sheetBody textarea').first.click()
        self.pg.keyboard.type(s, delay=2)
        self.pg.wait_for_timeout(100)

    def linea(self):
        return self.ev("()=>{const a=document.querySelector('#sheetBody');if(!a)return null;const ps=Array.from(a.querySelectorAll('p,div,span')).filter(e=>__U.vis(e)&&/^Homecoming /.test(__U.N(e.innerText))&&!e.querySelector('p,div'));return ps.length?__U.N(ps[0].innerText):null;}")

    def enviado(self, desde=0):
        """(whatsapp, wame) a los que la página quiso ir después de `desde`: cada uno (t, url) o None."""
        wa = [u for u in self.urls[desde:] if u[1].startswith('whatsapp:')]
        we = [u for u in self.urls[desde:] if u[1].startswith('https://wa.me/')]
        return (wa[0] if wa else None), (we[0] if we else None)

    def cerrar(self):
        try:
            self.ctx.close()
        except Exception:
            pass


def texto_de(url):
    """El parámetro text= tal como va y descodificado; y el teléfono (phone= o la ruta de wa.me)."""
    if not url:
        return None, None, None
    if url.startswith('whatsapp:'):
        q = url.split('?', 1)[1] if '?' in url else ''
        raw = dict(x.split('=', 1) for x in q.split('&') if '=' in x)
        return raw.get('text'), urllib.parse.unquote(raw.get('text', '')), raw.get('phone')
    u = urllib.parse.urlsplit(url)
    raw = dict(x.split('=', 1) for x in u.query.split('&') if '=' in x)
    return raw.get('text'), urllib.parse.unquote(raw.get('text', '')), u.path.strip('/')


def version_sw():
    m = re.findall(r"CACHE\s*=\s*'homecoming-v([^']+)'", leer(SW))
    return m[0] if len(m) == 1 else None


def ok(R, k, cond, info=None):
    R['ok_' + k] = bool(cond)
    if not cond and info is not None:
        R['info_' + k] = info


def sin_errores(R, pags):
    e = [x for p in pags for x in p.errs]
    prev = R.get('ok_sin_errores_de_consola', True)
    ok(R, 'sin_errores_de_consola', prev and not e, tapar(e[:4]) if e else R.get('info_sin_errores_de_consola'))


# ---------------------------------------------------------------- caso 1
def prohibidos(S, ua, plat):
    out = set()

    def rec(x):
        if isinstance(x, bool):
            return
        if isinstance(x, (int, float)):
            if abs(x) >= 1000:
                n = int(round(abs(x)))
                out.update({str(n), f'{n:,}', f'{n:,}'.replace(',', '.'), f'{n:,}'.replace(',', ' ')})
                if x != int(x):
                    out.add(str(x))
        elif isinstance(x, dict):
            for v in x.values():
                rec(v)
        elif isinstance(x, list):
            for v in x:
                rec(v)
    rec(S)
    for k in ('name',):
        if S.get(k):
            out.add(S[k])
    for d in S.get('debts', []) + S.get('yearly', []):
        if d.get('name'):
            out.add(d['name'])
    for p in S.get('payments', []):
        if p.get('date'):
            out.add(p['date'])
    out.update({'₡', 'Mozilla', 'Chrome', 'Headless', 'AppleWebKit', 'Safari', ua})
    if plat:
        out.add(plat)
    return {x for x in out if x}


def linea_esperada(lang, W, H, oscuro):
    # v8: la vista previa lleva «-vistaN» (hoy vista4, Revisión 17 nov; APP_V = caché, spec 6v8.9); al unirse con la v7.116 queda «8.0»
    return re.compile(r'^Homecoming (\d+\.\d+(?:\.\d+)?(?:-vista\d+)?) · %d × %d · %s$' % (W, H, re.escape(tx('fb_night' if oscuro else 'fb_day', lang))))


def caso_1(b, port):
    R = {}
    MSG = '¿Qué es «Tu plan»? No entendí & me perdí en la #2 + la de Deudas, ñ'
    corridas = [('propio', 'es', 'light', None, 390, 844), ('ejemplo', 'en', 'dark', None, 360, 740), ('auto', 'es', 'auto', 'dark', 375, 667)]
    pags = []
    for nom, lang, tema, color, W, H in corridas:
        if nom == 'ejemplo':
            p = Pag(b, port, W, H, tema, lang, st=bienv(lang, tema))   # bienvenida → «Ver con datos de ejemplo», y el nombre aparte
            p.pg.locator('#view [data-action=onb-demo]').first.click(); p.pg.wait_for_timeout(900)
            S = p.ev("()=>JSON.parse(localStorage.getItem('%s'))" % KEY)
            S.update(name='Rosaura', nameAsked=True, lang=lang, theme=tema, toured=True)
            p.cargar(S)
        else:
            p = Pag(b, port, W, H, tema, lang, color=color)
        pags.append(p)
        S = p.ev("()=>JSON.parse(localStorage.getItem('%s'))" % KEY)
        ua, plat = p.ev("()=>[navigator.userAgent,navigator.platform]")
        mal = prohibidos(S, ua, plat)
        ok(R, f'{nom}_hay_datos', S.get('name') == 'Rosaura' and len(S.get('debts', [])) >= 1 and any(isinstance(S.get(k), (int, float)) and S[k] >= 1000 for k in ('salary', 'budget')),
           {'deudas': len(S.get('debts', []))})
        p.contanos()
        vis = p.linea()
        rx = linea_esperada(lang, W, H, tema == 'dark' or color == 'dark')
        ok(R, f'{nom}_linea_visible_formato', bool(vis and rx.match(vis)), vis)
        p.pg.set_viewport_size({'width': W, 'height': H - 280})   # el teclado achica el alto: la línea es la de al abrir
        p.pg.wait_for_timeout(300)
        p.escribir(MSG)
        n0 = len(p.urls); t0 = time.monotonic()
        p.tocar('fb_wa'); p.pg.wait_for_timeout(2300)
        wa, we = p.enviado(n0)
        esperado = MSG + '\n\n' + (vis or '')
        for k, u in (('whatsapp', wa), ('wame', we)):
            raw, txt, _ = texto_de(u[1] if u else None)
            ok(R, f'{nom}_{k}_existe', u is not None)
            ok(R, f'{nom}_{k}_texto_exacto', txt == esperado, tapar({'va': txt, 'esperado': esperado}) if u else None)
            enc = p.ev("(s)=>encodeURIComponent(s)", esperado) if u else None
            ok(R, f'{nom}_{k}_encodeURIComponent', raw is not None and raw == enc)
            fuera = sorted(x for x in mal if txt and x in txt and x not in MSG)
            ok(R, f'{nom}_{k}_sin_datos', u is not None and not fuera, tapar(fuera[:6]))
        ok(R, f'{nom}_whatsapp_primero_wame_a_1_5s', bool(wa and we and wa[0] < we[0] and 1.2 <= we[0] - wa[0] <= 2.2),
           [round(wa[0] - t0, 2) if wa else None, round(we[0] - t0, 2) if we else None])
        p.cerrar()
    # si la página se fue (perdió el foco), no hay wa.me
    p = Pag(b, port); pags.append(p); p.contanos(); p.escribir('Hola')
    n0 = len(p.urls)
    p.ev("(t)=>{__U.boton(t).click();window.dispatchEvent(new Event('blur'));}", tx('fb_wa', 'es')); p.pg.wait_for_timeout(2300)
    wa, we = p.enviado(n0)
    ok(R, 'sin_wame_si_perdio_el_foco', wa is not None and we is None, [wa is not None, we is not None])
    p.cerrar()
    sin_errores(R, pags)
    return R


# ---------------------------------------------------------------- caso 2
HOSTS = ('127.0.0.1', 'homecoming.test', 'beta.homecoming.test')


def caso_2(b, port):
    R = {}
    s = leer(HTML)
    ok(R, 'constante_BETA_true_una_vez', len(re.findall(r'const BETA=true\b', s)) == 1, len(re.findall(r'\bBETA\s*=', s)))
    main, como = copia_main()
    R['info_main'] = como
    pags = []
    accion = None
    # control: con BETA=true, la fila está en las tres direcciones (también en la que parece main)
    for h in HOSTS:
        p = Pag(b, port, host=h); pags.append(p); p.ajustes()
        f = p.fila_contanos()
        ok(R, f'control_beta_fila_en_{h}', f is not None and f['sub'] == tx('fb_door_sub', 'es'), f)
        if f:
            accion = f['a']
        p.cerrar()
    ok(R, 'main_existe', main is not None, como)
    if not main:
        sin_errores(R, pags); return R
    pm = servir(main)
    ok(R, 'main_solo_cambia_BETA', leer(main).replace('const BETA=false', 'const BETA=true', 1) == s or como == 'U4_MAIN')
    accion = accion or 'fb-sheet'
    for h in HOSTS:
        for lang in ('es', 'en'):
            nombre, sub = tx('fb_door', lang), tx('fb_door_sub', lang)
            # Ajustes a pantalla completa
            p = Pag(b, pm, host=h, lang=lang); pags.append(p); p.ajustes()
            f = p.ev("(s)=>__U.filas(s)", '#view') or []
            txt = p.ev("()=>__U.N(document.getElementById('view').innerText)")
            ok(R, f'main_{h}_{lang}_pantalla_sin_fila', len(f) > 3 and f[-1]['t'] != nombre and sub not in txt and not any(x['a'] == accion for x in f),
               [x['t'] for x in f[-2:]])
            # su acción no abre nada
            p.ev("(a)=>{const x=document.createElement('button');x.dataset.action=a;x.id='u4x';x.textContent='x';document.getElementById('view').appendChild(x);}", accion)
            p.pg.locator('#u4x').click(); p.pg.wait_for_timeout(500)
            ok(R, f'main_{h}_{lang}_accion_no_abre', not p.ev("()=>__U.abierta()||!!document.querySelector('textarea')"))
            p.cerrar()
            # v7.116 · spec 6bx.4: desde la bienvenida Ajustes no abre (antes era una hoja con sus filas); sin Ajustes no hay fila
            p = Pag(b, pm, host=h, lang=lang, st=bienv(lang)); pags.append(p)
            ok(R, f'main_{h}_{lang}_bienvenida_ajustes_no_abre', p.ajustes_no_abre())
            p.cerrar()
        # desde Armá tu plan (ES): igual (6bx.4)
        p = Pag(b, pm, host=h); pags.append(p)
        p.ev("()=>wizOpen()"); p.pg.wait_for_timeout(500)
        ok(R, f'main_{h}_arma_ajustes_no_abre', p.ajustes_no_abre())
        p.cerrar()
    # con BETA=true tampoco se abre Ajustes en la bienvenida ni en Armá tu plan (6bx.4; antes eran los controles «con fila»)
    p = Pag(b, port, st=bienv()); pags.append(p)
    ok(R, 'beta_bienvenida_ajustes_no_abre', p.ajustes_no_abre())
    p.cerrar()
    p = Pag(b, port); pags.append(p); p.ev("()=>wizOpen()"); p.pg.wait_for_timeout(500)
    ok(R, 'beta_arma_ajustes_no_abre', p.ajustes_no_abre())
    p.cerrar()
    # control: el mismo botón puesto a mano sí abre la hoja con BETA=true (así «no abre nada» con BETA=false dice algo)
    p = Pag(b, port); pags.append(p); p.ajustes()
    p.ev("(a)=>{const x=document.createElement('button');x.dataset.action=a;x.id='u4x';x.textContent='x';document.getElementById('view').appendChild(x);}", accion)
    p.pg.locator('#u4x').click(); p.pg.wait_for_timeout(500)
    ok(R, 'control_beta_accion_abre', p.ev("()=>__U.abierta()&&!!document.querySelector('#sheetBody textarea')"))
    p.cerrar()
    sin_errores(R, pags)
    return R


# ---------------------------------------------------------------- caso 3
def caso_3(b, port):
    R = {}
    v = version_sw()
    ok(R, 'cache_legible', v is not None)
    p = Pag(b, port); p.contanos()
    vis = p.linea()
    ok(R, 'linea_con_la_version_del_cache', bool(v and vis and vis.startswith(f'Homecoming {v} · ')), [vis, v])
    sin_errores(R, [p]); p.cerrar()
    return R


# ---------------------------------------------------------------- caso 4
def caso_4(b, port):
    """Spec 6v8.22 (Wil, 14 nov 16:38:41Z, «Sí, así»): ya no hay «Quitar esta línea» (fb_auto_off). La línea va siempre con el mensaje,
    copiado y en la URL, aunque algo llame a fbOffNow() (lo que hacía el botón). El aviso fb_auto y la línea se ven. Antes (v7.112) este
    caso probaba que el botón la quitaba; esa regla cambió. SABOTAJE=1 apaga la capa 28 (window.__v8LineaFija=false) y tiene que fallar."""
    R = {}
    MSG = 'No sé qué es la línea'
    p = Pag(b, port); p.contanos()
    vis = p.linea()
    ok(R, 'antes_se_ve_la_frase_y_la_linea', vis is not None and tx('fb_auto', 'es') in p.ev("()=>__U.N(document.getElementById('sheetBody').innerText)"), vis)
    ok(R, 'sin_boton_quitar_esta_linea', p.ev("(x)=>!__U.boton(x)&&!document.querySelector('#sheetBody [data-action=\"fb-off\"]')", tx('fb_auto_off', 'es')))
    p.escribir(MSG)
    p.ev("()=>{try{fbOffNow()}catch(e){}}"); p.pg.wait_for_timeout(200)   # lo que hacía el botón: ya no quita nada
    t = p.ev("()=>__U.N(document.getElementById('sheetBody').innerText)")
    ok(R, 'sigue_la_frase_y_la_linea', p.linea() == vis and vis is not None and tx('fb_auto', 'es') in t, t[-160:])
    esperado = MSG + '\n\n' + (vis or '')
    p.tocar('fb_copy'); p.pg.wait_for_timeout(400)
    cp = p.ev("()=>navigator.clipboard.readText()") if p.perm else None
    ok(R, 'copiado_con_la_linea', cp == esperado, tapar({'va': cp, 'esperado': esperado}))
    n0 = len(p.urls)
    p.ev("(t)=>{__U.boton(t).click();window.dispatchEvent(new Event('blur'));}", tx('fb_wa', 'es')); p.pg.wait_for_timeout(600)
    wa, _ = p.enviado(n0)
    _, txt, _ = texto_de(wa[1] if wa else None)
    ok(R, 'url_con_la_linea', wa is not None and txt == esperado, tapar({'va': txt, 'esperado': esperado}))
    # al abrir la hoja otra vez, sigue
    p.pestana(); p.contanos()
    ok(R, 'esta_al_abrir_otra_vez', p.linea() is not None)
    sin_errores(R, [p]); p.cerrar()
    return R


# ---------------------------------------------------------------- caso 5
def caso_5(b, port):
    R = {}
    p = Pag(b, port)
    fb = lambda: p.ev("(k)=>localStorage.getItem(k)", FBKEY)
    cuadro = lambda: p.ev("()=>{const x=document.querySelector('#sheetBody textarea');return x?x.value:null}")
    p.contanos(); p.escribir('Borra')
    ok(R, 'se_guarda_con_cada_letra', fb() == 'Borra', tapar(fb()))
    p.escribir('dor uno')
    s_main = p.ev("(k)=>localStorage.getItem(k)", KEY) or ''
    ok(R, 'fuera_de_S', fb() == 'Borrador uno' and 'Borrador' not in s_main)
    # fuera del archivo de respaldo
    p.ajustes()
    try:
        with p.pg.expect_download(timeout=8000) as dl:
            p.accion_de_mas('backup')
        arch = leer(dl.value.path())
        ok(R, 'fuera_del_respaldo', 'Borrador' not in arch and len(arch) > 100)
    except Exception as e:
        ok(R, 'fuera_del_respaldo', False, str(e)[:120])
    # sobrevive a recargar
    p.abrir_app()
    if cuadro() is None:
        p.contanos()
    ok(R, 'sobrevive_a_recargar', cuadro() == 'Borrador uno' and fb() == 'Borrador uno', tapar([cuadro(), fb()]))
    # «Copiar» lo borra; lo escrito sigue; escribir otra vez lo guarda
    p.tocar('fb_copy'); p.pg.wait_for_timeout(500)
    cp = p.ev("()=>navigator.clipboard.readText()") if p.perm else None
    ok(R, 'copiar_copia_todo', bool(cp) and re.match(r'^Borrador uno\n\nHomecoming \S+ · 390 × 844 · día$', cp) is not None, tapar(cp))
    ok(R, 'copiar_avisa', tx('fb_copied', 'es') in p.ev("()=>__U.N(document.body.innerText)"))
    ok(R, 'copiar_lo_borra', fb() is None, tapar(fb()))
    ok(R, 'copiar_deja_el_texto_en_el_cuadro', cuadro() == 'Borrador uno')
    p.escribir(' dos')
    ok(R, 'escribir_despues_de_copiar_lo_guarda', fb() == 'Borrador uno dos', tapar(fb()))
    # «Abrir WhatsApp» lo borra; lo escrito sigue; escribir otra vez lo guarda
    p.ev("(t)=>{__U.boton(t).click();window.dispatchEvent(new Event('blur'));}", tx('fb_wa', 'es')); p.pg.wait_for_timeout(400)
    ok(R, 'whatsapp_lo_borra', fb() is None, tapar(fb()))
    ok(R, 'whatsapp_deja_el_texto_en_el_cuadro', cuadro() == 'Borrador uno dos')
    p.ev("()=>document.querySelector('#sheetBody textarea').focus()"); p.pg.keyboard.insert_text(' tres'); p.pg.wait_for_timeout(150)
    ok(R, 'escribir_despues_de_whatsapp_lo_guarda', fb() == 'Borrador uno dos tres', tapar(fb()))
    # «Borrar todo» lo borra (otra pestaña del mismo teléfono: la de whatsapp:// ya no recibe toques)
    p.pestana()
    ok(R, 'antes_de_borrar_todo_esta', fb() == 'Borrador uno dos tres')
    p.ajustes(); p.accion_de_mas('reset'); p.pg.wait_for_timeout(400)
    p.pg.locator('#confirmYes').click(); p.pg.wait_for_timeout(800)
    ok(R, 'borrar_todo_borro_los_datos', 'Rosaura' not in (p.ev("(k)=>localStorage.getItem(k)", KEY) or ''))
    ok(R, 'borrar_todo_lo_borra', fb() is None, tapar(fb()))
    p.abrir_app()
    ok(R, 'borrar_todo_y_recargar_sigue_sin', fb() is None)
    p.cerrar()
    # vacío: solo espacios
    q = Pag(b, port); q.contanos(); q.escribir('   ')
    if q.perm:
        q.ev("()=>navigator.clipboard.writeText('antes')")
    q.ev("()=>{window.__shk=[]}")
    q.tocar('fb_copy'); q.pg.wait_for_timeout(400)
    s2 = q.ev("()=>window.__shk.filter(x=>x.tag==='TEXTAREA').length")
    aviso2 = tx('fb_empty', 'es') in q.ev("()=>__U.N(document.body.innerText)")
    cp = q.ev("()=>navigator.clipboard.readText()") if q.perm else 'antes'
    q.pg.wait_for_timeout(2600); q.ev("()=>{window.__shk=[]}")
    n0 = len(q.urls)
    q.tocar('fb_wa'); q.pg.wait_for_timeout(1900)
    wa, we = q.enviado(n0)
    s1 = q.ev("()=>window.__shk.filter(x=>x.tag==='TEXTAREA').length")
    aviso1 = tx('fb_empty', 'es') in q.ev("()=>__U.N(document.body.innerText)")
    ok(R, 'vacio_no_abre_ni_copia', wa is None and we is None and cp == 'antes', [wa is not None, we is not None, tapar(cp)])
    ok(R, 'vacio_sacude_y_avisa', s1 >= 1 and s2 >= 1 and aviso1 and aviso2, [s1, s2, aviso1, aviso2])
    sin_errores(R, [p, q]); q.cerrar()
    return R


# ---------------------------------------------------------------- caso 6
def control_input(R, p, n, rm):
    """El control: «Cómo te llamo» (#sName, input con maxlength=30 de antes) corta y sigue sacudiéndose."""
    pg = p.pg
    p.ajustes(); pg.locator('#view [data-action=set-f][data-k=name]').first.click()   # «Cómo te llamo»: la primera fila en la 7.114; en la v8 está en «Preferencias» (fila 24); pg.wait_for_timeout(450)
    inp = pg.locator('#sName')
    if not inp.count():
        ok(R, f'control_{n}_input_existe', False, 'sin #sName'); return
    ml = p.ev("()=>document.getElementById('sName').maxLength")
    inp.fill('n' * ml); inp.focus(); pg.keyboard.press('End'); p.ev("()=>{window.__shk=[]}")
    pg.keyboard.type('x'); pg.wait_for_timeout(80)
    si = p.ev("()=>window.__shk.filter(x=>x.id==='sName')")
    Li = p.ev("()=>document.getElementById('sName').value.length")
    if rm == 'no-preference':
        ok(R, 'control_input_sacude_con_animacion', ml > 0 and Li == ml and len(si) >= 1 and all(x['anim'] not in ('none', '') for x in si), [ml, Li, si[:1]])
    else:
        ok(R, 'control_input_corta_sin_animacion', ml > 0 and Li == ml and all(x['anim'] in ('none', '') for x in si), [ml, Li, si[:1]])
    p.ev("()=>{try{closeSheet(true)}catch(e){}}"); pg.wait_for_timeout(300)


def caso_6(b, port):
    R = {}
    pags = []
    for rm in ('no-preference', 'reduce'):
        n = 'anim' if rm == 'no-preference' else 'reducir'
        p = Pag(b, port, rm=rm); pags.append(p); pg = p.pg
        control_input(R, p, n, rm)   # primero el control, para que se vea aunque el cuadro no esté
        try:
            p.contanos()
        except Exception as e:
            ok(R, f'{n}_textarea_existe', False, str(e)[:100]); continue
        ta = pg.locator('#sheetBody textarea').first
        ok(R, f'{n}_textarea_maxlength_1000', p.ev("()=>document.querySelector('#sheetBody textarea').maxLength") == 1000)
        # escribir la 1.001
        ta.fill('a' * 999); ta.focus(); pg.keyboard.press('End'); p.ev("()=>{window.__shk=[]}")
        pg.keyboard.type('b'); pg.wait_for_timeout(50)
        sk0 = p.ev("()=>window.__shk.filter(x=>x.tag==='TEXTAREA').length")
        pg.keyboard.type('c'); pg.wait_for_timeout(80)
        L = p.ev("()=>document.querySelector('#sheetBody textarea').value.length")
        sk = p.ev("()=>window.__shk.filter(x=>x.tag==='TEXTAREA')")
        ok(R, f'{n}_escribir_corta_en_1000', L == 1000, L)
        ok(R, f'{n}_la_1000_no_sacude', sk0 == 0, sk0)
        # un Enter de más
        pg.wait_for_timeout(500); ta.fill('a' * 999); ta.focus(); pg.keyboard.press('End'); pg.keyboard.press('Enter'); p.ev("()=>{window.__shk=[]}")
        L2 = p.ev("()=>document.querySelector('#sheetBody textarea').value.length")
        pg.keyboard.press('Enter'); pg.wait_for_timeout(80)
        L3 = p.ev("()=>document.querySelector('#sheetBody textarea').value.length")
        sk2 = p.ev("()=>window.__shk.filter(x=>x.tag==='TEXTAREA')")
        ok(R, f'{n}_enter_cuenta_uno_y_corta', L2 == 1000 and L3 == 1000, [L2, L3])
        # pegar 1.001
        pg.wait_for_timeout(500); ta.fill(''); p.ev("()=>{window.__shk=[]}")
        pegado = False
        if p.perm:
            try:
                p.ev("()=>navigator.clipboard.writeText('z'.repeat(1001))"); ta.focus(); pg.keyboard.press('ControlOrMeta+V'); pg.wait_for_timeout(120)
                pegado = True
            except Exception as e:
                R[f'info_{n}_pegar'] = str(e)[:100]
        L4 = p.ev("()=>document.querySelector('#sheetBody textarea').value.length")
        sk4 = p.ev("()=>window.__shk.filter(x=>x.tag==='TEXTAREA')")
        ok(R, f'{n}_pegar_corta_en_1000', pegado and L4 == 1000, [pegado, L4])
        if rm == 'no-preference':
            ok(R, 'anim_escribir_sacude_con_animacion', len(sk) >= 1 and all(x['anim'] not in ('none', '') for x in sk), sk[:2])
            ok(R, 'anim_enter_sacude_con_animacion', len(sk2) >= 1 and all(x['anim'] not in ('none', '') for x in sk2), sk2[:2])
            ok(R, 'anim_pegar_sacude_con_animacion', len(sk4) >= 1 and all(x['anim'] not in ('none', '') for x in sk4), sk4[:2])
        else:
            todos = sk + sk2 + sk4
            ok(R, 'reducir_sin_animacion', all(x['anim'] in ('none', '') for x in todos), todos[:3])
            R['info_reducir_clase_shake'] = len(todos)
    sin_errores(R, pags)
    for p in pags:
        p.cerrar()
    return R


# ---------------------------------------------------------------- caso 7
TAM = ((320, 568), (360, 640), (390, 844))


def caso_7(b, port):
    R = {}
    pags = []
    malos = {}
    for W, H in TAM:
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                c = f'{W}_{tema}_{lang}'
                p = Pag(b, port, W, H, tema, lang); pags.append(p); pg = p.pg
                p.ajustes()
                sc = p.pantalla('ayuda')   # v8 · 6v8.40: con la capa 67, «Contanos» es la última fila de la pantalla «Ayuda»
                f = p.ev("(s)=>__U.filas(s)", sc) or []
                orden = len(f) >= 2 and f[-1]['t'] == tx('fb_door', lang) and f[-1]['sub'] == tx('fb_door_sub', lang) and f[-2]['a'] == 'more'
                fila = p.ev("(sc)=>{const l=document.querySelectorAll(sc+' .set-rows > *, '+sc+' .aj-filas > *');const e=l[l.length-1];if(!e)return null;const a=e.getBoundingClientRect();"
                            "const sin=a.bottom<=innerHeight+0.5;const t=__U.tocable(e);return {sin_desplazar:sin,...t,fuera:__U.fuera(e,0,innerWidth),doc:document.documentElement.scrollWidth};}", sc)
                bien_f = bool(fila and fila['dentro'] and fila['encima'] and not fila['fuera'] and fila['doc'] <= W)
                ok(R, c + '_fila', orden and bien_f)
                if not orden or not bien_f:
                    malos[c + '_fila'] = {'orden': orden, 'fila': fila, 'ult': f[-2:] if f else None}
                if W == 320 and fila and not fila['sin_desplazar']:
                    R[f'info_{c}_fila_pide_desplazar'] = True
                try:
                    pg.locator(FILAS if sc == '#view' else f'{sc} .set-rows > *, {sc} .aj-filas > *').last.click(); pg.wait_for_timeout(500)
                    abierta = p.ev("()=>__U.abierta()&&!!document.querySelector('#sheetBody textarea')")
                except Exception:
                    abierta = False
                if not abierta:
                    malos[c + '_hoja'] = 'no abre'; ok(R, c + '_hoja', False); continue
                h = p.ev("""(T)=>{const B=document.getElementById('sheetBody'),S=document.getElementById('sheet');const sr=S.getBoundingClientRect();
                  const L=Math.max(0,sr.left),Rr=Math.min(innerWidth,sr.right);const out={fuera:__U.fuera(B,L,Rr),doc:document.documentElement.scrollWidth,btn:{}};
                  for(const k of ['fb_wa','fb_copy','ob_back']){const b=__U.boton(T[k]);out.btn[k]=b?__U.tocable(b):null;}
                  out.sin_quitar=!__U.boton(T.fb_auto_off)&&!B.querySelector('[data-action="fb-off"]');
                  const ta=B.querySelector('textarea');out.ta=ta?__U.tocable(ta):null;
                  const h3=B.querySelector('h3');out.h3=h3?__U.N(h3.innerText):null;
                  const seq=[];const want=[T.fb_h,T.fb_q,'TEXTAREA',T.fb_hint,T.fb_auto,'LINEA',T.fb_wa,T.fb_copy,T.ob_back];
                  for(const e of B.querySelectorAll('*')){if(!__U.vis(e))continue;const t=e.tagName==='TEXTAREA'?'TEXTAREA':(/^Homecoming /.test(__U.N(e.innerText))&&!e.children.length?'LINEA':__U.N(e.innerText));
                    if(want.includes(t)&&(e.tagName==='TEXTAREA'||!Array.from(e.children).some(x=>__U.N(x.innerText)===t))&&seq[seq.length-1]!==t)seq.push(t);}
                  out.orden=JSON.stringify(seq)===JSON.stringify(want)?true:seq;
                  const ln=Array.from(B.querySelectorAll('*')).find(e=>__U.vis(e)&&!e.children.length&&/^Homecoming /.test(__U.N(e.innerText)));
                  out.linea=ln?__U.N(ln.innerText):null;out.gris=ln?getComputedStyle(ln).color===__U.color('var(--muted)'):false;
                  out.normal=sr.top>2;return out;}""",
                          {**{k: tx(k, lang) for k in TX}, 'ob_back': p.ev("(l)=>I18N[l].ob_back", lang)})
                rx = linea_esperada(lang, W, H, tema == 'dark')
                bien_h = (not h['fuera'] and h['doc'] <= W and all(v and v['dentro'] and v['encima'] for v in h['btn'].values()) and h['sin_quitar'] and h['ta'] and h['ta']['dentro']
                          and h['h3'] == tx('fb_h', lang) and h['orden'] is True and h['linea'] and rx.match(h['linea']) and h['gris'] and h['normal'])
                ok(R, c + '_hoja', bien_h)
                if not bien_h:
                    malos[c + '_hoja'] = h
                p.cerrar()
    if malos:
        R['info_lo_que_no_cabe'] = tapar(dict(list(malos.items())[:3]))
    R['info_corridas'] = len(TAM) * 4
    sin_errores(R, pags)
    return R


# ---------------------------------------------------------------- caso 8
def caso_8(b, port):
    R = {}
    ok(R, 'la_tabla_del_spec_tiene_14', len(TX) == 14, sorted(TX))
    p = Pag(b, port)
    I = p.ev("()=>({es:I18N.es,en:I18N.en})")
    for k, (es, en) in sorted(TX.items()):
        if k == 'fb_wa_note':   # la nota de v7.112: «no entran … ni fb_wa_note» (no se publica hasta probarlo): falta en los dos, o está en los dos
            ok(R, k + '_en_los_dos_o_en_ninguno', (k in I['es']) == (k in I['en']) and (k not in I['es'] or (norm(I['es'][k]) == norm(es) and norm(I['en'][k]) == norm(en))))
            continue
        ok(R, f'{k}', norm(I['es'].get(k)) == norm(es) and norm(I['en'].get(k)) == norm(en), [I['es'].get(k), I['en'].get(k)])
    a, c = set(I['es']), set(I['en'])
    ok(R, 'todas_las_claves_en_los_dos', a == c, {'solo_es': sorted(a - c)[:6], 'solo_en': sorted(c - a)[:6]})
    # fb_wa_note no se ve en la hoja (ES y EN)
    for lang in ('es', 'en'):
        q = Pag(b, port, lang=lang)
        try:
            q.contanos(); t = q.ev("()=>__U.N(document.getElementById('sheetBody').innerText)")
        except Exception as e:
            t = None; R[f'info_{lang}_hoja'] = str(e)[:100]
        ok(R, f'{lang}_fb_wa_note_no_se_ve', t is not None and tx('fb_wa_note', lang) not in t)
        sin_errores(R, [q]); q.cerrar()
    sin_errores(R, [p]); p.cerrar()
    return R


# ---------------------------------------------------------------- número y APP_V
def caso_numero(b, port):
    R = {}
    m = re.findall(r"var PHONE\s*=\s*'(\d+)'", leer(ENCUESTA))
    ok(R, 'encuesta_tiene_PHONE', len(m) == 1, len(m))
    ph = m[0] if m else None
    p = Pag(b, port); p.contanos(); p.escribir('Hola')
    n0 = len(p.urls); p.tocar('fb_wa'); p.pg.wait_for_timeout(2300)
    wa, we = p.enviado(n0)
    _, _, a = texto_de(wa[1] if wa else None)
    _, _, w = texto_de(we[1] if we else None)
    ok(R, 'whatsapp_phone_igual_a_encuesta', bool(ph) and a == ph, {'hay': a is not None, 'mismo_largo': bool(a and ph and len(a) == len(ph))})
    ok(R, 'wame_igual_a_encuesta', bool(ph) and w == ph, {'hay': w is not None, 'mismo_largo': bool(w and ph and len(w) == len(ph))})
    sin_errores(R, [p]); p.cerrar()
    return R


def caso_appv(b, port):
    R = {}
    m = re.findall(r"const APP_V\s*=\s*'([^']*)'", leer(HTML))
    v = version_sw()
    ok(R, 'APP_V_una_vez', len(m) == 1, len(m))
    ok(R, 'APP_V_igual_a_CACHE_sin_v', len(m) == 1 and v is not None and m[0] == v, [m[:1], v])
    p = Pag(b, port)
    pv = p.ev("()=>{try{return APP_V}catch(e){return null}}")
    ok(R, 'la_pagina_tiene_APP_V', pv is not None and pv == v, [pv, v])
    sin_errores(R, [p]); p.cerrar()
    return R


FN = {'1': caso_1, '2': caso_2, '3': caso_3, '4': caso_4, '5': caso_5, '6': caso_6, '7': caso_7, '8': caso_8, 'numero': caso_numero, 'appv': caso_appv}


def main():
    desconocidos = [x for x in SOLO if x not in CASOS]
    corre = [c for c in CASOS if not SOLO or c in SOLO]
    if NAV != 'chromium':
        corre = [c for c in corre if c == '6']
    out = {'html': os.path.relpath(HTML, REPO) if HTML.startswith(REPO) else HTML, 'sw': os.path.basename(os.path.dirname(SW)) + '/sw.js',
           'navegador': NAV, 'letra': os.environ.get('FONTCONFIG_FILE', 'la del contenedor'), 'solo': SOLO}
    print(json.dumps(out, ensure_ascii=False))
    res = {}
    if desconocidos or not corre:
        print(json.dumps({'ok_solo_nombra_casos': False, 'info_desconocidos': desconocidos, 'casos': CASOS}, ensure_ascii=False))
        assert False, 'SOLO no nombra ningún caso que exista: %s' % desconocidos
    port = servir(HTML)
    with sync_playwright() as p:
        if NAV == 'webkit':
            b = p.webkit.launch()
        else:
            b = p.chromium.launch(executable_path=CHROME, args=['--host-resolver-rules=MAP *.test 127.0.0.1'])
        for c in corre:
            try:
                R = FN[c](b, port)
            except Exception as e:
                R = {'ok_corre': False, 'info_error': tapar(str(e).splitlines()[0][:300]), 'info_traza': tapar(['%s:%d' % (f.name, f.lineno) for f in traceback.extract_tb(e.__traceback__) if f.filename == os.path.abspath(__file__)])}
            res[c] = R
            print(json.dumps({'caso': c, **R}, ensure_ascii=False, default=str))
        b.close()
    mal = {c: [k for k, v in R.items() if k.startswith('ok_') and not v] for c, R in res.items()}
    mal = {c: v for c, v in mal.items() if v or not any(k.startswith('ok_') for k in res[c])}
    print(json.dumps({'resumen': {c: (not mal.get(c)) for c in res}, 'fallan': mal}, ensure_ascii=False))
    assert not mal, 'fallan: %s' % mal


if __name__ == '__main__':
    main()
