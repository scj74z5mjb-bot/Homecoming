# v7.98 · spec 6av (6p, «2 B», Wilmer 20 oct 21:39:29Z): mientras «Empezar» va pegado abajo de la calle apretada, el renglón de arriba se funde hacia él
# (unos 28 px sobre el halo, del color del fondo --calle a transparente, sin colores nuevos); con «Empezar» en su sitio no hay fundido.
# Esta prueba la escribió otro agente que el que construyó 2 B, desde el texto del spec; no mira el código de la app (solo el resultado en pantalla).
# «Pegado» se decide aquí aparte de la app, midiendo: «Empezar» está pegado si, con la calle en este scroll, está más arriba de donde estaría
# en su sitio (su posición con la calle bajada del todo, más lo que falta por bajar). Eso no usa la clase bz-pegado; la clase se compara después.
# Mide, a 320×568 (día y noche, y con «reducir movimiento»), 360×640, 375×667 y 440×956, con la calle en varios scrolls:
#  - fundido ssi pegado: ::before con altura 28 px que termina 12 px sobre «Empezar» (sobre el halo), gradiente de --calle a transparente y nada más;
#  - en píxeles: la franja de 28 px sobre el halo, con y sin el fundido (se apaga con una regla inyectada), a 2 px del halo queda casi del color de la calle
#    y el texto que pasaba por detrás ya no se ve; con «Empezar» en su sitio la franja es idéntica con y sin el fundido;
#  - cero errores de consola.
# No mide: Safari de iOS ni el iPhone (no comprobado ahí); la letra del contenedor cambia el alto del texto, y por eso 360×640 puede no quedar pegado
# (se informa, no se exige). Corre con la letra angosta también (FONTCONFIG_FILE=$PWD/letra-angosta.conf desde pruebas/).
# Uso: APP=/ruta/a/app (o a app/index.html) CHROME=... python pruebas/v798/pega2b.py     (sin APP: ../../app de este repo)
import os, sys, json, io
from playwright.sync_api import sync_playwright
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__))
A = os.environ.get('APP') or os.path.join(AQUI, '..', '..', 'app')
if A.startswith('file://'): A = A[7:]
INDEX = os.path.abspath(A if A.endswith('.html') else os.path.join(A, 'index.html'))
assert os.path.exists(INDEX), 'no hay index.html en ' + INDEX
CHROME = os.environ.get('CHROME') or None
R = {}; MALOS = []
def ok(k, v, det=None):
    R[k] = bool(v)
    if not v:
        MALOS.append(k)
        if det is not None: R[k + '_detalle'] = det

QUITA = "(()=>{let s=document.getElementById('sin2b');if(!s){s=document.createElement('style');s.id='sin2b';s.textContent='#view .bz-texto [data-action=onb-next]::before{display:none!important}';document.head.appendChild(s)}})()"
PONE = "(()=>{const s=document.getElementById('sin2b');if(s)s.remove()})()"
MIDE = """(()=>{const s=document.querySelector('#view .onb-barrio'),c=document.querySelector('#view .bz-calle'),e=document.querySelector('#view [data-action=onb-next]');
 if(!s||!c||!e)return null;const r=e.getBoundingClientRect(),q=getComputedStyle(e,'::before');
 return {top:r.top,bottom:r.bottom,left:r.left,right:r.right,h:r.height,sc:c.scrollTop,max:c.scrollHeight-c.clientHeight,clase:s.classList.contains('bz-pegado'),
  apretado:s.classList.contains('bz-apretado'),content:q.content,alto:parseFloat(q.height),abajo:parseFloat(q.bottom),izq:q.left,der:q.right,pos:q.position,
  grad:q.backgroundImage,calle:getComputedStyle(document.body).getPropertyValue('--calle').trim()}})()"""

def hex_rgb(h):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def colores(grad):
    import re
    return re.findall(r'rgba?\([^)]*\)', grad)

