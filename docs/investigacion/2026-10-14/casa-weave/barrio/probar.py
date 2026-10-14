# Medidas de la maqueta del barrio (14 oct). Solo Chromium. Sale con código 1 si algo falla.
# Uso: [CHROME=/ruta] [HTML=otra.html] [OUT=carpeta de capturas] python3 -I probar.py   (desde la carpeta de la página)
import os, glob, sys, tempfile
from playwright.sync_api import sync_playwright
exe = os.environ.get('CHROME') or glob.glob('/opt/pw-browsers/chromium-*/chrome-linux/chrome')[0]
URL = 'file://' + os.getcwd() + '/' + os.environ.get('HTML', 'bienvenida-barrio.html')
OUT = os.environ.get('OUT') or tempfile.mkdtemp(prefix='barrio-')
fallas = []; ok = 0
def ck(cond, msg):
    global ok
    if cond: ok += 1
    else: fallas.append(msg); print('FALLA:', msg)
def lum(c):
    r, g, b = [x/255 for x in c[:3]]
    f = lambda v: v/12.92 if v <= .03928 else ((v+.055)/1.055)**2.4
    return .2126*f(r)+.7152*f(g)+.0722*f(b)
def contraste(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True); return (la+.05)/(lb+.05)
# donde están las piezas dentro de la escena de 1400 x 1045 (las dejó armar_capas.py): perro de día y de noche
PERRO = {'dia': (621/1400, 640/1045, 136/1400), 'noche': (617/1400, 642/1045, 141/1400)}
JS = """()=>{const q=s=>document.querySelector(s),R=e=>e.getBoundingClientRect(),t=q('.texto'),tr=R(t);
  const col=s=>getComputedStyle(q(s)).color.match(/[\\d.]+/g).map(Number);
  const f=R(q('.dia .fondo')),pd=R(q('.dia .perro')),pn=R(q('.noche .perro')),bn=R(q('.noche .ventanas')),sa=R(q('.noche .estrellas.a')),sb=R(q('.noche .estrellas.b'));
  const kid=s=>R(q(s));
  return {sh:t.scrollHeight,ch:t.clientHeight,ttop:tr.top,eyebrow:kid('.eyebrow').top,priv:kid('.priv').bottom,boton:kid('.boton').height,enlace:kid('.enlace').height,tema:kid('#tema').height,
   sw:document.documentElement.scrollWidth,vw:innerWidth,
   imgs:[...document.images].map(i=>[i.getAttribute('src'),i.complete&&i.naturalWidth>0]),
   nocheOp:+getComputedStyle(q('.noche')).opacity,
   fondo:[f.left,f.top,f.width,f.height],
   pd:[(pd.left-f.left)/f.width,(pd.top-f.top)/f.height,pd.width/f.width],pn:[(pn.left-f.left)/f.width,(pn.top-f.top)/f.height,pn.width/f.width],
   brillo:[bn.left-f.left,bn.top-f.top,bn.width-f.width,sa.left-f.left,sa.top-f.top,sa.width-f.width,sb.left-f.left,sb.top-f.top,sb.width-f.width],
   tinta:col('h1'),suave:col('.lead'),acento:col('.eyebrow'),
   calle:getComputedStyle(q('.escena')).backgroundColor.match(/[\\d.]+/g).map(Number),
   cam:getComputedStyle(q('.camara')).width,lang:document.documentElement.lang}}"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=exe)
    # 1 · pantallas completas y con barras (alturas de Safari y del visor), claro y oscuro
    for (w, h) in ((390, 844), (360, 740), (320, 568), (430, 932), (390, 664), (390, 600), (375, 553), (320, 460)):
        for tema in ('light', 'dark'):
            ctx = b.new_context(viewport={'width': w, 'height': h}, color_scheme=tema, device_scale_factor=2); pg = ctx.new_page(); errs = []
            pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None); pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto(URL); pg.wait_for_timeout(1200)
            m = pg.evaluate(JS); pg.screenshot(path=f'{OUT}/sh-{w}x{h}-{tema}.png'); id_ = f'{w}x{h} {tema}'
            ck(m['sw'] <= m['vw'], f'{id_}: scroll horizontal')
            ck(all(i[1] for i in m['imgs']), f'{id_}: imagen que no carga {[i for i in m["imgs"] if not i[1]]}')
            ck(not errs, f'{id_}: errores de consola {errs}')
            ck(m['boton'] >= 48 and m['enlace'] >= 44 and m['tema'] >= 44, f'{id_}: botones chicos {m["boton"]:.0f}/{m["enlace"]:.0f}/{m["tema"]:.0f}')
            ck(m['ttop'] >= m['fondo'][1]+m['fondo'][3]-2, f'{id_}: el texto se monta sobre el arte (caja {m["ttop"]:.0f} < fin de la escena {m["fondo"][1]+m["fondo"][3]:.0f})')
            ck(m['eyebrow'] >= m['ttop']-1, f'{id_}: el texto queda cortado arriba (eyebrow {m["eyebrow"]:.0f} < caja {m["ttop"]:.0f})')
            if m['sh'] > m['ch']+1:   # no cabe: tiene que poder bajarse hasta el final
                pg.evaluate("document.querySelector('.texto').scrollTop=99999"); m2 = pg.evaluate(JS)
                ck(m2['priv'] <= h+1, f'{id_}: aun bajando, la última línea queda fuera ({m2["priv"]:.0f} > {h})')
            ck(m['lang'] == 'es', f'{id_}: sin lang')
            ck(m['nocheOp'] == (1 if tema == 'dark' else 0), f'{id_}: capa de noche {m["nocheOp"]}')
            for nombre, key in (('dia', 'pd'), ('noche', 'pn')):
                ex = PERRO[nombre]; got = m[key]
                ck(all(abs(a-e) < .004 for a, e in zip(got, ex)), f'{id_}: perro de {nombre} fuera de lugar {[round(x,4) for x in got]} contra {[round(x,4) for x in ex]}')
            ck(all(abs(x) < .6 for x in m['brillo']), f'{id_}: estrellas o ventanas no calzan con la escena {[round(x,2) for x in m["brillo"]]}')
            if tema == 'light':   # contraste del texto contra la calle de día; el de noche, con el color de noche
                pass
            ck(contraste(m['tinta'], m['calle']) >= 7 and contraste(m['suave'], m['calle']) >= 4.5 and contraste(m['acento'], m['calle']) >= 4.5, f'{id_}: contraste {contraste(m["tinta"],m["calle"]):.1f}/{contraste(m["suave"],m["calle"]):.1f}/{contraste(m["acento"],m["calle"]):.1f}')
            ctx.close()
    # 2 · la cámara se mueve (menos donde la escena cabe entera) y el perro respira
    for w, h, debe in ((390, 844, True), (360, 740, True), (430, 932, True), (320, 568, False)):
        ctx = b.new_context(viewport={'width': w, 'height': h}); pg = ctx.new_page(); pg.goto(URL); pg.wait_for_timeout(400)
        t1 = pg.evaluate("getComputedStyle(document.querySelector('.camara')).transform"); d1 = pg.evaluate("getComputedStyle(document.querySelector('.perro')).transform")
        pg.wait_for_timeout(2500)
        t2 = pg.evaluate("getComputedStyle(document.querySelector('.camara')).transform"); d2 = pg.evaluate("getComputedStyle(document.querySelector('.perro')).transform")
        m41 = lambda t: 0.0 if t == 'none' else float(t.split(',')[4])
        mov = abs(m41(t2) - m41(t1)) > 1   # más de 1 px
        ck(mov == debe, f'{w}x{h}: cámara {"no se mueve" if debe else "se mueve y no debería"} ({t1} -> {t2})'); ck(d1 != d2, f'{w}x{h}: el perro no respira')
        ctx.close()
    # 3 · reducir movimiento: ninguna animación corriendo, de día y de noche, y la cámara centrada
    for tema in ('light', 'dark'):
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, reduced_motion='reduce', color_scheme=tema); pg = ctx.new_page(); pg.goto(URL); pg.wait_for_timeout(600)
        n = pg.evaluate("document.getAnimations().filter(a=>a.playState==='running').length")
        tr = pg.evaluate("new DOMMatrix(getComputedStyle(document.querySelector('.camara')).transform).m41"); cw = pg.evaluate("parseFloat(getComputedStyle(document.querySelector('.camara')).width)")
        ck(n == 0, f'reducir movimiento ({tema}): {n} animaciones siguen corriendo'); ck(abs(tr-(390-cw)/2) < 1, f'reducir movimiento ({tema}): la cámara no queda centrada ({tr} contra {(390-cw)/2})')
        ctx.close()
    b.close()
print(f'{ok} medidas bien, {len(fallas)} fallas; capturas en {OUT}')
sys.exit(1 if fallas else 0)
