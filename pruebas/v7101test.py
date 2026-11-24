"""v7101test.py · prueba de aceptación de la v7.101 (spec 6ba.7, 6ba.8 y 6ba.9: hojas que pasan de cajitas a filas o a un titular).

Desde la v7.102 sigue también 6bb (el encabezado B en todo historial, «Otros» opción 4, la clave bg_de_total): con la v7.101 fallan historial,
deuda-hist, pagaste-color, otros e idioma, que es lo que 6bb cambió.

Regla 12: la escribió un agente que NO construyó la v7.101, desde el texto de 6ba.7–6ba.9. De la app se usa solo lo que ya existía en la v7.100
para LLEGAR (el estado en localStorage, las funciones que abren cada hoja: shMonth, shMove, shPays, shWhy, shHist, shPerDay, shBgList, shBgGroup,
shAlbum, shTotal, shSavNext, shWay, shYearlyView, shIng, shGasto, closeSheet, targetDebt) y para LEER (#sheetBody, I18N, WEBP, las clases que ya
existían: .big, .runway, .cajita, .row-btn, .mp-row, .doors, .card-art). Las cajitas de la v7.100 son `.cajita` (función cajita()).

Los oráculos no salen del código nuevo:
  · los números de las filas son los de las cajitas de la v7.100 con el mismo estado (6ba.9 1: «mismos rótulos, mismos números y el mismo orden»);
  · las sumas del historial se calculan aquí, en Python, desde los pagos sembrados (principal = total − intereses − póliza; horas como payHours);
  · lo que «vuelve a la v7.100» (shBgGroup, shAlbum, shTotal con una deuda) se compara con el innerHTML de la v7.100 (sin las data: URL).
La v7.100 sale de `git show 258cef43:app/index.html` (o V7100_REF=archivo).

Casos (uno por punto del spec; SOLO=id,id corre esos):
  mes            6ba.7   Pagos de este mes V1: «Por pagar» gris, el número (suma de las pendientes), «Pagaste {monto}» (las pagadas más lo ya pagado
                         de una fila a medias), barra --cta; con y sin pago a medias; las filas iguales a la v7.100
  mover          6ba.7   Qué podés mover V1: «No alcanza por» con el número de Tu plata, sin barra, puertas a 40 px; si alcanza, sin titular
  mover-dibujo   6ba.8 7 coins_move en shMove (día y noche); wallet_mini sigue en Por día y lo básico
  historial      6ba.7 + 6bb.3  Historial de pagos V2 («Pagaste en total» debajo del número, color de .hint): total = bajó + intereses = suma de los pagos; barra partida --accent/--apricot; leyenda; filas; lista a 14 px
  porque         6ba.7   ¿Cuál me conviene?: «Empezás por» y el nombre (700, 30–42 px, con esc()); rayas arriba de cada explicación; una deuda: como antes
  deuda-hist     6ba.8 1 + 6bb.3  historial de una deuda (tarjeta, préstamo, cuotas y una quitada): el encabezado B en todas (título 16 px negrita,
                 22 px arriba; «Pagaste en total» debajo del número). Las cuentas de la v7.100 y de Python
                 (v7.114, 6bp.1 reglas 2 y 11) «Bajó la deuda», en la barra y en su punto, va con el color de la deuda (--ring-N); la quitada, --accent
  pagaste-color  6bb.3      en toda deuda, «Pagaste en total» debajo, con el color de las demás .hint
  deuda-datos    6ba.9 1 e  «Sus datos» en filas (4; 5 en el préstamo); «No la sé» a 320 sin salirse y a 12 px del rótulo (12 ± 1,5; no 24)
                 (v7.114, 6bp.1 regla 6) después de esas, una sola fila más: «Color», con el nombre del color de la deuda (6bp.2) y «›»
  ahorro         6ba.9 1 a  Siguiente paso en filas (con ahorro al mes, sin él con la frase, con los tres meses)
  camino         6ba.9 1 b  Cuánto del camino llevás: dos filas; la barra, la frase y la línea de abajo se quedan
  gasto-anio     6ba.9 1 c  Sus datos de un gasto del año en filas
  te-llega       6ba.9 1 d  Lo que te llega en filas (con y sin quincena); «llega en diciembre» debajo de «Aguinaldo»
  rayas          6ba.9 1    filas: rótulo a la izquierda, número a la derecha, raya arriba y abajo; la última sin raya solo si es lo último de la hoja
                 (v7.114, 6bp.1 regla 6 y 6m.9) la fila «Color ›» de la hoja de una deuda termina en la línea de las flechitas, ancho − 43
  filas-12       6ba.9      en cada fila, 12 px o más entre el rótulo y el número a 320 (como #dayRows de la v7.100)
  espacio        6ba.9 3    `h3` + `.big`: 14 px arriba y 16 px abajo, a 320 y 440 (Siguiente paso, los tres casos)
  por-dia        6ba.8 4    «Redondeado» con «{amount} por día» (el de Tu plata, 30–40 px) y dos filas; day_close se queda; sin «unos»
  otros          6ba.8 6 + 6bb.2  «Lo gastado» arriba del número, sin caja; el número es la suma de las filas; debajo, «de {total} que gastaste
                 en total»; ningún texto de código a la vista
  grupo-igual    6ba.8 2    shBgGroup igual a la v7.100 (con gastos, pasado y sin monto)
  album-igual    6ba.8 3    shAlbum igual a la v7.100
  total-igual    6ba.8 5    shTotal con una deuda igual a la v7.100 (y con varias, control)
                 (v7.114, 6bp.1 regla 2) con varias, igual salvo el número de --ring-N: el de cada deuda, no el de su puesto por saldo
  gasto-pro      6bl.4      (v7.113) shGasto sin cajita, como en la v7.100: `.big.pf-big` con el monto, `.pf-date` con la fecha, cero cajitas (antes: 6ba.8, con la cajita «Monto»)
  sin-cajitas    6ba.7–9    ninguna `.cajita` en las hojas que pasaron a filas o titular (control: Hoy sí tiene)
  desborde       6ba.7–9    a 320 × 568, día y noche, ES y EN: nada fuera de la hoja; rótulo y número de una fila sin tocarse
  idioma         6ba.5 + 6bb.2  la única clave nueva es bg_de_total; ES y EN con las mismas claves; las claves de 6ba.5 dicen lo mismo que en la v7.100;
                 ningún otro texto cambia, salvo los de CAMBIOS_DESPUES con el texto exacto de su spec (wi_no_plan, 6bd.1; tip37, 6bf.4;
                 el inglés de K005, 6bh.5, también pa_paid de 6ba.5); claves nuevas de su spec en CLAVES_DESPUES (6bz, 6bf.3, 6bf.5)
  consola        —          sin errores de consola ni de página en todo lo que se corrió

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome MOTORES=chromium
  python v7101test.py                         (la app de ../app)
  V7101_HTML=/ruta/index.html python v7101test.py   (otra versión; o el primer argumento)
  SOLO=mes,historial python v7101test.py
  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v7101test.py
Imprime un JSON por caso (ok_* tienen que ser verdaderos; info_* es lo que se vio) y un resumen; termina con assert. Reloj fijo: 28 oct 2026, 10:00
en Costa Rica. Solo Chromium. No comprobado en iPhone (letra SF Pro) ni en WebKit.
"""
import asyncio, atexit, functools, json, os, random, re, shutil, socket, subprocess, sys, tempfile, threading, traceback
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, '..'))
_h = os.environ.get('V7101_HTML') or (sys.argv[1] if len(sys.argv) > 1 else os.path.join(REPO, 'app', 'index.html'))
HTML = os.path.join(_h, 'index.html') if os.path.isdir(_h) else os.path.abspath(_h)
REF_COMMIT = '258cef43'
_CH = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
CHROME = os.environ.get('CHROME') or (_CH if os.path.exists(_CH) else None)
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
RELOJ = '2026-10-28T10:00:00-06:00'
KEY = 'homecoming.v7.proto'
LETRA = os.environ.get('FONTCONFIG_FILE', 'la del contenedor')
TOL = 1.5     # px, para medidas
ERRS = []     # (caso, error) de todas las páginas

# ---------------------------------------------------------------- servir la app (index.html cambiado; el resto de app/ igual)
def _puerto():
    for _ in range(200):
        p = random.randint(20000, 60000)
        with socket.socket() as s:
            try:
                s.bind(('127.0.0.1', p)); return p
            except OSError:
                continue
    raise RuntimeError('sin puerto libre')


