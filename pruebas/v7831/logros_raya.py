"""logros_raya.py · prueba de la v7.83.1, spec 6z.4 «"Tus logros" sin la raya de abajo».
Escrita desde el texto de «### 6z.4» del spec por otro agente, sin mirar cómo está hecho el cambio.

Qué mide (6z.4): en Progreso, la fila «Tus logros · {n} de 26 ›» (`#stkCard.logros-row`):
  - tiene raya arriba (la de `.doors`): en el estilo (border-top de #stkCard visible) y en los píxeles (un renglón de la foto, a lo ancho
    de la fila, distinto del fondo de arriba y de abajo);
  - no tiene raya abajo: ni en el estilo (border-bottom de su `.door` ni de #stkCard; tampoco un borde en ::before/::after) ni en los píxeles
    (ningún renglón cerca del borde de abajo de la fila es una línea a lo ancho);
  - otra fila `.doors` de la app sigue con su raya de abajo: la primera fila de Ajustes (`#view .doors.set-rows .door`, la pantalla de
    Ajustes que abre el engranaje), en el estilo y en
    los píxeles (6z.4: «Las otras filas .doors de la app no cambian»).
A 320, 390 y 440 px, de día y de noche (S.theme y el color del sistema), en español, con los datos de ejemplo y reloj fijo.

Controles (para que no pase vacía):
  · el estado es el del caso: ancho, tema (isDark y la luz del fondo), pestaña Progreso, la fila existe, tiene la clase logros-row y su
    texto lleva el rótulo de los logros (t('ach_row'));
  · el detector de líneas encuentra la raya de arriba de «Tus logros» y la de abajo de la fila de Ajustes (si no las encontrara, la prueba
    de «no hay raya abajo» no valdría nada); la fila está entera dentro de la pantalla y no la tapa nada (elementFromPoint);
  · Ajustes se abrió (body.set-mode, con filas .doors.set-rows) y la fila que se mide no es la última (la última no lleva raya por 6p.9 b);
  · sin errores de consola ni de página.

Cómo se mira una raya en los píxeles: foto a 2× de la pantalla; para cada renglón de píxeles de los 3 px CSS de adentro de la fila, junto a su
borde (arriba o abajo; solo renglones enteros dentro de la caja), se cuenta qué parte del ancho (sin 4 px a cada lado) es distinta (suma de
|ΔR|+|ΔG|+|ΔB| ≥ UMBRAL) del renglón de 6 px CSS más arriba y del de 6 px más abajo, en la misma columna. Es raya si algún renglón lo cumple en
≥ 80 % del ancho.
Ojo (lo que vi al escribirla): con los datos de ejemplo, debajo de «Tus logros» sigue la tarjeta «Historial de pagos» (`#paysCard`) pegada,
sin espacio (≈0,2 px); su borde redondeado de arriba queda justo donde estaba la raya. Ese borde es de la tarjeta, no de la fila, y no lo cuento
(por eso se miran solo renglones dentro de la caja de la fila). Si Wilmer ve ese borde como «la línea de abajo», esta prueba no lo detecta: es
una pregunta de diseño, no de esta prueba. Se guarda en info['siguiente_*'] (id y separación).

Supuestos y dudas:
  · «Raya» = un borde (border-*) o una línea pintada a lo ancho de la fila; una sombra o un degradado que no sea renglón no lo cuento.
  · El fondo de arriba y de abajo de la fila se toma de la misma foto (6 px CSS): si algo con texto quedara justo ahí, el renglón no cuenta como
    distinto en esas columnas; por eso se pide 80 % y no 100 %.
  · UMBRAL = 6 (de 765). Con ese umbral la raya de arriba y la de Ajustes se encuentran en el 100 % del ancho, de día y de noche, en las dos
    copias; si Wilmer cambia --hair a algo casi igual al fondo, revisar.
  · No comprobado en iPhone ni con la letra de Apple; solo Chromium.
  · APP_DIR elige la app (por defecto ../../app, desde pruebas/v7831/); CHROME elige el navegador. Sin service worker.

Falla con la v7.83 (las `ok_*_sin_raya_abajo*`; los controles y la raya de arriba pasan con las dos).

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  APP_DIR=/ruta/a/app python v7831/logros_raya.py
"""
import asyncio, functools, http.server, io, json, math, os, threading

