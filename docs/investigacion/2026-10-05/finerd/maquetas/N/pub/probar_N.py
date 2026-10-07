# Prueba de la maqueta N publicable (maq-N-pub/): Chromium y WebKit, envuelta como la sirve el visor. Uso: python3 probar_N.py [parte ...]
# Partes: basica clases migra efectos pagar bienvenida atras sinls marco archivos peso webkit. SK_SIN=1 usa el esqueleto mínimo (sin body{margin:0} ni [hidden]!important).
import sys, hashlib; sys.path.insert(0, '.')
from comun import *
R = []
def chk(nombre, cond, det=''):
    R.append((nombre, bool(cond), det)); print(('OK   ' if cond else 'FALLA'), nombre, ('· ' + str(det)) if (det != '' and not cond) else '')
def h(s): return hashlib.md5(s.encode()).hexdigest()[:8]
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

MAPA = {'caja': ['', 'caja-1', 'caja-2', 'caja-3'], 'aj': ['aj-1', 'aj-2'], 'fl': ['', 'fl-1', 'fl-2'], 'bv': ['', 'bienv-1', 'bienv-2', 'bienv-3'], 'at': ['atras-arriba', '']}
ROTULOS = {'caja': ['Celeste (M)', '1 · blanca con borde', '2 · solo líneas', '3 · tono cálido'], 'aj': ['1 · ejemplos aparte', '2 · más corta'], 'fl': ['Como M', '1 · en la línea del nombre', '2 · sin flecha'], 'bv': ['Hoy', '1', '2', '3'], 'at': ['Sí', 'No']}
ANCHOS = ((320, 568), (360, 740), (384, 800), (390, 844), (414, 896))
VIEJAS = ('yp-1', 'yp-2', 'yp-3', 'pf-1', 'pf-2', 'pf-3', 'pf-4', 'barras-12', 'barras-18')

def parte_basica(b, url):
    for W, H in ANCHOS:
        for tema in ('light', 'dark'):
            ctx, pg = pagina(b, url, W, H, tema); tag = f'{W}-{tema}'
            d = pg.evaluate("""()=>{const r=document.getElementById('mqBar').getBoundingClientRect();return {t:document.title,cls:document.body.className,onb:onb(),barH:r.height,barTop:r.top,barL:r.left,barR:r.right,sw:document.documentElement.scrollWidth,w:innerWidth,txt:document.getElementById('mqBar').innerText}}""")
            chk(f'{tag} carga: título N, menos-texto, bienvenida, barra «Maqueta N · no es tu app»', d['t'] == 'Homecoming maqueta N' and 'menos-texto' in d['cls'] and d['onb'] and 'Maqueta N · no es tu app' in d['txt'], d)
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
            rec = pg.evaluate("(()=>{const o=[];document.querySelectorAll('#mqPanel button').forEach(e=>{if(e.scrollWidth>e.clientWidth+1||e.scrollHeight>e.clientHeight+1)o.push(e.textContent.slice(0,20)+' '+e.scrollWidth+'/'+e.clientWidth+' '+e.scrollHeight+'/'+e.clientHeight)});return o})()")
            chk(f'{tag} ningún texto de botón del panel se corta', rec == [], rec)
            pg.screenshot(path=f'{CAP}/panel-{tag}.png')
            pg.evaluate("document.querySelector('#mqPanel .mq-b').scrollTop=99999"); pg.wait_for_timeout(150)
            u = pg.evaluate("(()=>{const r=document.getElementById('mqDemo').getBoundingClientRect(),q=document.getElementById('mqPanel').getBoundingClientRect();return {t:r.top,b:r.bottom,pt:q.top,pb:q.bottom}})()")
            chk(f'{tag} «Cargar datos de ejemplo» se alcanza dentro del panel', u['t'] >= u['pt'] and u['b'] <= u['pb'] + 1, u)
            if W == 320: pg.screenshot(path=f'{CAP}/panel-abajo-{tag}.png')
            chk(f'{tag} sin errores de consola', pg.errs == [], pg.errs)
            ctx.close()
    # el panel: los grupos que tienen que estar y los que no
    ctx, pg = pagina(b, url, 390, 844, 'light'); abrir_panel(pg)
    txt = pg.evaluate("document.getElementById('mqPanel').innerText")
    for t in ('Cajitas', 'Celeste (M)', '1 · blanca con borde', '2 · solo líneas', '3 · tono cálido', 'Ajustes', '1 · ejemplos aparte', '2 · más corta', 'Flechitas en «Pagos de este mes»', 'Como M', '1 · en la línea del nombre', '2 · sin flecha', 'Bienvenida', 'Ver la bienvenida', 'Atrás', 'Cargar datos de ejemplo'):
        chk(f'el panel dice «{t}»', t in txt, txt[:200])
    for t in ('Frase', 'F1', 'F4', 'Barras', '12 px', '18 px', 'intereses a un toque', 'monto y frase', 'Maqueta M'):
        chk(f'el panel ya no dice «{t}»', t not in txt)
    chk('el panel tiene exactamente 5 grupos de opciones (caja, aj, fl, bv, at)', pg.evaluate("[...document.querySelectorAll('#mqPanel [role=radiogroup]')].length") == 5)
    chk('cantidad de botones: 4 + 2 + 3 + 4 + 2', pg.evaluate("document.querySelectorAll('#mqPanel [data-g]').length") == 15)
    ctx.close()

