#!/usr/bin/env python3
# Pruebas de la página «El PRO, en opciones». Cada prueba se ve fallar una vez: después de la corrida buena el script rompe una copia a propósito
# (un sabotaje por prueba) y comprueba que la prueba que corresponde falla.
#   CHROME=... python3 probar.py [--dir CARPETA] [--sin-sabotaje] [--capturas CARPETA]     (CARPETA tiene index.html e img/)
import os, sys, re, json, shutil, tempfile, threading, http.server, socketserver, argparse
sys.dont_write_bytecode = True
from playwright.sync_api import sync_playwright
AQUI = os.path.dirname(os.path.abspath(__file__))
SP = os.environ.get('PROOP') or ('/tmp/claude-0/-home-user-Homecoming/21817c03-12c2-5ba5-803a-2edb769f21bb/scratchpad/pro-op' if not os.path.isdir(os.path.join(AQUI, 'maq-PF')) else AQUI)
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
ap = argparse.ArgumentParser(); ap.add_argument('--dir', default=f'{SP}/pagina'); ap.add_argument('--sin-sabotaje', action='store_true'); ap.add_argument('--capturas', default=None)
A = ap.parse_args()
# el esqueleto que pone el visor al publicar (charset, viewport con viewport-fit=cover, reset chico)
ESQ = ('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
       '<style>:root{color-scheme:light;padding-top:env(safe-area-inset-top);padding-bottom:env(safe-area-inset-bottom)}body{margin:0;font:14px/1.4 system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style></head><body>')
DIR = [None]; KEYLS = 'proOpciones.v1'
RAIZ = '/home/user/Homecoming'
HEX_APP = set(h.upper() for h in re.findall(r'#[0-9a-fA-F]{6}\b', open(f'{RAIZ}/docs/investigacion/2026-10-12/hoja-ingreso/plantilla.html', encoding='utf-8').read().split('</style>')[0]))
SRC = open(f'{SP}/maq-PF/index.sinwebp.html', encoding='utf-8').read()
PARES = re.findall(r'\b((?:pf|pay_int)_\w+):"((?:[^"\\]|\\.)*)"', SRC); ES = dict(PARES[:len(PARES) // 2]); EN = dict(PARES[len(PARES) // 2:])
ALTO = json.load(open(f'{SP}/salidas/pf-alto.json', encoding='utf-8'))
PREG = {'PF1': ['a', 'b', 'c'], 'PF2c': ['1', '2', '3'], 'PF2a': ['a', 'b'], 'PF2b': ['1', '2', '3'], 'PF3': ['a', 'b', 'c'], 'PF4': ['a', 'b', 'c']}
REC = ['PF1a', 'PF2c1', 'PF2aa', 'PF2b1', 'PF3a', 'PF4b']
CAJAS = ['n-PF1-a', 'n-PF1-b', 'n-PF1-c', 'n-PF2c-1', 'n-PF2c-2', 'n-PF2c-3', 'n-PF2a-a', 'n-PF2a-b', 'n-PF2b-1', 'n-PF2b-2', 'n-PF2b-3', 'n-PF3-a', 'n-PF3-b', 'n-PF3-c', 'n-PF4-a', 'n-PF4-b', 'n-PF4-c', 'n-PF6']
def servir(raiz):
    class Hd(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=raiz, **k)
        def log_message(s, *a): pass
    srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), Hd); srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv
def preparar(texto, d, nombre): open(f'{d}/{nombre}.html', 'w', encoding='utf-8').write(ESQ + texto + '</body></html>')
def pagina(b, url, w=390, tema='light', antes=None, permisos=False):
    ctx = b.new_context(viewport={'width': w, 'height': 800}, device_scale_factor=1, color_scheme=tema, permissions=['clipboard-read', 'clipboard-write'] if permisos else [])
    pg = ctx.new_page(); pg.errs = []; pg.externos = []; pg.set_default_timeout(8000)
    pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    pg.on('console', lambda m: pg.errs.append(m.text) if m.type == 'error' else None)
    pg.on('dialog', lambda d: (pg.errs.append('dialogo: ' + d.type), d.dismiss()))
    pg.on('request', lambda r: pg.externos.append(r.url) if not r.url.startswith(('http://127.0.0.1', 'data:', 'about:')) else None)
    if antes: pg.add_init_script(antes)
    pg.goto(url); pg.wait_for_timeout(300); return ctx, pg
