# v7.72 · la bienvenida viva (spec 6p): la calle de la Q con cielo en la app (usa assert; imprime JSON; sale con 1 si algo falla).
# Parte 1 (este archivo): lo que es de la app y no mide la maqueta, a 440 × 956 (iPhone 17 Pro Max), 375 × 667 y 320 × 568, de día y de noche:
#  - la bienvenida es la calle: escena con todas sus capas cargadas, sin la casa vieja (.onb-art), body con onb-barrio, sin scroll de lado, «Empezar» entero;
#  - sin franja entre la cabecera y la escena (body.compacta le pone padding-top a main: se vio en 375 y 320 antes del arreglo);
#  - los textos son los de siempre (mismas claves, ES y EN) y no hay claves nuevas;
#  - tocar el tema o el idioma no rearma la escena (mismo nodo) ni saca de la bienvenida;
#  - recargar deja en la bienvenida y no repite la entrada; «Borrar todo» sí la repite;
#  - «Empezar» (paso 1), «‹ Atrás» (vuelve la calle) y «Ver con datos de ejemplo» (pestañas) quitan o ponen onb-barrio donde va;
#  - a 320 × 568 la calle hace scroll por dentro y «Empezar» queda a la vista; con «reducir movimiento» nada se anima;
#  - la escena mide lo mismo si se vuelve a medir y al volver con «‹ Atrás», y el halo de «Empezar» no tapa «Ver con datos de ejemplo» (revisión iPhone, 20 oct);
#  - acercar con dos dedos (Emulation.setPageScaleFactor 2 en Chromium; no comprobado en el iPhone) no cambia el alto ni el grupo de la escena.
# Parte 2: las pruebas de Diseño (pruebas/v772/: medir, chk_carro, chk_cielo, chk_cola), corridas sobre app/index.html, y el arte de app/stk/barrio-*
# igual byte por byte al de Diseño (pruebas/v772/arte-md5.txt, de docs/investigacion/2026-10-17/bienvenida-app/stk/ en 9e6e57a; sin barrio-carro-labio.png desde bb51916, PARA-APP §5e).
# v7.99 · spec 6ay: más las 8 piezas del carro de noche (barrio-carro-*-noche.png), con el md5 de docs/investigacion/2026-11-04/carro-noche/piezas/ en b95eba4a.
# SOLO=app corre solo la parte 1; SOLO=diseno solo la 2. No mide: Safari de iOS ni el iPhone (no comprobado ahí), si el arte se ve bien.
import os, sys, json, subprocess, hashlib, re
from playwright.sync_api import sync_playwright
AQUI = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.abspath(os.environ.get('INDEX') or os.path.join(AQUI, '..', 'app', 'index.html'))
APP = 'file://' + INDEX
CHROME = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
SOLO = os.environ.get('SOLO', '')
R = {}
CLAVES = ['ob_h1', 'ob_lead', 'ob_promise', 'ob_start', 'ob_demo', 'ob_privacy']   # v7.99 · spec 6ax: sale ob_eyebrow («Tu compañero financiero»)
ESTADO = """(()=>{const s=document.querySelector('#view .onb-barrio'),hd=document.querySelector('header.brand-bar'),es=s&&s.querySelector('.bz-escena'),
 st=document.querySelector('#view [data-action=onb-next]'),r=st?st.getBoundingClientRect():null,imgs=es?[...es.querySelectorAll('img')]:[];
 return {onb:onb(),paso:onbStep,cls:document.body.classList.contains('onb-barrio'),calle:!!s,casa:!!document.querySelector('#view .onb-art'),
  imgs:imgs.length,rotas:imgs.filter(i=>!(i.complete&&i.naturalWidth)).map(i=>i.getAttribute('src')),
  franja:es&&hd?+(es.getBoundingClientRect().top-hd.getBoundingClientRect().bottom).toFixed(2):null,
  sw:document.documentElement.scrollWidth,iw:innerWidth,empezar:r?[+r.top.toFixed(1),+r.bottom.toFixed(1),+r.left.toFixed(1),+r.right.toFixed(1)]:null,ih:innerHeight,
  entra:!!s&&s.classList.contains('bz-entra'),prende:!!s&&s.classList.contains('bz-prende'),fin:!!s&&s.classList.contains('bz-fin'),apretado:!!s&&s.classList.contains('bz-apretado'),
  dia:es?+getComputedStyle(es.querySelector('.bz-dia')).opacity:null}})()"""