def parte_clases(b, url):
    ctx, pg = pagina(b, url, 390, 844, 'light')
    e0 = estado(pg)['cls'].split()
    chk('por defecto: menos-texto y aj-1; ninguna otra clase de variante', 'menos-texto' in e0 and 'aj-1' in e0 and not any(c in e0 for c in ('caja-1', 'caja-2', 'caja-3', 'aj-2', 'fl-1', 'fl-2', 'bienv-1', 'bienv-2', 'bienv-3', 'atras-arriba') + VIEJAS), e0)
    abrir_panel(pg)
    marc = pg.evaluate("[...document.querySelectorAll('#mqPanel [aria-checked=true]')].map(b=>b.dataset.g+b.dataset.i).sort().join()")
    chk('por defecto, marcadas: Celeste, 1·ejemplos aparte, Como M, Bienvenida Hoy, Atrás No', marc == 'aj0,at1,bv0,caja0,fl0', marc)
    # el rótulo de cada botón es el pedido
    for g, rs in ROTULOS.items():
        got = pg.evaluate(f"[...document.querySelectorAll('#mqPanel [data-g={g}]')].map(b=>b.textContent.trim())")
        chk(f'rótulos de {g}', got == rs, got)
    for g, cl in MAPA.items():
        todas = [c for c in cl if c]
        for i, c in enumerate(cl):
            opcion(pg, g, i); cls = estado(pg)['cls'].split()
            ok = all((x in cls) == (x == c) for x in todas)
            sel = pg.evaluate(f"document.querySelector('#mqPanel [data-g={g}][data-i=\"{i}\"]').getAttribute('aria-checked')")
            otros = pg.evaluate(f"[...document.querySelectorAll('#mqPanel [data-g={g}]')].filter(b=>b.getAttribute('aria-checked')==='true').length")
            chk(f'clases {g} opción {i} ({c or "sin clase"}): pone la suya, quita las otras del grupo, marca una sola', ok and sel == 'true' and otros == 1 and 'menos-texto' in cls, cls)
    # los grupos no se pisan entre sí
    for g, i in (('caja', 3), ('aj', 1), ('fl', 2), ('bv', 1), ('at', 0)): opcion(pg, g, i)
    cls = estado(pg)['cls'].split()
    chk('los cinco grupos a la vez: cada uno con su clase', all(c in cls for c in ('caja-3', 'aj-2', 'fl-2', 'bienv-1', 'atras-arriba')), cls)
    # persistencia: elegir, recargar
    for g, i in (('caja', 2), ('aj', 1), ('fl', 1), ('bv', 2), ('at', 0)): opcion(pg, g, i)
    cerrar_panel(pg); pg.reload(); pg.wait_for_timeout(1500)
    cls = estado(pg)['cls'].split()
    chk('lo elegido sobrevive a recargar (clases)', all(c in cls for c in ('caja-2', 'aj-2', 'fl-1', 'bienv-2', 'atras-arriba')) and 'caja-3' not in cls and 'aj-1' not in cls, cls)
    abrir_panel(pg)
    marcadas = pg.evaluate("[...document.querySelectorAll('#mqPanel [aria-checked=true]')].map(b=>b.dataset.g+b.dataset.i).sort().join()")
    chk('lo elegido sobrevive a recargar (panel)', marcadas == 'aj1,at0,bv2,caja2,fl1', marcadas)
    # volver a todo por defecto y recargar: sigue por defecto
    for g, i in (('caja', 0), ('aj', 0), ('fl', 0), ('bv', 0), ('at', 1)): opcion(pg, g, i)
    cerrar_panel(pg); pg.reload(); pg.wait_for_timeout(1500)
    cls = estado(pg)['cls'].split()
    chk('volver a las opciones por defecto también sobrevive a recargar', 'aj-1' in cls and not any(c in cls for c in ('caja-1', 'caja-2', 'caja-3', 'aj-2', 'fl-1', 'fl-2', 'atras-arriba', 'bienv-1', 'bienv-2', 'bienv-3')), cls)
    chk('clases: sin errores de consola', pg.errs == [], pg.errs)
    ctx.close()

