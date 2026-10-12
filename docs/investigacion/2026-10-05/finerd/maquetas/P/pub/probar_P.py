# Prueba de la maqueta P publicable (maq-P-pub/; copia de probar_O.py de la O con lo del PRO): Chromium y WebKit, envuelta como la sirve el visor. Uso: python3 probar_O.py [parte ...]
# Partes: archivos basica datos marco peso webkit. SK_SIN=1 usa el esqueleto mínimo (sin body{margin:0} ni [hidden]!important).
# Para ver que puede fallar: PUB=carpeta corre sobre otra navegable (con la de la O, maq-O-pub, fallan las del PRO); se muestra en NOTAS.
import sys, hashlib; sys.path.insert(0, '.')
from comun import *
import comun
if os.environ.get('PUB'): PUB = comun.PUB = os.environ['PUB']   # la navegable que se prueba (por defecto maq-P-pub)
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
    chk('título «Homecoming maqueta P» y ningún «maqueta O», «N» ni «M»', s.count('<title>Homecoming maqueta P</title>') == 1 and 'Homecoming maqueta O' not in s and 'Maqueta O<' not in s and 'Maqueta N' not in s and 'Maqueta M' not in s)
    chk('la barra dice «Maqueta P · PRO · no es tu app»', 'Maqueta P · PRO</b> · no es tu app' in s)
    chk('misma llave de datos que M y N (homecoming.v7.maqM) y ninguna del prototipo (homecoming.v7.proto)', s.count('homecoming.v7.maqM') >= 1 and 'homecoming.v7.proto' not in s)
    chk('sin manifiesto, sin service worker activo, sin <html>/<head>/<body class>', 'rel="manifest"' not in s and 'if(false&&\'serviceWorker\'' in s and '<html' not in s and '<head>' not in s and '<body class' not in s)
    chk('sin «(?<» (lookbehind)', s.count('(?<') == 0)
    PROH = [bytes.fromhex(h).decode() for h in ('636c61756465', '616e7468726f706963', '6f70656e6169', '6770742d', '67656d696e69')] + ['.xlsx']   # nombres de modelos de IA, en hex para que no queden escritos en el repo
    chk('sin nombres de modelos de IA ni xlsx en el texto publicado', all(t not in s.lower() for t in PROH), [t for t in PROH if t in s.lower()])
    chk('el panel ofrece «Ejemplo del PRO», «Cargar datos de ejemplo», «Ejemplo que no alcanza» y el PRO en tres (Con el PRO · Sin el PRO · La O, tal cual)', 'id="mqPro">Ejemplo del PRO' in s and 'id="mqDemo">Cargar datos de ejemplo' in s and 'id="mqTight">Ejemplo que no alcanza' in s and 'data-pro="pro">Con el PRO' in s and 'data-pro="sin">Sin el PRO' in s and 'data-pro="o">La O, tal cual' in s)
    chk('la carpeta tiene solo index.html, stk e icons', sorted(os.listdir(PUB)) == ['icons', 'index.html', 'stk'], sorted(os.listdir(PUB)))