# la escena se mide bien la primera vez: el alto no cambia si se vuelve a medir (con la entrada de la sección, translateY(8px), salía 8 px más corta; revisión iPhone, 20 oct)
ALTO = "(()=>{const s=document.querySelector('#view .onb-barrio .bz-escena');return s?+s.getBoundingClientRect().height.toFixed(1):null})()"
REMIDE = "(()=>{const s=document.querySelector('#view .onb-barrio .bz-escena');if(!s)return null;const a=s.getBoundingClientRect().height;bzMide();return [+a.toFixed(1),+s.getBoundingClientRect().height.toFixed(1)]})()"
# el halo de «Empezar» (bz-apretado) no tapa la orilla de arriba de «Ver con datos de ejemplo»: el color de arriba del botón es el del botón, no el de la calle
DEMO = "(()=>{const c=document.querySelector('#view .bz-calle');if(!c)return null;c.scrollTop=c.scrollHeight;const d=document.querySelector('#view [data-action=onb-demo]').getBoundingClientRect();return [d.left,d.top,d.width,d.height]})()"
def orilla(pg):
    d = pg.evaluate(DEMO)
    if not d: return None
    pg.wait_for_timeout(300)
    d = pg.evaluate(DEMO); x, y, w, h = d
    from PIL import Image; import io
    im = Image.open(io.BytesIO(pg.screenshot(clip={'x': x + 30, 'y': y, 'width': 16, 'height': h}))).convert('RGB'); W_, H_ = im.size
    arriba = im.getpixel((W_ // 2, 3)); abajo = im.getpixel((W_ // 2, H_ - 4))   # 1 px (3 px de pantalla) dentro del borde de arriba y de abajo
    return {'arriba': arriba, 'abajo': abajo, 'dif': max(abs(a - b) for a, b in zip(arriba, abajo))}

def parte_app():
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        for (W, H) in [(440, 956), (375, 667), (320, 568)]:
            for tema in ('light', 'dark'):
                k = f'{W}x{H}_{tema}'
                ctx = b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=3, color_scheme=tema, locale='es-CR')
                pg = ctx.new_page(); errs = []
                pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
                pg.goto(APP); pg.wait_for_timeout(2600)
                e = pg.evaluate(ESTADO)
                R[f'calle_{k}'] = e['onb'] and e['paso'] == 0 and e['cls'] and e['calle'] and not e['casa'] and e['imgs'] >= 50 and not e['rotas']
                R[f'sin_scroll_lado_{k}'] = e['sw'] <= e['iw']
                R[f'empezar_entero_{k}'] = bool(e['empezar']) and e['empezar'][0] >= 0 and e['empezar'][1] <= e['ih'] + .5 and e['empezar'][2] >= 0 and e['empezar'][3] <= e['iw'] + .5
                R[f'sin_franja_{k}'] = e['franja'] is not None and abs(e['franja']) <= .5
                if not R[f'sin_franja_{k}']: R[f'info_franja_{k}'] = e['franja']
                R[f'entra_la_primera_vez_{k}'] = e['prende'] and e['fin']   # bz-prende solo se pone cuando entra (y las luces se encienden)
                rm = pg.evaluate(REMIDE)
                R[f'mide_bien_la_primera_vez_{k}'] = bool(rm) and abs(rm[0] - rm[1]) <= .5
                if not R[f'mide_bien_la_primera_vez_{k}']: R[f'info_mide_{k}'] = rm
                # textos: los de siempre, con sus claves, en español y en inglés
                for lang in ('es', 'en'):
                    if lang == 'en':
                        pg.evaluate("window.__esc=document.querySelector('#view .bz-escena')"); pg.click('#langPill'); pg.wait_for_timeout(400)
                    tx = pg.evaluate("(K)=>{const q=s=>{const e=document.querySelector('#view .bz-texto '+s);return e?e.textContent.trim():null};return {lang:S.lang,"
                                     "got:[q('h1'),q('.lead'),q('.onb-promise'),q('[data-action=onb-next]'),q('[data-action=onb-demo]'),q('.onb-priv')],want:K.map(k=>t(k).trim())}}", CLAVES)
                    R[f'textos_{lang}_{k}'] = tx['lang'] == lang and tx['got'] == tx['want']
                R[f'idioma_no_rearma_{k}'] = pg.evaluate("!!window.__esc&&document.querySelector('#view .bz-escena')===window.__esc&&onbStep===0")
                pg.click('#langPill'); pg.wait_for_timeout(300)
                # tema: la misma escena, se funden las capas, sigue en la bienvenida
                antes = pg.evaluate(ESTADO)['dia']
                pg.evaluate("window.__esc=document.querySelector('#view .bz-escena')"); pg.click('header [data-action=theme]'); pg.wait_for_timeout(1200)
                e2 = pg.evaluate(ESTADO)
                R[f'tema_no_rearma_{k}'] = pg.evaluate("document.querySelector('#view .bz-escena')===window.__esc") and e2['paso'] == 0 and e2['cls'] and e2['dia'] == (0 if antes == 1 else 1)
                pg.click('header [data-action=theme]'); pg.wait_for_timeout(900)
                # a 320 × 568 la calle va apretada: «Empezar» a la vista y «Ver con datos de ejemplo» se alcanza con el dedo dentro de la calle
                if W == 320:
                    R[f'apretado_{k}'] = e['apretado']
                    al = pg.evaluate("(()=>{const c=document.querySelector('#view .bz-calle');if(!c)return false;c.scrollTop=c.scrollHeight;const d=document.querySelector('#view [data-action=onb-demo]').getBoundingClientRect();return d.bottom<=innerHeight+.5&&d.top>=0})()")
                    R[f'demo_se_alcanza_{k}'] = al
                if e['apretado']:
                    o = orilla(pg)
                    R[f'halo_no_tapa_ejemplo_{k}'] = bool(o) and o['dif'] <= 2
                    if not R[f'halo_no_tapa_ejemplo_{k}']: R[f'info_halo_{k}'] = o
                # recargar: sigue en la bienvenida y no repite la entrada
                pg.reload(); pg.wait_for_timeout(1600)
                e3 = pg.evaluate(ESTADO)
                R[f'recargar_{k}'] = e3['paso'] == 0 and e3['calle'] and not e3['entra'] and not e3['prende'] and e3['fin']
                R[f'errores_{k}'] = errs
                ctx.close()
        # salir y volver, datos de ejemplo, «Borrar todo»
        ctx = b.new_context(viewport={'width': 440, 'height': 956}, device_scale_factor=3, locale='es-CR'); pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.goto(APP); pg.wait_for_timeout(1800); alto1 = pg.evaluate(ALTO)
        pg.click('#view [data-action=onb-next]'); pg.wait_for_timeout(500); e = pg.evaluate(ESTADO)
        R['empezar_quita_la_clase'] = e['paso'] == 1 and not e['cls'] and not e['calle']
        pg.click('#view [data-action=onb-back]'); pg.wait_for_timeout(900); e = pg.evaluate(ESTADO)
        R['atras_vuelve_la_calle'] = e['paso'] == 0 and e['cls'] and e['calle'] and not e['rotas'] and not e['entra']
        alto2 = pg.evaluate(ALTO); R['atras_mismo_alto'] = alto1 is not None and alto2 == alto1
        if not R['atras_mismo_alto']: R['info_atras_alto'] = [alto1, alto2]
        pg.click('#view [data-action=onb-demo]'); pg.wait_for_timeout(900); e = pg.evaluate(ESTADO)
        R['ejemplo_quita_la_clase'] = not e['onb'] and not e['cls'] and pg.evaluate("getComputedStyle(document.querySelector('.tabs')).display!=='none'")
        R['ejemplo_main_con_relleno'] = pg.evaluate("parseFloat(getComputedStyle(document.querySelector('main')).paddingLeft)>0")
        pg.evaluate("shSettings()"); pg.wait_for_timeout(300); pg.evaluate("(()=>{if(document.querySelector('#view .aj-grupo')){document.querySelectorAll('#view .aj-cab[aria-expanded=false]').forEach(b=>b.click());return}document.querySelector('#view [data-action=more],#sheet [data-action=more]').click()})()"); pg.wait_for_timeout(300)
        pg.click('#sheetBody [data-action=reset], #view [data-action=reset]'); pg.wait_for_timeout(250); pg.click('#confirmYes'); pg.wait_for_timeout(900); e = pg.evaluate(ESTADO)
        R['borrar_todo_repite_la_entrada'] = e['onb'] and e['paso'] == 0 and e['calle'] and (e['entra'] or e['fin']) and e['prende']
        R['errores_salir'] = errs
        ctx.close()
        # acercar con dos dedos no rearma la escena (como la densidad de la v7.63, P15): mismo alto y mismo grupo; al volver a 1, igual (revisión de la entrega, 20 oct)
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=3, locale='es-CR'); pg = ctx.new_page()
        pg.goto(APP); pg.wait_for_timeout(2600)
        GR = "(()=>{const s=document.querySelector('#view .onb-barrio');if(!s)return null;return [Math.round(s.querySelector('.bz-escena').getBoundingClientRect().height),[...s.classList].filter(c=>/^bz-(cielo|techo|antepecho|arriba|kb|apretado)$/.test(c)).sort().join(' '),+(window.visualViewport?visualViewport.scale:1)]})()"
        g0 = pg.evaluate(GR); cdp = ctx.new_cdp_session(pg)
        cdp.send('Emulation.setPageScaleFactor', {'pageScaleFactor': 2}); pg.wait_for_timeout(700); g2 = pg.evaluate(GR)
        cdp.send('Emulation.setPageScaleFactor', {'pageScaleFactor': 1}); pg.wait_for_timeout(700); g1 = pg.evaluate(GR)
        R['control_pellizco_acerca'] = bool(g2) and g2[2] > 1.5
        R['pellizco_no_rearma'] = bool(g0) and g2 is not None and g1 is not None and g0[:2] == g2[:2] == g1[:2]
        if not R['pellizco_no_rearma']: R['info_pellizco'] = [g0, g2, g1]
        ctx.close()
        # reducir movimiento: todo quieto desde el principio
        ctx = b.new_context(viewport={'width': 375, 'height': 667}, reduced_motion='reduce', color_scheme='dark'); pg = ctx.new_page()
        pg.goto(APP); pg.wait_for_timeout(800)
        q = pg.evaluate("(()=>{const s=document.querySelector('#view .onb-barrio');if(!s)return null;return {fin:s.classList.contains('bz-fin'),entra:s.classList.contains('bz-entra'),"
                        "anims:[...s.querySelectorAll('.bz-escena *')].reduce((n,e)=>n+e.getAnimations().length,0),luces:+getComputedStyle(s.querySelector('.bz-noche .bz-luces')).opacity}})()")
        R['reducir_movimiento_quieto'] = bool(q) and q['fin'] and not q['entra'] and q['anims'] == 0 and q['luces'] == 1
        if q: R['info_reducir'] = q
        ctx.close(); b.close()