def elegir(pg, q, c): pg.locator(f'.p-opt[data-q="{q}"][data-c="{c}"] .p-pick').click()
def nota(pg, k, txt):
    pg.evaluate("(k)=>{const t=document.getElementById(k);const d=t.closest('details');if(d)d.open=true}", k); pg.locator(f'#{k}').fill(txt)
def salida(pg): return pg.evaluate("document.getElementById('salida').value")
def abrir_todo(pg): pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)"); pg.wait_for_timeout(200)

# ------------------------------------------------------------- pruebas: None o un texto de error
def t_desborde(b, base, f):
    for w in (320, 360, 390):
        ctx, pg = pagina(b, f'{base}/{f}.html', w); abrir_todo(pg)
        r = pg.evaluate("""()=>{const W=innerWidth,bad=[];document.querySelectorAll('body *').forEach(e=>{if(e.closest('.p-scroll')&&!e.matches('.p-scroll'))return;const r=e.getBoundingClientRect();if(r.width&&(r.right>W+1||r.left<-1))bad.push(e.tagName+'.'+e.className+' '+Math.round(r.left)+'..'+Math.round(r.right))});
          const m=document.querySelector('.p-wrap'),cs=getComputedStyle(m);return {sw:document.documentElement.scrollWidth,W,bad:bad.slice(0,4),gut:[parseFloat(cs.paddingLeft),parseFloat(cs.paddingRight)]}}""")
        ctx.close()
        if r['sw'] > r['W'] or r['bad']: return 'a %d px: scrollWidth %d, fuera: %s' % (w, r['sw'], r['bad'])
        if min(r['gut']) < 16: return 'a %d px el margen de los lados es %s (menos de 16)' % (w, r['gut'])
def t_botones(b, base, f):
    for w in (320, 390):
        ctx, pg = pagina(b, f'{base}/{f}.html', w); abrir_todo(pg)
        r = pg.evaluate("""()=>[...document.querySelectorAll('button,summary,textarea')].filter(e=>e.getClientRects().length).map(e=>{const r=e.getBoundingClientRect();return [e.className||e.tagName,Math.round(r.width),Math.round(r.height)]}).filter(x=>x[1]<44||x[2]<44)""")
        n = pg.evaluate("document.querySelectorAll('.p-pick').length"); ctx.close()
        if r or n != 17: return 'a %d px: botones chicos %s (botones de elegir: %d, tienen que ser 17)' % (w, r[:3], n)
