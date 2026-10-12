#!/usr/bin/env python3
# Pruebas de la página «Hoja del ingreso». Cada prueba se ve fallar una vez: después de la corrida buena el script
# rompe una copia a propósito (un sabotaje por prueba) y comprueba que la prueba que corresponde falla.
#   SP=... CHROME=... python probar.py [--html RUTA] [--sin-sabotaje] [--capturas CARPETA]
import os, sys, re, json, shutil, tempfile, threading, http.server, socketserver, argparse
sys.dont_write_bytecode = True
from playwright.sync_api import sync_playwright
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__))
SP = os.environ['SP']; CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
ap = argparse.ArgumentParser(); ap.add_argument('--html', default=f'{SP}/ingreso/pagina/index.html'); ap.add_argument('--sin-sabotaje', action='store_true'); ap.add_argument('--capturas', default=None)
A = ap.parse_args()
# el esqueleto que pone el visor al publicar (charset, viewport con viewport-fit=cover, reset chico)
ESQ = ('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
       '<style>:root{color-scheme:light;padding-top:env(safe-area-inset-top);padding-bottom:env(safe-area-inset-bottom)}body{margin:0;font:14px/1.4 system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style></head><body>')
DIR = [None]; KEYLS = 'hojaIngreso.v1'
C = json.load(open(f'{AQUI}/conteo.json', encoding='utf-8'))
# colores permitidos: los de los tokens de la app (los mismos que la página de preguntas de la maqueta O)
RAIZ = os.path.normpath(os.path.join(AQUI, '../../../..'))
HEX_APP = set(h.upper() for h in re.findall(r'#[0-9a-fA-F]{6}\b', open(f'{RAIZ}/docs/investigacion/2026-10-08/presupuesto-rediseno/preguntas-O/plantilla.html', encoding='utf-8').read().split('</style>')[0]))
SRC = open(f'{SP}/ingreso/maq-Oing/index.sinwebp.html', encoding='utf-8').read()
PARES = re.findall(r'\b(ing_\w+):"([^"]*)"', SRC); ES = dict(PARES[:len(PARES) // 2]); EN = dict(PARES[len(PARES) // 2:])

def servir(raiz):
    class Hd(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=raiz, **k)
        def log_message(s, *a): pass
    srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), Hd); srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv
def preparar(texto, d, nombre): open(f'{d}/{nombre}.html', 'w', encoding='utf-8').write(ESQ + texto + '</body></html>')
def pagina(b, url, w=390, tema='light', antes=None, permisos=False):
    ctx = b.new_context(viewport={'width': w, 'height': 800}, device_scale_factor=1, color_scheme=tema, permissions=['clipboard-read', 'clipboard-write'] if permisos else [])
    pg = ctx.new_page(); pg.errs = []; pg.set_default_timeout(5000)
    pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    pg.on('console', lambda m: pg.errs.append(m.text) if m.type == 'error' else None)
    pg.on('dialog', lambda d: (pg.errs.append('dialogo: ' + d.type), d.dismiss()))
    if antes: pg.add_init_script(antes)
    pg.goto(url); pg.wait_for_timeout(300); return ctx, pg
def elegir(pg, q, c): pg.locator(f'.p-opt[data-q="{q}"][data-c="{c}"] .p-pick').click()
def nota(pg, k, txt): pg.locator(f'#n-{k}').fill(txt)
def salida(pg): return pg.evaluate("document.getElementById('salida').value")

# ------------------------------------------------------------- pruebas: None o un texto de error
def t_desborde(b, base, f):
    for w in (320, 360, 390):
        ctx, pg = pagina(b, f'{base}/{f}.html', w)
        pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)"); pg.wait_for_timeout(150)
        r = pg.evaluate("""()=>{const W=innerWidth,bad=[];document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.right>W+1||r.left<-1))bad.push(e.tagName+'.'+e.className+' '+Math.round(r.left)+'..'+Math.round(r.right))});
          const m=document.querySelector('.p-wrap'),cs=getComputedStyle(m);return {sw:document.documentElement.scrollWidth,W,bad:bad.slice(0,4),gut:[parseFloat(cs.paddingLeft),parseFloat(cs.paddingRight)]}}""")
        ctx.close()
        if r['sw'] > r['W'] or r['bad']: return 'a %d px: scrollWidth %d, fuera: %s' % (w, r['sw'], r['bad'])
        if min(r['gut']) < 16: return 'a %d px el margen de los lados es %s (menos de 16)' % (w, r['gut'])
