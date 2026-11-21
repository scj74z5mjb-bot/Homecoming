"""v762test.py · pruebas de la v7.62 escritas SOLO desde el spec (U1 «La beta en una rama aparte…»: pruebas 4 y 4b; U3 «No perder datos»: pruebas 1 a 10).
Las 11 y 12 de U3 y la 7 de U1 son de una persona (iPhone de Wilmer, Android prestado): no se escriben.
Regla 12: quien escribió esto no leyó el código de la v7.62. De la app solo se usa lo que ya existía en v7.61 para PREPARAR (data-action de Ajustes,
«Ya pagué», «Borrar todo», el respaldo con servidor/local.mjs, como synctest.py y lista6l/l30.py); lo nuevo se busca por las claves del diccionario
que da el spec (inst_card, inst_how, inst_card_and, inst_android, bk_card, bk_btn; name_later y sheet_ok ya existen) y por el estado nuevo del
spec (S.bkAt, S.nudge = {inst, bk}).

Uso:  CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v762test.py [carpeta-de-la-app]    (o APP=carpeta)
      SOLO=u3-5 python v762test.py            uno o varios (SOLO=u1-4b,u3-8)
      desde pruebas/, también con FONTCONFIG_FILE=$PWD/letra-angosta.conf (u3-10 y u1-4 miden)
Reloj fijo: viernes 2 de octubre de 2026, 10:00 en Costa Rica (los días de las tarjetas se cuentan desde ahí).
Cada caso imprime un JSON. Claves «ok_*»: deben ser verdaderas; «ok_control_*»: la parte que demuestra que el caso puede fallar (la tarjeta sí sale,
el pedido sí sale con el respaldo encendido, el dato sí estaba antes de borrar); «info_*»: solo se leen; «errores*»: vacíos. Termina con assert.

El interruptor del respaldo (U1, «Pruebas que necesitan el respaldo encendido»): la app trae `const SW_RESPALDO=window.HC_RESPALDO===true;`.
Las partes que necesitan el respaldo ponen `window.HC_RESPALDO=true` con add_init_script antes de cargar; u1-4 y la primera parte de u1-4b corren sin esa línea.

Con v7.61 (16 oct): fallan u1-4, u1-4b, u3-1 a u3-7 y u3-10 (lo nuevo no existe); pasan u3-8 y u3-9 (negativas), con las dos letras.
16 oct (tarde), 3A: restaurar un archivo NO toma su `nudge` (se queda el del teléfono que restaura, o ausente); `bkAt` sí entra. u3-7 y u3-7b lo prueban así
(con el spec anterior esperaban lo contrario); el `nudge` roto o futuro del archivo se sigue descartando (okFile, regla 6), y lo guardado con fechas futuras también.
Para ver que cada caso puede fallar, se corrió además contra una maqueta de la v7.62 hecha fuera del repo (pasa entera) y contra 18 mutaciones de esa
maqueta, una por cada «Se rompe si…»: cada una tumbó su caso.

Supuestos (lo que el spec no fija): las fechas se escriben 'YYYY-MM-DD' (se acepta cualquier ISO que empiece así); «con una deuda» = S.debts no vacío;
la tarjeta de Android vuelve en cualquier carga posterior en Hoy (la prueba 4 pide «día 30 sí» sin volver a armar el plan); «Ya pagué» sin desplazar
se exige a 320×568 (a 360×740 y 390×844 solo se anota); «encima» = lo que hay en el centro del texto de la tarjeta es la tarjeta (elementFromPoint).
"""
import asyncio, datetime, json, os, re, subprocess, sys, tempfile, traceback
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lista6l'))
from _comun import (APP, BASE, CHROME, FUENTE, KEY_POR_DEFECTO, AQUI, _puerto, abrir_ajustes, abrir_armar_plan, anotar_wiz, bienvenida,  # noqa: E402
                    cerrar_recorrido, deuda, esperar, estado, ir, limpio, terminar_wiz)
from playwright.async_api import async_playwright  # noqa: E402

RELOJ = '2026-10-02T10:00:00-06:00'
HOY = '2026-10-02'
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))


def dia(n, hora='10:00:00'):
    """El reloj n días después del 2 de octubre de 2026 (n puede ser negativo); devuelve (reloj para clock.install, fecha 'YYYY-MM-DD')."""
    f = (datetime.date(2026, 10, 2) + datetime.timedelta(days=n)).isoformat()
    return f'{f}T{hora}-06:00', f


def fecha(n):
    return dia(n)[1]


# ---------------------------------------------------------------- agentes de usuario (U3 regla 1 y 2)
_IOS = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko)'
UA = {
    'iphone_safari': _IOS + ' Version/17.5 Mobile/15E148 Safari/604.1',
    'iphone_chrome': _IOS + ' CriOS/126.0.6478.54 Mobile/15E148 Safari/604.1',
    'iphone_firefox': _IOS + ' FxiOS/127.0 Mobile/15E148 Safari/605.1.15',
    'iphone_edge': _IOS + ' EdgiOS/126.0.2592.56 Version/17.0 Mobile/15E148 Safari/604.1',
    'iphone_opera': _IOS + ' OPiOS/16.0.14.122053 Mobile/15E148 Safari/9537.53',
    'iphone_instagram': _IOS + ' Mobile/15E148 Instagram 337.0.3.23.54 (iPhone14,5; iOS 17_5; es_CR; es; scale=3.00; 1170x2532; 615263578)',
    'iphone_facebook': _IOS + ' Mobile/15E148 [FBAN/FBIOS;FBAV/470.0.0.43.109;FBBV/612345678;FBDV/iPhone14,5;FBMD/iPhone;FBSN/iOS;FBSV/17.5;FBSS/3;FBID/phone;FBLC/es_LA;FBOP/5]',
    'android': 'Mozilla/5.0 (Linux; Android 14; SM-A146M) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36',
    'ipad_como_mac': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Safari/605.1.15',
}
# computadora: el agente de Chromium sin tocar (ni iPhone ni Android): sin tarjeta de instalar; sirve para mirar solo la de copia

# ---------------------------------------------------------------- simulaciones (antes de cargar, con add_init_script)
RESPALDO_ON = "window.HC_RESPALDO=true;"
# instalada (U3 regla 1): matchMedia('(display-mode: standalone)').matches || navigator.standalone === true. Se simula cada mitad por separado.
STANDALONE_MM = r"""(()=>{const mm=window.matchMedia.bind(window);window.matchMedia=function(q){if(/display-mode\s*:\s*standalone/.test(String(q))){
  return {matches:true,media:String(q),onchange:null,addListener(){},removeListener(){},addEventListener(){},removeEventListener(){},dispatchEvent(){return false}}}return mm(q)};})();"""
STANDALONE_NAV = "Object.defineProperty(Navigator.prototype,'standalone',{get:()=>true,configurable:true});"
# beforeinstallprompt sintético con prompt() espía; se dispara al terminar de cargar, como lo hace Chrome en Android. appinstalled: window.__appinstalled()
BIP = r"""(()=>{window.__bip={fired:0,prompts:0};
  window.__fireBIP=()=>{const e=new Event('beforeinstallprompt',{cancelable:true});e.platforms=['web'];
    e.prompt=()=>{window.__bip.prompts++;return Promise.resolve({outcome:'accepted',platform:'web'})};
    e.userChoice=Promise.resolve({outcome:'accepted',platform:'web'});window.__bip.fired++;window.dispatchEvent(e);};
  window.__appinstalled=()=>window.dispatchEvent(new Event('appinstalled'));
  addEventListener('load',()=>setTimeout(()=>{if(location.pathname.endsWith('.html')||location.pathname.endsWith('/'))window.__fireBIP()},60));})();"""

# ---------------------------------------------------------------- lo que se lee en la página
N_JS = "const n=s=>(s||'').replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();"
T_JS = "(k)=>{try{const l=(typeof S!=='undefined'&&S&&S.lang)||'es';const v=I18N[l][k];return typeof v==='string'?v:null}catch(e){return null}}"

# La tarjeta cuyo texto es el de una clave: el elemento más hondo que lo trae, y la tarjeta = el primer antepasado (hasta 6) que tiene un botón.
# hay: está en el DOM; visible: se dibuja (tamaño, visibility, opacidad); encima: lo que hay en el centro de su texto es la tarjeta (nada la tapa).
TARJETA_JS = """(k)=>{""" + N_JS + """let t=null;try{t=I18N[(S&&S.lang)||'es'][k]}catch(e){}
 if(typeof t!=='string'||!t)return {hay:false,falta_clave:true};const T=n(t);let best=null;
 for(const e of document.body.querySelectorAll('*')){if(e.closest('script,style,template'))continue;if(!n(e.textContent).includes(T))continue;
   if([...e.children].some(c=>n(c.textContent).includes(T)))continue;best=e;break;}
 if(!best)return {hay:false};
 let card=best;for(let i=0;i<6&&card.parentElement&&card.parentElement!==document.body;i++){if(card.querySelector('button'))break;card=card.parentElement;}
 const r=best.getBoundingClientRect(),cr=card.getBoundingClientRect();let op=1,x=best;while(x&&x.nodeType===1){op*=+getComputedStyle(x).opacity;x=x.parentElement}
 const vis=r.width>0&&r.height>0&&getComputedStyle(best).visibility!=='hidden'&&op>0.05&&n(best.innerText).includes(T);
 const cx=(r.left+r.right)/2,cy=(r.top+r.bottom)/2,inv=cy>=0&&cy<innerHeight&&cx>=0&&cx<innerWidth;const ef=inv?document.elementFromPoint(cx,cy):null;
 return {hay:true,visible:vis,en_pantalla:inv,encima:vis&&!!ef&&card.contains(ef),en_hoy:!!card.closest('#view'),
   rect:[Math.round(cr.left),Math.round(cr.top),Math.round(cr.right),Math.round(cr.bottom)],
   botones:[...card.querySelectorAll('button')].map(b=>n(b.textContent))}}"""

# Toca el botón de la tarjeta de la clave `k` cuyo texto es el de la clave `kb` (marca el botón y lo toca con un clic de verdad).
MARCAR_BOTON_JS = """([k,kb])=>{""" + N_JS + """const L=(S&&S.lang)||'es',t=I18N[L][k],tb=I18N[L][kb];if(!t||!tb)return false;const T=n(t);let best=null;
 for(const e of document.body.querySelectorAll('*')){if(e.closest('script,style,template'))continue;if(!n(e.textContent).includes(T))continue;
   if([...e.children].some(c=>n(c.textContent).includes(T)))continue;best=e;break;}
 if(!best)return false;let card=best;for(let i=0;i<6&&card.parentElement&&card.parentElement!==document.body;i++){if(card.querySelector('button'))break;card=card.parentElement;}
 const b=[...card.querySelectorAll('button')].find(x=>n(x.textContent)===n(tb));if(!b)return false;b.setAttribute('data-v762','1');return true}"""

# «Ya pagué» en Hoy: visible sin desplazar = arriba de la pantalla (scrollY 0), entero entre 0 y el borde de arriba de las pestañas (o el alto de la
# pantalla), y lo que hay en su centro es el botón (nada lo tapa).
YA_PAGUE_JS = """()=>{""" + N_JS + """let t=null;try{t=I18N[(S&&S.lang)||'es'].paid_btn}catch(e){}if(!t)return {hay:false};
 const b=[...document.querySelectorAll('#view button')].find(x=>n(x.textContent)===n(t));if(!b)return {hay:false};const r=b.getBoundingClientRect();
 let lim=innerHeight;const tb=document.querySelector('.tabs');if(tb){const q=tb.getBoundingClientRect();if(q.height>0&&q.top>innerHeight/2&&q.top<lim)lim=q.top;}
 const cx=(r.left+r.right)/2,cy=(r.top+r.bottom)/2,inv=cy>=0&&cy<innerHeight;const e=inv?document.elementFromPoint(cx,cy):null;const enc=!!e&&(e===b||b.contains(e));
 return {hay:true,top:Math.round(r.top),bottom:Math.round(r.bottom),limite:Math.round(lim),scrollY:Math.round(scrollY),alto:innerHeight,encima:enc,
   visible:scrollY===0&&r.top>=0&&r.bottom<=lim+0.5&&enc}}"""