def parte_basica(b, url):
    for W, H in ANCHOS:
        for tema in ('light', 'dark'):
            ctx, pg = pagina(b, url, W, H, tema); tag = f'{W}-{tema}'
            d = pg.evaluate("""()=>{const r=document.getElementById('mqBar').getBoundingClientRect();return {t:document.title,cls:document.body.className,onb:onb(),barH:r.height,barL:r.left,barR:r.right,sw:document.documentElement.scrollWidth,txt:document.getElementById('mqBar').innerText}}""")
            chk(f'{tag} carga: título P, aj-2, con el PRO (pp-on) de entrada, bienvenida, barra «Maqueta P · PRO · no es tu app»', d['t'] == 'Homecoming maqueta P' and 'aj-2' in d['cls'] and 'pp-on' in d['cls'] and d['onb'] and 'Maqueta P · PRO · no es tu app' in d['txt'], d)
            chk(f'{tag} la barra mide >= 44, llega de borde a borde y no hay desborde horizontal', d['barH'] >= 44 and d['barL'] == 0 and d['barR'] == W and d['sw'] == W, d)
            abrir_panel(pg)
            p = pg.evaluate("""()=>{const r=document.getElementById('mqPanel').getBoundingClientRect();return {l:r.left,r:r.right,t:r.top,b:r.bottom,sw:document.documentElement.scrollWidth,H:innerHeight}}""")
            chk(f'{tag} panel abierto dentro de la pantalla y sin desborde', p['l'] >= 0 and p['r'] <= W and p['b'] <= p['H'] and p['t'] >= 0 and p['sw'] == W, p)
            mal = botones_ok(pg, '#mqBar button, #mqPanel button'); chk(f'{tag} botones >= 44 x 44', mal == [], mal)
            lt = pg.evaluate("(()=>{const o=[];document.querySelectorAll('#mqPanel button, #mqPanel p, #mqBar span').forEach(e=>{const s=parseFloat(getComputedStyle(e).fontSize);if(s<14)o.push(e.textContent.slice(0,15)+' '+s)});return o})()")
            chk(f'{tag} letra >= 14 px en barra y panel', lt == [], lt)
            chk(f'{tag} sin errores de consola', pg.errs == [], pg.errs)
            ctx.close()

def modo(pg, v):
    abrir_panel(pg); pg.click(f'#mqPanel [data-pro={v}]'); pg.wait_for_timeout(500); cerrar_panel(pg)
def parte_pro(b, url):
    for tema in ('light', 'dark'):
        ctx, pg = pagina(b, url, 390, 844, tema)
        cargar(pg, 'mqPro')
        r = pg.evaluate("({tab:tab,demo:S.demo,pro:document.body.classList.contains('pp-on'),wk:($('ppWk')||{innerText:''}).innerText.replace(/\\s+/g,' '),g:(S.pro&&S.pro.g||[]).length,spent:!!$('ppSpent'),quin:!!$('ppQuin'),bars:document.querySelectorAll('#payOrder .pp-bar').length,sw:document.documentElement.scrollWidth})")
        chk(f'{tema} «Ejemplo del PRO»: con el PRO, «Por semana · unos ₡7,000», tres gastos, la tarjeta de lo gastado, cuatro barras y la quincena', r['demo'] == 'base' and r['pro'] and r['wk'].startswith('Por semana unos ₡7,000') and r['g'] == 3 and r['spent'] and r['quin'] and r['bars'] == 4 and r['sw'] == 390, r)
        pg.click('#ppWk'); pg.wait_for_timeout(700)
        chk(f'{tema} la hoja «Por semana» abre con sus cinco cajitas', pg.evaluate("document.querySelectorAll('#sheet .pp-s2a .mini').length") == 5)
        pg.evaluate("closeSheet(true)"); pg.wait_for_timeout(300)
        modo(pg, 'o')
        r = pg.evaluate("({cls:document.body.className,wk:!!$('wkMini'),pp:!!$('ppWk')||!!$('ppSpent')||!!$('ppQuin'),bars:document.querySelectorAll('.pp-bar').length,checked:document.querySelector('#mqPanel [data-pro][aria-checked=true]').dataset.pro})")
        chk(f'{tema} «La O, tal cual»: vuelve «Por día» y no queda nada del PRO', not ('pp-on' in r['cls'] or 'pp-door' in r['cls']) and r['wk'] and not r['pp'] and r['bars'] == 0 and r['checked'] == 'o', r)
        pg.reload(); pg.wait_for_timeout(1500)
        chk(f'{tema} se recuerda al recargar (sigue «La O»)', pg.evaluate("!document.body.classList.contains('pp-on')&&!document.body.classList.contains('pp-door')&&document.querySelector('#mqPanel [data-pro][aria-checked=true]').dataset.pro==='o'"))
        modo(pg, 'sin'); pg.evaluate("tab='savings';render()"); pg.wait_for_timeout(500)
        pg.click('#payOrder [data-action=ess]'); pg.wait_for_timeout(700)
        chk(f'{tema} «Sin el PRO»: «Lo básico» trae la puerta «Anotar lo que gastás ›»', pg.evaluate("(document.querySelector('#sheet .pp-doors .door')||{}).dataset?.action") == 'pp-offer')
        pg.click('#sheet .pp-doors .door'); pg.wait_for_timeout(700); pg.click('[data-action=pp-see]'); pg.wait_for_timeout(900)
        r = pg.evaluate("({pro:document.body.classList.contains('pp-on'),checked:document.querySelector('#mqPanel [data-pro][aria-checked=true]').dataset.pro,spent:!!$('ppSpent')})")
        chk(f'{tema} «Ver el PRO» en la oferta enciende el PRO y el panel lo marca', r == {'pro': True, 'checked': 'pro', 'spent': True}, r)
        chk(f'{tema} sin errores de consola (PRO)', pg.errs == [], pg.errs)
        ctx.close()