from PIL import Image
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.abspath(os.environ.get('APP_DIR') or os.path.join(AQUI, '..', '..', 'app'))
CHROME = os.environ.get('CHROME') or next((p for p in ('/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/opt/pw-browsers/chromium') if os.path.exists(p)), None)
RELOJ = '2026-10-31T10:00:00-06:00'
TAM = {320: 568, 390: 844, 440: 956}
TEMAS = ('light', 'dark')
DPR = 2
UMBRAL = 6


class _Callado(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def servir():
    h = functools.partial(_Callado, directory=APP_DIR)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f'http://127.0.0.1:{srv.server_address[1]}/'


MONTAR = """(c)=>{loadDemo('base');S.lang='es';S.theme=c.theme;S.onboarded=true;S.toured=true;S.nameAsked=true;S.planDone=true;
  S.tips={today:true,debts:true,money:true,savings:true,progress:true};save(true);try{applyTheme()}catch(e){}
  try{if(sheetOpen())closeSheet(true)}catch(e){}tab='progress';render();window.scrollTo(0,0);return true}"""

# el estilo de una caja: bordes de arriba y abajo, también en ::before/::after
ESTILO = """(sel)=>{const e=document.querySelector(sel);if(!e)return null;
  const b=(st,lado)=>{const w=parseFloat(st['border'+lado+'Width'])||0,s=st['border'+lado+'Style'],c=st['border'+lado+'Color'];
    const m=String(c).match(/rgba?\\(([^)]+)\\)/);const a=m?(m[1].split(',').length>3?parseFloat(m[1].split(',')[3]):1):1;
    return {w,s,c,visible:w>0&&s!=='none'&&s!=='hidden'&&a>0}};
  const o={};for(const [n,ps] of [['caja',null],['antes','::before'],['despues','::after']]){const st=getComputedStyle(e,ps);
    o[n]={arriba:b(st,'Top'),abajo:b(st,'Bottom'),content:ps?st.content:null}}
  const r=e.getBoundingClientRect();o.rect={x:r.x,y:r.y,w:r.width,h:r.height,bottom:r.bottom,top:r.top,left:r.left,right:r.right};return o}"""

ESTADO = """()=>{const s=document.getElementById('stkCard'),d=s&&s.querySelector('.door'),bg=getComputedStyle(document.body).backgroundColor;
  const m=(bg.match(/[\\d.]+/g)||[]).slice(0,3).map(Number);
  let tapada=null;if(s){const r=s.getBoundingClientRect(),pts=[[r.left+20,r.top+r.height/2],[r.right-30,r.top+r.height/2]];
    tapada=pts.some(([x,y])=>{const h=document.elementFromPoint(x,y);return !h||!s.contains(h)})}
  return {W:document.documentElement.clientWidth,H:innerHeight,tab,oscuro:isDark(),lum:m.length?(m[0]+m[1]+m[2])/3:-1,
    hay:!!s,logros:!!s&&s.classList.contains('logros-row')&&s.classList.contains('doors'),hayDoor:!!d,
    texto:s?s.textContent.replace(/\\s+/g,' ').trim():'',rotulo:t('ach_row'),tapada,
    dentro:!!s&&s.getBoundingClientRect().top>=0&&s.getBoundingClientRect().bottom<=innerHeight}}"""


def lineas(im, x0, x1, y_desde, y_hasta, dpr=DPR):
    """¿Hay un renglón-línea entre y_desde e y_hasta (CSS, renglones de píxel enteros adentro)? Devuelve (hay, mejor fracción, renglón)."""
    W, H = im.size
    px = im.load()
    xs = [x for x in range(int((x0 + 4) * dpr), int((x1 - 4) * dpr)) if 0 <= x < W]
    mejor, mejor_y = 0.0, None
    for y in range(math.ceil(y_desde * dpr), math.floor(y_hasta * dpr)):
        ya, yb = y - 6 * dpr, y + 6 * dpr
        if not (0 <= ya < H and 0 <= yb < H and 0 <= y < H) or not xs:
            continue
        n = 0
        for x in xs:
            c, a, b = px[x, y], px[x, ya], px[x, yb]
            if sum(abs(c[i] - a[i]) for i in range(3)) >= UMBRAL and sum(abs(c[i] - b[i]) for i in range(3)) >= UMBRAL:
                n += 1
        f = n / len(xs)
        if f > mejor:
            mejor, mejor_y = f, y / dpr
    return mejor >= 0.8, round(mejor, 3), mejor_y


async def foto(pg):
    return Image.open(io.BytesIO(await pg.screenshot())).convert('RGB')


async def main():
    srv, URL = servir()
    R, info, errs = {}, {}, []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for W in (320, 390, 440):
            for tema in TEMAS:
                n = f'{W}_{"noche" if tema == "dark" else "dia"}'
                e0 = len(errs)
                ctx = await b.new_context(viewport={'width': W, 'height': TAM[W]}, device_scale_factor=DPR, is_mobile=True, has_touch=True,
                                          locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block',
                                          color_scheme=tema, reduced_motion='reduce')
                ctx.set_default_timeout(8000); ctx.set_default_navigation_timeout(60000)
                pg = await ctx.new_page()
                pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:300]))
                pg.on('console', lambda m: errs.append('console: ' + m.text[:300]) if m.type == 'error' and not m.location.get('url', '').endswith('/favicon.ico') else None)
                await pg.clock.set_fixed_time(RELOJ)
                await pg.goto(URL + 'index.html')
                await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
                await pg.wait_for_timeout(300)
                await pg.evaluate(MONTAR, {'theme': tema})
                await pg.wait_for_timeout(600)
                await pg.evaluate("()=>{const s=document.getElementById('stkCard');if(s)s.scrollIntoView({block:'center',behavior:'instant'})}")
                await pg.wait_for_timeout(500)

                # ---------------- «Tus logros» en Progreso
                X = await pg.evaluate(ESTADO)
                caja = await pg.evaluate(ESTILO, '#stkCard')
                door = await pg.evaluate(ESTILO, '#stkCard .door')
                im = await foto(pg)
                r = caja['rect'] if caja else None
                if r:
                    # solo renglones de píxel que caen enteros dentro de la caja de la fila: la tarjeta que sigue («Historial de pagos»)
                    # puede empezar pegada debajo, y su borde es de ella, no de la fila
                    arriba = lineas(im, r['left'], r['right'], r['top'], r['top'] + 3)
                    abajo_door = lineas(im, r['left'], r['right'], door['rect']['bottom'] - 3, door['rect']['bottom']) if door else (False, 0, None)
                    abajo_caja = lineas(im, r['left'], r['right'], r['bottom'] - 3, r['bottom'])
                    sig = await pg.evaluate("()=>{const s=document.getElementById('stkCard'),n=s&&s.nextElementSibling;if(!n)return null;const r=n.getBoundingClientRect();return {id:n.id,cls:String(n.className),top:r.top,gap:r.top-s.getBoundingClientRect().bottom}}")
                    info[f'siguiente_{n}'] = sig
                else:
                    arriba = abajo_door = abajo_caja = (False, 0, None)
                info[f'logros_{n}'] = {'estado': X, 'estilo_caja': caja, 'estilo_door': door, 'pix_arriba': arriba,
                                       'pix_abajo_door': abajo_door, 'pix_abajo_caja': abajo_caja}
                oscuro_ok = X['oscuro'] == (tema == 'dark') and ((X['lum'] < 90) if tema == 'dark' else (X['lum'] > 200))
                R[f'ok_control_{n}_estado'] = X['W'] == W and X['tab'] == 'progress' and oscuro_ok and X['hay'] and X['logros'] and X['hayDoor'] \
                    and bool(X['rotulo']) and X['rotulo'] in X['texto']
                R[f'ok_control_{n}_fila_entera_en_pantalla_y_sin_tapar'] = X['dentro'] and X['tapada'] is False
                # la raya de arriba sigue (estilo y píxeles); los píxeles son también control del detector
                R[f'ok_{n}_raya_arriba_estilo'] = bool(caja) and caja['caja']['arriba']['visible']
                R[f'ok_{n}_raya_arriba_pixeles'] = arriba[0]
                # sin raya abajo
                sin_borde = bool(caja) and bool(door) and not door['caja']['abajo']['visible'] and not caja['caja']['abajo']['visible'] \
                    and not any(z[k]['abajo']['visible'] and z[k]['content'] not in ('none', 'normal') for z in (caja, door) for k in ('antes', 'despues'))
                R[f'ok_{n}_sin_raya_abajo_estilo'] = sin_borde
                # v8 · spec 6v8.31 (fila 41, Wil 17 nov 04:29:42Z): «Tus logros» ya no es fila suelta; es la primera fila de una tarjeta arriba de
                # todo, con «Historial de pagos» debajo y «una raya fina entre las dos». Esa raya (el borde de arriba de #paysRow) y el borde de la
                # tarjeta ocupan los renglones que 6z.4 pedía limpios: con la capa 61 prendida se pide la raya fina en el estilo, que sea de
                # #paysRow (la fila de los logros sigue sin borde abajo propio: sin_raya_abajo_estilo) y que la tarjeta lleve las dos filas
                v41 = await pg.evaluate("()=>document.documentElement.classList.contains('v8-fila41')&&!!document.querySelector('#stkCard.card #paysRow')")
                if v41:
                    hist = await pg.evaluate(ESTILO, '#stkCard #paysRow')
                    info[f'raya_fina_{n}'] = hist
                    R[f'ok_{n}_raya_fina_entre_las_dos_filas'] = bool(hist) and hist['caja']['arriba']['visible'] and not door['caja']['abajo']['visible']
                    R[f'ok_{n}_sin_raya_abajo_estilo'] = bool(door) and not door['caja']['abajo']['visible'] \
                        and not any(door[k]['abajo']['visible'] and door[k]['content'] not in ('none', 'normal') for k in ('antes', 'despues'))
                else:
                    R[f'ok_{n}_sin_raya_abajo_pixeles'] = bool(r) and not abajo_door[0] and not abajo_caja[0]

                # ---------------- otra fila .doors: Ajustes
                await pg.click('[data-action="settings"]')
                await pg.wait_for_timeout(900)
                A = await pg.evaluate("""()=>{const rows=[...document.querySelectorAll('#view .doors.set-rows .door')];
                    const d=rows[0];if(d)d.scrollIntoView({block:'center',behavior:'instant'});
                    return {set_mode:document.body.classList.contains('set-mode'),n:rows.length,ultima:d?d===d.parentElement.lastElementChild:null,
                      texto:d?d.textContent.replace(/\\s+/g,' ').trim().slice(0,40):''}}""")
                await pg.wait_for_timeout(300)
                aj = await pg.evaluate(ESTILO, '#view .doors.set-rows .door')
                im2 = await foto(pg)
                aj_pix = lineas(im2, aj['rect']['left'], aj['rect']['right'], aj['rect']['bottom'] - 3, aj['rect']['bottom']) if aj else (False, 0, None)
                info[f'ajustes_{n}'] = {'estado': A, 'estilo': aj, 'pix_abajo': aj_pix}
                R[f'ok_control_{n}_ajustes_abierto'] = A['set_mode'] and A['n'] >= 2 and A['ultima'] is False and bool(A['texto'])
                R[f'ok_{n}_ajustes_fila_con_raya_abajo_estilo'] = bool(aj) and aj['caja']['abajo']['visible']
                R[f'ok_{n}_ajustes_fila_con_raya_abajo_pixeles'] = aj_pix[0]
                R[f'ok_control_{n}_sin_errores_de_consola'] = len(errs) == e0
                await ctx.close()
        await b.close()
    srv.shutdown()

    oks = {k: v for k, v in R.items() if k.startswith('ok_')}
    fallan = [k for k, v in oks.items() if v is not True]
    out = dict(R)
    out['errores'] = errs[:10]
    out['info'] = info
    out['app'] = APP_DIR
    out['n_comprobaciones'] = len(oks)
    out['fallan'] = fallan
    out['_resultado'] = 'PASA' if not fallan else f'FALLA: {len(fallan)} de {len(oks)}'
    print(json.dumps(out, ensure_ascii=False, default=str, indent=1))
    assert oks and all(v is True for v in oks.values()), 'logros_raya.py falla: ' + ', '.join(fallan[:60])


if __name__ == '__main__':
    asyncio.run(main())
