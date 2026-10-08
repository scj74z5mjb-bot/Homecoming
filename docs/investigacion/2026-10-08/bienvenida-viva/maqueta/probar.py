#!/usr/bin/env python3
# Pruebas de la página «Bienvenida viva». Playwright con Chromium y, si se puede, WebKit.
#
#   python probar.py [--html RUTA] [--sp CARPETA_DE_TRABAJO] [--capturas CARPETA] [--webkit] [--sin-sabotaje]
#
# Cada prueba tiene que poder fallar: después de la corrida buena, el script rompe la página a propósito de
# varias maneras (CSS que fuerza un desborde, un botón de 30 px, un error de consola, animaciones que no se
# mueven, «reducir movimiento» ignorado, un texto armado mal, «Empezar» empujado fuera de pantalla, etc.) y
# comprueba que la prueba correspondiente falla con el error que busca.
#
# Qué comprueba (en 320, 360 y 390 px, de día y de noche):
#  desborde, botones de 44 x 44 o más, consola sin errores, letra de las cajas punteadas de 12 px o más,
#  el carrito se mueve y queda en su lugar, «reducir movimiento» lo deja quieto en el cuadro final,
#  cada cosa del loop se mueve, el texto «1b · 2a …» se arma al tocar y se copia,
#  y «Empezar» dentro de la pantalla del teléfono chico en cada opción y ancho de la pregunta 1
#  (con la medida hecha aparte, no con lo que dice la página).
import argparse, http.server, json, os, shutil, socketserver, subprocess, sys, threading, time

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, *['..'] * 5))
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
APP_REAL = 'file://' + os.path.join(RAIZ, 'app', 'index.html')   # solo se abre para medir; no se toca
ANCHOS = (320, 360, 390)
ALTOS = {320: 568, 360: 640, 390: 844}

ap = argparse.ArgumentParser()
ap.add_argument('--sp', default=os.environ.get('SP', os.path.join(__import__('tempfile').gettempdir(), 'bv')))
ap.add_argument('--html')
ap.add_argument('--capturas')
ap.add_argument('--webkit', action='store_true')
ap.add_argument('--sin-sabotaje', action='store_true')
ap.add_argument('--solo')
ap.add_argument('--solo-capturas', action='store_true')
args = ap.parse_args()
SP = args.sp
HTML = args.html or os.path.join(SP, 'bv-preguntas', 'index.html')
SAB = os.path.join(SP, 'bv-sabotaje')

from playwright.sync_api import sync_playwright  # noqa: E402


def servir(raiz):
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **k):
            super().__init__(*a, directory=raiz, **k)

        def do_GET(self):
            if self.path.startswith('/favicon.ico'):
                self.send_response(204)
                self.end_headers()
                return
            super().do_GET()

        def log_message(self, *a):
            pass
    srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), H)
    srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


JS_DESBORDE = '''() => { const iw = innerWidth, bad = [];
  document.querySelectorAll('body *').forEach(e => { if (e.closest('.dev') || e.closest('.sr')) return;
    const r = e.getBoundingClientRect(); if (r.width === 0 && r.height === 0) return;
    if (r.right > iw + 0.5 || r.left < -0.5) bad.push(e.tagName + '.' + e.className + ' ' + Math.round(r.left) + '..' + Math.round(r.right)); });
  return { sw: document.documentElement.scrollWidth, bw: document.body.scrollWidth, iw, bad: bad.slice(0, 8) }; }'''

JS_BOTONES = '''() => { const out = [], n = { total: 0 };
  document.querySelectorAll('button,a[href],input,select,textarea,[role=button]').forEach(e => {
    if (e.closest('.dev') || e.id === 'out') return;
    let t = e; if (e.tagName === 'INPUT') { const l = e.closest('label'); if (l) t = l; }
    const r = t.getBoundingClientRect(); if (!(r.width > 0 && r.height > 0)) return; n.total++;
    if (r.width < 43.99 || r.height < 43.99) out.push((e.id || e.className || e.tagName) + ' ' + Math.round(r.width * 10) / 10 + 'x' + Math.round(r.height * 10) / 10); });
  return { bad: out, total: n.total }; }'''

JS_CAJAS = '''() => { const bad = [], n = { total: 0, minfs: 99, dentro: 0, fuera: 0 };
  document.querySelectorAll('.dev .box').forEach(b => { if (!b.offsetWidth) return; n.total++;
    const bl = b.firstElementChild; if (!bl || !bl.classList.contains('bl')) { bad.push(b.dataset.box + ' sin nombre'); return; }
    const s = parseFloat(b.closest('.dev').getAttribute('data-s'));
    const fs = parseFloat(getComputedStyle(bl).fontSize) * s; n.minfs = Math.min(n.minfs, fs);
    if (fs < 11.95) bad.push(b.dataset.box + ' letra ' + fs.toFixed(2) + ' px');
    const br = b.getBoundingClientRect(), lr = bl.getBoundingClientRect(), tol = 1.5;
    if (!b.classList.contains('lo')) { n.dentro++;
      if (lr.left < br.left - tol || lr.right > br.right + tol || lr.top < br.top - tol || lr.bottom > br.bottom + tol) bad.push(b.dataset.box + ': el nombre va adentro y se sale de la caja'); }
    else { n.fuera++;
      if (Math.abs(lr.bottom - br.top) > 3 || lr.left > br.right || lr.right < br.left) bad.push(b.dataset.box + ': el nombre va afuera y no queda pegado a la caja'); } });
  return { bad, total: n.total, minfs: n.minfs, dentro: n.dentro, fuera: n.fuera }; }'''

JS_TAMANOS = '''() => { const out = { bad: [], cars: [] };
  document.querySelectorAll('.dev .scene').forEach(sc => { const car = sc.querySelector('[data-e="car"]'); if (!car) return;
    const sw = sc.getBoundingClientRect().width, cw = car.getBoundingClientRect().width, r = cw / sw; out.cars.push(Math.round(r * 1000) / 1000);
    if (Math.abs(r - 0.2) > 0.03) out.bad.push('carrito ' + (r * 100).toFixed(1) + ' % de la escena');
    ['bird', 'tucan', 'sloth'].forEach(k => { const e = sc.querySelector('[data-e="' + k + '"]'); if (e && e.getBoundingClientRect().width >= cw * 0.5) out.bad.push(k + ' mide ' + (e.getBoundingClientRect().width / cw * 100).toFixed(0) + ' % del carrito'); });
    ['dog', 'bike'].forEach(k => { const e = sc.querySelector('[data-e="' + k + '"]'); if (e && e.getBoundingClientRect().width >= cw) out.bad.push(k + ' es igual o más grande que el carrito'); }); });
  return out; }'''

JS_JERGA = '''() => { const re = /(--[a-z]|#[0-9a-f]{3,8}\\b|\\btoken\\b|\\bcss\\b|opacidad|accent|\\bhex\\b)/i, bad = [], raiz = document.querySelector('.wrap');
  const m = raiz.innerText.match(re); if (m) bad.push('texto: ' + m[0]);
  raiz.querySelectorAll('[title],[aria-label]').forEach(e => { const v = (e.getAttribute('title') || '') + ' ' + (e.getAttribute('aria-label') || ''); const m2 = v.match(re); if (m2) bad.push('atributo: ' + m2[0] + ' en ' + v.slice(0, 60)); });
  return bad; }'''

JS_MARCO = '''() => { const bad = []; document.querySelectorAll('.ph-fit').forEach(f => { const m = f.closest('.ph-bez').getBoundingClientRect(), r = f.getBoundingClientRect();
  if (r.right > m.right - 7.5 || r.left < m.left + 7.5 || r.right > innerWidth - 0.5) bad.push(Math.round(r.left) + '..' + Math.round(r.right) + ' en ' + Math.round(m.left) + '..' + Math.round(m.right)); }); return bad; }'''

