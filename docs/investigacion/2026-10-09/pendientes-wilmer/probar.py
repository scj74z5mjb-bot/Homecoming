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
ap = argparse.ArgumentParser(); ap.add_argument('--html', default=f'{SP}/pendientes-wilmer/index.html'); ap.add_argument('--sin-sabotaje', action='store_true'); ap.add_argument('--capturas', default=None); ap.add_argument('--antes', default=f'{SP}/pendientes-wilmer/index.antes.html')
A = ap.parse_args()
ESQ = ('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
       '<style>body{margin:0;font:14px/1.4 system-ui,sans-serif;background:#fafaf7}img{max-width:100%}</style></head><body>')
DIR = [None]
REF = 'origin/claude/dreamy-faraday-wt46rh'
import datos as D
KEYLS = 'pendientesWilmer.v1'
def codigos_q():
    # codigo de cada pregunta de ITEMS (misma numeracion que build.py), sin tocar D.ITEMS
    wn = 0; r = []
    for it in D.ITEMS:
        if it['k'] == 'q':
            if 'code' in it: c = it['code']
            else: wn += 1; c = 'W%d' % wn
            r.append((c, it))
    return r
def faltan_esperadas():
    # preguntas sin contestar por grupo (las contestadas no cuentan) y tareas
    f = {}
    for c, it in codigos_q():
        if c not in D.YA: f[it['g']] = f.get(it['g'], 0) + 1
    f['v'] = len(D.VIEJAS)
    f['t'] = sum(1 for i in D.ITEMS if i['k'] == 't') + len(D.TAREAS_VIEJAS)
    return f
def estado(pg): return pg.evaluate("JSON.parse(localStorage.getItem('%s')||'null')" % KEYLS)
def nota(pg, c, txt):
    pg.evaluate("(q)=>{const d=document.getElementById(q);if(d&&d.tagName==='DETAILS')d.open=true}", c)
    pg.locator('#n-%s' % c).fill(txt)
def abrir(pg, c): pg.locator('#%s > summary' % c).click(); pg.wait_for_timeout(80)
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
    pg = ctx.new_page(); pg.errs = []; pg.set_default_timeout(5000)
    pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    pg.on('console', lambda m: pg.errs.append(m.text) if m.type == 'error' else None)
    pg.on('dialog', lambda d: (pg.errs.append('dialogo: ' + d.type), d.dismiss()))
    if antes: pg.add_init_script(antes)
    pg.goto(url); pg.wait_for_timeout(300); return ctx, pg
def codigos(pg): return pg.evaluate("[...document.querySelectorAll('.p-opt')].map(e=>e.dataset.q+e.dataset.c)")
def clic(pg, c):
    # las contestadas estan plegadas: se despliegan antes de elegir (que no se puedan elegir plegadas lo prueba t_contestadas)
    pg.evaluate("(q)=>{const d=document.getElementById(q);if(d&&d.tagName==='DETAILS')d.open=true}", c[:-1])
    pg.locator('.p-opt[data-q="%s"][data-c="%s"] .p-pick' % (c[:-1], c[-1])).click()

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
        r = pg.evaluate("""()=>[...document.querySelectorAll('button,a,summary,textarea')].filter(e=>e.getClientRects().length).map(e=>{const r=e.getBoundingClientRect();return [e.className||e.tagName,Math.round(r.width),Math.round(r.height)]}).filter(x=>x[1]<44||x[2]<44)""")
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
    ctx, pg = pagina(b, f'{base}/{f}.html', permisos=True)
    if pg.evaluate("document.getElementById('copiar').textContent") != 'Copiar mis respuestas (0)': ctx.close(); return 'sin nada, el boton dice otra cosa'
    pg.locator('#copiar').click(); pg.wait_for_timeout(200)
    if 'nada para copiar' not in pg.evaluate("document.getElementById('aviso').textContent"): ctx.close(); return 'sin nada, no avisa'
    clic(pg, 'W3b'); nota(pg, 'W3', 'prefiero «Todo cuenta»'); nota(pg, 'W2', 'primera línea\nsegunda'); nota(pg, 'W1', '   ')
    pg.locator('#T1 .p-tk').click(); nota(pg, 'T1', 'ya lo hablé'); clic(pg, 'W5a'); pg.locator('.p-tk').nth(1).click()
    btn = pg.evaluate("document.getElementById('copiar').textContent")
    pg.locator('#copiar').click(); pg.wait_for_timeout(300)
    try: txt = pg.evaluate("navigator.clipboard.readText()")
    except Exception as e: ctx.close(); return 'no se pudo leer el portapapeles: %s' % str(e)[:80]
    ctx.close(); esp = ['W2 — primera línea / segunda', 'W3 b — prefiero «Todo cuenta»', 'W5 a', 'T1 hecho — ya lo hablé', 'T2 hecho']
    if txt.split('\n') != esp: return 'lo copiado sale asi: %r' % txt[:300]
    if btn != 'Copiar mis respuestas (5)': return 'el boton dice %r' % btn