def servir_html(html):
    d = tempfile.mkdtemp(prefix='v7101-'); atexit.register(shutil.rmtree, d, True)
    app = os.path.join(REPO, 'app')
    for n in os.listdir(app):
        if n != 'index.html':
            os.symlink(os.path.join(app, n), os.path.join(d, n))
    shutil.copyfile(html, os.path.join(d, 'index.html'))

    class H(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    srv = ThreadingHTTPServer(('127.0.0.1', _puerto()), functools.partial(H, directory=d))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{srv.server_address[1]}'


def html_ref():
    p = os.environ.get('V7100_REF')
    if p:
        return os.path.abspath(p)
    d = tempfile.mkdtemp(prefix='v7101-ref-'); atexit.register(shutil.rmtree, d, True)
    out = os.path.join(d, 'index.html')
    with open(out, 'wb') as f:
        f.write(subprocess.run(['git', '-C', REPO, 'show', REF_COMMIT + ':app/index.html'], capture_output=True, check=True).stdout)
    return out


# ---------------------------------------------------------------- estados
def deuda(id, name, type, balance, mn, due, apr=30, **k):
    d = {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': balance, 'apr': 0 if type == 'cuotas' else apr, 'min': mn, 'due': due, 'ins': 0}
    d.update(k); return d


def pago(id, debt, date, total, interest=0, ins=0, **k):
    p = {'id': id, 'debt': debt, 'date': date, 'total': total, 'interest': interest, 'ins': ins}
    p.update(k); return p


PAGOS = [pago('p1', 'd1', '2026-09-14', 30000, 9500), pago('p4', 'd3', '2026-09-20', 20000), pago('p5', 'd1', '2026-09-25', 50000, extra=True),
         pago('p2', 'd1', '2026-10-05', 30000, 9000), pago('p3', 'd2', '2026-10-06', 65000, 12000, 5000)]
GRP = [('casa', 190000, 'dorado'), ('comida', 120000, 'verde'), ('pasajes', 50000, 'celeste'), ('familia', 0, 'rosado'), ('gustos', 40000, 'violeta')]
GASTOS = [('x1', '2026-10-02', 35000, 'comida', 'Súper'), ('x2', '2026-10-10', 22500, 'comida', ''), ('x3', '2026-10-20', 9000, 'comida', 'Feria'),
          ('x4', '2026-10-12', 45000, 'gustos', ''), ('x5', '2026-10-15', 12000, 'otros', 'Farmacia'), ('x6', '2026-10-25', 3500, 'otros', '')]


def estado(v='base', lang='es'):
    e = {'lang': lang, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': 'Ana', 'nameAsked': True, 'salary': 900000, 'hours': 173,
         'essentials': 400000, 'payday': 30, 'budget': 100000, 'method': 'snowball', 'planDone': True,
         'debts': [deuda('d1', 'Tarjeta BAC', 'card', 300000, 25000, 15, 42), deuda('d2', 'Préstamo carro', 'loan', 900000, 60000, 5, 18, ins=5000),
                   deuda('d3', 'Cuotas celular', 'cuotas', 120000, 20000, 20, n=6), deuda('d4', 'Tienda', 'card', 150000, 12000, 25, 36.48, aprUnknown=True)],
         'fund': {'balance': 80000, 'monthly': 50000}, 'yearly': [{'id': 'y1', 'name': 'Marchamo', 'amount': 210000, 'month': 12}],
         'aguinaldo': 450000, 'aguiYear': 2026, 'payments': [dict(p) for p in PAGOS], 'toured': True,
         'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True},
         'pro': {'on': True, 'g': [{'id': i, 'd': d, 'a': a, 'k': k, 'm': m, 'src': 'mano'} for i, d, a, k, m in GASTOS], 'q': {'on': False, 'a': 0},
                 'grp': [{'id': i, 'n': '', 'a': a, 'c': c} for i, a, c in GRP]}}
    if v == 'corto':        # no alcanza: «No alcanza por»
        e.update(salary=500000, essentials=450000); e['pro'] = {'on': False, 'g': [], 'q': {'on': False, 'a': 0}}
    elif v == 'nomo':       # Siguiente paso sin ahorro al mes
        e['fund'] = {'balance': 80000, 'monthly': 0}
    elif v == 'tres':       # Siguiente paso con los tres meses
        e['fund'] = {'balance': 1300000, 'monthly': 50000}
    elif v == 'uno':        # una sola deuda viva
        e['debts'] = [e['debts'][0]]; e['payments'] = [p for p in e['payments'] if p['debt'] == 'd1']
    elif v == 'sinpol':     # ningún pago con póliza: «Intereses»
        e['debts'][1]['ins'] = 0
        for p in e['payments']:
            p['ins'] = 0
    elif v == 'quin':       # te pagan por quincena
        e['pro']['q'] = {'on': True, 'a': 400000}
    elif v == 'medias':     # un pago a medias este mes: Cuotas celular recibe ₡8,000.40 de su cuota
        e['payments'].append(pago('p6', 'd3', '2026-10-12', 8000.40))
    elif v == 'quitada':    # pagos de una deuda que ya no está (el historial de una deuda quitada)
        e['payments'].append(pago('p9', 'dx', '2026-09-02', 15000, 3000, name='Tarjeta vieja'))
        e['payments'].append(pago('p8', 'dx', '2026-08-02', 15000, 3200, name='Tarjeta vieja'))
    return e


def cuentas(pagos, deuda_id=None, salary=900000, hours=173):
    """T, K, C, H como 6ba.3 9 y shHist: total, lo que bajó la deuda (total − intereses − póliza), intereses y pólizas, horas (payHours)."""
    h = salary / hours
    orden = sorted(enumerate(pagos), key=lambda x: (x[1]['date'], x[0]))
    ph, c, prev = {}, 0.0, 0
    for _, p in orden:
        c += max(0, p['total'] - p['interest'] - p['ins'])
        f = int(c / h + 1e-9); ph[p['id']] = f - prev; prev = f
    L = [p for p in pagos if deuda_id is None or p['debt'] == deuda_id]
    T = sum(round(p['total']) for p in L); K = sum(round(max(0, p['total'] - p['interest'] - p['ins'])) for p in L)
    return {'T': T, 'K': K, 'C': T - K, 'H': sum(ph[p['id']] for p in L), 'n': len(L), 'ins': any(p['ins'] > 0 for p in L)}


def cifra(s):
    """«₡1,234» → 1234; «−₡8,900» → −8900; None si no hay número."""
    if s is None:
        return None
    m = re.search(r'\d[\d,]*(\.\d+)?', s)
    if not m:
        return None
    v = float(m.group(0).replace(',', ''))
    return -v if ('−' in s[:m.start()] or '-' in s[:m.start()]) else v


def money(n):
    return '₡' + f'{round(n):,}'


def norm(s):
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ').replace(' ', ' ')).strip()


# ---------------------------------------------------------------- lo que se mide en la página (no usa código de la app, solo el DOM)
MEDIR = r"""(()=>{if(window.__V)return;
const N=s=>(s||'').replace(/[   ]/g,' ').replace(/\s+/g,' ').trim();
const B=()=>document.getElementById('sheetBody');
const R=el=>{const r=el.getBoundingClientRect();return {l:r.left,r:r.right,t:r.top,b:r.bottom,w:r.width,h:r.height};};
const vis=el=>{if(!el||!el.getBoundingClientRect)return false;const r=el.getBoundingClientRect();if(r.width<0.5||r.height<0.5)return false;const cs=getComputedStyle(el);return cs.visibility!=='hidden'&&cs.display!=='none'&&parseFloat(cs.opacity)>0;};
const res=(prop,v)=>{const s=document.getElementById('sheet')||document.body,d=document.createElement('div');d.style[prop]=v;s.appendChild(d);const c=getComputedStyle(d)[prop];d.remove();return c;};
const txtRects=(el,skip)=>{const out=[];if(!el)return out;const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);let n;while((n=w.nextNode())){if(!n.textContent.trim())continue;if(skip&&n.parentElement&&n.parentElement.closest(skip)&&el.contains(n.parentElement.closest(skip)))continue;const rg=document.createRange();rg.selectNodeContents(n);for(const r of rg.getClientRects())if(r.width>0.5)out.push({l:r.left,r:r.right,t:r.top,b:r.bottom});}return out;};
const sigue=el=>{const b=B();for(const x of b.querySelectorAll('*')){if(x===el||el.contains(x)||x.contains(el))continue;if((el.compareDocumentPosition(x)&Node.DOCUMENT_POSITION_FOLLOWING)&&vis(x))return (x.tagName+'.'+(x.className||'')+' '+N(x.innerText).slice(0,30));}return null;};
const own=el=>{const c=el.cloneNode(true);c.querySelectorAll('small').forEach(s=>s.remove());return N(c.textContent);};
window.__V={
 N, res,
 abierta:()=>{const s=document.getElementById('sheet');return !!s&&s.classList.contains('open')&&N(B().innerText).length>0;},
 titulo:()=>{const h=B().querySelector('h3');return h?N(h.innerText):'';},
 texto:()=>N(B().innerText),
 html:()=>B().innerHTML.replace(/data:[^"')\s]+/g,'data:'),
 cajitas:()=>Array.from(B().querySelectorAll('.cajita')).map(c=>({lab:N((c.querySelector('.eyebrow')||{}).innerText),num:N((c.querySelector('.num')||{}).innerText),sub:N((c.querySelector('.sub')||{}).innerText)})),
 filas:()=>Array.from(B().querySelectorAll('.runway')).filter(vis).map((r,i,A)=>{const k=r.children,a=k[0],v=k[k.length-1],sm=a?a.querySelector('small'):null,cs=getComputedStyle(r),p=r.parentElement,pcs=getComputedStyle(p);
   const lt=txtRects(a,'small'),vt=txtRects(v);let gap=null;for(const x of lt)for(const y of vt){if(Math.min(x.b,y.b)-Math.max(x.t,y.t)>2){const g=y.l-x.r;gap=gap==null?g:Math.min(gap,g);}}
   const prev=r.previousElementSibling,arriba=parseFloat(cs.borderTopWidth)>=1||(prev&&prev.classList.contains('runway')&&parseFloat(getComputedStyle(prev).borderBottomWidth)>=1)||(!prev&&parseFloat(pcs.borderTopWidth)>=1);
   return {lab:a?own(a):'',sub:sm?N(sm.innerText):'',val:v?N(v.innerText):'',bt:parseFloat(cs.borderTopWidth),bb:parseFloat(cs.borderBottomWidth),arriba,
     row:R(r),par:R(p),labL:lt.length?Math.min(...lt.map(x=>x.l)):null,valR:vt.length?Math.max(...vt.map(x=>x.r)):null,gap,elGap:v&&a?R(v).l-R(a).r:null,
     subColor:sm?getComputedStyle(sm).color:null,subFs:sm?parseFloat(getComputedStyle(sm).fontSize):null,labFs:a?parseFloat(getComputedStyle(a).fontSize):null,sigue:sigue(r),grupo:Array.from(B().querySelectorAll('*')).indexOf(p)};}),
 bigs:()=>Array.from(B().querySelectorAll('.big')).filter(vis).map(b=>{const cs=getComputedStyle(b),p=b.previousElementSibling,n=b.nextElementSibling,inf=e=>e&&vis(e)?{t:N(e.innerText),c:getComputedStyle(e).color,r:R(e),tag:e.tagName,fw:getComputedStyle(e).fontWeight}:null;
   return {t:N(b.innerText),r:R(b),fs:parseFloat(cs.fontSize),fw:cs.fontWeight,mt:parseFloat(cs.marginTop),mb:parseFloat(cs.marginBottom),prev:inf(p),next:inf(n),
     afterH3:!!(p&&p.tagName==='H3'),h3:p&&p.tagName==='H3'?R(p):null,nextSib:n&&vis(n)?{r:R(n),cls:n.className,mt:parseFloat(getComputedStyle(n).marginTop)}:null,
     parentCls:b.parentElement===B()?'':b.parentElement.className};}),
 porTexto:(t)=>{let hondo=null;for(const e of B().querySelectorAll('*')){if(!vis(e))continue;if(N(e.innerText)===t){hondo=e;}}if(!hondo)return null;let e=hondo,best=hondo;
   while(best.parentElement&&best.parentElement!==B()&&N(best.parentElement.innerText)===t)best=best.parentElement;const cs=getComputedStyle(e),cb=getComputedStyle(best),pr=best.previousElementSibling;
   return {r:R(best),fs:parseFloat(cs.fontSize),fw:parseInt(cs.fontWeight),tt:cs.textTransform+'/'+cb.textTransform,c:cs.color,prevB:pr&&vis(pr)?R(pr).b:null,prevCls:pr?pr.className:null,tag:best.tagName+'.'+best.className};},
 colorDe:(t)=>{for(const e of B().querySelectorAll('*')){if(vis(e)&&N(e.innerText)===t&&e.children.length===0)return getComputedStyle(e).color;}return null;},
 partida:(col)=>{const ac=res('backgroundColor',col||'var(--accent)'),ap=res('backgroundColor','var(--apricot)');for(const e of B().querySelectorAll('*')){if(!vis(e)||e.children.length<2)continue;
   const k=Array.from(e.children);const a=k.find(x=>getComputedStyle(x).backgroundColor===ac),b=k.find(x=>getComputedStyle(x).backgroundColor===ap);
   if(a&&b&&k.length===2){const r=R(e);return {w:r.w,k:R(a).w,c:R(b).w,ratio:R(a).w/r.w,top:r.t,bottom:r.b,orden:R(a).l<=R(b).l};}}return null;},
 leyenda:(lab)=>{for(const e of B().querySelectorAll('*')){if(!vis(e)||e.classList.contains('runway')||e.children.length<2)continue;const k=e.children;if(N(k[0].innerText)!==lab)continue;
   const dots=[getComputedStyle(e,'::before').backgroundColor,getComputedStyle(e,'::after').backgroundColor].concat(...Array.from(e.querySelectorAll('*')).map(x=>[getComputedStyle(x).backgroundColor,getComputedStyle(x,'::before').backgroundColor,getComputedStyle(x,'::after').backgroundColor]));
   return {val:N(k[k.length-1].innerText),dots,r:R(e)};}return null;},
 barraEn:(desde,hasta)=>{/* una barra (contenedor con un hijo) entre dos elementos: el ancho del hijo sobre el del contenedor y su color */
   for(const e of B().querySelectorAll('*')){if(!vis(e)||e.children.length!==1)continue;const r=R(e);if(r.h>14||r.h<2||r.w<100)continue;if(desde!=null&&r.t<desde-1)continue;if(hasta!=null&&r.b>hasta+1)continue;
     const i=e.children[0];return {ratio:i.getBoundingClientRect().width/r.w,bg:getComputedStyle(i).backgroundColor,h:r.h};}return null;},
 arte:()=>{const i=B().querySelector('.card-art img');if(!i)return null;const s=i.getAttribute('src');const W=(typeof WEBP!=='undefined')?WEBP:{};for(const k of Object.keys(W)){if(W[k].day===s)return k+':day';if(W[k].night===s)return k+':night';}return 'otro';},
 caja:(el)=>{const out=[];let e=el;while(e&&e!==B()){const cs=getComputedStyle(e);out.push({bg:cs.backgroundColor,bw:parseFloat(cs.borderTopWidth)+parseFloat(cs.borderLeftWidth),cls:e.className});e=e.parentElement;}return out;},
 desborde:()=>{const s=document.getElementById('sheet'),sr=R(s),W=innerWidth,out=[];for(const e of B().querySelectorAll('*')){if(!vis(e)||e.closest('.sr'))continue;const r=R(e);
   if(r.r>Math.min(sr.r,W)+0.5||r.l<Math.max(sr.l,0)-0.5)out.push(e.tagName+'.'+e.className+' '+N(e.innerText).slice(0,24)+' ['+r.l.toFixed(1)+','+r.r.toFixed(1)+']');}
   return {sw:s.scrollWidth,cw:s.clientWidth,bsw:B().scrollWidth,bcw:B().clientWidth,out:out.slice(0,6)};},
 orden:(a,b)=>{const x=a(),y=b();return x&&y?!!(x.compareDocumentPosition(y)&Node.DOCUMENT_POSITION_FOLLOWING):null;},
};})()"""


# ---------------------------------------------------------------- páginas
class Sesion:
    def __init__(self, b, base, base_ref):
        self.b, self.base, self.base_ref, self.pags = b, base, base_ref, {}

    async def pagina(self, v='base', W=390, H=844, tema='light', lang='es', ref=False, caso=''):
        k = (v, W, H, tema, lang, ref)
        if k in self.pags:
            self.pags[k][2][0] = caso
            return self.pags[k][1]
        o = dict(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True,
                 locale='en-US' if lang == 'en' else 'es-CR', timezone_id='America/Costa_Rica', service_workers='block',
                 reduced_motion='reduce', color_scheme=tema)
        ctx = await self.b.new_context(**o)
        ctx.set_default_timeout(15000); ctx.set_default_navigation_timeout(90000)
        await ctx.add_init_script(MEDIR)
        pg = await ctx.new_page(); quien = [caso]
        etiqueta = ('v7.100 ' if ref else '') + f'{v} {W} {tema} {lang}'
        pg.on('pageerror', lambda e: ERRS.append((quien[0], etiqueta, 'pageerror: ' + str(e)[:200])))
        pg.on('console', lambda m: ERRS.append((quien[0], etiqueta, 'console: ' + m.text[:200] + ' ' + (m.location or {}).get('url', ''))) if m.type == 'error' and not (m.location or {}).get('url', '').endswith('/favicon.ico') else None)
        await pg.clock.set_fixed_time(RELOJ)
        base = self.base_ref if ref else self.base
        e = estado(v, lang); e['theme'] = tema
        await pg.goto(base + '/manifest.webmanifest')
        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(e, ensure_ascii=False)])
        await pg.goto(base + '/index.html')
        await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
        await pg.wait_for_timeout(500)
        sk = pg.locator('#tourSkip')
        if await sk.count() and await sk.first.is_visible():
            await sk.first.click(); await pg.wait_for_timeout(300)
        self.pags[k] = (ctx, pg, quien)
        return pg

    async def cerrar(self):
        for ctx, _, _ in self.pags.values():
            await ctx.close()
        self.pags = {}


async def hoja(pg, js, espera=450):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(200)
    await pg.evaluate("()=>{%s}" % js); await pg.wait_for_timeout(espera)
    if not await pg.evaluate("()=>__V.abierta()"):
        raise AssertionError('la hoja no se abrió: ' + js)


async def V(pg, expr, *args):
    return await pg.evaluate("(a)=>__V.%s" % expr, list(args)) if args else await pg.evaluate("()=>__V.%s" % expr)


async def i18n(pg, k, lang='es'):
    return norm(await pg.evaluate("([k,l])=>I18N[l][k]", [k, lang]))


def ok(R, k, cond, info=None):
    R['ok_' + k] = bool(cond)
    if not cond and info is not None:
        R['info_' + k] = info


def cerca(a, b, tol=TOL):
    return a is not None and b is not None and abs(a - b) <= tol


async def colores(pg):
    return await pg.evaluate("()=>({muted:__V.res('color','var(--muted)'),ink:__V.res('color','var(--ink)'),cta:__V.res('backgroundColor','var(--cta)'),"
                             "accent:__V.res('backgroundColor','var(--accent)'),text:__V.res('color','var(--text)'),apricot:__V.res('backgroundColor','var(--apricot)')})")


def filas_de_cajitas(caj):
    return [(c['lab'], c['sub'], c['num']) for c in caj]