# muestrea una propiedad de un elemento en varios instantes (ms) y devuelve la lista
JS_MUESTRA = '''async ([sel, tiempos, prop]) => { const el = document.querySelector(sel); const t0 = performance.now(); const out = [];
  for (const t of tiempos) { const w = t - (performance.now() - t0); if (w > 0) await new Promise(r => setTimeout(r, w));
    const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
    out.push({ t: Math.round(performance.now() - t0), x: Math.round(r.x * 10) / 10, y: Math.round(r.y * 10) / 10, tr: cs.transform, op: cs.opacity }); }
  return out; }'''


ESQUELETO = ('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
             '<style>:root{color-scheme:light;padding:env(safe-area-inset-top,0px) 0 env(safe-area-inset-bottom,0px)}'
             'body{margin:0;font:14px/1.4 system-ui,-apple-system,sans-serif;background:#fafaf7}img{max-width:100%}[hidden]{display:none!important}</style></head><body>')


def envolver(texto):
    """El visor envuelve la página con un esqueleto (charset, viewport con viewport-fit=cover y un reset chico); acá se imita."""
    return ESQUELETO + texto + '</body></html>'


def abrir(p, url, w, tema, rm=False, init=None, css=None, navegador=None, h=900, permisos=True):
    b = navegador
    ctx = b.new_context(viewport={'width': w, 'height': h}, color_scheme=tema, device_scale_factor=1,
                        reduced_motion='reduce' if rm else 'no-preference', locale='es-CR',
                        permissions=['clipboard-read', 'clipboard-write'] if permisos and b.browser_type.name == 'chromium' else [])
    pg = ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console.' + m.type + ': ' + m.text) if m.type in ('error', 'warning') else None)
    pg.on('requestfailed', lambda r: errs.append('requestfailed: ' + r.url[:80]))
    if init:
        pg.add_init_script(init)
    pg.goto(url)
    if css:
        pg.add_style_tag(content=css)
    pg.wait_for_selector('#q8 .opt')
    pg.wait_for_timeout(300)
    return ctx, pg, errs


def ir(pg, sel):
    pg.evaluate('s => document.querySelector(s).scrollIntoView({block:"center"})', sel)
    pg.wait_for_timeout(120)


def repetir(pg, n):
    pg.evaluate('n => document.querySelector(`[data-rep="${n}"]`).click()', n)


# ------------------------------------------------------------------ pruebas
def p_estaticas(pg, errs, w, tema, F):
    d = pg.evaluate(JS_DESBORDE)
    if d['sw'] > d['iw'] or d['bw'] > d['iw'] or d['bad']:
        F['desborde'].append(f'{w}/{tema}: scrollWidth {d["sw"]} contra {d["iw"]}; {d["bad"]}')
    b = pg.evaluate(JS_BOTONES)
    if b['bad'] or b['total'] < 40:
        F['botones'].append(f'{w}/{tema}: {b["total"]} controles; chicos: {b["bad"]}')
    m = pg.evaluate(JS_MARCO)
    if m:
        F['marco'].append(f'{w}/{tema}: el teléfono se sale de su marco: {m[:4]}')
    c = pg.evaluate(JS_CAJAS)
    if c['bad'] or c['total'] < 8 or c['fuera'] < 3 or c['dentro'] < 3:
        F['cajas'].append(f'{w}/{tema}: {c["total"]} cajas ({c["dentro"]} con el nombre adentro, {c["fuera"]} afuera); {c["bad"]}')
    z = pg.evaluate(JS_TAMANOS)
    if z['bad'] or not z['cars']:
        F['tamanos'].append(f'{w}/{tema}: {z["bad"]}; carritos {z["cars"]}')
    F['_info'].append(f'{w}/{tema}: {b["total"]} controles de 44 o más, {c["total"]} cajas punteadas ({c["dentro"]} con el nombre adentro, {c["fuera"]} pegado afuera), letra mínima {c["minfs"]:.2f} px; carrito = {min(z["cars"])*100:.1f}-{max(z["cars"])*100:.1f} % de la escena')


def p_tema(pg, tema, F):
    fondo = lambda: pg.evaluate('getComputedStyle(document.body).backgroundColor')
    pg.evaluate('document.documentElement.setAttribute("data-theme","light")')
    a = fondo()
    pg.evaluate('document.documentElement.setAttribute("data-theme","dark")')
    b = fondo()
    pg.evaluate('document.documentElement.removeAttribute("data-theme")')
    if a != 'rgb(246, 241, 231)' or b != 'rgb(32, 37, 50)':
        F['tema'].append(f'data-theme: claro {a}, oscuro {b}')
    # los teléfonos siguen a la página
    pg.wait_for_timeout(200)
    m = pg.evaluate('document.querySelector("#q2 .dev").getAttribute("data-mode")')
    if m != ('night' if tema == 'dark' else 'day'):
        F['tema'].append(f'el teléfono de la 2 está en {m} con la página en {tema}')


def p_q1(pg, w, tema, F, filas, estricto=True):
    """«Empezar» dentro de la pantalla del teléfono chico, en cada opción y ancho, medido aparte de la página."""
    for ww in ANCHOS:
        pg.click(f'#wseg button[data-w="{ww}"]')
        pg.wait_for_timeout(250)
        H = ALTOS[ww]
        for c in 'abc':
            q = f'#q1 .opt[data-v="{c}"]'
            dev = pg.locator(q + ' .dev').bounding_box()
            btn = pg.locator(q + ' .btn.start').bounding_box()
            s = float(pg.get_attribute(q + ' .dev', 'data-s'))
            abajo = (btn['y'] + btn['height'] - dev['y']) / s
            cabe = abajo <= H + 0.01
            st = pg.locator(q + ' [data-st]')
            dice = st.get_attribute('data-fit') == '1'
            txt = st.inner_text().split('\n')[0]
            filas.append((w, tema, ww, H, c, round(abajo, 1), cabe, dice, txt))
            celda = pg.locator(f'#q1tabla td[data-w="{ww}"][data-o="{c}"]')
            sobre = int(celda.get_attribute('data-over'))
            if abs(sobre - round(abajo - H)) > 1 or (sobre <= 0) != cabe:
                F['q1_consistencia'].append(f'{w}/{tema} tabla de la 1, ancho {ww} opción {c}: dice {sobre} y la medida dice {round(abajo - H)}')
            if dice != cabe:
                F['q1_consistencia'].append(f'{w}/{tema} ancho {ww} opción {c}: la página dice {dice} y la medida dice {cabe} ({abajo:.1f} de {H})')
            if estricto and ww in (360, 390) and not cabe:
                F['q1_empezar'].append(f'{w}/{tema} ancho {ww} opción {c}: «Empezar» termina en {abajo:.1f} px y la pantalla mide {H}')
    pg.click('#wseg button[data-w="390"]')


def muestra(pg, sel, tiempos):
    return pg.evaluate(JS_MUESTRA, [sel, tiempos, ''])


