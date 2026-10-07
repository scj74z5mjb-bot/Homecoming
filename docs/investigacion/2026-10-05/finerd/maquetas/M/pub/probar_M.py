# Prueba de la maqueta M publicable (maq-M-pub/): Chromium y WebKit, envuelta como la sirve el visor. Uso: python3 probar_M.py [parte ...]
import sys, hashlib; sys.path.insert(0, '.')
from comun import *
from PIL import Image
R = []
def chk(nombre, cond, det=''):
    R.append((nombre, bool(cond), det)); print(('OK   ' if cond else 'FALLA'), nombre, ('· ' + str(det)) if (det != '' and not cond) else '')
def h(s): return hashlib.md5(s.encode()).hexdigest()[:8]
SALIDA_DOC = "(()=>({sw:document.documentElement.scrollWidth,w:innerWidth}))()"
def estado(pg): return pg.evaluate("({cls:document.body.className,onb:onb(),debts:S.debts.length,demo:S.demo||null})")
def abrir_panel(pg):
    if pg.evaluate("document.getElementById('mqPanel').hidden"): pg.click('#mqOpen'); pg.wait_for_timeout(250)
def cerrar_panel(pg):
    if not pg.evaluate("document.getElementById('mqPanel').hidden"): pg.click('#mqCerrar'); pg.wait_for_timeout(200)
def opcion(pg, g, i):
    abrir_panel(pg); pg.click(f'#mqPanel [data-g={g}][data-i="{i}"]'); pg.wait_for_timeout(250)
def cargar_demo(pg):
    abrir_panel(pg); pg.click('#mqDemo'); pg.wait_for_timeout(500)
    if pg.evaluate("document.getElementById('confirm').classList.contains('open')||getComputedStyle(document.getElementById('confirm')).visibility==='visible'&&document.getElementById('confirm').getBoundingClientRect().bottom<=innerHeight+1&&document.getElementById('confirm').getBoundingClientRect().top<innerHeight"):
        pg.click('#confirmYes'); pg.wait_for_timeout(500)
    pg.evaluate("S.toured=true;S.tips={debts:1,progress:1,money:1};S.name='Wilmer';save();tab='today';render()"); pg.wait_for_timeout(700)
    pg.add_style_tag(content='.toast{display:none!important}#moreCue{display:none!important}')
def botones_ok(pg, sel):
    return pg.evaluate("""(sel)=>{const m=[];document.querySelectorAll(sel).forEach(b=>{const r=b.getBoundingClientRect();if(r.width&&r.height&&(r.width<44||r.height<44))m.push((b.textContent||'').trim().slice(0,20)+' '+r.width.toFixed(1)+'x'+r.height.toFixed(1))});return m}""", sel)