def t_letra(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', 390); abrir_todo(pg)
    r = pg.evaluate("""()=>{const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n,m=[];while(n=w.nextNode()){if(!n.textContent.trim())continue;const el=n.parentElement;if(!el||el.closest('script,style,title'))continue;const fs=parseFloat(getComputedStyle(el).fontSize);if(fs<13.99&&el.getClientRects().length)m.push(el.tagName+'.'+el.className+' '+fs)}return m.slice(0,4)}""")
    ctx.close()
    if r: return 'letra de menos de 14 px: %s' % r
def t_consola(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html'); elegir(pg, 'PF1', 'b'); nota(pg, 'n-PF1-a', 'x'); abrir_todo(pg); pg.wait_for_timeout(300); e = pg.errs; ctx.close()
    if e: return 'consola: %s' % e[:2]
def t_imagenes(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html'); abrir_todo(pg)
    pg.evaluate("document.querySelectorAll('img').forEach(i=>{i.loading='eager'})"); pg.evaluate("window.scrollTo(0,document.body.scrollHeight)"); pg.wait_for_timeout(1500)
    r = pg.evaluate("[...document.querySelectorAll('img')].map(i=>[i.getAttribute('src'),i.complete,i.naturalWidth])"); ext = pg.externos; ctx.close()
    malas = [x for x in r if not x[1] or x[2] < 300]; uniq = set(x[0] for x in r)
    if len(uniq) != 37 or malas: return '%d capturas distintas (esperaba 37), rotas: %s' % (len(uniq), malas[:3])
    if any(not x[0].startswith('img/') for x in r): return 'imágenes que no son archivos de img/: %s' % [x[0][:40] for x in r if not x[0].startswith('img/')][:2]
    if ext: return 'pide recursos de afuera: %s' % ext[:2]
def t_noche_al_tocar(b, base, f):
    # cada captura de noche está debajo de un «De noche» cerrado y se ve solo al tocarlo
    ctx, pg = pagina(b, f'{base}/{f}.html')
    r = pg.evaluate("""()=>[...document.querySelectorAll('img')].filter(i=>/-noche\\.jpg$/.test(i.getAttribute('src'))).map(i=>{const d=i.closest('details');return [!!d,i.checkVisibility()]})""")
    pg.locator('.p-opt[data-q="PF3"][data-c="a"] details summary', has_text='De noche').click(); pg.wait_for_timeout(150)
    vis = pg.evaluate("""document.querySelector('.p-opt[data-q="PF3"][data-c="a"] img[src$="pf3-a-noche.jpg"]').checkVisibility()"""); ctx.close()
    if not r or any(x != [True, False] for x in r) or not vis: return 'de noche: %s; al tocar se ve: %s' % (r[:4], vis)
def t_opciones(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html'); malas = []
    for q, ops in PREG.items():
        for c in ops:
            elegir(pg, q, c)
            r = pg.evaluate("([q,c])=>{const e=document.querySelector('.p-opt[data-q=\"'+q+'\"][data-c=\"'+c+'\"]');return [e.dataset.on,e.querySelector('.p-pick').getAttribute('aria-checked'),document.querySelectorAll('.p-opt[data-q=\"'+q+'\"][data-on=\"1\"]').length]}", [q, c])
            if r != ['1', 'true', 1]: malas.append((q + c, r))
    cuenta = pg.evaluate("document.getElementById('cuenta').textContent"); ctx.close()
    if malas: return 'no se pueden elegir: %s' % malas[:3]
    if cuenta != '6 de 6 preguntas respondidas': return 'la cuenta dice %r' % cuenta
def t_recomendadas(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html')
    r = pg.evaluate("[...document.querySelectorAll('.p-opt')].filter(e=>e.querySelector('.p-tag.rec')).map(e=>e.dataset.q+e.dataset.c)")
    pre = pg.evaluate("document.querySelectorAll('.p-opt[data-on=\"1\"]').length")
    linea = pg.evaluate("[...document.querySelectorAll('.p-rec b')].map(p=>p.textContent)"); ctx.close()
    if r != REC: return 'recomendadas: %s (esperaba %s)' % (r, REC)
    if pre: return 'hay %d opciones elegidas de entrada' % pre
    if linea != ['Recomiendo A:', 'Recomiendo 1 para la beta:', 'Recomiendo A:', 'Recomiendo 1:', 'Recomiendo A:', 'Recomiendo B']: return 'las líneas de recomendación: %s' % linea
def t_copiar(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', permisos=True)
    if pg.evaluate("document.getElementById('copiar').textContent") != 'Copiar mis respuestas (0)': ctx.close(); return 'sin nada, el botón dice otra cosa'
    pg.locator('#copiar').click(); pg.wait_for_timeout(200)
    if 'nada para copiar' not in pg.evaluate("document.getElementById('aviso').textContent"): ctx.close(); return 'sin nada, no avisa'
    elegir(pg, 'PF1', 'a'); nota(pg, 'n-PF1-a', 'me gusta la de Ajustes'); nota(pg, 'n-PF1-c', 'primera línea\nsegunda')
    elegir(pg, 'PF2c', '1'); nota(pg, 'n-PF2c-2', 'el buzón después'); elegir(pg, 'PF2a', 'a'); elegir(pg, 'PF2b', '1'); nota(pg, 'n-PF2b-1', 'con el sin grupo'); nota(pg, 'n-PF2b-3', '   ')
    elegir(pg, 'PF3', 'a'); elegir(pg, 'PF4', 'b'); nota(pg, 'n-PF6', 'perfecto así')
    btn = pg.evaluate("document.getElementById('copiar').textContent")
    pg.locator('#copiar').click(); pg.wait_for_timeout(300)
    try: txt = pg.evaluate("navigator.clipboard.readText()")
    except Exception as e: ctx.close(); return 'no se pudo leer el portapapeles: %s' % str(e)[:80]
    ctx.close(); esp = ['PF1: A — me gusta la de Ajustes', 'PF1 C — primera línea / segunda', 'PF2c: 1', 'PF2c 2 — el buzón después', 'PF2a: A', 'PF2b: 1 — con el sin grupo', 'PF3: A', 'PF4: B', 'PF6: — perfecto así']
    if txt.split('\n') != esp: return 'lo copiado sale así: %r' % txt[:400]
    if btn != 'Copiar mis respuestas (9)': return 'el botón dice %r' % btn
def t_copiar_falla(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', antes="Object.defineProperty(navigator,'clipboard',{value:{writeText:()=>Promise.reject(new Error('no'))}})"); elegir(pg, 'PF3', 'b'); nota(pg, 'n-PF3-b', 'algo escrito')
    pg.locator('#copiar').click(); pg.wait_for_timeout(400)
    r = pg.evaluate("(()=>{const s=document.getElementById('salida');return {act:document.activeElement===s,a:s.selectionStart,b:s.selectionEnd,n:s.value.length,msg:document.getElementById('aviso').textContent}})()"); ctx.close()
    if not (r['act'] and r['a'] == 0 and r['b'] == r['n'] and r['n'] > 10 and 'seleccionado' in r['msg']): return 'si falla copiar no queda seleccionado: %s' % r
def t_cajas(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html')
    r = pg.evaluate("""()=>{const t=[...document.querySelectorAll('textarea.p-nt')];return {ids:t.map(x=>x.id),sinlab:t.filter(x=>!document.querySelector('label[for="'+x.id+'"]')).map(x=>x.id),
      dentro:t.filter(x=>x.id!=='n-PF6').every(x=>{const o=x.closest('.p-opt');return o&&x.id==='n-'+o.dataset.q+'-'+o.dataset.c}),fs:t.map(x=>parseFloat(getComputedStyle(x).fontSize)),alto:t.map(x=>x.getBoundingClientRect().height)}}"""); ctx.close()
    if r['ids'] != CAJAS or r['sinlab'] or not r['dentro']: return 'cajas: %s' % {k: r[k] for k in ('ids', 'sinlab', 'dentro')}
    if min(r['fs']) < 16 or min(r['alto']) < 60: return 'letra de la caja < 16 px (el iPhone hace zoom) o caja baja: %s %s' % (r['fs'][:3], r['alto'][:3])
def t_recordar(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html'); elegir(pg, 'PF4', 'c'); nota(pg, 'n-PF4-c', 'la más corta'); elegir(pg, 'PF2b', '3'); nota(pg, 'n-PF6', 'ok'); pg.reload(); pg.wait_for_timeout(400)
    r = pg.evaluate("({on:[...document.querySelectorAll('.p-opt[data-on=\"1\"]')].map(e=>e.dataset.q+e.dataset.c),c:document.getElementById('n-PF4-c').value,s:document.getElementById('n-PF6').value,out:document.getElementById('salida').value})"); ctx.close()
    if r != {'on': ['PF2b3', 'PF4c'], 'c': 'la más corta', 's': 'ok', 'out': 'PF2b: 3\nPF4: C — la más corta\nPF6: — ok'}: return 'al recargar quedó %s' % r
def t_sin_ls(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', antes="Object.defineProperty(window,'localStorage',{get(){throw new Error('SecurityError')}})")
    elegir(pg, 'PF1', 'a'); nota(pg, 'n-PF1-a', 'sin guardado'); r = pg.evaluate("document.querySelectorAll('.p-opt[data-on=\"1\"]').length"); e = pg.errs; s = salida(pg); ctx.close()
    if e or r != 1 or 'PF1: A — sin guardado' not in s: return 'sin localStorage: %d elegidas, errores %s, salida %r' % (r, e[:1], s)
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
    if not t.startswith('<title>El PRO, en opciones</title>'): return 'el título no está arriba o no es «El PRO, en opciones»'
    if re.search(r'\b(alert|confirm|prompt|print)\s*\(|download\s*=|createObjectURL|<script[^>]+src=|<link\b|https?://', t): return 'usa alert/confirm/descargas/recursos de afuera'
    if 'const WEBP' in t or 'data:image' in t: return 'trae la línea WEBP o imágenes en base64'
    css = t.split('</style>')[0]; nuevos = set(h.upper() for h in re.findall(r'#[0-9a-fA-F]{6}\b', css)) - HEX_APP
    if nuevos: return 'colores que no son de la app: %s' % sorted(nuevos)
    if re.search(r'\(\?<[=!]', t): return 'lookbehind'
def t_peso(b, base, f):
    h = os.path.getsize(f'{DIR[0]}/{f}.html') - len(ESQ.encode()) - len('</body></html>')
    img = sum(os.path.getsize(os.path.join(A.dir, 'img', x)) for x in os.listdir(os.path.join(A.dir, 'img')))
    if h >= 200 * 1024: return 'el HTML pesa %d bytes (tope 200 KB)' % h
    if img > 4 * 1024 * 1024: return 'las capturas pesan %d bytes (tope 4 MB)' % img
def t_solo_lo_pedido(b, base, f):
    # la página trae solo lo del §2 del encargo: PF1, PF2 (2c, 2a y 2b), PF3, PF4 y PF6, con esas opciones y esas cajas; nada más que se elija
    ctx, pg = pagina(b, f'{base}/{f}.html')
    r = pg.evaluate("""()=>({sec:[...document.querySelectorAll('main > section.p-q')].map(s=>s.id),grupos:[...document.querySelectorAll('[role=radiogroup]')].map(g=>g.getAttribute('aria-label')),
       ops:[...document.querySelectorAll('.p-opt')].map(o=>o.dataset.q+o.dataset.c),wil:/Wilmer/.test(document.body.innerText),preg:[...document.querySelectorAll('main h2, main h3')].map(h=>h.textContent),
       otros:[...document.querySelectorAll('input,select,[contenteditable]')].length})"""); ctx.close()
    if r['sec'] != ['PF1', 'PF2', 'PF3', 'PF4', 'PF6']: return 'temas: %s' % r['sec']
    if r['grupos'] != ['PF1', 'PF2c', 'PF2a', 'PF2b', 'PF3', 'PF4']: return 'preguntas con opciones: %s' % r['grupos']
    if r['ops'] != [q + c for q, ops in PREG.items() for c in ops]: return 'opciones: %s' % r['ops']
    if r['otros']: return 'hay %d campos que no son cajas de comentario' % r['otros']
    if r['wil']: return 'la página dice «Wilmer» (le habla de vos)'
    if r['preg'] != ['Entrada al PRO', 'Lo gastado, sin «Gasto de hoy»', '2c · ¿Cómo llega el gasto?', '2a · ¿Cuenta de una o espera tu toque?', '2b · ¿Cómo se ve lo gastado en Tu plata?', '«Por quincena»', 'Tu plata más corta', '«Ya pagué»: las cajitas se llenan solas']: return 'títulos: %s' % r['preg']
def t_textos(b, base, f):
    # los textos nuevos de cada opción (español e inglés) son los del diccionario de la copia, con su clave
    ctx, pg = pagina(b, f'{base}/{f}.html')
    r = pg.evaluate("""()=>[...document.querySelectorAll('.p-tx li')].map(l=>[l.querySelector('code').textContent,l.children[0].textContent,l.children[1].textContent])""");
    m = pg.evaluate("[...document.querySelectorAll('.p-opt .p-sumt .p-tag.nuevo')].map(x=>x.closest('.p-sumt').textContent)"); ctx.close()
    malos = [k for k, es, en in r if ES.get(k) != es or EN.get(k) != en]
    if malos or len(r) < 40: return 'textos que no son los del diccionario: %s (%d en total)' % (malos[:3], len(r))
    if any(not x.endswith('las aprobás vos') for x in m): return 'la marca no dice «las aprobás vos»: %s' % m[:2]
def t_alto(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html')
    r = pg.evaluate("[...document.querySelectorAll('#PF4 .p-tabla tbody tr')].map(t=>[...t.children].map(c=>c.textContent))"); ctx.close()
    esp = {k: '{:,} px'.format(v['con_areas']['H']) for k, v in ALTO.items()}
    if [x[0] for x in r] != ['P de hoy', 'A', 'B', 'C'] or any(x[1] != esp[x[0]] for x in r): return 'los altos de la tabla: %s (medido: %s)' % (r, esp)
def t_barra(b, base, f):
    for w in (320, 390):
        ctx, pg = pagina(b, f'{base}/{f}.html', w); elegir(pg, 'PF1', 'a'); malos = []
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
           ('sin_ls', t_sin_ls), ('noche', t_noche), ('contrato', t_contrato), ('peso', t_peso), ('solo_lo_pedido', t_solo_lo_pedido), ('textos', t_textos), ('alto', t_alto), ('barra', t_barra)]

def sab(txt):
    def j(a, c, s=None):
        s = txt if s is None else s
        if a not in s: raise SystemExit('el sabotaje no encontró: ' + a[:60])
        return s.replace(a, c, 1)
    k0 = next(iter(ALTO)); h0 = '{:,} px'.format(ALTO['B']['con_areas']['H'])
    return {
     'desborde': j('<main>', '<main><div style="width:640px;height:5px"></div>'),
     'botones': j('</style>', '.p-pick{min-height:30px!important;padding:2px!important}</style>'),
     'letra': j('</style>', '.p-nota{font-size:12px}</style>'),
     'consola': j('<script>\n(function(){', '<script>throw new Error("roto a propósito")</script><script>\n(function(){'),
     'imagenes': j('src="img/pf3-b-dia.jpg"', 'src="img/no-esta.jpg"'),
     'noche_al_tocar': j('<details class="p-mas"><summary><span class="p-sumt">De noche</span>', '<details class="p-mas" open><summary><span class="p-sumt">De noche</span>'),
     'opciones': j("sel[el.getAttribute('data-q')]=el.getAttribute('data-c');", ''),
     'recomendadas': j('<span class="p-tag rec">Recomendada</span>', ''),
     'copiar': j("' \\u2014 '+ts", "' - '+ts"),
     'copiar_falla': j('sal.focus();sal.select();', ''),
     'cajas': j('<textarea class="p-nt" id="n-PF3-b"', '<input class="p-nt" id="n-PF3-b"'),
     'recordar': j('function guardar(){ls(', 'function guardar(){return;ls('),
     'sin_ls': j('function ls(f){try{return f(window.localStorage)}catch(e){return null}}', 'function ls(f){return f(window.localStorage)}'),
     'noche': j('@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){', '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]):not(html){'),
     'contrato': '<html><body>' + txt,
     'peso': j('</main>', '<!--' + 'x' * 160000 + '--></main>'),
     'solo_lo_pedido': j('<section class="p-q" id="PF6"', '<section class="p-q" id="PF5"><div class="p-opts" role="radiogroup" aria-label="PF5"><div class="p-opt" data-q="PF5" data-c="a" data-on="0"><button type="button" class="p-pick">Elijo A</button></div></div></section><section class="p-q" id="PF6"'),
     'textos': j('<span class="en">' + EN['pf_on'], '<span class="en">' + 'Activate PRO'),
     'alto': j('<td class="n">' + h0 + '</td>', '<td class="n">' + '{:,} px'.format(ALTO['B']['con_areas']['H'] - 40) + '</td>'),
     'barra': j('.p-bar{position:fixed;', '.p-bar{position:static;'),
    }

def correr(fn, b, base, f):
    try: return fn(b, base, f)
    except Exception as e: return 'reventó: ' + str(e).split('\n')[0][:160]

def main():
    d = tempfile.mkdtemp(prefix='pro-op-'); DIR[0] = d
    bruto = open(f'{A.dir}/index.html', encoding='utf-8').read(); preparar(bruto, d, 'bueno')
    os.symlink(os.path.abspath(f'{A.dir}/img'), f'{d}/img')
    srv = servir(d); base = f'http://127.0.0.1:{srv.server_address[1]}'; malas = 0; vistas = 0
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        print('--- página buena')
        for nom, fn in PRUEBAS:
            r = correr(fn, b, base, 'bueno'); print(('OK    ' if r is None else 'FALLA ') + nom + ('' if r is None else ': ' + r)); malas += r is not None
        if A.capturas:
            os.makedirs(A.capturas, exist_ok=True)
            for w, tema in ((390, 'light'), (390, 'dark'), (320, 'light')):
                ctx, pg = pagina(b, f'{base}/bueno.html', w, tema); pg.wait_for_timeout(1200)
                pg.screenshot(path=f'{A.capturas}/pag-{w}-{tema}.png', full_page=True); ctx.close()
            ctx, pg = pagina(b, f'{base}/bueno.html', 1100); pg.wait_for_timeout(1200); pg.screenshot(path=f'{A.capturas}/pag-1100.png', full_page=True); ctx.close()
        if not A.sin_sabotaje:
            print('--- sabotajes: cada prueba tiene que fallar con la página rota')
            S = sab(bruto); fn = dict(PRUEBAS)
            for nom, roto in S.items():
                preparar(roto, d, 'roto-' + nom); r = correr(fn[nom], b, base, 'roto-' + nom)
                print(('VISTA FALLAR ' if r else 'NO FALLÓ     ') + nom + (': ' + r[:120] if r else '')); malas += r is None; vistas += bool(r)
        b.close()
    srv.shutdown(); shutil.rmtree(d, ignore_errors=True)
    print('PRUEBAS:', len(PRUEBAS), '| sabotajes vistos fallar:', vistas, 'de', len(PRUEBAS) if not A.sin_sabotaje else 0)
    print('RESULTADO:', 'todo bien' if not malas else '%d problemas' % malas); sys.exit(1 if malas else 0)
main()
