# [Q, 13 oct] Prueba de la maqueta Q publicable (maq-Q-pub/; adaptada de P/pub/probar_P.py): Chromium, envuelta como la sirve el visor. Sin WebKit (no está instalado en este contenedor). Uso: python3 probar_Q.py [parte ...]
# Partes: archivos basica q marco peso. SK_SIN=1 usa el esqueleto mínimo (sin body{margin:0} ni [hidden]!important).
# Para ver que puede fallar: PUB=carpeta corre sobre otra navegable (con la de la O, maq-O-pub, fallan las del PRO); se muestra en NOTAS.
import sys, hashlib; sys.path.insert(0, '.')
from comun import *
import comun
if os.environ.get('PUB'): PUB = comun.PUB = os.environ['PUB']   # la navegable que se prueba (por defecto maq-Q-pub)
R = []
def chk(nombre, cond, det=''):
    R.append((nombre, bool(cond), det)); print(('OK   ' if cond else 'FALLA'), nombre, ('· ' + str(det)[:260]) if (det != '' and not cond) else '')
ANCHOS = ((320, 568), (360, 740), (384, 800), (390, 844), (414, 896))
def abrir_panel(pg):
    if pg.evaluate("document.getElementById('mqPanel').hidden"): pg.click('#mqOpen'); pg.wait_for_timeout(250)
def cerrar_panel(pg):
    if not pg.evaluate("document.getElementById('mqPanel').hidden"): pg.click('#mqCerrar'); pg.wait_for_timeout(200)
def botones_ok(pg, sel):
    return pg.evaluate("""(sel)=>{const m=[];document.querySelectorAll(sel).forEach(b=>{const r=b.getBoundingClientRect();if(r.width&&r.height&&(r.width<44||r.height<44))m.push((b.textContent||'').trim().slice(0,20)+' '+r.width.toFixed(1)+'x'+r.height.toFixed(1))});return m}""", sel)
def cargar(pg, id_):
    abrir_panel(pg); pg.click('#' + id_); pg.wait_for_timeout(500)
    if pg.evaluate("document.getElementById('confirm').classList.contains('open')"): pg.click('#confirmYes'); pg.wait_for_timeout(500)
    pg.evaluate("S.toured=true;S.tips={debts:1,progress:1,money:1};S.name='Wilmer';save();tab='savings';render()"); pg.wait_for_timeout(800)
    pg.add_style_tag(content='.toast{display:none!important}#moreCue{display:none!important}')