def p_carrito(pg, tema, F, info):
    ir(pg, '#q2')
    # 2a: llega y se parquea
    repetir(pg, 2)
    sc = '#q2 .opt[data-v="a"] '
    m = muestra(pg, sc + '[data-e="car"]', [700, 1300, 2000, 3600, 5200, 5800])
    xs = [r['x'] for r in m]
    info.append('carrito 2a x(ms): ' + ', '.join(f'{r["t"]}→{r["x"]}' for r in m))
    if not (xs[1] > xs[0] + 3 and xs[2] > xs[1] + 3):
        F['carrito_se_mueve'].append(f'2a no avanza con el tiempo: {xs}')
    if abs(xs[5] - xs[4]) > 1:
        F['carrito_se_mueve'].append(f'2a no queda quieto al final: {xs[4]} y {xs[5]}')
    sceneb = pg.locator(sc + '.scene').bounding_box()
    esperado = sceneb['x'] + 0.56 * sceneb['width']
    if abs(xs[5] - esperado) > 2.5:
        F['carrito_lugar'].append(f'2a se parquea en x={xs[5]} y el lugar es {esperado:.1f}')
    # 2b: pasa de largo
    repetir(pg, 2)
    sb = '#q2 .opt[data-v="b"] '
    m = muestra(pg, sb + '[data-e="car"]', [800, 2000, 4000, 7600])
    xs = [r['x'] for r in m]
    info.append('carrito 2b x(ms): ' + ', '.join(f'{r["t"]}→{r["x"]}' for r in m))
    phone = pg.locator(sb + '.ph-fit').bounding_box()
    if not (xs[1] > xs[0] + 3 and xs[2] > xs[1] + 3 and xs[3] > phone['x'] + phone['width']):
        F['carrito_se_mueve'].append(f'2b no cruza la pantalla: {xs}, el teléfono termina en {phone["x"] + phone["width"]:.0f}')
    # 3a: de noche, faros y ventana
    ir(pg, '#q3')
    repetir(pg, 3)
    m = muestra(pg, '#q3 .opt[data-v="a"] [data-e="faros"]', [800, 2200, 3700, 5200])
    ops = [float(r['op']) for r in m]
    info.append('faros 3a opacidad: ' + str(ops))
    if not (ops[0] > 0.9 and ops[3] < 0.1):
        F['faros'].append(f'3a: los faros deberían estar prendidos al llegar y apagados al parquear: {ops}')
    repetir(pg, 3)
    m = muestra(pg, '#q3 .opt[data-v="a"] [data-e="luz"]', [300, 5000])
    if not (float(m[0]['op']) < 0.1 and float(m[1]['op']) > 0.9):
        F['faros'].append(f'3a: la ventana tendría que apagarse al inicio y encenderse al final: {m}')
    # 3b no tiene luces
    repetir(pg, 3)
    m = muestra(pg, '#q3 .opt[data-v="b"] [data-e="faros"]', [800, 2200, 5200])
    if any(float(r['op']) > 0.05 for r in m):
        F['faros'].append(f'3b no debería tener faros: {[r["op"] for r in m]}')


def p_eventos(pg, tema, F, info):
    dia = pg.evaluate('document.querySelector("#q6 .dev").getAttribute("data-mode")') == 'day'
    idx = pg.evaluate('bv.scenes.findIndex(s => s.q === 6 && s.v === "b")')
    idx7 = pg.evaluate('bv.scenes.findIndex(s => s.q === 7)')
    eventos = [(idx, 'bird'), (idx, 'curtain'), (idx, 'dog'), (idx7, 'tucan'), (idx7, 'truck'), (idx7, 'cart'), (idx7, 'sloth'), (idx7, 'pura')]
    eventos.append((idx, 'bike') if dia else (idx, 'luz'))
    for i, k in eventos:
        sel = f'[data-q="{6 if i == idx else 7}"] .scene [data-e="{k}"]'
        sel = '#q6 .opt[data-v="b"] .scene [data-e="%s"]' % k if i == idx else '#q7 .scene [data-e="%s"]' % k
        ir(pg, '#q6 .opt[data-v="b"] .ph' if i == idx else '#q7 .ph')
        pg.wait_for_function('i => bv.scenes[i].started', arg=i)
        pg.wait_for_timeout(250)
        pg.evaluate('([i,k]) => { bv.fire(i, k).catch(() => {}); }', [i, k])
        t = {'bird': [200, 900, 1700], 'curtain': [350, 800, 1300], 'dog': [800, 2500, 4500], 'tucan': [400, 1500, 2600],
             'truck': [800, 2500, 4500], 'cart': [800, 3000, 5500], 'sloth': [900, 3500, 6500], 'pura': [250, 900, 2900], 'bike': [800, 2500, 4500], 'luz': [300, 1000, 2000]}[k]
        m = muestra(pg, sel, t)
        cambia = len({(r['tr'], r['op']) for r in m}) >= 2
        if not cambia:
            F['eventos_se_mueven'].append(f'{k} ({tema}): no cambia con el tiempo: {m}')
        info.append(f'{k}: ' + ' | '.join(f'{r["t"]}ms x={r["x"]} op={r["op"]}' for r in m))
        pg.evaluate('([i]) => bv.scenes[i].reset()', [i])
    # nube: se desplaza sola
    ir(pg, '#q6 .opt[data-v="b"] .ph')
    repetir(pg, 6)
    m = muestra(pg, '#q6 .opt[data-v="b"] .scene [data-e="cloud"]', [500, 3500])
    if abs(m[1]['x'] - m[0]['x']) < 2:
        F['eventos_se_mueven'].append(f'la nube no se mueve: {m}')
    info.append(f'nube x: {m[0]["x"]} → {m[1]["x"]} en 3 s')


def p_q4(pg, F, info):
    ir(pg, '#q4')
    for v in 'ab':
        repetir(pg, 4)
        base = f'#q4 .opt[data-v="{v}"] '
        m = muestra(pg, base + '[data-e="logo"]', [500, 2600, 3800])
        ops = [float(r['op']) for r in m]
        sc = muestra(pg, base + '.scene', [0, 1100, 1500, 3800])
        def esc(tr):
            if tr == 'none':
                return 1.0
            a = float(tr.split('(')[1].split(',')[0])
            return a
        escalas = [esc(r['tr']) for r in sc]
        info.append(f'4{v}: logo opacidad {ops}, escala de la escena {escalas}')
        if not (ops[0] < 0.1 and ops[2] > 0.9):
            F['q4'].append(f'4{v}: el logo debería aparecer al final: {ops}')
        puerta = float(muestra(pg, base + '[data-e="door"]', [0])[0]['op'])
        if puerta < 0.99:
            F['q4'].append(f'4{v}: la puerta abierta debería quedar al final: {puerta}')
        if v == 'a' and max(escalas) > 1.001:
            F['q4'].append(f'4a no debería acercarse: {escalas}')
        if v == 'b' and not (max(escalas) > 1.5):
            F['q4'].append(f'4b debería acercarse a la puerta: {escalas}')


def p_camino(pg, F, info):
    ir(pg, '#q8')
    repetir(pg, 8)
    sel = '#q8 .frame:nth-child(2) [data-e="car"]'
    m = muestra(pg, sel, [500, 1500, 2500])
    xs = [r['x'] for r in m]
    info.append('cuadro del camino, x del carrito: ' + str(xs))
    if not (xs[1] > xs[0] + 3 and xs[2] > xs[1] + 3):
        F['carrito_se_mueve'].append(f'8 camino: el carrito no avanza: {xs}')


def p_quieto(pg, F, info):
    """Con «reducir movimiento»: todo queda en el cuadro final y no se mueve."""
    ir(pg, '#q2')
    repetir(pg, 2)
    sa = '#q2 .opt[data-v="a"] [data-e="car"]'
    m = muestra(pg, sa, [250, 1500, 3500])
    xs = [r['x'] for r in m]
    sceneb = pg.locator('#q2 .opt[data-v="a"] .scene').bounding_box()
    esperado = sceneb['x'] + 0.56 * sceneb['width']
    info.append(f'reducir movimiento, carrito 2a x: {xs} (lugar {esperado:.1f})')
    if max(xs) - min(xs) > 0.6 or abs(xs[0] - esperado) > 2.5 or float(m[0]['op']) < 0.99:
        F['reducir_movimiento'].append(f'2a no queda quieto en el cuadro final: {xs}, opacidad {m[0]["op"]}, lugar {esperado:.1f}')
    # 2b: ya pasó
    sb = '#q2 .opt[data-v="b"] [data-e="car"]'
    mb = muestra(pg, sb, [250, 1500])
    ph = pg.locator('#q2 .opt[data-v="b"] .ph-fit').bounding_box()
    if mb[0]['x'] < ph['x'] + ph['width'] - 1 and float(mb[0]['op']) > 0.01:
        F['reducir_movimiento'].append(f'2b: con el movimiento reducido el carro no debería verse en pantalla: {mb}')
    # nube quieta, mecedora quieta (CSS), nada de eventos
    ir(pg, '#q6')
    repetir(pg, 6)
    n = muestra(pg, '#q6 .opt[data-v="b"] [data-e="cloud"]', [300, 2500])
    if abs(n[1]['x'] - n[0]['x']) > 0.6:
        F['reducir_movimiento'].append(f'la nube se mueve con el movimiento reducido: {n}')
    chair = pg.evaluate('getComputedStyle(document.querySelector("#q6 .hp-chair img")).animationName')
    if chair != 'none':
        F['reducir_movimiento'].append(f'la mecedora sigue animada: {chair}')
    pg.wait_for_timeout(2500)
    noche = pg.evaluate('document.querySelector("#q6 .dev").getAttribute("data-mode")') == 'night'
    vivos = pg.evaluate('Array.from(document.querySelectorAll("#q6 .opt[data-v=b] .scene [data-e]")).filter(e => !["tick", "street", "car", "cloud"].includes(e.dataset.e) && parseFloat(getComputedStyle(e).opacity) > 0.01).map(e => e.dataset.e)')
    if noche:
        vivos = [v for v in vivos if v != 'luz']   # de noche la ventana ya está encendida: es el cuadro final
    if vivos:
        F['reducir_movimiento'].append(f'quedaron cosas visibles del loop con el movimiento reducido: {vivos}')
    p_cuadros_finales(pg, F, info, 'reducir movimiento (sistema)')


