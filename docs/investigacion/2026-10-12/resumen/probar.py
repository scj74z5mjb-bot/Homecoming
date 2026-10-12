#!/usr/bin/env python3
# Pruebas de «Resumen del lunes». Cada prueba se ve fallar una vez: después de la corrida buena el script rompe una copia
# a propósito (un sabotaje por prueba) y comprueba que la prueba que corresponde falla.
# Los textos esperados salen de los archivos fuente con código propio de este script (no el de build.py).
#   SP=... CHROME=... python probar.py [--html RUTA] [--sin-sabotaje] [--solo=nombre] [--capturas CARPETA]
import os, sys, re, json, shutil, tempfile, threading, http.server, socketserver, argparse, codecs, hashlib, subprocess
sys.dont_write_bytecode = True
from playwright.sync_api import sync_playwright
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '../../../..'))
SP = os.environ['SP']; CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
ap = argparse.ArgumentParser(); ap.add_argument('--html', default=f'{SP}/resumen/pagina/index.html'); ap.add_argument('--sin-sabotaje', action='store_true')
ap.add_argument('--solo', default=None); ap.add_argument('--capturas', default=None)
A = ap.parse_args()
ESQ = ('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
       '<style>:root{color-scheme:light;padding-top:env(safe-area-inset-top);padding-bottom:env(safe-area-inset-bottom)}body{margin:0;font:14px/1.4 system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style></head><body>')
DIR = [None]
def fuente(r): return open(f'{RAIZ}/{r}', encoding='utf-8').read()
def plano(s): return re.sub(r'\s+', ' ', s).strip()
def ent(s): return ''.join(c if ord(c) < 128 else '&#%d;' % ord(c) for c in s)   # cómo queda un texto en el HTML (ASCII con entidades)
def js(s): return ''.join(c if ord(c) < 128 else '\\u%04x' % ord(c) for c in s)

# ---------------------------------------------------------------- lo esperado, sacado de las fuentes
NOTAS_O = fuente('docs/investigacion/2026-10-05/finerd/maquetas/O/NOTAS.md')
PLAN = fuente('docs/investigacion/2026-10-12/plan-maquetas-a-app.md')
X1 = fuente('docs/investigacion/2026-10-12/propuesta-spec-X1-tipo-de-cambio.md')
PC = fuente('docs/investigacion/2026-10-12/prompts-casa.md')
INSTR = fuente('docs/investigacion/2026-10-12/instrucciones-wilmer.md')
MENS = fuente('docs/investigacion/2026-10-12/mensaje-chat-app.md')
LUNA = fuente('docs/investigacion/2026-10-05/finerd/maquetas/prompt-ventana-luna.md')
BAL = fuente('arte/prompts/plan-v753.md')
FR = fuente('docs/investigacion/2026-10-05/finerd/frases-consejos-v757.md')
_tab = NOTAS_O.split('### Lo que se aplicó')[1].split('### Textos nuevos')[0]
COD_CAMBIOS = [l.split('|')[1].split()[0] for l in _tab.splitlines() if l.startswith('| ') and not l.startswith('| #')]
N_DUDAS = len(re.findall(r'^\d+\. \*\*', NOTAS_O.split('### Dudas para Wilmer')[1].split('### Corridas completas (12 oct')[0], re.M))
_s6 = PLAN.split('## 6. Lo que necesita tu decisión')[1].split('## Cómo llegué aquí')[0]
COD_PLAN = re.findall(r'^\d+\. \*\*([A-Z0-9-]+)', _s6, re.M)
COD_X1 = re.findall(r'^\d+\. \*\*(X1-[abc])', X1.split('## 6. Decisiones')[1], re.M)
N_PREG = len(re.findall(r'^\d+\. \*\*', PC.split('## Preguntas para vos')[1].split('## No comprobado')[0], re.M))
def fases_plan():
    out = []; cur = None
    for l in PLAN.split('## 3. La lista para tachar')[1].split('## 4. Tabla de choques')[0].splitlines():
        if l.startswith('### Fase'): cur = [l, 0]; out.append(cur)
        elif cur is not None and l.startswith('- [ ] **P'): cur[1] += 1
    return out
FASES = fases_plan()
CHOQUES_PLAN = set(re.findall(r'^\| (C\d+) \|', PLAN, re.M))
# bloques de código, otra vez y con otro método
def f_instr(): return re.search(r'## A\. Texto para pegar\n\n```\n(.*?)\n```', INSTR, re.S).group(1)
def f_mens():
    ls = MENS.split('\n'); i = ls.index('---'); return '\n'.join(ls[i + 1:]).strip()
_SEC_P = PC[PC.index('## P0.'):PC.index('**Plan B')]
def f_prompts():   # (P, título del encabezado, texto del bloque), con una expresión regular que recorre encabezados y bloques en orden
    out = []; cab = None
    for m in re.finditer(r'^## (P\d+)\. ([^\n]*)$|^```\n(.*?)\n```$', _SEC_P, re.M | re.S):
        if m.group(1): cab = (m.group(1), m.group(2))
        else: out.append((cab[0], cab[1], m.group(3)))
    return out
PROMPTS_FUENTE = f_prompts()
def f_luna(): return '\n'.join(l[2:] if l.startswith('> ') else l[1:] for l in LUNA.split('\n') if l.startswith('>')).strip()
def f_bal(i): return re.findall(r'```\n(.*?)\n```', BAL, re.S)[i]
BLOQUES = [('c-instr', f_instr), ('c-msg', f_mens)] + [('c-pr%02d' % (i + 1), (lambda i=i: PROMPTS_FUENTE[i][2])) for i in range(19)] + [('c-luna', f_luna), ('c-bal0', lambda: f_bal(0)), ('c-bal1', lambda: f_bal(1)), ('c-bal2', lambda: f_bal(2))]
def f_frases():
    sec = {}
    for nom, h in (('f1', '## Consejos'), ('f2', '## ¿Sabías que'), ('f3', '## Para vos')):
        a = FR.index(h); sec[nom] = a
    orden = sorted(sec.items(), key=lambda x: x[1]); out = {}
    for i, (nom, a) in enumerate(orden):
        b = orden[i + 1][1] if i + 1 < len(orden) else len(FR)
        ls = FR[a:b].split('\n'); items = []
        for j, l in enumerate(ls):
            m = re.match(r'^(\d+)\. (.*)$', l)
            if m: items.append((m.group(1), m.group(2), re.sub(r'^\s*- \*EN:\* ', '', ls[j + 1])))
        out[nom] = items
    return out
