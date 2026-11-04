"""una_raya.py · prueba de la v7.84, spec 6ab.1 «Una sola raya sobre «Qué podés mover»».
Escrita desde el texto de 6ab.1 por otro agente, sin mirar cómo está hecho el arreglo: del código solo saqué ids y selectores
(#payOrder, #mnTot y su .name, #pfOkHint, .doors.mv-row .door .dl, #nav [data-tab]), cómo se arma el estado (loadDemo('base'), S.essentials,
S.theme + applyTheme(), S.pro y pfReady()) y los textos que ya existían (mn_short «No alcanza por», mv_h «Qué podés mover»). No leí la
regla CSS que cambió ni el diff de la v7.84.

LO QUE PIDE 6ab.1: en Tu plata, tarjeta «Tu mes», con «No alcanza», entre el final de lo de arriba (la frase del ✓ con PRO, o el total
«No alcanza por» sin PRO) y el texto «Qué podés mover» hay UNA sola raya; a 320, 390 y 440 px; de día y de noche; con y sin PRO.

CÓMO SE MIDE (en los píxeles, no en el CSS): captura de la pantalla con la tarjeta a la vista (escala 1); se toma la franja de filas entre
el borde de abajo de lo de arriba y el borde de arriba del texto «Qué podés mover» (rects de la página); el fondo de la tarjeta es el color
más repetido en esa franja; una fila es «raya» si el 90 % o más de sus píxeles, a lo ancho del contenido de la tarjeta (de borde a borde
menos el relleno), se distinguen del fondo (algún canal difiere en más de 12); filas de raya seguidas cuentan como una sola raya (una
raya de 2 px es una). Texto y flechitas no llegan al 90 % del ancho, así que no cuentan.

CONTROLES (para que la medida no pase vacía): en cada caso, con la misma pantalla,
  · ok_control_<caso>_dos: se inyecta una raya extra encima de la fila (border-top + margen en «.doors.mv-row>.door», lo que Wilmer vio) y
    el detector tiene que ver 2 rayas;
  · ok_control_<caso>_cero: se apagan la raya de la caja y la de la fila y tiene que ver 0.
Al final se quita la inyección y se vuelve a medir: ok_<caso>_una_despues (vuelve a 1).

CASOS (SOLO=<caso> corre uno): {320,390,440}_{dia,noche}_{pro,sinpro}. Para cada uno, además de ok_<caso>_una:
  ok_<caso>_no_alcanza (el total dice «No alcanza por»), ok_<caso>_fila (existe la fila «Qué podés mover» dentro de «Tu mes»),
  ok_<caso>_pro (pfReady() coincide con el caso), ok_<caso>_tema (el fondo de la tarjeta es oscuro de noche y claro de día).
Global: ok_sin_errores_consola.

Para tener «No alcanza»: S.essentials = 1,400,000 con el salario del ejemplo (1,450,000) más las deudas y el ahorro al mes pasan lo que
llega. Para PRO: S.pro = {on:true, g:[], q:{on:false, a:0}} (pfReady() pide ingreso y lo básico > 0).

Supuestos y dudas:
  · «La frase del ✓» es #pfOkHint (solo sale con PRO); «el total» es #mnTot. El texto «Qué podés mover» es el .dl de la puerta en .doors.mv-row.
  · De noche se pone S.theme='dark' (no el color del sistema); el fondo se comprueba por luminancia.
  · No comprobado en iPhone; solo Chromium. APP_DIR elige la app (por defecto ../../app desde pruebas/v784/); CHROME el navegador. Sin
    service worker; reloj fijo al 31 oct 2026.

Falla con la v7.83.1: ok_<caso>_una y ok_<caso>_una_despues (ve 2 rayas) en los 12 casos; las ok_control_ pasan con las dos.

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  APP_DIR=/ruta/a/app python v784/una_raya.py          # SOLO=390_noche_pro para un caso
"""
import asyncio, functools, http.server, io, json, math, os, threading

from PIL import Image
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.abspath(os.environ.get('APP_DIR') or os.path.join(AQUI, '..', '..', 'app'))
CHROME = os.environ.get('CHROME') or next((p for p in ('/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/opt/pw-browsers/chromium') if os.path.exists(p)), None)
SOLO = os.environ.get('SOLO')
RELOJ = '2026-10-31T10:00:00-06:00'
H = 844
ANCHOS = (320, 390, 440)
TEMAS = (('dia', 'light'), ('noche', 'dark'))
PROS = (('pro', True), ('sinpro', False))
ESENCIALES = 1400000            # con el salario del ejemplo (1,450,000) + deudas + ahorro al mes → no alcanza
UMBRAL_CANAL = 12               # un píxel «se distingue» del fondo si algún canal difiere en más de esto
CUBRE = .90                     # una fila es raya si cubre el 90 % o más del ancho del contenido
TX = {'mn_short': 'No alcanza por', 'mv_h': 'Qué podés mover'}   # textos del spec (ya existían), no t()