def op(pg, sel):
    return float(pg.evaluate('s => getComputedStyle(document.querySelector(s)).opacity', sel))


def p_cuadros_finales(pg, F, info, quien):
    """Cuadro final de cada opción cuando todo está quieto: 3a con la ventana encendida, 4a con la puerta abierta y el logo, 4b acercada y con el logo."""
    ir(pg, '#q3')
    pg.wait_for_timeout(900)
    va, vb = op(pg, '#q3 .opt[data-v="a"] [data-e="luz"]'), op(pg, '#q3 .opt[data-v="b"] [data-e="luz"]')
    if va < 0.99 or vb > 0.01:
        F['reducir_movimiento'].append(f'{quien}: 3a debería tener la ventana encendida ({va}) y 3b no ({vb})')
    ir(pg, '#q4')
    pg.wait_for_timeout(900)
    for v in 'ab':
        base = f'#q4 .opt[data-v="{v}"] '
        logo, puerta = op(pg, base + '[data-e="logo"]'), op(pg, base + '[data-e="door"]')
        tr = pg.evaluate('s => getComputedStyle(document.querySelector(s)).transform', base + '.scene')
        esc = 1.0 if tr == 'none' else float(tr.split('(')[1].split(',')[0])
        if logo < 0.99 or puerta < 0.99:
            F['reducir_movimiento'].append(f'{quien}: 4{v} sin el logo ({logo}) o sin la puerta abierta ({puerta})')
        if (v == 'a' and esc > 1.001) or (v == 'b' and esc < 1.5):
            F['reducir_movimiento'].append(f'{quien}: 4{v} con escala {esc} (4a sin acercamiento, 4b acercada a la puerta)')
        info.append(f'{quien}: 4{v} logo {logo}, puerta {puerta}, escala {esc}')
    info.append(f'{quien}: 3a ventana {va}, 3b ventana {vb}')


def p_quieto_chk(pg, F, info):
    """«Ver quieto» de la página (sin cambiar el ajuste del sistema): mismos cuadros finales, y al apagarlo todo vuelve a moverse."""
    pg.evaluate('document.getElementById("rmchk").click()')
    pg.wait_for_timeout(300)
    p_cuadros_finales(pg, F, info, '«Ver quieto»')
    ir(pg, '#q2')
    repetir(pg, 2)
    xs = [r['x'] for r in muestra(pg, '#q2 .opt[data-v="a"] [data-e="car"]', [250, 1500])]
    if max(xs) - min(xs) > 0.6:
        F['reducir_movimiento'].append(f'«Ver quieto»: el carrito se mueve: {xs}')
    pg.evaluate('document.getElementById("rmchk").click()')
    pg.wait_for_timeout(300)
    repetir(pg, 2)
    xs = [r['x'] for r in muestra(pg, '#q2 .opt[data-v="a"] [data-e="car"]', [700, 1500])]
    if not xs[1] > xs[0] + 3:
        F['reducir_movimiento'].append(f'al apagar «Ver quieto» el carrito no vuelve a moverse: {xs}')


def p_textos(pg, F, info):
    t = pg.evaluate('''() => { const q = n => document.querySelector('#q' + n); const g = (n, s) => { const e = q(n).querySelector(s); return e ? e.innerText.trim() : ''; };
      return { q1nota: g(1, '#q1nota'), q3top: g(3, '.alerta'), q4extra: g(4, '.rec2'), q5b: g(5, '.opt[data-v="b"] .line'), q5rec: g(5, '.rec'),
        q5sky: !!q(5).querySelector('.opt[data-v="b"] [data-box="cielo \u00b7 lo pinta ChatGPT"]'), q5skyA: !!q(5).querySelector('.opt[data-v="a"] [data-e="sky"]'),
        q6a: g(6, '.opt[data-v="a"] .line'), q6note: g(6, '.note'), fast: g(6, '[data-fast]'), fastp: q(6).querySelector('[data-fast]').getAttribute('aria-pressed'), fast7: !!q(7).querySelector('[data-fast]') }; }''')
    # lo que se pasa a 320, medido aparte de la página
    pg.click('#wseg button[data-w="320"]')
    pg.wait_for_timeout(250)
    dev = pg.locator('#q1 .opt[data-v="a"] .dev').bounding_box()
    btn = pg.locator('#q1 .opt[data-v="a"] .btn.start').bounding_box()
    s = float(pg.get_attribute('#q1 .opt[data-v="a"] .dev', 'data-s'))
    sobre = round((btn['y'] + btn['height'] - dev['y']) / s - ALTOS[320])
    pg.click('#wseg button[data-w="390"]')
    esp1 = f'Las tres caben igual: solo cambia qué tan grande se ve la casa. Los {sobre} px que se pasan a 320 ya pasan hoy.'
    pedidos = [
        ('1', t['q1nota'] == esp1, f'{t["q1nota"]!r} y se esperaba {esp1!r}'),
        ('3', 'Ojo: la casa de noche aprobada es el mismo archivo que la de día, así que acá de noche la casa se ve de día. Se lo pregunto aparte' in t['q3top'], t['q3top']),
        ('4', '4b es lo que dice el encargo (la escena se acerca a la puerta). La 4a se recomienda por menos movimiento' in t['q4extra'], t['q4extra']),
        ('5b', 'Cielo pintado por ChatGPT dentro de la escena (acá se ve con un color plano solo para mostrar el lugar)' in t['q5b'], t['q5b']),
        ('5 recomendación', t['q5rec'] == 'Recomendada: que lo pinte ChatGPT. Ojo: los prompts piden fondo transparente; pintarlo sería una excepción.', t['q5rec']),
        ('5 etiqueta del cielo', t['q5sky'] and not t['q5skyA'], f'cielo en 5b {t["q5sky"]}, en 5a {t["q5skyA"]}'),
        ('6 corto', 'propuesta' in t['q6a'] and 'propuesta' in t['q6note'] and '8 a 16' in t['q6note'] and '30 a 60' in t['q6note'], t['q6a'] + ' | ' + t['q6note'][:160]),
        ('6 botón', t['fast'] == 'Ver más rápido (×4)' and t['fastp'] == 'false' and t['fast7'], f'{t["fast"]!r}, pressed {t["fastp"]}, en la 7 {t["fast7"]}'),
    ]
    for nombre, ok, det in pedidos:
        if not ok:
            F['textos'].append(f'pregunta {nombre}: {det}')
    jerga = pg.evaluate(JS_JERGA)
    if jerga:
        F['jerga'].append(str(jerga))
    info.append(f'textos pedidos de la 1, 3, 4, 5 y 6 en su lugar; sin jerga en la página; «{t["q1nota"]}»')


