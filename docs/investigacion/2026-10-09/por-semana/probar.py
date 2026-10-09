#!/usr/bin/env python3
# Pruebas de la página «Por semana: opciones». Cada prueba se ve fallar una vez: después de la corrida buena
# el script rompe una copia de la página a propósito y comprueba que la prueba que corresponde falla.
#   SP=... CHROME=... python probar.py [--html RUTA] [--sin-sabotaje]
import os, sys, re, json, shutil, tempfile, threading, http.server, socketserver, argparse
sys.dont_write_bytecode = True
from playwright.sync_api import sync_playwright
SP = os.environ['SP']; CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
ap = argparse.ArgumentParser(); ap.add_argument('--html', default=f'{SP}/por-semana/index.html'); ap.add_argument('--sin-sabotaje', action='store_true'); ap.add_argument('--capturas', default=None)
A = ap.parse_args()
ESQ = ('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
       '<style>body{margin:0;font:14px/1.4 system-ui,sans-serif;background:#fafaf7}img{max-width:100%}</style></head><body>')
TOKENS = {'--ink': '#202532', '--card': '#272E3D'}
DIR = [None]
ELEGIR = ['S1a', 'S2a']
REC = ['S1a', 'S2a']
AQUI = os.path.dirname(os.path.abspath(__file__))

def servir(raiz):
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=raiz, **k)
        def log_message(s, *a): pass
    srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), H); srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv

def preparar(texto, d, nombre):
    open(f'{d}/{nombre}.html', 'w', encoding='utf-8').write(ESQ + texto + '</body></html>')

def pagina(b, url, w=390, tema='light', antes=None, permisos=False):
    ctx = b.new_context(viewport={'width': w, 'height': 800}, device_scale_factor=1, color_scheme=tema, permissions=['clipboard-read', 'clipboard-write'] if permisos else [])
    pg = ctx.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    pg.on('console', lambda m: pg.errs.append(m.text) if m.type == 'error' else None)
    pg.on('dialog', lambda d: (pg.errs.append('dialogo: ' + d.type), d.dismiss()))
    if antes: pg.add_init_script(antes)
    pg.goto(url); pg.wait_for_timeout(300)
    return ctx, pg

def elegir_todas(pg):
    for c in ELEGIR:
        pg.locator('.p-opt[data-q="%s"][data-c="%s"] .p-pick' % (c[1], c[2])).click()

# ---------------------------------------------------------------- las pruebas: devuelven None o un texto de error
def t_desborde(b, base, f):
    for w in (320, 360, 390):
        ctx, pg = pagina(b, f'{base}/{f}.html', w)
        r = pg.evaluate("""()=>{const W=innerWidth,bad=[];document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.right>W+1||r.left<-1))bad.push(e.tagName+'.'+e.className+' '+Math.round(r.left)+'..'+Math.round(r.right))});return {sw:document.documentElement.scrollWidth,W,bad:bad.slice(0,4)}}""")
        ctx.close()
        if r['sw'] > r['W'] or r['bad']: return 'a %d px: scrollWidth %d, fuera: %s' % (w, r['sw'], r['bad'])
def t_botones(b, base, f):
    for w in (320, 360, 390):
        ctx, pg = pagina(b, f'{base}/{f}.html', w)
        r = pg.evaluate("""()=>[...document.querySelectorAll('button,a,[role=button]')].map(e=>{const r=e.getBoundingClientRect();return [e.className||e.tagName,Math.round(r.width),Math.round(r.height)]}).filter(x=>x[1]<44||x[2]<44)""")
        n = pg.evaluate("document.querySelectorAll('button,a').length"); ctx.close()
        if r or n < 8: return 'a %d px: botones chicos %s (total %d)' % (w, r[:3], n)