# Medidas de U3-10 (spec ESTADO §7b): nada se sale a lo ancho; dentro de la tarjeta, ningún botón ni texto fuera de la pantalla ni cortado.
CABE_JS = """(k)=>{""" + N_JS + """const out=[];const W=innerWidth;if(document.documentElement.scrollWidth>W+0.5)out.push('la página se desborda a lo ancho: '+document.documentElement.scrollWidth+' > '+W);
 let t=null;try{t=I18N[(S&&S.lang)||'es'][k]}catch(e){}if(!t)return {cabe:out.length===0,problemas:out,tarjeta:false};const T=n(t);let best=null;
 for(const e of document.body.querySelectorAll('*')){if(e.closest('script,style,template'))continue;if(!n(e.textContent).includes(T))continue;
   if([...e.children].some(c=>n(c.textContent).includes(T)))continue;best=e;break;}
 if(!best)return {cabe:out.length===0,problemas:out,tarjeta:false};let card=best;for(let i=0;i<6&&card.parentElement&&card.parentElement!==document.body;i++){if(card.querySelector('button'))break;card=card.parentElement;}
 for(const e of [card,...card.querySelectorAll('*')]){const r=e.getBoundingClientRect();if(r.width===0||r.height===0)continue;const nm=(e.tagName+' «'+n(e.textContent).slice(0,24)+'»');
   if(r.left<-0.5||r.right>W+0.5)out.push(nm+' fuera de la pantalla: '+Math.round(r.left)+'–'+Math.round(r.right));
   const cs=getComputedStyle(e);if(e.matches('button,p,span,small,strong,b,h2,h3,h4,label,div')&&cs.overflow!=='visible'&&e.scrollWidth>e.clientWidth+1)out.push(nm+' cortado a lo ancho: '+e.scrollWidth+' > '+e.clientWidth);
   if(e.matches('button')&&(e.scrollWidth>e.clientWidth+1||e.scrollHeight>e.clientHeight+2))out.push(nm+' texto que no cabe en el botón');}
 const cr=card.getBoundingClientRect();return {cabe:out.length===0,problemas:out.slice(0,12),tarjeta:true,rect:[Math.round(cr.left),Math.round(cr.top),Math.round(cr.right),Math.round(cr.bottom)]}}"""

# Una hoja: el texto y si algo se sale a lo ancho
HOJA_JS = """()=>{""" + N_JS + """const s=document.getElementById('sheet');const abierta=!!s&&s.classList.contains('open');const W=innerWidth,out=[];
 if(abierta){for(const e of s.querySelectorAll('*')){const r=e.getBoundingClientRect();if(r.width===0||r.height===0)continue;if(r.left<-0.5||r.right>W+0.5)out.push(e.tagName+' «'+n(e.textContent).slice(0,24)+'» fuera: '+Math.round(r.left)+'–'+Math.round(r.right));
   if(e.matches('button')&&e.scrollWidth>e.clientWidth+1)out.push('botón cortado «'+n(e.textContent).slice(0,24)+'»');}}
 const b=document.getElementById('sheetBody')||s;return {abierta,texto:abierta?n(b.innerText):'',botones:abierta?[...s.querySelectorAll('button')].filter(x=>x.getBoundingClientRect().width>0).map(x=>n(x.textContent)):[],problemas:out.slice(0,12)}}"""

# Un texto (de una clave) a la vista en cualquier parte de la página: elemento dibujado cuyo texto, sin «›», es exactamente ese, o lo contiene si `contiene`.
TEXTO_VISIBLE_JS = """([k,contiene])=>{""" + N_JS + """let t=null;try{t=I18N[(S&&S.lang)||'es'][k]}catch(e){}if(!t)return null;const T=n(t.replace(/\\u203a/g,''));
 for(const e of document.body.querySelectorAll('*')){if(e.closest('script,style,template'))continue;const r=e.getBoundingClientRect();if(r.width===0||r.height===0)continue;
   const cs=getComputedStyle(e);if(cs.visibility==='hidden')continue;const it=n((e.innerText||'').replace(/\\u203a/g,''));if(contiene?it.includes(T)&&![...e.children].some(c=>n(c.innerText||'').includes(T)):it===T)return true;}
 return false}"""


def vigilar(pg, errs):
    """Como _comun.vigilar, pero un 404 de /api/sync no es un error de la app: es la bóveda que todavía no existe (pasa igual en synctest.py)."""
    def con(m):
        u = m.location.get('url', '')
        if m.type == 'error' and not u.endswith('/favicon.ico') and not ('/api/sync' in u and 'status of 404' in m.text):
            errs.append('console: ' + m.text + ' ' + u)
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', con)


async def armar_plan(pg, anotar=False):
    """Deudas › Armá tu plan hasta «Empezar mi plan». Después de la bienvenida, el paso 1 pide anotar una deuda de verdad."""
    await abrir_armar_plan(pg)
    if anotar:
        await anotar_wiz(pg, dict(tipo='card', nombre='Visa', saldo=300000, tasa=36, minimo=15000, dia=5), ultima=True)
    return await terminar_wiz(pg)


async def tarjeta(pg, k):
    return await pg.evaluate(TARJETA_JS, k)


async def sale(pg, k):
    d = await tarjeta(pg, k)
    return bool(d.get('hay') and d.get('visible'))


async def tarjetas(pg):
    """Las tres tarjetas nuevas: cuáles se ven. Nunca más de una (U3 regla 5)."""
    o = {}
    for k in ('inst_card', 'inst_card_and', 'bk_card'):
        o[k] = await sale(pg, k)
    return o


async def tocar_en_tarjeta(pg, k, kb):
    if not await pg.evaluate(MARCAR_BOTON_JS, [k, kb]):
        return False
    await pg.click('[data-v762="1"]'); await esperar(pg, 500)
    await pg.evaluate("()=>document.querySelectorAll('[data-v762]').forEach(e=>e.removeAttribute('data-v762'))")
    return True


async def t(pg, k):
    return await pg.evaluate(T_JS, k)


async def texto_visible(pg, k, contiene=False):
    return await pg.evaluate(TEXTO_VISIBLE_JS, [k, contiene])


async def S(pg, campo):
    return await pg.evaluate("(c)=>{try{const v=S[c];return v===undefined?'__ausente__':JSON.parse(JSON.stringify(v))}catch(e){return '__error__'}}", campo)


def es_fecha_iso(v):
    if not isinstance(v, str) or not re.match(r'^\d{4}-\d{2}-\d{2}', v):
        return False
    try:
        datetime.date.fromisoformat(v[:10]); return True
    except ValueError:
        return False


def es_dia(v, f):
    """v es una fecha ISO válida del día f ('YYYY-MM-DD')."""
    return es_fecha_iso(v) and v[:10] == f


def sin_nudge(v):
    """«Ausente»: no existe, es null o no trae ninguna de las dos fechas."""
    return v == '__ausente__' or v is None or (isinstance(v, dict) and not v.get('inst') and not v.get('bk'))


def nudge_de(v, campo):
    return v.get(campo) if isinstance(v, dict) else None


async def la_key(pg):
    try:
        return await pg.evaluate("()=>typeof KEY==='string'?KEY:null") or KEY_POR_DEFECTO
    except Exception:
        return KEY_POR_DEFECTO


async def leer_ls(pg):
    return await pg.evaluate("()=>{const o={};for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);o[k]=localStorage.getItem(k)}return o}")


async def poner_ls(pg, d, cerrar=True):
    """Escribe localStorage (dict clave → texto) desde una página del mismo origen que no es la app y abre la app (una carga nueva)."""
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("(d)=>{localStorage.clear();for(const k in d)localStorage.setItem(k,d[k])}", d)
    await pg.goto(APP); await esperar(pg, 1000)
    if cerrar:
        await cerrar_recorrido(pg)


async def con_estado(pg, est, cerrar=True):
    await poner_ls(pg, {KEY_POR_DEFECTO: json.dumps(est)}, cerrar)


async def estado_guardado(pg):
    k = await la_key(pg)
    v = await pg.evaluate("(k)=>localStorage.getItem(k)", k)
    return json.loads(v) if v else None


async def a_hoy(pg):
    await ir(pg, 'today'); await esperar(pg, 300)


async def recargar(pg):
    await pg.reload(); await esperar(pg, 1000); await cerrar_recorrido(pg)


UNA = [deuda('a', 'Tarjeta', 'card', 300000, 15000, 5, apr=36)]   # vence el 5: con el reloj del 2 de octubre, Hoy muestra su «Ya pagué»


# v7.114 · spec 6bo.9 punto 3: mientras sale «¿Ya pagaste?», las tarjetas de instalar y de copia esperan. Esta prueba mide solo esas dos tarjetas (U3), así que
# el teléfono de la prueba ya contestó «¿Ya pagaste?»: S.nudge.yp es la marca que guarda «Sí» (6bo.2 regla 6), y con una marca que no es anterior al próximo
# día de pago la tarjeta no sale (6bo.2 regla 3 a). Va más allá de todos los relojes de esta prueba (2 oct 2026 a 60 días después). Que las dos tarjetas
# esperan a «¿Ya pagaste?» lo mide v793/ak.py; aquí no.
YP_CONTESTADA = '2028-01-30'


def con_yp(n=None):
    """El nudge `n` del teléfono más la marca de «¿Ya pagaste?» contestada."""
    return dict(n or {}, yp=YP_CONTESTADA)


def est(**k):
    """Una deuda, plan hecho, sin tarjeta del nombre (nameAsked), sin recorrido ni consejos, y con «¿Ya pagaste?» ya contestada (6bo.9 punto 3).
    20 nov (spec 6v8.45, sin PRO): también con «¿Te pagan el 30?» contestada (diaOk, como deja la bienvenida desde la v7.114, 6bo.8 a.4). El PRO está
    prendido para todos y con el día 30 sin diaOk sale esa pregunta, y mientras sale, instalar y copia esperan (6bo.9 punto 3, 6bo.8 b.3)."""
    k['nudge'] = con_yp(k.get('nudge')) if isinstance(k.get('nudge'), dict) or k.get('nudge') is None else k['nudge']
    k.setdefault('diaOk', True)
    return estado(UNA, **k)


async def descarga(pg, accion):
    """Corre `accion()` esperando una descarga; devuelve (nombre, texto) o (None, None)."""
    try:
        async with pg.expect_download(timeout=6000) as d:
            await accion()
        dl = await d.value
        p = await dl.path()
        with open(p, encoding='utf-8') as f:
            return dl.suggested_filename, f.read()
    except Exception as ex:
        return None, 'sin descarga: ' + type(ex).__name__


async def mas(pg, g='datos'):
    """Ajustes › «Más ›» (la hoja con Descargar respaldo, Restaurar, CSV y Borrar todo; existe desde v7.52)."""
    await abrir_ajustes(pg); await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=%s] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla %s (fila 45, 6v8.40)');b.click()})()" % (g, g)); await esperar(pg, 500)


async def confirmar(pg, si=True):
    sel = '#confirmYes' if si else '#confirmNo'
    if await pg.locator(sel).count() and await pg.is_visible(sel):
        await pg.click(sel); await esperar(pg, 700); return True
    return False


async def sin_nan(pg):
    return 'NaN' not in await pg.evaluate("()=>document.body.innerText")