MODELOS = codecs.decode('fbaarg bchf unvxh snoyr tcg pungtcg trzvav nfgen zvfgeny bcranv pbcvybg', 'rot13').split()
RX_MODELOS = re.compile(r'\b(' + '|'.join(MODELOS) + r')\b', re.I)
RX_CLAUDE = re.compile(r'Claude(?! Code)')
CITAS = [  # (frase de Wilmer, archivo donde está)
 ('dámelo en un resumen gráfico como este que tenga espacio para poder comentar los cambios', 'docs/mensajes-wilmer/2026-10-10-respuestas-pendientes.md'),
 ('3 carrusel grande', 'docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md'),
 ('4 Por apartar', 'docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md'),
 ('6 a tus deudas para el lunes', 'docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md'),
 ('1 por día', 'docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md'),
 ('Lo de hacia abajo a la centena, apesta, pensemos cambiar el wording y buscar algo como: redondeado', 'docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md'),
 ('w23 se arregla ya, es algo pequeño', 'docs/DECISIONES.md'),
 ('maqueta, la raya se va con la etiqueta', 'docs/DECISIONES.md'),
 ('solo el resto no es muy claro ni para mí', 'docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md'),
 ('36% es lo que habíamos decidido, no sé por que el porcentaje tiene ese espacio', 'docs/mensajes-wilmer/2026-10-10-respuestas-pendientes.md'),
 ('mucho texto y no hay cajitas', 'docs/investigacion/2026-10-12/hoja-ingreso/NOTAS.md'),
 ('g2 el arte reducido se ve top y podríamos generar una imagen de noche igual pero con la luna en vez del sol', 'docs/investigacion/2026-10-05/finerd/maquetas/prompt-ventana-luna.md'),
 ('dame los prompts siempre para copiar, soy vago y no voy al md si uso el gui', 'docs/mensajes-wilmer/2026-10-10-respuestas-pendientes.md'),
 ('no me los diste, dame los que tengan para descargarlo y no ir a buscar el md', 'docs/mensajes-wilmer/2026-10-10-respuestas-pendientes.md'),
 ('esta decisión la ibas a tomar en conjunto con el director', 'docs/mensajes-wilmer/2026-10-10-respuestas-pendientes.md'),
 ('dale con xhigh todo bien, vos sabes mas que yo', 'docs/ARRANQUE-CHAT-NUEVO.md'),
 ('otro carro', 'docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md'),
 ('dame los prompts siempre para copiar, soy vago y no voy al md', 'docs/mensajes-wilmer/2026-10-10-respuestas-pendientes.md'),
 ('Revisar los 6 consejos con ojo tico', 'CLAUDE.md'),
]
URL_INGRESO = 'https://claude.ai/artifact/NGpVkqW1bHEVoT2J7hNrXm'
TEXTO_PRO = ('La maqueta del PRO (8c anotar lo gastado, 9b quincena sin rojo, 10b «El mes» con una barra por grupo, 11b puerta en contexto, S2a con cajitas) '
             'está en construcción sobre la O cerrada, sin revisar todavía. El enlace te llega en el chat cuando esté revisada.')
STEMS = ['o3c', 'o4c', 'o6c', 's1b-cajita', 's1b-hoja', 'w23', 'w2', 'w4', 'w6', 'w6-panel', 'w7', 'w8', 'w11', 'w19', 'n585']
IMG_ESPERADAS = sorted(f'o4-{s}-{a}-{d}.jpg' for s in STEMS for a in ('antes', 'despues') for d in ('dia', 'noche'))
IMG_ORIGEN = f'{RAIZ}/docs/investigacion/2026-10-05/finerd/imagenes'
HEX_APP = set(h.upper() for h in re.findall(r'#[0-9a-fA-F]{6}\b', fuente('docs/investigacion/2026-10-08/presupuesto-rediseno/preguntas-O/plantilla.html').split('</style>')[0]))

# ---------------------------------------------------------------- servidor y páginas
def servir(raiz):
    class Hd(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=raiz, **k)
        def log_message(s, *a): pass
    srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), Hd); srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv
def preparar(texto, d, nombre): open(f'{d}/{nombre}.html', 'w', encoding='utf-8').write(ESQ + texto + '</body></html>')
def pagina(b, url, w=390, tema='light', antes=None, permisos=False, h=800):
    ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1, color_scheme=tema, permissions=['clipboard-read', 'clipboard-write'] if permisos else [])
    ctx.route('**/favicon.ico', lambda r: r.fulfill(status=204, body=''))
    pg = ctx.new_page(); pg.errs = []; pg.set_default_timeout(5000); pg.reqs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    pg.on('console', lambda m: pg.errs.append(m.text) if m.type == 'error' else None)
    pg.on('dialog', lambda d: (pg.errs.append('dialogo: ' + d.type), d.dismiss()))
    pg.on('request', lambda r: pg.reqs.append(r.url))
    if antes: pg.add_init_script(antes)
    pg.goto(url); pg.wait_for_timeout(300); return ctx, pg
def abrir_todo(pg): pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)"); pg.wait_for_timeout(120)
def marcar(pg, key, out): pg.locator(f'#i-{key} .p-mk[data-out="{out}"]').click()
def nota(pg, key, txt): pg.locator(f'#n-{key}').fill(txt)
def salida(pg): return pg.evaluate("document.getElementById('salida').value")
def portapapeles(pg): return pg.evaluate("navigator.clipboard.readText()")

# ---------------------------------------------------------------- pruebas: None o un texto de error
def t_desborde(b, base, f):
    for w in (320, 360, 390):
        ctx, pg = pagina(b, f'{base}/{f}.html', w); abrir_todo(pg)
        r = pg.evaluate("""()=>{const W=innerWidth,bad=[];document.querySelectorAll('body *').forEach(e=>{if(e.closest('pre'))return;const r=e.getBoundingClientRect();if(r.width&&(r.right>W+1||r.left<-1))bad.push(e.tagName+'.'+e.className+' '+Math.round(r.left)+'..'+Math.round(r.right))});
          const m=document.querySelector('.p-wrap'),cs=getComputedStyle(m);const pres=[...document.querySelectorAll('pre')].filter(p=>p.scrollWidth>p.clientWidth+1).length;return {sw:document.documentElement.scrollWidth,W,bad:bad.slice(0,4),gut:[parseFloat(cs.paddingLeft),parseFloat(cs.paddingRight)],pres}}""")
        ctx.close()
        if r['sw'] > r['W'] or r['bad']: return 'a %d px: scrollWidth %d, fuera: %s' % (w, r['sw'], r['bad'])
        if min(r['gut']) < 16: return 'a %d px el margen de los lados es %s (menos de 16)' % (w, r['gut'])
        if r['pres']: return 'a %d px hay %d bloques de código con scroll de lado' % (w, r['pres'])
def t_botones(b, base, f):
    for w in (320, 390):
        ctx, pg = pagina(b, f'{base}/{f}.html', w); abrir_todo(pg)
        r = pg.evaluate("""()=>[...document.querySelectorAll('button,summary,textarea,a.p-link,.p-nav a')].filter(e=>e.getClientRects().length).map(e=>{const r=e.getBoundingClientRect();return [e.className||e.tagName,Math.round(r.width),Math.round(r.height)]}).filter(x=>x[1]<44||x[2]<44)""")
        ctx.close()
        if r: return 'a %d px: toques de menos de 44 px %s' % (w, r[:3])
