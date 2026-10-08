#!/usr/bin/env python3
# Pruebas de la página de decisiones del presupuesto y de Progreso. Playwright con Chromium.
#
#   python probar.py --html RUTA/index.html --informe RUTA/informe.md --dic diccionario.json --pro presu-pro-v760.html
#                    [--decisiones decisiones.json] [--capturas CARPETA] [--sin-sabotaje] [--solo nombre]
#
# Cada prueba tiene que poder fallar: después de la corrida buena, el script rompe la página a propósito de varias
# maneras (un desborde, un botón de 30 px, un error de consola, una opción que no se deja tocar, un copiado en otro
# formato, un modo noche que no cambia, una recomendada que no coincide con el informe, una frase nueva sin marcar,
# una opción que falta, una tachadura del informe que se coló) y comprueba que la prueba que corresponde falla con el
# error que busca.
#
# Qué comprueba (en 320, 360 y 390 px, de día y de noche):
#  desborde; botones de 44 x 44 o más; consola sin errores; las opciones del informe se pueden elegir (todas, una por una);
#  lo copiado sale en el formato pedido (y si el portapapeles falla queda seleccionado); modo noche; la recomendada de
#  cada decisión coincide con la línea del informe; que las decisiones y las opciones sean las del informe; que no quede
#  texto tachado ni nota de revisión; que «Cambia texto» sea cierto (comparado con los diccionarios de la app); que las
#  cuentas de las maquetas cuadren con la app; que recordar lo elegido funcione y que sin localStorage la página siga viva;
#  el contrato del visor (sin html/head/body, título arriba, menos de 5 MB, sin lookbehind).
import argparse, http.server, json, os, re, shutil, socketserver, sys, tempfile, threading
sys.dont_write_bytecode = True

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, *['..'] * 5))
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
ANCHOS = (320, 360, 390)
ap = argparse.ArgumentParser()
ap.add_argument('--html', required=True)
ap.add_argument('--informe', default=os.path.join(RAIZ, 'docs', 'investigacion', '2026-10-05', 'finerd', 'reports', 'Rediseño del presupuesto y Progreso.md'))
ap.add_argument('--decisiones', default=os.path.join(AQUI, 'decisiones.json'))
ap.add_argument('--dic', default=os.path.join(AQUI, 'datos', 'diccionario-es.json'))
ap.add_argument('--pro', default=os.path.join(AQUI, 'datos', 'presupuesto-v760.html'))
ap.add_argument('--capturas', default=None)
ap.add_argument('--sin-sabotaje', action='store_true')
ap.add_argument('--solo', default=None)
ap.add_argument('--sab', default=None, help='correr solo el sabotaje de esa prueba')
args = ap.parse_args()

from playwright.sync_api import sync_playwright  # noqa: E402

ESQUELETO = ('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
             '<style>:root{color-scheme:light;padding:env(safe-area-inset-top,0px) 0 env(safe-area-inset-bottom,0px)}'
             'body{margin:0;font:14px/1.4 system-ui,-apple-system,sans-serif;background:#fafaf7}img{max-width:100%}[hidden]{display:none!important}</style></head><body>')


def envolver(texto):
    """El visor envuelve la página con un esqueleto (charset, viewport con viewport-fit=cover y un reset chico); acá se imita."""
    return ESQUELETO + texto + '</body></html>'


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


# ---------------------------------------------------------------- el informe
def leer_informe(ruta):
    t = open(ruta, encoding='utf-8').read()
    m = re.search(r'En una línea para copiar:\s*\*\*(.+?)\*\*', t)
    linea = m.group(1).strip().rstrip('.').strip() if m else None
    i = t.index('## Decisiones para Wilmer')
    j = t.index('\n## ', i + 5)
    sec = t[i:j]
    decs = [int(x) for x in re.findall(r'^\*\*(\d+)\. ', sec, re.M)]
    ops = re.findall(r'^- \*\*(\d+)([a-z])\.', sec, re.M)
    return {'linea': linea, 'decisiones': decs, 'opciones': [a + b for a, b in ops]}


def tokens(linea):
    return [x.strip() for x in linea.split('·') if x.strip()]


# ---------------------------------------------------------------- medidas en la página
JS_DESBORDE = '''() => { const iw = innerWidth, bad = [];
  document.querySelectorAll('body *').forEach(e => { if (e.closest('.dev') || e.closest('.p-shots') || e.closest('.p-sr') || e.closest('.p-bar') && false) return;
    const r = e.getBoundingClientRect(); if (r.width === 0 && r.height === 0) return;
    if (r.right > iw + 0.5 || r.left < -0.5) bad.push(e.tagName + '.' + e.className + ' ' + Math.round(r.left) + '..' + Math.round(r.right)); });
  return { sw: document.documentElement.scrollWidth, bw: document.body.scrollWidth, iw, bad: bad.slice(0, 8) }; }'''

JS_BOTONES = '''() => { const out = [], n = { total: 0 };
  document.querySelectorAll('button,a[href],summary,input,select,textarea,[role=button]').forEach(e => {
    if (e.closest('.dev') || e.closest('.p-sr')) return;
    const r = e.getBoundingClientRect(); if (!(r.width > 0 && r.height > 0)) return; n.total++;
    if (r.width < 43.99 || r.height < 43.99) out.push((e.id || e.className || e.tagName) + ' ' + Math.round(r.width * 10) / 10 + 'x' + Math.round(r.height * 10) / 10); });
  return { bad: out, total: n.total }; }'''