# ================================================================ U1-4
async def u1_4(nueva):
    """U1 prueba 4 · «El respaldo en la beta»: con SW_RESPALDO=false (sin window.HC_RESPALDO) no aparecen «Tu respaldo ›» (set_sync_door) en Ajustes,
    ob_join en la bienvenida ni sy_install, a 320/360/390 px, de día y de noche, en ES y EN. Se mira la bienvenida, Hoy, Ajustes y «Más».
    Control en la misma corrida: con window.HC_RESPALDO=true los tres sí aparecen (ob_join en la bienvenida, la fila en Ajustes y sy_install al tocarla).
    Se rompe si… el interruptor esconde la fila pero deja ob_join, o sy_install sigue visible (o no existe el interruptor: todo sigue a la vista)."""
    R = {}
    for W, H in ((320, 568), (360, 740), (390, 844)):
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                k = f'{W}_{tema}_{lang}'
                ctx, pg, errs = await nueva(W=W, H=H, color_scheme=tema, locale='es-CR' if lang == 'es' else 'en-US')
                if await pg.evaluate("()=>S.lang") != lang and await pg.locator('#langPill').count():
                    await pg.click('#langPill'); await esperar(pg, 400)
                R[f'info_u1_4_{k}_bienvenida_lang'] = await pg.evaluate("()=>S.lang")
                R[f'ok_u1_4_{k}_bienvenida_sin_ob_join'] = await texto_visible(pg, 'ob_join') is False
                R[f'ok_u1_4_{k}_bienvenida_sin_sy_install'] = await texto_visible(pg, 'sy_install', True) is False
                await con_estado(pg, est(theme=tema, lang=lang))
                R[f'ok_u1_4_{k}_hoy_sin_los_tres'] = all([await texto_visible(pg, 'set_sync_door') is False, await texto_visible(pg, 'ob_join') is False,
                                                          await texto_visible(pg, 'sy_install', True) is False])
                await abrir_ajustes(pg)
                # fila 45 (spec 6v8.40): «Tu respaldo» iría en la pantalla «Tus datos» y «Datos de ejemplo» (antes «Más») está en la pantalla «Ayuda»
                await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=datos] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla datos (fila 45, 6v8.40)');b.click()})()"); await esperar(pg, 500)
                R[f'ok_u1_4_{k}_ajustes_sin_tu_respaldo'] = await texto_visible(pg, 'set_sync_door') is False
                R[f'ok_u1_4_{k}_ajustes_sin_sy_install'] = await texto_visible(pg, 'sy_install', True) is False
                await pg.click('#sheet.open .set-back [data-action=sheet-back]'); await esperar(pg, 500)
                await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=ayuda] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla ayuda (fila 45, 6v8.40)');b.click()})()"); await esperar(pg, 500)
                R[f'ok_u1_4_{k}_ajustes_sigue_mas'] = await texto_visible(pg, 'set_more', True) is True   # «Más ›» sigue (lo que queda: archivo)
                await pg.click('#sheet.open [data-action=more]'); await esperar(pg, 500)
                R[f'ok_u1_4_{k}_mas_sin_los_tres'] = all([await texto_visible(pg, 'set_sync_door') is False, await texto_visible(pg, 'sy_install', True) is False,
                                                          await texto_visible(pg, 'ob_join') is False])
                R[f'ok_u1_4_{k}_mas_sigue_descargar_y_restaurar'] = await texto_visible(pg, 'backup', True) is True and await texto_visible(pg, 'restore', True) is True
                R[f'errores_u1_4_{k}'] = errs; await ctx.close()
    # control: con el respaldo encendido sí se ven (si no, la prueba no puede fallar)
    for lang in ('es', 'en'):
        ctx, pg, errs = await nueva(W=320, H=568, init=[RESPALDO_ON], locale='es-CR' if lang == 'es' else 'en-US')
        if await pg.evaluate("()=>S.lang") != lang and await pg.locator('#langPill').count():
            await pg.click('#langPill'); await esperar(pg, 400)
        R[f'ok_control_u1_4_{lang}_encendido_ob_join_se_ve'] = await texto_visible(pg, 'ob_join') is True
        await con_estado(pg, est(lang=lang))
        await abrir_ajustes(pg)
        await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=datos] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla datos (fila 45, 6v8.40)');b.click()})()"); await esperar(pg, 500)   # fila 45 (spec 6v8.40): «Tu respaldo» está en la pantalla «Tus datos»
        R[f'ok_control_u1_4_{lang}_encendido_tu_respaldo_se_ve'] = await texto_visible(pg, 'set_sync_door') is True
        await pg.click('#sheet.open [data-action=sync-sheet]'); await esperar(pg, 500)
        R[f'ok_control_u1_4_{lang}_encendido_sy_install_se_ve'] = await texto_visible(pg, 'sy_install', True) is True
        R[f'errores_u1_4_control_{lang}'] = errs; await ctx.close()
    return R


# ================================================================ U1-4b
async def servidor():
    puerto = _puerto(); api = f'http://127.0.0.1:{puerto}'
    srv = subprocess.Popen(['node', os.path.join(RAIZ, 'servidor', 'local.mjs'), str(puerto)], stdout=subprocess.PIPE, text=True)
    linea = await asyncio.get_event_loop().run_in_executor(None, srv.stdout.readline)
    return srv, api, 'listo' in linea


async def encender_respaldo(pg):
    """Como synctest.py / lista6l/l30.py: Ajustes › Tu respaldo › Activar, clave de rescate confirmada. Devuelve la clave."""
    await pg.evaluate("closeSheet(true);shSettings();shSync()"); await esperar(pg, 400)
    await pg.click('[data-action=sync-on]'); await esperar(pg, 400)
    clave = (await pg.inner_text('#syncKey')).strip()
    await pg.click('[data-action=sync-saved]'); await esperar(pg, 400)
    await pg.fill('#syConf', clave[-4:]); await pg.click('[data-action=sync-confirm]')
    await pg.wait_for_function("!!SY&&SY.ver!=null", timeout=60000); await esperar(pg, 1500)
    await pg.evaluate("closeSheet(true)"); await esperar(pg, 300)
    return clave


def contar_pedidos(ctx):
    lista = []
    ctx.on('request', lambda r: lista.append(r.method + ' ' + r.url) if '/api/sync' in r.url else None)
    return lista


async def pagar_y_avisar(pg):
    """Anotar un pago en Hoy («Ya pagué» › «Anotar el pago»), mandar visibilitychange y online, y esperar 5 s (U1 prueba 4b)."""
    await a_hoy(pg)
    ok = await pg.evaluate("""()=>{""" + N_JS + """const t=I18N[S.lang].paid_btn;const b=[...document.querySelectorAll('#view button')].find(x=>n(x.textContent)===n(t));
      if(b){b.setAttribute('data-v762','1');return true}return false}""")
    if ok:
        await pg.click('[data-v762="1"]'); await esperar(pg, 600)
        await pg.click('[data-action=pay-confirm]'); await esperar(pg, 600)
    await pg.evaluate("()=>{document.dispatchEvent(new Event('visibilitychange'));window.dispatchEvent(new Event('online'))}")
    await pg.wait_for_timeout(5000)
    return ok


async def u1_4b(nueva):
    """U1 prueba 4b · «El respaldo apagado no sube nada» (y «Un SY ya guardado»). Con SW_RESPALDO=false y un SY válido ya guardado (hecho aquí mismo con el
    respaldo encendido contra servidor/local.mjs, como un teléfono de beta-prueba con v7.56): cargar, anotar un pago, visibilitychange y online, 5 s →
    cero pedidos a /api/sync y la clave guardada (SYNC_KEY) igual byte por byte. Segunda parte (control del spec, pasa con v7.56/v7.61): «Borrar todo» y
    confirmar → SYNC_KEY ya no está y no sale ningún pedido después. Control de la misma corrida: con window.HC_RESPALDO=true y el mismo SY, el pedido sí sale.
    Se rompe si… syncNow() o syncSoon() siguen leyendo SY con la bandera en false (primera parte); o se le pone un guard a syncSave() con la bandera y
    «Borrar todo» deja la clave vieja (segunda parte)."""
    R = {}
    srv, api, listo = await servidor()
    R['ok_u1_4b_servidor_listo'] = listo
    try:
        api_js = f"window.HC_API='{api}';"
        # preparar: un teléfono con el respaldo encendido de verdad (la clave y el estado que quedan guardados)
        ctx, pg, errs = await nueva(init=[api_js, RESPALDO_ON])
        await con_estado(pg, est())
        await encender_respaldo(pg)
        ls = await leer_ls(pg)
        sk = await pg.evaluate("()=>typeof SYNC_KEY==='string'?SYNC_KEY:null") or KEY_POR_DEFECTO + '.sync'
        R['info_u1_4b_sync_key'] = sk
        R['ok_u1_4b_preparado_sy_guardado'] = bool(ls.get(sk))
        R['errores_u1_4b_preparar'] = errs; await ctx.close()
        guardado = {k: v for k, v in ls.items() if k in (sk, KEY_POR_DEFECTO)}

        # 1) apagado (sin la línea): cero pedidos, la clave igual
        ctx, pg, errs = await nueva(init=[api_js])
        pedidos = contar_pedidos(ctx)
        await poner_ls(pg, guardado)
        R['info_u1_4b_parte1_pago_anotado'] = await pagar_y_avisar(pg)
        R['u1_4b_parte1_pedidos'] = list(pedidos)
        R['ok_u1_4b_parte1_cero_pedidos'] = len(pedidos) == 0
        R['ok_u1_4b_parte1_clave_igual'] = await pg.evaluate("(k)=>localStorage.getItem(k)", sk) == guardado.get(sk)
        R['errores_u1_4b_parte1'] = errs; await ctx.close()

        # 2) apagado, «Borrar todo»: la clave se borra y no sale nada después
        ctx, pg, errs = await nueva(init=[api_js])
        pedidos = contar_pedidos(ctx)
        await poner_ls(pg, guardado)
        await esperar(pg, 1500)
        R['u1_4b_parte2_pedidos_antes_de_borrar'] = list(pedidos)
        R['ok_u1_4b_parte2_cero_pedidos_antes_de_borrar'] = len(pedidos) == 0
        R['ok_control_u1_4b_parte2_clave_estaba'] = await pg.evaluate("(k)=>localStorage.getItem(k)", sk) is not None
        await mas(pg); await pg.click('#sheet.open [data-action=reset]'); await esperar(pg, 500)
        R['info_u1_4b_parte2_confirmo'] = await confirmar(pg)
        del pedidos[:]
        await pg.evaluate("()=>{document.dispatchEvent(new Event('visibilitychange'));window.dispatchEvent(new Event('online'))}")
        await pg.wait_for_timeout(5000)
        R['u1_4b_parte2_pedidos_despues'] = list(pedidos)
        R['ok_u1_4b_parte2_borrar_todo_quita_la_clave'] = await pg.evaluate("(k)=>localStorage.getItem(k)", sk) is None
        R['ok_u1_4b_parte2_cero_pedidos_despues'] = len(pedidos) == 0
        R['errores_u1_4b_parte2'] = errs; await ctx.close()

        # control: encendido con el mismo SY, el pedido sí sale
        ctx, pg, errs = await nueva(init=[api_js, RESPALDO_ON])
        pedidos = contar_pedidos(ctx)
        await poner_ls(pg, guardado)
        await pagar_y_avisar(pg)
        R['u1_4b_control_pedidos'] = list(pedidos)[:6]
        R['ok_control_u1_4b_encendido_si_sube'] = len(pedidos) > 0
        R['errores_u1_4b_control'] = errs; await ctx.close()
    finally:
        srv.terminate()
    return R