def parte_migra(b, url):
    # el mismo enlace que M: si en este teléfono quedaron variantes guardadas por M, N las lee sin romperse y no pone clases que ya no existen
    ini = "try{localStorage.setItem('maqM.variantes',JSON.stringify({yp:3,pf:4,bar:2,bv:2,at:0}))}catch(e){}"
    ctx, pg = pagina(b, url, 390, 844, 'light', extra_init=ini)
    cls = estado(pg)['cls'].split()
    chk('variantes guardadas por M: se conservan bv y at, el resto queda por defecto, ninguna clase vieja', 'bienv-2' in cls and 'atras-arriba' in cls and 'aj-1' in cls and not any(c in cls for c in VIEJAS + ('caja-1', 'caja-2', 'caja-3', 'fl-1', 'fl-2', 'aj-2')), cls)
    chk('variantes de M: sin errores de consola', pg.errs == [], pg.errs)
    ctx.close()
    for raro in ('"basura"', '[1,2]', 'null', '{"caja":99,"aj":-1,"fl":1.5,"bv":"2","at":null}', '{"caja":2,"aj":1,"fl":2}'):
        ini = "try{localStorage.setItem('maqM.variantes'," + repr(raro) + ")}catch(e){}"
        ctx, pg = pagina(b, url, 390, 844, 'light', extra_init=ini)
        cls = estado(pg)['cls'].split()
        if raro == '{"caja":2,"aj":1,"fl":2}': chk('variantes válidas guardadas antes: se aplican', 'caja-2' in cls and 'aj-2' in cls and 'fl-2' in cls, cls)
        else: chk(f'variantes guardadas raras {raro}: carga, por defecto, sin errores', 'menos-texto' in cls and 'aj-1' in cls and not any(c in cls for c in ('caja-1', 'caja-2', 'caja-3', 'aj-2', 'fl-1', 'fl-2', 'atras-arriba', 'bienv-1', 'bienv-2', 'bienv-3')) and pg.errs == [], (cls, pg.errs))
        ctx.close()

def firma_caja(pg):
    return pg.evaluate("""()=>{const c=document.querySelector('#sheet .e1-duo>.card');if(!c)return null;const s=getComputedStyle(c),d=document.querySelector('#sheet .e1-duo');return [s.backgroundColor,s.borderTopWidth,s.borderBottomWidth,s.borderLeftWidth,s.borderRightWidth,s.borderTopLeftRadius,getComputedStyle(d).borderTopWidth].join('|')}""")
PAGAR_JS = "shPay((S.debts.find(d=>d.type==='card')||S.debts[0]).id,140000)"
def elegir_y_abrir(pg, g, i, js):
    # la hoja de la app tapa la barra (su velo está encima): se cierra la hoja, se elige la opción y se vuelve a abrir
    pg.evaluate("closeSheet(true);setScr=null"); pg.wait_for_timeout(500)
    opcion(pg, g, i); cerrar_panel(pg)
    pg.evaluate(js); pg.wait_for_timeout(900)