def p_programador(pg, F, info):
    """Los tiempos del informe, simulados una hora de loop por modo (sin esperar): chicas 8-16 s, grandes 30-60 s, 6 s de calma, sin repetir ni dos grandes seguidas."""
    r = pg.evaluate('''() => { const todas = ['bird','tucan','curtain','luz','pura','bike','dog','truck','cart','sloth']; const out = { bad: [], vistos: {}, n: {} };
      for (const modo of ['day', 'night']) {
        const s = new bv.Sched({ things: () => todas, avail: k => modo === 'day' ? k !== 'luz' : k !== 'bike' });
        const evs = []; for (let i = 0; i < 1500; i++) { const ev = s.next(); if (!ev) { out.bad.push('nada ' + modo); break; } evs.push(ev); s.done(ev); }
        let ps = null, pb = null; const si = [], bi = [];
        evs.forEach((e, i) => { out.vistos[e.k] = (out.vistos[e.k] || 0) + 1;
          if (i > 0) { const p = evs[i - 1]; if (e.k === p.k) out.bad.push('repite ' + e.k); if (e.big && p.big) out.bad.push('dos grandes ' + p.k + ' ' + e.k);
            if (e.start - (p.start + p.dur) < 5999) out.bad.push('calma de ' + Math.round(e.start - (p.start + p.dur)) + ' ms'); }
          if (e.big) { if (pb !== null) { const g = e.start - pb; if (g < 29999 || g > 75000) out.bad.push('grandes a ' + Math.round(g) + ' ms'); bi.push(g); } pb = e.start; if (e.dur < 4000 || e.dur > 6000) out.bad.push('duración grande ' + e.k + ' ' + e.dur); }
          else { if (ps !== null) { const g = e.start - ps; if (g < 7999 || g > 30000) out.bad.push('chicas a ' + Math.round(g) + ' ms'); si.push(g); } ps = e.start; if (e.dur < 1000 || e.dur > 4000) out.bad.push('duración chica ' + e.k + ' ' + e.dur); }
          if (e.k === 'bike' && modo === 'night') out.bad.push('bici de noche'); if (e.k === 'luz' && modo === 'day') out.bad.push('luz de día'); });
        const avg = a => a.reduce((x, y) => x + y, 0) / a.length;
        out.n[modo] = { chicas: Math.round(avg(si) / 100) / 10, grandes: Math.round(avg(bi) / 100) / 10, eventos: evs.length }; }
      return out; }''')
    d, n = r['n']['day'], r['n']['night']
    medias = (11 <= d['chicas'] <= 18 and 40 <= d['grandes'] <= 56 and 11 <= n['chicas'] <= 18 and 40 <= n['grandes'] <= 56)   # 8-16 s da una media cerca de 12 más las esperas; 30-60 s, cerca de 45
    if r['bad'] or len(r['vistos']) < 10 or not medias:
        F['programador'].append(f'reglas del loop: {r["bad"][:5]}; cosas distintas: {sorted(r["vistos"])}; medias {r["n"]}')
    info.append(f'programador (3000 eventos simulados): chicas cada {d["chicas"]}/{n["chicas"]} s, grandes cada {d["grandes"]}/{n["grandes"]} s (día/noche); sin repetir, sin dos grandes seguidas, 6 s de calma, {len(r["vistos"])} cosas distintas')


def p_rapido(pg, F, info):
    """«Ver más rápido (×4)»: apagado al abrir; prendido, el yigüirro (3,1 s) termina en menos de 1,5 s."""
    ir(pg, '#q6 .opt[data-v="b"] .ph')
    off = pg.get_attribute('#q6 [data-fast]', 'aria-pressed')
    v0 = pg.evaluate('bv.scenes.filter(s => s.q === 6).map(s => s.speed)')
    if off != 'false' or any(x != 1 for x in v0):
        F['rapido'].append(f'al abrir debería estar apagado: {off}, velocidades {v0}')
    idx = pg.evaluate('bv.scenes.findIndex(s => s.q === 6 && s.v === "b")')
    pg.wait_for_function('i => bv.scenes[i].started', arg=idx)
    pg.wait_for_timeout(200)
    medir = '''async (sel) => { const el = document.querySelector(sel); const t0 = performance.now(); let alto = false;
      while (performance.now() - t0 < 6000) { const o = parseFloat(getComputedStyle(el).opacity); if (o > 0.5) alto = true; if (alto && o < 0.05) return performance.now() - t0; await new Promise(r => setTimeout(r, 30)); } return null; }'''
    sel = '#q6 .opt[data-v="b"] [data-e="bird"]'
    pg.evaluate('([i]) => bv.scenes[i].reset()', [idx])
    pg.evaluate('([i]) => { bv.fire(i, "bird").catch(() => {}); }', [idx])
    normal = pg.evaluate(medir, sel)
    pg.evaluate('([i]) => bv.scenes[i].reset()', [idx])
    pg.click('#q6 [data-fast]')
    pg.wait_for_timeout(200)
    on = pg.get_attribute('#q6 [data-fast]', 'aria-pressed')
    v1 = pg.evaluate('bv.scenes.filter(s => s.q === 6).map(s => s.speed)')
    ir(pg, '#q6 .opt[data-v="b"] .ph')   # el botón queda arriba de la tarjeta: se vuelve a ver el teléfono para que no quede en pausa
    pg.wait_for_function('i => !bv.scenes[i].paused', arg=idx)
    pg.evaluate('([i]) => bv.scenes[i].reset()', [idx])
    pg.evaluate('([i]) => { bv.fire(i, "bird").catch(() => {}); }', [idx])
    rapido = pg.evaluate(medir, sel)
    if on != 'true' or any(x != 4 for x in v1):
        F['rapido'].append(f'prendido debería dar velocidad 4: {on}, {v1}')
    if normal is None or rapido is None or not (normal > 2300 and rapido < 1500):
        F['rapido'].append(f'el yigüirro tardó {normal} ms a velocidad normal y {rapido} ms a ×4 (esperado: más de 2300 y menos de 1500)')
    pg.click('#q6 [data-fast]')
    pg.wait_for_timeout(200)
    v2 = pg.evaluate('bv.scenes.filter(s => s.q === 6).map(s => s.speed)')
    if any(x != 1 for x in v2) or pg.get_attribute('#q6 [data-fast]', 'aria-pressed') != 'false':
        F['rapido'].append(f'al apagarlo debería volver a 1: {v2}')
    info.append(f'«Ver más rápido (×4)»: apagado al abrir; el yigüirro tarda {normal:.0f} ms normal y {rapido:.0f} ms a ×4')