# ================================================================ U3-1
async def u3_1(nueva):
    """U3 prueba 1 · regla 2 (y 5): agente de iPhone/Safari, sin standalone, con una deuda. (a) En la sesión (carga) en que se terminó la bienvenida la
    tarjeta «Ponela en tu inicio» (inst_card) no sale; en la primera carga posterior (recargar), sí, arriba en Hoy, con «Cómo» y «Ahora no».
    (b) Igual si en esa misma sesión se terminó también Armá tu plan (el primer plan pone bkAt hoy, regla 4): no sale en esa sesión, y al recargar sí,
    sin esperar 7 días. Además (regla 2): «Cómo» abre una hoja con inst_h, inst_b, inst_s1–inst_s3 y «Entendido» (sheet_ok).
    Se rompe si… sale en la misma sesión; o la puerta de 7 días cuenta el bkAt del primer plan (en (b) no sale al recargar)."""
    R = {}
    # (a)
    ctx, pg, errs = await nueva(ua=UA['iphone_safari'])
    await bienvenida(pg)
    await a_hoy(pg)
    R['info_u3_1a_deudas'] = await pg.evaluate("()=>S.debts.length")
    R['ok_u3_1a_misma_sesion_no_sale'] = not await sale(pg, 'inst_card')
    await ir(pg, 'debts'); await a_hoy(pg)
    R['ok_u3_1a_misma_sesion_no_sale_tras_cambiar_de_pestana'] = not await sale(pg, 'inst_card')
    await recargar(pg); await a_hoy(pg)
    d = await tarjeta(pg, 'inst_card'); R['u3_1a_recargar_tarjeta'] = d
    R['ok_u3_1a_recargar_sale'] = bool(d.get('visible'))
    R['ok_u3_1a_en_hoy_con_como_y_ahora_no'] = bool(d.get('en_hoy')) and await t(pg, 'inst_how') in (d.get('botones') or []) and await t(pg, 'name_later') in (d.get('botones') or [])
    # «Cómo» abre la hoja con los pasos
    R['info_u3_1_toco_como'] = await tocar_en_tarjeta(pg, 'inst_card', 'inst_how')
    h = await pg.evaluate(HOJA_JS); R['u3_1_hoja_como'] = h
    quiere = [limpio(await t(pg, k) or '¿?') for k in ('inst_h', 'inst_b', 'inst_s1', 'inst_s2', 'inst_s3')]
    R['ok_u3_1_como_abre_hoja_con_los_pasos'] = h['abierta'] and all(q in h['texto'] for q in quiere) and limpio(await t(pg, 'sheet_ok') or '¿?') in h['botones']
    R['errores_u3_1a'] = errs; await ctx.close()
    # (b)
    ctx, pg, errs = await nueva(ua=UA['iphone_safari'])
    await bienvenida(pg)
    R['info_u3_1b_termino_plan'] = await armar_plan(pg, anotar=True)
    await a_hoy(pg)
    R['info_u3_1b_planDone'] = await S(pg, 'planDone'); R['info_u3_1b_bkAt'] = await S(pg, 'bkAt'); R['info_u3_1b_nudge'] = await S(pg, 'nudge')
    R['ok_u3_1b_plan_terminado'] = R['info_u3_1b_planDone'] is True
    R['ok_u3_1b_misma_sesion_no_sale'] = not await sale(pg, 'inst_card')
    await recargar(pg); await a_hoy(pg)
    R['ok_u3_1b_recargar_sale_sin_esperar_7_dias'] = await sale(pg, 'inst_card')
    R['errores_u3_1b'] = errs; await ctx.close()
    return R


# ================================================================ U3-2
async def u3_2(nueva):
    """U3 prueba 2 (negativa) · reglas 1 y 2: la tarjeta de instalar sale con iPhone/Safari normal, sin standalone, con una deuda (caso positivo, en la
    misma corrida); no sale instalada (matchMedia display-mode: standalone, y por separado navigator.standalone), con agente de Android, de Instagram,
    de Facebook, de Chrome (CriOS), Firefox (FxiOS), Edge (EdgiOS) ni Opera (OPiOS) de iPhone, ni con un iPad que se presenta como Mac (control).
    Se rompe si… falta alguno de los filtros (por ejemplo, la detección es solo «iPhone» en el agente, o solo mira una de las dos formas de estar instalada)."""
    R = {}
    e0 = est(bkAt=fecha(-7))
    ctx, pg, errs = await nueva(ua=UA['iphone_safari'])
    await con_estado(pg, e0); await a_hoy(pg)
    R['ok_control_u3_2_iphone_safari_sale'] = await sale(pg, 'inst_card')
    R['errores_u3_2_positivo'] = errs; await ctx.close()
    casos = [('instalada_matchmedia', UA['iphone_safari'], [STANDALONE_MM], {}), ('instalada_navigator', UA['iphone_safari'], [STANDALONE_NAV], {}),
             ('android', UA['android'], [], {}), ('instagram', UA['iphone_instagram'], [], {}), ('facebook', UA['iphone_facebook'], [], {}),
             ('chrome_crios', UA['iphone_chrome'], [], {}), ('firefox_fxios', UA['iphone_firefox'], [], {}), ('edge_edgios', UA['iphone_edge'], [], {}),
             ('opera_opios', UA['iphone_opera'], [], {}), ('ipad_como_mac', UA['ipad_como_mac'], [], {'has_touch': True})]
    for nom, ua, init, kw in casos:
        ctx, pg, errs = await nueva(ua=ua, init=init, **kw)
        await con_estado(pg, e0); await a_hoy(pg)
        c = await tarjetas(pg)
        R[f'info_u3_2_{nom}_tarjetas'] = c
        R[f'ok_u3_2_{nom}_no_sale'] = not c['inst_card'] and not c['inst_card_and']
        R[f'errores_u3_2_{nom}'] = errs; await ctx.close()
    return R


# ================================================================ U3-3
async def u3_3(nueva):
    """U3 prueba 3 · regla 2: «Ahora no» (name_later) en la tarjeta de instalar la esconde 7 días, con reloj fijo: el día 6 no sale, el día 8 sí.
    También: se esconde al tocar, y S.nudge.inst queda en hoy (regla 6).
    Se rompe si… esconde 30 días, o nada (o no se guarda: al recargar vuelve)."""
    R = {}
    ctx, pg, errs = await nueva(ua=UA['iphone_safari'])
    await con_estado(pg, est(bkAt=fecha(-7))); await a_hoy(pg)
    R['ok_control_u3_3_dia0_sale'] = await sale(pg, 'inst_card')
    R['info_u3_3_toco_ahora_no'] = await tocar_en_tarjeta(pg, 'inst_card', 'name_later')
    R['ok_u3_3_se_esconde_al_tocar'] = not await sale(pg, 'inst_card')
    nd = await S(pg, 'nudge'); R['u3_3_nudge'] = nd
    R['ok_u3_3_nudge_inst_hoy'] = es_dia(nudge_de(nd, 'inst'), HOY)
    await recargar(pg); await a_hoy(pg)
    R['ok_u3_3_dia0_recargar_no_vuelve'] = not await sale(pg, 'inst_card')
    ls = await leer_ls(pg); R['errores_u3_3_dia0'] = errs; await ctx.close()
    for n, quiere in ((6, False), (8, True)):
        ctx, pg, errs = await nueva(ua=UA['iphone_safari'], reloj=dia(n)[0])
        await poner_ls(pg, ls); await a_hoy(pg)
        R[f'ok_u3_3_dia{n}_{"sale" if quiere else "no_sale"}'] = await sale(pg, 'inst_card') is quiere
        R[f'errores_u3_3_dia{n}'] = errs; await ctx.close()
    return R


# ================================================================ U3-4
async def u3_4(nueva):
    """U3 prueba 4 · regla 3 (y 5): Android en Chromium. Sin beforeinstallprompt no hay tarjeta (ni al terminar Armá tu plan). Con el evento simulado
    (prompt() espía): antes de terminar Armá tu plan no sale; al terminar Armá tu plan por primera vez (el paso que pone bkAt) sale en esa misma vuelta a
    Hoy (inst_card_and con «Instalar» y «Ahora no»), sin esperar 7 días; «Instalar» llama prompt() una vez; «Ahora no» la esconde 30 días (día 29 no, día 30
    sí); appinstalled la quita; instalada (standalone) no sale. Con agente de iPhone y el evento, la de Android no sale.
    Se rompe si… sale sin el evento, sale con el agente de iPhone, o la puerta de 7 días cuenta el bkAt del primer plan (no sale al terminar el plan)."""
    R = {}
    e_sin_plan = est(planDone=False)
    # sin el evento
    ctx, pg, errs = await nueva(ua=UA['android'])
    await con_estado(pg, e_sin_plan); await a_hoy(pg)
    R['ok_u3_4_sin_evento_antes_no_sale'] = not await sale(pg, 'inst_card_and')
    R['info_u3_4_sin_evento_termino'] = await armar_plan(pg); await a_hoy(pg)
    R['ok_u3_4_sin_evento_al_terminar_no_sale'] = not await sale(pg, 'inst_card_and') and not await sale(pg, 'inst_card')
    R['errores_u3_4_sin_evento'] = errs; await ctx.close()
    # con el evento
    ctx, pg, errs = await nueva(ua=UA['android'], init=[BIP])
    await con_estado(pg, e_sin_plan); await a_hoy(pg)
    R['info_u3_4_evento_disparado'] = await pg.evaluate("()=>window.__bip.fired")
    R['ok_u3_4_con_evento_antes_del_plan_no_sale'] = not await sale(pg, 'inst_card_and')
    R['info_u3_4_con_evento_termino'] = await armar_plan(pg); await a_hoy(pg)
    R['info_u3_4_bkAt_del_plan'] = await S(pg, 'bkAt')
    d = await tarjeta(pg, 'inst_card_and'); R['u3_4_al_terminar_tarjeta'] = d
    R['ok_u3_4_al_terminar_el_plan_sale'] = bool(d.get('visible'))
    R['ok_u3_4_con_instalar_y_ahora_no'] = await t(pg, 'inst_android') in (d.get('botones') or []) and await t(pg, 'name_later') in (d.get('botones') or [])
    R['ok_u3_4_no_sale_la_de_iphone'] = not await sale(pg, 'inst_card')
    R['info_u3_4_toco_instalar'] = await tocar_en_tarjeta(pg, 'inst_card_and', 'inst_android')
    R['u3_4_prompts'] = await pg.evaluate("()=>window.__bip.prompts")
    R['ok_u3_4_instalar_llama_prompt'] = R['u3_4_prompts'] == 1
    R['errores_u3_4_con_evento'] = errs; await ctx.close()
    # «Ahora no» la esconde 30 días
    ctx, pg, errs = await nueva(ua=UA['android'], init=[BIP])
    await con_estado(pg, e_sin_plan)
    await armar_plan(pg); await a_hoy(pg)
    R['ok_control_u3_4_ahora_no_sale_antes'] = await sale(pg, 'inst_card_and')
    R['info_u3_4_toco_ahora_no'] = await tocar_en_tarjeta(pg, 'inst_card_and', 'name_later')
    R['ok_u3_4_ahora_no_la_esconde'] = not await sale(pg, 'inst_card_and')
    nd = await S(pg, 'nudge'); R['u3_4_nudge'] = nd
    R['ok_u3_4_nudge_inst_hoy'] = es_dia(nudge_de(nd, 'inst'), HOY)
    ls = await leer_ls(pg); R['errores_u3_4_ahora_no'] = errs; await ctx.close()
    for n, quiere in ((29, False), (30, True)):
        ctx, pg, errs = await nueva(ua=UA['android'], init=[BIP], reloj=dia(n)[0])
        await poner_ls(pg, ls); await a_hoy(pg)
        R[f'info_u3_4_dia{n}_tarjetas'] = await tarjetas(pg)
        R[f'ok_u3_4_dia{n}_{"sale" if quiere else "no_sale"}'] = R[f'info_u3_4_dia{n}_tarjetas']['inst_card_and'] is quiere
        if quiere:
            # appinstalled la quita
            await pg.evaluate("()=>window.__appinstalled()"); await esperar(pg, 600)
            R['ok_u3_4_appinstalled_la_quita'] = not await sale(pg, 'inst_card_and')
            await ir(pg, 'debts'); await a_hoy(pg)
            R['ok_u3_4_appinstalled_no_vuelve_al_cambiar_de_pestana'] = not await sale(pg, 'inst_card_and')
        R[f'errores_u3_4_dia{n}'] = errs; await ctx.close()
    # instalada (standalone) con el evento: no sale
    ctx, pg, errs = await nueva(ua=UA['android'], init=[BIP, STANDALONE_MM], reloj=dia(30)[0])
    await poner_ls(pg, ls); await a_hoy(pg)
    R['ok_u3_4_instalada_no_sale'] = not await sale(pg, 'inst_card_and')
    R['errores_u3_4_instalada'] = errs; await ctx.close()
    # agente de iPhone con el evento: la de Android no sale
    ctx, pg, errs = await nueva(ua=UA['iphone_safari'], init=[BIP])
    await con_estado(pg, e_sin_plan)
    await armar_plan(pg); await a_hoy(pg)
    R['ok_u3_4_iphone_con_evento_no_sale_la_de_android'] = not await sale(pg, 'inst_card_and')
    R['errores_u3_4_iphone'] = errs; await ctx.close()
    return R