def parte_basica(b, url):
    for W, H in ((320, 568), (360, 740), (390, 844)):
        for tema in ('light', 'dark'):
            ctx, pg = pagina(b, url, W, H, tema); tag = f'{W}-{tema}'
            d = pg.evaluate("""()=>{const r=document.getElementById('mqBar').getBoundingClientRect();return {t:document.title,cls:document.body.className,onb:onb(),barH:r.height,barTop:r.top,barL:r.left,barR:r.right,sw:document.documentElement.scrollWidth,w:innerWidth}}""")
            chk(f'{tag} carga: título, menos-texto, bienvenida', d['t'] == 'Homecoming maqueta M' and 'menos-texto' in d['cls'] and d['onb'], d)
            chk(f'{tag} la barra mide >= 44 y llega de borde a borde', d['barH'] >= 44 and d['barL'] == 0 and d['barR'] == W, d)
            chk(f'{tag} sin desborde horizontal (panel cerrado)', d['sw'] == W, d)
            chk(f'{tag} botones de la barra >= 44', botones_ok(pg, '#mqBar button') == [], botones_ok(pg, '#mqBar button'))
            pg.screenshot(path=f'{CAP}/bienvenida-{tag}.png')
            abrir_panel(pg)
            p = pg.evaluate("""()=>{const r=document.getElementById('mqPanel').getBoundingClientRect(),b=document.querySelector('#mqPanel .mq-b');return {l:r.left,r:r.right,t:r.top,b:r.bottom,sw:document.documentElement.scrollWidth,bw:b.scrollWidth,bc:b.clientWidth,H:innerHeight}}""")
            chk(f'{tag} panel abierto dentro de la pantalla', p['l'] >= 0 and p['r'] <= W and p['b'] <= p['H'] and p['t'] >= 0, p)
            chk(f'{tag} panel abierto: sin desborde horizontal', p['sw'] == W and p['bw'] <= p['bc'], p)
            mal = botones_ok(pg, '#mqPanel button'); chk(f'{tag} botones del panel >= 44 x 44', mal == [], mal)
            lt = pg.evaluate("(()=>{const o=[];document.querySelectorAll('#mqPanel button, #mqPanel p, #mqPanel .mq-l, #mqBar span').forEach(e=>{const s=parseFloat(getComputedStyle(e).fontSize);if(s<14)o.push(e.textContent.slice(0,15)+' '+s)});return o})()")
            chk(f'{tag} letra >= 14 px en barra y panel', lt == [], lt)
            pg.screenshot(path=f'{CAP}/panel-{tag}.png')
            # el panel scrolla: baja hasta el final y comprueba que el último botón se alcanza
            pg.evaluate("document.querySelector('#mqPanel .mq-b').scrollTop=99999"); pg.wait_for_timeout(150)
            u = pg.evaluate("(()=>{const r=document.getElementById('mqDemo').getBoundingClientRect(),q=document.getElementById('mqPanel').getBoundingClientRect();return {t:r.top,b:r.bottom,pt:q.top,pb:q.bottom}})()")
            chk(f'{tag} «Cargar datos de ejemplo» se alcanza dentro del panel', u['t'] >= u['pt'] and u['b'] <= u['pb'] + 1, u)
            if W == 320: pg.screenshot(path=f'{CAP}/panel-abajo-{tag}.png')
            chk(f'{tag} sin errores de consola', pg.errs == [], pg.errs)
            ctx.close()

MAPA = {'yp': ['', 'yp-1', 'yp-2', 'yp-3'], 'pf': ['', 'pf-1', 'pf-2', 'pf-3', 'pf-4'], 'bar': ['barras-12', '', 'barras-18'], 'bv': ['', 'bienv-1', 'bienv-2', 'bienv-3'], 'at': ['atras-arriba', '']}
def parte_clases(b, url):
    ctx, pg = pagina(b, url, 390, 844, 'light')
    base = estado(pg)['cls'].split()
    for g, cl in MAPA.items():
        todas = [c for c in cl if c]
        for i, c in enumerate(cl):
            opcion(pg, g, i); cls = estado(pg)['cls'].split()
            ok = all((x in cls) == (x == c) for x in todas)
            sel = pg.evaluate(f"document.querySelector('#mqPanel [data-g={g}][data-i=\"{i}\"]').getAttribute('aria-checked')")
            chk(f'clases {g} opción {i} ({c or "sin clase"})', ok and sel == 'true' and 'menos-texto' in cls, cls)
    # persistencia: elegir, recargar
    for g, i in (('yp', 2), ('pf', 3), ('bar', 2), ('bv', 2), ('at', 0)): opcion(pg, g, i)
    cerrar_panel(pg); pg.reload(); pg.wait_for_timeout(1500)
    cls = estado(pg)['cls'].split()
    chk('lo elegido sobrevive a recargar (clases)', all(c in cls for c in ('yp-2', 'pf-3', 'barras-18', 'bienv-2', 'atras-arriba')), cls)
    abrir_panel(pg)
    marcadas = pg.evaluate("[...document.querySelectorAll('#mqPanel [aria-checked=true]')].map(b=>b.dataset.g+b.dataset.i).sort().join()")
    chk('lo elegido sobrevive a recargar (panel)', marcadas == 'at0,bar2,bv2,pf3,yp2', marcadas)
    chk('clases: sin errores de consola', pg.errs == [], pg.errs)
    ctx.close()