def parte_efectos(b, url):
    # cada opción cambia algo que se ve, en la pantalla donde se ve (probado con los clics del panel, no con classList)
    for tema in ('light', 'dark'):
        ctx, pg = pagina(b, url, 390, 844, tema); cargar_demo(pg)
        fs = []
        for i in range(4):
            elegir_y_abrir(pg, 'caja', i, PAGAR_JS); fs.append(firma_caja(pg))
            pg.screenshot(path=f'{CAP}/cajitas-yp3-{tema}-{i}.png')
        chk(f'{tema}: las 4 opciones de cajitas se ven distintas en «Ya pagué»', all(fs) and len(set(fs)) == 4, fs)
        chk(f'{tema}: Celeste (M) no es blanca ni sin fondo; caja-1 tiene borde de 1 px; caja-2 sin borde ni fondo; caja-3 con fondo propio',
            fs[1].split('|')[1] == '1px' and fs[2].split('|')[0] in ('rgba(0, 0, 0, 0)', 'transparent') and fs[2].split('|')[1] == '0px' and fs[3].split('|')[0] not in (fs[0].split('|')[0], fs[1].split('|')[0]), fs)
        ctx.close()
    ctx, pg = pagina(b, url, 390, 844, 'light'); cargar_demo(pg)
    # «Sus datos» (hoja de un gasto del año): también cambia
    fs = []
    for i in range(4): elegir_y_abrir(pg, 'caja', i, "shYearlyView(S.yearly[0].id)"); fs.append(firma_caja(pg))
    chk('las 4 opciones de cajitas se ven distintas en «Sus datos» de un gasto del año', all(fs) and len(set(fs)) == 4, fs)
    pg.evaluate("closeSheet(true)"); pg.wait_for_timeout(400)
    # Ajustes: aj-1 es la corta por lo obligatorio y aj-2 agrupa más
    alt = {}; filas = {}
    for i in (0, 1):
        elegir_y_abrir(pg, 'aj', i, "shSettings()"); pg.wait_for_timeout(300)
        alt[i] = pg.evaluate("document.documentElement.scrollHeight")
        filas[i] = pg.evaluate("[...document.querySelectorAll('#view .door, #view [data-action=set-sub]')].map(e=>e.innerText.replace(/\\s+/g,' ').trim().slice(0,30))")
        pg.screenshot(path=f'{CAP}/ajustes-aj{i+1}.png', full_page=True)
    chk('Ajustes: aj-2 es bastante más corta que aj-1 (mínimo 300 px)', alt[1] < alt[0] - 300, alt)
    chk('Ajustes aj-1 y aj-2: «Datos de ejemplo» es una fila que abre su pantalla', any('ejemplo' in f.lower() for f in filas[0]) and any('ejemplo' in f.lower() for f in filas[1]), filas)
    chk('Ajustes aj-2 tiene más filas de pantalla que aj-1 (Tu respaldo, Archivos)', len(filas[1]) > len(filas[0]), filas)
    elegir_y_abrir(pg, 'aj', 0, "shSettings()")
    pg.click('[data-action=set-sub][data-k=demo]'); pg.wait_for_timeout(700)
    d = pg.evaluate("({back:!!document.querySelector('.set-scr .onb-back[data-action=set-close]')&&document.querySelector('.set-scr .onb-back').textContent.includes('Atrás'),sub:typeof setScr!=='undefined'&&setScr&&setScr.sub,n:document.querySelectorAll('[data-action=demo-load]').length})")
    chk('Ajustes aj-1: «Datos de ejemplo» abre su pantalla con «‹ Atrás» y la lista', d['back'] and d['sub'] == 'demo' and d['n'] >= 5, d)
    pg.click('.set-scr .onb-back'); pg.wait_for_timeout(600)
    chk('Ajustes aj-1: «‹ Atrás» vuelve a Ajustes', pg.evaluate("!!document.querySelector('[data-action=set-sub][data-k=demo]')&&setScr&&!setScr.sub"))
    pg.evaluate("closeSheet(true);setScr=null"); pg.wait_for_timeout(500)
    # Flechitas de «Pagos de este mes»
    m = {}
    for i in (0, 1, 2):
        elegir_y_abrir(pg, 'fl', i, "shMonth()")
        m[i] = pg.evaluate("""()=>{const r=document.querySelector('#payList .mrow');if(!r)return null;const c=r.querySelector('.chev');return {alto:Math.round(r.getBoundingClientRect().height),chev:!!c&&getComputedStyle(c).display!=='none'&&c.getBoundingClientRect().width>0,n:document.querySelectorAll('#payList .mrow').length}}""")
        pg.screenshot(path=f'{CAP}/pagos-mes-fl{i}.png')
    chk('«Pagos de este mes»: existen filas con las tres opciones', all(m.values()) and all(v['n'] >= 1 for v in m.values()), m)
    chk('fl-1 crece la fila (3 líneas) y deja la flechita; fl-2 quita la flechita y mide como M; Como M deja la flechita', m[1]['alto'] > m[0]['alto'] + 10 and m[1]['chev'] and (not m[2]['chev']) and m[0]['chev'] and abs(m[2]['alto'] - m[0]['alto']) <= 2, m)
    # el nombre abre la deuda y la pastilla abre «Ya pagué», con fl-1 y fl-2
    for i in (1, 2):
        elegir_y_abrir(pg, 'fl', i, "shMonth()")
        btn = pg.query_selector('#payList .mrow .btn')
        if btn: btn.scroll_into_view_if_needed(); btn.click(); pg.wait_for_timeout(900)
        chk(f'fl-{i}: la pastilla de la fila abre «Ya pagué»', btn is not None and pg.evaluate("!!document.getElementById('pTotal')"), pg.errs)
    pg.evaluate("closeSheet(true);setScr=null"); pg.wait_for_timeout(400)
    chk('efectos: sin errores de consola', pg.errs == [], pg.errs)
    ctx.close()
    # barras: N las fija en 18 px
    ctx, pg = pagina(b, url, 390, 844, 'light'); cargar_demo(pg)
    pg.evaluate("shWay()"); pg.wait_for_timeout(800)
    cam = pg.evaluate("[...document.querySelectorAll('#sheet .bar.thick')].map(e=>e.getBoundingClientRect().height)"); pg.evaluate("closeSheet(true)"); pg.wait_for_timeout(500)
    pg.evaluate("tab='savings';render();window.scrollTo(0,0)"); pg.wait_for_timeout(1500)
    aho = pg.evaluate("[...document.querySelectorAll('#view .bar.thick')].map(e=>e.getBoundingClientRect().height)")
    pg.evaluate("shAlbum()"); pg.wait_for_timeout(800)
    alb = pg.evaluate("[...document.querySelectorAll('#sheet .ach .steps-count .bar, #sheet .bar')].map(e=>e.getBoundingClientRect().height)")
    for nom, v in (('camino', cam), ('ahorro', aho), ('álbum', alb)): chk(f'barras fijas en 18 px: {nom}', v and all(abs(x - 18) < 0.6 for x in v), v)
    ctx.close()