JS_CONTRASTE = '''() => {
  const par = s => { const m = s.match(/rgba?\\(([^)]+)\\)/); if (!m) return null; const p = m[1].split(',').map(x => parseFloat(x)); return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 }; };
  const lum = c => { const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }; return .2126 * f(c.r) + .7152 * f(c.g) + .0722 * f(c.b); };
  const fondo = e => { let x = e; while (x) { const c = par(getComputedStyle(x).backgroundColor); if (c && c.a > .99) return c; x = x.parentElement; } return { r: 255, g: 255, b: 255, a: 1 }; };
  const mezcla = (f, b) => ({ r: f.r * f.a + b.r * (1 - f.a), g: f.g * f.a + b.g * (1 - f.a), b: f.b * f.a + b.b * (1 - f.a) });
  const out = [], sel = '.p-line,.p-dec,.p-nota,.p-porque,.p-cap,.p-count,.p-lbl,.p-pick,.p-tag,.p-chosen,.p-qh h3,.p-sec-h p,.p-lead,.p-reco-l,.p-reco-line,.p-reco-n,.p-note-top,.p-btn,.p-nav a,.p-txts summary,.p-sumlist a,.p-antes h3,.p-shot figcaption,.p-foot,.p-pseg button';
  document.querySelectorAll(sel).forEach(e => {
    const r = e.getBoundingClientRect(); if (!(r.width > 0 && r.height > 0)) return;
    const cs = getComputedStyle(e), fg = par(cs.color), bg = fondo(e); if (!fg) return;
    const c = mezcla(fg, bg), l1 = lum(c), l2 = lum(bg), ratio = (Math.max(l1, l2) + .05) / (Math.min(l1, l2) + .05);
    const big = parseFloat(cs.fontSize) >= 24 || (parseFloat(cs.fontSize) >= 18.66 && parseInt(cs.fontWeight) >= 700);
    if (ratio < (big ? 3 : 4.5)) out.push((e.className || e.tagName) + ' ' + ratio.toFixed(2) + ':1 ' + (e.textContent || '').trim().slice(0, 28)); });
  return out; }'''

JS_TEXTOS = '''() => { const res = {};
  const bloque = e => getComputedStyle(e).display !== 'inline';
  document.querySelectorAll('.p-opt').forEach(o => { const code = o.getAttribute('data-code'), dev = o.querySelector('.dev'), t = [];
    const todos = [dev, ...dev.querySelectorAll('*')];
    todos.forEach(e => { if (!bloque(e) || e.closest('.p-anno') || e.closest('.noart') || e.closest('svg') || ['SCRIPT', 'STYLE', 'IMG'].includes(e.tagName)) return;
      let s = '';
      e.childNodes.forEach(n => { if (n.nodeType === 3) s += n.textContent; else if (n.nodeType === 1 && !bloque(n) && !n.closest('svg')) s += n.textContent; });
      s = s.replace(/\\u00a0/g, ' ').replace(/[›»]/g, '').replace(/\\s+/g, ' ').trim(); if (s) t.push(s); });
    res[code] = t; });
  return res; }'''


def dinero(s):
    return int(s.replace('₡', '').replace(',', '').replace('−', '-').strip() or 0)


def regex_de(frase):
    """Una frase del diccionario como expresión regular («{n}» pasa a «.+?»). Si casi no tiene letras propias (solo variables), no sirve para comparar: devuelve None."""
    if len(re.sub(r'\{[a-zA-Z]+\}', '', frase).strip()) < 4:
        return None
    partes = re.split(r'(\{[a-zA-Z]+\})', frase)
    return re.compile('^' + ''.join('.+?' if p.startswith('{') else re.escape(p) for p in partes if p != '') + '$', re.S)