def parte_ejemplo_y_pagar(b, url):
    ctx, pg = pagina(b, url, 390, 844, 'light')
    cargar_demo(pg); e = estado(pg)
    chk('«Cargar datos de ejemplo» carga el ejemplo (S.demo, deudas, fuera de la bienvenida)', e['demo'] == 'base' and e['debts'] > 0 and not e['onb'], e)
    chk('tras cargar el ejemplo no queda el panel ni el velo', pg.evaluate("document.getElementById('mqPanel').hidden&&document.getElementById('mqVeil').hidden"))
    pg.screenshot(path=f'{CAP}/hoy-390-light.png')
    # «Ya pagué» de Hoy: visible, entero y no tapado, con el panel cerrado
    for W, H in ((390, 844), (390, 664), (375, 667)):
        ctx2, pg2 = pagina(b, url, W, H, 'light'); cargar_demo(pg2)
        r = pg2.evaluate("""()=>{const bt=document.querySelector('#view .e3-hero [data-action=pay]');if(!bt)return null;bt.scrollIntoView({block:'nearest'});window.scrollTo(0,0);const q=bt.getBoundingClientRect(),nav=document.querySelector('nav.tabs').getBoundingClientRect();const e=document.elementFromPoint(q.left+q.width/2,q.top+q.height/2);return {t:q.top,b:q.bottom,nav:nav.top,H:innerHeight,tapado:!(e&&(e===bt||bt.contains(e))),txt:bt.textContent.trim()}}""")
        chk(f'{W}x{H} «Ya pagué» de Hoy existe, entero y sin nada encima (panel cerrado)', r and r['t'] >= 0 and r['b'] <= r['nav'] + 0.5 and not r['tapado'], r)
        if (W, H) == (390, 844): pg2.screenshot(path=f'{CAP}/hoy-ya-pague-{W}x{H}.png')
        # control: la barra solo empuja ~53 px; sin barra queda igual de visible (v. maq-M/app)
        ctx2.close()
    # cada variante de «Ya pagué»
    firmas = []; ims = []
    for i in range(4):
        opcion(pg, 'yp', i); cerrar_panel(pg)
        pg.evaluate("tab='today';render();window.scrollTo(0,0)"); pg.wait_for_timeout(600)
        pg.click('#view .e3-hero [data-action=pay]'); pg.wait_for_timeout(1000)
        d = pg.evaluate("""()=>({abierta:document.getElementById('sheet').classList.contains('open')||document.getElementById('sheet').getBoundingClientRect().top<innerHeight-50,tot:!!document.getElementById('pTotal'),int:!!document.getElementById('pInt')||!!document.querySelector('.yp-more'),cls:document.body.className,html:document.getElementById('sheetBody').innerHTML.length})""")
        chk(f'«Ya pagué» abre con yp opción {i}', d['abierta'] and d['tot'] and d['int'] and (i == 0 or MAPA['yp'][i] in d['cls']), d)
        firmas.append(h(pg.evaluate("document.getElementById('sheetBody').innerHTML")))
        pg.screenshot(path=f'{CAP}/yapague-yp{i}.png'); ims.append(Image.open(f'{CAP}/yapague-yp{i}.png'))
        pg.evaluate("closeSheet(true)"); pg.wait_for_timeout(500)
    chk('las 4 versiones de «Ya pagué» son distintas', len(set(firmas)) == 4, firmas)
    # frases: con yp-0, cada pf cambia el texto (se escribe interés 17000)
    textos = []
    for i in range(5):
        opcion(pg, 'yp', 0); opcion(pg, 'pf', i); cerrar_panel(pg)
        pg.evaluate("tab='today';render();window.scrollTo(0,0)"); pg.wait_for_timeout(500)
        pg.click('#view .e3-hero [data-action=pay]'); pg.wait_for_timeout(900)
        pg.fill('#pInt', '17000'); pg.wait_for_timeout(300); pg.evaluate('document.activeElement&&document.activeElement.blur()')
        textos.append(pg.evaluate("document.getElementById('sheetBody').innerText.replace(/\\s+/g,' ')"))
        pg.screenshot(path=f'{CAP}/frase-pf{i}.png')
        pg.evaluate("closeSheet(true)"); pg.wait_for_timeout(400)
    chk('las 5 opciones de frase dan 5 textos distintos', len(set(textos)) == 5, [t[:80] for t in textos])
    chk('F1 dice «Pagaste» con los números', 'Pagaste' in textos[1] and '17,000' in textos[1], textos[1][:200])
    chk('F2, F3 y F4 dicen lo suyo', 'se van al banco' in textos[2] and 'por encima de los intereses' in textos[3] and 'comprobante' in textos[4], [t[:60] for t in textos[2:]])
    opcion(pg, 'pf', 0)
    chk('pagar: sin errores de consola', pg.errs == [], pg.errs)
    ctx.close()
    w = sum(i.width for i in ims) // 2; o = Image.new('RGB', (w + 30, ims[0].height // 2), (255, 255, 255)); x = 0
    for im in ims: o.paste(im.resize((im.width // 2, im.height // 2)), (x, 0)); x += im.width // 2 + 10
    o.save(f'{CAP}/yapague-4-versiones.png')

def parte_bienvenida(b, url):
    # sin datos: se ve directo, sin confirmación
    ctx, pg = pagina(b, url, 390, 844, 'light')
    abrir_panel(pg); pg.click('#mqBienv'); pg.wait_for_timeout(300)
    chk('sin datos: «Ver la bienvenida» no pregunta y la muestra', pg.evaluate("document.getElementById('mqAsk').hidden") and estado(pg)['onb'] and pg.evaluate("document.getElementById('mqCopia').hidden"))
    ctx.close()
    ctx, pg = pagina(b, url, 390, 844, 'light'); cargar_demo(pg)
    antes = pg.evaluate("JSON.stringify(S.debts)"); n = estado(pg)['debts']
    abrir_panel(pg); pg.click('#mqBienv'); pg.wait_for_timeout(300)
    chk('con datos: «Ver la bienvenida» pregunta dentro de la página', not pg.evaluate("document.getElementById('mqAsk').hidden"))
    pg.screenshot(path=f'{CAP}/bienvenida-pregunta.png')
    pg.click('#mqAskNo'); pg.wait_for_timeout(200)
    chk('Cancelar: no pasó nada (datos intactos, sin copia)', not estado(pg)['onb'] and pg.evaluate("localStorage.getItem('maqM.copia')") is None)
    pg.click('#mqBienv'); pg.click('#mqAskYes'); pg.wait_for_timeout(900)
    e = estado(pg)
    chk('«Sí, verla»: muestra la bienvenida, panel cerrado, aviso con «Volver a mis datos»', e['onb'] and pg.evaluate("document.getElementById('mqPanel').hidden&&!document.getElementById('mqCopia').hidden"), e)
    chk('la copia de los datos quedó guardada aparte', pg.evaluate("(localStorage.getItem('maqM.copia')||'').length")>200)
    firmas = []
    for i in range(4):
        opcion(pg, 'bv', i); cerrar_panel(pg); pg.wait_for_timeout(500)
        d = pg.evaluate("({cls:document.body.className,onb:onb(),html:document.getElementById('view').innerHTML,vis:document.getElementById('view').getBoundingClientRect().height>200,sw:document.documentElement.scrollWidth})")
        chk(f'la bienvenida se ve con la opción {i}', d['onb'] and d['vis'] and d['sw'] == 390 and (i == 0 or f'bienv-{i}' in d['cls']), d['cls'])
        firmas.append(h(d['html'])); pg.screenshot(path=f'{CAP}/bienvenida-opcion{i}.png', full_page=False)
        pg.evaluate("window.scrollTo(0,document.body.scrollHeight)"); pg.wait_for_timeout(300); pg.screenshot(path=f'{CAP}/bienvenida-opcion{i}-abajo.png'); pg.evaluate("window.scrollTo(0,0)")
    chk('las 4 bienvenidas son distintas', len(set(firmas)) == 4, firmas)
    # cada una lleva a «Empezar» y a los datos de ejemplo
    pg.click('#mqVolver'); pg.wait_for_timeout(700)
    e = estado(pg)
    chk('«Volver a mis datos»: vuelve el estado de antes (deudas idénticas, fuera de la bienvenida, aviso oculto)', (not e['onb']) and e['debts'] == n and pg.evaluate("JSON.stringify(S.debts)") == antes and pg.evaluate("document.getElementById('mqCopia').hidden&&localStorage.getItem('maqM.copia')===null"), e)
    pg.screenshot(path=f'{CAP}/volver-mis-datos.png')
    # no se pisa la copia: dos veces «ver la bienvenida» seguidas y volver
    abrir_panel(pg); pg.click('#mqBienv'); pg.click('#mqAskYes'); pg.wait_for_timeout(500)
    abrir_panel(pg); pg.click('#mqBienv'); pg.wait_for_timeout(300)
    chk('viendo la bienvenida, volver a pedirla no pregunta', pg.evaluate("document.getElementById('mqAsk').hidden") and estado(pg)['onb'])
    cerrar_panel(pg); pg.click('#mqVolver'); pg.wait_for_timeout(500)
    chk('tras pedirla dos veces, igual vuelven mis datos', estado(pg)['debts'] == n and pg.evaluate("JSON.stringify(S.debts)") == antes)
    # «Empezar» y «Ver con datos de ejemplo» funcionan con cada opción
    for i in (1, 2, 3):
        opcion(pg, 'bv', i); cerrar_panel(pg); abrir_panel(pg); pg.click('#mqBienv'); pg.click('#mqAskYes'); pg.wait_for_timeout(600)
        tiene = pg.evaluate("!!document.querySelector('[data-action=onb-next]')&&!!document.querySelector('[data-action=onb-demo]')")
        chk(f'bienvenida {i}: tiene «Empezar» y «Ver con datos de ejemplo»', tiene)
        pg.evaluate('S.toured=true'); pg.click('[data-action=onb-demo]'); pg.wait_for_timeout(900)   # sin recorrido: es un modal de la app que traba la página
        chk(f'bienvenida {i}: «Ver con datos de ejemplo» entra a Hoy con deudas', (not estado(pg)['onb']) and estado(pg)['debts'] > 0)
        pg.click('#mqVolver'); pg.wait_for_timeout(500)
    chk('bienvenida: sin errores de consola', pg.errs == [], pg.errs)
    ctx.close()

def parte_barras_y_atras(b, url):
    ctx, pg = pagina(b, url, 390, 844, 'light'); cargar_demo(pg)
    res = {}
    for i, px in ((0, 12), (1, 14), (2, 18)):
        opcion(pg, 'bar', i); cerrar_panel(pg)
        m = {}
        pg.evaluate("shWay()"); pg.wait_for_timeout(800)
        m['camino'] = pg.evaluate("[...document.querySelectorAll('#sheet .bar.thick')].map(e=>e.getBoundingClientRect().height)")
        pg.screenshot(path=f'{CAP}/barras-camino-{px}.png'); pg.evaluate("closeSheet(true)"); pg.wait_for_timeout(500)
        pg.evaluate("tab='savings';render();window.scrollTo(0,0)"); pg.wait_for_timeout(1500)
        m['ahorro'] = pg.evaluate("[...document.querySelectorAll('#view .bar.thick')].map(e=>e.getBoundingClientRect().height)")
        pg.evaluate("document.querySelector('#view .bar.thick')&&document.querySelector('#view .bar.thick').scrollIntoView({block:'center'})"); pg.wait_for_timeout(300)
        pg.screenshot(path=f'{CAP}/barras-ahorro-{px}.png')
        pg.evaluate("shAlbum()"); pg.wait_for_timeout(800)
        m['album'] = pg.evaluate("[...document.querySelectorAll('#sheet .ach .steps-count .bar, #sheet .bar')].map(e=>e.getBoundingClientRect().height)")
        pg.screenshot(path=f'{CAP}/barras-album-{px}.png'); pg.evaluate("closeSheet(true);tab='today';render()"); pg.wait_for_timeout(400)
        res[px] = m
        for k, v in m.items(): chk(f'barras {px} px: {k} mide {px}', v and all(abs(x - px) < 0.6 for x in v), v)
    chk('las barras cambian de alto (12 < 14 < 18)', res[12]['camino'][0] < res[14]['camino'][0] < res[18]['camino'][0])
    # atrás arriba
    pos = {}
    for i, nom in ((1, 'no'), (0, 'si')):
        opcion(pg, 'at', i); cerrar_panel(pg)
        pg.evaluate("shSync()"); pg.wait_for_timeout(800)
        pos[nom] = pg.evaluate("""()=>{const sb=document.getElementById('sheet').getBoundingClientRect(),x=[...document.querySelectorAll('#sheet [data-action=sheet-back]')].map(e=>{const r=e.getBoundingClientRect();return Math.round(r.top-sb.top)});return {n:x.length,y:x,alto:Math.round(sb.height)}}""")
        pg.screenshot(path=f'{CAP}/atras-{nom}.png'); pg.evaluate("closeSheet(true)"); pg.wait_for_timeout(500)
    chk('«‹ Atrás» arriba: con «No» hay botón abajo; con «Sí» hay uno arriba', pos['no']['n'] >= 1 and pos['si']['n'] >= 1 and pos['si']['y'][0] < pos['no']['y'][-1] and pos['si']['y'][0] < 120, pos)
    chk('barras y atrás: sin errores de consola', pg.errs == [], pg.errs)
    ctx.close()

def parte_sin_localstorage(b, url):
    ini = "Object.defineProperty(window,'localStorage',{get(){throw new Error('sin almacenamiento')}})"
    ctx, pg = pagina(b, url, 390, 844, 'light', extra_init=ini)
    chk('sin localStorage: carga y muestra la barra', pg.evaluate("!!document.getElementById('mqBar')&&onb()"), pg.errs)
    opcion(pg, 'yp', 2); opcion(pg, 'bar', 2)
    chk('sin localStorage: las opciones ponen su clase igual', 'yp-2' in estado(pg)['cls'] and 'barras-18' in estado(pg)['cls'], estado(pg)['cls'])
    cargar_demo(pg)
    abrir_panel(pg); pg.click('#mqBienv'); pg.click('#mqAskYes'); pg.wait_for_timeout(500)
    chk('sin localStorage: ver la bienvenida y volver funcionan en la sesión', estado(pg)['onb'])
    pg.click('#mqVolver'); pg.wait_for_timeout(500)
    chk('sin localStorage: «Volver a mis datos» trae el ejemplo', (not estado(pg)['onb']) and estado(pg)['debts'] > 0, estado(pg))
    errs = [e for e in pg.errs if 'sin almacenamiento' not in e]
    chk('sin localStorage: sin errores de consola de la barra', errs == [], pg.errs)
    ctx.close()
    # además, un marco con sandbox sin allow-same-origin (almacenamiento imposible de verdad), como el visor más estricto
    open(f'{WRAP}/_outer2.html', 'w').write('<!doctype html><body style="margin:0"><iframe id=o sandbox="allow-scripts allow-forms allow-popups allow-downloads" src="/wrapped.html" style="width:390px;height:844px;border:0"></iframe>')
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme='light'); pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'favicon' not in m.text and '404' not in m.text and 'Failed to load' not in m.text else None)
    pg.goto(url.replace('wrapped.html', '_outer2.html')); pg.wait_for_timeout(2000)
    fr = [f for f in pg.frames if f.url.endswith('wrapped.html')]
    ok = bool(fr) and fr[0].evaluate("!!document.getElementById('mqBar')")
    chk('marco sandbox sin allow-same-origin: la página carga con la barra', ok, errs)
    if ok:
        fr[0].click('#mqOpen'); fr[0].click('#mqPanel [data-g=yp][data-i="3"]'); pg.wait_for_timeout(300)
        chk('marco sandbox sin allow-same-origin: una opción pone su clase', fr[0].evaluate("document.body.classList.contains('yp-3')"), errs)
        pg.screenshot(path=f'{CAP}/sandbox-sin-origen.png')
    ctx.close()

def parte_marco(b, url):
    open(f'{WRAP}/_outer.html', 'w').write('<!doctype html><body style="margin:0"><iframe id=o sandbox="allow-scripts allow-same-origin allow-forms allow-popups allow-downloads" src="/wrapped.html" style="width:390px;height:844px;border:0"></iframe>')
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme='light', has_touch=True, is_mobile=True); pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'favicon' not in m.text and '404' not in m.text else None)
    pg.goto(url.replace('wrapped.html', '_outer.html')); pg.wait_for_timeout(2500)
    fr = [f for f in pg.frames if f.url.endswith('wrapped.html')][0]
    chk('en un marco con sandbox (allow-same-origin): carga y opciones funcionan', fr.evaluate("!!document.getElementById('mqBar')&&onb()") and errs == [], errs)
    fr.click('#mqOpen'); fr.click('#mqPanel [data-g=yp][data-i="2"]'); pg.wait_for_timeout(200)
    chk('en el marco: la opción pone la clase en el body del marco', fr.evaluate("document.body.classList.contains('yp-2')"))
    ctx.close()