def parte_pagar(b, url):
    ctx, pg = pagina(b, url, 390, 844, 'light')
    cargar_demo(pg); e = estado(pg)
    chk('«Cargar datos de ejemplo» carga el ejemplo (S.demo, deudas, fuera de la bienvenida)', e['demo'] == 'base' and e['debts'] > 0 and not e['onb'], e)
    chk('tras cargar el ejemplo no queda el panel ni el velo', pg.evaluate("document.getElementById('mqPanel').hidden&&document.getElementById('mqVeil').hidden"))
    pg.screenshot(path=f'{CAP}/hoy-390-light.png')
    for tema in ('light', 'dark'):
        for W, H in ((320, 568), (390, 844), (390, 664), (375, 667), (414, 896)):
            ctx2, pg2 = pagina(b, url, W, H, tema); cargar_demo(pg2)
            r = pg2.evaluate("""()=>{const bt=document.querySelector('#view .e3-hero [data-action=pay]');if(!bt)return null;bt.scrollIntoView({block:'nearest'});const q=bt.getBoundingClientRect(),nav=document.querySelector('nav.tabs').getBoundingClientRect();const e=document.elementFromPoint(q.left+q.width/2,q.top+q.height/2);return {t:q.top,b:q.bottom,w:q.width,h:q.height,nav:nav.top,H:innerHeight,tapado:!(e&&(e===bt||bt.contains(e))),txt:bt.textContent.trim()}}""")
            ok = r and r['t'] >= 0 and r['b'] <= r['nav'] + 0.5 and not r['tapado'] and r['h'] >= 44 and r['w'] >= 44
            if H < 600:   # 320 x 568 (iPhone SE de primera generación): con la barra de la maqueta (53 px) el botón queda bajo las pestañas hasta que se desplaza; se pide que se alcance desplazando
                print(f'   info {tema} {W}x{H}: en la primera pantalla «Ya pagué» queda {r["t"]:.0f}–{r["b"]:.0f} y las pestañas empiezan en {r["nav"]:.0f}')
                pg2.evaluate("document.querySelector('#view .e3-hero [data-action=pay]').scrollIntoView({block:'center'})"); pg2.wait_for_timeout(300)
                r = pg2.evaluate("""()=>{const bt=document.querySelector('#view .e3-hero [data-action=pay]');const q=bt.getBoundingClientRect(),nav=document.querySelector('nav.tabs').getBoundingClientRect();const e=document.elementFromPoint(q.left+q.width/2,q.top+q.height/2);return {t:q.top,b:q.bottom,w:q.width,h:q.height,nav:nav.top,H:innerHeight,tapado:!(e&&(e===bt||bt.contains(e)))}}""")
                ok = r['t'] >= 0 and r['b'] <= r['nav'] + 0.5 and not r['tapado'] and r['h'] >= 44 and r['w'] >= 44
                chk(f'{tema} {W}x{H} «Ya pagué» de Hoy se alcanza desplazando (entero, sin nada encima, 44 o más)', ok, r)
            else:
                chk(f'{tema} {W}x{H} «Ya pagué» de Hoy existe, entero, sin nada encima y de 44 o más (panel cerrado)', ok, r)
            if (W, H, tema) == (390, 844, 'light'): pg2.screenshot(path=f'{CAP}/hoy-ya-pague-{W}x{H}.png')
            ctx2.close()
    # «Ya pagué» abre la hoja nueva (yp-3) y se alcanza «Anotar el pago», con cada color de cajitas, de día y de noche
    for tema in ('light', 'dark'):
        ctx3, pg3 = pagina(b, url, 320, 568, tema); cargar_demo(pg3)
        for i in range(4):
            opcion(pg3, 'caja', i); cerrar_panel(pg3)
            pg3.evaluate("tab='today';render();window.scrollTo(0,0)"); pg3.wait_for_timeout(500)
            pg3.click('#view .e3-hero [data-action=pay]'); pg3.wait_for_timeout(1000)
            d = pg3.evaluate("""()=>{const s=document.getElementById('sheet'),b=document.querySelector('#sheet [data-action=pay-confirm]');const r=b?b.getBoundingClientRect():null;return {tot:!!document.getElementById('pTotal'),mas:!!document.querySelector('.yp-more'),sw:document.documentElement.scrollWidth,btn:r?[Math.round(r.width),Math.round(r.height),Math.round(r.left),Math.round(r.right)]:null,sheetScroll:s.scrollWidth<=s.clientWidth+1}}""")
            chk(f'{tema} 320: «Ya pagué» con cajitas {i}: abre, sin desborde, «Anotar el pago» de 44 o más y dentro de la pantalla', d['tot'] and d['mas'] and d['sw'] == 320 and d['sheetScroll'] and d['btn'] and d['btn'][1] >= 44 and d['btn'][2] >= 0 and d['btn'][3] <= 320, d)
            pg3.screenshot(path=f'{CAP}/yapague-320-{tema}-caja{i}.png')
            pg3.evaluate("closeSheet(true)"); pg3.wait_for_timeout(500)
        chk(f'{tema} pagar: sin errores de consola', pg3.errs == [], pg3.errs)
        ctx3.close()
    # pagar de verdad baja la deuda (una vez, con yp-3)
    antes = pg.evaluate("S.debts.reduce((a,d)=>a+d.balance,0)"); n0 = pg.evaluate("S.debts.length")
    pg.evaluate("tab='today';render();window.scrollTo(0,0)"); pg.wait_for_timeout(500)
    pg.click('#view .e3-hero [data-action=pay]'); pg.wait_for_timeout(900); pg.click('#sheet [data-action=pay-confirm]'); pg.wait_for_timeout(1200)
    despues = pg.evaluate("S.debts.reduce((a,d)=>a+d.balance,0)")
    chk('«Anotar el pago» baja el saldo total de las deudas', despues < antes, [antes, despues])
    chk('pagar: sin errores de consola', pg.errs == [], pg.errs)
    ctx.close()