def p_respuestas(pg, F, info):
    pg.evaluate('document.getElementById("clear").click()')
    base = pg.input_value('#out')
    if not base.startswith('1? · 2? · 3? · 4? · 5? · 6? · 7? · 8?'):
        F['respuestas'].append(f'texto vacío raro: {base!r}')
    recom = {1: 'b', 2: 'a', 3: 'a', 4: 'a', 5: 'b', 6: 'b', 8: 'a'}
    for q, v in recom.items():
        pg.evaluate('([q,v]) => document.querySelector(`.pick[data-q="${q}"][data-v="${v}"]`).click()', [q, v])
    t = pg.input_value('#out')
    if t.split('\n')[0] != '1b · 2a · 3a · 4a · 5b · 6b · 7? · 8a':
        F['respuestas'].append(f'texto con 7 sin tocar: {t!r}')
    pg.evaluate('document.getElementById("q7ok").click()')
    t = pg.input_value('#out')
    if t.split('\n')[0] != '1b · 2a · 3a · 4a · 5b · 6b · 7abcdef · 8a' or 'Yigüirro' not in t:
        F['respuestas'].append(f'texto con las seis de adentro: {t!r}')
    # un interruptor de afuera, por el teclado/clic real
    pg.evaluate('document.querySelector(\'.sw input[data-k="truck"]\').click()')
    t2 = pg.input_value('#out').split('\n')[0]
    if t2 != '1b · 2a · 3a · 4a · 5b · 6b · 7abcdefg · 8a':
        F['respuestas'].append(f'interruptor del camión del gas: {t2!r}')
    pg.evaluate('document.querySelector(\'.sw input[data-k="truck"]\').click()')
    # cambiar de opinión
    pg.evaluate('document.querySelector(\'.pick[data-q="1"][data-v="c"]\').click()')
    if not pg.input_value('#out').startswith('1c · '):
        F['respuestas'].append('cambiar la 1 a «c» no cambió el texto')
    pg.evaluate('document.querySelector(\'.pick[data-q="1"][data-v="b"]\').click()')
    # tocar el teléfono también elige
    pg.evaluate('document.querySelector(\'#q5 .opt[data-v="a"] .ph\').click()')
    if '5a' not in pg.input_value('#out'):
        F['respuestas'].append('tocar el teléfono de 5a no eligió 5a')
    pg.evaluate('document.querySelector(\'.pick[data-q="5"][data-v="b"]\').click()')
    cuenta = pg.inner_text('#count')
    if cuenta != 'Elegidas: 8 de 8':
        F['respuestas'].append(f'contador: {cuenta}')
    # copiar
    esperado = pg.input_value('#out')
    pg.click('#copy')
    pg.wait_for_timeout(300)
    try:
        if pg.context.browser.browser_type.name == 'chromium':
            leido = pg.evaluate('navigator.clipboard.readText()')
            if leido != esperado:
                F['copiar'].append(f'el portapapeles tiene {leido!r} y se esperaba {esperado!r}')
        msg = pg.inner_text('#msg')
        if 'Copiado' not in msg and pg.context.browser.browser_type.name == 'chromium':
            F['copiar'].append(f'mensaje: {msg!r}')
    except Exception as e:  # noqa: BLE001
        F['copiar'].append(f'no se pudo leer el portapapeles: {e}')
    info.append('texto copiado: ' + esperado.split('\n')[0])
    # recargar no pierde lo elegido
    pg.reload()
    pg.wait_for_selector('#q8 .opt')
    pg.wait_for_timeout(300)
    despues = pg.input_value('#out')
    if despues != esperado:
        F['persistencia'].append(f'al recargar el texto pasó de {esperado!r} a {despues!r}')
    info.append('recargar conserva las respuestas')


def p_copiar_falla(p, url, F, info, navegador):
    """Si el portapapeles rechaza, el texto queda seleccionado."""
    init = 'Object.defineProperty(navigator, "clipboard", {value: {writeText: () => Promise.reject(new Error("no"))}, configurable: true});'
    ctx, pg, errs = abrir(p, url, 390, 'light', init=init, navegador=navegador, permisos=False)
    pg.evaluate('document.querySelector(\'.pick[data-q="2"][data-v="a"]\').click()')
    pg.click('#copy')
    pg.wait_for_timeout(300)
    sel = pg.evaluate('(() => { const o = document.getElementById("out"); return o.value.substring(o.selectionStart, o.selectionEnd); })()')
    val = pg.input_value('#out')
    msg = pg.inner_text('#msg')
    if sel != val or 'No se pudo copiar' not in msg:
        F['copiar_respaldo'].append(f'seleccionado {sel!r}, texto {val!r}, mensaje {msg!r}')
    info.append('si el portapapeles falla: el texto queda seleccionado y el mensaje lo dice')
    ctx.close()


def correr(p, url, navegador, F, filas, info, completo=True):
    for tema in ('light', 'dark'):
        for w in ANCHOS:
            ctx, pg, errs = abrir(p, url, w, tema, navegador=navegador)
            p_estaticas(pg, errs, w, tema, F)
            if (w == 390 and tema == 'light') or (w == 320 and tema == 'dark') or (w == 360):
                p_q1(pg, w, tema, F, filas)
            if w == 390 and tema == 'light':
                p_tema(pg, tema, F)
            if (w, tema) in ((390, 'light'), (320, 'dark')) and completo:
                p_carrito(pg, tema, F, info)
                p_eventos(pg, tema, F, info)
                p_q4(pg, F, info)
                p_camino(pg, F, info)
                p_textos(pg, F, info)
                p_programador(pg, F, info)
                p_rapido(pg, F, info)
                p_quieto_chk(pg, F, info)
                p_respuestas(pg, F, info)
            if errs:
                F['consola'].append(f'{w}/{tema}: {errs[:4]}')
            ctx.close()
    # reducir movimiento
    for w, tema in ((390, 'light'), (320, 'dark')):
        ctx, pg, errs = abrir(p, url, w, tema, rm=True, navegador=navegador)
        p_quieto(pg, F, info)
        if errs:
            F['consola'].append(f'reducir movimiento {w}/{tema}: {errs[:4]}')
        ctx.close()
    if completo:
        p_copiar_falla(p, url, F, info, navegador)


def nuevo():
    return {k: [] for k in ('desborde', 'botones', 'cajas', 'tema', 'q1_consistencia', 'q1_empezar', 'carrito_se_mueve', 'carrito_lugar',
                            'faros', 'eventos_se_mueven', 'programador', 'q4', 'reducir_movimiento', 'respuestas', 'copiar', 'copiar_respaldo',
                            'consola', 'fidelidad', 'marco', 'persistencia', 'tamanos', 'textos', 'jerga', 'rapido', '_info')}


def fidelidad(p, url, navegador, F, info):
    """La bienvenida de la maqueta (opción 1a, «como hoy») tiene que medir lo mismo que la de la app real."""
    claves = [('art', '.onb-art'), ('eb', '.onb .eyebrow'), ('h1', '.onb h1'), ('lead', '.onb .lead'), ('promesa', '.onb-promise'),
              ('empezar', '[data-action=onb-next]'), ('demo', '[data-action=onb-demo]')]
    for w in ANCHOS:
        H = ALTOS[w]
        c = navegador.new_context(viewport={'width': w, 'height': H}, locale='es-CR')
        pg = c.new_page()
        pg.goto(APP_REAL)
        pg.wait_for_selector('[data-action=onb-next]')
        pg.wait_for_timeout(500)
        real = pg.evaluate('''(ks) => { const o = {}; ks.forEach(([n, s]) => { const e = document.querySelector(s); const r = e.getBoundingClientRect(); o[n] = [r.y, r.height]; }); return o; }''', claves)
        c.close()
        ctx, pg2, _ = abrir(p, url, 390, 'light', navegador=navegador)
        pg2.click(f'#wseg button[data-w="{w}"]')
        pg2.wait_for_timeout(250)
        s = float(pg2.get_attribute('#q1 .opt[data-v="a"] .dev', 'data-s'))
        mock = pg2.evaluate('''([ks, s]) => { const dev = document.querySelector('#q1 .opt[data-v="a"] .dev'); const d = dev.getBoundingClientRect(); const m = {};
          const map = { art: '.onb-art', eb: '.onb .eyebrow', h1: '.onb h1', lead: '.onb .lead', promesa: '.onb-promise', empezar: '.btn.start', demo: '.onb-2nd' };
          ks.forEach(([n]) => { const r = dev.querySelector(map[n]).getBoundingClientRect(); m[n] = [(r.y - d.y) / s, r.height / s]; }); return m; }''', [claves, s])
        ctx.close()
        for n, _ in claves:
            dy, dh = abs(real[n][0] - mock[n][0]), abs(real[n][1] - mock[n][1])
            if dy > 1.5 or dh > 1.5:
                F['fidelidad'].append(f'{w}: {n} real y={real[n][0]:.1f} alto={real[n][1]:.1f}; maqueta y={mock[n][0]:.1f} alto={mock[n][1]:.1f}')
        info.append(f'fidelidad {w}: «Empezar» en la app real termina en {real["empezar"][0] + real["empezar"][1]:.1f}, en la maqueta en {mock["empezar"][0] + mock["empezar"][1]:.1f}; pantalla {H}')