def filas_de_runway(fl):
    return [(f['lab'], f['sub'], f['val']) for f in fl]


# ---------------------------------------------------------------- casos
PARTE = {'medias': {'d3': round(8000.40)}}   # lo ya pagado este mes de una fila a medias (los pagos sembrados de ese mes, redondeados como money())


async def c_mes(S, R):
    """«Pagaste» = las filas pagadas (lo que muestran) + lo ya pagado de las filas a medias (de los pagos sembrados); «Por pagar» = lo que muestran
    las filas pendientes (en una a medias, lo que falta). Las filas son las mismas de la v7.100."""
    for v, tema in (('base', 'light'), ('base', 'dark'), ('medias', 'light'), ('medias', 'dark')):
        pg = await S.pagina(v, tema=tema, caso='mes'); pr = await S.pagina(v, tema=tema, ref=True, caso='mes'); tg = f'{v}_{tema}'
        await hoja(pr, 'shMonth()'); await hoja(pg, 'shMonth()')
        qf = "()=>Array.from(document.querySelectorAll('#payList .mp-row')).map(r=>({id:r.dataset.id,done:r.classList.contains('done'),amt:__V.N(r.querySelector('.amt').innerText),sm:__V.N(r.querySelector('.mp-r small').innerText)}))"
        filas = await pg.evaluate(qf)
        ok(R, f'filas_como_v7100_{tg}', filas == await pr.evaluate(qf), filas)
        parte = PARTE.get(v, {})
        pend = sum(cifra(f['amt']) for f in filas if not f['done']); pag = sum(cifra(f['amt']) for f in filas if f['done']) + sum(parte.values())
        ok(R, f'control_filas_{tg}', any(f['done'] for f in filas) and any(not f['done'] for f in filas), filas)
        if parte:
            med = [f for f in filas if f['id'] in parte]
            dice = norm((await i18n(pg, 'mp_left')).replace('{amount}', med[0]['amt'])) if med else None
            ok(R, f'control_fila_a_medias_{tg}', med and not med[0]['done'] and med[0]['sm'] == dice and cifra(med[0]['amt']) > 0, {'fila': med, 'esperado': dice})
        C = await colores(pg); bigs = await V(pg, 'bigs()')
        big = bigs[0] if bigs else None
        lab = await i18n(pg, 'mp_to_pay'); paid_k = await i18n(pg, 'pa_paid')
        ok(R, f'titular_{tg}', big and big['prev'] and big['prev']['t'] == lab and big['prev']['c'] == C['muted'] and big['fs'] >= 28, big)
        ok(R, f'por_pagar_es_la_suma_{tg}', big and cifra(big['t']) == pend, {'big': big and big['t'], 'suma_pendientes': pend})
        linea = f'{paid_k} {money(pag)}'
        el = await V(pg, 'porTexto(a[0])', linea)
        ok(R, f'pagaste_debajo_{tg}', el and big and el['r']['t'] >= big['r']['b'] - 1, {'buscado': linea, 'visto': el})
        lista_top = await pg.evaluate("()=>document.getElementById('payList').getBoundingClientRect().top")
        bar = await V(pg, 'barraEn(a[0],a[1])', big['r']['b'] if big else None, lista_top) if big else None
        esp = pag / (pag + pend) if pag + pend else 0
        ok(R, f'barra_cta_{tg}', bar and abs(bar['ratio'] - esp) < 0.015 and bar['bg'] == C['cta'], {'barra': bar, 'esperado': esp, 'cta': C['cta']})
        ok(R, f'sin_cajitas_{tg}', not await V(pg, 'cajitas()'))
        ok(R, f'se_quedan_{tg}', await pg.evaluate("()=>!!document.querySelector('#sheetBody #mpPay')&&!!document.querySelector('#sheetBody [data-action=reminders]')"))


async def c_mover(S, R):
    for tema in ('light', 'dark'):
        pg = await S.pagina('corto', tema=tema, caso='mover')
        await pg.click('.tabs [data-tab=savings]'); await pg.wait_for_timeout(500)
        tp = await pg.evaluate("()=>{const c=document.getElementById('moneyCard');return c?{eb:__V.N(c.querySelector('.eyebrow').innerText),big:__V.N(c.querySelector('.big').innerText)}:null}")
        lab = await i18n(pg, 'mn_short')
        ok(R, f'control_tu_plata_no_alcanza_{tema}', tp and tp['eb'] == lab, tp)
        await hoja(pg, 'shMove()')
        C = await colores(pg); bigs = await V(pg, 'bigs()'); big = bigs[0] if bigs else None
        ok(R, f'titular_{tema}', big and big['prev'] and big['prev']['t'] == lab and big['prev']['c'] == C['muted'], big)
        ok(R, f'numero_de_tu_plata_{tema}', big and tp and cifra(big['t']) == cifra(tp['big']) and cifra(big['t']) > 0, {'hoja': big and big['t'], 'tu_plata': tp})
        doors = await pg.evaluate("()=>{const d=document.querySelector('#sheetBody .doors');return d?d.getBoundingClientRect().top:null}")
        ok(R, f'puertas_a_40_{tema}', big and doors is not None and cerca(doors - big['r']['b'], 40), {'puertas_top': doors, 'big_bottom': big and big['r']['b']})
        bar = await V(pg, 'barraEn(a[0],a[1])', big['r']['b'] if big else 0, doors)
        ok(R, f'sin_barra_{tema}', bar is None, bar)
    pg = await S.pagina('base', caso='mover')
    await hoja(pg, 'shMove()')
    t = await V(pg, 'texto()'); lab = await i18n(pg, 'mn_short')
    h3b = await pg.evaluate("()=>document.querySelector('#sheetBody h3').getBoundingClientRect().bottom")
    doors = await pg.evaluate("()=>document.querySelector('#sheetBody .doors').getBoundingClientRect().top")
    ok(R, 'control_si_alcanza_sin_titular', lab not in t and not await V(pg, 'bigs()'), t[:200])
    ok(R, 'control_si_alcanza_puertas_a_40', cerca(doors - h3b, 40), doors - h3b)


async def c_mover_dibujo(S, R):
    for tema in ('light', 'dark'):
        modo = 'day' if tema == 'light' else 'night'
        pg = await S.pagina(tema=tema, caso='mover-dibujo')
        tiene = await pg.evaluate("()=>!!(typeof WEBP!=='undefined'&&WEBP.coins_move&&WEBP.coins_move.day&&WEBP.coins_move.night&&WEBP.coins_move.day!==WEBP.coins_move.night)")
        ok(R, f'coins_move_dia_y_noche_{tema}', tiene)
        await hoja(pg, 'shMove()'); a = await V(pg, 'arte()')
        ok(R, f'shMove_monedas_{tema}', a == f'coins_move:{modo}', a)
        await hoja(pg, 'shPerDay()'); a = await V(pg, 'arte()')
        ok(R, f'por_dia_billetera_{tema}', a == f'wallet_mini:{modo}', a)
        await hoja(pg, 'shEss()'); a = await V(pg, 'arte()')
        ok(R, f'lo_basico_billetera_{tema}', a == f'wallet_mini:{modo}', a)


async def c_historial(S, R):
    for v, lang, tema in (('base', 'es', 'light'), ('sinpol', 'en', 'dark')):
        tg = f'{v}_{lang}_{tema}'
        pg = await S.pagina(v, lang=lang, tema=tema, caso='historial')
        await hoja(pg, 'shPays()')
        E = cuentas(estado(v)['payments'])
        C = await colores(pg)
        lista = await pg.evaluate("()=>Array.from(document.querySelectorAll('#paysList .row-btn')).map(r=>{const a=r.querySelector('.amt'),c=a.cloneNode(true);const s=c.querySelector('small');const h=s?__V.N(s.innerText):'';if(s)s.remove();return {amt:__V.N(c.textContent),h}})")
        suma = sum(cifra(x['amt']) for x in lista); horas = sum(cifra(x['h']) or 0 for x in lista)
        ok(R, f'control_lista_{tg}', len(lista) == E['n'] and suma == E['T'] and horas == E['H'], {'lista': len(lista), 'suma': suma, 'horas': horas, 'E': E})
        bigs = await V(pg, 'bigs()'); big = bigs[0] if bigs else None
        hint = await pg.evaluate("()=>{const p=document.createElement('p');p.className='hint';document.getElementById('sheetBody').appendChild(p);const c=getComputedStyle(p).color;p.remove();return c}")
        # 6bb.3 (v7.102): «Pagaste en total» debajo del número, con el color de .hint (en la v7.101 iba arriba, en gris)
        ok(R, f'titular_{tg}', big and big['next'] and big['next']['t'] == await i18n(pg, 'dh_paid', lang) and big['next']['c'] == hint
           and big['next']['r']['t'] >= big['r']['b'] - 1 and not (big['prev'] and big['prev']['t'] == await i18n(pg, 'dh_paid', lang)), big)
        ok(R, f'total_es_la_suma_{tg}', big and cifra(big['t']) == E['T'] == suma, {'big': big and big['t'], 'E': E['T'], 'suma_lista': suma})
        sp = await V(pg, 'partida()')
        ok(R, f'barra_partida_{tg}', sp and sp['orden'] and abs(sp['ratio'] - E['K'] / E['T']) < 0.012 and (not big or sp['top'] >= big['r']['b'] - 1), {'barra': sp, 'esperado': E['K'] / E['T']})
        kp = await V(pg, 'leyenda(a[0])', await i18n(pg, 'dh_principal', lang))
        kc_k = 'dh_cost_ins' if E['ins'] else 'dh_cost'
        kc = await V(pg, 'leyenda(a[0])', await i18n(pg, kc_k, lang))
        ok(R, f'leyenda_{tg}', kp and kc and cifra(kp['val']) == E['K'] and cifra(kc['val']) == E['C'] and C['accent'] in kp['dots'] and C['apricot'] in kc['dots']
           and kp['r']['t'] >= sp['bottom'] - 1 and kc['r']['t'] >= kp['r']['b'] - 1, {'principal': kp, 'costo': kc, 'clave_costo': kc_k, 'E': E})
        ok(R, f'bajo_mas_intereses_es_el_total_{tg}', kp and kc and big and cifra(kp['val']) + cifra(kc['val']) == cifra(big['t']))
        fl = await V(pg, 'filas()')
        esp = [(await i18n(pg, 'dh_hours', lang), '', f"{E['H']} h"), (await i18n(pg, 'pay_count', lang), '', str(E['n']))]
        ok(R, f'filas_horas_y_pagos_{tg}', filas_de_runway(fl) == esp, {'visto': filas_de_runway(fl), 'esperado': esp})
        gap = await pg.evaluate("()=>{const l=document.getElementById('paysList'),p=l.previousElementSibling;return [l.getBoundingClientRect().top,p?p.getBoundingClientRect().bottom:null]}")
        ok(R, f'lista_a_14_{tg}', gap[1] is not None and cerca(gap[0] - gap[1], 14), gap)
        ok(R, f'sin_cajitas_{tg}', not await V(pg, 'cajitas()'))


async def c_porque(S, R):
    for W, H in ((320, 568), (440, 956)):
        pg = await S.pagina(W=W, H=H, caso='porque')
        nombre = 'Tarjeta <b>BCR</b> & Banco Nacional de Costa Rica Internacional'
        await pg.evaluate("(n)=>{targetDebt().name=n}", nombre)
        await hoja(pg, 'shWhy()')
        C = await colores(pg)
        lab = await i18n(pg, 'wz5_k_start')
        x = await pg.evaluate("""([lab,n])=>{const B=document.getElementById('sheetBody');let L=null,M=null;for(const e of B.querySelectorAll('*')){if(__V.N(e.innerText)===lab&&e.children.length===0)L=e;}
          if(L){let s=L.nextElementSibling;M=s;}if(!L||!M)return {L:!!L};const cs=getComputedStyle(M),r=M.getBoundingClientRect(),lh=parseFloat(cs.lineHeight)||parseFloat(cs.fontSize)*1.2;
          return {L:true,lc:getComputedStyle(L).color,lb:L.getBoundingClientRect().bottom,t:__V.N(M.innerText),fw:parseInt(cs.fontWeight),fs:parseFloat(cs.fontSize),top:r.top,h:r.height,lh,
            r:r.right,sheetR:document.getElementById('sheet').getBoundingClientRect().right,inyectado:!!M.querySelector('b'),sw:M.scrollWidth,cw:M.clientWidth}}""", [lab, nombre])
        ok(R, f'empezas_por_{W}', x.get('L') and x.get('lc') == C['muted'], x)
        ok(R, f'nombre_grande_{W}', x.get('t') == norm(nombre) and x.get('fw', 0) >= 700 and 29.5 <= x.get('fs', 0) <= 42.5 and x.get('top', 0) >= x.get('lb', 1e9) - 1, x)
        ok(R, f'nombre_escapado_{W}', x.get('L') and not x.get('inyectado'), x)
        ok(R, f'nombre_largo_se_parte_{W}', x.get('L') and x['h'] > x['lh'] * 1.5 and x['r'] <= x['sheetR'] + 0.5 and x['sw'] <= x['cw'] + 1, x)
        ps = await pg.evaluate("()=>Array.from(document.querySelectorAll('#sheetBody p.body')).map(p=>{const cs=getComputedStyle(p);return {t:__V.N(p.innerText).slice(0,30),bt:parseFloat(cs.borderTopWidth),style:cs.borderTopStyle,top:p.getBoundingClientRect().top}})")
        nb = x.get('top', 0) + x.get('h', 0)
        ok(R, f'rayas_arriba_de_cada_explicacion_{W}', len(ps) == 2 and all(p['bt'] >= 1 and p['style'] != 'none' and p['top'] >= nb - 1 for p in ps), ps)
    pg = await S.pagina('uno', caso='porque')
    await hoja(pg, 'shWhy()')
    t = await V(pg, 'texto()'); lab = await i18n(pg, 'wz5_k_start')
    ps = await pg.evaluate("()=>Array.from(document.querySelectorAll('#sheetBody p.body')).map(p=>parseFloat(getComputedStyle(p).borderTopWidth))")
    ok(R, 'control_una_deuda_como_antes', lab not in t and ps and all(b == 0 for b in ps), {'texto': t[:160], 'rayas': ps})
    pr = await S.pagina('uno', ref=True, caso='porque'); await hoja(pr, 'shWhy()')
    ok(R, 'control_una_deuda_igual_a_v7100', await V(pg, 'html()') == await V(pr, 'html()'))