def parte_bienvenida(b, url):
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
    pg.click('#mqVolver'); pg.wait_for_timeout(700)
    e = estado(pg)
    chk('«Volver a mis datos»: vuelve el estado de antes (deudas idénticas, fuera de la bienvenida, aviso oculto)', (not e['onb']) and e['debts'] == n and pg.evaluate("JSON.stringify(S.debts)") == antes and pg.evaluate("document.getElementById('mqCopia').hidden&&localStorage.getItem('maqM.copia')===null"), e)
    pg.screenshot(path=f'{CAP}/volver-mis-datos.png')
    abrir_panel(pg); pg.click('#mqBienv'); pg.click('#mqAskYes'); pg.wait_for_timeout(500)
    abrir_panel(pg); pg.click('#mqBienv'); pg.wait_for_timeout(300)
    chk('viendo la bienvenida, volver a pedirla no pregunta', pg.evaluate("document.getElementById('mqAsk').hidden") and estado(pg)['onb'])
    cerrar_panel(pg); pg.click('#mqVolver'); pg.wait_for_timeout(500)
    chk('tras pedirla dos veces, igual vuelven mis datos', estado(pg)['debts'] == n and pg.evaluate("JSON.stringify(S.debts)") == antes)
    for i in (1, 2, 3):
        opcion(pg, 'bv', i); cerrar_panel(pg); abrir_panel(pg); pg.click('#mqBienv'); pg.click('#mqAskYes'); pg.wait_for_timeout(600)
        tiene = pg.evaluate("!!document.querySelector('[data-action=onb-next]')&&!!document.querySelector('[data-action=onb-demo]')")
        chk(f'bienvenida {i}: tiene «Empezar» y «Ver con datos de ejemplo»', tiene)
        pg.evaluate('S.toured=true'); pg.click('[data-action=onb-demo]'); pg.wait_for_timeout(900)
        chk(f'bienvenida {i}: «Ver con datos de ejemplo» entra a Hoy con deudas', (not estado(pg)['onb']) and estado(pg)['debts'] > 0)
        pg.click('#mqVolver'); pg.wait_for_timeout(500)
    chk('bienvenida: sin errores de consola', pg.errs == [], pg.errs)
    ctx.close()

def parte_atras(b, url):
    ctx, pg = pagina(b, url, 390, 844, 'light'); cargar_demo(pg)
    pos = {}
    for i, nom in ((1, 'no'), (0, 'si')):
        opcion(pg, 'at', i); cerrar_panel(pg)
        pg.evaluate("shSync()"); pg.wait_for_timeout(800)
        pos[nom] = pg.evaluate("""()=>{const sb=document.getElementById('sheet').getBoundingClientRect(),x=[...document.querySelectorAll('#sheet [data-action=sheet-back]')].map(e=>{const r=e.getBoundingClientRect();return Math.round(r.top-sb.top)});return {n:x.length,y:x,alto:Math.round(sb.height)}}""")
        pg.screenshot(path=f'{CAP}/atras-{nom}.png'); pg.evaluate("closeSheet(true)"); pg.wait_for_timeout(500)
    chk('«‹ Atrás» arriba: con «No» hay botón abajo; con «Sí» hay uno arriba', pos['no']['n'] >= 1 and pos['si']['n'] >= 1 and pos['si']['y'][0] < pos['no']['y'][-1] and pos['si']['y'][0] < 120, pos)
    chk('atrás: sin errores de consola', pg.errs == [], pg.errs)
    ctx.close()