SABOTAJES = [
    ('desborde', 'CSS que fuerza un desborde horizontal', {'css': '.top-lead{white-space:nowrap}'}, ['desborde']),
    ('marco_roto', 'el teléfono más ancho que su marco', {'html': ('-16;', '-0;')}, ['marco']),
    ('boton_chico', 'un botón de 30 px', {'css': '.pick{min-height:30px!important;height:30px!important}'}, ['botones']),
    ('error_consola', 'un error que salta a los 100 ms', {'init': 'setTimeout(function(){throw new Error("sabotaje")},100)'}, ['consola']),
    ('letra_chica', 'letra de 7 px en las cajas punteadas', {'css': '.dev .box{font-size:7px!important}'}, ['cajas']),
    ('animaciones_muertas', 'animate() que no hace nada', {'init': 'Element.prototype.animate=function(){return {finished:new Promise(function(r){setTimeout(r,30)}),cancel:function(){},pause:function(){},play:function(){},finish:function(){},playState:"finished"}}'},
     ['carrito_se_mueve', 'eventos_se_mueven', 'q4', 'faros']),
    ('ignora_reducir', 'la página ignora «reducir movimiento»', {'html': ('window.matchMedia(\'(prefers-reduced-motion: reduce)\')', 'window.matchMedia(\'(prefers-reduced-motion: no-preference)\')')},
     ['reducir_movimiento']),
    ('texto_mal', 'el texto se arma con otro separador', {'html': ("var s=parts.join(' \\u00b7 ');", "var s=parts.join(' / ');")}, ['respuestas']),
    ('empezar_afuera', 'la escena empuja «Empezar» 200 px', {'css': '.dev .onb-art{margin-bottom:200px!important}'}, ['q1_empezar']),
    ('veredicto_falso', 'la página dice siempre «a la vista»', {'html': ('fit=b<=H;', 'fit=true;')}, ['q1_consistencia']),
    ('carrito_fuera_de_lugar', 'el carrito se parquea en otro lado', {'html': ('car:\'left:56%;', 'car:\'left:30%;')}, ['carrito_lugar']),
    ('sin_guardar', 'las respuestas no se guardan', {'html': ('localStorage.setItem(STORE,', '0&&localStorage.setItem(STORE,')}, ['persistencia']),
    ('copiar_mal', 'se copia un texto distinto del que se ve', {'html': ('navigator.clipboard.writeText(t)', "navigator.clipboard.writeText(t+'x')")}, ['copiar']),
    ('fondo_ignorado', 'el fondo no sigue al tema', {'css': 'body{background:#fff!important}'}, ['tema']),
    ('fidelidad_rota', 'la bienvenida de la maqueta no se parece a la real', {'html': ('.dev .btn{width:100%}', '.dev .btn{width:100%}.dev .lead{font-size:1.2rem!important}')}, ['fidelidad']),
    ('tabla_mal', 'la tabla de la pregunta 1 mide mal', {'html': ('res[w][c]=Math.round(b*10)/10;', 'res[w][c]=Math.round(b*10)/10+50;')}, ['q1_consistencia']),
    ('programador_malo', 'el programador puede repetir la misma cosa', {'html': ('k!==self.prev', 'true')}, ['programador']),
    ('tiempos_malos', 'las cosas chicas pasan cada 1-2 s en vez de cada 8-16 s', {'html': ('rnd(8000,16000)', 'rnd(1000,2000)')}, ['programador']),
    ('caja_inflada', 'las cajas vuelven al tamaño mínimo de antes', {'css': '.dev .box{min-width:calc(66px*var(--inv,1))!important;min-height:calc(35px*var(--inv,1))!important}'}, ['tamanos']),
    ('nombre_lejos', 'el nombre de afuera se separa de su caja', {'css': '.dev .box.lo > .bl{bottom:auto!important;top:180%!important}'}, ['cajas']),
    ('rm_ventana', 'con el movimiento reducido 3a no enciende la ventana', {'html': ("F(this.e('luz'),{opacity:1});this.lit=true;", 'this.lit=true;')}, ['reducir_movimiento']),
    ('rm_logo', 'con el movimiento reducido 4a y 4b no muestran el logo', {'html': ("F(this.root.closest('.zoomclip').querySelector('.logo-ov'),{opacity:1});", '')}, ['reducir_movimiento']),
    ('rm_sin_acercar', 'con el movimiento reducido 4b no queda acercada', {'html': ("var z=cfg.q4==='b'?'scale(2.6)':'none';", "var z='none';")}, ['reducir_movimiento']),
    ('texto_q1', 'el texto de la pregunta 1 dice otra cosa', {'html': ('Las tres caben igual', 'Las tres cambian')}, ['textos']),
    ('texto_q4', 'falta la línea de la pregunta 4', {'html': ('4b es lo que dice el encargo', '4a es lo que dice el encargo')}, ['textos']),
    ('texto_q5', 'la 5 recomienda otra cosa', {'html': ('Recomendada: que lo pinte ChatGPT.', 'Recomiendo la 5b: asi no se abre la duda.')}, ['textos']),
    ('jerga', 'se cuela un nombre de código en un texto', {'html': ('El acercamiento usa la casa aprobada real.', 'El acercamiento usa la casa aprobada real (--accent-soft).')}, ['jerga']),
    ('rapido_roto', 'el botón ×4 no acelera nada', {'html': ('o.duration=o.duration/this.speed', 'o.duration=o.duration')}, ['rapido']),
    ('sin_respaldo_de_copia', 'si falla el portapapeles no se selecciona el texto', {'html': ('function manual(){out.focus();out.select();try{out.setSelectionRange(0,t.length);}catch(e){}', 'function manual(){')}, ['copiar_respaldo']),
]


def sabotear(p, srv, navegador, solo=None):
    os.makedirs(SAB, exist_ok=True)
    original = open(HTML, encoding='utf-8').read()
    resultados = []
    for nombre, desc, mod, esperadas in SABOTAJES:
        if solo and nombre != solo:
            continue
        txt = original
        if 'html' in mod:
            a, b = mod['html']
            assert txt.count(a) >= 1, f'el sabotaje {nombre} no encuentra su texto: {a!r}'
            txt = txt.replace(a, b)
        ruta = os.path.join(SAB, nombre + '.html')
        open(ruta, 'w', encoding='utf-8').write(envolver(txt))
        url = f'http://127.0.0.1:{srv.server_address[1]}/bv-sabotaje/{nombre}.html'
        F, filas, info = nuevo(), [], []
        # corrida completa en un solo ancho/tema por sabotaje, lo justo para activar la prueba que tiene que fallar
        tema = 'light'
        w = 320 if nombre in ('desborde', 'boton_chico', 'letra_chica', 'veredicto_falso', 'nombre_lejos') else 390
        ctx, pg, errs = abrir(p, url, w, tema, rm=(nombre in ('ignora_reducir', 'rm_ventana', 'rm_logo', 'rm_sin_acercar')), init=mod.get('init'), css=mod.get('css'), navegador=navegador)
        try:
            if nombre in ('desborde', 'boton_chico', 'letra_chica', 'marco_roto', 'caja_inflada', 'nombre_lejos'):
                p_estaticas(pg, errs, w, tema, F)
            elif nombre == 'error_consola':
                pg.wait_for_timeout(500)
            elif nombre in ('empezar_afuera', 'veredicto_falso', 'tabla_mal'):
                p_q1(pg, w, tema, F, filas)
            elif nombre in ('animaciones_muertas', 'carrito_fuera_de_lugar'):
                p_carrito(pg, tema, F, info)
                p_eventos(pg, tema, F, info)
                p_q4(pg, F, info)
            elif nombre in ('ignora_reducir', 'rm_ventana', 'rm_logo', 'rm_sin_acercar'):
                p_quieto(pg, F, info)
            elif nombre in ('texto_q1', 'texto_q4', 'texto_q5', 'jerga'):
                p_textos(pg, F, info)
            elif nombre == 'rapido_roto':
                p_rapido(pg, F, info)
            elif nombre in ('texto_mal', 'sin_guardar', 'copiar_mal'):
                p_respuestas(pg, F, info)
            elif nombre == 'fondo_ignorado':
                p_tema(pg, tema, F)
            elif nombre == 'fidelidad_rota':
                fidelidad(p, url, navegador, F, info)
            elif nombre in ('programador_malo', 'tiempos_malos'):
                p_programador(pg, F, info)
            elif nombre == 'sin_respaldo_de_copia':
                ctx.close()
                p_copiar_falla(p, url, F, info, navegador)
                ctx = None
            if errs:
                F['consola'].append(f'{errs[:3]}')
        except Exception as e:  # noqa: BLE001
            F['consola'].append('excepción de la prueba: ' + str(e)[:200])
        if ctx:
            ctx.close()
        fallaron = [k for k, v in F.items() if v and not k.startswith('_')]
        ok = all(k in fallaron for k in esperadas)
        resultados.append((nombre, desc, esperadas, fallaron, ok, {k: F[k][:1] for k in esperadas if F[k]}))
    return resultados