async def _hist_una(S, R, pg, pr, did, tg, lang='es', v='base', loan=False, ring=None):
    """loan=True: el encabezado 3 de 6ba.9 2 (solo el préstamo). loan=False: el de 6ba.8 1 (tarjeta, cuotas, deuda quitada): «Historial de pagos»
    como el rótulo gris de la v7.100 y «Pagaste en total» arriba del número, en gris.
    ring=N (v7.114 · spec 6bp.1 reglas 2 y 11): «Bajó la deuda», en la barra partida y en su punto, va con el color de la deuda (--ring-N).
    ring=None: --accent, como antes (la deuda quitada, 6bp.1 regla 11)."""
    E = cuentas(estado(v)['payments'], did)
    await hoja(pg, f'shHist({json.dumps(did)})'); await hoja(pr, f'shHist({json.dumps(did)})')
    C = await colores(pg)
    tit = await i18n(pg, 'history', lang)
    h = await V(pg, 'porTexto(a[0])', tit)
    bigs = await V(pg, 'bigs()'); big = bigs[0] if bigs else None
    paid = await i18n(pg, 'dh_paid', lang)
    if loan:
        ok(R, f'titulo_negrita_16_{tg}', h and h['fw'] >= 600 and cerca(h['fs'], 16, 0.6) and 'uppercase' not in h['tt'] and h['c'] != C['muted'], h)
        ok(R, f'titulo_22_arriba_{tg}', h and h['prevB'] is not None and cerca(h['r']['t'] - h['prevB'], 22, 2), h)
        ok(R, f'pagaste_debajo_del_numero_{tg}', big and big['next'] and big['next']['t'] == paid and big['next']['r']['t'] >= big['r']['b'] - 1
           and not (big['prev'] and big['prev']['t'] == paid) and h and big['r']['t'] >= h['r']['b'] - 1, big)
    else:
        hv = await V(pr, 'porTexto(a[0])', tit)   # el rótulo de la v7.100, con el mismo estado
        ok(R, f'rotulo_gris_como_v7100_{tg}', h and hv and h['c'] == C['muted'] and (h['fs'], h['fw'], h['tt'], h['c']) == (hv['fs'], hv['fw'], hv['tt'], hv['c'])
           and not (h['fw'] >= 600 and cerca(h['fs'], 16, 0.6)), {'v7101': h, 'v7100': hv})
        ok(R, f'pagaste_arriba_del_numero_gris_{tg}', big and big['prev'] and big['prev']['t'] == paid and big['prev']['c'] == C['muted'] and big['prev']['r']['b'] <= big['r']['t'] + 1
           and not (big['next'] and big['next']['t'] == paid) and h and big['prev']['r']['t'] >= h['r']['b'] - 1, big)
    lista = await pg.evaluate("()=>Array.from(document.querySelectorAll('#sheetBody .row-btn')).map(r=>{const a=r.querySelector('.amt'),c=a.cloneNode(true);const s=c.querySelector('small');const h=s?__V.N(s.innerText):'';if(s)s.remove();return {amt:__V.N(c.textContent),h}})")
    suma = sum(cifra(x['amt']) for x in lista); horas = sum(cifra(x['h']) or 0 for x in lista)
    viejo = [c['num'] for c in await V(pr, 'cajitas()') if c['lab'] in (await i18n(pr, 'dh_paid', lang), await i18n(pr, 'dh_principal', lang), await i18n(pr, 'dh_cost', lang),
                                                                          await i18n(pr, 'dh_cost_ins', lang), await i18n(pr, 'dh_hours', lang))]
    ok(R, f'control_v7100_{tg}', [cifra(x) for x in viejo] == [E['T'], E['K'], E['C'], E['H']], {'v7100': viejo, 'E': E})
    ok(R, f'total_{tg}', big and cifra(big['t']) == E['T'] == suma, {'big': big and big['t'], 'E': E, 'suma_lista': suma})
    # v7.114 · spec 6bp.1 reglas 2 y 11: la parte «Bajó la deuda» y su punto llevan el color de la deuda; el de la v7.100 (--accent) ya no vale ahí
    kcol = f'var(--ring-{ring})' if ring else 'var(--accent)'
    CK = await pg.evaluate("(c)=>__V.res('backgroundColor',c)", kcol)
    if ring:
        ok(R, f'control_color_de_la_deuda_no_es_accent_{tg}', CK and CK not in (C['accent'], C['apricot'], 'rgba(0, 0, 0, 0)'), {'color': CK, 'accent': C['accent']})
    sp = await V(pg, 'partida(a[0])', kcol)
    ok(R, f'barra_partida_{tg}', sp and sp['orden'] and abs(sp['ratio'] - E['K'] / E['T']) < 0.012, {'barra': sp, 'esperado': E['K'] / E['T'], 'color': kcol})
    kp = await V(pg, 'leyenda(a[0])', await i18n(pg, 'dh_principal', lang))
    kc = await V(pg, 'leyenda(a[0])', await i18n(pg, 'dh_cost_ins' if E['ins'] else 'dh_cost', lang))
    ok(R, f'leyenda_{tg}', kp and kc and cifra(kp['val']) == E['K'] and cifra(kc['val']) == E['C'] and big and cifra(kp['val']) + cifra(kc['val']) == cifra(big['t'])
       and CK in kp['dots'] and (not ring or C['accent'] not in kp['dots']) and C['apricot'] in kc['dots'], {'principal': kp, 'costo': kc, 'E': E, 'color': [kcol, CK]})
    fl = [f for f in await V(pg, 'filas()') if f['lab'] in (await i18n(pg, 'dh_hours', lang), await i18n(pg, 'pay_count', lang))]
    esp = [(await i18n(pg, 'dh_hours', lang), '', f"{E['H']} h"), (await i18n(pg, 'pay_count', lang), '', str(E['n']))]
    ok(R, f'filas_{tg}', filas_de_runway(fl) == esp and horas == E['H'], {'visto': filas_de_runway(fl), 'esperado': esp, 'horas_lista': horas})
    gap = await pg.evaluate("()=>{const l=document.getElementById('dhList');if(!l)return null;const p=l.previousElementSibling;return [l.getBoundingClientRect().top,p?p.getBoundingClientRect().bottom:null]}")
    ok(R, f'lista_a_14_{tg}', gap and gap[1] is not None and cerca(gap[0] - gap[1], 14), gap)
    ok(R, f'sin_cajitas_{tg}', not await V(pg, 'cajitas()'), await V(pg, 'cajitas()'))


async def c_deuda_hist(S, R):
    for lang, tema in (('es', 'light'), ('en', 'dark')):
        pg = await S.pagina(lang=lang, tema=tema, caso='deuda-hist'); pr = await S.pagina(lang=lang, tema=tema, ref=True, caso='deuda-hist')
        # v7.114 · spec 6bp.1 reglas 4 y 5: las deudas sembradas no traen `color`; al abrir toman, en el orden de la lista, el primero que nadie usa
        # (d1 → --ring-1, d2 → --ring-2, d3 → --ring-3). La quitada de abajo no tiene deuda: sigue en --accent (6bp.1 regla 11).
        for ring, (did, nom) in enumerate((('d1', 'tarjeta'), ('d2', 'prestamo'), ('d3', 'cuotas')), 1):
            await _hist_una(S, R, pg, pr, did, f'{nom}_{lang}_{tema}', lang, loan=True, ring=ring)   # 6bb.3: el encabezado B en toda deuda
        pg = await S.pagina('quitada', lang=lang, tema=tema, caso='deuda-hist'); pr = await S.pagina('quitada', lang=lang, tema=tema, ref=True, caso='deuda-hist')
        await _hist_una(S, R, pg, pr, 'dx', f'quitada_{lang}_{tema}', lang, v='quitada', loan=True)
        ok(R, f'quitada_nombre_{lang}_{tema}', await V(pg, 'titulo()') == 'Tarjeta vieja', await V(pg, 'titulo()'))


async def c_pagaste_color(S, R):
    """6ba.9 2 (abb65cad): en el préstamo, «Pagaste en total» va debajo del número con el color de las demás .hint de la hoja (.hint{color:var(--text)},
    como la maqueta; se lee de un <p class="hint"> de prueba en la misma hoja). En la tarjeta y las cuotas (6ba.8 1) va arriba del número, en gris (--muted)."""
    for lang, tema in (('es', 'light'), ('en', 'dark')):
        pg = await S.pagina(lang=lang, tema=tema, caso='pagaste-color')
        paid = await i18n(pg, 'dh_paid', lang); C = await colores(pg)
        for did, nom in (('d1', 'tarjeta'), ('d2', 'prestamo'), ('d3', 'cuotas')):
            await hoja(pg, f'shHist({json.dumps(did)})')
            bigs = await V(pg, 'bigs()'); big = bigs[0] if bigs else None
            hint = await pg.evaluate("()=>{const p=document.createElement('p');p.className='hint';p.textContent='x';document.getElementById('sheetBody').appendChild(p);"
                                     "const c=getComputedStyle(p).color;p.remove();const otras=Array.from(document.querySelectorAll('#sheetBody .hint')).map(e=>getComputedStyle(e).color);return {c,otras}}")
            if True:   # 6bb.3 (v7.102): en toda deuda, debajo y con el color de .hint (la rama de abajo era la de 6ba.9 2, solo hasta la v7.101)
                nx = big and big['next']
                ok(R, f'{nom}_debajo_color_hint_{lang}_{tema}', nx and nx['t'] == paid and nx['r']['t'] >= big['r']['b'] - 1 and nx['c'] == hint['c'] and all(c == hint['c'] for c in hint['otras']),
                   {'texto': nx and nx['t'], 'color': nx and nx['c'], 'hint': hint})
            else:
                pv = big and big['prev']
                ok(R, f'{nom}_arriba_gris_{lang}_{tema}', pv and pv['t'] == paid and pv['r']['b'] <= big['r']['t'] + 1 and pv['c'] == C['muted'],
                   {'texto': pv and pv['t'], 'color': pv and pv['c'], 'muted': C['muted']})


async def c_filas_12(S, R):
    """6ba.9 (904a81de, 6c28a692): en toda fila (.runway de las hojas en filas) quedan al menos 12 px entre el rótulo y el número, como #dayRows de
    la v7.100. Se mide el hueco entre los elementos y entre el texto, a 320, ES y EN, día y noche (correr también con la letra angosta)."""
    for tema in ('light', 'dark'):
        for lang in ('es', 'en'):
            malos, n = [], 0
            for nom, v, js in HOJAS_FILAS:
                pg = await S.pagina(v, W=320, H=568, tema=tema, lang=lang, caso='filas-12')
                await hoja(pg, js)
                fl = await V(pg, 'filas()')
                if not fl:
                    malos.append((nom, 'sin filas')); continue
                for f in fl:
                    n += 1
                    if f['elGap'] is None or f['elGap'] < 11.5 or (f['gap'] is not None and f['gap'] < 11.5):
                        malos.append((nom, f['lab'], f['val'], f['elGap'], f['gap'] and round(f['gap'], 1)))
            ok(R, f'320_{tema}_{lang}', not malos and n > 0, malos[:8])


# v7.114 · spec 6bp.2 y 6bp.4 regla 1 (la tabla): el nombre de los 4 primeros colores, de la tabla del spec y no del diccionario de la app
COLOR_FILA = {'es': 'Color', 'en': 'Color'}
COLOR_NOMBRE = {'es': ['Azul', 'Naranja', 'Turquesa', 'Morado'], 'en': ['Blue', 'Orange', 'Teal', 'Purple']}


async def c_deuda_datos(S, R):
    """6ba.9 1 e: las filas de «Sus datos» son las cajitas de la v7.100 (mismos rótulos, números y orden). v7.114 · spec 6bp.1 regla 6: después de
    esas va una sola fila más, «Color», con el nombre del color de la deuda y «›». El color de cada deuda sembrada sale de 6bp.1 reglas 4 y 5 (sin
    `color`, toman en el orden de la lista el primero que nadie usa: d1 Azul, d2 Naranja, d3 Turquesa, d4 Morado)."""
    for W, H, lang, tema in ((390, 844, 'es', 'light'), (320, 568, 'en', 'dark'), (320, 568, 'es', 'light')):
        pg = await S.pagina(W=W, H=H, lang=lang, tema=tema, caso='deuda-datos'); pr = await S.pagina(W=W, H=H, lang=lang, tema=tema, ref=True, caso='deuda-datos')
        for did, n in (('d1', 4), ('d2', 5), ('d3', 4), ('d4', 4)):
            tg = f'{did}_{W}_{lang}_{tema}'
            await hoja(pr, f'shHist({json.dumps(did)})'); await hoja(pg, f'shHist({json.dumps(did)})')
            hist = [await i18n(pr, k, lang) for k in ('dh_paid', 'dh_principal', 'dh_cost', 'dh_cost_ins', 'dh_hours')]
            viejo = [c for c in filas_de_cajitas(await V(pr, 'cajitas()')) if c[0] not in hist]
            fl = await V(pg, 'filas()')
            hl = [await i18n(pg, k, lang) for k in ('dh_hours', 'pay_count')]
            datos = [f for f in fl if f['lab'] not in hl]
            ok(R, f'control_v7100_{tg}', len(viejo) == n, viejo)
            # v7.114 · spec 6bp.1 regla 6 y 6bp.2: las n filas de la v7.100, iguales y en su orden, y después la fila «Color» (n + 1 en total)
            color = (COLOR_FILA[lang], '', COLOR_NOMBRE[lang][int(did[1:]) - 1] + ' ›')
            ok(R, f'filas_como_v7100_{tg}', filas_de_runway(datos)[:n] == viejo and len(viejo) == n, {'visto': filas_de_runway(datos), 'v7100': viejo})
            ok(R, f'fila_color_al_final_{tg}', filas_de_runway(datos)[n:] == [color] and len(datos) == n + 1, {'visto': filas_de_runway(datos)[n:], 'esperado': color})
            ok(R, f'dentro_y_separado_{tg}', datos and all(f['valR'] is not None and f['valR'] <= f['row']['r'] + 0.6 and f['labL'] >= f['row']['l'] - 0.6
                                                          and (f['gap'] is None or f['gap'] >= 11.5) and (f['elGap'] is None or f['elGap'] >= -0.5) for f in datos),
               [(f['lab'], f['val'], f['gap'], f['elGap'], f['row'], f['valR']) for f in datos])
            if did == 'd4':
                tasa = datos[1] if len(datos) > 1 else None
                ok(R, f'no_la_se_a_la_derecha_{tg}', tasa and cerca(tasa['valR'], tasa['row']['r'], 1) and cerca(tasa['elGap'], 12, 1.5), tasa)   # 42d055f8: 12 px, no 24
            ok(R, f'sin_cajitas_{tg}', not await V(pg, 'cajitas()'))


