#!/usr/bin/env python3
# Pruebas de la pagina «Lo que espera tu decision». Cada prueba se ve fallar una vez: despues de la corrida buena
# el script rompe una copia a proposito y comprueba que la prueba que corresponde falla.
#   SP=... CHROME=... python probar.py [--html RUTA] [--sin-sabotaje]
import os, sys, re, json, shutil, tempfile, threading, http.server, socketserver, argparse
sys.dont_write_bytecode = True
from playwright.sync_api import sync_playwright
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
RAIZ = os.path.normpath(os.path.join(AQUI, '../../../..'))
SP = os.environ['SP']; CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
ap = argparse.ArgumentParser(); ap.add_argument('--html', default=f'{SP}/pendientes-wilmer/index.html'); ap.add_argument('--sin-sabotaje', action='store_true'); ap.add_argument('--capturas', default=None)
A = ap.parse_args()
ESQ = ('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
       '<style>body{margin:0;font:14px/1.4 system-ui,sans-serif;background:#fafaf7}img{max-width:100%}</style></head><body>')
DIR = [None]
REF = 'origin/claude/dreamy-faraday-wt46rh'
import datos as D
HEX_APP = set(h.upper() for h in re.findall(r'#[0-9a-fA-F]{6}\b', open(f'{RAIZ}/docs/investigacion/2026-10-08/presupuesto-rediseno/preguntas-O/plantilla.html', encoding='utf-8').read().split('</style>')[0]))

def leer_fuente(arch):
    # archivo de esta rama, o de la otra (prefijo @otra:) leido con git show; None si no existe
    import subprocess
    if arch.startswith('@otra:'):
        r = subprocess.run(['git', '-C', RAIZ, 'show', f'{REF}:{arch[6:]}'], capture_output=True)
        return r.stdout.decode('utf-8') if r.returncode == 0 else None
    ruta = f'{RAIZ}/{arch}'
    return open(ruta, encoding='utf-8').read() if os.path.exists(ruta) else None

def servir(raiz):
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=raiz, **k)
        def log_message(s, *a): pass
    srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), H); srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv
def preparar(texto, d, nombre): open(f'{d}/{nombre}.html', 'w', encoding='utf-8').write(ESQ + texto + '</body></html>')
def pagina(b, url, w=390, tema='light', antes=None, permisos=False):
    ctx = b.new_context(viewport={'width': w, 'height': 800}, device_scale_factor=1, color_scheme=tema, permissions=['clipboard-read', 'clipboard-write'] if permisos else [])
    pg = ctx.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    pg.on('console', lambda m: pg.errs.append(m.text) if m.type == 'error' else None)
    pg.on('dialog', lambda d: (pg.errs.append('dialogo: ' + d.type), d.dismiss()))
    if antes: pg.add_init_script(antes)
    pg.goto(url); pg.wait_for_timeout(300); return ctx, pg
def codigos(pg): return pg.evaluate("[...document.querySelectorAll('.p-opt')].map(e=>e.dataset.q+e.dataset.c)")
def clic(pg, c): pg.locator('.p-opt[data-q="%s"][data-c="%s"] .p-pick' % (c[:-1], c[-1])).click()

# ------------------------------------------------------------- pruebas: None o un texto de error
def t_desborde(b, base, f):
    for w in (320, 360, 390):
        ctx, pg = pagina(b, f'{base}/{f}.html', w)
        r = pg.evaluate("""()=>{const W=innerWidth,bad=[];document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.right>W+1||r.left<-1))bad.push(e.tagName+'.'+e.className+' '+Math.round(r.left)+'..'+Math.round(r.right))});return {sw:document.documentElement.scrollWidth,W:W,bad:bad.slice(0,4)}}""")
        ctx.close()
        if r['sw'] > r['W'] or r['bad']: return 'a %d px: scrollWidth %d, fuera: %s' % (w, r['sw'], r['bad'])
def t_botones(b, base, f):
    for w in (320, 360, 390):
        ctx, pg = pagina(b, f'{base}/{f}.html', w)
        r = pg.evaluate("""()=>[...document.querySelectorAll('button,a')].map(e=>{const r=e.getBoundingClientRect();return [e.className||e.tagName,Math.round(r.width),Math.round(r.height)]}).filter(x=>x[1]<44||x[2]<44)""")
        n = pg.evaluate("document.querySelectorAll('button,a').length"); ctx.close()
        if r or n < 60: return 'a %d px: botones chicos %s (total %d)' % (w, r[:3], n)