def parte_datos(b, url):
    for tema in ('light', 'dark'):
        ctx, pg = pagina(b, url, 390, 844, tema)
        modo(pg, 'o')
        cargar(pg, 'mqDemo')
        r = pg.evaluate("({tab:tab,demo:S.demo,duo:document.querySelectorAll('#mnDuo .mini').length,fduo:document.querySelectorAll('#fundCard .mini').length,move:!!document.querySelector('[data-action=move]'),sw:document.documentElement.scrollWidth})")
        chk(f'{tema} (la O) «Cargar datos de ejemplo»: Tu plata con las dos cajitas de arriba, las dos del ahorro y sin puerta «Qué podés mover»', r['demo'] == 'base' and r['duo'] == 2 and r['fduo'] == 2 and not r['move'] and r['sw'] == 390, r)
        pg.evaluate("tab='progress';render()"); pg.wait_for_timeout(900)
        r = pg.evaluate("({fr:[...document.querySelectorAll('#jarHero p.body')].map(x=>x.innerText),fig:document.querySelectorAll('.stk-tira figure').length,undo:!!document.querySelector('#paysCard .doors [data-action=undo-pay]'),sw:document.documentElement.scrollWidth})")
        chk(f'{tema} Progreso: frase del tarrito, tira de 26 stickers, «Deshacer» al final, sin desborde', any(x.startswith('Faltan') for x in r['fr']) and r['fig'] == 26 and r['undo'] and r['sw'] == 390, r)
        cargar(pg, 'mqTight')
        r = pg.evaluate("({demo:S.demo,free:freeCash(),puerta:!!document.querySelector('#payOrder [data-action=move]'),tot:($('mnTot')||{innerText:''}).innerText.replace(/\\s+/g,' ')})")
        chk(f'{tema} «Ejemplo que no alcanza»: sale «No alcanza por» y la puerta «Qué podés mover»', r['demo'] == 'tight' and r['free'] < 0 and r['puerta'] and 'No alcanza por' in r['tot'], r)
        pg.click('#payOrder [data-action=move]'); pg.wait_for_timeout(700)
        h = pg.evaluate("({open:document.getElementById('sheet').classList.contains('open'),txt:document.getElementById('sheet').innerText.replace(/\\s+/g,' '),sw:document.documentElement.scrollWidth})")
        chk(f'{tema} la hoja «Qué podés mover» abre con las tres puertas y la frase de «hablá con quien te prestó»', h['open'] and all(x in h['txt'] for x in ('Qué podés mover', 'Bajar el ahorro al mes', 'Bajar lo de más', 'Revisar lo básico', 'hablá con quien te prestó')) and h['sw'] == 390, h)
        chk(f'{tema} sin errores de consola', pg.errs == [], pg.errs)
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