def parte_sin_localstorage(b, url):
    ini = "Object.defineProperty(window,'localStorage',{get(){throw new Error('sin almacenamiento')}})"
    ctx, pg = pagina(b, url, 390, 844, 'light', extra_init=ini)
    chk('sin localStorage: carga y muestra la barra', pg.evaluate("!!document.getElementById('mqBar')&&onb()"), pg.errs)
    opcion(pg, 'caja', 2); opcion(pg, 'aj', 1); opcion(pg, 'fl', 2)
    chk('sin localStorage: las opciones ponen su clase igual', all(c in estado(pg)['cls'] for c in ('caja-2', 'aj-2', 'fl-2')), estado(pg)['cls'])
    cargar_demo(pg)
    abrir_panel(pg); pg.click('#mqBienv'); pg.click('#mqAskYes'); pg.wait_for_timeout(500)
    chk('sin localStorage: ver la bienvenida y volver funcionan en la sesión', estado(pg)['onb'])
    pg.click('#mqVolver'); pg.wait_for_timeout(500)
    chk('sin localStorage: «Volver a mis datos» trae el ejemplo', (not estado(pg)['onb']) and estado(pg)['debts'] > 0, estado(pg))
    chk('sin localStorage: las clases siguen puestas después de volver', all(c in estado(pg)['cls'] for c in ('caja-2', 'aj-2', 'fl-2')), estado(pg)['cls'])
    errs = [e for e in pg.errs if 'sin almacenamiento' not in e]
    chk('sin localStorage: sin errores de consola de la barra', errs == [], pg.errs)
    ctx.close()
    open(f'{WRAP}/_outer2.html', 'w').write('<!doctype html><body style="margin:0"><iframe id=o sandbox="allow-scripts allow-forms allow-popups allow-downloads" src="/wrapped.html" style="width:390px;height:844px;border:0"></iframe>')
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme='light'); pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'favicon' not in m.text and '404' not in m.text and 'Failed to load' not in m.text else None)
    pg.goto(url.replace('wrapped.html', '_outer2.html')); pg.wait_for_timeout(2000)
    fr = [f for f in pg.frames if f.url.endswith('wrapped.html')]
    ok = bool(fr) and fr[0].evaluate("!!document.getElementById('mqBar')")
    chk('marco sandbox sin allow-same-origin: la página carga con la barra', ok, errs)
    if ok:
        fr[0].click('#mqOpen'); fr[0].click('#mqPanel [data-g=caja][data-i="3"]'); pg.wait_for_timeout(300)
        chk('marco sandbox sin allow-same-origin: una opción pone su clase', fr[0].evaluate("document.body.classList.contains('caja-3')"), errs)
        pg.screenshot(path=f'{CAP}/sandbox-sin-origen.png')
    ctx.close()

def parte_marco(b, url):
    open(f'{WRAP}/_outer.html', 'w').write('<!doctype html><body style="margin:0"><iframe id=o sandbox="allow-scripts allow-same-origin allow-forms allow-popups allow-downloads" src="/wrapped.html" style="width:390px;height:844px;border:0"></iframe>')
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme='light', has_touch=True, is_mobile=True); pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'favicon' not in m.text and '404' not in m.text else None)
    pg.goto(url.replace('wrapped.html', '_outer.html')); pg.wait_for_timeout(2500)
    fr = [f for f in pg.frames if f.url.endswith('wrapped.html')][0]
    chk('en un marco con sandbox (allow-same-origin): carga y opciones funcionan', fr.evaluate("!!document.getElementById('mqBar')&&onb()") and errs == [], errs)
    fr.click('#mqOpen'); fr.click('#mqPanel [data-g=fl][data-i="1"]'); pg.wait_for_timeout(200)
    chk('en el marco: la opción pone la clase en el body del marco', fr.evaluate("document.body.classList.contains('fl-1')"))
    ctx.close()