# ---------------------------------------------------------------- la corrida
class Corrida:
    def __init__(self, html_path, dec_path, informe, dic, pro_src):
        self.html_path = html_path
        self.dec = json.load(open(dec_path, encoding='utf-8'))
        self.informe = informe
        self.dic = dic
        self.pro_src = pro_src
        self.tmp = tempfile.mkdtemp(prefix='presu-prueba-')
        txt = open(html_path, encoding='utf-8').read()
        self.txt = txt
        open(os.path.join(self.tmp, 'index.html'), 'w', encoding='utf-8').write(envolver(txt))
        self.srv = servir(self.tmp)
        self.url = 'http://127.0.0.1:%d/index.html' % self.srv.server_address[1]
        self.res = {}

    def cerrar(self):
        self.srv.shutdown()
        shutil.rmtree(self.tmp, ignore_errors=True)

    def pagina(self, b, ancho, modo, alto=None, almacenamiento=True, permisos=True):
        ctx = b.new_context(viewport={'width': ancho, 'height': alto or {320: 640, 360: 740, 390: 844}.get(ancho, 800)}, device_scale_factor=2,
                            color_scheme='dark' if modo == 'noche' else 'light', reduced_motion='reduce', locale='es-CR',
                            permissions=['clipboard-read', 'clipboard-write'] if permisos else [])
        if not almacenamiento:
            ctx.add_init_script("Storage.prototype.getItem=function(){throw new Error('sin almacenamiento')};Storage.prototype.setItem=function(){throw new Error('sin almacenamiento')};Storage.prototype.removeItem=function(){throw new Error('sin almacenamiento')};")
        pg = ctx.new_page()
        errs = []
        pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
        pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' else None)
        pg.goto(self.url)
        pg.wait_for_timeout(1300)
        return ctx, pg, errs

    # --- pruebas: cada una devuelve (ok, detalle)
    def t_desborde(self, b):
        malas, n = [], 0
        for ancho in ANCHOS:
            for modo in ('dia', 'noche'):
                ctx, pg, _ = self.pagina(b, ancho, modo)
                r = pg.evaluate(JS_DESBORDE)
                n += 1
                if r['sw'] > r['iw'] or r['bw'] > r['iw'] or r['bad']:
                    malas.append('%d %s: scrollWidth %d, body %d, fuera: %s' % (ancho, modo, r['sw'], r['bw'], r['bad']))
                ctx.close()
        return (not malas, '%d casos; %s' % (n, malas or 'nada se sale'))

    def t_botones(self, b):
        malas, total = [], 0
        for ancho in ANCHOS:
            for modo in ('dia', 'noche'):
                ctx, pg, _ = self.pagina(b, ancho, modo)
                r = pg.evaluate(JS_BOTONES)
                total = max(total, r['total'])
                if r['bad']:
                    malas.append('%d %s: %s' % (ancho, modo, r['bad'][:6]))
                ctx.close()
        return (not malas, 'hasta %d botones por caso; %s' % (total, malas or 'todos de 44 x 44 o más'))

    def t_consola(self, b):
        todas = []
        for ancho in ANCHOS:
            for modo in ('dia', 'noche'):
                ctx, pg, errs = self.pagina(b, ancho, modo)
                pg.evaluate("()=>{document.querySelector('#modeseg button[data-m=night]').click();document.querySelector('#modeseg button[data-m=day]').click();}")
                pg.wait_for_timeout(200)
                todas += ['%d %s: %s' % (ancho, modo, e) for e in errs]
                ctx.close()
        return (not todas, todas[:5] or 'sin errores en 6 casos')

    def t_elegibles(self, b):
        codes = [o['c'] for d in self.dec['decisiones'] for o in d['opciones']]
        ctx, pg, errs = self.pagina(b, 390, 'dia')
        pg.evaluate("()=>{try{localStorage.clear()}catch(e){}}")
        malas = []
        for d in self.dec['decisiones']:
            for o in d['opciones']:
                btn = pg.locator('.p-opt[data-code="%s"] .p-pick' % o['c'])
                if btn.count() != 1:
                    malas.append(o['c'] + ': no hay un solo botón'); continue
                btn.evaluate("e=>e.scrollIntoView({block:'center'})")
                try:
                    btn.click(timeout=3000)
                except Exception as e:  # noqa: BLE001
                    malas.append(o['c'] + ': no se pudo tocar (%s)' % str(e).split('\n')[0][:60]); continue
                ch = pg.evaluate("()=>window.__presu.choice()")
                if ch.get(str(d['n'])) != o['c']:
                    malas.append('%s: quedó %s' % (o['c'], ch.get(str(d['n']))))
        # tocar el teléfono también elige
        ph = pg.locator('.p-opt[data-code="1b"] .p-ph')
        pg.locator('.p-opt[data-code="1a"] .p-pick').evaluate("e=>e.scrollIntoView({block:'center'})")
        pg.locator('.p-opt[data-code="1a"] .p-ph').click()
        if pg.evaluate("()=>window.__presu.choice()['1']") != '1a':
            malas.append('tocar el teléfono de 1a no lo elige')
        # una elegida se puede quitar
        pg.locator('.p-opt[data-code="1a"] .p-pick').evaluate("e=>e.scrollIntoView({block:'center'})")
        pg.locator('.p-opt[data-code="1a"] .p-pick').click()
        if '1' in pg.evaluate("()=>window.__presu.choice()"):
            malas.append('tocar otra vez la elegida no la quita')
        ctx.close()
        return (not malas and not errs, '%d de %d opciones elegibles una por una; %s' % (len(codes) - len(malas), len(codes), malas or 'todas'))

    def esperado_copia(self, elegidas):
        cod, nom, falta = [], [], []
        for d in self.dec['decisiones']:
            c = elegidas.get(d['n'])
            if c:
                o = [x for x in d['opciones'] if x['c'] == c][0]
                cod.append(c); nom.append(c + ' ' + o['corto'])
            else:
                falta.append(str(d['n']))
        t = ' · '.join(cod) + '\n' + ' · '.join(nom)
        if falta:
            t += '\nSin elegir: ' + ', '.join(falta)
        return t

    def t_copiado(self, b):
        malas = []
        ctx, pg, errs = self.pagina(b, 390, 'dia')
        pg.evaluate("()=>{try{localStorage.clear()}catch(e){}}")
        pg.reload(); pg.wait_for_timeout(800)
        # 1) cuatro elegidas
        for c in ('1b', '2c', '5c', '15b'):
            pg.locator('.p-opt[data-code="%s"] .p-pick' % c).evaluate("e=>{e.scrollIntoView({block:'center'});e.click()}")
        pg.locator('#copy').evaluate("e=>e.scrollIntoView({block:'center'})")
        pg.locator('#copy').click(); pg.wait_for_timeout(300)
        esp = self.esperado_copia({1: '1b', 2: '2c', 5: '5c', 15: '15b'})
        got = pg.evaluate("()=>navigator.clipboard.readText()")
        if got != esp:
            malas.append('parcial: %r contra %r' % (got, esp))
        # 2) las 15 con «Usar las recomendadas»
        pg.locator('#usereco').click(); pg.locator('#copy').click(); pg.wait_for_timeout(300)
        rec = {d['n']: d['rec'] for d in self.dec['decisiones']}
        esp2 = self.esperado_copia(rec)
        got2 = pg.evaluate("()=>navigator.clipboard.readText()")
        if got2 != esp2:
            malas.append('recomendadas: %r contra %r' % (got2, esp2))
        if got2.split('\n')[0] != ' · '.join(tokens(self.informe['linea'])):
            malas.append('la primera línea no es la del informe')
        if len(got2.split('\n')) != 2:
            malas.append('con las 15 elegidas tiene que tener solo dos líneas')
        # 3) si el portapapeles falla, el texto queda seleccionado
        pg.evaluate("()=>{navigator.clipboard.writeText=()=>Promise.reject(new Error('no'));}")
        pg.locator('#copy').click(); pg.wait_for_timeout(300)
        sel = pg.evaluate("()=>{const o=document.querySelector('#out');return [o.selectionStart,o.selectionEnd,o.value.length,document.activeElement===o,document.querySelector('#msg').textContent]}")
        if not (sel[0] == 0 and sel[1] == sel[2] > 0 and sel[3]):
            malas.append('si falla el portapapeles no queda seleccionado: %r' % sel)
        # 4) sin elegir nada
        pg.locator('#clear').click(); pg.locator('#copy').click()
        if pg.evaluate("()=>document.querySelector('#out').value") != '':
            malas.append('sin elegir nada tiene que quedar vacío')
        ctx.close()
        return (not malas and not errs, malas or 'parcial, completa, con falla del portapapeles y vacía: en el formato pedido')

    def t_noche(self, b):
        malas = []
        for ancho in (320, 390):
            ctx, pg, errs = self.pagina(b, ancho, 'noche')
            r = pg.evaluate("""()=>{const lum=s=>{const m=s.match(/\\d+/g).map(Number);return (m[0]*299+m[1]*587+m[2]*114)/1000;};
              return {body:lum(getComputedStyle(document.body).backgroundColor),devs:[...document.querySelectorAll('.dev')].map(d=>[d.getAttribute('data-mode'),lum(getComputedStyle(d).backgroundColor)]),
                wallet:document.querySelector('.p-opt[data-code="1a"] img[data-art]').src.length,ring:getComputedStyle(document.querySelector('.p-opt[data-code="10c"] .ring-sub')).fill}}""")
            if r['body'] > 90:
                malas.append('%d: el fondo de la página no es oscuro (%s)' % (ancho, r['body']))
            if any(m != 'night' or l > 90 for m, l in r['devs']):
                malas.append('%d: algún teléfono no está de noche' % ancho)
            wallet_noche = r['wallet']
            pg.locator('#modeseg button[data-m="day"]').click(); pg.wait_for_timeout(200)
            d = pg.evaluate("""()=>({modes:[...new Set([...document.querySelectorAll('.dev')].map(d=>d.getAttribute('data-mode')))],
              bg:[...document.querySelectorAll('.dev')].map(d=>{const m=getComputedStyle(d).backgroundColor.match(/\\d+/g).map(Number);return (m[0]*299+m[1]*587+m[2]*114)/1000;}).reduce((a,b)=>Math.min(a,b),255),
              wallet:document.querySelector('.p-opt[data-code="1a"] img[data-art]').src.length,
              antes:document.querySelector('img[data-antes]').src.length})""")
            if d['modes'] != ['day'] or d['bg'] < 200:
                malas.append('%d: tocar «Día» no pasa los teléfonos a día (%s)' % (ancho, d))
            if d['wallet'] == wallet_noche:
                malas.append('%d: el arte no cambia entre día y noche' % ancho)
            pg.locator('#modeseg button[data-m="night"]').click(); pg.wait_for_timeout(200)
            if pg.evaluate("()=>[...new Set([...document.querySelectorAll('.dev')].map(d=>d.getAttribute('data-mode')))].join()") != 'night':
                malas.append('%d: tocar «Noche» no pasa los teléfonos a noche' % ancho)
            # contraste del texto de la página, de noche y de día
            malo_c = pg.evaluate(JS_CONTRASTE)
            if malo_c:
                malas.append('%d noche: contraste bajo %s' % (ancho, malo_c[:4]))
            ctx.close()
            ctx, pg, errs = self.pagina(b, ancho, 'dia')
            malo_c = pg.evaluate(JS_CONTRASTE)
            if malo_c:
                malas.append('%d día: contraste bajo %s' % (ancho, malo_c[:4]))
            ctx.close()
        return (not malas, malas or 'de noche la página y los teléfonos son oscuros, el arte cambia, los botones Día/Noche funcionan y el texto llega a 4,5:1')

    def t_recomendada(self, b):
        malas = []
        inf = self.informe
        if not inf['linea']:
            return (False, 'no encontré la línea «En una línea para copiar» en el informe')
        esperada = tokens(inf['linea'])
        if ' · '.join(esperada) != self.dec['recomendacion']:
            malas.append('decisiones.json dice %r y el informe %r' % (self.dec['recomendacion'], ' · '.join(esperada)))
        ctx, pg, errs = self.pagina(b, 390, 'dia')
        pg.evaluate("()=>{try{localStorage.clear()}catch(e){}}"); pg.reload(); pg.wait_for_timeout(700)
        r = pg.evaluate("""()=>({marcadas:[...document.querySelectorAll('.p-opt')].filter(o=>o.querySelector('.p-tag.rec')).map(o=>o.getAttribute('data-code')),
          porDecision:[...document.querySelectorAll('.p-q')].map(q=>q.querySelectorAll('.p-tag.rec').length),
          linea:document.querySelector('#reco').textContent.trim(),
          elegidas:document.querySelectorAll('.p-opt[data-on="1"]').length,
          pre:[...document.querySelectorAll('.p-pick')].filter(b=>b.getAttribute('aria-pressed')==='true').length})""")
        if sorted(r['marcadas']) != sorted(esperada):
            malas.append('marcadas «Recomendada» %s contra el informe %s' % (r['marcadas'], esperada))
        if any(n != 1 for n in r['porDecision']):
            malas.append('cada decisión tiene que tener exactamente una recomendada: %s' % r['porDecision'])
        if r['linea'] != ' · '.join(esperada):
            malas.append('la línea de arriba dice %r' % r['linea'])
        if r['elegidas'] or r['pre']:
            malas.append('al abrir hay opciones elegidas (%d): nada se preselecciona' % max(r['elegidas'], r['pre']))
        ctx.close()
        return (not malas, malas or 'las %d recomendadas marcadas son las de la línea del informe y no hay nada preseleccionado' % len(esperada))

    def t_informe(self, b):
        malas = []
        inf = self.informe
        codes = [o['c'] for d in self.dec['decisiones'] for o in d['opciones']]
        if sorted(inf['opciones']) != sorted(codes):
            malas.append('opciones del informe %d, de decisiones.json %d; faltan %s; sobran %s' % (len(inf['opciones']), len(codes), sorted(set(inf['opciones']) - set(codes)), sorted(set(codes) - set(inf['opciones']))))
        if sorted(inf['decisiones']) != sorted(d['n'] for d in self.dec['decisiones']):
            malas.append('decisiones del informe %s, de decisiones.json %s' % (inf['decisiones'], [d['n'] for d in self.dec['decisiones']]))
        ctx, pg, errs = self.pagina(b, 390, 'dia')
        r = pg.evaluate("()=>({opts:[...document.querySelectorAll('.p-opt')].map(o=>o.getAttribute('data-code')),qs:document.querySelectorAll('.p-q').length,mock:[...document.querySelectorAll('.noart')].map(n=>n.textContent).filter(t=>/^Falta dibujar/.test(t))})")
        if sorted(r['opts']) != sorted(inf['opciones']):
            malas.append('la página muestra %d opciones y el informe %d' % (len(r['opts']), len(inf['opciones'])))
        if r['mock']:
            malas.append('opciones sin maqueta: %s' % r['mock'])
        ctx.close()
        return (not malas, malas or '%d decisiones y %d opciones, las mismas del informe y todas con maqueta' % (len(inf['decisiones']), len(inf['opciones'])))

    def t_limpio(self, b):
        malas = []
        ctx, pg, errs = self.pagina(b, 390, 'dia')
        txt = pg.evaluate("()=>document.body.innerText + ' ' + [...document.querySelectorAll('[aria-label],[alt]')].map(e=>(e.getAttribute('aria-label')||'')+' '+(e.getAttribute('alt')||'')).join(' ')")
        for pat in (r'~~', r'\[corregido', r'\[agregado', r'tras la revisi', r'\[V\*?\]', r'\[R\]', r'\[I\]', r'\[V repo'):
            if re.search(pat, txt):
                malas.append('queda %r en lo que ve Wilmer' % pat)
        if re.search(r'corregido tras|agregado tras|tras la revisi', self.txt):
            malas.append('queda una frase de revisión en el código de la página (el HTML lleva decisiones.json adentro)')
        crudo = open(args.decisiones, encoding='utf-8').read()
        for pat in (r'~~', r'\[corregido', r'\[agregado'):
            if re.search(pat, crudo):
                malas.append('queda %r en decisiones.json' % pat)
        ctx.close()
        return (not malas, malas or 'sin tachaduras ni notas de revisión')

    def t_cuentas(self, b):
        malas = []
        ctx, pg, errs = self.pagina(b, 390, 'dia')
        t = pg.evaluate(JS_TEXTOS)
        left = 41292

        def es_monto(x):
            return re.fullmatch(r'[+−-]?₡[\d,]+', x) is not None

        def montos(code):
            return [dinero(x) for x in t[code] if es_monto(x)]

        # 2b: entra menos sale es lo que te queda
        m2b = montos('2b')
        if not (m2b[0] == 1450000 and m2b[1] == 1408708 and m2b[0] - m2b[1] == left):
            malas.append('2b: entra %s, sale %s, queda %s' % (m2b[0], m2b[1], left))
        # 6c: te llega - salidas + colchón = lo que falta; el número grande y el total dicen lo mismo
        m6 = montos('6c')
        if len(m6) < 6:
            malas.append('6c: faltan montos (%s)' % m6)
        else:
            grande, ingreso, items, total = m6[0], m6[1], m6[2:-1], m6[-1]
            if ingreso + sum(items) != -total or grande != total:
                malas.append('6c: %s + %s no da -%s (grande %s)' % (ingreso, sum(items), total, grande))
            if not any(x.startswith('+') for x in t['6c'] if es_monto(x)):
                malas.append('6c: el colchón tiene que verse con su signo (+)')
        # 9a: cada quincena cuadra y las dos suman lo que te queda
        tq = t['9a']
        seg, actual = {}, None
        for x in tq:
            if x in ('Del 1 al 15', 'Del 16 al fin de mes'):
                actual = x; seg[actual] = {'m': [], 'et': None}; continue
            if x == 'Te llega al mes':
                actual = None
            if actual:
                if es_monto(x):
                    seg[actual]['m'].append(dinero(x))
                if x in ('Lo que te queda', 'No alcanza por'):
                    seg[actual]['et'] = x
        if len(seg) != 2:
            malas.append('9a: no encontré las dos quincenas')
        else:
            quedas, pagos = [], 0
            for k, v in seg.items():
                pago, items, total = v['m'][0], v['m'][1:-1], v['m'][-1]
                q9 = total if v['et'] == 'Lo que te queda' else -total
                if pago + sum(items) != q9:
                    malas.append('9a %s: %s + %s no da %s' % (k, pago, sum(items), q9))
                quedas.append(q9); pagos += pago
            if sum(quedas) != left or pagos != 1450000:
                malas.append('9a: las quincenas suman %s y los pagos %s (tienen que dar %s y 1450000)' % (sum(quedas), pagos, left))
            if not any(q9 < 0 for q9 in quedas):
                malas.append('9a: una quincena tiene que no alcanzar')
        # 9b: el mismo ejemplo; Entra + Sale = Queda; el aviso dice lo que falta; nada en rojo
        tb = t['9b']
        monto_b = [dinero(x) for x in tb if es_monto(x)]
        if len(monto_b) != 6:
            malas.append('9b: esperaba 6 montos y hay %s' % monto_b)
        else:
            e1, s1, q1, e2, s2, q2 = monto_b
            if e1 + s1 != q1 or e2 + s2 != q2 or q1 + q2 != left:
                malas.append('9b: %s y %s no cuadran con %s' % ((e1, s1, q1), (e2, s2, q2), left))
            if (e1, e2) != tuple(v['m'][0] for v in seg.values()) and len(seg) == 2:
                malas.append('9b no usa los mismos pagos que 9a')
            aviso = [x for x in tb if x.startswith('Pasá')]
            if len(aviso) != 1 or dinero(re.search(r'₡[\d,]+', aviso[0]).group(0)) != max(-q1, -q2, 0) or max(-q1, -q2) <= 0:
                malas.append('9b: el aviso %s no dice lo que falta (%s)' % (aviso, (q1, q2)))
            if q1 < 0:
                malas.append('9b: la que no alcanza tiene que ser la segunda: pasar plata de la 2.ª a la 1.ª no se puede en el tiempo')
        rojo = pg.evaluate("""()=>{const d=document.querySelector('.p-opt[data-code="9b"] .dev'),p=document.createElement('span');p.style.color='var(--red)';d.appendChild(p);
          const r=getComputedStyle(p).color;p.remove();return [...d.querySelectorAll('*')].filter(e=>{const c=getComputedStyle(e);return c.color===r||c.backgroundColor===r||c.borderTopColor===r&&parseFloat(c.borderTopWidth)>0}).length}""")
        if rojo:
            malas.append('9b: %d elementos en rojo' % rojo)
        # 8a: la pareja suma lo que entra y diciembre y enero son distintos
        t8 = t['8a']
        m8 = montos('8a')
        if not (m8[0] * 2 + m8[1] == m8[2] == 1450000):
            malas.append('8a: Ana x 2 + Luis = %s y la línea de lo que entra dice %s (tienen que ser 1450000)' % (m8[0] * 2 + m8[1], m8[2]))
        fil = {}
        for i, x in enumerate(t8):
            if x in ('nov', 'dic', 'ene') and i + 3 < len(t8):
                fil[x] = t8[i + 1:i + 4]
        if len(fil) != 3 or fil.get('dic') == fil.get('ene'):
            malas.append('8a: diciembre y enero tienen que verse distintos (%s)' % fil)
        # 8b, 10a y 10b
        for code in ('8b', '10a', '10b'):
            tt = t[code]
            if code == '8b':
                filas = [dinero(x) for x in tt if re.fullmatch(r'₡[\d,]+', x)]
                grupos = filas[3:-1]  # después de los dos salarios, el total de lo que entra y antes del total
                if sum(grupos) != 800000 or filas[-1] != 800000:
                    malas.append('8b: los grupos suman %s y el total dice %s (tienen que ser 800000)' % (sum(grupos), filas[-1]))
            else:
                nums = [dinero(x) for x in tt if es_monto(x)]
                salidas = [-n for n in nums if n < 0]
                if sum(salidas) != 1450000 - left:
                    malas.append('%s: las salidas suman %s y entra menos queda es %s' % (code, sum(salidas), 1450000 - left))
        # 10c: la dona: suman 100 y dos montos iguales no pueden tener distinto %
        t10 = t['10c']
        pares = []
        for i, x in enumerate(t10):
            m = re.fullmatch(r'(\d+) %', x)
            if m and i + 1 < len(t10) and es_monto(t10[i + 1]):
                pares.append((dinero(t10[i + 1]), int(m.group(1))))
        pcs = [int(m.group(1)) for x in t10 for m in [re.fullmatch(r'(\d+) %', x)] if m]
        if sum(pcs) != 100:
            malas.append('10c: los porcentajes de la dona suman %s' % sum(pcs))
        for a1, p1 in pares:
            for a2, p2 in pares:
                if (a1 == a2 and p1 != p2) or (a1 > a2 and p1 < p2):
                    malas.append('10c: ₡%s sale con %s %% y ₡%s con %s %%' % (a1, p1, a2, p2))
        ctx.close()
        return (not malas, malas or 'las cuentas cuadran: 2b, 6c, 8a, 8b, 9a, 9b, 10a, 10b y 10c; 9b sin rojo y con la quincena que no alcanza en la segunda')

    def t_almacenamiento(self, b):
        malas = []
        ctx, pg, errs = self.pagina(b, 390, 'dia')
        pg.evaluate("()=>{try{localStorage.clear()}catch(e){}}"); pg.reload(); pg.wait_for_timeout(700)
        for c in ('3b', '9c', '14a'):
            pg.locator('.p-opt[data-code="%s"] .p-pick' % c).evaluate("e=>{e.scrollIntoView({block:'center'});e.click()}")
        pg.reload(); pg.wait_for_timeout(900)
        ch = pg.evaluate("()=>window.__presu.choice()")
        if ch != {'3': '3b', '9': '9c', '14': '14a'}:
            malas.append('después de recargar quedó %s' % ch)
        # un valor viejo o roto no tumba la página
        pg.evaluate("()=>localStorage.setItem('homecoming.presu-decisiones.v1','{\"3\":\"9z\",\"99\":\"1a\",\"x\":1}')"); pg.reload(); pg.wait_for_timeout(700)
        v = pg.evaluate("()=>window.__presu?window.__presu.choice():'la página no arrancó'")
        if v != {}:
            malas.append('un valor roto en localStorage se aplicó o tumbó la página: %r' % (v,))
        ctx.close()
        ctx, pg, errs = self.pagina(b, 390, 'dia', almacenamiento=False)
        pg.locator('.p-opt[data-code="2a"] .p-pick').evaluate("e=>{e.scrollIntoView({block:'center'});e.click()}")
        if pg.evaluate("()=>window.__presu.choice()['2']") != '2a':
            malas.append('sin localStorage no se puede elegir')
        if [e for e in errs if 'sin almacenamiento' in e]:
            malas.append('sin localStorage la consola dice: %s' % errs[:2])
        ctx.close()
        return (not malas, malas or 'lo elegido se recuerda al recargar, un valor roto se ignora y sin localStorage la página sigue viva')

    def t_contrato(self, b):
        malas = []
        t = self.txt
        if re.search(r'<\s*(html|head|body)[\s>]', t, re.I):
            malas.append('trae <html>, <head> o <body>')
        if '<title>' not in t[:8192]:
            malas.append('el <title> no está en los primeros 8 KB')
        if len(t.encode('utf-8')) >= 5 * 1024 * 1024:
            malas.append('pesa %d bytes' % len(t.encode('utf-8')))
        if '(?<' in t:
            malas.append('usa un lookbehind (?<')
        if re.search(r'\balert\s*\(|\bconfirm\s*\(|\bprompt\s*\(|\bdownload\b|\.print\s*\(', t):
            malas.append('usa alert, confirm, prompt, descargas o print')
        if re.search(r'<script[^>]+src=|<link[^>]+href=|@import|https?://(?!www\.w3\.org)', t):
            malas.append('carga algo de afuera')
        if 'const WEBP' in t or 'WEBP=' in t:
            malas.append('quedó la línea const WEBP=')
        if re.search(r'<title>[^<]*[:—–-][^<]*</title>', t):
            malas.append('el título lleva una explicación después de un signo')
        if not re.search(r':root\[data-theme="dark"\]', t) or not re.search(r'prefers-color-scheme:dark', t):
            malas.append('faltan los bloques de modo oscuro')
        ctx, pg, errs = self.pagina(b, 390, 'dia')
        bg = pg.evaluate("()=>getComputedStyle(document.body).backgroundColor")
        if bg in ('rgba(0, 0, 0, 0)', 'transparent'):
            malas.append('el body no tiene fondo explícito')
        ctx.close()
        return (not malas, malas or '%.2f MiB, <title> arriba, sin html/head/body, sin lookbehind, sin nada de afuera, con modo oscuro' % (len(t.encode('utf-8')) / 1048576))

    def t_textos(self, b):
        """«Cambia texto» tiene que ser cierto: una opción sin la marca solo muestra frases que ya existen; una con la marca muestra alguna de sus frases nuevas."""
        if not self.dic:
            return (False, 'SALTADA: falta --dic (el diccionario de la app)')
        permitidas, exactas = [], set()
        for k in ('v760', 'maqN'):
            for v in self.dic.get(k, {}).values():
                if isinstance(v, str) and v.strip():
                    permitidas.append(regex_de(re.sub(r'<[^>]+>', '', v).replace(chr(160), ' ')))
                    exactas.add(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', v).replace(chr(160), ' ')).strip())
        if self.pro_src:
            for s in re.findall(r"'((?:[^'\\\n]|\\.)+)'|\"((?:[^\"\\\n]|\\.)+)\"|`((?:[^`\\]|\\.)+)`", open(self.pro_src, encoding='utf-8').read()):
                for x in s:
                    if x and re.search(r'[A-Za-zÁÉÍÓÚáéíóúñ]', x):
                        permitidas.append(regex_de(re.sub(r'\$\{[^}]*\}', '{x}', x).replace('\\u00a0', ' ')))
        permitidas = [p for p in permitidas if p]
        ctx, pg, errs = self.pagina(b, 390, 'dia')
        textos = pg.evaluate(JS_TEXTOS)
        extra = {'Armar', 'Solo yo', 'En pareja', 'Ana · por quincena', 'Luis · al mes', 'Ana', 'Luis', 'homecoming', 'nov', 'dic', 'ene', 'feb', 'mar', 'abr', 'Tarjeta BAC', 'Préstamo Popular', 'Carro', 'Riteve', 'Marchamo', 'Regalos de diciembre'}
        nombres_grupos = [g['es'] for o8 in [x for d in self.dec['decisiones'] for x in d['opciones'] if x['c'] == '8b'] for g in (o8.get('extra') or {}).get('grupos', [])] + [g.get('sub') for o8 in [x for d in self.dec['decisiones'] for x in d['opciones'] if x['c'] == '8b'] for g in (o8.get('extra') or {}).get('grupos', []) if g.get('sub')]
        malas, notas = [], []
        datos_app = set()
        for d in self.dec['decisiones']:
            for o in d['opciones']:
                nuevos = [regex_de(t['es'].replace(' ', ' ')) for t in o.get('textos', []) if t.get('es')]
                for g in (o.get('extra') or {}).get('grupos', []):
                    nuevos.append(regex_de(g['es'])); nuevos.append(regex_de(g.get('sub', '') or 'xxxx'))
                nuevos = [p for p in nuevos if p]
                nuevos_ex = {t['es'] for t in o.get('textos', []) if t.get('es')}
                if not o.get('cambia'):   # sin la marca no se vale ninguna frase nueva, aunque decisiones.json la liste
                    nuevos, nuevos_ex = [], set()
                sin = []
                for x in textos.get(o['c'], []):
                    if re.fullmatch(r'[\s\d.,%₡−+\-·›/h:]*', x) or x in extra:
                        continue
                    if re.fullmatch(r'[\d.,]+\s*%', x) or re.fullmatch(r'(No\. )?\d+( de \d+)?( h)?', x) or re.fullmatch(r'\d+ de (enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|setiembre|octubre|noviembre|diciembre)( de \d{4})?', x):
                        continue
                    if x in exactas or any(p.match(x) for p in permitidas):
                        continue
                    if x in nuevos_ex or any(p.match(x) for p in nuevos):
                        continue
                    if o['c'] in ('8b', '8c', '10a', '10b', '10c') and x in nombres_grupos:
                        continue
                    # frases con montos o números pegados (ej. «unos ₡9,000», «16 días», «Ana · Luis»)
                    sin.append(x)
                usa_nuevos = any((x in nuevos_ex) or any(p.match(x) for p in nuevos) for x in textos.get(o['c'], []))
                if o.get('cambia'):
                    if not usa_nuevos and o.get('textos'):
                        malas.append('%s dice «Cambia texto» pero no se ve ninguna de sus frases nuevas' % o['c'])
                    if sin:
                        notas.append('%s: frases que ni el diccionario ni el informe listan: %s' % (o['c'], sin[:4]))
                else:
                    if sin:
                        malas.append('%s no dice «Cambia texto» y muestra frases que no están en la app: %s' % (o['c'], sin[:4]))
        ctx.close()
        self.notas_textos = notas
        return (not malas, malas or 'ninguna opción sin la marca muestra una frase nueva; %d opciones con la marca traen frases que el informe no lista' % len(notas))

    def correr(self, b, solo=None):
        nombres = ['desborde', 'botones', 'consola', 'elegibles', 'copiado', 'noche', 'recomendada', 'informe', 'limpio', 'cuentas', 'almacenamiento', 'contrato', 'textos']
        for n in nombres:
            if solo and n != solo:
                continue
            try:
                ok, det = getattr(self, 't_' + n)(b)
            except Exception as e:  # noqa: BLE001
                ok, det = False, 'ERROR de la prueba: %s' % e
            self.res[n] = (ok, det)
        return self.res


def imprimir(res, titulo):
    print('== ' + titulo)
    for n, (ok, det) in res.items():
        det = det if isinstance(det, str) else json.dumps(det, ensure_ascii=False)
        print('%s %-15s %s' % ('PASA ' if ok else 'FALLA', n, det[:700]))


def capturas(run, b, carpeta):
    os.makedirs(carpeta, exist_ok=True)
    for ancho in (320, 390):
        for modo in ('dia', 'noche'):
            ctx, pg, _ = run.pagina(b, ancho, modo)
            pg.add_style_tag(content='.p-bar{display:none!important}')
            for sel, nombre in [('.p-top', 'arriba')] + [('#d%d' % d['n'], 'd%02d' % d['n']) for d in run.dec['decisiones']] + [('#sum', 'resumen')] + [('#s-%s .p-antes' % s['id'], 'antes-' + s['id']) for s in run.dec['secciones']]:
                el = pg.locator(sel)
                if el.count():
                    el.first.scroll_into_view_if_needed(); pg.wait_for_timeout(120)
                    el.first.screenshot(path=os.path.join(carpeta, '%s-%d-%s.png' % (nombre, ancho, modo)))
            ctx.close()


# ---------------------------------------------------------------- sabotajes: cada prueba tiene que fallar con lo que busca
def sabotajes(base_txt, dec_path, run0, b):
    casos = [
        ('desborde', 'una tarjeta de 130 % de ancho', lambda t: t.replace('</style>', '.p-q{width:130%}</style>', 1), None),
        ('botones', 'el botón de elegir de 30 px', lambda t: t.replace('</style>', '.p-pick{min-height:30px!important;height:30px!important}</style>', 1), None),
        ('consola', 'un error de script', lambda t: t.replace('</script>', 'throw new Error("a propósito");</script>', 1) if False else t.replace('<script>', '<script>setTimeout(function(){throw new Error("a propósito")},300);</script><script>', 1), None),
        ('elegibles', 'la opción 7c no se deja tocar', lambda t: t.replace('</style>', '.p-opt[data-code="7c"]{pointer-events:none}</style>', 1), None),
        ('copiado', 'los códigos copiados separados por comas', lambda t: t.replace("codes.join(' \\u00b7 ')", "codes.join(', ')") if "codes.join(' \\u00b7 ')" in t else t.replace("codes.join(' · ')", "codes.join(', ')"), None),
        ('noche', 'los teléfonos no cambian de modo', lambda t: t.replace("$$('.dev').forEach(function(d){d.setAttribute('data-mode',phoneMode);});", ''), None),
        ('recomendada', '3a marcada como recomendada en vez de 3b', None, lambda d: [d['decisiones'][2]['opciones'][0].__setitem__('rec', True), d['decisiones'][2]['opciones'][1].__setitem__('rec', False)]),
        ('informe', 'falta la opción 7c', None, lambda d: d['decisiones'][6]['opciones'].pop()),
        ('limpio', 'una tachadura del informe en una línea', None, lambda d: d['decisiones'][0]['opciones'][0].__setitem__('linea', '~~Como está~~ Como 6l R [corregido tras la revisión]')),
        ('textos', '6b sin la marca «Cambia texto»', None, lambda d: d['decisiones'][5]['opciones'][1].__setitem__('cambia', False)),
        ('contrato', 'un <body> que el visor no quiere', lambda t: '<body>' + t, None),
        ('almacenamiento', 'lo recordado se aplica sin revisar', lambda t: t.replace("if(decOf(n)&&op&&op.c.indexOf(String(n))===0)choice[n]=o[k];", "choice[n]=o[k];"), None),
        ('cuentas', 'el total de 6c con el colchón sumado al revés (₡73,000)', lambda t: t.replace("falta=-VT.leftN-colchon", "falta=-VT.leftN+colchon"), None),
        ('cuentas', 'el colchón de 6c sin signo, como si entrara sin decirlo', lambda t: t.replace("'+'+money(colchon)", "''+money(colchon)"), None),
        ('cuentas', '9b con la quincena que no alcanza en la primera', lambda t: t.replace("var p1=800000, p2=V.incN-p1", "var p1=600000, p2=V.incN-p1"), None),
        ('cuentas', 'la pareja de 8a que no suma el sueldo del ejemplo', lambda t: t.replace("var PAREJA={ana:425000,luis:600000}", "var PAREJA={ana:425000,luis:620000}"), None),
        ('cuentas', 'un monto de 2b que no cuadra', lambda t: t.replace('"salidaN":1408708', '"salidaN":1408000').replace('"salida":"\\u20a11,408,708"', '"salida":"\\u20a11,408,000"'), None),
    ]
    out, pend = {}, set()
    for prueba, que, f_html, f_dec in casos:
        if args.sab and prueba != args.sab:
            continue
        clave, k = prueba, 2
        while clave in out or clave in pend:
            clave = '%s %d' % (prueba, k); k += 1
        pend.add(clave)
        tmpdir = tempfile.mkdtemp(prefix='presu-sab-')
        html = base_txt
        dpath = dec_path
        if f_dec:
            d = json.load(open(dec_path, encoding='utf-8'))
            f_dec(d)
            dpath = os.path.join(tmpdir, 'decisiones.json')
            json.dump(d, open(dpath, 'w', encoding='utf-8'), ensure_ascii=False)
            sal = os.path.join(tmpdir, 'index.html')
            import subprocess
            cmd = [sys.executable, '-I', os.path.join(AQUI, 'build.py'), sal, '--decisiones', dpath]
            r = subprocess.run(cmd, capture_output=True, text=True)
            if r.returncode:
                out[clave] = (None, 'no se pudo armar: ' + r.stderr[-200:]); continue
            html = open(sal, encoding='utf-8').read()
        if f_html:
            nuevo = f_html(html)
            if nuevo == html:
                out[clave] = (None, 'el sabotaje no cambió nada (revisar el guion)'); continue
            html = nuevo
        hp = os.path.join(tmpdir, 'sab.html')
        open(hp, 'w', encoding='utf-8').write(html)
        run = Corrida(hp, dpath, run0.informe, run0.dic, run0.pro_src)
        try:
            res = run.correr(b, solo=prueba)
        finally:
            run.cerrar()
        ok, det = res[prueba]
        out[clave] = (not ok, '%s -> %s' % (que, (det if isinstance(det, str) else json.dumps(det, ensure_ascii=False))[:160]))
        shutil.rmtree(tmpdir, ignore_errors=True)
    return out


def main():
    informe = leer_informe(args.informe)
    dic = json.load(open(args.dic, encoding='utf-8')) if args.dic else None
    run = Corrida(args.html, args.decisiones, informe, dic, args.pro)
    fallo = False
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        try:
            res = run.correr(b, solo=args.solo)
            imprimir(res, 'corrida buena (%s)' % os.path.basename(args.html))
            for n in getattr(run, 'notas_textos', []):
                print('  nota: ' + n)
            fallo = not all(ok for ok, _ in res.values())
            if args.capturas:
                capturas(run, b, args.capturas)
                print('capturas en ' + args.capturas)
            if not args.sin_sabotaje and (not args.solo or args.sab):
                sab = sabotajes(run.txt, args.decisiones, run, b)
                print('== sabotajes: cada prueba tiene que fallar')
                for n, (vio, det) in sab.items():
                    estado = 'FALLA COMO DEBE' if vio else ('NO FALLÓ' if vio is False else 'NO SE CORRIÓ')
                    print('%-16s %-12s %s' % (n, estado, det))
                    if vio is not True:
                        fallo = True
        finally:
            b.close()
            run.cerrar()
    if fallo:
        print('HAY FALLAS')
        sys.exit(1)
    print('TODO PASA')


if __name__ == '__main__':
    main()