def parte_webkit(p, url):
    b = p.webkit.launch()
    ctx, pg = pagina(b, url, 390, 844, 'light', webkit=True)
    d = pg.evaluate("({t:document.title,sw:document.documentElement.scrollWidth,w:innerWidth,barH:document.getElementById('mqBar').getBoundingClientRect().height,onb:onb()})")
    chk('WebKit 390: carga, barra, bienvenida, sin desborde', d['sw'] == d['w'] == 390 and d['barH'] >= 44 and d['onb'] and d['t'] == 'Homecoming maqueta P', d)
    cargar(pg, 'mqPro'); pg.screenshot(path=f'{CAP}/webkit-tuplata-pro-390.png')
    r = pg.evaluate("({duo:document.querySelectorAll('#mnDuo .mini').length,fduo:document.querySelectorAll('#fundCard .mini').length,pp:!!$('ppWk')&&!!$('ppSpent')&&!!$('ppQuin'),bars:[...document.querySelectorAll('#payOrder .pp-bar')].map(b=>b.getBoundingClientRect().height),sw:document.documentElement.scrollWidth})")
    chk('WebKit 390: Tu plata con el PRO (cajita S2a, lo gastado, quincena, barras de 12 px) y sin desborde', r['duo'] == 2 and r['fduo'] == 2 and r['pp'] and r['bars'] == [12, 12, 12, 12] and r['sw'] == 390, r)
    pg.click('#ppWk'); pg.wait_for_timeout(800); pg.screenshot(path=f'{CAP}/webkit-s2a-390.png')
    chk('WebKit 390: la hoja «Por semana» con cinco cajitas', pg.evaluate("document.querySelectorAll('#sheet .pp-s2a .mini').length") == 5 and pg.evaluate("document.documentElement.scrollWidth") == 390)
    pg.evaluate("closeSheet(true)"); pg.wait_for_timeout(300)
    pg.fill('#ppAmt', '5000'); pg.click('[data-action=pp-add]'); pg.wait_for_timeout(600)
    chk('WebKit 390: anotar ₡5,000 en Tu plata', pg.evaluate("(S.pro.g||[]).length") == 4 and 'Total ₡60,000' in pg.evaluate("$('ppSpent').innerText.replace(/\\s+/g,' ')"))
    modo(pg, 'o'); pg.evaluate("tab='savings';render()"); pg.wait_for_timeout(500)
    pg.evaluate("tab='progress';render()"); pg.wait_for_timeout(900); pg.screenshot(path=f'{CAP}/webkit-progreso-390.png')
    r = pg.evaluate("({fig:document.querySelectorAll('.stk-tira figure').length,ox:getComputedStyle(document.querySelector('.stk-tira')).overflowX,sw:document.documentElement.scrollWidth})")
    chk('WebKit 390: Progreso con la tira que se desliza y sin desborde', r['fig'] == 26 and r['ox'] == 'auto' and r['sw'] == 390, r)
    cargar(pg, 'mqTight'); pg.click('#payOrder [data-action=move]'); pg.wait_for_timeout(800); pg.screenshot(path=f'{CAP}/webkit-mover-390.png')
    chk('WebKit 390: «Qué podés mover» abre', pg.evaluate("document.getElementById('sheet').classList.contains('open')&&/Qué podés mover/.test(document.getElementById('sheet').innerText)"))
    pg.evaluate("closeSheet(true);shMonth()"); pg.wait_for_timeout(900); pg.screenshot(path=f'{CAP}/webkit-pagos-mes-390.png')
    chk('WebKit 390: «Pagos de este mes» con un solo «Ya pagué» y sin desborde', pg.evaluate("document.querySelectorAll('#sheet [data-action=pay]').length")==1 and pg.evaluate("document.documentElement.scrollWidth")==390)
    chk('WebKit 390: sin errores de consola', pg.errs == [], pg.errs)
    ctx.close(); b.close()

if __name__ == '__main__':
    partes = sys.argv[1:] or ['archivos', 'basica', 'pro', 'datos', 'marco', 'peso', 'webkit']
    srv, url = servir()
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        if 'archivos' in partes: parte_archivos()
        if 'basica' in partes: parte_basica(b, url)
        if 'pro' in partes: parte_pro(b, url)
        if 'datos' in partes: parte_datos(b, url)
        if 'marco' in partes: parte_marco(b, url)
        b.close()
        if 'webkit' in partes: parte_webkit(p, url)
    if 'peso' in partes: parte_peso()
    srv.shutdown()
    mal = [r for r in R if not r[1]]
    print(f'\nTOTAL {len(R)} comprobaciones, {len(R)-len(mal)} pasan, {len(mal)} fallan')
    for r in mal: print('  FALLA:', r[0])
    sys.exit(1 if mal else 0)