async def c_ahorro(S, R):
    for v, n in (('base', 4), ('nomo', 2), ('tres', 2)):
        for lang, tema in (('es', 'light'), ('en', 'dark')):
            tg = f'{v}_{lang}_{tema}'
            pg = await S.pagina(v, lang=lang, tema=tema, caso='ahorro'); pr = await S.pagina(v, lang=lang, tema=tema, ref=True, caso='ahorro')
            await hoja(pr, 'shSavNext()'); await hoja(pg, 'shSavNext()')
            viejo = filas_de_cajitas(await V(pr, 'cajitas()')); fl = await V(pg, 'filas()')
            ok(R, f'control_v7100_{tg}', len(viejo) == n, viejo)
            ok(R, f'filas_como_v7100_{tg}', filas_de_runway(fl) == viejo, {'visto': filas_de_runway(fl), 'v7100': viejo})
            C = await colores(pg)
            subs = [f for f in fl if f['sub']]
            ok(R, f'linea_chica_gris_y_menor_{tg}', all(f['subColor'] == C['muted'] and f['subFs'] < f['labFs'] for f in subs) and (v != 'tres' or len(subs) == 1),
               [(f['lab'], f['sub'], f['subColor'], f['subFs'], f['labFs']) for f in fl])
            st = estado(v)
            if v == 'base':
                bigs = await V(pg, 'bigs()')
                ok(R, f'numeros_{tg}', fl and len(fl) == 4 and cifra(fl[0]['val']) == st['fund']['balance'] and bigs and cifra(fl[1]['val']) == cifra(bigs[0]['t']) - st['fund']['balance']
                   and cifra(fl[2]['val']) == st['fund']['monthly'], {'filas': filas_de_runway(fl), 'big': bigs and bigs[0]['t']})
            if v == 'nomo':
                tip = await i18n(pg, 'sn_nomo_tip', lang)
                pos = await pg.evaluate("(t)=>{const p=Array.from(document.querySelectorAll('#sheetBody p')).find(p=>__V.N(p.innerText)===t);const r=Array.from(document.querySelectorAll('#sheetBody .runway')).pop();return p&&r?p.getBoundingClientRect().top-r.getBoundingClientRect().bottom:null}", tip)
                ok(R, f'frase_se_queda_debajo_{tg}', pos is not None and pos >= 0, pos)
            ok(R, f'sin_cajitas_{tg}', not await V(pg, 'cajitas()'))


async def _como_v7100(S, R, caso, js, tg, v='base', lang='es', tema='light', n=None, extra=None):
    pg = await S.pagina(v, lang=lang, tema=tema, caso=caso); pr = await S.pagina(v, lang=lang, tema=tema, ref=True, caso=caso)
    await hoja(pr, js); await hoja(pg, js)
    viejo = filas_de_cajitas(await V(pr, 'cajitas()')); fl = await V(pg, 'filas()')
    ok(R, f'control_v7100_{tg}', n is None or len(viejo) == n, viejo)
    ok(R, f'filas_como_v7100_{tg}', filas_de_runway(fl) == viejo and len(fl) > 0, {'visto': filas_de_runway(fl), 'v7100': viejo})
    ok(R, f'sin_cajitas_{tg}', not await V(pg, 'cajitas()'))
    return pg, pr, fl


async def c_camino(S, R):
    for lang, tema in (('es', 'light'), ('en', 'dark')):
        tg = f'{lang}_{tema}'
        pg, pr, fl = await _como_v7100(S, R, 'camino', 'shWay()', tg, lang=lang, tema=tema, n=2)
        ok(R, f'pagos_anotados_{tg}', len(fl) == 2 and fl[1]['lab'] == await i18n(pg, 'pay_count', lang) and fl[1]['val'] == str(len(PAGOS)), filas_de_runway(fl))
        q = "()=>{const B=document.getElementById('sheetBody');return {bar:!!B.querySelector('.bar.thick'),body:Array.from(B.querySelectorAll('p.body')).map(p=>__V.N(p.innerText)),hint:Array.from(B.querySelectorAll('p.hint')).map(p=>__V.N(p.innerText))}}"
        a, b = await pg.evaluate(q), await pr.evaluate(q)
        # 6bl.2 (v7.113, K063; Wilmer 10 nov 02:20:20Z): «Cuánto del camino llevás» se redondea hacia abajo, como cada deuda; la v7.100 lo redondeaba al más
        # cercano (10%). El porcentaje esperado se calcula aquí, con enteros, de los montos que dice la misma frase (159,500 de 1,629,500 = 9,78 % -> 9);
        # lo demás (barra, resto de la frase, línea chica) sigue igual a la v7.100
        pct = lambda t: re.sub(r'\d+%', '#%', t)
        mm = re.search(r'₡([\d,]+) \D+ ₡([\d,]+) · (\d+)%', a['body'][0]) if a['body'] else None
        piso = (int(mm.group(1).replace(',', '')) * 100) // int(mm.group(2).replace(',', '')) if mm else None
        igual = [pct(x) for x in a['body']] == [pct(x) for x in b['body']] and a['bar'] == b['bar'] and a['hint'] == b['hint']
        ok(R, f'barra_frase_y_linea_se_quedan_{tg}', igual and a['bar'] and a['body'] and a['hint'] and mm is not None and int(mm.group(3)) == piso == 9
           and re.search(r'(\d+)%', b['body'][0]).group(1) == '10', {'v7101': a, 'v7100': b, 'piso': piso})


async def c_gasto_anio(S, R):
    for lang, tema in (('es', 'light'), ('en', 'dark')):
        tg = f'{lang}_{tema}'
        pg, pr, fl = await _como_v7100(S, R, 'gasto-anio', "shYearlyView('y1')", tg, lang=lang, tema=tema, n=4)
        ok(R, f'aparta_al_mes_{tg}', len(fl) == 4 and cifra(fl[3]['val']) == round(210000 / 12), filas_de_runway(fl))


async def c_te_llega(S, R):
    for v, n in (('base', 3), ('quin', 4)):
        for lang, tema in (('es', 'light'), ('en', 'dark')):
            tg = f'{v}_{lang}_{tema}'
            pg, pr, fl = await _como_v7100(S, R, 'te-llega', 'shIng()', tg, v=v, lang=lang, tema=tema, n=n)
            ag = [f for f in fl if f['lab'] == await i18n(pg, 'ing_agui', lang)]
            ok(R, f'aguinaldo_con_diciembre_debajo_{tg}', ag and ag[0]['sub'] == await i18n(pg, 'ing_agui_when', lang) and cifra(ag[0]['val']) == 450000, ag)
            ok(R, f'cada_mes_{tg}', fl and fl[0]['lab'] == await i18n(pg, 'ing_month', lang) and cifra(fl[0]['val']) == 900000, filas_de_runway(fl))


HOJAS_FILAS = [('ahorro_base', 'base', 'shSavNext()'), ('ahorro_nomo', 'nomo', 'shSavNext()'), ('ahorro_tres', 'tres', 'shSavNext()'), ('camino', 'base', 'shWay()'),
               ('gasto_anio', 'base', "shYearlyView('y1')"), ('te_llega', 'base', 'shIng()'), ('te_llega_quin', 'quin', 'shIng()'),
               ('datos_tarjeta', 'base', "shHist('d1')"), ('datos_prestamo', 'base', "shHist('d2')"), ('datos_no_la_se', 'base', "shHist('d4')"),
               ('por_dia', 'base', 'shPerDay()'), ('historial', 'base', 'shPays()')]


async def c_rayas(S, R):
    """6ba.9 1: cada fila va de borde a borde (el rótulo empieza en el borde izquierdo del grupo y el número termina en el derecho), con sus rayas.
    v7.114 · spec 6bp.1 regla 6 y 6m.9: la hoja de una deuda trae la fila «Color ›». Una fila cuyo valor termina en «›» sigue la regla de las
    flechitas (6m.9: «todas terminan en la misma línea: ancho − 43 px», 347 a 390 y 277 a 320; la misma que mide v763/p08.py) y no el borde del
    grupo (ancho − 22). Los valores sin flechita siguen en la línea de siempre. Lo demás (rótulo a la izquierda, rayas) se le exige igual."""
    vistos = {'ultima_sin_raya': 0, 'ultima_con_raya': 0, 'con_flechita': 0, 'sin_flechita': 0}
    for W, H in ((320, 568), (440, 956)):
        for nom, v, js in HOJAS_FILAS:
            pg = await S.pagina(v, W=W, H=H, caso='rayas')
            await hoja(pg, js)
            fl = await V(pg, 'filas()'); tg = f'{nom}_{W}'
            if not fl:
                ok(R, f'hay_filas_{tg}', False, 'sin .runway'); continue
            grupos = {}
            for f in fl:
                grupos.setdefault(f['grupo'], []).append(f)
            malos = []
            for g in grupos.values():
                for i, f in enumerate(g):
                    if not f['arriba']:
                        malos.append(('sin raya arriba', f['lab']))
                    flechita = f['val'].endswith('›')   # 6m.9: la flechita termina en ancho − 43; sin flechita, en el borde del grupo (6ba.9 1)
                    vistos['con_flechita' if flechita else 'sin_flechita'] += 1
                    if flechita and not js.startswith('shHist('):
                        malos.append(('fila con flechita fuera de la hoja de una deuda (6bp.1 regla 6)', f['lab'], f['val']))
                    if not cerca(f['labL'], f['par']['l'], 1) or not cerca(f['valR'], W - 43 if flechita else f['par']['r'], 1):
                        malos.append(('la flechita no termina en ancho − 43 (6m.9)' if flechita else 'no va de borde a borde', f['lab'], f['labL'], f['valR'], f['par']))
                    ultima = i == len(g) - 1
                    if not ultima and f['bb'] < 1:
                        malos.append(('sin raya abajo', f['lab']))
                    if ultima:
                        if f['sigue'] is None:
                            vistos['ultima_sin_raya'] += 1
                            if f['bb'] != 0:
                                malos.append(('raya colgando al final de la hoja', f['lab']))
                        else:
                            vistos['ultima_con_raya'] += 1
                            if f['bb'] < 1:
                                malos.append(('sin raya abajo y sigue algo', f['lab'], f['sigue']))
            ok(R, tg, not malos, malos)
    ok(R, 'control_hay_de_las_dos', vistos['ultima_sin_raya'] > 0 and vistos['ultima_con_raya'] > 0, vistos)
    # v7.114 · 6bp.1 regla 6: una fila «Color ›» por hoja de deuda de HOJAS_FILAS (3 hojas × 2 anchos); todas las demás filas, sin flechita
    hd = sum(1 for _, _, js in HOJAS_FILAS if js.startswith('shHist(')) * 2
    ok(R, 'control_flechitas_solo_la_de_color', vistos['con_flechita'] == hd and vistos['sin_flechita'] > vistos['con_flechita'], {**vistos, 'esperadas': hd})


async def c_espacio(S, R):
    for W, H in ((320, 568), (440, 956)):
        for v in ('base', 'nomo', 'tres'):
            pg = await S.pagina(v, W=W, H=H, caso='espacio')
            await hoja(pg, 'shSavNext()')
            bigs = [b for b in await V(pg, 'bigs()') if b['afterH3']]
            b = bigs[0] if bigs else None
            tg = f'{v}_{W}'
            arriba = b['r']['t'] - b['h3']['b'] if b else None
            abajo = b['nextSib']['r']['t'] - b['r']['b'] if b and b['nextSib'] else None
            ok(R, f'arriba_14_{tg}', cerca(arriba, 14, 1), {'arriba': arriba})
            ok(R, f'abajo_16_{tg}', cerca(abajo, 16, 1), {'abajo': abajo, 'siguiente': b and b['nextSib']})
    # cualquier otra hoja de esta tanda con un número grande justo debajo del título
    otros = []
    for nom, v, js in HOJAS_FILAS + [('mes', 'base', 'shMonth()'), ('otros', 'base', "shBgList('otros')")]:
        for W, H in ((320, 568), (440, 956)):
            pg = await S.pagina(v, W=W, H=H, caso='espacio'); await hoja(pg, js)
            for b in await V(pg, 'bigs()'):
                if b['afterH3']:
                    a = b['r']['t'] - b['h3']['b']; d = b['nextSib']['r']['t'] - b['r']['b'] if b['nextSib'] else None
                    if not (cerca(a, 14, 1) and (d is None or cerca(d, 16, 1))):
                        otros.append((nom, W, a, d))
    ok(R, 'las_demas_hojas', not otros, otros)