def t_letra(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', 390); abrir_todo(pg)
    r = pg.evaluate("""()=>{const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n,m=[];while(n=w.nextNode()){if(!n.textContent.trim())continue;const el=n.parentElement;if(!el||el.closest('script,style,title'))continue;const fs=parseFloat(getComputedStyle(el).fontSize);if(fs<13.99&&el.getClientRects().length)m.push(el.tagName+'.'+el.className+' '+fs)}return m.slice(0,4)}""")
    cj = pg.evaluate("[...document.querySelectorAll('textarea')].map(t=>parseFloat(getComputedStyle(t).fontSize))"); ctx.close()
    if r: return 'letra de menos de 14 px: %s' % r
    if min(cj) < 16: return 'una caja con letra de menos de 16 px (el iPhone hace zoom): %s' % min(cj)
def t_consola(b, base, f):
    for tema in ('light', 'dark'):
        ctx, pg = pagina(b, f'{base}/{f}.html', 390, tema, permisos=True); abrir_todo(pg)
        pg.evaluate("document.querySelectorAll('img').forEach(i=>{i.loading='eager'})"); pg.evaluate("window.scrollTo(0,document.body.scrollHeight)"); pg.wait_for_timeout(300)
        marcar(pg, 'o3c', 'bien'); nota(pg, 'd1', 'x'); pg.locator('.p-cp').first.click(); pg.locator('#copiar').click(); pg.locator('.p-sg').first.click(); pg.wait_for_timeout(250)
        e = pg.errs; ctx.close()
        if e: return 'consola (%s): %s' % (tema, e[:2])
def t_origen(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', 390); pg.evaluate("document.querySelectorAll('img').forEach(i=>{i.loading='eager'})"); pg.wait_for_timeout(500)
    fuera = [u for u in pg.reqs if not u.startswith(base)]; ctx.close()
    if fuera: return 'pide cosas de otro origen: %s' % fuera[:3]
def t_imagenes(b, base, f):
    t = open(f'{DIR[0]}/{f}.html', encoding='utf-8').read()
    usadas = re.findall(r'<img[^>]*\ssrc="([^"]+)"', t)
    if sorted(os.path.basename(u) for u in usadas) != IMG_ESPERADAS or any(not u.startswith('imagenes/') for u in usadas): return 'las imágenes del HTML no son las 60 esperadas: %d, faltan %s' % (len(usadas), sorted(set(IMG_ESPERADAS) - set(os.path.basename(u) for u in usadas))[:3])
    carpeta = os.path.join(os.path.dirname(os.path.abspath(A.html)), 'imagenes')
    en_disco = sorted(os.listdir(carpeta))
    if en_disco != IMG_ESPERADAS: return 'la carpeta imagenes/ no tiene exactamente las 60: sobran %s, faltan %s' % (sorted(set(en_disco) - set(IMG_ESPERADAS))[:3], sorted(set(IMG_ESPERADAS) - set(en_disco))[:3])
    for n in IMG_ESPERADAS:
        if hashlib.md5(open(f'{carpeta}/{n}', 'rb').read()).hexdigest() != hashlib.md5(open(f'{IMG_ORIGEN}/{n}', 'rb').read()).hexdigest(): return '%s no es la captura original' % n
def t_imagenes_cargan(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html'); abrir_todo(pg)
    pg.add_style_tag(content='.p-ba .p-fa,.p-ba .p-fd{display:grid!important}'); pg.evaluate("document.querySelectorAll('img').forEach(i=>{i.loading='eager'})")
    for _ in range(30):
        r = pg.evaluate("[...document.querySelectorAll('img')].map(i=>[i.getAttribute('src'),i.complete,i.naturalWidth])")
        if all(x[1] and x[2] == 780 for x in r): break
        pg.wait_for_timeout(300)
    ctx.close()
    malas = [x[0] for x in r if not (x[1] and x[2] == 780)]
    if malas or len(r) != 60: return '%d imágenes, sin cargar: %s' % (len(r), malas[:3])
def t_cajas(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', 390)
    r = pg.evaluate("""()=>{const o={};document.querySelectorAll('section[data-block]').forEach(s=>{o[s.dataset.block]={cajas:s.querySelectorAll('textarea.p-nt').length,titulo:s.querySelector('h2').textContent}});
      const t=[...document.querySelectorAll('textarea.p-nt')];return {o,ids:t.map(x=>x.id),sinlab:t.filter(x=>!document.querySelector('label[for="'+x.id+'"]')).length,alto:t.map(x=>x.getBoundingClientRect().height),orden:[...document.querySelectorAll('section[data-block]')].map(s=>s.id)}}""")
    ctx.close()
    esp = {'b1': len(COD_CAMBIOS) + N_DUDAS, 'b2': 0, 'b3': 0, 'b4': N_PREG, 'b5': len(COD_PLAN) + len(COD_X1), 'b6': 3, 'b7': 1, 'b8': 1, 'b9': 4}
    cuenta = {k: v['cajas'] for k, v in r['o'].items()}
    if r['orden'] != ['b%d' % i for i in range(1, 10)]: return 'los bloques no son b1 a b9 en orden: %s' % r['orden']
    if cuenta != esp: return 'cajas por bloque %s; esperaba %s' % (cuenta, esp)
    if len(set(r['ids'])) != len(r['ids']) or r['sinlab']: return 'ids repetidos o cajas sin label (%d)' % r['sinlab']
    if min(r['alto']) < 60: return 'una caja baja: %s' % min(r['alto'])
def t_marcas(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', 390)
    r = pg.evaluate("""()=>[...document.querySelectorAll('article.p-item')].map(a=>({k:a.dataset.key,rec:!!a.querySelector('.p-rec:not(.p-sin)'),sin:!!a.querySelector('.p-rec.p-sin'),marks:a.querySelectorAll('.p-mk').length,solo:a.classList.contains('p-solo'),blk:a.closest('section').id}))""")
    ctx.close()
    mal = [x['k'] for x in r if (x['sin'] and x['marks'] and x['k'] not in ('enl', 'w52', 'w21')) or (x['solo'] and x['marks']) or (not x['sin'] and not x['solo'] and x['marks'] != 2 and x['blk'] != 'b9')]
    if mal: return 'marcas mal puestas en: %s' % mal[:4]
    con = sum(1 for x in r if x['marks']);
    if con != 45: return 'hay %d tarjetas con marcas (esperaba 45: 13 cambios, 6 dudas con recomendación, 6 preguntas de la casa, 16 decisiones, 3 de instrucciones y W52)' % con
def t_copiar(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', permisos=True)
    if pg.evaluate("document.getElementById('copiar').textContent") != 'Copiar mis comentarios (0)': ctx.close(); return 'sin nada, el botón dice otra cosa'
    pg.locator('#copiar').click(); pg.wait_for_timeout(200)
    if 'nada para copiar' not in pg.evaluate("document.getElementById('aviso').textContent"): ctx.close(); return 'sin nada, no avisa'
    # a propósito en orden inverso al de la página
    nota(pg, 'f2', 'la 23 dice 36 con espacio'); nota(pg, 'w52', 'sí, sacala'); marcar(pg, 'w52', 'sí, sacarla'); nota(pg, 'msg', 'listo\npara pegar'); marcar(pg, 'c1', 'va la propuesta')
    marcar(pg, 'pm1', 'va la recomendada'); nota(pg, 'q1', 'con captura'); marcar(pg, 'd1', 'otra cosa'); nota(pg, 'd1', 'dos números no'); marcar(pg, 'o3c', 'cambiar'); nota(pg, 'o3c', 'me gusta más antes')
    nota(pg, 'o4c', '   '); marcar(pg, 'w2', 'bien'); marcar(pg, 'w2', 'bien')
    btn = pg.evaluate("document.getElementById('copiar').textContent")
    pg.locator('#copiar').click(); pg.wait_for_timeout(300)
    try: txt = portapapeles(pg)
    except Exception as e: ctx.close(); return 'no se pudo leer el portapapeles: %s' % str(e)[:80]
    chips = pg.evaluate("Object.fromEntries([...document.querySelectorAll('[data-bn]')].map(s=>[s.dataset.bn,s.textContent]))")
    ctx.close()
    esp = ['Resumen del lunes 12 oct', 'O3c Carrusel de logros: cambiar — me gusta más antes', 'Duda 1 (S1b, dos números): otra cosa — dos números no', 'Casa, pregunta 1 (carro en el hueco) — con captura',
           'PM1 ¿El rediseño entra antes de abrir la beta?: va la recomendada', 'Instrucciones C.1 (esfuerzo xhigh): va la propuesta', 'Mensaje para el chat de la app — listo / para pegar',
           'W52 (a1578a43): sí, sacarla — sí, sacala', 'Frases: Sabías que — la 23 dice 36 con espacio']
    if txt.split('\n') != esp: return 'lo copiado sale así: %r' % txt[:400]
    if btn != 'Copiar mis comentarios (8)': return 'el botón dice %r' % btn   # 8 líneas; el encabezado no cuenta
    if chips != {'b1': '2', 'b2': '', 'b3': '', 'b4': '1', 'b5': '1', 'b6': '1', 'b7': '1', 'b8': '1', 'b9': '1'}: return 'las cuentas de la barra de bloques: %s' % chips
def t_copiar_falla(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', antes="Object.defineProperty(navigator,'clipboard',{value:{writeText:()=>Promise.reject(new Error('no'))}})"); marcar(pg, 'o3c', 'bien'); nota(pg, 'd2', 'algo escrito')
    pg.locator('#copiar').click(); pg.wait_for_timeout(400)
    r = pg.evaluate("(()=>{const s=document.getElementById('salida');return {act:document.activeElement===s,a:s.selectionStart,b:s.selectionEnd,n:s.value.length,msg:document.getElementById('aviso').textContent}})()")
    pg.locator('.p-cp').first.click(); pg.wait_for_timeout(300)
    sel = pg.evaluate("[window.getSelection().toString().length, document.querySelector('.p-pre').textContent.length, document.querySelector('.p-cp').textContent]"); ctx.close()
    if not (r['act'] and r['a'] == 0 and r['b'] == r['n'] and r['n'] > 10 and 'seleccionado' in r['msg']): return 'si falla copiar no queda seleccionado: %s' % r
    if sel[0] != sel[1] or 'Seleccionado' not in sel[2]: return 'si falla el botón de un bloque, no queda seleccionado el texto: %s' % sel
def t_bloques_exactos(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', permisos=True)
    for cid, fn in BLOQUES:
        esperado = fn()
        pg.locator(f'#{cid} .p-cp').click(); pg.wait_for_timeout(250)
        got = portapapeles(pg); lab = pg.evaluate("document.querySelector('#%s .p-cp').textContent" % cid)
        if got != esperado:
            ctx.close(); i = next((k for k in range(min(len(got), len(esperado))) if got[k] != esperado[k]), min(len(got), len(esperado)))
            return '%s: lo copiado no es el texto del archivo (largo %d contra %d; primera diferencia en %d: %r contra %r)' % (cid, len(got), len(esperado), i, got[i:i + 25], esperado[i:i + 25])
        if 'Copiado' not in lab: ctx.close(); return '%s: el botón no avisa que copió (dice %r)' % (cid, lab)
    ctx.close()
def t_frases(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', 390)
    r = pg.evaluate("""()=>Object.fromEntries(['f1','f2','f3'].map(k=>[k,[...document.querySelectorAll('#'+k+'-l .p-fr li')].map(l=>[l.querySelector('.n').textContent,l.querySelector('.es').textContent,l.querySelector('.en').textContent])]))""")
    col = pg.evaluate("(()=>{const l=document.querySelector('#f1-l .p-fr li');const c=e=>getComputedStyle(l.querySelector(e)).color;return [c('.es'),c('.en')]})()")
    ab = pg.evaluate("[...document.querySelectorAll('#f1-l,#f2-l,#f3-l')].map(d=>d.open)"); ctx.close()
    esp = f_frases()
    for k in ('f1', 'f2', 'f3'):
        if [tuple(x) for x in r[k]] != esp[k]:
            mal = next((i for i, (x, y) in enumerate(zip(r[k], esp[k])) if tuple(x) != y), len(esp[k]))
            return '%s: las frases no son las del archivo (%d contra %d; la primera distinta es la posición %d)' % (k, len(r[k]), len(esp[k]), mal)
    if [len(esp[k]) for k in ('f1', 'f2', 'f3')] != [22, 19, 15] or sum(len(v) for v in esp.values()) != 56: return 'el archivo ya no tiene 22, 19 y 15 frases'
    if col[0] == col[1]: return 'el inglés no va en gris (mismo color que el español): %s' % col
    if not all(ab): return 'las listas no están abiertas'
def t_enlace_ingreso(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', 390)
    r = pg.evaluate("[...document.querySelectorAll('#b2 a')].map(a=>[a.getAttribute('href'),a.getAttribute('target'),a.getAttribute('rel'),a.textContent])"); ctx.close()
    html_ = open(f'{DIR[0]}/{f}.html', encoding='utf-8').read()
    if r != [[URL_INGRESO, '_blank', 'noopener', 'Abrir la hoja del ingreso']]: return 'el enlace del bloque 2 no es el de la hoja del ingreso publicada: %s' % r
    if '__ENLACE_INGRESO__' in html_ or '__PRO__' in html_: return 'quedan marcadores sin completar en la página'
    bs = open(f'{AQUI}/build.py', encoding='utf-8').read()
    if "ENLACE_INGRESO = os.environ.get('ENLACE_INGRESO', '%s')" % URL_INGRESO not in bs: return 'build.py no deja el enlace como variable'
LINEA_PRUEBA_O = 'La O cerrada se puede ver ya en un enlace de prueba: https://claude.ai/artifact/GqTeETmvDhNEdukXnhDh9P. El de siempre se actualiza solo con tu «dale».'
def t_enlace_prueba(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', 390)
    r = pg.evaluate("(()=>{const p=document.getElementById('enlace-prueba');return {t:p&&p.textContent,a:p&&[...p.querySelectorAll('a')].map(a=>a.getAttribute('href')),b1:p&&p.closest('section').id,box:p&&!!p.closest('.p-box'),o:[...document.querySelectorAll('#b1 .p-box a')].map(a=>a.getAttribute('href'))}})()"); ctx.close()
    if plano(r['t'] or '') != LINEA_PRUEBA_O: return 'la línea del enlace de prueba no es la pedida: %r' % (r['t'] or '')[:140]
    if r['a'] != ['https://claude.ai/artifact/GqTeETmvDhNEdukXnhDh9P'] or r['b1'] != 'b1' or not r['box']: return 'el enlace de prueba no está (como enlace) junto al aviso del enlace de O: %s' % r
    if 'https://claude.ai/artifact/7XPmSz1Tq3Vy8ocBWuza6k' not in r['o']: return 'el enlace de O de siempre ya no está en el bloque 1'
def t_bloque3(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', 390)
    r = pg.evaluate("({t:document.getElementById('b3-texto')&&document.getElementById('b3-texto').textContent,cajas:document.querySelectorAll('#b3 textarea').length,todo:document.getElementById('b3').innerText,pro:!!document.getElementById('pro')})"); ctx.close()
    if plano(r['t'] or '') != plano(TEXTO_PRO): return 'el texto del bloque 3 no es el pedido: %r' % (r['t'] or '')[:120]
    if r['cajas'] or r['pro']: return 'el bloque 3 no debe tener caja ni marcador'
    if re.search(r'chat nuevo|se construy', r['todo'], re.I): return 'el bloque 3 dice «chat nuevo» o «se construyó»'
def t_w6_botones(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', 390)
    r = pg.evaluate("[...document.querySelectorAll('#i-w6 .p-ba')].map(ba=>[...ba.querySelectorAll('.p-sg')].map(b=>b.textContent))")
    otros = pg.evaluate("[...document.querySelectorAll('#i-o3c .p-ba .p-sg')].map(b=>b.textContent)")
    pg.locator('#i-w6 .p-ba').first.locator('.p-sg[data-v="antes"]').click()
    cap = pg.evaluate("(()=>{const ba=document.querySelector('#i-w6 .p-ba');return [ba.querySelector('.p-fa figcaption').checkVisibility(),ba.querySelector('.p-fa figcaption').textContent,ba.querySelector('.p-fd figcaption').checkVisibility()]})()"); ctx.close()
    if r != [['La nueva', 'Como hoy'], ['La nueva', 'Como hoy'], ['Antes', 'Después'], ['Antes', 'Después']]: return 'los botones de W6: %s' % r
    if otros != ['Antes', 'Después', 'Antes', 'Después']: return 'las otras tarjetas ya no dicen Antes/Después: %s' % otros
    if cap != [True, 'La nueva (la única que había)', False]: return 'al tocar «La nueva» no se ve su captura: %s' % cap
def t_prompts_orden(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', 390)
    r = pg.evaluate("[...document.querySelectorAll('#b4 .p-code')].map(c=>[c.id,c.querySelector('.p-codet').textContent,!!c.querySelector('.p-cp'),c.querySelector('.p-cp').textContent])"); ctx.close()
    esp = PROMPTS_FUENTE
    if len(r) != 19 or len(esp) != 19: return 'hay %d bloques en la página y %d en el archivo (esperaba 19)' % (len(r), len(esp))
    cuenta = {}
    for pn, _, _ in esp: cuenta[pn] = cuenta.get(pn, 0) + 1
    vistos = {}
    for k, ((cid, tit, tiene, btn), (pn, cab, _)) in enumerate(zip(r, esp), 1):
        vistos[pn] = vistos.get(pn, 0) + 1
        suf = ' · %d de %d' % (vistos[pn], cuenta[pn]) if cuenta[pn] > 1 else ''
        if cid != 'c-pr%02d' % k or tit != '%s · %s%s' % (pn, cab.replace('`', ''), suf) or not tiene or btn != 'Copiar': return 'el bloque %d es %r; esperaba %s · %s%s' % (k, tit, pn, cab, suf)
    if [int(pn[1:]) for pn, _, _ in esp] != sorted(int(pn[1:]) for pn, _, _ in esp): return 'los prompts del archivo ya no van en orden'
def t_textos_revisor(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', 390); abrir_todo(pg); vis = plano(pg.evaluate("document.body.innerText")); ctx.close()
    fs = subprocess.run(['git', '-C', RAIZ, 'ls-files', '-z', 'docs/respaldo-auto/a1578a43'], capture_output=True, text=True).stdout.split('\0'); fs = [x for x in fs if x]
    mb = ('%.1f' % (sum(os.path.getsize(f'{RAIZ}/{x}') for x in fs) / 1e6)).replace('.', ',')
    kbd = ('%.1f' % (os.path.getsize(f'{RAIZ}/docs/DECISIONES.md') / 1000)).replace('.', ','); kbe = ('%.1f' % (os.path.getsize(f'{RAIZ}/docs/ESTADO.md') / 1000)).replace('.', ',')
    nl = open(f'{RAIZ}/docs/ESTADO.md', encoding='utf-8').read().count('\n')
    debe = ['%d archivos .md, %s MB (suma del tamaño de los archivos, no del disco)' % (len(fs), mb), 'DECISIONES.md (%s KB; tamaños medidos hoy)' % kbd, 'ESTADO.md (%d líneas, %s KB)' % (nl, kbe),
            'Muestra la versión del 9 oct hasta que des el «dale»', 'ya contestaste «a» el 10 oct; falta pegar el texto', 'no hay servidor, pero Hacienda ve quién usa la app',
            'Hoy esos consejos son las 56 frases que rotan en Tu plata']
    for s in debe:
        if s not in vis: return 'la página no dice: %s' % s
    if len(fs) < 100 or not mb.startswith('7,'): return 'a1578a43 ya no pesa lo esperado (%s MB en %d archivos): revisar el texto' % (mb, len(fs))
def t_dudas_notas(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', 390)
    r = pg.evaluate("""()=>[...document.querySelectorAll('#b1 article.p-item')].slice(13).map(a=>({k:a.dataset.key,t:a.querySelector('.p-qt').textContent,o:[...a.querySelectorAll('.p-orig')].map(p=>p.textContent),rec:a.querySelector('.p-rec').textContent,tag:!!a.querySelector('.p-rec .p-tag')}))""")
    pm6 = pg.evaluate("document.querySelector('#i-pm6 .p-rec').textContent"); pm6_otras = pg.evaluate("document.querySelectorAll('#i-pm6 .p-otras').length"); ctx.close()
    sec = NOTAS_O.split('### Dudas para Wilmer')[1].split('### Corridas completas (12 oct')[0]
    lin = [l for l in sec.split('\n') if re.match(r'^\d+\. \*\*', l)]
    if len(r) != len(lin): return 'hay %d dudas en la página y %d en las NOTAS' % (len(r), len(lin))
    opc = re.search(r'No dijo cuáles de los tres \([^)]*\)\.', NOTAS_O).group(0)
    for l, x in zip(lin, r):
        n = int(l.split('.')[0]); partes = l.split('**'); tit = partes[1].strip().rstrip('.:'); resto = plano(''.join(partes[2:]).replace('`', ''))
        if plano(x['t']) != tit: return 'duda %d: el título es %r; en las NOTAS %r' % (n, x['t'], tit)
        if resto[:1].islower() or resto[:1] == '(': resto = plano(partes[1]) + ' ' + resto
        if plano(x['o'][0]) != resto: return 'duda %d: el texto no es el de las NOTAS (tal cual): %r' % (n, x['o'][0][:80])
        if n == 12 and (len(x['o']) != 2 or plano(x['o'][1]) != plano(opc)): return 'duda 12: falta la frase de las tres opciones de las NOTAS'
        sin = n in (2, 6, 8, 9, 11, 12) or n > 12
        if sin and not x['rec'].startswith('Sin recomendación escrita todavía'): return 'duda %d debería decir «Sin recomendación escrita todavía»: %r' % (n, x['rec'][:50])
        if not sin and x['rec'].startswith('Sin recomendación'): return 'duda %d tiene recomendación del plan y la página no la trae' % n
    d3 = next(x for x in r if x['k'] == 'd3'); d7 = next(x for x in r if x['k'] == 'd7')
    if not d3['tag'] or 'l. 441' not in d3['rec'] or 'quien gana al día tiene su propio modo' not in d3['rec']: return 'la duda 3 no trae la propuesta del plan marcada: %r' % d3['rec'][:80]
    plan441 = PLAN.split('\n')[440]
    if 'es para todas las personas, y quien gana al día tiene su propio modo' not in plan441: return 'la línea 441 del plan ya no dice eso'
    for nombre, x, c19 in (('duda 7', d7['rec'], 'comisiones y cargos baja tu deuda'), ('PM6', pm6, 'intereses, comisiones y cargos')):
        if c19 not in x or 'Calculado con tu tasa' not in x or 'las dos' not in x: return '%s: las dos propuestas de C18 y C19 no van juntas en la recomendación: %r' % (nombre, x[:100])
    if pm6_otras: return 'PM6 sigue con una segunda propuesta aparte (como alternativa)'
def t_sin_recomendacion(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', 390); abrir_todo(pg)
    r = pg.evaluate("({vis:document.body.innerText,sin:[...document.querySelectorAll('.p-rec.p-sin')].map(p=>[p.closest('article').dataset.key,p.textContent])})"); ctx.close()
    if re.search(r'no está en el archivo', r['vis'], re.I): return 'sigue diciendo «no está en el archivo»'
    mal = [k for k, tx in r['sin'] if k != 'w21' and not tx.startswith('Sin recomendación escrita todavía')]
    if mal: return 'sin recomendación mal escrito en: %s' % mal
    n = len([1 for k, _ in r['sin'] if k != 'w21'])
    if n < 12 or r['vis'].count('Sin recomendación escrita todavía') != n: return '%d textos «Sin recomendación…» de %d tarjetas sin recomendación (son al menos 12: 6 dudas, 4 del plan, enlaces, W52 y las dudas nuevas)' % (r['vis'].count('Sin recomendación escrita todavía'), n)
def t_sin_recursos(b, base, f):
    t = open(f'{DIR[0]}/{f}.html', encoding='utf-8').read()[len(ESQ):]
    if re.search(r'<script[^>]+src=|<link\b|@import|url\(\s*[\'"]?https?:|<iframe|<object|<embed|<form\b|\bfetch\s*\(|XMLHttpRequest|<img[^>]+src="(https?:|//)', t, re.I): return 'usa recursos externos, formularios o red'
    if 'data:image' in t or re.search(r'[A-Za-z0-9+/]{300,}={0,2}', t): return 'trae imágenes o texto en base64'
    if re.search(r'\b(alert|confirm|prompt|print)\s*\(|download\s*=|createObjectURL', t): return 'usa alert/confirm/descargas'
    if re.search(r'^\s*const WEBP\s*=', t, re.M): return 'trae la línea del arte (const WEBP=)'
def t_sin_modelos(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', 390); abrir_todo(pg)
    vis = pg.evaluate("document.body.innerText + ' ' + [...document.querySelectorAll('img')].map(i=>i.alt).join(' ')")
    fuera = pg.evaluate("(()=>{const c=document.body.cloneNode(true);c.querySelectorAll('pre').forEach(p=>p.remove());return c.innerText})()"); ctx.close()
    t = open(f'{DIR[0]}/{f}.html', encoding='utf-8').read(); t_sin_pre = re.sub(r'<pre\b.*?</pre>', '', t, flags=re.S)
    # «Claude» suelto solo puede estar dentro de los bloques que se copian tal cual (son texto de los archivos fuente); los nombres de modelos, en ningún lado
    for nom, s, claude in (('el texto visible', vis, False), ('el texto visible fuera de los bloques', fuera, True), ('el HTML', t, False), ('el HTML fuera de los bloques', t_sin_pre, True)):
        m = RX_MODELOS.search(s) or (RX_CLAUDE.search(s) if claude else None)
        if m: return '%s nombra un modelo: %r (%r)' % (nom, m.group(0), s[max(0, m.start() - 30):m.end() + 30])
    for arch in ('build.py', 'plantilla.html', 'probar.py', 'NOTAS.md'):
        p = f'{AQUI}/{arch}'
        if os.path.exists(p):
            m = RX_MODELOS.search(open(p, encoding='utf-8').read())
            if m: return '%s nombra un modelo: %r' % (arch, m.group(0))
def t_noche(b, base, f):
    def bg(tema, attr=None):
        ctx, pg = pagina(b, f'{base}/{f}.html', tema=tema)
        if attr: pg.evaluate("document.documentElement.setAttribute('data-theme','%s')" % attr)
        r = pg.evaluate("(()=>{const c=x=>getComputedStyle(x);return [c(document.body).backgroundColor,c(document.querySelector('.p-q')).backgroundColor,c(document.body).color,c(document.querySelector('.p-nt')).backgroundColor]})()"); ctx.close(); return r
    hexrgb = lambda h: 'rgb(%d, %d, %d)' % tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
    d = bg('dark'); l = bg('light'); dd = bg('light', 'dark'); ll = bg('dark', 'light')
    if d[0] != hexrgb('#202532') or d[1] != hexrgb('#272E3D') or d[2] != hexrgb('#F6F1E7'): return 'noche (sistema) sin colores de token: %s' % d
    if l[0] != hexrgb('#F6F1E7') or l[1] != hexrgb('#FBF8F1') or l[2] != hexrgb('#252B3A'): return 'día sin colores de token: %s' % l
    if dd[0] != hexrgb('#202532') or dd[3] != hexrgb('#202532'): return 'data-theme=dark no cambia: %s' % dd
    if ll[0] != hexrgb('#F6F1E7'): return 'data-theme=light no cambia: %s' % ll
def t_contrato(b, base, f):
    t0 = open(f'{DIR[0]}/{f}.html', encoding='utf-8').read(); t = t0[len(ESQ):-len('</body></html>')]
    if re.search(r'<\s*(html|head|body)\b', t, re.I): return 'trae html/head/body'
    if not t.startswith('<title>Resumen del lunes</title>'): return 'el título no está arriba o no es «Resumen del lunes»'
    if len('Resumen del lunes'.split()) not in (2, 3, 4): return 'el título no tiene de 2 a 4 palabras'
    css = t.split('</style>')[0]
    for tok in ('--ink', '--card', '--text', '--cta'):
        if css.count(tok + ':') < 3: return 'el token %s no está en :root y en los dos bloques oscuros' % tok
    if 'prefers-color-scheme:dark){:root:not([data-theme="light"])' not in css or ':root[data-theme="dark"]' not in css: return 'faltan los dos bloques oscuros'
    if not re.search(r'body\{[^}]*background:var\(--ink\)', css): return 'el body no tiene fondo de token'
    nuevos = set(h.upper() for h in re.findall(r'#[0-9a-fA-F]{6}\b', css)) - HEX_APP
    if nuevos: return 'colores que no son de la app: %s' % sorted(nuevos)
    if re.search(r'\(\?<[=!]', t): return 'lookbehind'
    if os.path.getsize(A.html) >= 200 * 1024: return 'el index.html pesa %d bytes (200 KB o más)' % os.path.getsize(A.html)
    if any(ord(c) > 127 for c in t): return 'no es ASCII puro'
    if not re.search(r'name="viewport"', t0): return 'sin viewport'
FRASES_FUENTE = [  # lo que el bloque 2 dice de la hoja del ingreso tiene que estar en el build.py de esa página
 ('es el arreglo que ya aprobaste en «Sus datos» del gasto del año', 'docs/investigacion/2026-10-12/hoja-ingreso/build.py'),
 ('deja el 2 × 2 y es la única donde la sugerencia del aguinaldo se ve sin tocar nada', 'docs/investigacion/2026-10-12/hoja-ingreso/build.py'),
 ('un toque más para cambiar el monto, y es la que más texto deja de las tres', 'docs/investigacion/2026-10-12/hoja-ingreso/build.py'),
 ('Cuatro cajitas (lo que te llega cada mes, día de pago, aguinaldo, salario escolar)', None),
 ('Hay que probarlo con el gesto de atrás del iPhone', 'docs/investigacion/2026-10-12/plan-maquetas-a-app.md'),
 ('Te armo opciones con maqueta', 'docs/investigacion/2026-10-12/plan-maquetas-a-app.md'),
 ('se lo puedo pasar a un revisor de inglés', 'docs/investigacion/2026-10-12/plan-maquetas-a-app.md'),
 ('Hacienda ve quién usa la app', 'docs/investigacion/2026-10-12/propuesta-spec-X1-tipo-de-cambio.md'),
 ('es la que más texto deja de las tres', None),
]
def t_no_comprobado(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', 390)
    r = pg.evaluate("(()=>{const e=document.querySelector('.p-nocomp'),en=document.querySelector('.p-end');return {t:e&&e.textContent,antes:!!e&&!!(e.compareDocumentPosition(en)&Node.DOCUMENT_POSITION_FOLLOWING),visible:!!e&&e.checkVisibility()}})()"); ctx.close()
    if not r['t'] or not r['t'].startswith('No comprobado en: iPhone, Safari de iOS, visor de claude.ai.'): return 'la línea «No comprobado en…» no está o cambió: %r' % r['t']
    if not (r['antes'] and r['visible']): return 'la línea «No comprobado en…» tiene que verse al final, antes de lo que se copia: %s' % r
def t_citas(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', 390); abrir_todo(pg); vis = plano(pg.evaluate("document.body.innerText")); ctx.close()
    for frase, arch in FRASES_FUENTE:
        if arch and frase.lower() not in plano(fuente(arch)).lower(): return 'la frase ya no está en %s: %s' % (arch, frase[:40])
        if frase.lower() not in vis.lower(): return 'la página no trae la frase de la fuente: %s' % frase[:50]
    for frase, arch in CITAS:
        if frase not in plano(fuente(arch)): return 'la frase ya no está en %s: %s' % (arch, frase[:40])
        if frase not in vis: return 'la página no trae la frase de Wilmer: %s' % frase[:50]
def t_cobertura(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', 390)
    r = pg.evaluate("""()=>({
      cambios:[...document.querySelectorAll('#b1 article.p-item')].slice(0,13).map(a=>a.querySelector('.p-qn').textContent),
      dudas:[...document.querySelectorAll('#b1 article.p-item')].slice(13).map(a=>a.querySelector('.p-qn').textContent),
      dec:[...document.querySelectorAll('#b5 article.p-item')].map(a=>a.querySelector('.p-qn').textContent),
      pre:[...document.querySelectorAll('#b4 article.p-item')].length,
      fases:[...document.querySelectorAll('#b5 .p-fn')].map(e=>e.firstChild.textContent),
      fnom:[...document.querySelectorAll('#b5 .p-ft')].map(e=>e.textContent),
      choques:[...document.querySelectorAll('#b5 .p-ch li>b')].map(e=>e.textContent),
      b5ctx:document.querySelector('#b5 .p-box').textContent, b4ctx:document.querySelector('#b4 .p-box').textContent,
      secs:[...document.querySelectorAll('section[data-block] h2')].map(h=>h.textContent)})""")
    ctx.close()
    if r['cambios'] != COD_CAMBIOS: return 'los cambios del bloque 1 son %s; en las NOTAS: %s' % (r['cambios'], COD_CAMBIOS)
    if r['dudas'] != ['D%d' % i for i in range(1, N_DUDAS + 1)]: return 'dudas %s; en las NOTAS hay %d' % (r['dudas'], N_DUDAS)
    if r['dec'] != COD_PLAN + COD_X1: return 'decisiones %s; el plan y X1 traen %s' % (r['dec'], COD_PLAN + COD_X1)
    if r['pre'] != N_PREG: return 'preguntas de la casa %d; el archivo trae %d' % (r['pre'], N_PREG)
    if [int(x) for x in r['fases']] != [c for _, c in FASES] or sum(c for _, c in FASES) != 43: return 'puntos por fase %s; el plan trae %s' % (r['fases'], [c for _, c in FASES])
    nombres = [re.sub(r'\s*\(.*\)\s*$', '', n.replace('### ', '')) for n, _ in FASES]
    if r['fnom'] != nombres: return 'nombres de fase %s; el plan trae %s' % (r['fnom'], nombres)
    esp = [c for c in ('C1', 'C3', 'C5', 'C13', 'C14', 'C18', 'C19', 'C20', 'C21')]
    if [x for y in r['choques'] for x in y.split()] != esp or not set(esp) <= CHOQUES_PLAN: return 'choques %s; el plan trae %s' % (r['choques'], sorted(CHOQUES_PLAN))
    if '43 puntos en 6 fases' not in r['b5ctx']: return 'el total de puntos no es 43: %r' % r['b5ctx'][:40]
    nfen = len(re.findall(r'^```', PC.split('## P0.')[1].split('**Plan B')[0], re.M)) // 2
    if '13 prompts, P0 a P12, en ingl' not in r['b4ctx'] or 'Son %d bloques' % nfen not in r['b4ctx']: return 'la cuenta de prompts no cuadra con el archivo (%d bloques): %r' % (nfen, r['b4ctx'][:90])
    if r['secs'] != ['Maqueta O cerrada', 'Hoja del ingreso', 'Maqueta del PRO', 'Prompts de la casa', 'Plan de las maquetas a la app', 'Instrucciones personales', 'Mensaje para el chat de la app', 'W52: el respaldo automático', 'Lo que pediste copiar']: return 'títulos de bloque: %s' % r['secs']
def t_toggle(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', 390)
    est = lambda: pg.evaluate("(()=>{const ba=document.querySelector('#i-o3c .p-ba');return [ba.dataset.ver,ba.querySelector('.p-fa img').checkVisibility(),ba.querySelector('.p-fd img').checkVisibility(),[...ba.querySelectorAll('.p-sg')].map(b=>b.getAttribute('aria-pressed'))]})()")
    a = est(); pg.locator('#i-o3c .p-ba .p-sg[data-v="antes"]').first.click(); pg.wait_for_timeout(100); d = est()
    noche = pg.evaluate("[...document.querySelectorAll('.p-fa img,.p-fd img')].filter(i=>/de noche/.test(i.alt)).every(i=>i.closest('details')&&!i.closest('details').open)")
    dia = pg.evaluate("[...document.querySelectorAll('.p-fa img,.p-fd img')].filter(i=>/de día/.test(i.alt)).every(i=>!i.closest('details'))"); ctx.close()
    ctx, pg = pagina(b, f'{base}/{f}.html', 1100)
    ancho = pg.evaluate("(()=>{const ba=document.querySelector('#i-o3c .p-ba');return [ba.querySelector('.p-fa img').checkVisibility(),ba.querySelector('.p-fd img').checkVisibility(),ba.querySelector('.p-seg').checkVisibility()]})()"); ctx.close()
    if a != ['despues', False, True, ['false', 'true']]: return 'al abrir debería verse solo «Después»: %s' % a
    if d != ['antes', True, False, ['true', 'false']]: return 'al tocar «Antes» debería verse solo el antes: %s' % d
    if ancho != [True, True, False]: return 'a 1100 px se ven los dos lado a lado y sin selector: %s' % ancho
    if not noche or not dia: return 'las de noche van plegadas y las de día no: noche %s, día %s' % (noche, dia)
def t_recordar(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html'); marcar(pg, 'pm3', 'otra cosa'); nota(pg, 'x1a', 'con el BCCR primero'); pg.reload(); pg.wait_for_timeout(300)
    r = pg.evaluate("({m:document.querySelector('#i-pm3 .p-mk[aria-pressed=\"true\"]')&&document.querySelector('#i-pm3 .p-mk[aria-pressed=\"true\"]').dataset.out,n:document.getElementById('n-x1a').value,s:document.getElementById('salida').value})"); ctx.close()
    if r['m'] != 'otra cosa' or r['n'] != 'con el BCCR primero' or 'X1-a' not in r['s']: return 'al recargar quedó %s' % r
def t_sin_ls(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', antes="Object.defineProperty(window,'localStorage',{get(){throw new Error('SecurityError')}})")
    marcar(pg, 'o3c', 'bien'); nota(pg, 'o3c', 'sin guardado'); e = pg.errs; s = salida(pg); ctx.close()
    if e or 'O3c Carrusel de logros: bien — sin guardado' not in s: return 'sin localStorage: errores %s, salida %r' % (e[:1], s)
def t_ls_roto(b, base, f):
    ctx, pg = pagina(b, f'{base}/{f}.html', antes="localStorage.setItem('resumenLunes.v1','{\"m\":{\"o3c\":\"<img src=x onerror=alert(1)>\",\"__proto__\":\"x\"},\"n\":{\"d1\":\"hola\",\"constructor\":\"y\"}}')")
    r = pg.evaluate("({n:document.getElementById('n-d1').value,m:document.querySelectorAll('.p-mk[aria-pressed=\"true\"]').length,s:document.getElementById('salida').value})"); e = pg.errs; ctx.close()
    if e or r['n'] != 'hola' or r['m'] != 0 or r['s'] != 'Resumen del lunes 12 oct\nDuda 1 (S1b, dos números) — hola': return 'con datos guardados raros (marca inventada, __proto__): %s %s' % (r, e[:1])
def t_barra(b, base, f):
    for w in (320, 390):
        ctx, pg = pagina(b, f'{base}/{f}.html', w); marcar(pg, 'o3c', 'bien'); malos = []
        for y in ('0', 'document.body.scrollHeight/2', 'document.body.scrollHeight'):
            pg.evaluate("window.scrollTo({top:%s,behavior:'instant'})" % y); pg.wait_for_timeout(80)
            r = pg.evaluate("""()=>{const b=document.getElementById('barra'),r=b.getBoundingClientRect(),c=document.getElementById('copiar');return {pos:getComputedStyle(b).position,bottom:Math.round(r.bottom),H:innerHeight,txt:c.textContent}}""")
            if r['pos'] != 'fixed' or abs(r['bottom'] - r['H']) > 1 or r['txt'] != 'Copiar mis comentarios (1)': malos.append(r)
        pg.evaluate("window.scrollTo({top:document.body.scrollHeight,behavior:'instant'})"); pg.wait_for_timeout(150)
        t = pg.evaluate("""()=>({barTop:Math.round(document.getElementById('barra').getBoundingClientRect().top),endBottom:Math.round(document.querySelector('.p-end').getBoundingClientRect().bottom)})"""); ctx.close()
        if malos: return 'a %d px la barra: %s' % (w, malos[0])
        if t['endBottom'] > t['barTop'] + 1: return 'a %d px la barra tapa el final: %s' % (w, t)

PRUEBAS = [('desborde', t_desborde), ('botones', t_botones), ('letra', t_letra), ('consola', t_consola), ('origen', t_origen), ('imagenes', t_imagenes), ('imagenes_cargan', t_imagenes_cargan), ('cajas', t_cajas), ('marcas', t_marcas),
           ('copiar', t_copiar), ('copiar_falla', t_copiar_falla), ('bloques_exactos', t_bloques_exactos), ('frases', t_frases), ('enlace_ingreso', t_enlace_ingreso), ('enlace_prueba', t_enlace_prueba), ('bloque3', t_bloque3), ('w6_botones', t_w6_botones), ('prompts_orden', t_prompts_orden), ('textos_revisor', t_textos_revisor), ('dudas_notas', t_dudas_notas), ('sin_recomendacion', t_sin_recomendacion),
           ('sin_recursos', t_sin_recursos), ('sin_modelos', t_sin_modelos), ('noche', t_noche), ('contrato', t_contrato),
           ('citas', t_citas), ('no_comprobado', t_no_comprobado), ('cobertura', t_cobertura), ('toggle', t_toggle), ('recordar', t_recordar), ('sin_ls', t_sin_ls), ('ls_roto', t_ls_roto), ('barra', t_barra)]

def sab(txt):
    def j(a, c, s=None):
        s = txt if s is None else s
        if a not in s: raise SystemExit('el sabotaje no encontró: ' + a[:70])
        return s.replace(a, c, 1)
    return {
     'desborde': j('<main>', '<main><div style="width:640px;height:5px"></div>'),
     'botones': j('</style>', '.p-mk{min-height:30px!important;padding:2px!important}</style>'),
     'letra': j('</style>', '.p-nota{font-size:12px}</style>'),
     'consola': j('<script>\n(function(){', '<script>throw new Error("roto a prop\\u00f3sito")</script><script>\n(function(){'),
     'origen': j('</main>', '<img src="https://example.com/x.png" width="1" height="1" alt=""></main>'),
     'imagenes': j('src="imagenes/o4-w2-antes-dia.jpg"', 'src="imagenes/o4-w2-antes-dia-roto.jpg"'),
     'imagenes_cargan': j('src="imagenes/o4-w2-antes-dia.jpg"', 'src="bueno.html"'),
     'cajas': j('<textarea class="p-nt" id="n-d7"', '<input class="p-nt" id="n-d7"'),
     'marcas': j('<p class="p-rec p-sin">', '<p class="p-rec">'),
     'copiar': j("' \\u2014 '+t", "' - '+t"),
     'copiar_falla': j('sal.focus();sal.select();', ''),
     'bloques_exactos': j(ent('Cómo pedir y gastar menos'), ent('Como pedir y gastar menos')),
     'frases': j(ent('Interest and insurance do not lower your debt.'), ent('Interest and insurance do lower your debt.')),
     'enlace_ingreso': j('href="%s"' % URL_INGRESO, 'href="#"'),
     'enlace_prueba': j('GqTeETmvDhNEdukXnhDh9P</a>', 'GqTeETmvDhNEdukXnhDh9Q</a>'),
     'bloque3': j(ent('sin revisar todavía'), ent('ya revisada')),
     'w6_botones': j('data-v="antes" aria-pressed="false">La nueva</button>', 'data-v="antes" aria-pressed="false">Antes</button>'),
     'prompts_orden': j('P2 &#183; La misma escena', 'P7 &#183; La misma escena'),
     'textos_revisor': j('7,6 MB', '9,1 MB'),
     'dudas_notas': j(ent('₡3,100 con 31)'), ent('₡3,100 con 30)')),
     'sin_recomendacion': j('Sin recomendaci&#243;n escrita todav&#237;a.', 'Recomendaci&#243;n: no est&#225; en el archivo.'),
     'sin_recursos': j('</main>', '<link rel="stylesheet" href="https://example.com/x.css"></main>'),
     'sin_modelos': j('Resumen del lunes</h1>', 'Resumen del lunes ' + codecs.decode('Fbaarg', 'rot13') + '</h1>'),
     'noche': j('@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){', '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]):not(html){'),
     'contrato': '<html><body>' + txt,
     'citas': j(ent('«3 carrusel grande»'), ent('«3 carrusel chico»')),
     'no_comprobado': j('No comprobado en: iPhone, Safari de iOS, visor de claude.ai.', 'Comprobado en iPhone.'),
     'cobertura': j('<span class="p-fn">13<small>', '<span class="p-fn">12<small>'),
     'toggle': j('.p-ba[data-ver="antes"] .p-fd,.p-ba[data-ver="despues"] .p-fa{display:none}', '.p-ba[data-ver="antes"] .p-fdx{display:none}'),
     'recordar': j('function guardar(){ls(', 'function guardar(){return;ls('),
     'sin_ls': j('function ls(f){try{return f(window.localStorage)}catch(e){return null}}', 'function ls(f){return f(window.localStorage)}'),
     'ls_roto': j("if(H.call(m0,k)&&typeof m0[k]==='string'){var bs=por[k].querySelectorAll('.p-mk');for(var i=0;i<bs.length;i++){if(bs[i].getAttribute('data-out')===m0[k])st.m[k]=m0[k]}}", "if(H.call(m0,k)&&typeof m0[k]==='string')st.m[k]=m0[k];"),
     'barra': j('.p-bar{position:fixed;', '.p-bar{position:static;'),
    }

def correr(fn, b, base, f):
    try: return fn(b, base, f)
    except Exception as e: return 'reventó: ' + str(e).split('\n')[0][:140]

def main():
    d = tempfile.mkdtemp(prefix='prb-', dir=f'{SP}/resumen'); DIR[0] = d
    bruto = open(A.html, encoding='utf-8').read(); preparar(bruto, d, 'bueno')
    os.symlink(os.path.join(os.path.dirname(os.path.abspath(A.html)), 'imagenes'), f'{d}/imagenes')
    srv = servir(d); base = f'http://127.0.0.1:{srv.server_address[1]}'; malas = 0; vistas = 0
    pr = [(n, fn) for n, fn in PRUEBAS if not A.solo or n == A.solo]
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        print('--- página buena')
        for nom, fn in pr:
            r = correr(fn, b, base, 'bueno'); print(('OK    ' if r is None else 'FALLA ') + nom + ('' if r is None else ': ' + r)); malas += r is not None
        if A.capturas:
            os.makedirs(A.capturas, exist_ok=True)
            for w, tema in ((390, 'light'), (390, 'dark'), (320, 'light'), (1100, 'light')):
                ctx, pg = pagina(b, f'{base}/bueno.html', w, tema); pg.set_default_timeout(120000)
                for y in range(0, pg.evaluate('document.documentElement.scrollHeight'), 700): pg.evaluate("window.scrollTo({top:%d,behavior:'instant'})" % y); pg.wait_for_timeout(40)
                pg.wait_for_timeout(800); pg.evaluate("window.scrollTo({top:0,behavior:'instant'})")
                pg.screenshot(path=f'{A.capturas}/pag-{w}-{tema}.png', full_page=True, timeout=120000); ctx.close()
        if not A.sin_sabotaje:
            print('--- sabotajes: cada prueba tiene que fallar con la página rota')
            S = sab(bruto); fn = dict(PRUEBAS)
            for nom, roto in S.items():
                if A.solo and nom != A.solo: continue
                if roto is None: continue
                preparar(roto, d, 'roto-' + nom); r = correr(fn[nom], b, base, 'roto-' + nom)
                print(('VISTA FALLAR ' if r else 'NO FALLÓ     ') + nom + (': ' + r[:110] if r else '')); malas += r is None; vistas += bool(r)
        b.close()
    srv.shutdown(); shutil.rmtree(d, ignore_errors=True)
    print('PRUEBAS:', len(pr), '| sabotajes vistos fallar:', vistas, 'de', len(pr) if not A.sin_sabotaje else 0)
    print('RESULTADO:', 'todo bien' if not malas else '%d problemas' % malas); sys.exit(1 if malas else 0)
main()