# ================================================================ U3-5
async def u3_5(nueva):
    """U3 prueba 5 · reglas 4, 5 y 6: la tarjeta de copia (bk_card, «Guardar copia» = bk_btn) sale a los 30 días de bkAt, solo con una deuda o más
    (día 29 no, día 30 sí; sin deudas no). Primera fecha: (a) terminar Armá tu plan por primera vez, sin bkAt, lo deja en hoy (solo bkAt, no nudge.bk) y ese
    día no sale; (b) un S con el plan hecho y sin bkAt lo recibe en la primera evaluación, no sale ese día, y queda guardado (a los 30 días sale); (c) con
    datos de ejemplo no se pone. «Guardar copia» pone bkAt y nudge.bk en hoy y baja el mismo archivo que «Descargar respaldo»; «Descargar respaldo» de
    Ajustes también los pone; el CSV no. «Ahora no» el día 30 pone nudge.bk y la esconde hasta el día 60 (59 no, 60 sí). El bkAt del primer plan no cuenta
    como atendida: con solo ese bkAt, la de instalar (iPhone) sale. Sin agente de iPhone ni Android (computadora), para que la de instalar no se cruce.
    Se rompe si… sale sin deudas, bkAt o nudge.bk no se actualizan, o nunca se pone la primera fecha (la tarjeta no sale jamás para quien no bajó una copia)."""
    R = {}
    # 30 días justos
    for b, quiere in ((fecha(-29), False), (fecha(-30), True)):
        ctx, pg, errs = await nueva()
        await con_estado(pg, est(bkAt=b)); await a_hoy(pg)
        R[f'ok_u3_5_bkAt_{b}_{"sale" if quiere else "no_sale"}'] = await sale(pg, 'bk_card') is quiere
        R[f'errores_u3_5_{b}'] = errs; await ctx.close()
    ctx, pg, errs = await nueva()
    await con_estado(pg, estado([], bkAt=fecha(-40))); await a_hoy(pg)
    R['ok_u3_5_sin_deudas_no_sale'] = not await sale(pg, 'bk_card')
    R['errores_u3_5_sin_deudas'] = errs; await ctx.close()
    # (a) el primer plan pone bkAt (solo bkAt)
    ctx, pg, errs = await nueva()
    await con_estado(pg, est(planDone=False))
    R['ok_control_u3_5a_sin_bkAt_antes'] = await S(pg, 'bkAt') == '__ausente__'
    R['info_u3_5a_termino'] = await armar_plan(pg); await a_hoy(pg)
    R['u3_5a_bkAt'] = await S(pg, 'bkAt'); R['u3_5a_nudge'] = await S(pg, 'nudge')
    R['ok_u3_5a_primer_plan_pone_bkAt_hoy'] = es_dia(R['u3_5a_bkAt'], HOY)
    R['ok_u3_5a_no_pone_nudge_bk'] = nudge_de(R['u3_5a_nudge'], 'bk') is None
    R['ok_u3_5a_ese_dia_no_sale'] = not await sale(pg, 'bk_card')
    g = await estado_guardado(pg); R['ok_u3_5a_bkAt_guardado'] = es_dia((g or {}).get('bkAt'), HOY)
    R['errores_u3_5a'] = errs; await ctx.close()
    # (b) plan hecho antes de esta versión, sin bkAt
    ctx, pg, errs = await nueva()
    await con_estado(pg, est()); await a_hoy(pg)
    R['u3_5b_bkAt'] = await S(pg, 'bkAt')
    R['ok_u3_5b_primera_evaluacion_pone_bkAt_hoy'] = es_dia(R['u3_5b_bkAt'], HOY)
    R['ok_u3_5b_no_pone_nudge_bk'] = nudge_de(await S(pg, 'nudge'), 'bk') is None
    R['ok_u3_5b_ese_dia_no_sale'] = not await sale(pg, 'bk_card')
    await ir(pg, 'debts'); await a_hoy(pg)   # cualquier cosa que guarde
    ls = await leer_ls(pg); R['errores_u3_5b'] = errs; await ctx.close()
    ctx, pg, errs = await nueva(reloj=dia(30)[0])
    await poner_ls(pg, ls); await a_hoy(pg)
    R['ok_u3_5b_queda_guardado_y_a_los_30_dias_sale'] = await sale(pg, 'bk_card')
    R['errores_u3_5b_dia30'] = errs; await ctx.close()
    # (c) con datos de ejemplo no se pone (ni al cargar ni al terminar un plan)
    ctx, pg, errs = await nueva()
    await con_estado(pg, est(demo='base')); await a_hoy(pg)
    R['ok_u3_5c_ejemplo_no_pone_bkAt'] = await S(pg, 'bkAt') == '__ausente__'
    R['errores_u3_5c'] = errs; await ctx.close()
    ctx, pg, errs = await nueva()
    await con_estado(pg, est(demo='base', planDone=False))
    R['info_u3_5c_termino'] = await armar_plan(pg); await a_hoy(pg)
    R['info_u3_5c_plan_demo'] = await S(pg, 'demo')
    R['ok_u3_5c_ejemplo_plan_no_pone_bkAt'] = R['info_u3_5c_plan_demo'] == '__ausente__' or await S(pg, 'bkAt') == '__ausente__'
    R['errores_u3_5c_plan'] = errs; await ctx.close()
    # «Guardar copia»: baja el archivo, pone bkAt y nudge.bk en hoy; el archivo es el mismo que «Descargar respaldo»
    ctx, pg, errs = await nueva()
    await con_estado(pg, est(bkAt=fecha(-30))); await a_hoy(pg)
    R['ok_control_u3_5_guardar_sale'] = await sale(pg, 'bk_card')
    R['info_u3_5_guardar_botones'] = (await tarjeta(pg, 'bk_card')).get('botones')
    nom, txt_ = await descarga(pg, lambda: tocar_en_tarjeta(pg, 'bk_card', 'bk_btn'))
    R['u3_5_guardar_archivo'] = nom
    R['u3_5_guardar_bkAt'] = await S(pg, 'bkAt'); R['u3_5_guardar_nudge'] = await S(pg, 'nudge')
    R['ok_u3_5_guardar_baja_el_archivo'] = bool(nom) and nom.endswith('.json')
    R['ok_u3_5_guardar_pone_bkAt_hoy'] = es_dia(R['u3_5_guardar_bkAt'], HOY)
    R['ok_u3_5_guardar_pone_nudge_bk_hoy'] = es_dia(nudge_de(R['u3_5_guardar_nudge'], 'bk'), HOY)
    R['ok_u3_5_guardar_la_esconde'] = not await sale(pg, 'bk_card')
    g = await estado_guardado(pg); R['ok_u3_5_guardar_queda_guardado'] = es_dia((g or {}).get('bkAt'), HOY) and es_dia(nudge_de((g or {}).get('nudge'), 'bk'), HOY)
    await mas(pg)
    nom2, txt2 = await descarga(pg, lambda: pg.click('#sheet.open [data-action=backup]'))
    try:
        a, b_ = json.loads(txt_), json.loads(txt2)
        dif = sorted(k for k in set(a) | set(b_) if a.get(k) != b_.get(k))
        R['u3_5_guardar_vs_descargar_campos_distintos'] = dif
        R['ok_u3_5_guardar_es_el_mismo_archivo_que_descargar'] = dif == [] and nom.split('-')[:2] == nom2.split('-')[:2]
    except Exception as ex:
        R['ok_u3_5_guardar_es_el_mismo_archivo_que_descargar'] = False; R['info_u3_5_archivos'] = [nom, nom2, str(ex)[:100]]
    R['errores_u3_5_guardar'] = errs; await ctx.close()
    # «Descargar respaldo» de Ajustes también los pone; el CSV no
    ctx, pg, errs = await nueva()
    await con_estado(pg, est(bkAt=fecha(-10))); await mas(pg)
    nom, _ = await descarga(pg, lambda: pg.click('#sheet.open [data-action=backup]'))
    R['ok_control_u3_5_ajustes_bajo'] = bool(nom)
    R['ok_u3_5_ajustes_pone_bkAt_hoy'] = es_dia(await S(pg, 'bkAt'), HOY)
    R['ok_u3_5_ajustes_pone_nudge_bk_hoy'] = es_dia(nudge_de(await S(pg, 'nudge'), 'bk'), HOY)
    R['errores_u3_5_ajustes'] = errs; await ctx.close()
    ctx, pg, errs = await nueva()
    await con_estado(pg, est(bkAt=fecha(-10))); await mas(pg)
    nom, _ = await descarga(pg, lambda: pg.click('#sheet.open [data-action=csv]'))
    R['ok_control_u3_5_csv_bajo'] = bool(nom) and nom.endswith('.csv')
    R['ok_u3_5_csv_no_cuenta'] = await S(pg, 'bkAt') == fecha(-10) and nudge_de(await S(pg, 'nudge'), 'bk') is None
    R['errores_u3_5_csv'] = errs; await ctx.close()
    # «Ahora no» el día 30: hasta el día 60
    ctx, pg, errs = await nueva()
    await con_estado(pg, est(bkAt=fecha(-30))); await a_hoy(pg)
    R['info_u3_5_toco_ahora_no'] = await tocar_en_tarjeta(pg, 'bk_card', 'name_later')
    R['ok_u3_5_ahora_no_la_esconde'] = not await sale(pg, 'bk_card')
    R['ok_u3_5_ahora_no_pone_nudge_bk_hoy'] = es_dia(nudge_de(await S(pg, 'nudge'), 'bk'), HOY)
    R['ok_u3_5_ahora_no_no_toca_bkAt'] = await S(pg, 'bkAt') == fecha(-30)
    ls = await leer_ls(pg); R['errores_u3_5_ahora_no'] = errs; await ctx.close()
    for n, quiere in ((29, False), (30, True)):    # días 59 y 60 contados desde bkAt
        ctx, pg, errs = await nueva(reloj=dia(n)[0])
        await poner_ls(pg, ls); await a_hoy(pg)
        R[f'ok_u3_5_dia{30 + n}_{"sale" if quiere else "no_sale"}'] = await sale(pg, 'bk_card') is quiere
        R[f'errores_u3_5_dia{30 + n}'] = errs; await ctx.close()
    # el bkAt del primer plan no cuenta como atendida: con bkAt de hoy y sin nudge, la de instalar (iPhone) sale
    ctx, pg, errs = await nueva(ua=UA['iphone_safari'])
    await con_estado(pg, est(bkAt=HOY)); await a_hoy(pg)
    R['ok_u3_5_bkAt_de_hoy_no_frena_la_de_instalar'] = await sale(pg, 'inst_card')
    R['errores_u3_5_instalar'] = errs; await ctx.close()
    return R