def franja(pg, m):
    # la franja de 28 px sobre el halo (12 px sobre «Empezar»), con el ancho del botón más el halo
    y1 = m['top'] - 12; y0 = y1 - 28
    clip = {'x': max(0, m['left'] - 12), 'y': y0, 'width': (m['right'] - m['left']) + 24, 'height': 28}
    return Image.open(io.BytesIO(pg.screenshot(clip=clip))).convert('RGB')
def devs(im, calle):
    # por franjitas de 2 px de la franja: la mayor distancia de un píxel al color de la calle
    W_, H_ = im.size; esc = H_ / 28.0; px = im.load(); out = []
    for k in range(14):
        y0 = int(round(k * 2 * esc)); y1 = int(round((k + 1) * 2 * esc)); d = 0
        for y in range(y0, min(y1, H_)):
            for x in range(W_):
                p = px[x, y]; d = max(d, max(abs(p[i] - calle[i]) for i in range(3)))
        out.append(d)
    return out

def caso(b, W, H, tema, rm, esperaPegado):
    k = f'{W}x{H}_{tema}' + ('_rm' if rm else '')
    kw = {'reduced_motion': 'reduce'} if rm else {}
    ctx = b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, color_scheme=tema, locale='es-CR', **kw)
    pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.goto('file://' + INDEX); pg.wait_for_timeout(3200)
    m0 = pg.evaluate(MIDE)
    if not m0: ok(f'bienvenida_{k}', False); ctx.close(); return
    calle = hex_rgb(m0['calle']); mx = m0['max']
    # posición de «Empezar» con la calle bajada del todo: de ahí sale dónde estaría en su sitio en cada scroll
    pg.evaluate("(()=>{const c=document.querySelector('#view .bz-calle');c.scrollTop=c.scrollHeight})()"); pg.wait_for_timeout(300)
    mm = pg.evaluate(MIDE); top_fin = mm['top']
    ok(f'abajo_sin_clase_{k}', not mm['clase'])
    ok(f'abajo_sin_fundido_{k}', mm['content'] == 'none', mm['content'])
    scrolls = sorted(set([0, min(20, mx), min(60, mx), mx // 2, mx])) if mx > 0 else [0]
    hubo_pegado = False; filas = []
    for sc in scrolls:
        pg.evaluate("(s)=>{document.querySelector('#view .bz-calle').scrollTop=s}", sc); pg.wait_for_timeout(300)
        m = pg.evaluate(MIDE)
        en_su_sitio = top_fin + (mx - m['sc'])
        pegado = m['top'] < en_su_sitio - 1.0
        hubo_pegado = hubo_pegado or pegado
        fila = {'sc': m['sc'], 'top': round(m['top'], 1), 'en_su_sitio': round(en_su_sitio, 1), 'pegado': pegado, 'clase': m['clase'], 'content': m['content']}
        ok(f'clase_igual_a_lo_medido_{k}_sc{int(m["sc"])}', m['clase'] == pegado, fila)
        pg.evaluate(QUITA); pg.wait_for_timeout(120)
        im_sin = franja(pg, m); pg.evaluate(PONE); pg.wait_for_timeout(120)
        im_con = franja(pg, m)
        d_sin, d_con = devs(im_sin, calle), devs(im_con, calle)
        fila['dev_sin'] = d_sin; fila['dev_con'] = d_con
        if pegado:
            col = colores(m['grad'])
            ok(f'fundido_{k}_sc{int(m["sc"])}', m['content'] not in ('none', 'normal') and abs(m['alto'] - 28) <= 0.5 and m['pos'] == 'absolute', fila)
            # termina 12 px sobre «Empezar» (sobre el halo): su borde de abajo está a (alto del botón + 12) del borde de abajo del botón
            ok(f'sobre_el_halo_{k}_sc{int(m["sc"])}', abs(m['abajo'] - (m['h'] + 12)) <= 1.0, {'abajo': m['abajo'], 'h': m['h']})
            # gradiente: «to top», de --calle a transparente, solo esos dos colores
            g = m['grad']
            ok(f'gradiente_{k}_sc{int(m["sc"])}', 'linear-gradient' in g and 'to top' in g and len(col) == 2 and
               tuple(int(x) for x in col[0][col[0].index('(') + 1:-1].split(',')[:3]) == calle and
               col[1].replace(' ', '') in ('rgba(0,0,0,0)', 'transparent') , {'grad': g, 'calle': m['calle']})
            # en píxeles: a 2 px del halo (la última franjita) queda casi del color de la calle, y sin el fundido ahí se veía texto
            # v7.99 (spec 6ax, sin «Tu compañero financiero»): el texto quedó más corto y a 320×568 con sc 20 ya no pasa por las últimas franjitas;
            # sin texto ahí no hay qué tapar, y los tres controles solo se miden cuando lo hay (se informa). Puesto al día por el hilo de App
            if sc <= 20 and max(d_sin[-3:]) < 40:
                R[f'info_sin_texto_detras_{k}_sc{int(m["sc"])}'] = {'dev_sin': d_sin, 'dev_con': d_con}
            elif sc <= 20:
                # el texto de «Un plan puede cambiar. Tu valor no.» pasa por detrás de la franja: sin el fundido hay texto en ella
                ok(f'prueba_ve_texto_sin_fundido_{k}_sc{int(m["sc"])}', max(d_sin[-3:]) >= 40, fila)
                ok(f'fundido_tapa_el_texto_{k}_sc{int(m["sc"])}', d_con[-1] <= max(10, 0.2 * max(d_sin[-3:])) and d_con[-1] < max(d_sin[-3:]), fila)
                # y es fundido, no corte seco: por donde pasa el texto, lo que se ve baja poco a poco (varias franjitas con valores de en medio y nunca sube al bajar)
                txt = [i for i in range(14) if d_sin[i] >= 40]; rs = [d_con[i] / d_sin[i] for i in txt]
                ok(f'no_es_corte_seco_{k}_sc{int(m["sc"])}', len(txt) >= 4 and sum(1 for r in rs if 0.08 < r < 0.92) >= 3 and all(rs[i + 1] <= rs[i] + 0.05 for i in range(len(rs) - 1)), {'ratios': rs, 'fila': fila})
        else:
            ok(f'sin_fundido_{k}_sc{int(m["sc"])}', m['content'] == 'none', fila)
            ok(f'franja_igual_con_y_sin_{k}_sc{int(m["sc"])}', im_sin.tobytes() == im_con.tobytes(), fila)
        filas.append(fila)
    R[f'filas_{k}'] = filas
    if esperaPegado is True: ok(f'queda_pegado_en_algun_scroll_{k}', hubo_pegado)
    if esperaPegado is False: ok(f'nunca_pegado_{k}', not hubo_pegado, filas)
    if esperaPegado is None: R[f'info_pegado_{k}'] = hubo_pegado
    ok(f'errores_{k}', not errs, errs)
    ctx.close()

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME)
    ANG = 'angosta' in (os.environ.get('FONTCONFIG_FILE') or '')   # con la letra angosta el texto de 320×568 cabe y no queda pegado: se informa; el de 320×480 sí lo exige
    caso(b, 320, 568, 'light', False, None if ANG else True)
    caso(b, 320, 568, 'dark', False, None if ANG else True)
    caso(b, 320, 568, 'light', True, None if ANG else True)       # reducir movimiento: igual, el fundido no se anima
    caso(b, 320, 480, 'light', False, True)      # más bajo que un SE: queda pegado con cualquiera de las dos letras
    caso(b, 320, 480, 'dark', False, True)
    caso(b, 320, 480, 'light', True, True)
    caso(b, 360, 640, 'light', False, None)      # apretado pero «Empezar» en su sitio con las letras de aquí; se informa
    caso(b, 360, 640, 'dark', False, None)
    caso(b, 375, 667, 'light', False, False)     # no pegado: sin fundido
    caso(b, 440, 956, 'light', False, False)
    caso(b, 440, 956, 'dark', False, False)
    b.close()
print(json.dumps(R, ensure_ascii=False, indent=1, default=str))
print('FALLAS:', MALOS)
sys.exit(1 if MALOS else 0)