def parte_archivos():
    s = open(f'{PUB}/index.html', encoding='utf-8').read()
    chk('título «Homecoming maqueta Q» y ningún «maqueta O», «P», «N» ni «M»', s.count('<title>Homecoming maqueta Q</title>') == 1 and 'Homecoming maqueta O' not in s and 'Homecoming maqueta P' not in s and 'Maqueta O<' not in s and 'Maqueta P<' not in s and 'Maqueta N' not in s and 'Maqueta M' not in s)
    chk('la barra dice «Maqueta Q · PRO · no es tu app»', 'Maqueta Q · PRO</b> · no es tu app' in s)
    chk('misma llave de datos que M y N (homecoming.v7.maqM) y ninguna del prototipo (homecoming.v7.proto)', s.count('homecoming.v7.maqM') >= 1 and 'homecoming.v7.proto' not in s)
    chk('sin manifiesto, sin service worker activo, sin <html>/<head>/<body class>', 'rel="manifest"' not in s and 'if(false&&\'serviceWorker\'' in s and '<html' not in s and '<head>' not in s and '<body class' not in s)
    chk('sin «lookbehind» (lookbehind)', s.count('(?' + '<') == 0)
    PROH = [bytes.fromhex(h).decode() for h in ('636c61756465', '616e7468726f706963', '6f70656e6169', '6770742d', '67656d696e69')] + ['.xlsx']   # nombres de modelos de IA, en hex para que no queden escritos en el repo
    chk('sin nombres de modelos de IA ni xlsx en el texto publicado', all(t not in s.lower() for t in PROH), [t for t in PROH if t in s.lower()])
    chk('el panel ofrece «Ejemplo del PRO», «Cargar datos de ejemplo», «Ejemplo que no alcanza», el PRO en tres (Con el PRO · Sin el PRO · La O, tal cual) y «Quincena como fila»', 'id="mqPro">Ejemplo del PRO' in s and 'id="mqDemo">Cargar datos de ejemplo' in s and 'id="mqTight">Ejemplo que no alcanza' in s and 'data-pro="pro">Con el PRO' in s and 'data-pro="sin">Sin el PRO' in s and 'data-pro="o">La O, tal cual' in s and 'id="mqQuin"' in s and '>Quincena como fila<' in s and 'Quincena como fila' in s)
    chk('la carpeta tiene solo index.html, stk e icons', sorted(os.listdir(PUB)) == ['icons', 'index.html', 'stk'], sorted(os.listdir(PUB)))
    # 14 oct: la escena de la bienvenida es un archivo aparte dentro de stk/ (la página lo pide con la ruta relativa stk/escena-bienvenida-780.webp)
    f = f'{PUB}/stk/escena-bienvenida-780.webp'
    try:
        from PIL import Image
        im = Image.open(f); dim = im.size; fmt = im.format; meta = [k for k in im.info if k in ('exif', 'xmp', 'icc_profile')]
    except Exception as e: dim = fmt = meta = str(e)[:80]
    chk('la escena de la bienvenida: stk/escena-bienvenida-780.webp existe, es WEBP de 780 × 582, pesa 110 KB o menos, sin metadatos, y el index la pide con esa ruta', os.path.isfile(f) and fmt == 'WEBP' and dim == (780, 582) and os.path.getsize(f) <= 110 * 1024 and meta == [] and s.count('src="stk/escena-bienvenida-780.webp"') == 1, (fmt, dim, os.path.getsize(f) if os.path.isfile(f) else None, meta))


def parte_basica(b, url):
    for W, H in ANCHOS:
        for tema in ('light', 'dark'):
            ctx, pg = pagina(b, url, W, H, tema); tag = f'{W}-{tema}'
            d = pg.evaluate("""()=>{const r=document.getElementById('mqBar').getBoundingClientRect();return {t:document.title,cls:document.body.className,onb:onb(),barH:r.height,barL:r.left,barR:r.right,sw:document.documentElement.scrollWidth,txt:document.getElementById('mqBar').innerText}}""")
            chk(f'{tag} carga: título Q, aj-2, sin el PRO (pp-door) de entrada, bienvenida, barra «Maqueta Q · PRO · no es tu app»', d['t'] == 'Homecoming maqueta Q' and 'aj-2' in d['cls'] and 'pp-door' in d['cls'] and 'pp-on' not in d['cls'] and d['onb'] and 'Maqueta Q · PRO · no es tu app' in d['txt'], d)
            chk(f'{tag} la barra mide >= 44, llega de borde a borde y no hay desborde horizontal', d['barH'] >= 44 and d['barL'] == 0 and d['barR'] == W and d['sw'] == W, d)
            e = pg.evaluate("(()=>{const i=document.querySelector('#view .onb-escena img');if(!i)return null;const a=i.getBoundingClientRect();return {l:a.left,r:a.right,h:Math.round(a.height*10)/10,ok:i.complete&&i.naturalWidth===780,alt:i.getAttribute('alt'),casa:document.querySelectorAll('#view .house-r,#view .hp').length,sw:document.documentElement.scrollWidth}})()")
            chk(f'{tag} la bienvenida trae la escena cargada (780 px), de borde a borde, alt vacío, sin la casa animada y sin scroll de lado', e is not None and e['ok'] and e['l'] == 0 and e['r'] == W and abs(e['h'] - W * 582 / 780) < 1.5 and e['alt'] == '' and e['casa'] == 0 and e['sw'] == W, e)
            abrir_panel(pg)
            p = pg.evaluate("""()=>{const r=document.getElementById('mqPanel').getBoundingClientRect();return {l:r.left,r:r.right,t:r.top,b:r.bottom,sw:document.documentElement.scrollWidth,H:innerHeight}}""")
            chk(f'{tag} panel abierto dentro de la pantalla y sin desborde', p['l'] >= 0 and p['r'] <= W and p['b'] <= p['H'] and p['t'] >= 0 and p['sw'] == W, p)
            mal = botones_ok(pg, '#mqBar button, #mqPanel button'); chk(f'{tag} botones >= 44 x 44', mal == [], mal)
            lt = pg.evaluate("(()=>{const o=[];document.querySelectorAll('#mqPanel button, #mqPanel p, #mqBar span').forEach(e=>{const s=parseFloat(getComputedStyle(e).fontSize);if(s<14)o.push(e.textContent.slice(0,15)+' '+s)});return o})()")
            chk(f'{tag} letra >= 14 px en barra y panel', lt == [], lt)
            chk(f'{tag} sin errores de consola', pg.errs == [], pg.errs)
            ctx.close()