# ================================================================ U3-6
async def u3_6(nueva):
    """U3 prueba 6 · regla 5: nunca dos tarjetas a la vez, ni dos en la misma semana. Con las dos pendientes (iPhone, bkAt de hace 43 días) sale la de
    instalar y no la de copia; tras su «Ahora no» no sale la de copia ese día; la de copia espera 7 días contados desde nudge.inst, no desde bkAt (día 6
    no, día 8 sí: se mira instalada, donde la de instalar ya no compite; sin instalar, el día 8 vuelve la de instalar porque gana). Con datos de ejemplo
    no sale ninguna. Con la bienvenida a medias, Armá tu plan, el recorrido, una hoja o una confirmación abiertos, ninguna queda a la vista encima
    (cada caso con su control: en Hoy, sin nada abierto, la tarjeta sí sale).
    Se rompe si… salen dos, la de copia sale antes de 7 días desde el «Ahora no» de la de instalar, o aparece encima de una hoja."""
    R = {}
    dos = est(bkAt=fecha(-43))
    ctx, pg, errs = await nueva(ua=UA['iphone_safari'])
    await con_estado(pg, dos); await a_hoy(pg)
    c = await tarjetas(pg); R['u3_6_dos_pendientes'] = c
    R['ok_u3_6_gana_instalar'] = c['inst_card'] and not c['bk_card']
    R['ok_u3_6_nunca_dos'] = sum(c.values()) <= 1
    R['info_u3_6_toco_ahora_no'] = await tocar_en_tarjeta(pg, 'inst_card', 'name_later')
    c = await tarjetas(pg); R['u3_6_tras_ahora_no'] = c
    R['ok_u3_6_tras_ahora_no_ninguna_ese_dia'] = not any(c.values())
    await recargar(pg); await a_hoy(pg)
    R['ok_u3_6_tras_ahora_no_recargar_ninguna'] = not any((await tarjetas(pg)).values())
    ls = await leer_ls(pg); R['errores_u3_6_dos'] = errs; await ctx.close()
    for n, quiere in ((6, False), (8, True)):
        ctx, pg, errs = await nueva(ua=UA['iphone_safari'], init=[STANDALONE_MM], reloj=dia(n)[0])
        await poner_ls(pg, ls); await a_hoy(pg)
        c = await tarjetas(pg); R[f'u3_6_instalada_dia{n}'] = c
        R[f'ok_u3_6_instalada_dia{n}_copia_{"sale" if quiere else "no_sale"}'] = c['bk_card'] is quiere and not c['inst_card']
        R[f'errores_u3_6_dia{n}'] = errs; await ctx.close()
    ctx, pg, errs = await nueva(ua=UA['iphone_safari'], reloj=dia(8)[0])
    await poner_ls(pg, ls); await a_hoy(pg)
    c = await tarjetas(pg); R['u3_6_safari_dia8'] = c
    R['ok_u3_6_safari_dia8_vuelve_instalar_y_una_sola'] = c['inst_card'] and not c['bk_card']
    R['errores_u3_6_safari_dia8'] = errs; await ctx.close()
    # datos de ejemplo
    ctx, pg, errs = await nueva(ua=UA['iphone_safari'])
    await con_estado(pg, est(bkAt=fecha(-43), demo='base')); await a_hoy(pg)
    R['ok_u3_6_ejemplo_ninguna'] = not any((await tarjetas(pg)).values())
    R['errores_u3_6_ejemplo'] = errs; await ctx.close()
    # la bienvenida a medias (con datos que de otro modo darían tarjeta)
    ctx, pg, errs = await nueva(ua=UA['iphone_safari'])
    await con_estado(pg, est(bkAt=fecha(-43), onboarded=False), cerrar=False)
    R['info_u3_6_bienvenida_onb'] = await pg.evaluate("()=>typeof onb==='function'?onb():null")
    R['ok_u3_6_bienvenida_inicio_ninguna'] = not any((await tarjetas(pg)).values())
    if await pg.locator('[data-action=onb-next]').count():
        await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 400)
    R['ok_u3_6_bienvenida_a_medias_ninguna'] = not any((await tarjetas(pg)).values())
    R['errores_u3_6_bienvenida'] = errs; await ctx.close()
    # Armá tu plan, una hoja, una confirmación, el recorrido (iPhone: la de instalar)
    ctx, pg, errs = await nueva(ua=UA['iphone_safari'])
    await con_estado(pg, dos); await a_hoy(pg)
    R['ok_control_u3_6_hoy_sale'] = await sale(pg, 'inst_card')
    await abrir_armar_plan(pg)
    R['info_u3_6_wiz_paso'] = await pg.evaluate("()=>typeof wiz!=='undefined'&&wiz?wiz.step:null")
    d1, d2 = await tarjeta(pg, 'inst_card'), await tarjeta(pg, 'bk_card')
    R['ok_u3_6_arma_tu_plan_ninguna_encima'] = not d1.get('encima') and not d2.get('encima')
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await con_estado(pg, dos); await a_hoy(pg)
    ok = await pg.evaluate("""()=>{""" + N_JS + """const t=I18N[S.lang].paid_btn;const b=[...document.querySelectorAll('#view button')].find(x=>n(x.textContent)===n(t));
      if(b){b.setAttribute('data-v762','1');return true}return false}""")
    if ok:
        await pg.click('[data-v762="1"]'); await esperar(pg, 600)
    R['info_u3_6_hoja_abierta'] = (await pg.evaluate(HOJA_JS))['abierta']
    d1 = await tarjeta(pg, 'inst_card')
    R['ok_u3_6_hoja_no_queda_debajo_de_la_tarjeta'] = R['info_u3_6_hoja_abierta'] and not d1.get('encima')
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await esperar(pg, 400)
    await pg.evaluate("()=>{ask(t('reset_confirm'),t('erase'))}"); await esperar(pg, 500)
    R['info_u3_6_confirmacion_abierta'] = await pg.is_visible('#confirmYes')
    d1 = await tarjeta(pg, 'inst_card')
    R['ok_u3_6_confirmacion_ninguna_encima'] = R['info_u3_6_confirmacion_abierta'] and not d1.get('encima')
    await confirmar(pg, si=False)
    R['ok_control_u3_6_sin_nada_abierto_vuelve'] = await sale(pg, 'inst_card')
    R['errores_u3_6_abiertos'] = errs; await ctx.close()
    ctx, pg, errs = await nueva(ua=UA['iphone_safari'])
    await con_estado(pg, est(bkAt=fecha(-43))); await a_hoy(pg)
    R['ok_control_u3_6_recorrido_antes_sale'] = await sale(pg, 'inst_card')
    await mas(pg, 'ayuda'); await pg.click('#sheet.open [data-action=tour]'); await esperar(pg, 1200)   # «Ver el recorrido otra vez» (Más): el recorrido de Hoy
    R['info_u3_6_recorrido_abierto'] = await pg.evaluate("()=>{const e=document.getElementById('tour');return !!e&&!e.hidden&&e.getBoundingClientRect().height>0}")
    d1, d2 = await tarjeta(pg, 'inst_card'), await tarjeta(pg, 'bk_card')
    R['ok_u3_6_recorrido_ninguna_encima'] = R['info_u3_6_recorrido_abierto'] and not d1.get('encima') and not d2.get('encima')
    R['errores_u3_6_recorrido'] = errs; await ctx.close()
    return R


# ================================================================ U3-7
async def restaurar(pg, datos):
    f = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False, encoding='utf-8'); json.dump(datos, f, ensure_ascii=False); f.close()
    await abrir_ajustes(pg)
    await pg.set_input_files('#restoreFile', f.name); await esperar(pg, 600)
    c = await confirmar(pg)
    os.unlink(f.name)
    return c


async def u3_7(nueva):
    """U3 prueba 7 · regla 6 (okFile): un archivo con bkAt:"no es fecha" (y "2026-13-45") o nudge roto ("roto", {inst:"ayer", bk:12345}) entra sin «NaN» y sin
    caerse, y esos valores se descartan (quedan ausentes o en una fecha ISO válida que no es la rota). En la misma corrida, un archivo con bkAt y nudge válidos
    conserva el bkAt. También: el archivo de «Descargar respaldo» trae bkAt y nudge (regla 6: «Sí van en el archivo de respaldo»).
    3A (16 oct, tarde): restaurar NO toma el nudge del archivo: en la misma corrida, el teléfono sin nudge sigue sin nudge y el que tenía uno propio conserva
    el suyo, aunque el archivo traiga un nudge válido (control: el archivo sí lo trae y el teléfono sí tenía el suyo antes). El bkAt válido sí entra.
    Se rompe si… okFile no los valida (la fecha rota queda en S y puede dar NaN), o el nudge del archivo entra al restaurar."""
    R = {}
    ctx, pg, errs = await nueva()
    await con_estado(pg, est(bkAt='2026-09-15', nudge={'inst': '2026-09-20', 'bk': '2026-09-15'}))
    await mas(pg)
    nom, txt_ = await descarga(pg, lambda: pg.click('#sheet.open [data-action=backup]'))
    R['info_u3_7_archivo'] = nom
    base = json.loads(txt_) if nom else None
    R['ok_u3_7_el_archivo_trae_bkAt_y_nudge'] = bool(base) and es_fecha_iso(base.get('bkAt')) and isinstance(base.get('nudge'), dict)
    R['errores_u3_7_bajar'] = errs; await ctx.close()
    if not base:
        return R
    base = {k: v for k, v in base.items() if k not in ('bkAt', 'nudge')}
    base['debts'] = [dict(x, name='Archivo ' + x['name']) for x in base['debts']]   # para ver que el archivo entró
    nombres = [x['name'] for x in base['debts']]
    malos = [('bkAt_texto', {'bkAt': 'no es fecha'}), ('bkAt_mes_13', {'bkAt': '2026-13-45'}), ('nudge_texto', {'nudge': 'roto'}),
             ('nudge_campos', {'nudge': {'inst': 'ayer', 'bk': 12345}}), ('todo_roto', {'bkAt': 'no es fecha', 'nudge': {'inst': 'NaN', 'bk': None}})]
    for nom_, extra in malos:
        ctx, pg, errs = await nueva()
        await con_estado(pg, est(lang='es'))
        R[f'info_u3_7_{nom_}_confirmo'] = await restaurar(pg, dict(base, **extra))
        await a_hoy(pg)
        R[f'ok_u3_7_{nom_}_entra'] = [x['name'] for x in await pg.evaluate("()=>S.debts")] == nombres
        b, nd = await S(pg, 'bkAt'), await S(pg, 'nudge')
        R[f'u3_7_{nom_}_queda'] = [b, nd]
        malo_b = extra.get('bkAt'); malo_n = extra.get('nudge')
        R[f'ok_u3_7_{nom_}_bkAt_descartado'] = b == '__ausente__' or (es_fecha_iso(b) and b != malo_b)
        R[f'ok_u3_7_{nom_}_nudge_descartado'] = nd == '__ausente__' or nd is None or (isinstance(nd, dict) and all(nd.get(c) is None or es_fecha_iso(nd.get(c)) for c in ('inst', 'bk')))
        R[f'ok_u3_7_{nom_}_sin_nan_hoy'] = await sin_nan(pg)
        await recargar(pg); await a_hoy(pg)
        R[f'ok_u3_7_{nom_}_recargar_sin_nan'] = await sin_nan(pg) and [x['name'] for x in await pg.evaluate("()=>S.debts")] == nombres
        R[f'errores_u3_7_{nom_}'] = errs; await ctx.close()
    # bueno: bkAt válido entra; el nudge del archivo NO (3A). Dos teléfonos: uno sin nudge y otro con el suyo
    bueno = dict(base, bkAt='2026-09-15', nudge={'inst': '2026-09-20', 'bk': '2026-09-15'})
    ctx, pg, errs = await nueva()
    await con_estado(pg, est())
    R['ok_control_u3_7_bueno_sin_nudge_antes'] = sin_nudge(await S(pg, 'nudge'))
    R['info_u3_7_bueno_confirmo'] = await restaurar(pg, bueno)
    await a_hoy(pg)
    R['ok_control_u3_7_bueno_entra'] = [x['name'] for x in await pg.evaluate("()=>S.debts")] == nombres
    R['u3_7_bueno_queda'] = [await S(pg, 'bkAt'), await S(pg, 'nudge')]
    R['ok_u3_7_bueno_conserva_bkAt'] = R['u3_7_bueno_queda'][0] == '2026-09-15'
    R['ok_u3_7_bueno_no_toma_el_nudge_del_archivo'] = sin_nudge(R['u3_7_bueno_queda'][1])
    R['errores_u3_7_bueno'] = errs; await ctx.close()
    propio = con_yp({'inst': '2026-08-01', 'bk': '2026-08-02'})  # el suyo, con la marca de «¿Ya pagaste?» (6bo.9 punto 3)
    ctx, pg, errs = await nueva()
    await con_estado(pg, est(bkAt='2026-08-02', nudge=dict(propio)))
    R['ok_control_u3_7_bueno_propio_lo_tenia_antes'] = await S(pg, 'nudge') == propio
    R['info_u3_7_bueno_propio_confirmo'] = await restaurar(pg, bueno)
    await a_hoy(pg)
    R['ok_control_u3_7_bueno_propio_entra'] = [x['name'] for x in await pg.evaluate("()=>S.debts")] == nombres
    R['u3_7_bueno_propio_queda'] = [await S(pg, 'bkAt'), await S(pg, 'nudge')]
    R['ok_u3_7_bueno_propio_conserva_bkAt_del_archivo'] = R['u3_7_bueno_propio_queda'][0] == '2026-09-15'
    R['ok_u3_7_bueno_propio_conserva_su_nudge'] = R['u3_7_bueno_propio_queda'][1] == propio
    await recargar(pg); await a_hoy(pg)
    g = await estado_guardado(pg) or {}
    R['ok_u3_7_bueno_propio_lo_guardado_igual'] = g.get('nudge') == propio and g.get('bkAt') == '2026-09-15'
    R['errores_u3_7_bueno_propio'] = errs; await ctx.close()
    return R