def capturas(p, url, navegador, destino):
    os.makedirs(destino, exist_ok=True)
    n = 0
    for w in (320, 390):
        for tema in ('light', 'dark'):
            ctx, pg, errs = abrir(p, url, w, tema, navegador=navegador, h=1000)
            pg.evaluate('document.getElementById("clear").click()')
            for q in range(1, 9):
                ir(pg, f'#q{q}')
                if q == 1:
                    pg.wait_for_timeout(300)
                else:
                    repetir(pg, q)
                    # un cuadro donde se vea lo que pasa: la llegada ya terminada y, en 6 y 7, un evento a la vista
                    if q == 2:
                        pg.wait_for_timeout(3000)
                    elif q == 8:
                        pg.wait_for_timeout(2600)
                    elif q in (6, 7):
                        pg.evaluate('(q) => { bv.scenes.filter(s => s.q === q).forEach(s => { s.fire(q === 7 ? "dog" : "bird").catch(() => {}); }); }', q)
                        pg.wait_for_timeout(3300)
                    elif q == 4:
                        pg.wait_for_timeout(3400)
                    else:
                        pg.wait_for_timeout(5200)
                pg.locator(f'#q{q}').screenshot(path=os.path.join(destino, f'q{q}-{w}-{"dia" if tema == "light" else "noche"}.png'))
                n += 1
            ir(pg, '#q3')
            repetir(pg, 3)
            pg.wait_for_timeout(2100)
            pg.locator('#q3').screenshot(path=os.path.join(destino, f'q3-llegando-{w}-{"dia" if tema == "light" else "noche"}.png'))
            pg.evaluate('window.scrollTo(0,0)')
            pg.wait_for_timeout(200)
            pg.locator('.top').screenshot(path=os.path.join(destino, f'arriba-{w}-{"dia" if tema == "light" else "noche"}.png'))
            pg.evaluate('document.querySelector(\'.pick[data-q="1"][data-v="b"]\').click();document.querySelector(\'.pick[data-q="2"][data-v="a"]\').click();document.getElementById("q7ok").click()')
            ir(pg, '#sum')
            pg.locator('#sum').screenshot(path=os.path.join(destino, f'resumen-{w}-{"dia" if tema == "light" else "noche"}.png'))
            pg.evaluate('document.getElementById("rmchk").click()')
            for q in (3, 4):
                ir(pg, f'#q{q}')
                pg.wait_for_timeout(900)
                pg.locator(f'#q{q}').screenshot(path=os.path.join(destino, f'q{q}-quieto-{w}-{"dia" if tema == "light" else "noche"}.png'))
            ctx.close()
    return n


def main():
    # arma la página si hace falta
    if not os.path.exists(HTML):
        copia = os.path.join(SP, 'bv-app.sinwebp.html')
        subprocess.check_call([sys.executable, os.path.join(AQUI, 'build.py'), HTML] + (['--app', copia] if os.path.exists(copia) else []))
    srv = servir(SP)
    os.makedirs(os.path.join(SP, 'bv-prueba'), exist_ok=True)
    original_html = open(HTML, encoding='utf-8').read()
    open(os.path.join(SP, 'bv-prueba', 'index.html'), 'w', encoding='utf-8').write(envolver(original_html))
    url = f'http://127.0.0.1:{srv.server_address[1]}/bv-prueba/index.html'
    # el servidor de sabotajes sirve la misma raíz (SAB debe vivir dentro de SP)
    salida = {'chromium': None, 'webkit': None}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        F, filas, info = nuevo(), [], []
        t0 = time.time()
        if not args.solo and not args.solo_capturas:
            correr(p, url, b, F, filas, info)
            fidelidad(p, url, b, F, info)
        fallos = {k: v for k, v in F.items() if v and not k.startswith('_')}
        print('=== Chromium: corrida buena ===')
        for l in F['_info']:
            print('  ', l)
        for l in info:
            print('  ', l)
        print('   «Empezar» en la pregunta 1 (ancho de la página / tema / ancho del teléfono / alto / opción / px donde termina / cabe / lo que dice la página):')
        vistos = set()
        for r in filas:
            k = r[2:]
            if (r[2], r[4]) in vistos:
                continue
            vistos.add((r[2], r[4]))
            print('     tel', r[2], 'alto', r[3], 'opción', r[4], '→ termina en', r[5], 'cabe' if r[6] else 'NO cabe', '| página:', 'a la vista' if r[7] else 'afuera')
        print('   fallas:', json.dumps(fallos, ensure_ascii=False, indent=1) if fallos else 'ninguna', f'({time.time() - t0:.0f} s)')
        salida['chromium'] = not fallos
        if args.capturas:
            n = capturas(p, url, b, args.capturas)
            print(f'   {n} capturas en {args.capturas}')
        if not args.sin_sabotaje and not args.solo_capturas:
            print('=== Sabotajes: cada prueba tiene que fallar con su error ===')
            res = sabotear(p, srv, b, args.solo)
            for nombre, desc, esp, fall, ok, ej in res:
                print(f'  {"FALLA COMO DEBE" if ok else "NO FALLÓ"}: {nombre} ({desc}); esperaba {esp}; falló {fall}')
                for k, v in ej.items():
                    print('       ', k, '→', str(v[0])[:160])
            salida['sabotajes'] = all(r[4] for r in res)
        b.close()
        if args.webkit:
            try:
                w = p.webkit.launch()
                F2, filas2, info2 = nuevo(), [], []
                ctx, pg, errs = abrir(p, url, 390, 'light', navegador=w)
                p_estaticas(pg, errs, 390, 'light', F2)
                p_carrito(pg, 'light', F2, info2)
                p_eventos(pg, 'light', F2, info2)
                p_q4(pg, F2, info2)
                p_camino(pg, F2, info2)
                p_respuestas(pg, F2, info2)
                p_q1(pg, 390, 'light', F2, filas2, estricto=False)
                if errs:
                    F2['consola'].append(str(errs[:3]))
                ctx.close()
                ctx, pg, errs = abrir(p, url, 320, 'dark', navegador=w)
                p_estaticas(pg, errs, 320, 'dark', F2)
                p_q1(pg, 320, 'dark', F2, filas2, estricto=False)
                if errs:
                    F2['consola'].append(str(errs[:3]))
                ctx.close()
                ctx, pg, errs = abrir(p, url, 390, 'light', rm=True, navegador=w)
                p_quieto(pg, F2, info2)
                ctx.close()
                f2 = {k: v for k, v in F2.items() if v and not k.startswith('_')}
                print('=== WebKit ===')
                for l in F2['_info'] + info2:
                    print('  ', l)
                vistos2 = set()
                for r in filas2:
                    if (r[2], r[4]) in vistos2:
                        continue
                    vistos2.add((r[2], r[4]))
                    print('     (WebKit) tel', r[2], 'alto', r[3], 'opción', r[4], '→ termina en', r[5], 'cabe' if r[6] else 'NO cabe', '| página:', 'a la vista' if r[7] else 'afuera')
                print('   fallas:', json.dumps(f2, ensure_ascii=False, indent=1) if f2 else 'ninguna')
                salida['webkit'] = not f2
                w.close()
            except Exception as e:  # noqa: BLE001
                print('=== WebKit: no se pudo correr:', str(e)[:300])
                salida['webkit'] = 'no corrió'
    print('RESUMEN', json.dumps(salida, ensure_ascii=False))
    srv.shutdown()


if __name__ == '__main__':
    main()