def parte_peso():
    tot = 0; det = {}
    for sub in ('index.html', 'stk', 'icons'):
        pth = f'{PUB}/{sub}'
        if os.path.isfile(pth): n = os.path.getsize(pth)
        else: n = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(pth) for f in fs)
        det[sub] = n; tot += n
    chk('pesa menos de 16 MB (index.html + stk + icons)', tot < 16 * 1024 * 1024, det)
    print('   peso', det, f'total {tot} bytes = {tot/1048576:.2f} MiB')

def parte_webkit(p, url):
    b = p.webkit.launch()
    ctx, pg = pagina(b, url, 390, 844, 'light', webkit=True)
    d = pg.evaluate("({t:document.title,sw:document.documentElement.scrollWidth,w:innerWidth,barH:document.getElementById('mqBar').getBoundingClientRect().height,onb:onb()})")
    chk('WebKit 390: carga, barra, bienvenida, sin desborde', d['sw'] == d['w'] == 390 and d['barH'] >= 44 and d['onb'], d)
    pg.screenshot(path=f'{CAP}/webkit-bienvenida-390.png')
    abrir_panel(pg); pg.screenshot(path=f'{CAP}/webkit-panel-390.png')
    q = pg.evaluate("""()=>{const r=document.getElementById('mqPanel').getBoundingClientRect();return {l:r.left,r:r.right,b:r.bottom,H:innerHeight,sw:document.documentElement.scrollWidth}}""")
    chk('WebKit 390: panel abierto dentro de la pantalla, sin desborde', q['l'] >= 0 and q['r'] <= 390 and q['b'] <= q['H'] and q['sw'] == 390, q)
    chk('WebKit 390: botones >= 44', botones_ok(pg, '#mqBar button, #mqPanel button') == [], botones_ok(pg, '#mqBar button, #mqPanel button'))
    for g, i, c in (('yp', 2, 'yp-2'), ('pf', 1, 'pf-1'), ('bar', 2, 'barras-18'), ('bv', 3, 'bienv-3'), ('at', 0, 'atras-arriba')):
        opcion(pg, g, i); chk(f'WebKit 390: {g} opción {i} pone {c}', c in estado(pg)['cls'].split())
    opcion(pg, 'bv', 3); cerrar_panel(pg); pg.wait_for_timeout(500); pg.screenshot(path=f'{CAP}/webkit-bienvenida3-390.png')
    opcion(pg, 'bv', 0); opcion(pg, 'yp', 2); opcion(pg, 'pf', 0); cargar_demo(pg)
    chk('WebKit 390: «Cargar datos de ejemplo» funciona', estado(pg)['demo'] == 'base' and estado(pg)['debts'] > 0, estado(pg))
    cerrar_panel(pg); pg.evaluate("tab='today';render();window.scrollTo(0,0)"); pg.wait_for_timeout(500)
    pg.click('#view .e3-hero [data-action=pay]'); pg.wait_for_timeout(1000); pg.screenshot(path=f'{CAP}/webkit-yapague-yp2-390.png')
    chk('WebKit 390: «Ya pagué» abre con yp-2', pg.evaluate("!!document.getElementById('pTotal')&&document.body.classList.contains('yp-2')"))
    chk('WebKit 390: sin errores de consola', pg.errs == [], pg.errs)
    ctx.close(); b.close()

if __name__ == '__main__':
    partes = sys.argv[1:] or ['basica', 'clases', 'pagar', 'bienvenida', 'barras', 'sinls', 'marco', 'peso', 'webkit']
    srv, url = servir()
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        if 'basica' in partes: parte_basica(b, url)
        if 'clases' in partes: parte_clases(b, url)
        if 'pagar' in partes: parte_ejemplo_y_pagar(b, url)
        if 'bienvenida' in partes: parte_bienvenida(b, url)
        if 'barras' in partes: parte_barras_y_atras(b, url)
        if 'sinls' in partes: parte_sin_localstorage(b, url)
        if 'marco' in partes: parte_marco(b, url)
        b.close()
        if 'webkit' in partes: parte_webkit(p, url)
    if 'peso' in partes: parte_peso()
    srv.shutdown()
    mal = [r for r in R if not r[1]]
    print(f'\n{len(R)} comprobaciones, {len(R) - len(mal)} pasan, {len(mal)} fallan')
    for m in mal: print('  FALLA', m[0], m[2])