# ================================================================ U3-7b
async def u3_7b(nueva):
    """U3 prueba 7b · «Construido en la v7.62», viñeta «Fechas» (spec de la rama App, 16 oct): una fecha futura en bkAt o en nudge se descarta como una
    fecha rota, al restaurar un archivo (okFile/restaurar) y al cargar lo guardado; si no, escondería las tarjetas sin límite. Fechas de un año después
    de hoy (reloj fijo, 2 oct 2026 → 2027-10-02): el archivo entra, bkAt y nudge.inst/nudge.bk futuros se descartan y las tarjetas vuelven a salir con sus
    reglas (la de instalar en iPhone/Safari enseguida; la de copia a los 30 días del bkAt que pone la regla 4b). Control de la misma corrida: con fechas de
    ayer, el bkAt del archivo se conserva y el nudge del archivo NO entra al restaurar (3A, 16 oct tarde): sin nudge propio no frena la de instalar, y con uno
    propio se queda el propio. Lo guardado (carga) con nudge de ayer sí se conserva y sí frena la de instalar (la puerta de 7 días lo usa; 3A no lo toca).
    Se rompe si… okFile o la carga aceptan una fecha futura (la tarjeta de instalar no sale, o bkAt queda en 2027 y la de copia no sale nunca)."""
    R = {}
    FUT, AYER = fecha(365), fecha(-1)
    ctx, pg, errs = await nueva()
    await con_estado(pg, est(bkAt=AYER)); await mas(pg)
    nom, txt_ = await descarga(pg, lambda: pg.click('#sheet.open [data-action=backup]'))
    base = json.loads(txt_) if nom else None
    R['ok_u3_7b_archivo_base'] = bool(base)
    R['errores_u3_7b_bajar'] = errs; await ctx.close()
    if not base:
        return R
    base = {k: v for k, v in base.items() if k not in ('bkAt', 'nudge')}
    base['debts'] = [dict(x, name='Archivo ' + x['name']) for x in base['debts']]
    nombres = [x['name'] for x in base['debts']]
    futuro = {'bkAt': FUT, 'nudge': {'inst': FUT, 'bk': FUT}}
    ayer = {'bkAt': AYER, 'nudge': {'inst': AYER, 'bk': AYER}}

    def descartado(b, nd):
        okb = b == '__ausente__' or b is None or (es_fecha_iso(b) and b[:10] <= HOY)
        okn = nd == '__ausente__' or nd is None or (isinstance(nd, dict) and all(nd.get(c) is None or (es_fecha_iso(nd.get(c)) and nd[c][:10] <= HOY) for c in ('inst', 'bk')))
        return okb, okn

    # 1) restaurar un archivo con fechas futuras (iPhone/Safari: la de instalar tiene que poder salir)
    ctx, pg, errs = await nueva(ua=UA['iphone_safari'])
    await con_estado(pg, est(bkAt=AYER))
    R['info_u3_7b_archivo_futuro_confirmo'] = await restaurar(pg, dict(base, **futuro))
    await a_hoy(pg)
    R['ok_u3_7b_archivo_futuro_entra'] = [x['name'] for x in await pg.evaluate("()=>S.debts")] == nombres
    b, nd = await S(pg, 'bkAt'), await S(pg, 'nudge'); R['u3_7b_archivo_futuro_queda'] = [b, nd]
    okb, okn = descartado(b, nd)
    R['ok_u3_7b_archivo_futuro_bkAt_descartado'] = okb
    R['ok_u3_7b_archivo_futuro_nudge_descartado'] = okn
    R['ok_u3_7b_archivo_futuro_sin_nan'] = await sin_nan(pg)
    await recargar(pg); await a_hoy(pg)
    R['ok_u3_7b_archivo_futuro_recargar_sale_la_de_instalar'] = await sale(pg, 'inst_card')
    R['errores_u3_7b_archivo_futuro'] = errs; await ctx.close()
    # 2) lo guardado con fechas futuras (computadora: la de copia; iPhone: la de instalar)
    ctx, pg, errs = await nueva(ua=UA['iphone_safari'])
    await con_estado(pg, est(**futuro)); await a_hoy(pg)
    b, nd = await S(pg, 'bkAt'), await S(pg, 'nudge'); R['u3_7b_guardado_futuro_queda'] = [b, nd]
    okb, okn = descartado(b, nd)
    R['ok_u3_7b_guardado_futuro_bkAt_descartado'] = okb
    R['ok_u3_7b_guardado_futuro_nudge_descartado'] = okn
    R['ok_u3_7b_guardado_futuro_sale_la_de_instalar'] = await sale(pg, 'inst_card')
    R['errores_u3_7b_guardado_futuro'] = errs; await ctx.close()
    ctx, pg, errs = await nueva()
    await con_estado(pg, est(**futuro)); await a_hoy(pg)
    await ir(pg, 'debts'); await a_hoy(pg)
    ls = await leer_ls(pg); R['errores_u3_7b_guardado_futuro_copia'] = errs; await ctx.close()
    ctx, pg, errs = await nueva(reloj=dia(30)[0])
    await poner_ls(pg, ls); await a_hoy(pg)
    R['u3_7b_guardado_futuro_dia30_bkAt'] = await S(pg, 'bkAt')
    R['ok_u3_7b_guardado_futuro_a_los_30_dias_sale_la_de_copia'] = await sale(pg, 'bk_card')
    R['errores_u3_7b_guardado_futuro_dia30'] = errs; await ctx.close()
    # control: bkAt de ayer del archivo se conserva; su nudge no entra (3A) -> sin nudge propio la de instalar sale; con uno propio se queda el propio
    ctx, pg, errs = await nueva(ua=UA['iphone_safari'])
    await con_estado(pg, est(bkAt=fecha(-3)))
    R['info_u3_7b_archivo_ayer_confirmo'] = await restaurar(pg, dict(base, **ayer))
    await a_hoy(pg)
    R['ok_control_u3_7b_archivo_ayer_entra'] = [x['name'] for x in await pg.evaluate("()=>S.debts")] == nombres
    R['u3_7b_archivo_ayer_queda'] = [await S(pg, 'bkAt'), await S(pg, 'nudge')]
    R['ok_control_u3_7b_archivo_ayer_se_conserva_el_bkAt'] = R['u3_7b_archivo_ayer_queda'][0] == AYER
    R['ok_control_u3_7b_archivo_ayer_no_toma_el_nudge'] = sin_nudge(R['u3_7b_archivo_ayer_queda'][1])
    await recargar(pg); await a_hoy(pg)
    R['ok_control_u3_7b_archivo_ayer_no_frena_la_de_instalar'] = await sale(pg, 'inst_card')
    R['errores_u3_7b_archivo_ayer'] = errs; await ctx.close()
    propio = con_yp({'inst': fecha(-10), 'bk': fecha(-10)})  # el suyo, con la marca de «¿Ya pagaste?» (6bo.9 punto 3)
    ctx, pg, errs = await nueva(ua=UA['iphone_safari'])
    await con_estado(pg, est(bkAt=fecha(-3), nudge=dict(propio)))
    R['ok_control_u3_7b_propio_lo_tenia_antes'] = await S(pg, 'nudge') == propio
    R['info_u3_7b_propio_confirmo'] = await restaurar(pg, dict(base, **ayer))
    await a_hoy(pg)
    R['u3_7b_propio_queda'] = [await S(pg, 'bkAt'), await S(pg, 'nudge')]
    R['ok_control_u3_7b_propio_entra'] = [x['name'] for x in await pg.evaluate("()=>S.debts")] == nombres
    R['ok_control_u3_7b_propio_se_conserva_el_bkAt'] = R['u3_7b_propio_queda'][0] == AYER
    R['ok_control_u3_7b_propio_se_queda_su_nudge'] = R['u3_7b_propio_queda'][1] == propio
    await recargar(pg); await a_hoy(pg)
    R['ok_control_u3_7b_propio_con_sus_fechas_sale_la_de_instalar'] = await sale(pg, 'inst_card')
    R['errores_u3_7b_propio'] = errs; await ctx.close()
    ctx, pg, errs = await nueva(ua=UA['iphone_safari'])
    await con_estado(pg, est(**ayer)); await a_hoy(pg)
    R['u3_7b_guardado_ayer_queda'] = [await S(pg, 'bkAt'), await S(pg, 'nudge')]
    R['ok_control_u3_7b_guardado_ayer_se_conserva'] = R['u3_7b_guardado_ayer_queda'] == [AYER, con_yp({'inst': AYER, 'bk': AYER})]  # con la marca de «¿Ya pagaste?» que pone est() (6bo.9 punto 3)
    R['ok_control_u3_7b_guardado_ayer_frena_la_de_instalar'] = not await sale(pg, 'inst_card')
    R['errores_u3_7b_guardado_ayer'] = errs; await ctx.close()
    return R


# ================================================================ U3-8
async def u3_8(nueva):
    """U3 prueba 8 (negativa) · regla 6: bkAt y nudge son de cada teléfono, no van en SH_KEYS. Teléfono A (respaldo encendido con window.HC_RESPALDO=true,
    servidor/local.mjs) con bkAt y nudge puestos activa el respaldo; lo que comparte (shared()) no los trae, y el teléfono B que se conecta con la clave de
    rescate recibe el plan (caso positivo: las deudas llegan) pero no el bkAt ni el nudge de A.
    Se rompe si… se agregan a SH_KEYS."""
    R = {}
    srv, api, listo = await servidor()
    R['ok_u3_8_servidor_listo'] = listo
    try:
        init = [f"window.HC_API='{api}';", RESPALDO_ON]
        A_BK, A_N = '2026-08-15', {'inst': '2026-09-20', 'bk': '2026-09-21'}
        ca, A, ea = await nueva(init=init)
        await con_estado(A, estado([deuda('a', 'Tarjeta de A', 'card', 300000, 15000, 5, apr=36)], bkAt=A_BK, nudge=A_N))
        R['ok_control_u3_8_A_tiene_bkAt_y_nudge'] = await S(A, 'bkAt') == A_BK and await S(A, 'nudge') == A_N
        clave = await encender_respaldo(A)
        R['ok_control_u3_8_A_respaldo_encendido'] = await A.evaluate("()=>!!SY")
        sh = await A.evaluate("()=>typeof shared==='function'?Object.keys(shared()):null")
        R['info_u3_8_shared_claves'] = sh
        R['ok_u3_8_shared_sin_bkAt_ni_nudge'] = sh is None or ('bkAt' not in sh and 'nudge' not in sh)
        cb, B, eb = await nueva(init=init)
        boton = await B.evaluate("""()=>{""" + N_JS + """const t=I18N[S.lang].ob_join;const b=[...document.querySelectorAll('button')].find(x=>n(x.textContent)===n(t));
          if(b){b.setAttribute('data-v762','1');return true}return false}""")
        if boton:
            await B.click('[data-v762="1"]'); await esperar(B, 500)
        else:
            await B.evaluate("shSyncJoin()"); await esperar(B, 500)
        await B.fill('#syIn', clave); await B.click('[data-action=sync-join-go]')
        try:
            await B.wait_for_function("()=>!onb()&&!!SY", timeout=20000)
        except Exception:
            pass
        await esperar(B, 1500)
        R['ok_control_u3_8_B_recibio_el_plan'] = [x['name'] for x in await B.evaluate("()=>S.debts")] == ['Tarjeta de A']
        R['u3_8_B_queda'] = [await S(B, 'bkAt'), await S(B, 'nudge')]
        R['ok_u3_8_B_no_trae_el_bkAt_de_A'] = R['u3_8_B_queda'][0] != A_BK
        R['ok_u3_8_B_no_trae_el_nudge_de_A'] = R['u3_8_B_queda'][1] != A_N and nudge_de(R['u3_8_B_queda'][1], 'inst') != A_N['inst'] and nudge_de(R['u3_8_B_queda'][1], 'bk') != A_N['bk']
        R['errores_u3_8_A'] = ea; R['errores_u3_8_B'] = eb
        await ca.close(); await cb.close()
    finally:
        srv.terminate()
    return R