def t_consola(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html'); elegir_todas(pg); pg.wait_for_timeout(200); e = pg.errs; ctx.close()
    if e: return 'consola: %s' % e[:2]
def t_opciones(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html'); malas = []
    todas = pg.evaluate("[...document.querySelectorAll('.p-opt')].map(e=>e.dataset.q+e.dataset.c)")
    if len(todas) != 6: return 'hay %d opciones, no 6' % len(todas)
    for c in todas:
        pg.locator('.p-opt[data-q="%s"][data-c="%s"] .p-pick' % (c[0], c[1])).click()
        r = pg.evaluate("(c)=>{const e=document.querySelector('.p-opt[data-q=\"'+c[0]+'\"][data-c=\"'+c[1]+'\"]');return [e.dataset.on,e.querySelector('.p-pick').getAttribute('aria-checked'),[...document.querySelectorAll('.p-opt[data-q=\"'+c[0]+'\"]')].filter(x=>x.dataset.on==='1').length]}", c)
        if r != ['1', 'true', 1]: malas.append((c, r))
    # tocar la captura también elige
    pg.locator('.p-opt[data-q="1"][data-c="b"] .p-shot').first.click()
    if pg.evaluate("document.querySelector('.p-opt[data-q=\"1\"][data-c=\"b\"]').dataset.on") != '1': malas.append(('toque en la captura', 0))
    ctx.close()
    if malas: return 'no se pueden elegir: %s' % malas[:3]
def t_copiar(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', permisos=True); elegir_todas(pg)
    pg.locator('#copiar').click(); pg.wait_for_timeout(300)
    try: txt = pg.evaluate("navigator.clipboard.readText()")
    except Exception as e: ctx.close(); return 'no se pudo leer el portapapeles: %s' % str(e)[:80]
    ctx.close()
    esperado = 'S1a · S2a'
    l = txt.split('\n')
    if l[0] != esperado or len(l) != 2 or not l[1].startswith('1 parejo en el mes · 2 con lo gastado'): return 'lo copiado sale asi: %r' % txt
def t_copiar_falla(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', antes="Object.defineProperty(navigator,'clipboard',{value:{writeText:()=>Promise.reject(new Error('no'))}})"); elegir_todas(pg)
    pg.locator('#copiar').click(); pg.wait_for_timeout(400)
    r = pg.evaluate("(()=>{const s=document.getElementById('salida');return {act:document.activeElement===s,a:s.selectionStart,b:s.selectionEnd,n:s.value.length,msg:document.getElementById('aviso').textContent}})()"); ctx.close()
    if not (r['act'] and r['a'] == 0 and r['b'] == r['n'] and r['n'] > 20 and 'seleccionado' in r['msg']): return 'si falla copiar no queda seleccionado: %s' % r
def t_noche(b, base, f):
    def bg(tema, attr=None):
        ctx, pg = pagina(b, f'{base}/{f}.html', tema=tema)
        if attr: pg.evaluate("document.documentElement.setAttribute('data-theme','%s')" % attr)
        r = pg.evaluate("(()=>{const c=x=>getComputedStyle(x);const el=document.querySelector('.p-q');return [c(document.body).backgroundColor,c(el).backgroundColor,c(document.body).color]})()"); ctx.close(); return r
    hexrgb = lambda h: 'rgb(%d, %d, %d)' % tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
    d = bg('dark'); l = bg('light'); dd = bg('light', 'dark'); ll = bg('dark', 'light')
    if d[0] != hexrgb('#202532') or d[1] != hexrgb('#272E3D'): return 'noche (sistema) sin colores de token: %s' % d
    if l[0] != hexrgb('#F6F1E7') or l[1] != hexrgb('#FBF8F1'): return 'dia sin colores de token: %s' % l
    if dd[0] != hexrgb('#202532'): return 'data-theme=dark no cambia: %s' % dd
    if ll[0] != hexrgb('#F6F1E7'): return 'data-theme=light no cambia: %s' % ll
def t_peso(b, base, f):
    n = os.path.getsize(f'{DIR[0]}/{f}.html')
    if n >= 2 * 1024 * 1024: return 'pesa %d bytes' % n
def t_contrato(b, base, f):
    t = open(f'{DIR[0]}/{f}.html', encoding='utf-8').read(); t = t[len(ESQ):-len('</body></html>')]
    if re.search(r'<\s*(html|head|body)\b', t, re.I): return 'trae html/head/body'
    if not t.startswith('<title>Por semana: opciones</title>'): return 'el titulo no esta arriba'
    if re.search(r'\b(alert|confirm|prompt)\s*\(|download\s*=|createObjectURL|<script[^>]+src=|https?://[^"\s]*\.(js|css)', t): return 'usa alert/confirm/descargas/recursos externos'
    if re.search(r'(?<![\w&#])#[0-9a-fA-F]{3,6}\b', t.split('</style>')[0].replace('&#', '')) is None: pass
    css = t.split('</style>')[0]
    hexes = set(h.upper() for h in re.findall(r'#[0-9a-fA-F]{6}\b', css))
    app = open(f'{SP}/maq-O/index.sinwebp.html', encoding='utf-8').read().split('*{box-sizing')[0]
    appx = set(h.upper() for h in re.findall(r'#[0-9a-fA-F]{6}\b', app))
    nuevos = hexes - appx
    if nuevos: return 'colores que no son de la app: %s' % sorted(nuevos)
    if 'overflow-x:scroll' in css: return 'scroll horizontal'
def t_recomendadas(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html')
    r = pg.evaluate("[...document.querySelectorAll('.p-opt')].filter(e=>e.querySelector('.p-tag.rec')).map(e=>'S'+e.dataset.q+e.dataset.c)")
    pre = pg.evaluate("document.querySelectorAll('.p-opt[data-on=\"1\"]').length"); ctx.close()
    if r != REC: return 'recomendadas: %s' % r
    if pre: return 'hay %d opciones preseleccionadas' % pre
def t_recordar(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html'); elegir_todas(pg); pg.reload(); pg.wait_for_timeout(300)
    r = pg.evaluate("[...document.querySelectorAll('.p-opt[data-on=\"1\"]')].map(e=>'S'+e.dataset.q+e.dataset.c)"); ctx.close()
    if r != ELEGIR: return 'al recargar quedó %s' % r
def t_sin_ls(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', antes="Object.defineProperty(window,'localStorage',{get(){throw new Error('SecurityError')}})")
    elegir_todas(pg); r = pg.evaluate("document.querySelectorAll('.p-opt[data-on=\"1\"]').length"); e = pg.errs; ctx.close()
    if e or r != 2: return 'sin localStorage: %d elegidas, errores %s' % (r, e[:1])

def t_cabe(b, base, f):
    t = open(f'{DIR[0]}/{f}.html', encoding='utf-8').read()
    L = re.findall(r'<li data-cabe data-w="(\d+)" data-min="([\d.]+)" data-clip="(\d+)">', t)
    if len(L) != 15: return 'hay %d mediciones de cabida, no 15 (5 opciones por 3 anchos)' % len(L)
    mal = [x for x in L if float(x[1]) < 14 or int(x[2]) > 0]
    if mal: return 'no cabe con 14 px o mas: %s' % mal[:3]
    if sorted(set(x[0] for x in L)) != ['320', '360', '390']: return 'faltan anchos: %s' % sorted(set(x[0] for x in L))
def t_matematica(b, base, f):
    import subprocess
    r = subprocess.run([sys.executable, '-I', f'{AQUI}/matematica.py', '--html', f'{DIR[0]}/{f}.html'], capture_output=True, text=True, env=dict(os.environ, SP=SP))
    if r.returncode != 0: return 'matematica.py: ' + ' | '.join(l.strip() for l in r.stdout.strip().split('\n')[-3:])[:200]
def t_s1d_pro(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html')
    tags = pg.evaluate("[...document.querySelectorAll('.p-opt[data-q=\"1\"][data-c=\"d\"] .p-tag')].map(e=>e.textContent)"); ctx.close()
    if not any('solo PRO' in x for x in tags): return 'S1d no dice que es solo PRO: %s' % tags
def t_arriba(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html')
    r = pg.evaluate("[...document.querySelectorAll('.p-top .p-why')].map(e=>e.textContent)"); ctx.close()
    if len(r) != 2 or 'O2c' not in r[0] or 'S1' not in r[1] or 'S2' not in r[1]: return 'arriba no hay dos lineas (por que O2c no cuadra, que se decide): %s' % [x[:30] for x in r]
def t_sin_modelos(b, base, f):
    t = open(f'{DIR[0]}/{f}.html', encoding='utf-8').read(); t = t[len(ESQ):-len('</body></html>')]
    t = re.sub(r'data:image/webp;base64,[A-Za-z0-9+/=]+', '', t)
    m = re.findall(r'Claude|ChatGPT|GPT|Anthropic|Sonnet|Opus|Haiku|Astra|Gemini|OpenAI', t)
    if m: return 'nombres de modelos o herramientas de IA: %s' % sorted(set(m))
def t_imagenes(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html')
    pg.evaluate("document.querySelectorAll('img').forEach(i=>{i.loading='eager'})"); pg.wait_for_timeout(700)
    r = pg.evaluate("[...document.querySelectorAll('img')].map(i=>[i.complete&&i.naturalWidth>0,i.alt.length>0])"); ctx.close()
    if len(r) != 12 or not all(x[0] and x[1] for x in r): return '%d imagenes (tienen que ser 12), con problema: %s' % (len(r), [i for i, x in enumerate(r) if not (x[0] and x[1])])
PRUEBAS = [('desborde', t_desborde), ('botones', t_botones), ('consola', t_consola), ('opciones', t_opciones), ('copiar', t_copiar), ('copiar_falla', t_copiar_falla),
           ('noche', t_noche), ('peso', t_peso), ('contrato', t_contrato), ('recomendadas', t_recomendadas), ('recordar', t_recordar), ('sin_ls', t_sin_ls), ('cabe', t_cabe), ('matematica', t_matematica), ('s1d_solo_pro', t_s1d_pro), ('dos_lineas_arriba', t_arriba), ('sin_nombres_de_modelos', t_sin_modelos), ('imagenes', t_imagenes)]

def sab(txt):
    j = lambda a, c: (lambda s: (s.count(a) >= 1 or (_ for _ in ()).throw(SystemExit('el sabotaje no encontro: ' + a)), s.replace(a, c, 1))[1])(txt)
    return {
     'desborde': j('<div class="p-wrap" id="top">', '<div class="p-wrap" id="top"><div style="width:600px;height:5px"></div>'),
     'botones': j('</style>', '.p-pick{min-height:30px!important;padding:2px!important}</style>'),
     'consola': j('<script>\n(function(){', '<script>throw new Error("roto a proposito")</script><script>\n(function(){'),
     'opciones': j("el.querySelector('.p-pick').addEventListener('click',function(){elegir(el)});", ''),
     'copiar': j("out.join(' \\u00b7 ')", "out.join(', ')"),
     'copiar_falla': j("function seleccionado(){sal.focus();sal.select();", "function seleccionado(){"),
     'noche': j('@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){', '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]):not(html){'),
     'peso': txt + '<!--' + 'x' * (2 * 1024 * 1024) + '-->',
     'contrato': '<html><body>' + txt,
     'recomendadas': j('<span class="p-tag rec">Recomendada</span>', ''),
     'recordar': j('function guardar(){ls(function(s){s.setItem(KEY,JSON.stringify(sel))})}', 'function guardar(){}'),
     'sin_ls': j('function ls(f){try{return f(window.localStorage)}catch(e){return null}}', 'function ls(f){return f(window.localStorage)}'),
     'cabe': j('data-min="14"', 'data-min="12"'),
     'matematica': j('data-m="S2a.caja">unos &#8353;7,000</span>', 'data-m="S2a.caja">unos &#8353;8,000</span>'),
     's1d_solo_pro': j('Choca con lo gratis: solo PRO', 'Ojo'),
     'dos_lineas_arriba': j('<p class="p-why">', '<p class="p-x">'),
     'sin_nombres_de_modelos': j('</header>', '<p>Hecho con Claude</p></header>'),
     'imagenes': j('data:image/webp;base64,', 'data:image/webp;base64,AAAA'),
    }

def main():
    d = tempfile.mkdtemp(prefix='porsem-'); DIR[0] = d
    bruto = open(A.html, encoding='utf-8').read()
    preparar(bruto, d, 'bueno')
    srv = servir(d); base = f'http://127.0.0.1:{srv.server_address[1]}'
    malas = 0
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        print('--- pagina buena')
        for nom, fn in PRUEBAS:
            r = fn(b, base, 'bueno'); print(('OK    ' if r is None else 'FALLA ') + nom + ('' if r is None else ': ' + r)); malas += r is not None
        if A.capturas:
            os.makedirs(A.capturas, exist_ok=True)
            for w in (320, 390):
                ctx, pg = pagina(b, f'{base}/bueno.html', w); elegir_todas(pg); pg.wait_for_timeout(2500); pg.screenshot(path=f'{A.capturas}/pag-{w}.png', full_page=True); ctx.close()
            ctx, pg = pagina(b, f'{base}/bueno.html', 390, 'dark'); pg.wait_for_timeout(2500); pg.screenshot(path=f'{A.capturas}/pag-noche.png', full_page=True); ctx.close()
        if not A.sin_sabotaje:
            print('--- sabotajes: cada prueba tiene que fallar con la pagina rota')
            S = sab(bruto); fn = dict(PRUEBAS)
            for nom, roto in S.items():
                preparar(roto, d, 'roto-' + nom)
                r = fn[nom](b, base, 'roto-' + nom)
                print(('VISTA FALLAR ' if r else 'NO FALLO     ') + nom + (': ' + r[:110] if r else '')); malas += r is None
        b.close()
    srv.shutdown(); shutil.rmtree(d, ignore_errors=True)
    print('RESULTADO:', 'todo bien' if not malas else '%d problemas' % malas); sys.exit(1 if malas else 0)
main()