async def c_por_dia(S, R):
    for W, H, lang, tema in ((320, 568, 'es', 'light'), (440, 956, 'en', 'dark')):
        tg = f'{W}_{lang}_{tema}'
        pg = await S.pagina(W=W, H=H, lang=lang, tema=tema, caso='por-dia'); pr = await S.pagina(W=W, H=H, lang=lang, tema=tema, ref=True, caso='por-dia')
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}")
        await pg.click('.tabs [data-tab=savings]'); await pg.wait_for_timeout(500)
        tp = await pg.evaluate("()=>{const c=document.getElementById('mnDay');return c?__V.N(c.querySelector('.num').innerText):null}")
        await hoja(pr, 'shPerDay()'); await hoja(pg, 'shPerDay()')
        viejo = filas_de_runway(await V(pr, 'filas()'))
        ok(R, f'control_v7100_{tg}', len(viejo) == 3, viejo)
        C = await colores(pg); bigs = await V(pg, 'bigs()'); big = bigs[0] if bigs else None
        redondo = cifra(viejo[2][2]) if len(viejo) == 3 else None
        esperado = norm((await i18n(pg, 'day_per', lang)).replace('{amount}', money(redondo or 0)))
        ok(R, f'titular_redondeado_{tg}', big and big['prev'] and big['prev']['t'] == await i18n(pg, 'day_round', lang) and big['prev']['c'] == C['muted'], big)
        ok(R, f'numero_por_dia_{tg}', big and big['t'] == esperado and cifra(big['t']) == cifra(tp), {'big': big and big['t'], 'esperado': esperado, 'tu_plata': tp})
        ok(R, f'numero_30_a_40_{tg}', big and 29.5 <= big['fs'] <= 40.5, big and big['fs'])
        fl = filas_de_runway(await V(pg, 'filas()'))
        ok(R, f'dos_filas_{tg}', len(viejo) == 3 and fl == viejo[:2], {'visto': fl, 'v7100': viejo[:2]})
        t = await V(pg, 'texto()'); about = (await i18n(pg, 'day_about', lang)).split('{amount}')[0].strip()
        ok(R, f'sin_unos_{tg}', about not in t, about)
        close = await i18n(pg, 'day_close', lang)
        pos = await pg.evaluate("(t)=>{const p=Array.from(document.querySelectorAll('#sheetBody p')).find(p=>__V.N(p.innerText)===t);const r=Array.from(document.querySelectorAll('#sheetBody .runway')).pop();return p&&r?p.getBoundingClientRect().top-r.getBoundingClientRect().bottom:null}", close)
        ok(R, f'day_close_se_queda_{tg}', pos is not None and pos >= 0, pos)
        ok(R, f'sin_cajitas_{tg}', not await V(pg, 'cajitas()'))


async def c_otros(S, R):
    for k in ('otros', 'comida'):
        for lang, tema in (('es', 'light'), ('en', 'dark')):
            tg = f'{k}_{lang}_{tema}'
            pg = await S.pagina(lang=lang, tema=tema, caso='otros'); pr = await S.pagina(lang=lang, tema=tema, ref=True, caso='otros')
            js = f'shBgList({json.dumps(k)})'
            await hoja(pr, js); await hoja(pg, js)
            vb = await V(pr, 'bigs()')
            esp = sum(a for _, _, a, kk, _ in GASTOS if kk == k)
            ok(R, f'control_v7100_{tg}', vb and cifra(vb[0]['t']) == esp, vb and vb[0]['t'])
            C = await colores(pg); bigs = await V(pg, 'bigs()'); big = bigs[0] if bigs else None
            ok(R, f'lo_gastado_arriba_{tg}', big and big['prev'] and big['prev']['t'] == await i18n(pg, 'pp_spent_k', lang) and big['prev']['c'] == C['muted'], big)
            ok(R, f'suma_{tg}', big and cifra(big['t']) == esp, {'big': big and big['t'], 'esperado': esp})
            caja = await pg.evaluate("()=>{const b=Array.from(document.querySelectorAll('#sheetBody .big'))[0];return b?__V.caja(b):null}")
            ok(R, f'sin_caja_{tg}', caja is not None and all(c['bg'] in ('rgba(0, 0, 0, 0)', 'transparent') and c['bw'] == 0 for c in caja), caja)
            ok(R, f'sin_cajitas_{tg}', not await V(pg, 'cajitas()'))
            t = await V(pg, 'texto()')
            ok(R, f'sin_codigo_a_la_vista_{tg}', not any(x in t for x in ('/*', '*/', '${', '}')), t[:240])
            # 6bb.2 (v7.102): debajo del número de un grupo, «de {total} que gastaste en total» (bg_de_total; total = todos los grupos)
            linea = norm((await i18n(pg, 'bg_de_total', lang) or '').replace('{amount}', money(sum(a for _, _, a, _, _ in GASTOS))))
            ok(R, f'de_total_debajo_{tg}', big and big['next'] and big['next']['t'] == linea, {'visto': big and big['next'] and big['next']['t'], 'esperado': linea})


RING = re.compile(r'var\(--ring-(\d+)\)')


async def _igual(S, R, caso, js, tg, v='base', W=390, H=844, lang='es', tema='light', anillo=None):
    """El innerHTML de la hoja, igual al de la v7.100. anillo={id de deuda: N} (v7.114 · spec 6bp.1 regla 2): todo igual salvo el número de
    --ring-N, que en la v7.100 es el del puesto por saldo y ahora tiene que ser el de la deuda que ocupa ese puesto (se mira aparte, una por una)."""
    pg = await S.pagina(v, W=W, H=H, lang=lang, tema=tema, caso=caso); pr = await S.pagina(v, W=W, H=H, lang=lang, tema=tema, ref=True, caso=caso)
    await hoja(pr, js); await hoja(pg, js)
    a, b = await V(pg, 'html()'), await V(pr, 'html()')
    if anillo:
        na, nb = [int(x) for x in RING.findall(a)], [int(x) for x in RING.findall(b)]
        ids = re.findall(r'class="row-btn"[^>]*data-id="([^"]+)"', b)   # las filas de la tabla de la v7.100, en el orden por saldo: puesto → deuda
        n = len(ids)
        # control: la v7.100 pinta por puesto (anillo, rótulos y tabla: 1…n tres veces) y las deudas son las sembradas
        ok(R, f'control_v7100_por_puesto_{tg}', n > 1 and sorted(ids) == sorted(anillo) and nb == list(range(1, n + 1)) * 3, {'v7100': nb, 'filas': ids})
        esp = [anillo.get(ids[p - 1]) if 0 < p <= n else None for p in nb]
        ok(R, f'color_de_cada_deuda_{tg}', na == esp and na != nb, {'visto': na, 'esperado': esp, 'filas': ids, 'v7100': nb})
        a, b = RING.sub('var(--ring-N)', a), RING.sub('var(--ring-N)', b)
    if a != b:
        i = next((j for j in range(min(len(a), len(b))) if a[j] != b[j]), min(len(a), len(b)))
        ok(R, tg, False, {'v7101': a[max(0, i - 80):i + 160], 'v7100': b[max(0, i - 80):i + 160]})
    else:
        ok(R, tg, True)
    return pg


async def c_grupo_igual(S, R):
    for W, H, lang, tema in ((390, 844, 'es', 'light'), (320, 568, 'en', 'dark')):
        for g in ('comida', 'gustos', 'familia', 'pasajes'):
            await _igual(S, R, 'grupo-igual', f'shBgGroup({json.dumps(g)})', f'{g}_{W}_{lang}_{tema}', W=W, H=H, lang=lang, tema=tema)


async def c_album_igual(S, R):
    for W, H, lang, tema in ((390, 844, 'es', 'light'), (320, 568, 'en', 'dark')):
        await _igual(S, R, 'album-igual', 'shAlbum()', f'album_{W}_{lang}_{tema}', W=W, H=H, lang=lang, tema=tema)


async def c_total_igual(S, R):
    for W, H, lang, tema in ((390, 844, 'es', 'light'), (320, 568, 'en', 'dark')):
        pg = await _igual(S, R, 'total-igual', 'shTotal()', f'una_deuda_{W}_{lang}_{tema}', v='uno', W=W, H=H, lang=lang, tema=tema)
        tot = norm((await i18n(pg, 'tot_total', lang)).replace('{amount}', money(300000)))
        ok(R, f'total_debajo_de_la_deuda_{W}_{lang}_{tema}', tot in await V(pg, 'texto()') and not await V(pg, 'cajitas()'), tot)
        # v7.114 · spec 6bp.1 regla 2 (y 6bp.4 regla 2): el pedazo del anillo, su rótulo y el punto de la tabla llevan el color de la deuda, que ya no
        # cambia con el orden por saldo. Reglas 4 y 5: sin `color`, las sembradas toman en el orden de la lista el primero que nadie usa (d1 → 1 … d4 → 4).
        # Todo lo demás de la hoja sigue igual a la v7.100. Con una sola deuda (arriba) no cambia nada: es --ring-1 en las dos.
        anillo = {d['id']: i for i, d in enumerate(estado('base', lang)['debts'], 1)}
        await _igual(S, R, 'total-igual', 'shTotal()', f'control_varias_deudas_{W}_{lang}_{tema}', W=W, H=H, lang=lang, tema=tema, anillo=anillo)


async def c_gasto_pro(S, R):
    # v7.113 · spec 6bl.4 (Wilmer, 5 nov 06:47:34Z y 10 nov 02:28:02Z): la hoja de un gasto anotado vuelve a como era en la v7.100, sin cajita
    # (reemplaza 6ba.3 fila 7, que pedía la cajita «Monto»): el monto grande en `.big.pf-big` y la fecha de dateWords en `.pf-date`, cero cajitas.
    # La prueba nueva y más completa es v7113/super.py
    for lang, tema in (('es', 'light'), ('en', 'dark')):
        pg = await S.pagina(lang=lang, tema=tema, caso='gasto-pro')
        await hoja(pg, "shGasto('x1')")
        caj = await V(pg, 'cajitas()')
        dw = await pg.evaluate("()=>dateWords('2026-10-02')")
        big = await pg.evaluate("()=>{const e=document.querySelector('#sheetBody .big.pf-big');return e?e.innerText:null}")
        fe = await pg.evaluate("()=>{const e=document.querySelector('#sheetBody .pf-date');return e?e.innerText:null}")
        ok(R, f'monto_grande_sin_cajita_{lang}_{tema}', len(caj) == 0 and big is not None and cifra(big) == 35000 and fe is not None and norm(fe) == norm(dw),
           {'cajitas': caj, 'big': big, 'fecha': fe, 'dateWords': dw})


SIN_CAJITAS = [('mes', 'base', 'shMonth()'), ('mover', 'corto', 'shMove()'), ('historial', 'base', 'shPays()'), ('porque', 'base', 'shWhy()'),
               ('deuda_tarjeta', 'base', "shHist('d1')"), ('deuda_prestamo', 'base', "shHist('d2')"), ('deuda_cuotas', 'base', "shHist('d3')"),
               ('deuda_no_la_se', 'base', "shHist('d4')"), ('por_dia', 'base', 'shPerDay()'), ('otros', 'base', "shBgList('otros')"),
               ('ahorro', 'base', 'shSavNext()'), ('ahorro_nomo', 'nomo', 'shSavNext()'), ('ahorro_tres', 'tres', 'shSavNext()'), ('camino', 'base', 'shWay()'),
               ('gasto_anio', 'base', "shYearlyView('y1')"), ('te_llega', 'base', 'shIng()'), ('te_llega_quin', 'quin', 'shIng()')]


async def c_sin_cajitas(S, R):
    pg = await S.pagina(caso='sin-cajitas')
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}")
    await pg.click('.tabs [data-tab=today]'); await pg.wait_for_timeout(500)
    ok(R, 'control_hoy_tiene_cajitas', await pg.evaluate("()=>document.querySelectorAll('#view .cajita').length") > 0)
    malos = {}
    for nom, v, js in SIN_CAJITAS:
        pg = await S.pagina(v, caso='sin-cajitas'); await hoja(pg, js)
        c = await V(pg, 'cajitas()')
        if c:
            malos[nom] = c[:3]
    ok(R, 'ninguna', not malos, malos)


async def c_desborde(S, R):
    hojas = SIN_CAJITAS + [('grupo', 'base', "shBgGroup('comida')"), ('album', 'base', 'shAlbum()'), ('total_uno', 'uno', 'shTotal()'),
                           ('gasto', 'base', "shGasto('x1')"), ('mover_alcanza', 'base', 'shMove()')]
    for tema in ('light', 'dark'):
        for lang in ('es', 'en'):
            malos = []
            for nom, v, js in hojas:
                pg = await S.pagina(v, W=320, H=568, tema=tema, lang=lang, caso='desborde')
                if nom == 'porque':
                    await pg.evaluate("()=>{targetDebt().name='Tarjeta del Banco Nacional de Costa Rica Internacional Platino'}")
                await hoja(pg, js)
                d = await V(pg, 'desborde()')
                if d['sw'] > d['cw'] + 1 or d['out']:
                    malos.append((nom, d))
                for f in await V(pg, 'filas()'):
                    if (f['gap'] is not None and f['gap'] < 6) or (f['elGap'] is not None and f['elGap'] < -0.5):
                        malos.append((nom, 'rótulo y número se tocan', f['lab'], f['val'], f['gap'], f['elGap']))
                if nom == 'porque':
                    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.reload(); await pg.wait_for_timeout(600)
            ok(R, f'320_{tema}_{lang}', not malos, malos[:8])


CLAVES_6BA5 = ['pa_paid', 'mp_to_pay', 'eb_total', 'mn_left_eb', 'day_days', 'day_per', 'day_round', 'day_about', 'eb_until', 'bg_de', 'bg_over', 'bg_none',
               'pp_spent_k', 'f_amount', 'mn_short', 'dh_paid', 'dh_principal', 'dh_cost', 'dh_cost_ins', 'dh_hours', 'pay_count', 'wz5_k_start', 'ach_row', 'ach_count']