def t_copiar_ya(b, base, f):
    # una eleccion vieja en una contestada no se copia; si la volves a elegir (despues de desplegar) o escribis, si
    antes = "try{if(!localStorage.getItem('%s'))localStorage.setItem('%s',JSON.stringify({s:{W14:'b',W17:'c'},t:{}}))}catch(e){}" % (KEYLS, KEYLS)
    ctx, pg = pagina(b, f'{base}/{f}.html', antes=antes, permisos=True)
    s0 = pg.evaluate("document.getElementById('salida').value"); on0 = pg.evaluate("document.querySelectorAll('#W14 [data-on=\"1\"]').length")
    nota(pg, 'W14', 'solo una nota'); s1 = pg.evaluate("document.getElementById('salida').value")
    abrir(pg, 'W14'); clic(pg, 'W14a'); s2 = pg.evaluate("document.getElementById('salida').value"); ctx.close()
    if s0 != '' or on0: return 'una eleccion vieja de una contestada sale copiada o marcada: %r, marcadas %d' % (s0, on0)
    if s1 != 'W14 — solo una nota': return 'solo la nota: %r' % s1
    if s2 != 'W14 a — solo una nota': return 'despues de elegir: %r' % s2
def t_copiar_falla(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', antes="Object.defineProperty(navigator,'clipboard',{value:{writeText:()=>Promise.reject(new Error('no'))}})"); clic(pg, 'W1a'); nota(pg, 'W2', 'algo escrito')
    pg.locator('#copiar').click(); pg.wait_for_timeout(400)
    r = pg.evaluate("(()=>{const s=document.getElementById('salida');return {act:document.activeElement===s,a:s.selectionStart,b:s.selectionEnd,n:s.value.length,msg:document.getElementById('aviso').textContent}})()"); ctx.close()
    if not (r['act'] and r['a'] == 0 and r['b'] == r['n'] and r['n'] > 10 and 'seleccionado' in r['msg']): return 'si falla copiar no queda seleccionado: %s' % r
def t_tareas(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', permisos=True); n = pg.evaluate("document.querySelectorAll('.p-tk').length")
    pg.locator('.p-tk').nth(0).click(); pg.locator('.p-tk').nth(2).click(); pg.reload(); pg.wait_for_timeout(300)
    est = pg.evaluate("[...document.querySelectorAll('.p-tk')].map(e=>e.getAttribute('aria-pressed'))"); salida = pg.evaluate("document.getElementById('salida').value"); ctx.close()
    if n != sum(1 for i in D.ITEMS if i['k'] == 't') + len(D.TAREAS_VIEJAS) or est[0] != 'true' or est[2] != 'true' or est[1] != 'false' or salida != 'T1 hecho\nT3 hecho': return 'tareas: %d, estados %s, salida %r' % (n, est[:4], salida[:120])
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
    clic(pg, 'W1a'); nota(pg, 'W2', 'escribo sin guardado'); pg.locator('.p-tk').first.click(); r = pg.evaluate("document.querySelectorAll('.p-opt[data-on=\"1\"]').length"); e = pg.errs; sal = pg.evaluate("document.getElementById('salida').value"); ctx.close()
    if e or r != 1 or 'W2 — escribo' not in sal: return 'sin localStorage: %d elegidas, errores %s' % (r, e[:1])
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
    pw = set(pg.evaluate("[...new Set([...document.querySelectorAll('.p-opt')].map(e=>e.dataset.q))]")) | set(pg.evaluate("[...document.querySelectorAll('details[data-ya]')].map(e=>e.id).filter(c=>/^[WN]/.test(c))")); pt = set(pg.evaluate("[...document.querySelectorAll('.p-tk')].map(e=>e.dataset.t)")); ctx.close()
    if ws != pw or ts != pt: return 'lista.md y la pagina no coinciden: %s %s' % (sorted(ws ^ pw)[:4], sorted(ts ^ pt)[:4])

def t_libro(b, base, f):
    # DECISIONES.md es la fuente unica: todo codigo de la pagina tiene su fila; las contestadas tienen fila y no estan en la pagina; los codigos de las viejas no se renumeran
    L = open(f'{RAIZ}/docs/DECISIONES.md', encoding='utf-8').read(); ctx, pg = pagina(b, f'{base}/{f}.html')
    cods = set(pg.evaluate("[...new Set([...document.querySelectorAll('.p-opt')].map(e=>e.dataset.q))]")) | set(pg.evaluate("[...document.querySelectorAll('.p-tk')].map(e=>e.dataset.t)")); ctx.close()
    sin = sorted(c for c in cods if ('| %s |' % c) not in L and ('| %sa |' % c) not in L)
    if sin: return 'codigos de la pagina sin fila en DECISIONES.md: %s' % sin[:5]
    faltan = [c for c in D.RESUELTAS if ('| %s |' % c) not in L]
    if faltan: return 'contestadas sin fila en DECISIONES.md: %s' % faltan[:5]
    if cods & set(D.RESUELTAS): return 'las contestadas del otro chat traen opciones para elegir: %s' % sorted(cods & set(D.RESUELTAS))[:5]
    ya = dict(D.YA); ya.update({i['code']: i['ya'] for i in D.ITEMS if i['k'] == 'c'})
    for c, yy in ya.items():
        fecha, resp, frase = yy[:3]
        fila = [l for l in L.split('\n') if l.startswith('| %s |' % c)]
        if not fila: return 'contestada %s sin fila en DECISIONES.md' % c
        if fila[0].split('|')[3].strip() in ('abierta', 'en pausa'): return '%s figura como %s en el libro' % (c, fila[0].split('|')[3].strip())
        if frase not in fila[0]: return 'la respuesta de %s no esta en su fila del libro: %r' % (c, frase[:50])
    ctx, pg = pagina(b, f'{base}/{f}.html'); plegadas = pg.evaluate("[...document.querySelectorAll('details[data-ya]')].map(e=>e.id+(e.open?'!':'')+'|'+(e.querySelector('.p-tag.ya')||{}).textContent)"); ctx.close()
    esperadas = sorted('%s|%s' % (c, yy[3] if len(yy) > 3 else 'Contestada el ' + yy[0]) for c, yy in ya.items())
    if sorted(plegadas) != esperadas: return 'contestadas plegadas en la pagina: %s; esperaba %s' % (sorted(plegadas)[:3], esperadas[:3])
    viejas = sorted(c for c in cods if c.startswith('W') and int(c[1:]) >= 24)
    if viejas != sorted(D.VIEJAS_COD): return 'codigos de las viejas renumerados: %s' % viejas[:4]
def t_cajas(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html')
    r = pg.evaluate("""()=>{const S=[...document.querySelectorAll('[data-code]')],mal=[];
      S.forEach(s=>{const t=s.querySelectorAll('textarea.p-nt');if(t.length!==1){mal.push(s.dataset.code+':'+t.length);return}
        const x=t[0];if(x.rows<2)mal.push(s.dataset.code+' rows '+x.rows);
        const o=s.querySelector('.p-opts,.p-tk');if(o&&!(o.compareDocumentPosition(x)&Node.DOCUMENT_POSITION_FOLLOWING))mal.push(s.dataset.code+' antes de las opciones');
        if(!document.querySelector('label[for="'+x.id+'"]'))mal.push(s.dataset.code+' sin label')});
      const w=document.getElementById('n-W1');return {n:S.length,mal:mal.slice(0,5),total:document.querySelectorAll('textarea').length-1,alto:w.getBoundingClientRect().height,fs:parseFloat(getComputedStyle(w).fontSize)}}""")
    ctx.close()
    esp = sum(1 for i in D.ITEMS if i['k'] in ('q', 't', 'c')) + len(D.VIEJAS) + len(D.TAREAS_VIEJAS)
    if r['n'] != esp or r['total'] != esp or r['mal']: return 'cajas: %d secciones (esperaba %d), %d textareas, problemas %s' % (r['n'], esp, r['total'], r['mal'])
    if r['alto'] < 60 or r['fs'] < 16: return 'la caja es muy baja (%spx) o la letra < 16px (iPhone hace zoom): %s' % (r['alto'], r['fs'])
def t_caja_guarda(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html')
    nota(pg, 'W3', 'prefiero «Todo cuenta»'); abrir(pg, 'W14'); nota(pg, 'W14', 'con el hueco'); nota(pg, 'T2', 'mañana'); nota(pg, 'W2', 'x'); nota(pg, 'W2', '')
    st = estado(pg); pg.reload(); pg.wait_for_timeout(300)
    vals = pg.evaluate("['W3','W14','T2','W2'].map(c=>document.getElementById('n-'+c).value)"); ctx.close()
    if not st or st.get('n') != {'W3': 'prefiero «Todo cuenta»', 'W14': 'con el hueco', 'T2': 'mañana'}: return 'localStorage guarda %r' % (st and st.get('n'))
    if vals != ['prefiero «Todo cuenta»', 'con el hueco', 'mañana', '']: return 'despues de recargar las cajas dicen %r' % vals
def t_caja_crece(b, base, f):
    for w in (320, 390):
        ctx, pg = pagina(b, f'{base}/{f}.html', w)
        h = lambda: pg.evaluate("(()=>{const e=document.getElementById('n-W1');return [e.getBoundingClientRect().height,e.scrollHeight-e.clientHeight]})()")
        h0 = h(); nota(pg, 'W1', '\n'.join('renglón %d' % i for i in range(1, 11))); h1 = h(); nota(pg, 'W1', ''); h2 = h(); ctx.close()
        if h1[0] < h0[0] + 120 or h1[1] > 2: return 'a %d px no crece: %s -> %s' % (w, h0, h1)
        if abs(h2[0] - h0[0]) > 3: return 'a %d px no vuelve a su tamaño: %s -> %s' % (w, h0, h2)
def t_migra(b, base, f):
    # lo que Wilmer ya marco con la version anterior (mismo key, formato {s,t}) tiene que aparecer marcado
    antes = "try{if(!localStorage.getItem('%s'))localStorage.setItem('%s',JSON.stringify({s:{W1:'b',W5:'c'},t:{T1:true}}))}catch(e){}" % (KEYLS, KEYLS)
    ctx, pg = pagina(b, f'{base}/{f}.html', antes=antes)
    r = pg.evaluate("""()=>({on:[...document.querySelectorAll('.p-opt[data-on="1"]')].map(e=>e.dataset.q+e.dataset.c),t1:document.querySelector('#T1 .p-tk').getAttribute('aria-pressed'),sal:document.getElementById('salida').value,btn:document.querySelector('#W1 .p-opt[data-c="b"] .p-pick').textContent})""")
    nota(pg, 'W3', 'algo nuevo'); st = estado(pg); ctx.close()
    if r['on'] != ['W1b', 'W5c'] or r['t1'] != 'true' or r['sal'] != 'W1 b\nW5 c\nT1 hecho': return 'lo viejo no aparece: %s' % r
    if not st or st.get('s') != {'W1': 'b', 'W5': 'c'} or st.get('t') != {'T1': True}: return 'al escribir se perdio lo viejo: %s' % st
def t_barra(b, base, f):
    src = open(f'{DIR[0]}/{f}.html', encoding='utf-8').read()
    if 'padding:8px 16px calc(8px + env(safe-area-inset-bottom))' not in src: return 'la barra no respeta env(safe-area-inset-bottom) (no comprobado en iPhone: solo se lee el CSS)'
    for w in (320, 360, 390):
        ctx, pg = pagina(b, f'{base}/{f}.html', w); clic(pg, 'W1a'); malos = []
        for y in ('0', 'document.body.scrollHeight/2', 'document.body.scrollHeight'):
            pg.evaluate('window.scrollTo(0,%s)' % y); pg.wait_for_timeout(80)
            r = pg.evaluate("""()=>{const b=document.getElementById('barra'),r=b.getBoundingClientRect(),c=document.getElementById('copiar'),q=c.getBoundingClientRect();return {pos:getComputedStyle(b).position,bottom:Math.round(r.bottom),H:innerHeight,l:Math.round(r.left),r:Math.round(r.right),W:innerWidth,bh:Math.round(q.height),bw:Math.round(q.width),txt:c.textContent}}""")
            if r['pos'] != 'fixed' or abs(r['bottom'] - r['H']) > 1 or r['l'] != 0 or r['r'] != r['W'] or r['bh'] < 44 or r['bw'] < 44 or r['txt'] != 'Copiar mis respuestas (1)': malos.append((y[-12:], r))
        ctx.close()
        if malos: return 'a %d px: %s' % (w, malos[0])
def t_barra_no_tapa(b, base, f):
    for w in (320, 360, 390):
        ctx, pg = pagina(b, f'{base}/{f}.html', w); pg.evaluate('window.scrollTo(0,document.body.scrollHeight)'); pg.wait_for_timeout(120)
        r = pg.evaluate("""()=>{const bar=document.getElementById('barra').getBoundingClientRect(),e=document.querySelector('.p-end').getBoundingClientRect(),t=document.querySelectorAll('textarea.p-nt'),u=t[t.length-1];u.focus();const x=u.getBoundingClientRect();return {barTop:Math.round(bar.top),endBottom:Math.round(e.bottom),taBottom:Math.round(x.bottom),taTop:Math.round(x.top)}}""")
        ctx.close()
        if r['endBottom'] > r['barTop'] + 1: return 'a %d px la barra tapa el final: %s' % (w, r)
        if r['taBottom'] > r['barTop'] + 1 or r['taTop'] < 0: return 'a %d px la ultima caja queda tapada al enfocarla: %s' % (w, r)
def t_contestadas(b, base, f):
    esp = {'O2': 'S1b (gratis) y S2a (PRO)', 'S1': 'S1b · 1 por día', 'S2': 'S2a · 2 con lo gastado', 'W14': 'apoyada en la pared', 'W17': 'gpt astra', 'W23': 'w23 se arregla ya'}
    ctx, pg = pagina(b, f'{base}/{f}.html', 390)
    r = pg.evaluate("""(ids)=>ids.map(c=>{const e=document.getElementById(c);if(!e)return [c,'no esta'];const s=e.querySelector('summary');
      return [c,e.tagName,e.open,(e.querySelector('.p-tag.ya')||{}).textContent,(e.querySelector('.p-r1')||{}).textContent,[...e.querySelectorAll('.p-pick')].some(x=>x.checkVisibility()),s?Math.round(s.getBoundingClientRect().height):0]})""", list(esp))
    malas = []
    for x in r:
        c = x[0]
        if x[1] == 'no esta': malas.append((c, 'no esta')); continue
        c, tag, abierta, etq, r1, vis, alto = x
        if tag != 'DETAILS' or abierta or etq != 'Contestada el 10 oct' or not (r1 or '').startswith('Tu respuesta: ') or esp[c] not in r1 or vis or alto < 44: malas.append((c, tag, abierta, etq, (r1 or '')[:40], vis, alto))
    if malas: return 'contestadas mal: %s' % malas[:2]
    hasta = pg.evaluate("[...document.querySelectorAll('#W14 .p-opt')].length")
    abrir(pg, 'W14'); vis2 = pg.evaluate("[...document.querySelectorAll('#W14 .p-pick')].every(x=>x.checkVisibility())"); clic(pg, 'W14b')
    on = pg.evaluate("[...document.querySelectorAll('#W14 .p-opt[data-on=\"1\"]')].map(e=>e.dataset.c)"); ctx.close()
    if hasta != 3 or not vis2 or on != ['b']: return 'al desplegar W14: %d opciones, visibles %s, marcada %s' % (hasta, vis2, on)
def t_indice(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', 390)
    ch = lambda: pg.evaluate("Object.fromEntries([...document.querySelectorAll('[data-gn]')].map(s=>[s.dataset.gn,s.textContent]))")
    e = faltan_esperadas(); esp = {g: 'faltan %d' % n for g, n in e.items()}; c0 = ch()
    if c0 != esp: ctx.close(); return 'indice inicial %s, esperaba %s' % (c0, esp)
    enlaces = pg.evaluate("[...document.querySelectorAll('.p-nav a[href^=\"#\"]')].filter(a=>!document.querySelector(a.getAttribute('href'))).map(a=>a.getAttribute('href'))")
    clic(pg, 'W1a'); nota(pg, 'W2', 'algo'); nota(pg, 'W3', '   '); c1 = ch()
    abrir(pg, 'W14'); clic(pg, 'W14a'); nota(pg, 'W17', 'otra cosa'); pg.locator('#T1 .p-tk').click(); c2 = ch(); ctx.close()
    if enlaces: return 'enlaces del indice sin destino: %s' % enlaces
    if c1['o'] != 'faltan %d' % (e['o'] - 2): return 'al responder W1 y W2 el grupo dice %r' % c1['o']
    if c2['b'] != esp['b']: return 'responder una contestada cambia la cuenta: %r' % c2['b']
    if c2['t'] != 'faltan %d' % (e['t'] - 1): return 'tareas: %r' % c2['t']
def t_migra_real(b, base, f):
    # con la pagina ANTERIOR de verdad (copia en --antes): se marca ahi y se abre la nueva en el mismo origen
    if not os.path.exists(A.antes): return None
    ctx, pg = pagina(b, f'{base}/viejo.html'); clic(pg, 'W1b'); clic(pg, 'W5c'); pg.locator('.p-tk').nth(0).click(); pg.locator('.p-tk').nth(2).click()
    pg.goto(f'{base}/{f}.html'); pg.wait_for_timeout(300)
    r = pg.evaluate("""()=>({on:[...document.querySelectorAll('.p-opt[data-on="1"]')].map(e=>e.dataset.q+e.dataset.c),sal:document.getElementById('salida').value})"""); ctx.close()
    if r['on'] != ['W1b', 'W5c'] or r['sal'] != 'W1 b\nW5 c\nT1 hecho\nT3 hecho': return 'lo marcado con la version anterior no aparece: %s' % r
PRUEBAS = [('desborde', t_desborde), ('botones', t_botones), ('consola', t_consola), ('imagenes', t_imagenes), ('opciones', t_opciones), ('copiar', t_copiar), ('copiar_falla', t_copiar_falla),
           ('tareas', t_tareas), ('noche', t_noche), ('peso', t_peso), ('contrato', t_contrato), ('recomendadas', t_recomendadas), ('recordar', t_recordar), ('sin_ls', t_sin_ls), ('fuentes', t_fuentes), ('lista', t_lista), ('libro', t_libro), ('copiar_ya', t_copiar_ya), ('cajas', t_cajas), ('caja_guarda', t_caja_guarda), ('caja_crece', t_caja_crece), ('migra', t_migra), ('barra', t_barra), ('barra_no_tapa', t_barra_no_tapa), ('contestadas', t_contestadas), ('indice', t_indice), ('migra_real', t_migra_real)]

def sab(txt):
    j = lambda a, c: (lambda s: (s.count(a) >= 1 or (_ for _ in ()).throw(SystemExit('el sabotaje no encontro: ' + a)), s.replace(a, c, 1))[1])(txt)
    return {
     'desborde': j('<div class="p-wrap" id="top">', '<div class="p-wrap" id="top"><div style="width:600px;height:5px"></div>'),
     'botones': j('</style>', '.p-pick{min-height:30px!important;padding:2px!important}</style>'),
     'consola': j('<script>\n(function(){', '<script>throw new Error("roto a proposito")</script><script>\n(function(){'),
     'imagenes': j('<img class="p-shot2" src="data:image/webp;base64,', '<img class="p-shot2" src="data:image/webp;base64,AAAA'),
     'opciones': j("sel[q]=el.getAttribute('data-c');", ''),
     'copiar': j("(t?' \\u2014 '+t:'')", "(t?' - '+t:'')"),
     'copiar_ya': j("&&(!esYa(c)||reab[c]))e=sel[c]", ")e=sel[c]"),
     'copiar_falla': j("sal.focus();sal.select();", ""),
     'tareas': j("if(done[k])delete done[k];else done[k]=true;guardar();", "if(done[k])delete done[k];else done[k]=true;"),
     'noche': j('@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){', '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]):not(html){'),
     'peso': txt + '<!--' + 'x' * (3 * 1024 * 1024) + '-->',
     'contrato': '<html><body>' + txt,
     'recomendadas': j('<span class="p-tag rec">Recomendada</span>', ''),
     'recordar': j('function guardar(){ls(', 'function guardar(){return;ls('),
     'cajas': j('<textarea class="p-nt" id="n-W3"', '<input class="p-nt" id="n-W3"'),
     'caja_guarda': j('JSON.stringify({s:sel,t:done,n:n,r:reab})', 'JSON.stringify({s:sel,t:done,r:reab})'),
     'caja_crece': j('function crecer(t){if(!visible(t))return;', 'function crecer(t){return;'),
     'migra_real': j("var KEY='pendientesWilmer.v1'", "var KEY='pendientesWilmer.v2'"),
     'migra': j("var KEY='pendientesWilmer.v1'", "var KEY='pendientesWilmer.v2'"),
     'barra': j('.p-bar{position:fixed;', '.p-bar{position:static;'),
     'barra_no_tapa': j('padding:24px 16px calc(var(--barra,96px) + 28px)', 'padding:24px 16px 8px'),
     'contestadas': j('<details class="p-q p-ya" id="W14"', '<details open class="p-q p-ya" id="W14"'),
     'indice': j("if(el.getAttribute('data-ya')){ya++;return}", "if(false){ya++;return}"),
     'sin_ls': j('function ls(f){try{return f(window.localStorage)}catch(e){return null}}', 'function ls(f){return f(window.localStorage)}'),
     'fuentes': txt.replace('Fuente: ', 'Fuente '),
     'lista': j('data-q="W2" data-c="a"', 'data-q="W2x" data-c="a"'),
     'libro': j('data-q="W34" data-c="a"', 'data-q="W24" data-c="a"'),
    }

def correr(fn, b, base, f):
    # una prueba que revienta (p. ej. no encuentra la caja de texto) cuenta como fallo, no como cierre del programa
    try: return fn(b, base, f)
    except Exception as e: return 'reventó: ' + str(e).split('\n')[0][:120]

def main():
    d = tempfile.mkdtemp(prefix='pend-'); DIR[0] = d
    bruto = open(A.html, encoding='utf-8').read(); preparar(bruto, d, 'bueno')
    if os.path.exists(A.antes): preparar(open(A.antes, encoding='utf-8').read(), d, 'viejo')
    srv = servir(d); base = f'http://127.0.0.1:{srv.server_address[1]}'; malas = 0
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        print('--- pagina buena')
        for nom, fn in PRUEBAS:
            r = correr(fn, b, base, 'bueno'); print(('OK    ' if r is None else 'FALLA ') + nom + ('' if r is None else ': ' + r)); malas += r is not None
        if A.capturas:
            os.makedirs(A.capturas, exist_ok=True)
            for w in (320, 390):
                ctx, pg = pagina(b, f'{base}/bueno.html', w); pg.evaluate("document.querySelectorAll('img').forEach(i=>{i.loading='eager'})"); pg.wait_for_timeout(500); pg.screenshot(path=f'{A.capturas}/pag-{w}.png', full_page=True); ctx.close()
            ctx, pg = pagina(b, f'{base}/bueno.html', 390, 'dark'); pg.screenshot(path=f'{A.capturas}/pag-noche.png'); ctx.close()
        if not A.sin_sabotaje:
            print('--- sabotajes: cada prueba tiene que fallar con la pagina rota')
            S = sab(bruto); fn = dict(PRUEBAS)
            for nom, roto in S.items():
                preparar(roto, d, 'roto-' + nom); r = correr(fn[nom], b, base, 'roto-' + nom)
                print(('VISTA FALLAR ' if r else 'NO FALLO     ') + nom + (': ' + r[:110] if r else '')); malas += r is None
        b.close()
    srv.shutdown(); shutil.rmtree(d, ignore_errors=True)
    print('RESULTADO:', 'todo bien' if not malas else '%d problemas' % malas); sys.exit(1 if malas else 0)
main()