def parte_q(b, url):
    for tema in ('light', 'dark'):
        ctx, pg = pagina(b, url, 390, 844, tema)
        cargar(pg, 'mqDemo')
        r = pg.evaluate("({cls:document.body.className,fila:(document.querySelector('#view .pf-entry .dl')||{}).textContent,antes:(document.querySelector('#view .pf-entry')||{nextElementSibling:{}}).nextElementSibling.className,quin:!!$('pfQuin')})")
        chk(f'{tema} arranca SIN el PRO: Tu plata trae la fila «Anotá lo que gastás» al final y nada de la quincena', 'pp-door' in r['cls'] and 'pp-on' not in r['cls'] and r['fila'] == 'Anotá lo que gastás' and 'e1-endrow' in r['antes'] and not r['quin'], r)
        pg.click('#view .pf-entry [data-action=pf-pro]'); pg.wait_for_timeout(700)
        h = pg.evaluate("({t:document.querySelector('#sheet h3').textContent,seal:(document.querySelector('#sheet .pf-seal')||{}).textContent,b:[...document.querySelectorAll('#sheet .pp-pair .btn')].map(x=>x.textContent)})")
        chk(f'{tema} la fila abre la hoja del PRO con la etiqueta «PRO» y «Activar el PRO» · «Ahora no»', h == {'t': 'Presupuesto PRO', 'seal': 'PRO', 'b': ['Activar el PRO', 'Ahora no']}, h)
        pg.click('#sheet [data-action=pp-see]'); pg.wait_for_timeout(900)
        r = pg.evaluate("({pro:document.body.classList.contains('pp-on'),checked:document.querySelector('#mqPanel [data-pro][aria-checked=true]').dataset.pro,fila:(document.querySelector('#view .pf-entry .val')||{}).textContent})")
        chk(f'{tema} «Activar el PRO» lo prende (el panel lo marca; nada se cobra) y la fila dice «Activo»', r == {'pro': True, 'checked': 'pro', 'fila': 'Activo'}, r)
        cargar(pg, 'mqPro')
        r = pg.evaluate("(()=>{const c=$('mnTot').closest('section.card');return {dentro:c.contains($('pfQ1'))&&c.contains($('pfQ2')),fila:!!document.querySelector('#view .pf-row[data-action=pf-q]'),sem:(document.querySelector('#payOrder .pf-mes [data-action=pf-list]')||{innerText:''}).innerText.replace(/\\s+/g,' '),tip:!!$('moneyTip'),sw:document.documentElement.scrollWidth}})()")
        chk(f'{tema} «Ejemplo del PRO»: las dos cajitas de la quincena dentro de «Tu mes», la línea de la semana y sin «¿Sabías que…?» en Tu plata', r['dentro'] and not r['fila'] and r['sem'].startswith('Esta semana anotaste ₡12,000') and not r['tip'] and r['sw'] == 390, r)
        pg.click('#pfQ2'); pg.wait_for_timeout(700)
        chk(f'{tema} tocar una cajita abre el detalle de la quincena', pg.evaluate("document.getElementById('sheet').classList.contains('open')&&/Por quincena/.test(document.getElementById('sheet').innerText)"))
        pg.evaluate("closeSheet(true)"); pg.wait_for_timeout(300)
        abrir_panel(pg); pg.click('#mqQuin'); pg.wait_for_timeout(400); cerrar_panel(pg); pg.wait_for_timeout(300)
        r = pg.evaluate("({pres:$('mqQuin').getAttribute('aria-pressed'),fila:!!document.querySelector('#payOrder .pf-mes .pf-row[data-action=pf-q]'),caj:document.querySelectorAll('#pfQuin').length})")
        chk(f'{tema} «Quincena como fila» muestra la fila de PF4 B (y no las cajitas) y queda marcado', r == {'pres': 'true', 'fila': True, 'caj': 0}, r)
        abrir_panel(pg); pg.click('#mqQuin'); pg.wait_for_timeout(400); cerrar_panel(pg); pg.wait_for_timeout(300)
        r = pg.evaluate("({pres:$('mqQuin').getAttribute('aria-pressed'),caj:document.querySelectorAll('#pfQuin').length})")
        chk(f'{tema} otra vez, vuelve a las cajitas', r == {'pres': 'false', 'caj': 1}, r)
        cargar(pg, 'mqTight')
        chk(f'{tema} «Ejemplo que no alcanza» carga', pg.evaluate("S.demo==='tight'&&freeCash()<0"))
        chk(f'{tema} sin errores de consola', pg.errs == [], pg.errs)
        ctx.close()
    for tema in ('light', 'dark'):
        ctx, pg = pagina(b, url + '?q=fila', 390, 844, tema)
        cargar(pg, 'mqPro')
        r = pg.evaluate("({pres:$('mqQuin').getAttribute('aria-pressed'),fila:!!document.querySelector('#payOrder .pf-mes .pf-row[data-action=pf-q]'),caj:document.querySelectorAll('#pfQuin').length})")
        chk(f'{tema} con «?q=fila» en la dirección: la fila de entrada y el botón marcado', r == {'pres': 'true', 'fila': True, 'caj': 0}, r)
        ctx.close()