# textos que cambiaron después, con su spec: un cambio de estos se acepta solo si dice exactamente lo del spec (en los dos idiomas); cualquier otro
# texto distinto de la referencia sigue fallando
CAMBIOS_DESPUES = {
    'wi_no_plan': {'spec': '6bd.1 (v7.104, Wilmer 6 nov 02:22:13Z y 02:28:30Z)',
                   'es': 'Con tu pago de ahora la deuda no empieza a bajar. Primero hay que subir el pago.',
                   'en': "With your current payment, the debt won't start going down. You need to raise your payment first."},
    'tip37': {'spec': '6bf.4 (v7.106, Wilmer 6 nov 06:05:52Z: «apruebo el texto»)',
              'es': 'El día de pago, después de lo básico y tus deudas, apartá el ahorro antes de gastar en lo demás. Aunque sea poco.',
              'en': 'On payday, after the basics and your debts, set your savings aside before spending on anything else. Even a little.'},
    # 6bh.5 (v7.109, spec 27e588b2, Wilmer 6 nov 18:31:49Z: «si a los 9»): K005, el inglés de 6t.4 y 6t.6. «El español no cambia»:
    # 'es': None pide el español igual al de la referencia
    'pa_q': {'spec': '6bh.5 (v7.109, K005)', 'es': None, 'en': 'Is that all for {name} this month?'},
    'pa_plan': {'spec': '6bh.5 (v7.109, K005)', 'es': None, 'en': 'Planned'},
    'pa_paid': {'spec': '6bh.5 (v7.109, K005)', 'es': None, 'en': 'Paid'},
    'pa_yes': {'spec': '6bh.5 (v7.109, K005)', 'es': None, 'en': "Yes, that's it"},
    'pa_no': {'spec': '6bh.5 (v7.109, K005)', 'es': None, 'en': "No, there's more to pay"},
    'pa_line': {'spec': '6bh.5 (v7.109, K005)', 'es': None, 'en': "If that's it, you've got {amount} extra to spend this month."},
    # entre {month} y {year} va el espacio duro (\u00a0) que ya tenía la clave en la referencia, en ES y EN (el spec lo escribe como espacio; no se ve)
    'yv_again_q': {'spec': '6bh.5 (v7.109, K005)', 'es': None, 'en': 'You already marked {month}\u00a0{year} as paid on {date}. Is this a new payment?'},
    'yv_again_yes': {'spec': '6bh.5 (v7.109, K005)', 'es': None, 'en': "Yes, it's new"},
    'yv_again_no': {'spec': '6bh.5 (v7.109, K005)', 'es': None, 'en': 'No, same one'},
    # 6cb.3 (v7.111, spec c032cf88; Wilmer 7 nov 01:04:27Z, «Tus horas»): el paso 1 del recorrido de Progreso cambia de texto en los dos idiomas
    'ct_prog1_t': {'spec': '6cb.3 (v7.111)', 'es': 'Tus horas', 'en': 'Your hours'},
    'ct_prog1_b': {'spec': '6cb.3 (v7.111)', 'es': 'Las horas que traés de vuelta a casa. Cada logro trae un sticker.',
                   'en': 'The hours you bring back home. Each milestone earns a sticker.'},
    # 6bl.3 (v7.113, Wilmer 10 nov 03:30:25Z, «este mes» y «1 mes»): el «en» pasa de la frase al número, para que el último mes no diga «en este mes».
    # Lo que se lee con 2 o más meses no cambia. Los textos son los del spec 6bl.3 (wz2_zero y wz2_ends «terminás {m}», wz_in «en {n} meses ({date})»,
    # las 12 wz4_why_* con «la ves en cero {m}»); {m} = «en 21 meses», «en 1 mes» o «este mes».
    'wz2_zero': {'spec': '6bl.3 (v7.113)', 'es': 'Pagando {mins} al mes, terminás {m}.',
        'en': 'Paying {mins} a month, you finish {m}.'},
    'wz2_ends': {'spec': '6bl.3 (v7.113)', 'es': 'Con eso terminás {m}.',
        'en': 'With that you finish {m}.'},
    'wz_in': {'spec': '6bl.3 (v7.113)', 'es': 'en {n} meses ({date})',
        'en': 'in {n} months ({date})'},
    'wz4_why_snow': {'spec': '6bl.3 (v7.113)', 'es': 'Es la más pequeña: la ves en cero {m}. La más cara te ahorraría {amount} de intereses, menos de una semana de tu trabajo.',
        'en': 'It is the smallest: you see it at zero {m}. The most expensive would save you {amount} in interest, less than a week of your work.'},
    'wz4_why_snow_costs': {'spec': '6bl.3 (v7.113)', 'es': 'Es la más pequeña: la ves en cero {m}. La más cara te ahorraría {amount} de intereses.',
        'en': 'It is the smallest: you see it at zero {m}. The most expensive would save you {amount} in interest.'},
    'wz4_why_equal': {'spec': '6bl.3 (v7.113)', 'es': 'Da casi igual por cuál empecés. Es la más pequeña: la ves en cero {m}.',
        'en': 'It hardly matters which one you start with. It is the smallest: you see it at zero {m}.'},
    'wz4_why_snow_cuo': {'spec': '6bl.3 (v7.113); 6v8.76 (Wil 24 nov 19:00:47Z, «Los tres cambios»)', 'es': 'Es la más pequeña, sin contar las compras a cuotas: la ves en cero {m}. La más cara te ahorraría {amount} de intereses, menos de una semana de tu trabajo.',
        'en': 'It is the smallest, not counting installment purchases: you see it at zero {m}. The most expensive would save you {amount} in interest, less than a week of your work.'},
    'wz4_why_snow_costs_cuo': {'spec': '6bl.3 (v7.113); 6v8.76 (Wil 24 nov 19:00:47Z, «Los tres cambios»)', 'es': 'Es la más pequeña, sin contar las compras a cuotas: la ves en cero {m}. La más cara te ahorraría {amount} de intereses.',
        'en': 'It is the smallest, not counting installment purchases: you see it at zero {m}. The most expensive would save you {amount} in interest.'},
    'wz4_why_equal_cuo': {'spec': '6bl.3 (v7.113)', 'es': 'Da casi igual por cuál empecés. Es la más pequeña, sin contar las compras a cuotas: la ves en cero {m}.',
        'en': 'It hardly matters which one you start with. It is the smallest, not counting installment purchases: you see it at zero {m}.'},
    'wz4_why_snow_onb': {'spec': '6bl.3 (v7.113); 6v8.76 (Wil 24 nov 19:00:47Z, «Los tres cambios»)', 'es': 'Es la más pequeña de las que anotaste: la ves en cero {m}. La más cara te ahorraría {amount} de intereses, menos de una semana de tu trabajo.',
        'en': 'It is the smallest of the ones you logged: you see it at zero {m}. The most expensive would save you {amount} in interest, less than a week of your work.'},
    'wz4_why_snow_costs_onb': {'spec': '6bl.3 (v7.113); 6v8.76 (Wil 24 nov 19:00:47Z, «Los tres cambios»)', 'es': 'Es la más pequeña de las que anotaste: la ves en cero {m}. La más cara te ahorraría {amount} de intereses.',
        'en': 'It is the smallest of the ones you logged: you see it at zero {m}. The most expensive would save you {amount} in interest.'},
    'wz4_why_equal_onb': {'spec': '6bl.3 (v7.113)', 'es': 'Da casi igual por cuál empecés. Es la más pequeña de las que anotaste: la ves en cero {m}.',
        'en': 'It hardly matters which one you start with. It is the smallest of the ones you logged: you see it at zero {m}.'},
    'wz4_why_snow_cuo_onb': {'spec': '6bl.3 (v7.113); 6v8.76 (Wil 24 nov 19:00:47Z, «Los tres cambios»)', 'es': 'Es la más pequeña de las que anotaste, sin contar las compras a cuotas: la ves en cero {m}. La más cara te ahorraría {amount} de intereses, menos de una semana de tu trabajo.',
        'en': 'It is the smallest of the ones you logged, not counting installment purchases: you see it at zero {m}. The most expensive would save you {amount} in interest, less than a week of your work.'},
    'wz4_why_snow_costs_cuo_onb': {'spec': '6bl.3 (v7.113); 6v8.76 (Wil 24 nov 19:00:47Z, «Los tres cambios»)', 'es': 'Es la más pequeña de las que anotaste, sin contar las compras a cuotas: la ves en cero {m}. La más cara te ahorraría {amount} de intereses.',
        'en': 'It is the smallest of the ones you logged, not counting installment purchases: you see it at zero {m}. The most expensive would save you {amount} in interest.'},
    'wz4_why_equal_cuo_onb': {'spec': '6bl.3 (v7.113)', 'es': 'Da casi igual por cuál empecés. Es la más pequeña de las que anotaste, sin contar las compras a cuotas: la ves en cero {m}.',
        'en': 'It hardly matters which one you start with. It is the smallest of the ones you logged, not counting installment purchases: you see it at zero {m}.'},
    # v7.114 · spec 6n.8 c (Wilmer «b», 11 nov 15:58:54Z): en dh_zero el espacio entre «en» y «cero.» (y entre «at» y «zero.») es un espacio que no parte
    # (U+00A0, escrito aquí como \u00a0); «Las palabras no cambian». Dónde caen los renglones lo mide v765/t65-p32.py
    'dh_zero': {'spec': '6n.8 c (v7.114)', 'es': 'Esta deuda ya está en\u00a0cero.', 'en': 'This debt is already at\u00a0zero.'},
}

# 6bl.3 (v7.113): las cuatro claves nuevas del último mes (textos del spec, aprobados por Wilmer el 10 nov 03:30:25Z)
TEXTOS_6BL3 = {'plan_end_now': ('Terminás todo este mes.', 'Everything is paid this month.'),
               'plan_end_one': ('Terminás todo en 1 mes.', 'Everything is paid in 1 month.'),
               'wz_in_now': ('este mes ({date})', 'this month ({date})'),
               'wz_in_one': ('en 1 mes ({date})', 'in 1 month ({date})')}
# claves nuevas después, con su spec (cada una nombrada con `clave` en el spec): 6bz (v7.107, hoja de ahorro), 6bf.3 (v7.106, intereses) y
# 6bf.5 C5 (v7.108, spec 4544b351: int_guess e int_guess_n, la línea de la tasa supuesta)
CLAVES_DESPUES = {'plan_end_now', 'plan_end_one', 'wz_in_now', 'wz_in_one',   # 6bl.3 (v7.113)
                  'cah_1', 'cah_1s', 'cah_1z', 'cah_2', 'cah_2s', 'cah_3', 'cah_3s', 'cah_4', 'cah_4s', 'cah_5', 'cah_5s', 'cah_h',
                  'int_end', 'int_h', 'int_lab', 'int_min', 'int_never', 'int_never_n', 'int_none', 'int_note', 'int_plan', 'int_row',
                  'int_same', 'int_sec', 'int_slab', 'int_guess', 'int_guess_n',
                  # 6bz.7 (v7.110, spec 6bi; Wilmer 6 nov 13:28:59Z, Q): la sugerencia del ahorro; el texto lo mide v6bz/sugerir.py
                  'cah_sug0', 'cah_sug1', 'cah_llw', 'cah_ll1', 'cah_ll2', 'cah_ll3',
                  # v7.111 · spec 6bf.6: int_save, int_from e int_def son «(nueva)» en su tabla; 6cb, 3: los textos de la tarjeta «Tus intereses»
                  # («pagaste este año», «Con tu plan te ahorrás», «Ver tus intereses»; el spec no nombra sus claves). Los textos los mide v7106test
                  'int_save', 'int_from', 'int_def', 'int_paid_y', 'int_saves', 'int_see',
                  # v7.112 · spec U4 («Contanos», textos aprobados por Wilmer; nota en el spec, línea ~1789): las claves fb_*; el texto lo mide v7112/u4_contanos.py
                  'fb_auto', 'fb_auto_off', 'fb_copied', 'fb_copy', 'fb_day', 'fb_door', 'fb_door_sub', 'fb_empty', 'fb_h', 'fb_hint', 'fb_night', 'fb_q', 'fb_wa',
                  # v7.112 · spec 6bk.3 (Wilmer eligió T, 7 nov 08:59:28Z): el motivo de la hoja de ahorro; el texto lo mide v7112/t_ahorro_motivo.py
                  'cah_ok', 'cah_no', 'cah_no_go', 'cah_done',
                  # v7.111 · spec 6cb.4 (Wilmer 7 nov 01:44:23Z, B): el paso «Tus intereses» del recorrido de Progreso; el texto lo mide v7100/textos.py
                  'ct_prog_int_t', 'ct_prog_int_b',
                  # 6cb.4, corrección (Wilmer 7 nov 04:46:15Z): el paso sin la promesa del ahorro
                  'ct_prog_int_b0'}