def parte_diseno():
    # el arte: cada archivo que pide la escena está en app/stk y es igual al de Diseño
    stk = os.path.join(os.path.dirname(INDEX), 'stk')
    lista = dict(l.split()[::-1] for l in open(os.path.join(AQUI, 'v772', 'arte-md5.txt')) if l.strip())
    html = open(INDEX, encoding='utf-8').read()
    pide = sorted(set(re.findall(r'stk/(barrio-[a-z0-9-]+\.(?:png|webp))', html)))
    R['arte_pide_lo_de_diseno'] = bool(pide) and set(pide) == set(lista)
    if set(pide) != set(lista): R['info_arte'] = {'sobra': sorted(set(pide) - set(lista)), 'falta': sorted(set(lista) - set(pide))}
    md = lambda f: hashlib.md5(open(f, 'rb').read()).hexdigest() if os.path.exists(f) else None
    R['arte_igual_al_de_diseno'] = all(md(os.path.join(stk, n)) == lista.get(n) for n in pide) and bool(pide)
    for t in ('medir', 'chk_carro', 'chk_cielo', 'chk_cola'):
        r = subprocess.run([sys.executable, '-I', os.path.join(AQUI, 'v772', t + '.py'), INDEX], capture_output=True, text=True, env={**os.environ, 'CHROME': CHROME})
        lin = [l for l in r.stdout.splitlines() if l.startswith('fallas:')]
        R[f'diseno_{t}'] = r.returncode == 0 and lin == ['fallas: 0']
        R[f'info_diseno_{t}'] = lin[-1] if lin else (r.stdout[-300:] + r.stderr[-300:])

if SOLO != 'diseno': parte_app()
if SOLO != 'app': parte_diseno()
print(json.dumps(R, ensure_ascii=False, indent=1))
bad = [k for k, v in R.items() if not k.startswith('info') and (v is False or (k.startswith('errores') and v))]
assert not bad, bad