def t_botones(b, base, f):
    for w in (320, 390):
        ctx, pg = pagina(b, f'{base}/{f}.html', w)
        r = pg.evaluate("""()=>[...document.querySelectorAll('button,summary,textarea')].filter(e=>e.getClientRects().length).map(e=>{const r=e.getBoundingClientRect();return [e.className||e.tagName,Math.round(r.width),Math.round(r.height)]}).filter(x=>x[1]<44||x[2]<44)""")
        n = pg.evaluate("document.querySelectorAll('.p-pick').length"); ctx.close()
        if r or n != 6: return 'a %d px: botones chicos %s (botones de elegir: %d)' % (w, r[:3], n)
def t_letra(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', 390); pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
    r = pg.evaluate("""()=>{const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n,m=[];while(n=w.nextNode()){if(!n.textContent.trim())continue;const el=n.parentElement;if(!el||el.closest('script,style,title'))continue;const fs=parseFloat(getComputedStyle(el).fontSize);if(fs<13.99&&el.getClientRects().length)m.push(el.tagName+'.'+el.className+' '+fs)}return m.slice(0,4)}""")
    ctx.close()
    if r: return 'letra de menos de 14 px: %s' % r
def t_consola(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html'); elegir(pg, 'IN', 'b'); nota(pg, 'A', 'x'); pg.wait_for_timeout(200); e = pg.errs; ctx.close()
    if e: return 'consola: %s' % e[:2]
def t_imagenes(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html')
    pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true);document.querySelectorAll('img').forEach(i=>{i.loading='eager'})"); pg.evaluate("window.scrollTo(0,document.body.scrollHeight)"); pg.wait_for_timeout(900)
    r = pg.evaluate("[...document.querySelectorAll('img')].map(i=>[i.alt.slice(0,30),i.complete,i.naturalWidth])"); ctx.close()
    malas = [x for x in r if not x[1] or x[2] < 300]
    if len(r) != 11 or malas: return '%d imágenes (esperaba 11), rotas: %s' % (len(r), malas[:3])
def t_noche_al_tocar(b, base, f):
    # la captura de noche de cada opción está debajo de «De noche» y se ve solo al tocarlo
    ctx, pg = pagina(b, f'{base}/{f}.html')
    r = pg.evaluate("""()=>[...document.querySelectorAll('.p-opt[data-q="IN"]')].map(o=>{const d=[...o.querySelectorAll('details')].find(x=>/De noche/.test(x.querySelector('summary').textContent));if(!d)return 'sin «De noche»';const i=d.querySelector('img');return [/de noche/.test(i.alt),i.checkVisibility()]})""")
    pg.locator('.p-opt[data-c="a"] details summary', has_text='De noche').click(); pg.wait_for_timeout(150)
    vis = pg.evaluate("""[...document.querySelectorAll('.p-opt[data-c="a"][data-q="IN"] details')].find(x=>/De noche/.test(x.querySelector('summary').textContent)).querySelector('img').checkVisibility()"""); ctx.close()
    if r != [[True, False]] * 3 or not vis: return 'de noche: %s; al tocar se ve: %s' % (r, vis)
def t_opciones(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html'); malas = []
    for q, c in (('IN', 'a'), ('IN', 'b'), ('IN', 'c'), ('SAL', 'a'), ('SAL', 'b'), ('SAL', 'c')):
        elegir(pg, q, c)
        r = pg.evaluate("([q,c])=>{const e=document.querySelector('.p-opt[data-q=\"'+q+'\"][data-c=\"'+c+'\"]');return [e.dataset.on,e.querySelector('.p-pick').getAttribute('aria-checked'),document.querySelectorAll('.p-opt[data-q=\"'+q+'\"][data-on=\"1\"]').length]}", [q, c])
        if r != ['1', 'true', 1]: malas.append((q + c, r))
    cuenta = pg.evaluate("document.getElementById('cuenta').textContent"); ctx.close()
    if malas: return 'no se pueden elegir: %s' % malas[:3]
    if cuenta != '2 de 2 preguntas respondidas': return 'la cuenta dice %r' % cuenta
def t_recomendadas(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html')
    r = pg.evaluate("[...document.querySelectorAll('.p-opt')].filter(e=>e.querySelector('.p-tag.rec')).map(e=>e.dataset.q+e.dataset.c)")
    pre = pg.evaluate("document.querySelectorAll('.p-opt[data-on=\"1\"]').length")
    linea = pg.evaluate("[...document.querySelectorAll('.p-rec')].map(p=>p.textContent.slice(0,14))"); ctx.close()
    if r != ['INa', 'SALa']: return 'recomendadas: %s (esperaba A y «que salgan»)' % r
    if pre: return 'hay %d opciones elegidas de entrada' % pre
    if linea != ['Recomiendo A: ', 'Recomiendo que']: return 'la línea de recomendación: %s' % linea
def t_copiar(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', permisos=True)
    if pg.evaluate("document.getElementById('copiar').textContent") != 'Copiar mis respuestas (0)': ctx.close(); return 'sin nada, el botón dice otra cosa'
    pg.locator('#copiar').click(); pg.wait_for_timeout(200)
    if 'nada para copiar' not in pg.evaluate("document.getElementById('aviso').textContent"): ctx.close(); return 'sin nada, no avisa'
    elegir(pg, 'IN', 'b'); nota(pg, 'A', 'me gusta el 2 × 2'); nota(pg, 'C', 'primera línea\nsegunda'); nota(pg, 'B', '   '); elegir(pg, 'SAL', 'b'); nota(pg, 'SAL', 'el de diciembre me gusta')
    btn = pg.evaluate("document.getElementById('copiar').textContent")
    pg.locator('#copiar').click(); pg.wait_for_timeout(300)
    try: txt = pg.evaluate("navigator.clipboard.readText()")
    except Exception as e: ctx.close(); return 'no se pudo leer el portapapeles: %s' % str(e)[:80]
    ctx.close(); esp = ['Hoja del ingreso: B (monto grande y cajitas)', 'A — me gusta el 2 × 2', 'C — primera línea / segunda', 'Textos que salen: se quedan los dos — el de diciembre me gusta']
    if txt.split('\n') != esp: return 'lo copiado sale así: %r' % txt[:300]
    if btn != 'Copiar mis respuestas (4)': return 'el botón dice %r' % btn
def t_copiar_falla(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', antes="Object.defineProperty(navigator,'clipboard',{value:{writeText:()=>Promise.reject(new Error('no'))}})"); elegir(pg, 'IN', 'a'); nota(pg, 'B', 'algo escrito')
    pg.locator('#copiar').click(); pg.wait_for_timeout(400)
    r = pg.evaluate("(()=>{const s=document.getElementById('salida');return {act:document.activeElement===s,a:s.selectionStart,b:s.selectionEnd,n:s.value.length,msg:document.getElementById('aviso').textContent}})()"); ctx.close()
    if not (r['act'] and r['a'] == 0 and r['b'] == r['n'] and r['n'] > 10 and 'seleccionado' in r['msg']): return 'si falla copiar no queda seleccionado: %s' % r
def t_cajas(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html')
    r = pg.evaluate("""()=>{const t=[...document.querySelectorAll('textarea.p-nt')];return {ids:t.map(x=>x.id),sinlab:t.filter(x=>!document.querySelector('label[for="'+x.id+'"]')).map(x=>x.id),
      dentro:['A','B','C'].map(n=>!!document.querySelector('.p-opt[data-n="'+n+'"] #n-'+n)),fs:t.map(x=>parseFloat(getComputedStyle(x).fontSize)),alto:t.map(x=>x.getBoundingClientRect().height)}}"""); ctx.close()
    if r['ids'] != ['n-A', 'n-B', 'n-C', 'n-SAL'] or r['sinlab'] or not all(r['dentro']): return 'cajas: %s' % r
    if min(r['fs']) < 16 or min(r['alto']) < 60: return 'letra de la caja < 16 px (el iPhone hace zoom) o caja baja: %s %s' % (r['fs'], r['alto'])
def t_recordar(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html'); elegir(pg, 'IN', 'c'); nota(pg, 'B', 'con el monto más chico'); elegir(pg, 'SAL', 'c'); pg.reload(); pg.wait_for_timeout(300)
    r = pg.evaluate("({on:[...document.querySelectorAll('.p-opt[data-on=\"1\"]')].map(e=>e.dataset.q+e.dataset.c),b:document.getElementById('n-B').value})"); ctx.close()
    if r != {'on': ['INc', 'SALc'], 'b': 'con el monto más chico'}: return 'al recargar quedó %s' % r
def t_sin_ls(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', antes="Object.defineProperty(window,'localStorage',{get(){throw new Error('SecurityError')}})")
    elegir(pg, 'IN', 'a'); nota(pg, 'A', 'sin guardado'); r = pg.evaluate("document.querySelectorAll('.p-opt[data-on=\"1\"]').length"); e = pg.errs; s = salida(pg); ctx.close()
    if e or r != 1 or 'A — sin guardado' not in s: return 'sin localStorage: %d elegidas, errores %s, salida %r' % (r, e[:1], s)
def t_noche(b, base, f):
    def bg(tema, attr=None):
        ctx, pg = pagina(b, f'{base}/{f}.html', tema=tema)
        if attr: pg.evaluate("document.documentElement.setAttribute('data-theme','%s')" % attr)
        r = pg.evaluate("(()=>{const c=x=>getComputedStyle(x);return [c(document.body).backgroundColor,c(document.querySelector('.p-q')).backgroundColor,c(document.body).color]})()"); ctx.close(); return r
    hexrgb = lambda h: 'rgb(%d, %d, %d)' % tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
    d = bg('dark'); l = bg('light'); dd = bg('light', 'dark'); ll = bg('dark', 'light')
    if d[0] != hexrgb('#202532') or d[1] != hexrgb('#272E3D'): return 'noche (sistema) sin colores de token: %s' % d
    if l[0] != hexrgb('#F6F1E7') or l[1] != hexrgb('#FBF8F1'): return 'día sin colores de token: %s' % l
    if dd[0] != hexrgb('#202532'): return 'data-theme=dark no cambia: %s' % dd
    if ll[0] != hexrgb('#F6F1E7'): return 'data-theme=light no cambia: %s' % ll
def t_contrato(b, base, f):
    t = open(f'{DIR[0]}/{f}.html', encoding='utf-8').read(); t = t[len(ESQ):-len('</body></html>')]
    if re.search(r'<\s*(html|head|body)\b', t, re.I): return 'trae html/head/body'
    if not t.startswith('<title>Hoja del ingreso</title>'): return 'el título no está arriba o no es «Hoja del ingreso»'
    if re.search(r'\b(alert|confirm|prompt|print)\s*\(|download\s*=|createObjectURL|<script[^>]+src=|<link\b|https?://[^"\s]*\.(js|css)', t): return 'usa alert/confirm/descargas/recursos externos'
    if 'const WEBP' in t: return 'trae la línea WEBP'
    css = t.split('</style>')[0]; nuevos = set(h.upper() for h in re.findall(r'#[0-9a-fA-F]{6}\b', css)) - HEX_APP
    if nuevos: return 'colores que no son de la app: %s' % sorted(nuevos)
    if re.search(r'\(\?<[=!]', t): return 'lookbehind'
    if os.path.getsize(f'{DIR[0]}/{f}.html') > 3 * 1024 * 1024: return 'pesa más de 3 MB'
def t_conteo(b, base, f):
    # los números de la página son los de conteo.json (lo que midió medir.py), y cada variante tiene menos que hoy
    ctx, pg = pagina(b, f'{base}/{f}.html')
    r = pg.evaluate("[...document.querySelectorAll('.p-opt[data-q=\"IN\"] .p-cuenta:not(.p-alto)')].map(p=>p.textContent)"); hoy = pg.evaluate("document.querySelector('.p-q figcaption').textContent"); ctx.close()
    h = C['es/hoy']
    if f'{h["chars"]} caracteres y {h["words"]} palabras' not in hoy: return 'la captura de hoy dice %r' % hoy
    for v, txt in zip('abc', r):
        x = C[f'es/{v}']
        if not txt.startswith(f'{x["chars"]} caracteres y {x["words"]} palabras (hoy: {h["chars"]} y {h["words"]})'): return '%s dice %r' % (v, txt[:90])
        if not (x['chars'] < h['chars'] and x['words'] < h['words']): return '%s no tiene menos texto que hoy' % v
    if len(r) != 3: return 'hay %d conteos' % len(r)
def t_alto(b, base, f):
    # el alto de cada hoja a 390 que dice la página es el de su captura (entre 2), y el de hoy también
    alto = lambda n: Image.open(f'{AQUI}/imagenes/{n}.jpg').height // 2
    ctx, pg = pagina(b, f'{base}/{f}.html'); al = pg.evaluate("[...document.querySelectorAll('.p-opt[data-q=\"IN\"] .p-alto')].map(p=>p.textContent)"); ctx.close()
    esp = ['Alto de la hoja a 390: %d px (hoy %d).' % (alto(f'ing-{v}-dia'), alto('ing-hoy-dia')) for v in 'abc']
    if al != esp: return 'el alto dice %s; esperaba %s' % (al, esp)
def t_textos(b, base, f):
    # los textos nuevos de cada opción (español e inglés) son los del diccionario de la copia, y van marcados «Texto nuevo, lo aprueba Wilmer»
    ctx, pg = pagina(b, f'{base}/{f}.html')
    r = pg.evaluate("""()=>[...document.querySelectorAll('.p-opt[data-q="IN"]')].map(o=>{const d=[...o.querySelectorAll('details')].find(x=>x.querySelector('.p-tag.nuevo'));if(!d)return null;
       return {tag:d.querySelector('.p-sumt').textContent,li:[...d.querySelectorAll('.p-tx li')].map(l=>[l.querySelector('code').textContent,l.children[0].textContent,l.children[1].textContent])}})"""); ctx.close()
    if None in r: return 'una opción sin la lista de textos nuevos'
    ctx, pg = pagina(b, f'{base}/{f}.html'); pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
    w = pg.evaluate("({wil:/Wilmer/.test(document.body.innerText),lead:document.querySelector('.p-lead').textContent,hoy:document.querySelectorAll('[data-q=\"HOY\"],#n-HOY').length})"); ctx.close()
    if w['wil']: return 'la página habla de Wilmer en tercera persona (le habla de vos)'
    if 'A y B con cajitas; C con filas' not in w['lead']: return 'el párrafo de arriba dice %r' % w['lead'][:90]
    if w['hoy']: return 'sigue la pregunta de Hoy'
    for v, x in zip('abc', r):
        if x['tag'] != '%d frases nuevas las aprobás vos' % len(x['li']): return '%s: la marca dice %r' % (v, x['tag'])
        malos = [k for k, es, en in x['li'] if ES.get(k) != es or EN.get(k) != en]
        if malos or len(x['li']) < 9: return '%s: textos que no son los del diccionario: %s (%d)' % (v, malos[:3], len(x['li']))
SPEC = open(f'{RAIZ}/docs/HOMECOMING-v7-SPEC.md', encoding='utf-8').read().split('\n')
def t_salen(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html')
    r = pg.evaluate("""()=>{const q=document.getElementById('q2'),s=q&&q.closest('section');if(!s)return null;return {h:q.textContent,txt:s.innerText.replace(/\\s+/g,' '),ops:s.querySelectorAll('.p-opt[data-q="SAL"]').length,caja:!!s.querySelector('textarea#n-SAL'),lab:!!document.querySelector('label[for="n-SAL"]')}}"""); ctx.close()
    if not r: return 'no está el bloque de los textos que salen'
    if r['h'] != 'Textos que salen de la hoja: los aprobás vos' or r['ops'] != 3 or not r['caja'] or not r['lab']: return 'bloque: %s' % {k: r[k] for k in ('h', 'ops', 'caja', 'lab')}
    citas = [(513, 'Si lo que te entra cambia, poné lo de un mes flojo. Si tenés negocio, poné lo que sacás para la casa.'), (554, 'Diciembre también es para vivir.'), (554, 'La app sugiere, no ordena')]
    for n, frase in citas:
        if frase not in SPEC[n - 1]: return 'la línea %d del spec ya no dice %r' % (n, frase[:40])
        if 'línea %d' % n not in r['txt'] or frase not in r['txt']: return 'la página no cita la línea %d: %r' % (n, frase[:40])
    PX = dict(re.findall(r'\b(px_ob_h3(?:note|hint)):"([^"]*)"', SRC)[:2])
    for k in ('ob_h3note', 'ob_h3hint'):
        if PX.get('px_' + k, '¿?') not in r['txt'] or k not in r['txt']: return 'lo que sigue en la bienvenida no es el texto de la copia: %s %r' % (k, PX.get('px_' + k))
def t_barra(b, base, f):
    for w in (320, 390):
        ctx, pg = pagina(b, f'{base}/{f}.html', w); elegir(pg, 'IN', 'a'); malos = []
        for y in ('0', 'document.body.scrollHeight/2', 'document.body.scrollHeight'):
            pg.evaluate('window.scrollTo(0,%s)' % y); pg.wait_for_timeout(80)
            r = pg.evaluate("""()=>{const b=document.getElementById('barra'),r=b.getBoundingClientRect(),c=document.getElementById('copiar');return {pos:getComputedStyle(b).position,bottom:Math.round(r.bottom),H:innerHeight,txt:c.textContent}}""")
            if r['pos'] != 'fixed' or abs(r['bottom'] - r['H']) > 1 or r['txt'] != 'Copiar mis respuestas (1)': malos.append(r)
        pg.evaluate('window.scrollTo(0,document.body.scrollHeight)'); pg.wait_for_timeout(100)
        t = pg.evaluate("""()=>({barTop:Math.round(document.getElementById('barra').getBoundingClientRect().top),endBottom:Math.round(document.querySelector('.p-end').getBoundingClientRect().bottom)})"""); ctx.close()
        if malos: return 'a %d px la barra: %s' % (w, malos[0])
        if t['endBottom'] > t['barTop'] + 1: return 'a %d px la barra tapa el final: %s' % (w, t)

PRUEBAS = [('desborde', t_desborde), ('botones', t_botones), ('letra', t_letra), ('consola', t_consola), ('imagenes', t_imagenes), ('noche_al_tocar', t_noche_al_tocar),
           ('opciones', t_opciones), ('recomendadas', t_recomendadas), ('copiar', t_copiar), ('copiar_falla', t_copiar_falla), ('cajas', t_cajas), ('recordar', t_recordar),
           ('sin_ls', t_sin_ls), ('noche', t_noche), ('contrato', t_contrato), ('conteo', t_conteo), ('alto', t_alto), ('textos', t_textos), ('salen', t_salen), ('barra', t_barra)]

def sab(txt):
    def j(a, c, s=None):
        s = txt if s is None else s
        if a not in s: raise SystemExit('el sabotaje no encontró: ' + a[:60])
        return s.replace(a, c, 1)
    h = C['es/hoy']
    return {
     'desborde': j('<main>', '<main><div style="width:640px;height:5px"></div>'),
     'botones': j('</style>', '.p-pick{min-height:30px!important;padding:2px!important}</style>'),
     'letra': j('</style>', '.p-nota{font-size:12px}</style>'),
     'consola': j('<script>\n(function(){', '<script>throw new Error("roto a propósito")</script><script>\n(function(){'),
     'imagenes': j('src="imagenes/', 'src="imagenes/no-esta-') if 'src="imagenes/' in txt else j('src="data:image/jpeg;base64,', 'src="data:image/jpeg;base64,AAAA'),
     'noche_al_tocar': j('<details class="p-mas"><summary>De noche</summary>', '<details class="p-mas" open><summary>De noche</summary>', j('<details class="p-mas"><summary>De noche</summary>', '<details class="p-mas" open><summary>De noche</summary>')),
     'opciones': j("sel[el.getAttribute('data-q')]=el.getAttribute('data-c');", ''),
     'recomendadas': j('<span class="p-tag rec">Recomendada</span>', ''),
     'copiar': j("' \\u2014 '+t", "' - '+t"),
     'copiar_falla': j('sal.focus();sal.select();', ''),
     'cajas': j('<textarea class="p-nt" id="n-B"', '<input class="p-nt" id="n-B"'),
     'recordar': j('function guardar(){ls(', 'function guardar(){return;ls('),
     'sin_ls': j('function ls(f){try{return f(window.localStorage)}catch(e){return null}}', 'function ls(f){return f(window.localStorage)}'),
     'noche': j('@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){', '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]):not(html){'),
     'contrato': '<html><body>' + txt,
     'conteo': j('<b>%d</b> caracteres' % C['es/b']['chars'], '<b>%d</b> caracteres' % (C['es/b']['chars'] + 7)),
     'textos': j('<span class="en">' + EN['ing_quin'], '<span class="en">' + 'If paid twice a month, add both.'),
     'salen': j('Quincena: sum', 'Quincena, sum'),
     'alto': j('Alto de la hoja a 390: <b>%d</b>' % (Image.open(f'{AQUI}/imagenes/ing-b-dia.jpg').height // 2), 'Alto de la hoja a 390: <b>%d</b>' % (Image.open(f'{AQUI}/imagenes/ing-b-dia.jpg').height // 2 - 40)),
     'barra': j('.p-bar{position:fixed;', '.p-bar{position:static;'),
    }

def correr(fn, b, base, f):
    try: return fn(b, base, f)
    except Exception as e: return 'reventó: ' + str(e).split('\n')[0][:120]

def main():
    d = tempfile.mkdtemp(prefix='ing-'); DIR[0] = d
    bruto = open(A.html, encoding='utf-8').read(); preparar(bruto, d, 'bueno')
    im = os.path.join(os.path.dirname(os.path.abspath(A.html)), 'imagenes')   # la versión con las capturas aparte: imagenes/ al lado, servida por el mismo http
    if 'src="imagenes/' in bruto: os.symlink(im, f'{d}/imagenes')
    srv = servir(d); base = f'http://127.0.0.1:{srv.server_address[1]}'; malas = 0; vistas = 0
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        print('--- página buena')
        for nom, fn in PRUEBAS:
            r = correr(fn, b, base, 'bueno'); print(('OK    ' if r is None else 'FALLA ') + nom + ('' if r is None else ': ' + r)); malas += r is not None
        if A.capturas:
            os.makedirs(A.capturas, exist_ok=True)
            for w, tema in ((390, 'light'), (390, 'dark'), (320, 'light')):
                ctx, pg = pagina(b, f'{base}/bueno.html', w, tema); pg.evaluate("document.querySelectorAll('img').forEach(i=>{i.loading='eager'})"); pg.wait_for_timeout(600)
                pg.screenshot(path=f'{A.capturas}/pag-{w}-{tema}.png', full_page=True); ctx.close()
            ctx, pg = pagina(b, f'{base}/bueno.html', 1100); pg.evaluate("document.querySelectorAll('img').forEach(i=>{i.loading='eager'})"); pg.wait_for_timeout(600); pg.screenshot(path=f'{A.capturas}/pag-1100.png', full_page=True); ctx.close()
        if not A.sin_sabotaje:
            print('--- sabotajes: cada prueba tiene que fallar con la página rota')
            S = sab(bruto); fn = dict(PRUEBAS)
            for nom, roto in S.items():
                preparar(roto, d, 'roto-' + nom); r = correr(fn[nom], b, base, 'roto-' + nom)
                print(('VISTA FALLAR ' if r else 'NO FALLÓ     ') + nom + (': ' + r[:110] if r else '')); malas += r is None; vistas += bool(r)
        b.close()
    srv.shutdown(); shutil.rmtree(d, ignore_errors=True)
    print('PRUEBAS:', len(PRUEBAS), '| sabotajes vistos fallar:', vistas, 'de', len(PRUEBAS) if not A.sin_sabotaje else 0)
    print('RESULTADO:', 'todo bien' if not malas else '%d problemas' % malas); sys.exit(1 if malas else 0)
main()