# v7.114 (11 nov): las claves nuevas con el texto exacto del spec en los dos idiomas (es, en, sección). Una clave nueva solo se acepta si está aquí Y su
# texto es este, letra por letra; cualquier otra clave nueva, o una de estas con otro texto, hace fallar la prueba.
TEXTOS_V7114 = {
    # spec 6bp.2 (aprobados con W: Wilmer, 11 nov 01:46:10Z): la fila «Color», la hoja «Color de {debt}» y los 6 primeros nombres
    'dcol_row': ('Color', 'Color', '6bp.2'), 'dcol_t': ('Color de {debt}', '{debt} color', '6bp.2'),
    'dcol_0': ('Azul', 'Blue', '6bp.2'), 'dcol_1': ('Naranja', 'Orange', '6bp.2'), 'dcol_2': ('Turquesa', 'Teal', '6bp.2'),
    'dcol_3': ('Morado', 'Purple', '6bp.2'), 'dcol_4': ('Mostaza', 'Mustard', '6bp.2'), 'dcol_5': ('Fucsia', 'Fuchsia', '6bp.2'),
    # spec 6bp.4, tabla del punto 1 y punto 7 (Wilmer, 11 nov 06:31:55Z: «si a los nombres de los colores»): los nombres 7 a 12
    'dcol_6': ('Verde', 'Green', '6bp.4'), 'dcol_7': ('Rojo', 'Red', '6bp.4'), 'dcol_8': ('Celeste', 'Sky blue', '6bp.4'),
    'dcol_9': ('Café', 'Brown', '6bp.4'), 'dcol_10': ('Lila', 'Lilac', '6bp.4'), 'dcol_11': ('Agua', 'Aqua', '6bp.4'),
    # spec 6bn.9, «Rótulo nuevo» (Wilmer, 11 nov 06:01:41Z: «1 ok»): reemplaza a «Lo que sobra» / «The rest»
    'ing_sug_left': ('Podés ahorrar', 'You can save', '6bn.9'),
    # spec 6bo, «Respuestas de Wilmer (11 nov)»: el título Q (01:46:10Z) y los textos 2 a 7 (01:51:11Z, «si a los textos»)
    'yp_t': ('¿Ya pagaste?', 'Did you pay?', '6bo título'), 'yp_yes': ('Sí', 'Yes', '6bo texto 2'), 'yp_later': ('Recordame', 'Remind me', '6bo texto 3'),
    'yp_toast': ('Te pregunto de nuevo en 3 días.', "I'll ask again in 3 days.", '6bo texto 4'), 'yp_still': ('Todavía no', 'Not yet', '6bo texto 5'),
    'yp_sheet': ('Pagos hasta el {date}', 'Payments due by {date}', '6bo texto 6'), 'pd30_q': ('¿Te pagan el 30?', 'Is your payday the 30th?', '6bo texto 7'),
    # spec 6bq.1 (H): español aprobado; inglés aprobado por Wilmer el 11 nov 19:20:06Z («si a la traduccion»)
    'save_fail': ('No se pudo guardar en este teléfono.', "Couldn't save on this phone.", '6bq.1'),
    # v7.115 · spec 6bt.1 (V-1): español R2 (Wilmer, 12 nov 17:12:16Z) e inglés (Wilmer, 12 nov 18:56:09Z)
    'paid_on_m': ('pagado el {day} {month}', 'paid on {month} {day}', '6bt.1'),
}
CLAVES_DESPUES |= set(TEXTOS_V7114)

# v7.116 (17 nov): las claves nuevas de la v7.116 con el texto exacto del spec en los dos idiomas (es, en, sección). Al cargar se comprueba que cada
# texto está tal cual en su sección del spec (una copia mal hecha no pasa callada).
#   6bu.11 (P038, «Aprobados por Wil», 13 nov): doce avisos de los campos; ins_bad en inglés con «installment» (Wil, tarjeta de Diseño 16 nov
#   21:31:36Z; antes «…less than the payment.»). date_before_start: 6bu.18 (Wil, 13 nov 08:08:10Z, «Explicar con la fecha»; la tabla de 6bu.11
#   date_before_start ya está aprobado en 6bu.15 y 6bu.18; el encabezado «Propuesto por App» de la tabla quedó viejo). bad_data: 116-Q53 (Wil, 14 nov 16:35:06Z).
TEXTOS_V7116 = {
    'num_bad': ('No entendí ese monto. Escribilo solo con números, por ejemplo 150.000.', "I couldn't read that amount. Use numbers only, for example 150,000.", '### 6bu.11'),
    'num_big': ('Ese monto es demasiado grande. Revisalo.', 'That amount is too large. Please check it.', '### 6bu.11'),
    'rate_big': ('Revisá la tasa: ¿es {rate}% al año?', 'Check the rate: is it {rate}% a year?', '### 6bu.11'),
    'sal_range': ('Revisá el salario: tiene que ser lo que te entra al mes, por ejemplo 450.000.', 'Check your salary: it should be what you get each month, for example 450,000.', '### 6bu.11'),
    'wz_budget_all': ('Con ese monto pagás todas tus deudas de una vez.', 'With that amount you pay off all your debts at once.', '### 6bu.11'),
    'ins_bad': ('La póliza tiene que ser menos que la cuota.', 'Insurance must be less than the installment.', '### 6bu.11'),
    'day_range': ('El día de pago va del 1 al 31.', 'Your payday goes from 1 to 31.', '### 6bu.11'),
    'rate_bad': ('No entendí esa tasa. Escribila solo con números, por ejemplo 36.', "I couldn't read that rate. Use numbers only, for example 36.", '### 6bu.11'),
    'hrs_range': ('Las horas a la semana van de 1 a 112.', 'Hours per week go from 1 to 112.', '### 6bu.11'),
    'wi_amt_hint': ('Escribí un monto, solo números.', 'Enter an amount, numbers only.', '### 6bu.11'),
    'wi_raise_hint': ('Escribí un porcentaje entre 1 y 100.', 'Enter a percentage from 1 to 100.', '### 6bu.11'),
    'wi_surprise_never': ('Con un gasto así, el plan no termina con tu pago de ahora.', "With an expense like that, the plan won't finish at your current payment.", '### 6bu.11'),
    'date_before_start': ('Esa fecha es de antes de tu plan. Elegí una desde el {date}.', 'That date is before your plan started. Pick one from {date} on.', '### 6bu.18'),
    'bad_data': ('No pude leer tus datos guardados. Los guardé aparte para no perderlos. Si tenés un respaldo, restauralo.',
                 "I couldn't read your saved data. I saved it separately so it isn't lost. If you have a backup, restore it.", '### 6bu.13'),
}
CLAVES_DESPUES |= set(TEXTOS_V7116)
# v7.116 · spec 6bw.4 (opción 13): mn_o_debts_done pasa a «Pagadas ✓» (Wil) / «Paid ✓» (Wil, 13 nov 22:30:26Z)
CAMBIOS_DESPUES['mn_o_debts_done'] = {'spec': '6bw.4 (v7.116)', 'es': 'Pagadas ✓', 'en': 'Paid ✓', 'sec': '### 6bw.4'}
# v7.116 · spec 6cd.2 (Wil, 18 nov 09:21:32Z, opción 3; commit 50710dc5): currency_hint (Ajustes › Moneda) cambia a propósito
CAMBIOS_DESPUES['currency_hint'] = {'spec': '6cd.2 (v7.116)', 'es': 'Elegí la moneda en que están tus deudas. Cambiarla no convierte lo que ya escribiste.',
                                    'en': "Pick the currency your debts are in. Switching won't convert what you've already entered.", 'sec': '### 6cd.2'}


def _seccion_del_spec(titulo):
    s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'HOMECOMING-v7-SPEC.md'), encoding='utf-8').read()
    i = s.index(titulo + ' ')
    j = s.find('\n### ', i + 1)
    return s[i:j if j > 0 else len(s)]


for _k, (_es, _en, _sec) in list(TEXTOS_V7116.items()) + [(_c, (CAMBIOS_DESPUES[_c]['es'], CAMBIOS_DESPUES[_c]['en'], CAMBIOS_DESPUES[_c]['sec'])) for _c in ('mn_o_debts_done', 'currency_hint')]:
    _t = _seccion_del_spec(_sec)
    assert _es in _t and _en in _t, ('el texto de la prueba no está en el spec', _k, _sec)
# spec 6bq.1 (H): «No se pudo guardar en este teléfono.» está aprobado en español. El inglés NO: «Inglés: «Couldn't save on this phone.» Wilmer aprobó el
# español; el inglés va con foto para su sí.» Por eso save_fail NO está en CLAVES_DESPUES: la prueba sigue roja por esa sola clave hasta que el spec
# diga que Wilmer dio el sí al inglés (entonces se pasa a TEXTOS_V7114 con la cita). El español se comprueba igual.
SAVE_FAIL_ES = 'No se pudo guardar en este teléfono.'


def cambio_aceptado(k, a, b):
    """el texto de `a` es el del spec en los dos idiomas; con 'es': None, el español es el de la referencia `b` (no cambia)"""
    c = CAMBIOS_DESPUES.get(k)
    if not c:
        return False
    es = b['es'].get(k) if c['es'] is None else c['es']
    return a['es'].get(k) == es and a['en'].get(k) == c['en']


async def c_idioma(S, R):
    pg = await S.pagina(caso='idioma'); pr = await S.pagina(ref=True, caso='idioma')
    q = "()=>JSON.parse(JSON.stringify({es:I18N.es,en:I18N.en}))"
    a, b = await pg.evaluate(q), await pr.evaluate(q)
    ok(R, 'es_en_mismas_claves', set(a['es']) == set(a['en']), {'solo_es': sorted(set(a['es']) - set(a['en']))[:10], 'solo_en': sorted(set(a['en']) - set(a['es']))[:10]})
    ok(R, 'textos_6bl3_del_spec', all((a['es'].get(k), a['en'].get(k)) == v for k, v in TEXTOS_6BL3.items()), {k: (a['es'].get(k), a['en'].get(k)) for k in TEXTOS_6BL3})   # 6bl.3
    ok(R, 'textos_v7114_del_spec', all((a['es'].get(k), a['en'].get(k)) == v[:2] for k, v in TEXTOS_V7114.items()),
       {k: (a['es'].get(k), a['en'].get(k)) for k, v in TEXTOS_V7114.items() if (a['es'].get(k), a['en'].get(k)) != v[:2]})   # 6bp.2, 6bp.4, 6bn.9, 6bo
    ok(R, 'save_fail_es_del_spec', a['es'].get('save_fail') == SAVE_FAIL_ES, a['es'].get('save_fail'))   # 6bq.1
    ok(R, 'textos_v7116_del_spec', all((a['es'].get(k), a['en'].get(k)) == v[:2] for k, v in TEXTOS_V7116.items()),
       {k: (a['es'].get(k), a['en'].get(k)) for k, v in TEXTOS_V7116.items() if (a['es'].get(k), a['en'].get(k)) != v[:2]})   # 6bu.11, 6bu.18, 116-Q53
    if 'save_fail' in a['en'] and 'save_fail' not in b['en']:
        R['info_save_fail_en'] = 'sin el sí de Wilmer al inglés (spec 6bq.1: «el inglés va con foto para su sí»): ' + repr(a['en']['save_fail'])
    ok(R, 'ninguna_clave_nueva', set(a['es']) - set(b['es']) - CLAVES_DESPUES == {'bg_de_total'} and set(a['en']) - set(b['en']) - CLAVES_DESPUES == {'bg_de_total'} and not set(b['es']) - set(a['es']), {'sin_spec': sorted(set(a['es']) - set(b['es']) - CLAVES_DESPUES - {'bg_de_total'}), 'nuevas': sorted(set(a['es']) - set(b['es']))[:10], 'quitadas': sorted(set(b['es']) - set(a['es']))[:10]})
    # pa_paid (inglés) cambia por 6bh.5 (K005, spec 27e588b2): se acepta solo con el texto exacto de CAMBIOS_DESPUES; cualquier otro cambio falla
    cambian = [(l, k) for l in ('es', 'en') for k in CLAVES_6BA5 if (a[l].get(k) != b[l].get(k) and not cambio_aceptado(k, a, b)) or not a[l].get(k)]
    ok(R, 'claves_6ba5_iguales', not cambian, cambian)
    distintas = [k for k in a['es'] if k in b['es'] and (a['es'][k] != b['es'][k] or a['en'].get(k) != b['en'].get(k)) and not cambio_aceptado(k, a, b)]
    ok(R, 'ningun_texto_cambiado', not distintas, distintas[:10])
    R['info_cambios_aceptados'] = [k for k in a['es'] if k in b['es'] and (a['es'][k] != b['es'][k] or a['en'].get(k) != b['en'].get(k)) and cambio_aceptado(k, a, b)]


CASOS = [('mes', c_mes), ('mover', c_mover), ('mover-dibujo', c_mover_dibujo), ('historial', c_historial), ('porque', c_porque),
         ('deuda-hist', c_deuda_hist), ('pagaste-color', c_pagaste_color), ('deuda-datos', c_deuda_datos), ('ahorro', c_ahorro), ('camino', c_camino), ('gasto-anio', c_gasto_anio),
         ('te-llega', c_te_llega), ('rayas', c_rayas), ('filas-12', c_filas_12), ('espacio', c_espacio), ('por-dia', c_por_dia), ('otros', c_otros), ('grupo-igual', c_grupo_igual),
         ('album-igual', c_album_igual), ('total-igual', c_total_igual), ('gasto-pro', c_gasto_pro), ('sin-cajitas', c_sin_cajitas), ('desborde', c_desborde),
         ('idioma', c_idioma), ('consola', None)]


async def main():
    assert os.path.isfile(HTML), HTML
    base = servir_html(HTML); base_ref = servir_html(html_ref())
    resumen, fallan = {}, []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME) if CHROME else await p.chromium.launch()
        S = Sesion(b, base, base_ref)
        try:
            for nom, fn in CASOS:
                if SOLO and nom not in SOLO:
                    continue
                R = {'caso': nom}
                if fn is None:   # consola: todo lo que se corrió
                    ok(R, 'sin_errores', not ERRS, ERRS[:8])
                else:
                    n0 = len(ERRS)
                    try:
                        await fn(S, R)
                    except Exception as ex:
                        R['ok_sin_excepcion'] = False; R['excepcion'] = (type(ex).__name__ + ': ' + str(ex))[:400]; R['traza'] = traceback.format_exc()[-600:]
                    await S.cerrar()   # cada caso con sus páginas: con todas abiertas a la vez, Chromium se queda sin memoria («Page crashed»)
                    if len(ERRS) > n0:
                        R['errores_consola'] = [e[1:] for e in ERRS[n0:n0 + 5]]
                pasa = all(v for k, v in R.items() if k.startswith('ok_')) and any(k.startswith('ok_') for k in R)
                R['pasa'] = pasa
                print(json.dumps(R, ensure_ascii=False, default=str)); sys.stdout.flush()
                resumen[nom] = 'pasa' if pasa else 'falla'
                if not pasa:
                    fallan.append(nom)
        finally:
            await S.cerrar(); await b.close()
    print(json.dumps({'resumen': 'v7101test', 'html': HTML, 'motor': os.environ.get('MOTORES', 'chromium'), 'letra': LETRA, 'casos': resumen, 'fallan': fallan},
                     ensure_ascii=False))
    assert resumen and not fallan, f'fallan: {fallan}'


if __name__ == '__main__':
    asyncio.run(main())