def t_consola(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html'); clic(pg, codigos(pg)[0]); pg.locator('.p-tk').first.click(); pg.wait_for_timeout(200); e = pg.errs; ctx.close()
    if e: return 'consola: %s' % e[:2]
def t_imagenes(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html')
    pg.evaluate("document.querySelectorAll('img').forEach(i=>{i.loading='eager'})"); pg.evaluate("window.scrollTo(0,document.body.scrollHeight)"); pg.wait_for_timeout(900)
    r = pg.evaluate("[...document.querySelectorAll('img')].map(i=>[i.alt.slice(0,30),i.complete,i.naturalWidth])"); ctx.close()
    malas = [x for x in r if not x[1] or x[2] < 100]
    if len(r) < 10 or malas: return '%d imagenes, rotas: %s' % (len(r), malas[:3])
def t_opciones(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html'); malas = []; todas = codigos(pg)
    esperadas = sum(len(i['ops']) for i in D.ITEMS if i['k'] == 'q') + sum(3 if v[3] else 2 for v in D.VIEJAS)
    if len(todas) != esperadas: return 'hay %d opciones, esperaba %d' % (len(todas), esperadas)
    for c in todas:
        clic(pg, c)
        r = pg.evaluate("(c)=>{const e=document.querySelector('.p-opt[data-q=\"'+c[0]+'\"][data-c=\"'+c[1]+'\"]');return [e.dataset.on,e.querySelector('.p-pick').getAttribute('aria-checked'),[...document.querySelectorAll('.p-opt[data-q=\"'+c[0]+'\"][data-on=\"1\"]')].length]}", [c[:-1], c[-1]])
        if r != ['1', 'true', 1]: malas.append((c, r))
    ctx.close()
    if malas: return 'no se pueden elegir: %s' % malas[:3]
def t_copiar(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', permisos=True); clic(pg, 'W1a'); clic(pg, 'W2b'); clic(pg, 'W3c'); pg.locator('#copiar').click(); pg.wait_for_timeout(300)
    try: txt = pg.evaluate("navigator.clipboard.readText()")
    except Exception as e: ctx.close(); return 'no se pudo leer el portapapeles: %s' % str(e)[:80]
    ctx.close(); l = txt.split('\n')
    if l[0] != 'W1a · W2b · W3c' or not l[1].startswith('Sin elegir: W4 · W5') or 'W1 minúscula en las frases' not in txt: return 'lo copiado sale asi: %r' % txt[:200]
def t_copiar_falla(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', antes="Object.defineProperty(navigator,'clipboard',{value:{writeText:()=>Promise.reject(new Error('no'))}})"); clic(pg, 'W1a')
    pg.locator('#copiar').click(); pg.wait_for_timeout(400)
    r = pg.evaluate("(()=>{const s=document.getElementById('salida');return {act:document.activeElement===s,a:s.selectionStart,b:s.selectionEnd,n:s.value.length,msg:document.getElementById('aviso').textContent}})()"); ctx.close()
    if not (r['act'] and r['a'] == 0 and r['b'] == r['n'] and r['n'] > 10 and 'seleccionado' in r['msg']): return 'si falla copiar no queda seleccionado: %s' % r
def t_tareas(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', permisos=True); n = pg.evaluate("document.querySelectorAll('.p-tk').length")
    pg.locator('.p-tk').nth(0).click(); pg.locator('.p-tk').nth(2).click(); pg.reload(); pg.wait_for_timeout(300)
    est = pg.evaluate("[...document.querySelectorAll('.p-tk')].map(e=>e.getAttribute('aria-pressed'))"); salida = pg.evaluate("document.getElementById('salida').value"); ctx.close()
    if n != sum(1 for i in D.ITEMS if i['k'] == 't') + len(D.TAREAS_VIEJAS) or est[0] != 'true' or est[2] != 'true' or est[1] != 'false' or 'Tareas hechas: T1 · T3' not in salida: return 'tareas: %d, estados %s, salida %r' % (n, est[:4], salida[:120])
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
    if n >= 3 * 1024 * 1024: return 'pesa %d bytes' % n
def t_contrato(b, base, f):
    t = open(f'{DIR[0]}/{f}.html', encoding='utf-8').read(); t = t[len(ESQ):-len('</body></html>')]
    if re.search(r'<\s*(html|head|body)\b', t, re.I): return 'trae html/head/body'
    if not t.startswith('<title>Lo que espera tu decisi&#243;n</title>'): return 'el titulo no esta arriba'
    if re.search(r'\b(alert|confirm|prompt)\s*\(|download\s*=|createObjectURL|<script[^>]+src=|https?://[^"\s]*\.(js|css)', t): return 'usa alert/confirm/descargas/recursos externos'
    if 'const WEBP' in t: return 'trae la linea WEBP'
    css = t.split('</style>')[0]; nuevos = set(h.upper() for h in re.findall(r'#[0-9a-fA-F]{6}\b', css)) - HEX_APP
    if nuevos: return 'colores que no son de la app: %s' % sorted(nuevos)
    if 'overflow-x:scroll' in css: return 'scroll horizontal'
    if re.search(r'\(\?<[=!]', t): return 'lookbehind'
def t_recomendadas(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html')
    r = pg.evaluate("[...document.querySelectorAll('.p-opt')].filter(e=>e.querySelector('.p-tag.rec')).map(e=>e.dataset.q+e.dataset.c)")
    pre = pg.evaluate("document.querySelectorAll('.p-opt[data-on=\"1\"]').length"); ctx.close()
    esperadas = sum(1 for i in D.ITEMS if i['k'] == 'q' for o in i['ops'] if o[3]) + sum(1 for v in D.VIEJAS if v[3])
    if len(r) != esperadas: return 'recomendadas: %d, esperaba %d (%s)' % (len(r), esperadas, r[:4])
    if pre: return 'hay %d opciones preseleccionadas' % pre
def t_recordar(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html'); clic(pg, 'W1b'); clic(pg, 'W5c'); pg.reload(); pg.wait_for_timeout(300)
    r = pg.evaluate("[...document.querySelectorAll('.p-opt[data-on=\"1\"]')].map(e=>e.dataset.q+e.dataset.c)"); ctx.close()
    if r != ['W1b', 'W5c']: return 'al recargar quedó %s' % r
def t_sin_ls(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', antes="Object.defineProperty(window,'localStorage',{get(){throw new Error('SecurityError')}})")
    clic(pg, 'W1a'); pg.locator('.p-tk').first.click(); r = pg.evaluate("document.querySelectorAll('.p-opt[data-on=\"1\"]').length"); e = pg.errs; ctx.close()
    if e or r != 1: return 'sin localStorage: %d elegidas, errores %s' % (r, e[:1])
def t_fuentes(b, base, f):
    # cada frase de cada fuente tiene que estar en su archivo, y cada fuente tiene que aparecer en la pagina
    malas = []; pag = open(f'{DIR[0]}/{f}.html', encoding='utf-8').read()
    tods = [s for i in D.ITEMS for s in i['src']] + [s for v in D.VIEJAS for s in v[4]] + [s for x in D.TAREAS_VIEJAS for s in x[2]]
    for arch, frase in tods:
        txt = leer_fuente(arch)
        if txt is None: malas.append(('no existe', arch)); continue
        if frase not in txt: malas.append((arch, frase[:50]))
    if malas: return 'fuentes que no cuadran: %s' % malas[:3]
    if pag.count('Fuente:') < len(D.ITEMS) + len(D.VIEJAS): return 'faltan rotulos de fuente en la pagina'
def t_lista(b, base, f):
    lm = open(f'{AQUI}/lista.md', encoding='utf-8').read(); ctx, pg = pagina(b, f'{base}/{f}.html')
    ws = set(re.findall(r'\*\*([WN][\w-]*)\*\*', lm)); ts = set(re.findall(r'\*\*([TX]\d+)\*\*', lm))
    pw = set(pg.evaluate("[...new Set([...document.querySelectorAll('.p-opt')].map(e=>e.dataset.q))]")); pt = set(pg.evaluate("[...document.querySelectorAll('.p-tk')].map(e=>e.dataset.t)")); ctx.close()
    if ws != pw or ts != pt: return 'lista.md y la pagina no coinciden: %s %s' % (sorted(ws ^ pw)[:4], sorted(ts ^ pt)[:4])

def t_libro(b, base, f):
    # DECISIONES.md es la fuente unica: todo codigo de la pagina tiene su fila; las contestadas tienen fila y no estan en la pagina; los codigos de las viejas no se renumeran
    L = open(f'{RAIZ}/docs/DECISIONES.md', encoding='utf-8').read(); ctx, pg = pagina(b, f'{base}/{f}.html')
    cods = set(pg.evaluate("[...new Set([...document.querySelectorAll('.p-opt')].map(e=>e.dataset.q))]")) | set(pg.evaluate("[...document.querySelectorAll('.p-tk')].map(e=>e.dataset.t)")); ctx.close()
    sin = sorted(c for c in cods if ('| %s |' % c) not in L and ('| %sa |' % c) not in L)
    if sin: return 'codigos de la pagina sin fila en DECISIONES.md: %s' % sin[:5]
    faltan = [c for c in D.RESUELTAS if ('| %s |' % c) not in L]
    if faltan: return 'contestadas sin fila en DECISIONES.md: %s' % faltan[:5]
    if cods & set(D.RESUELTAS): return 'la pagina trae preguntas ya contestadas: %s' % sorted(cods & set(D.RESUELTAS))[:5]
    viejas = sorted(c for c in cods if c.startswith('W') and int(c[1:]) >= 24)
    if viejas != sorted(D.VIEJAS_COD): return 'codigos de las viejas renumerados: %s' % viejas[:4]
PRUEBAS = [('desborde', t_desborde), ('botones', t_botones), ('consola', t_consola), ('imagenes', t_imagenes), ('opciones', t_opciones), ('copiar', t_copiar), ('copiar_falla', t_copiar_falla),
           ('tareas', t_tareas), ('noche', t_noche), ('peso', t_peso), ('contrato', t_contrato), ('recomendadas', t_recomendadas), ('recordar', t_recordar), ('sin_ls', t_sin_ls), ('fuentes', t_fuentes), ('lista', t_lista), ('libro', t_libro)]

def sab(txt):
    j = lambda a, c: (lambda s: (s.count(a) >= 1 or (_ for _ in ()).throw(SystemExit('el sabotaje no encontro: ' + a)), s.replace(a, c, 1))[1])(txt)
    return {
     'desborde': j('<div class="p-wrap" id="top">', '<div class="p-wrap" id="top"><div style="width:600px;height:5px"></div>'),
     'botones': j('</style>', '.p-pick{min-height:30px!important;padding:2px!important}</style>'),
     'consola': j('<script>\n(function(){', '<script>throw new Error("roto a proposito")</script><script>\n(function(){'),
     'imagenes': j('<img class="p-shot2" src="data:image/webp;base64,', '<img class="p-shot2" src="data:image/webp;base64,AAAA'),
     'opciones': j("el.querySelector('.p-pick').addEventListener('click',function(){sel[el.getAttribute('data-q')]=el.getAttribute('data-c');guardar();pintar()});", ''),
     'copiar': j("out.join(' \\u00b7 ')", "out.join(', ')"),
     'copiar_falla': j("function seleccionado(){sal.focus();sal.select();", "function seleccionado(){"),
     'tareas': j("if(done[k])delete done[k];else done[k]=true;guardar();", "if(done[k])delete done[k];else done[k]=true;"),
     'noche': j('@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){', '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]):not(html){'),
     'peso': txt + '<!--' + 'x' * (3 * 1024 * 1024) + '-->',
     'contrato': '<html><body>' + txt,
     'recomendadas': j('<span class="p-tag rec">Recomendada</span>', ''),
     'recordar': j('function guardar(){ls(function(s){s.setItem(KEY,JSON.stringify({s:sel,t:done}))})}', 'function guardar(){}'),
     'sin_ls': j('function ls(f){try{return f(window.localStorage)}catch(e){return null}}', 'function ls(f){return f(window.localStorage)}'),
     'fuentes': txt.replace('Fuente: ', 'Fuente '),
     'lista': j('data-q="W2" data-c="a"', 'data-q="W2x" data-c="a"'),
     'libro': j('data-q="W34" data-c="a"', 'data-q="W24" data-c="a"'),
    }

def main():
    d = tempfile.mkdtemp(prefix='pend-'); DIR[0] = d
    bruto = open(A.html, encoding='utf-8').read(); preparar(bruto, d, 'bueno')
    srv = servir(d); base = f'http://127.0.0.1:{srv.server_address[1]}'; malas = 0
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        print('--- pagina buena')
        for nom, fn in PRUEBAS:
            r = fn(b, base, 'bueno'); print(('OK    ' if r is None else 'FALLA ') + nom + ('' if r is None else ': ' + r)); malas += r is not None
        if A.capturas:
            os.makedirs(A.capturas, exist_ok=True)
            for w in (320, 390):
                ctx, pg = pagina(b, f'{base}/bueno.html', w); pg.evaluate("document.querySelectorAll('img').forEach(i=>{i.loading='eager'})"); pg.wait_for_timeout(500); pg.screenshot(path=f'{A.capturas}/pag-{w}.png', full_page=True); ctx.close()
            ctx, pg = pagina(b, f'{base}/bueno.html', 390, 'dark'); pg.screenshot(path=f'{A.capturas}/pag-noche.png'); ctx.close()
        if not A.sin_sabotaje:
            print('--- sabotajes: cada prueba tiene que fallar con la pagina rota')
            S = sab(bruto); fn = dict(PRUEBAS)
            for nom, roto in S.items():
                preparar(roto, d, 'roto-' + nom); r = fn[nom](b, base, 'roto-' + nom)
                print(('VISTA FALLAR ' if r else 'NO FALLO     ') + nom + (': ' + r[:110] if r else '')); malas += r is None
        b.close()
    srv.shutdown(); shutil.rmtree(d, ignore_errors=True)
    print('RESULTADO:', 'todo bien' if not malas else '%d problemas' % malas); sys.exit(1 if malas else 0)
main()