def parte_archivos():
    # lo publicado: texto del archivo sin imprimirlo nunca
    s = open(f'{PUB}/index.html', encoding='utf-8').read()
    chk('título «Homecoming maqueta N» y ningún «maqueta M»', s.count('<title>Homecoming maqueta N</title>') == 1 and 'Homecoming maqueta M' not in s and 'Maqueta M' not in s)
    chk('misma llave de datos que M (homecoming.v7.maqM) y ninguna del prototipo (homecoming.v7.proto)', s.count('homecoming.v7.maqM') >= 1 and 'homecoming.v7.proto' not in s)
    chk('sin manifiesto, sin service worker activo, sin <html>/<head>/<body class>', 'rel="manifest"' not in s and 'if(false&&\'serviceWorker\'' in s and '<html' not in s and '<head>' not in s and '<body class' not in s)
    chk('sin «(?<» (lookbehind)', s.count('(?<') == 0)
    chk('sin nombres de modelos de IA, apellidos ni xlsx en el texto publicado', all(t not in s.lower() for t in ('claude', 'anthropic', 'openai', 'gpt-', 'gemini', '.xlsx')), [t for t in ('claude', 'anthropic', 'openai', 'gpt-', 'gemini', '.xlsx') if t in s.lower()])
    chk('no hay carpeta capturas dentro de la carpeta publicada', not os.path.exists(f'{PUB}/capturas'))
    print('   contenido de la carpeta:', sorted(os.listdir(PUB)))
    chk('la carpeta tiene solo index.html, stk e icons', sorted(os.listdir(PUB)) == ['icons', 'index.html', 'stk'], sorted(os.listdir(PUB)))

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
    chk('WebKit 390: carga, barra, bienvenida, sin desborde', d['sw'] == d['w'] == 390 and d['barH'] >= 44 and d['onb'] and d['t'] == 'Homecoming maqueta N', d)
    pg.screenshot(path=f'{CAP}/webkit-bienvenida-390.png')
    abrir_panel(pg); pg.screenshot(path=f'{CAP}/webkit-panel-390.png')
    q = pg.evaluate("""()=>{const r=document.getElementById('mqPanel').getBoundingClientRect();return {l:r.left,r:r.right,b:r.bottom,H:innerHeight,sw:document.documentElement.scrollWidth}}""")
    chk('WebKit 390: panel abierto dentro de la pantalla, sin desborde', q['l'] >= 0 and q['r'] <= 390 and q['b'] <= q['H'] and q['sw'] == 390, q)
    chk('WebKit 390: botones >= 44', botones_ok(pg, '#mqBar button, #mqPanel button') == [], botones_ok(pg, '#mqBar button, #mqPanel button'))
    for g, i, c in (('caja', 2, 'caja-2'), ('aj', 1, 'aj-2'), ('fl', 1, 'fl-1'), ('bv', 3, 'bienv-3'), ('at', 0, 'atras-arriba')):
        opcion(pg, g, i); chk(f'WebKit 390: {g} opción {i} pone {c}', c in estado(pg)['cls'].split())
    pg.evaluate("document.querySelector('#mqPanel .mq-b').scrollTop=99999"); pg.wait_for_timeout(150)
    u = pg.evaluate("(()=>{const r=document.getElementById('mqDemo').getBoundingClientRect(),q=document.getElementById('mqPanel').getBoundingClientRect();return {t:r.top,b:r.bottom,pt:q.top,pb:q.bottom}})()")
    chk('WebKit 390: «Cargar datos de ejemplo» se alcanza dentro del panel', u['t'] >= u['pt'] and u['b'] <= u['pb'] + 1, u)
    pg.evaluate("document.querySelector('#mqPanel .mq-b').scrollTop=0"); pg.screenshot(path=f'{CAP}/webkit-panel-opciones-390.png')
    opcion(pg, 'bv', 3); cerrar_panel(pg); pg.wait_for_timeout(500); pg.screenshot(path=f'{CAP}/webkit-bienvenida3-390.png')
    opcion(pg, 'bv', 0); opcion(pg, 'caja', 2); opcion(pg, 'aj', 1); opcion(pg, 'fl', 1); cargar_demo(pg)
    chk('WebKit 390: «Cargar datos de ejemplo» funciona', estado(pg)['demo'] == 'base' and estado(pg)['debts'] > 0, estado(pg))
    cerrar_panel(pg); pg.evaluate("tab='today';render();window.scrollTo(0,0)"); pg.wait_for_timeout(500)
    pg.click('#view .e3-hero [data-action=pay]'); pg.wait_for_timeout(1000); pg.screenshot(path=f'{CAP}/webkit-yapague-caja2-390.png')
    chk('WebKit 390: «Ya pagué» abre con cajitas caja-2', pg.evaluate("!!document.getElementById('pTotal')&&document.body.classList.contains('caja-2')"))
    pg.evaluate("closeSheet(true);setScr=null;shMonth()"); pg.wait_for_timeout(900); pg.screenshot(path=f'{CAP}/webkit-pagos-mes-fl1-390.png')
    chk('WebKit 390: «Pagos de este mes» con fl-1 sin desborde', pg.evaluate("document.documentElement.scrollWidth")==390)
    pg.evaluate("closeSheet(true);setScr=null;shSettings()"); pg.wait_for_timeout(900); pg.screenshot(path=f'{CAP}/webkit-ajustes-aj2-390.png')
    chk('WebKit 390: Ajustes aj-2 sin desborde', pg.evaluate("document.documentElement.scrollWidth")==390)
    chk('WebKit 390: sin errores de consola', pg.errs == [], pg.errs)
    ctx.close(); b.close()

if __name__ == '__main__':
    partes = sys.argv[1:] or ['archivos', 'basica', 'clases', 'migra', 'efectos', 'pagar', 'bienvenida', 'atras', 'sinls', 'marco', 'peso', 'webkit']
    srv, url = servir()
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        if 'archivos' in partes: parte_archivos()
        if 'basica' in partes: parte_basica(b, url)
        if 'clases' in partes: parte_clases(b, url)
        if 'migra' in partes: parte_migra(b, url)
        if 'efectos' in partes: parte_efectos(b, url)
        if 'pagar' in partes: parte_pagar(b, url)
        if 'bienvenida' in partes: parte_bienvenida(b, url)
        if 'atras' in partes: parte_atras(b, url)
        if 'sinls' in partes: parte_sin_localstorage(b, url)
        if 'marco' in partes: parte_marco(b, url)
        b.close()
        if 'webkit' in partes: parte_webkit(p, url)
    if 'peso' in partes: parte_peso()
    srv.shutdown()
    mal = [r for r in R if not r[1]]
    print(f'\n{len(R)} comprobaciones, {len(R) - len(mal)} pasan, {len(mal)} fallan')
    for m in mal: print('  FALLA', m[0], m[2])