def parte_marco(b, url):
    open(f'{WRAP}/_outer.html', 'w').write('<!doctype html><body style="margin:0"><iframe id=o sandbox="allow-scripts allow-same-origin allow-forms allow-popups allow-downloads" src="/wrapped.html" style="width:390px;height:844px;border:0"></iframe>')
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme='light', has_touch=True, is_mobile=True); pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'favicon' not in m.text and '404' not in m.text else None)
    pg.goto(url.replace('wrapped.html', '_outer.html')); pg.wait_for_timeout(2500)
    fr = [f for f in pg.frames if f.url.endswith('wrapped.html')][0]
    chk('en un marco con sandbox (allow-same-origin): carga y la barra funciona', fr.evaluate("!!document.getElementById('mqBar')&&onb()") and errs == [], errs)
    fr.click('#mqOpen'); fr.click('#mqTight'); pg.wait_for_timeout(700)
    if fr.evaluate("document.getElementById('confirm').classList.contains('open')"): fr.click('#confirmYes'); pg.wait_for_timeout(700)   # la app pregunta antes de cargar un ejemplo si ya hay datos
    chk('en el marco: «Ejemplo que no alcanza» carga el ejemplo', fr.evaluate("S.demo==='tight'"), errs)
    ctx.close()

def parte_peso():
    tot = 0; det = {}
    for sub in ('index.html', 'stk', 'icons'):
        pth = f'{PUB}/{sub}'
        n = os.path.getsize(pth) if os.path.isfile(pth) else sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(pth) for f in fs)
        det[sub] = n; tot += n
    chk('pesa menos de 16 MB (index.html + stk + icons)', tot < 16 * 1024 * 1024, det)
    print('   peso', det, f'total {tot} bytes = {tot/1048576:.2f} MiB')


if __name__ == '__main__':
    partes = sys.argv[1:] or ['archivos', 'basica', 'q', 'marco', 'peso']
    srv, url = servir()
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        if 'archivos' in partes: parte_archivos()
        if 'basica' in partes: parte_basica(b, url)
        if 'q' in partes: parte_q(b, url)
        if 'marco' in partes: parte_marco(b, url)
        b.close()
    if 'peso' in partes: parte_peso()
    srv.shutdown()
    mal = [r for r in R if not r[1]]
    print(f'\nTOTAL {len(R)} comprobaciones, {len(R)-len(mal)} pasan, {len(mal)} fallan')
    for r in mal: print('  FALLA:', r[0])
    sys.exit(1 if mal else 0)