# ================================================================ U3-9
async def u3_9(nueva):
    """U3 prueba 9 (negativa) · regla 6: con bkAt y nudge puestos (y comprobado que están: caso positivo de la misma corrida), «Borrar todo» los deja
    ausentes, en S, en lo guardado y después de recargar.
    Se rompe si… reset no los borra."""
    R = {}
    ctx, pg, errs = await nueva()
    await con_estado(pg, est(bkAt='2026-09-15', nudge={'inst': '2026-09-20', 'bk': '2026-09-15'})); await a_hoy(pg)
    R['ok_control_u3_9_antes_estan'] = await S(pg, 'bkAt') == '2026-09-15' and nudge_de(await S(pg, 'nudge'), 'bk') == '2026-09-15'
    await mas(pg); await pg.click('#sheet.open [data-action=reset]'); await esperar(pg, 500)
    R['info_u3_9_confirmo'] = await confirmar(pg)
    R['ok_control_u3_9_borro'] = await pg.evaluate("()=>typeof onb==='function'?onb():!S.onboarded")
    aus = lambda v: v in ('__ausente__', None)  # noqa: E731
    R['u3_9_despues'] = [await S(pg, 'bkAt'), await S(pg, 'nudge')]
    R['ok_u3_9_S_sin_bkAt_ni_nudge'] = aus(R['u3_9_despues'][0]) and aus(R['u3_9_despues'][1])
    g = await estado_guardado(pg)
    R['ok_u3_9_guardado_sin_bkAt_ni_nudge'] = g is None or (g.get('bkAt') is None and g.get('nudge') is None)
    await recargar(pg)
    R['ok_u3_9_recargar_sin_bkAt_ni_nudge'] = aus(await S(pg, 'bkAt')) and aus(await S(pg, 'nudge'))
    R['errores_u3_9'] = errs; await ctx.close()
    return R


# ================================================================ U3-10
ESPERADOS = {   # el spec da estas frases tal cual (U3, «Textos»); inst_s1–inst_s3 son provisionales: solo se pide que estén en los dos idiomas
    'es': {'inst_card': 'Ponela en tu inicio para que tus datos estén más seguros.', 'inst_how': 'Cómo', 'inst_h': 'Ponela en tu inicio',
           'inst_b': 'Así tus datos están más seguros.', 'inst_card_and': 'Instalala: abre más rápido.', 'inst_android': 'Instalar',
           'bk_card': 'Guardá una copia de tus datos.', 'bk_btn': 'Guardar', 'name_later': 'Ahora no', 'sheet_ok': 'Entendido'},
    'en': {'inst_card': 'Add it to your Home Screen to keep your data safer.', 'inst_how': 'How', 'inst_h': 'Add it to your Home Screen',
           'inst_b': 'Your data is safer that way.', 'inst_card_and': 'Install it: it opens faster.', 'inst_android': 'Install',
           'bk_card': 'Save a copy of your data.', 'bk_btn': 'Save', 'name_later': 'Not now', 'sheet_ok': 'Got it'},
}
NUEVAS = ['inst_card', 'inst_how', 'inst_h', 'inst_b', 'inst_s1', 'inst_s2', 'inst_s3', 'inst_card_and', 'inst_android', 'bk_card', 'bk_btn']


async def medir(pg, R, k, clave):
    """Hoy: «Ya pagué» visible sin desplazar y la tarjeta (si hay) sin nada fuera ni cortado."""
    await pg.evaluate("()=>scrollTo(0,0)"); await esperar(pg, 200)
    y = await pg.evaluate(YA_PAGUE_JS); R[f'u3_10_{k}_ya_pague'] = y
    # el spec pide «Ya pagué» sin desplazar a 320×568 (regla 2, prueba 10); a 360 y 390 solo se anota (el alto de esas pantallas es elección de esta prueba)
    R[f'{"ok" if k.startswith("320_") else "info"}_u3_10_{k}_ya_pague_visible_sin_desplazar'] = bool(y.get('visible'))
    if clave:
        c = await pg.evaluate(CABE_JS, clave); R[f'u3_10_{k}_cabe'] = c
        R[f'ok_u3_10_{k}_la_tarjeta_esta'] = c['tarjeta'] and await sale(pg, clave)
        R[f'ok_u3_10_{k}_todo_cabe'] = c['cabe']
    else:
        c = await pg.evaluate(CABE_JS, 'inst_card'); R[f'ok_u3_10_{k}_pagina_cabe'] = not any('a lo ancho' in p and 'página' in p for p in c['problemas'])
        R[f'ok_u3_10_{k}_sin_tarjeta'] = not any((await tarjetas(pg)).values())


async def u3_10(nueva):
    """U3 prueba 10 · reglas 2, 4 y 7 (ESTADO §7b, §9): a 320×568, 360 y 390, de día y de noche, en español y en inglés: «Ya pagué» visible sin desplazar
    con la tarjeta de instalar puesta y, por separado, con la de copia, las dos sin la tarjeta del nombre (nameAsked true); en la misma corrida, el control
    sin tarjeta, donde «Ya pagué» también está visible. Nada se sale ni se corta (tarjeta y hoja de «Cómo»). La de Android a 320×568 (ES y EN).
    Paridad ES/EN de las claves nuevas, con las frases del spec tal cual (menos inst_s1–inst_s3, provisionales), y ninguna clave empieza con «ins_»
    salvo `ins_bad` (v7.116, spec 6bu.16 y 6bu.11, con su texto).
    Se rompe si… se usa «ins_», un texto se sale solo en inglés, o la tarjeta empuja «Ya pagué» fuera de la pantalla a 320."""
    R = {}
    ctx, pg, errs = await nueva()
    d = await pg.evaluate("""(ks)=>{const o={};for(const L of ['es','en'])o[L]=Object.fromEntries(ks.map(k=>[k,typeof I18N[L][k]==='string'?I18N[L][k]:null]));
      o.ins=Object.keys(I18N.es).concat(Object.keys(I18N.en)).filter(k=>k.startsWith('ins_'));
      o.inst=[...new Set(Object.keys(I18N.es).concat(Object.keys(I18N.en)).filter(k=>k.startsWith('inst_')))].filter(k=>!(k in I18N.es)||!(k in I18N.en));return o}""", NUEVAS)
    R['u3_10_textos'] = {L: d[L] for L in ('es', 'en')}
    R['ok_u3_10_paridad_las_11_en_los_dos'] = all(d[L][k] for L in ('es', 'en') for k in NUEVAS) and d['inst'] == []
    for L in ('es', 'en'):
        dd = await pg.evaluate("(L)=>({name_later:I18N[L].name_later,sheet_ok:I18N[L].sheet_ok})", L)
        malos = [k for k, v in ESPERADOS[L].items() if (d[L].get(k) if k in d[L] else dd.get(k)) != v]
        R[f'ok_u3_10_textos_del_spec_{L}'] = malos == []
        R[f'u3_10_textos_distintos_{L}'] = malos
    # v7.116 · spec 6bu.16 (b2-5, Wil 13 nov) y 6bu.11: `ins_bad` es la única clave «ins_» aprobada, con su texto en los dos idiomas; cualquier otra sigue
    # haciendo fallar la prueba
    R['ok_u3_10_ninguna_clave_ins_'] = sorted(d['ins']) == ['ins_bad', 'ins_bad']
    R['info_u3_10_claves_ins_'] = sorted(set(d['ins']))
    ib = await pg.evaluate("()=>[I18N.es.ins_bad,I18N.en.ins_bad]")
    R['ok_u3_10_ins_bad_texto_del_spec'] = ib == ['La póliza tiene que ser menos que la cuota.', 'Insurance must be less than the installment.']
    R['errores_u3_10_textos'] = errs; await ctx.close()
    for W, H in ((320, 568), (360, 740), (390, 844)):
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                base = f'{W}_{tema}_{lang}'
                variantes = [('control', [STANDALONE_MM], est(theme=tema, lang=lang, bkAt=fecha(-7)), None),
                             ('instalar', [], est(theme=tema, lang=lang, bkAt=fecha(-7)), 'inst_card'),
                             ('copia', [STANDALONE_MM], est(theme=tema, lang=lang, bkAt=fecha(-40)), 'bk_card')]
                for nom, init, e, clave in variantes:
                    k = f'{base}_{nom}'
                    ctx, pg, errs = await nueva(W=W, H=H, ua=UA['iphone_safari'], init=init, color_scheme=tema, locale='es-CR' if lang == 'es' else 'en-US')
                    await con_estado(pg, e); await a_hoy(pg)
                    R[f'info_u3_10_{k}_nombre'] = await pg.evaluate("()=>!!document.getElementById('nameCard')")
                    await medir(pg, R, k, clave)
                    if nom == 'instalar':
                        await tocar_en_tarjeta(pg, 'inst_card', 'inst_how')
                        h = await pg.evaluate(HOJA_JS); R[f'u3_10_{k}_hoja_como'] = h['problemas']
                        R[f'ok_u3_10_{k}_hoja_como_cabe'] = h['abierta'] and h['problemas'] == []
                    R[f'errores_u3_10_{k}'] = errs; await ctx.close()
    for lang in ('es', 'en'):
        k = f'320_light_{lang}_android'
        ctx, pg, errs = await nueva(W=320, H=568, ua=UA['android'], init=[BIP], locale='es-CR' if lang == 'es' else 'en-US')
        await con_estado(pg, est(lang=lang, planDone=False))
        await armar_plan(pg); await a_hoy(pg)
        await medir(pg, R, k, 'inst_card_and')
        R[f'errores_u3_10_{k}'] = errs; await ctx.close()
    return R


CASOS = [('u1-4', u1_4), ('u1-4b', u1_4b), ('u3-1', u3_1), ('u3-2', u3_2), ('u3-3', u3_3), ('u3-4', u3_4), ('u3-5', u3_5),
         ('u3-6', u3_6), ('u3-7', u3_7), ('u3-7b', u3_7b), ('u3-8', u3_8), ('u3-9', u3_9), ('u3-10', u3_10)]


async def principal():
    fallan = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)

        async def nueva(W=390, H=844, reloj=RELOJ, locale='es-CR', reducir=True, init=(), ua=None, **kw):
            o = dict(viewport={'width': W, 'height': H}, locale=locale, service_workers='block', timezone_id='America/Costa_Rica',
                     reduced_motion='reduce' if reducir else 'no-preference')
            if ua:
                o['user_agent'] = ua
            o.update(kw)
            ctx = await b.new_context(**o)
            ctx.set_default_timeout(10000); ctx.set_default_navigation_timeout(45000)
            for s in init:
                await ctx.add_init_script(s)
            pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
            if reloj:
                await pg.clock.install(time=reloj)
            await pg.goto(APP); await esperar(pg, 700)
            return ctx, pg, errs

        for nombre, fn in CASOS:
            if SOLO and nombre not in SOLO:
                continue
            try:
                R = await fn(nueva)
            except Exception as ex:
                R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:400],
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'v762test' in l][-4:]}
            malos = [k for k, v in R.items() if k.startswith('ok_') and not v]
            if 'excepcion' in R:
                malos.append('excepcion')
            errs = [x for k, v in R.items() if k.startswith('errores') for x in (v or [])]
            if errs:
                malos.append('errores de consola')
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos)
            print(json.dumps({'caso': nombre, 'app': FUENTE, **R}, ensure_ascii=False, indent=1)); sys.stdout.flush()
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': 'v762test', 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, 'v762test falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(principal())