# las dos inyecciones de control (ids propios de la prueba)
CSS_DOS = '#payOrder .doors.mv-row>.door{border-top:1px solid var(--hair)!important;margin-top:12px!important}'
CSS_CERO = '#payOrder .doors.mv-row{border-top:0!important}#payOrder .doors.mv-row>.door{border-top:0!important}'


class _Callado(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def servir():
    h = functools.partial(_Callado, directory=APP_DIR)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f'http://127.0.0.1:{srv.server_address[1]}/'


MONTAR = """(c)=>{loadDemo('base');S.lang='es';S.theme=c.theme;S.onboarded=true;S.toured=true;S.nameAsked=true;S.planDone=true;
  S.tips={today:true,debts:true,money:true,pro:true,savings:true,progress:true,progress2:true};S.cur='₡';S.essentials=c.ess;
  if(c.pro)S.pro={on:true,g:[],q:{on:false,a:0}};else delete S.pro;
  save(true);try{applyTheme()}catch(e){}try{if(sheetOpen())closeSheet(true)}catch(e){}tab='savings';render();window.scrollTo(0,0);return true}"""

MEDIR = """(c)=>{const q=s=>document.querySelector(s);const card=q('#payOrder');if(!card)return {card:null};
  const tot=q('#payOrder #mnTot'),hint=q('#payOrder #pfOkHint'),fila=q('#payOrder .doors.mv-row .door'),dl=fila?fila.querySelector('.dl'):null;
  const arriba=hint||tot;   /* v7.87 · 6ad.3: la frase del ✓ sale con tarjeta, con el PRO o sin él */if(arriba)arriba.scrollIntoView({block:'center'});
  const R=e=>{if(!e)return null;const r=e.getBoundingClientRect();return {l:r.left,r:r.right,t:r.top,b:r.bottom}};
  const cs=getComputedStyle(card);
  return {card:R(card),pad_l:parseFloat(cs.paddingLeft),pad_r:parseFloat(cs.paddingRight),bw:parseFloat(cs.borderLeftWidth),
    arriba:R(arriba),texto:R(dl),texto_txt:dl?dl.textContent.trim():null,total_txt:tot?tot.querySelector('.name').textContent.trim():null,
    hay_hint:!!hint,pro:(()=>{try{return pfReady()}catch(e){return null}})(),tema_oscuro:(()=>{try{return isDark()}catch(e){return null}})(),
    fondo_css:cs.backgroundColor,vw:innerWidth,doc_sw:document.documentElement.scrollWidth}}"""


def rayas(img, M):
    """Cuenta las rayas horizontales entre lo de arriba y el texto «Qué podés mover» en la captura del viewport (escala 1)."""
    if not (M.get('card') and M.get('arriba') and M.get('texto')):
        return {'rayas': None, 'motivo': 'faltan elementos', 'filas': []}
    y0, y1 = math.ceil(M['arriba']['b']), math.floor(M['texto']['t'])
    x0 = math.ceil(M['card']['l'] + M['bw'] + M['pad_l'])
    x1 = math.floor(M['card']['r'] - M['bw'] - M['pad_r'])
    if y1 <= y0 or x1 <= x0 or y0 < 0 or y1 > img.height:
        return {'rayas': None, 'motivo': f'franja vacía o fuera de la captura ({y0}-{y1})', 'filas': []}
    px = img.load()
    # el fondo de la tarjeta: el color más repetido en la franja
    cuenta = {}
    for y in range(y0, y1):
        for x in range(x0, x1):
            c = px[x, y][:3]
            cuenta[c] = cuenta.get(c, 0) + 1
    fondo = max(cuenta, key=cuenta.get)
    ancho = x1 - x0
    filas = []
    for y in range(y0, y1):
        n = 0
        for x in range(x0, x1):
            c = px[x, y]
            if max(abs(c[0] - fondo[0]), abs(c[1] - fondo[1]), abs(c[2] - fondo[2])) > UMBRAL_CANAL:
                n += 1
        if n / ancho >= CUBRE:
            filas.append(y)
    grupos = []
    for y in filas:
        if grupos and y == grupos[-1][-1] + 1:
            grupos[-1].append(y)
        else:
            grupos.append([y])
    lum = .2126 * fondo[0] + .7152 * fondo[1] + .0722 * fondo[2]
    return {'rayas': len(grupos), 'filas': filas, 'grupos': [[g[0], g[-1]] for g in grupos], 'fondo': list(fondo), 'lum': round(lum, 1),
            'franja': [y0, y1], 'ancho': ancho}


async def captura(pg):
    return Image.open(io.BytesIO(await pg.screenshot())).convert('RGB')


async def medir(pg, pro, estilo=None):
    if estilo:
        await pg.evaluate("(s)=>{let e=document.getElementById('hcPruebaRaya');if(!e){e=document.createElement('style');e.id='hcPruebaRaya';document.head.appendChild(e)}e.textContent=s}", estilo)
    else:
        await pg.evaluate("()=>{const e=document.getElementById('hcPruebaRaya');if(e)e.remove()}")
    await pg.wait_for_timeout(250)
    M = await pg.evaluate(MEDIR, {'pro': pro})
    await pg.wait_for_timeout(250)
    img = await captura(pg)
    return M, rayas(img, M)


async def caso(b, URL, errs, w, tema, pro, R):
    nombre = f'{w}_{tema[0]}_{pro[0]}'
    ctx = await b.new_context(viewport={'width': w, 'height': H}, device_scale_factor=1, is_mobile=True, has_touch=True, locale='es-CR',
                              timezone_id='America/Costa_Rica', service_workers='block', color_scheme=tema[1], reduced_motion='reduce')
    ctx.set_default_timeout(8000); ctx.set_default_navigation_timeout(60000)
    pg = await ctx.new_page()
    pg.on('pageerror', lambda e: errs.append(nombre + ' pageerror: ' + str(e)[:300]))
    pg.on('console', lambda m: errs.append(nombre + ' console: ' + m.text[:300]) if m.type == 'error' and not m.location.get('url', '').endswith('/favicon.ico') else None)
    await pg.clock.set_fixed_time(RELOJ)
    await pg.goto(URL + 'index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.wait_for_timeout(300)
    await pg.evaluate(MONTAR, {'theme': tema[1], 'pro': pro[1], 'ess': ESENCIALES})
    await pg.wait_for_timeout(2000)          # carretes (0,9–1,8 s) y fundido de pestaña
    try:
        await pg.wait_for_function("()=>!document.getElementById('toast').classList.contains('on')", timeout=6000)
    except Exception:
        pass

    M, X = await medir(pg, pro[1])
    _, Xdos = await medir(pg, pro[1], CSS_DOS)
    _, Xcero = await medir(pg, pro[1], CSS_CERO)
    _, Xfin = await medir(pg, pro[1])

    R[f'ok_{nombre}_no_alcanza'] = M.get('total_txt') == TX['mn_short']
    R[f'ok_{nombre}_fila'] = M.get('texto_txt') == TX['mv_h']
    # v7.87 · spec 6ad.3 (línea ~4199): #pfOkHint sale con tarjeta (salario y lo básico), no con el PRO: hay frase del ✓ también sin el PRO; pfReady() sigue siendo el PRO
    R[f'ok_{nombre}_pro'] = M.get('pro') is pro[1] and M.get('hay_hint') is True
    oscuro = tema[1] == 'dark'
    R[f'ok_{nombre}_tema'] = M.get('tema_oscuro') is oscuro and X.get('lum') is not None and ((X['lum'] < 90) if oscuro else (X['lum'] > 200))
    R[f'ok_{nombre}_una'] = X.get('rayas') == 1
    R[f'ok_control_{nombre}_dos'] = Xdos.get('rayas') == 2
    R[f'ok_control_{nombre}_cero'] = Xcero.get('rayas') == 0
    R[f'ok_{nombre}_una_despues'] = Xfin.get('rayas') == 1
    R[f'info_{nombre}'] = {'rayas': X.get('rayas'), 'grupos': X.get('grupos'), 'franja': X.get('franja'), 'fondo': X.get('fondo'), 'lum': X.get('lum'),
                           'fondo_css': M.get('fondo_css'), 'ancho_medido': X.get('ancho'), 'motivo': X.get('motivo'),
                           'control_dos': Xdos.get('grupos'), 'control_cero': Xcero.get('rayas'), 'vw': M.get('vw'), 'doc_sw': M.get('doc_sw'),
                           'arriba': M.get('arriba'), 'texto': M.get('texto')}
    await ctx.close()


async def main():
    if not CHROME:
        raise SystemExit('Falta CHROME (ruta al ejecutable de Chromium)')
    srv, URL = servir()
    errs, R = [], {'app': APP_DIR}
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=CHROME, headless=True)
            for w in ANCHOS:
                for tema in TEMAS:
                    for pro in PROS:
                        nombre = f'{w}_{tema[0]}_{pro[0]}'
                        if SOLO and SOLO != nombre:
                            continue
                        await caso(b, URL, errs, w, tema, pro, R)
            await b.close()
    finally:
        srv.shutdown()
    R['ok_sin_errores_consola'] = not errs
    R['info_errores'] = errs[:20]
    print(json.dumps(R, ensure_ascii=False, indent=1))
    malas = [k for k, v in R.items() if k.startswith('ok_') and v is not True]
    assert not malas, 'Fallan: ' + ', '.join(malas)


if __name__ == '__main__':
    asyncio.run(main())
